#!/usr/bin/env python3
"""backtest.py NPROC [KEY=VALUE ...] -- run demand.py over a back-test directory (the cwd): best_tags.json {tag: {dir, total_ovf, wl}},
out/<tag>[_fp|_fps].txt.gz dumps, log/*.log dump logs, lef/<tag>/*.lef, rpt/<tag>.rpt.gz; writes res/<tag>_<mode>.json.
BT_MODES: db, own, seat (own placer with plan seats), c25/c50/c100 (db blurred)."""
import sys, os, json, glob, subprocess, multiprocessing as mp
R = json.load(open("best_tags.json")) if os.path.exists("best_tags.json") else {}
sets = sys.argv[2:]
SFX = dict(db="", own="_fp", seat="_fps", c10="", c25="", c50="", c100="")
suffix = os.environ.get("BT_SUFFIX", "")
def one(job):
    t, mode = job
    r = R[t]
    case = "out/%s%s.txt.gz" % (t, SFX[mode])
    out = "res%s/%s_%s.json" % (suffix, t, mode)
    if os.path.exists(out):
        return
    cmd = ["python3", "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "demand.py"), case, "--place", "own" if mode in ("own", "seat") else "db", "--passes", "3", "--lef", "lef/" + t,
           "--json", out, "--map", "res%s/%s_%s.map.gz" % (suffix, t, mode)]
    if r["total_ovf"] and os.path.exists("rpt/%s.rpt.gz" % t):
        cmd += ["--congestion", "rpt/%s.rpt.gz" % t]
    if mode[0] == "c":
        cmd += ["--set", "coarse_um=" + mode[1:]]
    for s in sets:
        cmd += ["--set", s]
    p = subprocess.run(cmd, capture_output=True, text=True)
    print(t, mode, p.returncode, p.stderr[-400:] if p.returncode else "", flush=True)
if __name__ == "__main__":
    os.makedirs("res" + suffix, exist_ok=True)
    jobs = []
    for t in R:
        for mode in os.environ.get("BT_MODES", "db,own,seat").split(","):
            f = "out/%s%s.txt.gz" % (t, SFX[mode])
            lg = "log/%s%s.log" % (t, SFX[mode])
            if os.path.exists(f) and os.path.exists(lg) and "OT_DUMP done" in open(lg).read():
                jobs.append((t, mode))
    print(len(jobs), "jobs", flush=True)
    mp.Pool(int(sys.argv[1])).map(one, jobs, chunksize=1)
