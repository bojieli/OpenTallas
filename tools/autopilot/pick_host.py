#!/usr/bin/env python3
"""FLEET-FIX 12-24 (COORD): pick-host.  Lanes call this BEFORE a launch so a job is not pinned to a full host again.
For each candidate host it reads `ot-heavy-reconcile --free DIR` (admissible memory after the waiters, disk of DIR) over ssh and tests that every
input path exists there.  A host is ELIGIBLE when free memory >= --mem, disk >= --disk (GB written plus any input copy) and all inputs are present
(a host with missing inputs is listed as NEEDS-COPY with the missing paths, never eligible: a copy costs disk and time the memory table does not show).
Prints the hosts best first (most free memory); the first line is the choice.  Exit 0 if one is eligible, 1 if none (then queue where the inputs are).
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


def read_slots(spec, timeout=45):
    if ":" in spec and not spec.startswith("/"):
        host, _, path = spec.partition(":")
        return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host, "cat " + _q(path)], capture_output=True, text=True, timeout=timeout).stdout
    return open(spec).read()


def slot_load(text, now=None, ttl_min=30, self_text=None):
    """pure: SLOTS.tsv text -> {host: [memory GB, writes GB]} of ASSIGNED slots assigned less than ttl_min ago (assigned_epoch column)"""
    now = time.time() if now is None else now
    load = {}
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        if (row.get("status") or "").strip() != "assigned":
            continue
        if self_text and self_text in (row.get("request") or ""):
            continue
        try:
            at = float(row["assigned_epoch"])
            mem = float(row["GB_memory"])
        except (KeyError, ValueError, TypeError):
            continue
        if not (0 <= now - at < ttl_min * 60):
            continue
        try:
            wr = float(row.get("GB_writes_est") or 0)
        except ValueError:
            wr = 0.0
        host = (row.get("host") or "").split()[0] if (row.get("host") or "").split() else ""
        if host:
            m = load.setdefault(host, [0.0, 0.0])
            m[0] += mem
            m[1] += wr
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
        infos = apply_slots(infos, slot_load(read_slots(a.slots), None, a.slot_ttl_min, a.self_text))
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
