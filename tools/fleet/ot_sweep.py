#!/usr/bin/env python3
"""ot_sweep: OWNER 12-06 (hosts being terminated): every job folder is archived (best effort, elsewhere), deleted, or used by a RUNNING process / container.
No selector, age, keep, lease, listing or signed rule.  This sweep deletes every entry one level below each lane dir of the scratch claude roots
(and the lane dir itself once empty) unless ot_delete_guard.refuse (running-only) says a live process / container uses it.
Infrastructure dirs (the runtime snapshots the units run from, hub coordination, job spool, archive spool) are not job folders and are skipped.
Dry unless --apply.  usage: ot_sweep.py [--roots R1,R2] [--max-seconds N] [--log F] [--apply]"""
import argparse, glob, json, os, shutil, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G
import pre_delete_export as PX

INFRA = {"rt", "rt-data", "hub-coord", "autopilot", "ot-jobs", "ot-job-failed-logs", "_ot_autoclean_ctl", "signed-keep", "fleet-ops-r", ".push-tmp", "lost+found"}


def free_gb(p):
    st = os.statvfs(p)
    return st.f_bavail * st.f_frsize / 2**30


def rm(t):
    subprocess.run(["find", t, "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=False, stderr=subprocess.DEVNULL)
    if os.path.isdir(t) and not os.path.islink(t):
        shutil.rmtree(t)
    else:
        os.unlink(t)


def roots_default():
    seen, out = set(), []
    for r in sorted(glob.glob("/srv/opentallas-scratch*/claude")):
        rp = os.path.realpath(r)
        if rp not in seen:
            seen.add(rp); out.append(r)
    return out


def run(a):
    t0 = time.time()
    roots = [r for r in a.roots.split(",") if r] or roots_default()
    log = open(a.log, "a") if a.log else None
    tot = {"deleted": 0, "refused": 0, "failed": 0}
    free0 = {r: free_gb(r) for r in roots}
    for r in roots:
        for lane in sorted(os.listdir(r)):
            lp = os.path.join(r, lane)
            if lane in INFRA or not os.path.isdir(lp) or os.path.islink(lp):
                continue
            for c in sorted(os.listdir(lp)):
                if time.time() - t0 > a.max_seconds:
                    break
                cp = os.path.join(lp, c)
                why = G.refuse(cp)
                if why:
                    tot["refused"] += 1
                    continue
                if not a.apply:
                    tot["deleted"] += 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp, "dry": True}) + "\n")
                    continue
                PX.record(cp)            # <= 60 s, never blocks the delete
                try:
                    rm(cp)
                    tot["deleted"] += 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp}) + "\n")
                except OSError as e:
                    tot["failed"] += 1
                    print("FAILED %s: %s" % (cp, e), file=sys.stderr)
            try:
                os.rmdir(lp) if a.apply else None       # only when empty
            except OSError:
                pass
    freed = round(sum(free_gb(r) - free0[r] for r in {os.path.realpath(x): x for x in roots}.values()), 1)
    s = {"t": int(time.time()), "summary": True, "applied": bool(a.apply), "freed_gb": freed, **tot, "seconds": int(time.time() - t0)}
    if log:
        log.write(json.dumps(s) + "\n")
    print(json.dumps(s))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--roots", default="")
    ap.add_argument("--max-seconds", type=int, default=3000)
    ap.add_argument("--log", default="")
    ap.add_argument("--apply", action="store_true")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
