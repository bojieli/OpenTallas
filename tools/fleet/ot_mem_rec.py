#!/usr/bin/env python3
"""ot_mem_rec.py: READ-ONLY memory curves of the ot-run jobs of this host (COORD 12-22: without curves nobody can judge a ramp-release rule).
Every INTERVAL seconds (30) one line per job scope oth-*.scope: ts, unit, class, declared_gb, current_mb (memory.current), peak_mb (memory.peak),
scope age s, to DIR/mem-YYYYMMDD.tsv (rotated daily by the file name; the oldest day files go first when the directory is over MAX_MB, 50 by default).
The class (ledger col 5: ordinary/die/..) and the declared size come from the admission ledger (DIR_HEAVY/ledger.tsv); a unit not in it gets class '-'.  It only reads /sys/fs/cgroup and the ledger and
writes its own files; it never signals, stops or limits anything.  usage: ot_mem_rec.py [--once] [--dir D] [--interval S] [--cgroup ROOT] [--ledger F]"""
import glob
import os
import sys
import time

MAX_MB = float(os.environ.get("OT_MEM_REC_MAX_MB", "50"))
HEAVY = os.environ.get("OT_HEAVY_DIR", "/var/tmp/ot-heavy")
OUT = os.environ.get("OT_MEM_REC_DIR", "/var/tmp/ot-mem-rec")
CGROUP = os.environ.get("OT_MEM_REC_CGROUP", f"/sys/fs/cgroup/user.slice/user-{os.getuid()}.slice/user@{os.getuid()}.service/app.slice")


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


def sample(cgroup, led, now):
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
        rows.append("\t".join((str(int(now)), unit, cls, dec, str(int(cur) >> 20), str(int(peak) >> 20) if peak and peak.isdigit() else "-", str(age), cmd)))
    return rows


def rotate(out, max_mb):
    fs = sorted(glob.glob(os.path.join(out, "mem-????????.tsv")))
    while len(fs) > 1 and sum(os.path.getsize(f) for f in fs) > max_mb * 2 ** 20:
        os.unlink(fs.pop(0))


def once(out=OUT, cgroup=CGROUP, ledger_path=None, now=None, max_mb=MAX_MB):
    now = time.time() if now is None else now
    os.makedirs(out, exist_ok=True)
    rows = sample(cgroup, ledger(ledger_path or os.path.join(HEAVY, "ledger.tsv")), now)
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
    ap.add_argument("--interval", type=float, default=30)
    a = ap.parse_args(argv)
    while True:
        try:
            once(a.dir, a.cgroup, a.ledger)
        except OSError as e:
            print("ot_mem_rec:", e, file=sys.stderr)
        if a.once:
            return 0
        time.sleep(a.interval)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
