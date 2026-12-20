#!/usr/bin/env python3
"""gap_collect.py -- GAP-AUDIT step 1 (read-only): one light probe per build host + hub queue snapshot -> raw/ files.
Run on the hub:  python3 -I gap_collect.py [--out DIR]
Reads lanes/STAGE1-TALLY.tsv, autopilot/kit_wave_stages.tsv, lanes/TYPE-STATUS.tsv to pick candidate kit dirs of OPEN units only."""
import os, re, subprocess, sys, time, socket
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]   # live build hosts (never probe terminated hosts)
HERE = Path(__file__).resolve().parent
HUB_ABS = "/srv/opentallas-scratch2/claude/hub-coord/lanes/GAP-AUDIT"


def hub_dir():
    """The ONE GAP-AUDIT directory.  No side effects, never raises, never guesses.

    OT_GAP_AUDIT_DIR wins (tests, a deliberate dry run on a copy).  Otherwise the ABSOLUTE hub path, not ~/coord:
    ~/coord is a symlink to hub-coord on the hub, but on other hosts it is a REAL, STALE directory or absent (the
    PUBLISH-PATH-TRUTH lane found a 28-row ledger there against 1047 live), and .resolve() cannot tell a stale real
    directory from the hub -- it only follows a symlink that exists.  ~/coord is used only when it IS the hub.  When
    neither is the hub this returns the absent absolute path, so a read fails loudly instead of returning stale rows.
    """
    e = os.environ.get("OT_GAP_AUDIT_DIR")
    if e:
        return Path(e).resolve()
    p = Path(HUB_ABS)
    if p.is_dir():
        return p
    try:
        h = (Path.home() / "coord/lanes/GAP-AUDIT").resolve()
    except OSError:
        return p
    return h if "hub-coord" in h.parts else p


HUB = hub_dir()
# LEDGER-ONE-PATH 12-16 (S81-DSDV-PREFLOOR; a lane read a FROZEN FULL COPY of this directory and reported three-day-old
# ownership): every ledger these scripts read, and every file they write, lives at HUB, never beside the script.  The copy
# under ~/grt_tooling_run/lanes/GAP-AUDIT (frozen 12-13 23:21) carries a byte-identical gap_audit.py and gap_run.sh next to
# a stale owner_override.tsv, and gap_run.sh does `cd "$(dirname "$0")"`, so running it there republished GAP-UNITS /
# BLOCKERS from the stale ledger while looking like a correct run.  A plain `find ~` shows only that copy, because ~/coord
# is a symlink and find does not follow it.  OT_GAP_AUDIT_DIR overrides HUB for tests and a deliberate dry run on a copy.
COORD = Path.home() / "coord"
DIES = {"s81": "S81", "s81_head": "HEAD", "qwen_compute": "QC", "qwen_kvsys": "KV"}

def rows(path, comment="#"):
    out = []
    try:
        lines = [l for l in Path(path).read_text(errors="replace").split("\n") if l and not l.startswith(comment)]
    except OSError:
        return out
    if not lines: return out
    head = lines[0].split("\t")
    for l in lines[1:]:
        out.append(dict(zip(head, l.split("\t"))))
    return out

def open_units():
    return [(r["die"], r["unit"]) for r in rows(COORD / "lanes/STAGE1-TALLY.tsv") if r.get("stage1") == "no" and r.get("die") != "HBM"]

def candidates(units):
    """host -> set(dir) from scheduler rows and the type_status scan (hints only; the probe decides what exists)"""
    names = {u for _, u in units}
    cand = {h: set() for h in HOSTS}
    def add(spec):
        m = re.match(r"^(\w+):(/\S+)", spec or "")
        if m and m.group(1) in cand:
            cand[m.group(1)].add(m.group(2).rstrip("/"))
    for r in rows(COORD / "autopilot/kit_wave_stages.tsv"):
        if r.get("plan_current") == "yes" and r.get("item") in names:
            add(r.get("kit"))
    for l in Path(COORD / "lanes/TYPE-STATUS.tsv").read_text(errors="replace").split("\n"):
        f = l.split("\t")
        if len(f) > 14 and f[1] in names:
            if f[9] in cand and f[10].startswith("/"):
                cand[f[9]].add(f[10].rstrip("/"))
            add(f[14].split(" ")[0])
    return {h: {p for p in paths if ".push-tmp" not in Path(p).parts} for h, paths in cand.items()}

def probe(host, dirs, out):
    script = (HUB / "host_probe.sh").read_text()
    pre = 'GAPLIST=/tmp/.gap_list.$$\ncat > $GAPLIST <<"GAPEOF"\n' + "\n".join(sorted(dirs)) + "\nGAPEOF\n"
    local = host == socket.gethostname() or host == "intel2" and Path("/home/ubuntu/coord/autopilot").exists()
    cmd = ["nice", "-n", "19", "bash", "-s"] if local else ["ssh", "-o", "ConnectTimeout=90", "-o", "BatchMode=yes", host, "nice -n 19 bash -s"]
    t = time.time()
    try:
        p = subprocess.run(cmd, input=(pre + script).encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=1500)
        data, rc = p.stdout, p.returncode
    except subprocess.TimeoutExpired as e:
        data, rc = (e.stdout or b""), 124
    (out / ("probe_%s.tsv" % host)).write_bytes(data)
    return host, rc, len(data), round(time.time() - t)

def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HUB / "raw"
    out.mkdir(parents=True, exist_ok=True)
    units = open_units()
    cand = candidates(units)
    ps = subprocess.run(["ps", "-eo", "pid,etimes,args", "--no-headers", "-ww"], stdout=subprocess.PIPE).stdout.decode(errors="replace")
    q = [l for l in ps.split("\n") if re.search(r"ot-run(-wave|-sealed)?\b", l) and "--dir" in l or " --stage " in l]
    (out / "hub_clients.txt").write_text("\n".join(l[:3000] for l in q) + "\n")
    with ThreadPoolExecutor(len(HOSTS)) as ex:
        res = list(ex.map(lambda h: probe(h, cand[h], out), HOSTS))
    (out / "collect.meta").write_text("time\t%s\nunits\t%d\n" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), len(units)) +
                                      "".join("probe\t%s\trc=%s\tbytes=%s\tsec=%s\tcand=%d\n" % (*r, len(cand[r[0]])) for r in res))
    print((out / "collect.meta").read_text(), end="")

if __name__ == "__main__":
    main()
