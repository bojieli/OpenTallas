#!/usr/bin/env python3
"""fleet_util.py -- hourly fleet utilization sampler + DAILY line + <70 % x 2 h flag (FLEET-UTIL 12-06).

  fleet_util.py hourly   one row per run into UTIL-HOURLY.tsv: per-host CPU busy % over the last 60 min (sar, MEASURED), admits GB, waiters,
                         idle-fill events; writes the FLAG line when the fleet mean of the build hosts was < --thr % in the last 2 rows.
  fleet_util.py daily    appends the daily line (24 h mean per host, hours < 50 %, hours < 70 %, hours with no waiter) to FLEET-UTIL.md.
Hosts: the live build hosts epyc7/8/9/10/13 (fleet mean) and the hub intel2 (reported, not in the mean: it is also the lane host).
Files (hub): ~/coord/lanes/UTIL-HOURLY.tsv, ~/coord/lanes/posts/FLEET-UTIL.md, ~/coord/lanes/FLEET-UTIL-FLAG.txt (exists only while flagged)."""
import argparse, os, re, subprocess, sys, time

BUILD = ["epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
HUB = "intel2"
L = os.path.expanduser(os.environ.get("FLEET_UTIL_LANES", "~/coord/lanes"))
SAR = ("LC_ALL=C; f=/var/log/sysstat/sa$(date +%d); s=$(date -d '-60 min' +%H:%M:%S); "
       "[ \"$(date -d '-60 min' +%d)\" = \"$(date +%d)\" ] || s=00:00:00; sar -u -s $s -f $f 2>/dev/null")


def cpu_mean(sar_text):
    """mean busy % (100 - %idle) over the sample lines of `sar -u` text; None when there are none"""
    v = []
    for l in (sar_text or "").split("\n"):
        p = l.split()
        if len(p) >= 8 and re.match(r"\d\d:\d\d:\d\d$", p[0]) and p[1] == "all":
            try:
                v.append(100.0 - float(p[-1]))
            except ValueError:
                pass
    return sum(v) / len(v) if v else None


def waiters_total(status):
    return sum(int(m) for m in re.findall(r"waiters (\d+):", status or ""))


def flag(rows, thr=70.0, n=2):
    """rows = [{'fleet': float|None}] oldest first: flagged when the last n fleet means are all < thr"""
    last = [r["fleet"] for r in rows[-n:]]
    return len(last) == n and all(x is not None and x < thr for x in last)


def daily_line(rows, day):
    """rows of one day (dict host->cpu, 'fleet', 'waiters') -> one markdown line"""
    if not rows:
        return f"{day}: no samples"
    parts = []
    for h in BUILD + [HUB]:
        v = [r[h] for r in rows if r.get(h) is not None]
        if v:
            parts.append(f"{h} {sum(v) / len(v):.0f}% (<50: {sum(1 for x in v if x < 50)}h, <70: {sum(1 for x in v if x < 70)}h)")
    f = [r["fleet"] for r in rows if r.get("fleet") is not None]
    nw = sum(1 for r in rows if not r.get("waiters"))
    return (f"- {day}: build-fleet CPU {sum(f) / max(len(f), 1):.0f}% MEASURED over {len(rows)} h; hours <70%: {sum(1 for x in f if x < 70)}; hours with no queued waiter: {nw}; "
            + "; ".join(parts))


def read_rows(path):
    rows = []
    if not os.path.exists(path):
        return rows
    lines = open(path).read().split("\n")
    hdr = lines[0].split("\t") if lines else []
    for l in lines[1:]:
        p = l.split("\t")
        if len(p) != len(hdr):
            continue
        d = dict(zip(hdr, p))
        r = {"ts": d["ts"], "day": d["ts"][:10], "waiters": int(d["waiters"] or 0), "fleet": float(d["fleet"]) if d["fleet"] != "-" else None}
        for h in BUILD + [HUB]:
            r[h] = float(d[h]) if d.get(h, "-") != "-" else None
        rows.append(r)
    return rows


def sample():
    cpu = {}
    for h in BUILD + [HUB]:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", h, SAR], capture_output=True, text=True, timeout=120)
        cpu[h] = cpu_mean(r.stdout)
    st = subprocess.run(["ot-run", "--status"], capture_output=True, text=True, timeout=240).stdout
    return cpu, waiters_total(st)


def hourly(thr=70.0, cpu=None, waiters=None, now=None):
    os.makedirs(os.path.join(L, "posts"), exist_ok=True)
    if cpu is None:
        cpu, waiters = sample()
    b = [cpu[h] for h in BUILD if cpu.get(h) is not None]
    fleet = sum(b) / len(b) if b else None
    f = lambda x: "-" if x is None else f"{x:.1f}"
    path = os.path.join(L, "UTIL-HOURLY.tsv")
    hdr = "\t".join(["ts", "fleet"] + BUILD + [HUB, "waiters"])
    if not os.path.exists(path):
        open(path, "w").write(hdr + "\n")
    ts = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(now or time.time()))
    open(path, "a").write("\t".join([ts, f(fleet)] + [f(cpu.get(h)) for h in BUILD + [HUB]] + [str(waiters)]) + "\n")
    rows = read_rows(path)
    fl = os.path.join(L, "FLEET-UTIL-FLAG.txt")
    if flag(rows, thr):
        msg = f"FLAG {ts}Z fleet CPU < {thr:.0f}% for 2 consecutive hourly samples ({rows[-2]['fleet']:.0f}%, {rows[-1]['fleet']:.0f}%), queued waiters {waiters}: COORD push idle-fill / launch lanes"
        open(fl, "w").write(msg + "\n")
        open(os.path.join(L, "posts", "FLEET-UTIL.md"), "a").write("- " + msg + "\n")
        return msg
    if os.path.exists(fl):
        os.remove(fl)
    return f"{ts}Z fleet {f(fleet)}% waiters {waiters}"


def daily(day=None):
    rows = read_rows(os.path.join(L, "UTIL-HOURLY.tsv"))
    day = day or time.strftime("%Y-%m-%d", time.gmtime(time.time() - 86400))
    line = daily_line([r for r in rows if r["day"] == day], day)
    open(os.path.join(L, "posts", "FLEET-UTIL.md"), "a").write(line + "\n")
    return line


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["hourly", "daily"])
    ap.add_argument("--thr", type=float, default=70.0)
    ap.add_argument("--day")
    a = ap.parse_args(argv)
    print(hourly(a.thr) if a.cmd == "hourly" else daily(a.day))
    return 0


if __name__ == "__main__":
    sys.exit(main())
