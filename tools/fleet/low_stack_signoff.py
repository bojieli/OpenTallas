#!/usr/bin/env python3
"""LAYER-DEFAULT 12-17, COORD ruling (owner-exception class created by COORD for sign-off): a stage-2 sign-off fork of an ALREADY ROUTED unit may route on the kit's own
below-M9 stack.  The launcher that builds the fork (die_plan/stage2_close.py) asks grant():

  - the source kit must hold a routed database (a local check of the kit's own result files: 6_final.odb / 5_2_route.odb / 5_route.odb, non-empty; unreadable = no);
  - the fork must be a stage-2 job (stage == 2: the cts fork or the stage-2 stages), never a fresh stage-1 route;
  - the source kit must really be below M9 (otherwise there is nothing to except and nothing to count).

If all hold it returns the environment OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON='stage2 sign-off of counted routed unit <unit> (source <kit>)' for the fork's
launcher process (ot_m12_hold reads it at ot-run admission), and records the same reason in the FORK's stack_ceiling.json (low_stack_reason; the in-job CEILING-GUARD of
run_kit.sh reads that), and record() appends one line to the hub-readable list lanes/LOW-STACK-SIGNOFF.tsv (time, unit, kit, fork, host, reason) through the coord's
post.sh (the same writer progress_watch uses for its TSV), so the owner sees how many low-stack sign-offs ran.  Nothing else sets this reason: a fork command queued
without the launcher's environment is held like any other route; a fresh stage-1 route of the same kit is held.  Never raises."""
import glob
import json
import os
import shlex
import socket
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

REASON_FMT = "stage2 sign-off of counted routed unit %s (source %s)"
ROUTED_DB = ("run/results/asap7/*/base/6_final.odb", "run/results/asap7/*/base/5_2_route.odb", "run/results/asap7/*/base/5_route.odb")
LEDGER = "lanes/LOW-STACK-SIGNOFF.tsv"
COLS = ("time", "unit", "kit", "fork", "host", "reason")


def routed_database(kit):
    """True when the kit itself holds a non-empty routed database (local files only; any error = False, fail closed)"""
    try:
        return any(os.path.getsize(f) > 0 for p in ROUTED_DB for f in glob.glob(os.path.join(glob.escape(str(kit)), p)))
    except OSError:
        return False


def below_m9(kit):
    """True when the kit's own config.mk gives an effective signal ceiling below M9 (unreadable or no text = False: nothing to except)"""
    try:
        import ot_m12_hold as H
        with open(os.path.join(str(kit), "config.mk"), errors="replace") as fh:
            eff = H.effective_ceiling(fh.read())[0]
        return bool(eff) and eff < H.FREE_TOP
    except Exception:
        return False


def grant(kit, unit, stage):
    """-> {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": reason} for a stage-2 fork of a routed below-M9 kit, else {}"""
    try:
        if int(stage) != 2 or not unit or not routed_database(kit) or not below_m9(kit):
            return {}
    except (TypeError, ValueError):
        return {}
    return {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON_FMT % (unit, kit)}


def write_fork_receipt(fkit, reason):
    """the fork's own stack_ceiling.json carries the reason (replaced, never edited in place: the fork's files are hard links of the source's)"""
    p = os.path.join(str(fkit), "stack_ceiling.json")
    try:
        try:
            with open(p) as fh:
                rec = json.load(fh)
            rec = rec if isinstance(rec, dict) else {}
        except (OSError, ValueError):
            rec = {}
        rec["low_stack_reason"] = reason
        rec["stage2_signoff_exception"] = True
        if os.path.lexists(p):
            os.unlink(p)
        with open(p, "w") as fh:
            json.dump(rec, fh, indent=1)
            fh.write("\n")
        return True
    except OSError:
        return False


def _row(unit, kit, fork, host, reason, now):
    return "\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in (time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now)), unit, kit, fork, host, reason))


def record(unit, kit, fork, reason, host=None, now=None, coord=None, run=subprocess.run):
    """append one row to <coord>/lanes/LOW-STACK-SIGNOFF.tsv (this host when it has ~/coord/lanes, else over ssh on the hub, OT_STATUS_HUB default intel2) and post it with
    post.sh.  -> where it was written ('local' / the hub name) or '' when it could not be (the caller then keeps a copy beside the fork and says so).  Never raises."""
    host = host or socket.gethostname()
    now = time.time() if now is None else now
    row = _row(unit, kit, fork, host, reason, now)
    head = "\t".join(COLS)
    coord = coord or os.environ.get("COORD_DIR") or os.path.expanduser("~/coord")
    post_text = "LOW-STACK-SIGNOFF %s %s on %s: %s" % (unit, kit, host, reason)
    try:
        if os.path.isdir(os.path.join(coord, "lanes")):
            path = os.path.join(coord, LEDGER)
            new = not os.path.exists(path)
            with open(path, "a") as fh:
                if new:
                    fh.write(head + "\n")
                fh.write(row + "\n")
            post = os.path.join(coord, "bin", "post.sh")
            if os.path.exists(post):
                run(["bash", post, "LOW-STACK-SIGNOFF", post_text, LEDGER], capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
            return "local"
        hub = os.environ.get("OT_STATUS_HUB", "intel2")
        script = ("mkdir -p ~/coord/lanes && f=~/coord/%s && { [ -s \"$f\" ] || printf '%%s\\n' %s >> \"$f\"; } && cat >> \"$f\" && "
                  "{ bash ~/coord/bin/post.sh LOW-STACK-SIGNOFF %s %s || true; }" % (LEDGER, shlex.quote(head), shlex.quote(post_text), LEDGER))
        r = run(["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", hub, script], input=row + "\n", capture_output=True, text=True, timeout=180)
        return hub if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""
