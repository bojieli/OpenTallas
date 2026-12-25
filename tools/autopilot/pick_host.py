#!/usr/bin/env python3
"""FLEET-FIX 12-24 (COORD): pick-host.  Lanes call this BEFORE a launch so a job is not pinned to a full host again.
For each candidate host it reads `ot-heavy-reconcile --free DIR` (admissible memory after the waiters, disk of DIR) over ssh and tests that every
input path exists there.  A host is ELIGIBLE when free memory >= --mem, disk >= --disk (GB written plus any input copy) and all inputs are present
(a host with missing inputs is listed as NEEDS-COPY with the missing paths, never eligible: a copy costs disk and time the memory table does not show).
Prints the hosts best first (most free memory); the first line is the choice.  Exit 0 if one is eligible, 1 if none (then queue where the inputs are), 2 if --slots cannot be read or lacks a column (nothing is guessed).
Use:  H=$(pick_host.py --mem 60 --disk 5 --inputs /srv/.../db.odb --hosts epyc9,intel2,epyc13 --first) && ot-run ... --strict-host --hosts $H
Paths must be ABSOLUTE (~ and $HOME are not expanded: they read as missing). Run it from the workstation or the hub (it uses ssh).
SLOTS (COORD 12-24): with --slots FILE (or HOST:FILE, read over ssh) the memory and write GB of every ASSIGNED slot that is younger than --slot-ttl-min
(default 30: after that the job is admitted and ot-heavy-reconcile charges it itself) are subtracted from that host's free memory and disk, so that lanes
that ask in the same minutes do not all get the same host. --self TEXT skips the slot whose request contains TEXT (your own slot).
Read only: it starts and cancels nothing."""
import argparse, csv, io, json, subprocess, sys, time

DEFAULT_HOSTS = "epyc7,epyc8,epyc9,epyc10,epyc13,epyc14,intel2,intel3"
SCRATCH = "/srv/opentallas-scratch2/claude"


def probe(host, scratch, inputs, timeout=45):
    """-> dict(host, free_gb, admit_gb, waiting_gb, disk_gb, missing=[...]) or dict(host, error=...)"""
    tests = "".join(f"test -e {_q(p)} || echo MISSING {_q(p)}; " for p in inputs)
    cmd = f"ot-heavy-reconcile --free {_q(scratch)}; echo ---; {tests}true"
    try:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host, cmd], capture_output=True, text=True, timeout=timeout)
        head, _, tail = r.stdout.partition("\n---\n")
        d = json.loads(head)
    except (subprocess.TimeoutExpired, ValueError, OSError) as e:
        return {"host": host, "error": f"{type(e).__name__}: {e}"[:120]}
    miss = [l.split(" ", 1)[1] for l in tail.splitlines() if l.startswith("MISSING ")]
    return {"host": host, "free_gb": d.get("free_gb"), "admit_gb": d.get("admit_gb"), "waiting_gb": d.get("waiting_gb"), "disk_gb": d.get("disk_gb"), "missing": miss}


def _q(p):
    return "'" + str(p).replace("'", "'\\''") + "'"


class SlotsError(Exception):
    pass


SLOT_COLS = ("request", "host", "GB_memory", "GB_writes_est", "assigned_epoch", "status")


def read_slots(spec, timeout=45):
    """the slots file text; SlotsError when it cannot be read (an unreadable file must not look like 'no slots')"""
    try:
        if ":" in spec and not spec.startswith("/"):
            host, _, path = spec.partition(":")
            r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host, "cat " + _q(path)], capture_output=True, text=True, timeout=timeout)
            if r.returncode != 0:
                raise SlotsError(f"{spec}: ssh cat failed rc={r.returncode} {(r.stderr or '').strip()[:100]}")
            return r.stdout
        with open(spec) as f:
            return f.read()
    except (OSError, subprocess.TimeoutExpired) as e:
        raise SlotsError(f"{spec}: {type(e).__name__}: {e}"[:200])


def _gb(v):
    """'60', '60.5', '60G', '60 GB' -> float; anything else ValueError"""
    v = str(v).strip()
    for suf in ("GB", "G", "gb", "g"):
        if v.endswith(suf):
            v = v[: -len(suf)].strip()
            break
    return float(v)


def slot_load(text, now=None, ttl_min=30, self_text=None, ignored=None, skew_s=120):
    """pure: SLOTS.tsv text -> {host: [memory GB, writes GB]} of ASSIGNED slots assigned less than ttl_min ago (assigned_epoch column).
    status is read case-insensitively; GB values may carry a G / GB suffix; an epoch in milliseconds is read as such; an epoch up to skew_s
    seconds in the future (clock skew) counts as now.  An `assigned` row that cannot be used is appended to `ignored` (list) as (request, why).
    SlotsError when a required column is missing (renamed header)."""
    now = time.time() if now is None else now
    ignored = [] if ignored is None else ignored
    rd = csv.DictReader(io.StringIO(text), delimiter="\t")
    miss = [c for c in SLOT_COLS if c not in (rd.fieldnames or [])]
    if miss:
        raise SlotsError("slots file lacks column(s) " + ",".join(miss))
    load = {}
    for row in rd:
        if (row.get("status") or "").strip().lower() != "assigned":
            continue
        req = row.get("request") or ""
        if self_text and self_text in req:
            continue
        try:
            at = float(row["assigned_epoch"])
            mem = _gb(row["GB_memory"])
        except (KeyError, ValueError, TypeError):
            ignored.append((req, "bad assigned_epoch or GB_memory"))
            continue
        if at > 1e11:
            at /= 1000.0                                     # milliseconds
        if not (-skew_s <= now - at < ttl_min * 60):
            if now - at >= ttl_min * 60:
                continue                                      # expired: the host's own books have it
            ignored.append((req, "assigned_epoch in the future"))
            continue
        try:
            wr = _gb(row.get("GB_writes_est") or 0)
        except ValueError:
            wr = 0.0
        host = (row.get("host") or "").split()[0] if (row.get("host") or "").split() else ""
        if host:
            m = load.setdefault(host, [0.0, 0.0])
            m[0] += mem
            m[1] += wr
        else:
            ignored.append((req, "no host"))
    return load


def apply_slots(infos, load):
    """pure: subtract assigned-slot memory and writes from each probed host (copies; error / no-data hosts unchanged)"""
    out = []
    for i in infos:
        i = dict(i)
        m, w = load.get(i["host"], (0.0, 0.0))
        if "error" not in i and i.get("free_gb") is not None and i.get("disk_gb") is not None:
            i["free_gb"] -= m
            i["disk_gb"] = i["disk_gb"] - w if i["disk_gb"] >= 0 else i["disk_gb"]
            i["slots_gb"] = (m, w)
        out.append(i)
    return out


def rank(infos, mem, disk=0):
    """pure: -> (eligible best first, rejected [(host, why)])"""
    ok, bad = [], []
    for i in infos:
        h = i["host"]
        if "error" in i:
            bad.append((h, "UNREACHABLE " + i["error"]))
        elif i.get("free_gb") is None or i.get("disk_gb") is None or i["disk_gb"] < 0:
            bad.append((h, "NO-DATA reconcile gave no free_gb / disk_gb (disk -1 = scratch dir missing on this host)"))
        elif i["missing"]:
            bad.append((h, "NEEDS-COPY missing " + ",".join(i["missing"])))
        elif i["free_gb"] < mem:
            bad.append((h, f"MEMORY free {i['free_gb']} < {mem}"))
        elif i["disk_gb"] < disk:
            bad.append((h, f"DISK {i['disk_gb']} < {disk}"))
        else:
            ok.append(i)
    ok.sort(key=lambda i: (-(i["free_gb"] - mem), -i["disk_gb"], i["host"]))
    return ok, bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mem", type=float, required=True, help="GB the job requests")
    ap.add_argument("--disk", type=float, default=0, help="GB the job writes plus any copy")
    ap.add_argument("--inputs", nargs="*", default=[], help="paths that must exist on the host")
    ap.add_argument("--hosts", default=DEFAULT_HOSTS)
    ap.add_argument("--scratch", default=SCRATCH)
    ap.add_argument("--slots", help="SLOTS.tsv (path, or HOST:PATH over ssh): subtract assigned slots")
    ap.add_argument("--slot-ttl-min", type=float, default=30)
    ap.add_argument("--self", dest="self_text", help="skip the slot whose request contains this text (your own)")
    ap.add_argument("--first", action="store_true", help="print only the best host")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.mem <= 0:
        ap.error("--mem must be > 0")
    infos = [probe(h, a.scratch, a.inputs) for h in a.hosts.split(",") if h]
    if a.slots:
        ign = []
        try:
            load = slot_load(read_slots(a.slots), None, a.slot_ttl_min, a.self_text, ign)
        except SlotsError as e:
            print(f"pick_host: SLOTS UNREADABLE, nothing was subtracted: {e}", file=sys.stderr)
            return 2
        if ign:
            print(f"pick_host: {len(ign)} assigned slot row(s) ignored: " + "; ".join(f"{r!r}: {w}" for r, w in ign[:8]), file=sys.stderr)
        infos = apply_slots(infos, load)
    ok, bad = rank(infos, a.mem, a.disk)
    if a.json:
        print(json.dumps({"eligible": ok, "rejected": bad}))
    elif a.first:
        if ok:
            print(ok[0]["host"])
    else:
        for i in ok:
            print(f"OK   {i['host']:8} free {i['free_gb']} GB (admit {i['admit_gb']}, waiting {i['waiting_gb']}) disk {i['disk_gb']} GB")
        for h, why in bad:
            print(f"NO   {h:8} {why}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
