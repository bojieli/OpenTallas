#!/usr/bin/env python3
"""GRT-REPAIRS 12-25 (COORD; HEAD-REBUILD hd_lep0N_9g, QC-REBUILD-A sle_ctl): the two repairs after the global route run once per global route.

run_kit.sh runs the TT setup repair (tt_setup_repair.tcl, grt mode) and the hold repair after it (hold_after_tt.sh) for every goal grt / route / finish.  A start that reuses the
finished 5_1_grt.odb ran both again: one more complete global route (1 h 40 min on hd_lep0N, result thrown away), and a changed 5_1_grt.odb under a finished detailed route.

  done KIT    exit 0 when K/grt_repairs.json names exactly the 5_1_grt.odb on disk, the same steps as are switched on now, and this start reuses that global route
              (resume.json starts at route or finish); 1 otherwise, with the reason: the runner then repairs as before
  mark KIT    called by the runner after the steps: the sha256 of 5_1_grt.odb and what the steps said.  Only when each step ended with its decision (keep, or restore by the rule);
              after a crash or an interruption there is no record, and the next start repairs again
  adopt KIT --why TEXT [--changed-after]
              one record for a kit whose repairs ran before this file existed: only when its own logs show that both finished after the clock tree database was written, and
              5_1_grt.odb is the database the hold step left (its copy 5_1_grt_pre_hat.odb after a RESTORE).  --changed-after: 5_1_grt.odb was changed on purpose afterwards (blockages);
              both shas and the reason are recorded
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import time

SCHEMA, NAME = "opentallas.grt_repairs.v1", "grt_repairs.json"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def text(p):
    try:
        with open(p, errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def base(k):
    b = glob.glob(os.path.join(k, "run", "results", "asap7", "*", "base"))
    if len(b) != 1:
        raise ValueError(f"{len(b)} results folders")
    return b[0]


def steps(k):
    """the steps the runner would run now (the conditions of run_kit.sh)"""
    if not re.match(r"(grt|both)", text(os.path.join(k, "tt_setup_repair.on"))):
        return []
    out = ["tt_setup_repair"] if os.path.isfile(os.path.join(k, "tt_setup_repair.tcl")) else []
    if os.path.isfile(os.path.join(k, "hold_after_tt.sh")) and re.search(r"^export OT_HOLD_AFTER_TT = 1", text(os.path.join(k, "config.mk")), re.M):
        out.append("hold_after_tt")
    return out


def last(k, name, start):
    r = [ln for ln in text(os.path.join(k, name)).splitlines() if ln.startswith(start)]
    return r[-1][:300] if r else ""


def decided(k, s, since):
    """both steps ended with a decision (keep or restore by the rule), and every log of it was written at or after `since`: {step: its line}; ValueError otherwise, so that a crash or
    an interruption is tried again.  Nothing clears the logs of an earlier start, so they are no proof by themselves (PR-REVIEW #1506)."""
    j = lambda n: os.path.join(k, n)
    mt = lambda n: os.path.getmtime(j(n)) if os.path.isfile(j(n)) else 0
    tt = last(k, "tt_setup_keep.log", "OT_TT_SETUP_KEEP ")
    if not tt or not since <= mt("tt_setup_measure_grt.log") <= mt("tt_setup_keep.log") + 1:
        raise ValueError("the setup repair did not end with a decision on this global route")
    out = {"tt_setup_repair": tt}
    if "hold_after_tt" in s:
        h = last(k, "hold_after_tt.log", "OT_HOLD_AFTER_TT ")
        if not re.match(r"OT_HOLD_AFTER_TT (KEEP re-repaired|RESTORE keep script rc 1\b)", h):
            raise ValueError(f"the hold repair after it did not end with a decision: {h or 'no line'}")
        if mt("hold_after_tt.log") + 1 < mt("tt_setup_keep.log"):
            raise ValueError("the hold repair ran before the last setup repair")
        out["hold_after_tt"] = h
    return out


def write(k, rec):
    p = os.path.join(k, NAME)
    with open(p + ".tmp", "w") as f:
        json.dump(rec, f, indent=1)
    os.replace(p + ".tmp", p)
    return rec


def done(k):
    """-> the record, or ValueError with the reason why the repairs have to run"""
    want = steps(k)
    if not want:
        raise ValueError("no repair is switched on")
    try:
        with open(os.path.join(k, NAME)) as f:
            r = json.load(f)
        with open(os.path.join(k, "resume.json")) as f:
            start = json.load(f).get("start")
    except (OSError, ValueError) as e:
        raise ValueError(f"no record or no resume plan ({os.path.basename(str(getattr(e, 'filename', '') or 'unreadable'))})")
    if start not in ("route", "finish"):
        raise ValueError(f"this start makes the global route again (start {start})")
    if r.get("schema") != SCHEMA or r.get("steps") != want:
        raise ValueError(f"the record names the steps {r.get('steps')}, switched on are {want}")
    if sha(os.path.join(base(k), "5_1_grt.odb")) != r.get("grt_sha256"):
        raise ValueError("5_1_grt.odb is not the one the record names")
    return r


def mark(k, since):
    s = steps(k)
    if not s:
        raise ValueError("no repair is switched on")
    if "tt_setup_repair" not in s:
        raise ValueError("the setup repair is missing from the kit")
    if not since > 0:
        raise ValueError("--since, the time this start began its repairs, is missing")
    said = decided(k, s, since)
    return write(k, {"schema": SCHEMA, "steps": s, "grt_sha256": sha(os.path.join(base(k), "5_1_grt.odb")), "written": time.time(), "by": "run_kit.sh", "said": said})


def adopt(k, why, changed=False):
    if len((why or "").split()) < 4:
        raise ValueError("--why must say who decided it and why")
    s, b = steps(k), base(k)
    if s != ["tt_setup_repair", "hold_after_tt"]:
        raise ValueError(f"adopt needs both repairs switched on, found {s}")
    p, now = os.path.join(k, "5_1_grt_pre_hat.odb"), os.path.join(b, "5_1_grt.odb")
    if not os.path.isfile(p):
        raise ValueError("5_1_grt_pre_hat.odb, the database the setup repair left, is missing")
    said = decided(k, s, os.path.getmtime(p))           # the hold step copied it with its time: the setup repair measured this one, or its logs are older
    t_hold = os.path.getmtime(os.path.join(k, "hold_after_tt.log"))
    if os.path.getmtime(os.path.join(b, "4_cts.odb")) >= os.path.getmtime(os.path.join(k, "tt_setup_measure_grt.log")):
        raise ValueError("4_cts.odb is newer than the setup repair after the global route: the logs belong to an earlier one")
    cur, left = sha(now), None
    if "RESTORE" in said["hold_after_tt"]:
        left = sha(p)
    if changed and os.path.getmtime(now) <= t_hold:
        raise ValueError("--changed-after, but 5_1_grt.odb is not newer than the hold step")
    if not changed and (cur != left if left else os.path.getmtime(now) > t_hold):
        raise ValueError(f"5_1_grt.odb {cur[:12]} is not the database the hold step left{' (' + left[:12] + ')' if left else ''}; changed on purpose: --changed-after")
    return write(k, {"schema": SCHEMA, "steps": s, "grt_sha256": cur, "repaired_sha256": left, "changed_after": bool(changed), "written": time.time(), "by": "adopt", "why": why, "said": said})


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("cmd", choices=("done", "mark", "adopt"))
    a.add_argument("kit")
    a.add_argument("--why", default="")
    a.add_argument("--since", type=float, default=0, help="mark: seconds since 1970 when this start began its repairs; older logs belong to an earlier start")
    a.add_argument("--changed-after", action="store_true")
    n = a.parse_args(argv)
    try:
        r = done(n.kit) if n.cmd == "done" else mark(n.kit, n.since) if n.cmd == "mark" else adopt(n.kit, n.why, n.changed_after)
    except (OSError, ValueError) as e:
        print(f"OT_GRT_REPAIRS {n.cmd} no: {e}")
        return 1
    print(f"OT_GRT_REPAIRS {'SKIP ' + ' + '.join(r['steps']) + ': already done on' if n.cmd == 'done' else 'recorded for'} 5_1_grt.odb {r['grt_sha256'][:12]} ({r['by']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
