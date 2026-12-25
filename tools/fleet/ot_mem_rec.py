#!/usr/bin/env python3
"""ot_mem_rec.py: READ-ONLY memory curves of the ot-run jobs of this host (COORD 12-22: without curves nobody can judge a ramp-release rule).
Every INTERVAL seconds (30) one line per job scope oth-*.scope: ts, unit, class, declared_gb, current_mb (memory.current), peak_mb (memory.peak),
scope age s, command, and (9th field, FLEET-FIX 12-24) ctmem_mb = sum of memory.current of the docker containers labelled ot.unit=<unit> (- = none or unreadable), to DIR/mem-YYYYMMDD.tsv (rotated daily by the file name; the oldest day files go first when the directory is over MAX_MB, 50 by default).
The class (ledger col 5: ordinary/die/..) and the declared size come from the admission ledger (DIR_HEAVY/ledger.tsv); a unit not in it gets class '-'.  It only reads /sys/fs/cgroup and the ledger and
writes its own files; it never signals, stops or limits anything.  usage: ot_mem_rec.py [--once] [--dir D] [--interval S] [--cgroup ROOT] [--ledger F]"""
import glob
import os
import re
import subprocess
import sys
import time

MAX_MB = float(os.environ.get("OT_MEM_REC_MAX_MB", "50"))
HEAVY = os.environ.get("OT_HEAVY_DIR", "/var/tmp/ot-heavy")
OUT = os.environ.get("OT_MEM_REC_DIR", "/var/tmp/ot-mem-rec")
CGROUP = os.environ.get("OT_MEM_REC_CGROUP", f"/sys/fs/cgroup/user.slice/user-{os.getuid()}.slice/user@{os.getuid()}.service/app.slice")


DOCKER_CGROUP = os.environ.get("OT_MEM_REC_DOCKER_CGROUP", "/sys/fs/cgroup/system.slice")   # docker-<64hex>.scope of every container
_CT_UNIT = {}                                            # container id -> (unit or "", time of the lookup)

LEDGER_TAIL = 16 << 20      # a job's ledger line is written once at admission; a long job's line may be far back


def ledger(path):
    """{unit: (class, declared_gb, command)} from the tail of the ledger.  Ledger line: ts, unit, declared_gb, COMMAND (script[:target]), CLASS (ordinary/die/...), expiry."""
    out = {}
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - LEDGER_TAIL))
            for ln in f.read().decode("latin1").splitlines():
                p = ln.split("\t")
                if len(p) >= 5:
                    out[p[1]] = (p[4], p[2], p[3])
    except OSError:
        pass
    return out


def rd(p):
    try:
        with open(p) as f:
            return f.read().strip()
    except (OSError, ValueError):
        return None


def container_unit(cid, now=None):
    """FLEET-FIX 12-24: the ot-heavy unit of a docker container = its label ot.unit (docker inspect, 3 s timeout, cached; a failed lookup is retried after 60 s).
    Same rule as _container_unit in ot-heavy-reconcile.  "" = not attributed."""
    now = time.time() if now is None else now
    hit = _CT_UNIT.get(cid)
    if hit and (hit[0] or now - hit[1] < 60):
        return hit[0]
    unit = ""
    try:
        r = subprocess.run(["docker", "inspect", "--format", '{{index .Config.Labels "ot.unit"}}', cid], capture_output=True, text=True, timeout=3)
        v = r.stdout.strip() if r.returncode == 0 else ""
        unit = v if re.fullmatch(r"oth-[^/\s]+", v) else ""
    except (OSError, subprocess.SubprocessError, ValueError):
        unit = ""
    if len(_CT_UNIT) > 4096:
        _CT_UNIT.clear()
    _CT_UNIT[cid] = (unit, now)
    return unit


def container_mem_mb(docker_cgroup, now=None):
    """{unit: MiB} = sum of memory.current of the docker-<64hex>.scope cgroups whose container label ot.unit names the unit.  The scope of oth-* holds only the ot-run
    client; the openroad in the container is outside it, so its own figure is the only way to see what the job really holds.  Unreadable scope or lookup failure: skipped."""
    out = {}
    for d in glob.glob(os.path.join(docker_cgroup, "docker-" + "[0-9a-f]" * 64 + ".scope")):
        cur = rd(d + "/memory.current")
        if cur is None or not cur.isdigit():
            continue
        unit = container_unit(os.path.basename(d)[len("docker-"):-len(".scope")], now)
        if unit:
            out[unit] = out.get(unit, 0) + (int(cur) >> 20)
    return out


def sample(cgroup, led, now, docker_cgroup=None):
    ct = container_mem_mb(docker_cgroup, now) if docker_cgroup else {}
    rows = []
    for d in sorted(glob.glob(os.path.join(cgroup, "oth-*.scope"))):
        unit = os.path.basename(d)[:-len(".scope")]
        cur, peak = rd(d + "/memory.current"), rd(d + "/memory.peak")
        if cur is None or not cur.isdigit():
            continue
        try:
            age = int(now - os.stat(d).st_mtime)
        except OSError:
            age = -1
        cls, dec, cmd = led.get(unit, ("-", "-", "-"))
        rows.append("\t".join((str(int(now)), unit, cls, dec, str(int(cur) >> 20), str(int(peak) >> 20) if peak and peak.isdigit() else "-", str(age), cmd, str(ct[unit]) if unit in ct else "-")))
    return rows


def rotate(out, max_mb):
    fs = sorted(glob.glob(os.path.join(out, "mem-????????.tsv")))
    while len(fs) > 1 and sum(os.path.getsize(f) for f in fs) > max_mb * 2 ** 20:
        os.unlink(fs.pop(0))


def once(out=OUT, cgroup=CGROUP, ledger_path=None, now=None, max_mb=MAX_MB, docker_cgroup=None):
    docker_cgroup = DOCKER_CGROUP if docker_cgroup is None else docker_cgroup
    now = time.time() if now is None else now
    os.makedirs(out, exist_ok=True)
    rows = sample(cgroup, ledger(ledger_path or os.path.join(HEAVY, "ledger.tsv")), now, docker_cgroup)
    if rows:
        with open(os.path.join(out, "mem-" + time.strftime("%Y%m%d", time.gmtime(now)) + ".tsv"), "a") as f:
            f.write("\n".join(rows) + "\n")
    rotate(out, max_mb)
    return len(rows)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--dir", default=OUT)
    ap.add_argument("--cgroup", default=CGROUP)
    ap.add_argument("--ledger")
    ap.add_argument("--docker-cgroup", default=DOCKER_CGROUP)
    ap.add_argument("--interval", type=float, default=30)
    a = ap.parse_args(argv)
    while True:
        try:
            once(a.dir, a.cgroup, a.ledger, docker_cgroup=a.docker_cgroup)
        except OSError as e:
            print("ot_mem_rec:", e, file=sys.stderr)
        if a.once:
            return 0
        time.sleep(a.interval)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
