#!/usr/bin/env python3
"""stage2_scan.py -- AUTO-CLOSE: put every routed kit of THIS host into the stage-2 queue (stage2_queue.sh -> stage2_close.py).

run_kit.sh queues stage 2 itself after the stage-1 record, but only in kits generated after main d72bb95e9ea (12-06).  This scan picks up
every other routed kit that still has its database: kits generated before, private / lane kits, restored capsules.  Run it per host
(timer or by hand); it starts nothing heavy itself: each queued holder yields to stage 1 for memory and lets the kit go at 85 % disk.

  stage2_scan.py [--root DIR ...] [--dry] [--max N] [--depth 14]

A kit qualifies when it has  KIT/config.mk  and  KIT/run/results/<platform>/<design>/base/{6_final.odb | 5_route.odb}  and
  * no KIT/s2close/S2CLOSE.json (stage 2 already ran on this database) and no live stage2_queue.sh / stage2_close.py of this kit,
  * its newest signoff.json is not SIGNED (nothing to close),
  * it is not a test / gate scratch tree (pytest, popen-gw, mq-gate, GATE-HOLES, /tmp/) or a hand arm of the AUTO-CLOSE lane.
Prints one line per kit: QUEUED / SKIP <reason>.  Exit 0.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = re.compile(r"(pytest|popen-gw|/AUTO-CLOSE/|/mq-gate/|/mq1/|GATE-HOLES|/tmp/|/tmp[a-z0-9_]{6,}/|\.push-tmp|/lanes-wt/|/PG-AUDIT/|/FLEET-TRIAGE/|/SIGN-QC-HEAD/pin/)")
DEFAULT_ROOTS = ("/srv/opentallas-scratch2/claude", "/srv/opentallas-scratch3/claude", "/srv/opentallas-scratch/claude")


def kit_of(odb):
    """KIT of KIT/run/results/<platform>/<design>/base/<db>.odb, else None"""
    p = os.path.abspath(odb).split(os.sep)
    if len(p) < 8 or p[-2] != "base" or p[-5] != "results" or p[-6] != "run":
        return None
    return os.sep.join(p[:-6])


def newest_verdict(kit):
    c = sorted(glob.glob(os.path.join(kit, "signoff*", "signoff.json")), key=os.path.getmtime)
    if not c:
        return None
    try:
        return json.load(open(c[-1])).get("verdict")
    except (OSError, ValueError):
        return None


def requeue_killed(kit, max_tries=2):
    """a finished stage-2 result whose incremental route was killed (no verdict of the step) is not a result: move it aside so the kit
    is queued again (at most max_tries times; never when any s2close* of the kit already passed)"""
    cur = os.path.join(kit, "s2close", "S2CLOSE.json")
    try:
        j = json.load(open(cur))
    except (OSError, ValueError):
        return False
    for f in glob.glob(os.path.join(kit, "s2close*", "S2CLOSE.json")):
        try:
            if (json.load(open(f)).get("final") or {}).get("passed"):
                return False
        except (OSError, ValueError):
            pass
    killed = False
    for st in j.get("steps", []):
        if not str(st.get("eco_why", "")).startswith("incremental route failed"):
            continue
        for log in glob.glob(os.path.join(kit, "s2close", "i%s_%s*" % (st.get("iter"), st.get("step")), "eco", "ins", "route.log")):
            tail = open(log, errors="replace").read()[-4000:]
            killed |= not any(k in tail for k in ("[ERROR", "Error:", "OT_HEI_ROUTE_DONE"))
    n = len(glob.glob(os.path.join(kit, "s2close_killed*")))
    if not killed or n >= max_tries:
        return False
    os.rename(os.path.join(kit, "s2close"), os.path.join(kit, "s2close_killed%d" % (n + 1)))
    return True


def load_signed_units(path):
    """B7 LAUNCH-PREFLIGHT (COORD 12-11): unit names marked signed=yes in a STAGE1-TALLY.tsv-shaped file
    (tools/autopilot/stage1_tally.py: header row, then 'die\tunit\tkind\tstage1\tbasis\tsigned\t...').  A unit can
    have more than one kit (retries, private arms, superseding builds); stage2_scan's own per-kit SIGNED check
    (decide()'s `verdict` arg) only sees THIS kit's newest signoff.json, so a sibling kit of an already-signed unit was
    still queued for stage 2 -- wasted close/ECO work on a unit that already counts.  Fails open: a missing or
    malformed tally returns an empty set (never blocks the existing per-kit check), and any row shape mismatch is
    skipped, not raised."""
    out = set()
    try:
        lines = open(path, errors="replace").read().splitlines()
    except OSError:
        return out
    header = None
    for ln in lines:
        if not ln.strip() or ln.startswith("#"):
            continue
        cols = ln.split("\t")
        if header is None:
            header = cols
            continue
        if len(cols) != len(header):
            continue
        row = dict(zip(header, cols))
        if row.get("signed", "").strip().lower() == "yes" and row.get("unit", "").strip():
            out.add(row["unit"].strip())
    return out


def decide(kit, has_cfg, done, verdict, live, signed_units=None):
    """pure: (queue?, reason)"""
    if SCRATCH.search(kit + "/"):
        return False, "test / gate scratch tree"
    if "/ot_s81_spine_" in kit + "/":
        return False, "spine of the shelved tile composition: not a counted unit (COORD 12-07)"
    if not has_cfg:
        return False, "no config.mk (not a kit)"
    if done:
        return False, "stage 2 already ran (s2close/S2CLOSE.json)"
    if live:
        return False, "stage 2 already queued or running"
    if verdict == "SIGNED":
        return False, "newest sign-off is SIGNED"
    if signed_units and os.path.basename(kit.rstrip("/")) in signed_units:
        return False, "unit already signed off elsewhere (STAGE1-TALLY)"
    return True, "routed, not signed off"


def live_kits(ps_text):
    """kit dirs named by a running stage2_queue.sh / stage2_close.py command line"""
    out = set()
    for ln in ps_text.splitlines():
        m = re.search(r"stage2_queue\.sh\s+(\S+)", ln) or re.search(r"stage2_close\.py\s+run\b.*?--kit\s+(\S+)", ln)
        if m:
            out.add(os.path.abspath(m.group(1)))
    return out


def find_routed(root, depth):
    try:
        o = subprocess.run(["find", root, "-maxdepth", str(depth), "-type", "f", "(", "-name", "6_final.odb", "-o", "-name", "5_route.odb", ")",
                            "-size", "+1024k", "-path", "*/run/results/*/*/base/*"], capture_output=True, text=True, timeout=1800).stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    return sorted({k for k in (kit_of(x) for x in o.splitlines()) if k})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", action="append"); ap.add_argument("--dry", action="store_true")
    ap.add_argument("--max", type=int, default=10 ** 6); ap.add_argument("--depth", type=int, default=14)
    ap.add_argument("--signed-tally", help="STAGE1-TALLY.tsv-shaped file: skip any kit of a unit already signed=yes there")
    a = ap.parse_args(argv)
    signed_units = load_signed_units(a.signed_tally) if a.signed_tally else set()
    live = live_kits(subprocess.run(["ps", "-eo", "args"], capture_output=True, text=True).stdout)
    n = 0
    for root in (a.root or [r for r in DEFAULT_ROOTS if os.path.isdir(r)]):
        for kit in find_routed(root, a.depth):
            if os.path.exists(os.path.join(kit, ".no_stage2")):
                print("SKIP %s: dropped from stage 2 (.no_stage2)" % kit, flush=True)
                continue
            if not a.dry and kit not in live and requeue_killed(kit):
                print("REQUEUE %s: the last stage-2 route was killed" % kit, flush=True)
            ok, why = decide(kit, os.path.isfile(os.path.join(kit, "config.mk")), os.path.isfile(os.path.join(kit, "s2close", "S2CLOSE.json")),
                             newest_verdict(kit), kit in live, signed_units)
            if ok and n >= a.max:
                ok, why = False, "over --max"
            if ok and not a.dry:
                log = open(os.path.join(kit, "s2close.queue.log"), "a")
                subprocess.Popen(["setsid", "bash", os.path.join(HERE, "stage2_queue.sh"), kit], stdout=log, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, cwd=kit)
            n += ok
            print("%s %s: %s" % ("QUEUED" if ok and not a.dry else "WOULD-QUEUE" if ok else "SKIP", kit, why), flush=True)
    if n and not a.dry:
        import time
        time.sleep(5)          # each holder moves into its own scope first (a timer service kills what is left in its cgroup at exit)
    print("STAGE2-SCAN %s %d kit(s)" % ("would queue" if a.dry else "queued", n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
