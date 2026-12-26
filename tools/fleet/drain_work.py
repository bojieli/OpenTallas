#!/usr/bin/env python3
"""DRAIN-WORK 12-25 (COORD; S81-LINT, S81-CAPC5R, QC-REBUILD-B): is the job's folder work that already ran on this host?

A host below its disk limit takes no new work, but work already there goes on.  "Already there" was: the folder exists and holds something.  A lane that made its
folder a minute earlier passed (S81-LINT, epyc10, 12-26 03:07 UTC: mkdir, then admitted at 133 of 150 GB).  Now one of these must hold for the folder, or for the kit it lies in:

  step   a job that ot-run admitted in it before has finished with exit 0, or wrote a stage database (N_*.odb below results/) after it started
  old    the folder is older than the moment the disk fell below the limit (disk_rate.py writes that moment every 10 minutes); without a fresh entry this does not count

In both cases the folder must hold a result.  Logs, scripts, ot-run's own job file and empty files are none (FLEET, intel2, 12-25 20:49 PST: mkdir, the log opened in
it, then ot-run: admitted at 116 of 140 GB).

ot-run sends this file to the host:  python3 -I - DIR < drain_work.py    prints "YES why" / "NO why"
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

STATE = "~/.local/state/ot-run/steps"            # one file per folder: "<start epoch> <end epoch> <exit code>" per admitted job, written by ot-run's wrapper on the host
LOW = "~/.local/state/disk_low_since"            # "<disk> <since epoch> <checked epoch>" per disk below its limit
LOW_FRESH_S = 3600
KIT_FILES = ("config.mk", "run_kit.sh")
UP = 3
STEP = re.compile(r"^[1-6]_.*\.odb(\.zst)?$")

NO_RESULT = re.compile(r"(\.(log|out|err|sh|py|tcl|pid|stop)|^ot-run\.job\.json.*|^nohup\..*)$")


def key(d):
    return hashlib.sha256(os.path.normpath(d).encode()).hexdigest()[:32]


def record_sh(d):
    """the end of the wrapper's line on the host: one record per admitted job (the start is taken from bash's SECONDS)"""
    f = "$HOME/" + STATE[2:]
    return 'mkdir -p "%s" 2>/dev/null; _dwt=$(date +%%s); echo "$((_dwt-SECONDS)) $_dwt $rc" >> "%s/%s" 2>/dev/null;' % (f, f, key(d))


def jobs(d):
    """[(start, exit code or None)] of the jobs admitted in d"""
    out = []
    try:
        for ln in open(os.path.join(os.path.expanduser(STATE), key(d))):
            p = ln.split()
            if len(p) == 3 and p[0].isdigit() and p[2] != "75":          # 75: never admitted
                out.append((int(p[0]), int(p[2])))
    except (OSError, ValueError):
        pass
    try:
        j = json.load(open(os.path.join(d, "ot-run.job.json")))
        out.append((int(time.mktime(time.strptime(j["started"], "%Y-%m-%dT%H:%M:%SZ")) - time.timezone), None))
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return out


def birth(d):
    try:
        return int(subprocess.run(["stat", "-c", "%W", d], capture_output=True, text=True).stdout)
    except (OSError, ValueError):
        return 0


def newest_step(d, limit=20000):
    """(mtime, path) of the newest stage database below d"""
    best, n = (0, ""), 0
    for dp, dn, fn in os.walk(d):
        n += 1
        if n > limit:
            break
        if "results" not in dp.split(os.sep):
            continue
        for f in fn:
            if STEP.match(f):
                p = os.path.join(dp, f)
                try:
                    best = max(best, (os.lstat(p).st_mtime, p))
                except OSError:
                    pass
    return best


def low_since(d, now):
    """the moment the disk of d fell below the limit; None = unknown"""
    try:
        rows = [ln.split() for ln in open(os.path.expanduser(LOW))]
    except OSError:
        return None
    for p in rows:
        if len(p) == 3 and p[1].isdigit() and p[2].isdigit() and now - int(p[2]) <= LOW_FRESH_S:
            try:
                if os.stat(p[0]).st_dev == os.stat(d).st_dev:
                    return int(p[1])
            except OSError:
                pass
    return None


def has_result(d, limit=20000):
    """a file that a job can have produced lies in d"""
    n = 0
    for dp, _dn, fn in os.walk(d):
        for f in fn:
            n += 1
            if n > limit:                                    # that many files are no fresh folder
                return True
            if not NO_RESULT.search(f):
                try:
                    if os.lstat(os.path.join(dp, f)).st_size:
                        return True
                except OSError:
                    pass
    return False


def one(d, now):
    if not has_result(d):
        return False, "the folder holds only logs, scripts or empty files"
    born = birth(d)
    since = low_since(d, now)
    if born and since and born < since:
        return True, "the folder is older than the disk's fall below its limit"
    js = [j for j in jobs(d) if j[0] >= born - 60]          # a record from before the folder's birth belongs to an earlier folder of that name
    if any(rc == 0 for _s, rc in js):
        return True, "an admitted job has finished here"
    if js:
        t, p = newest_step(d)
        if t > min(s for s, _rc in js):
            return True, "an admitted job wrote " + os.path.basename(p) + " here"
    if js:
        return False, "no admitted job finished a step here"
    return False, "no job was admitted here before" + ("" if since else ", and it is not known since when the disk is below its limit")


def check(d, now=None):
    now = time.time() if now is None else now
    d = os.path.normpath(d)
    if not os.path.isdir(d) or not os.listdir(d):
        return False, "the folder does not exist or is empty"
    ok, why = one(d, now)
    p = d
    for _ in range(UP):
        if ok:
            break
        p = os.path.dirname(p)
        if any(os.path.isfile(os.path.join(p, f)) for f in KIT_FILES):
            ok, w = one(p, now)
            why = "its kit %s: %s" % (p, w) if ok else why
    return ok, why


if __name__ == "__main__":
    r = check(sys.argv[1])
    print("YES" if r[0] else "NO", r[1])
