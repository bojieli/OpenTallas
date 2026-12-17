#!/usr/bin/env python3
"""LAYER-DEFAULT 12-17, COORD ruling (owner-exception class created by COORD for sign-off): a stage-2 sign-off fork of an ALREADY ROUTED unit may route on the kit's own
below-M9 stack.  The launcher that builds the fork (die_plan/stage2_close.py) asks grant():

  - the source kit must hold a routed database, judged on the kit's own files only: a 6_final.odb or 5_2_route.odb that is a regular file (no symlink, and its real path
    stays inside the kit), at least MIN_DB_BYTES, dated after 2001 and NEWER than the kit's own config.mk (the route came after the kit was generated), together with a
    stage-1 record (stage1*/signoff.json, tier ROUTED: the record stage1_resume --stage 2 demands anyway); a lone 5_route.odb does not count.  Unreadable = no.
    NOT checkable here: that the database is the one of THIS config.mk's run (no hash of it is recorded), nor that the unit is "counted" in the owner's sense;
  - the fork must be a stage-2 job (stage == 2: the cts fork or the stage-2 stages), never a fresh stage-1 route;
  - the source kit must really be below M9 (otherwise there is nothing to except and nothing to count).

If all hold it returns the environment OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON='stage2 sign-off of counted routed unit <unit> (source <kit>)' for the fork's
launcher process (ot_m12_hold reads it at ot-run admission), and writes the reason into the FORK's stack_ceiling.json as low_stack_reason WITH a scope
(low_stack_scope = {scope: stage2, path: FORK}): the hold honours that receipt only for that exact path and only for an `OT_STAGE=2 ... run_kit_stage1.sh` command; the
in-job CEILING-GUARD of run_kit.sh honours it only under OT_STAGE=2 on that path.  record() appends one line to the hub-readable list lanes/LOW-STACK-SIGNOFF.tsv (time,
unit, kit, fork, host, reason): on the hub itself (a coord with bin/post.sh) directly, from any other host over ssh to the hub (the way ot_status posts); when the hub
cannot be reached it returns '' and the caller keeps the row beside the fork and says so.  Nothing else sets this reason: a fork command queued without the launcher's
environment, a route / finish / stage-1 resume of the fork, or a copy of the fork directory is held.  Never raises."""
import fcntl
import glob
import json
import os
import shlex
import socket
import stat
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

REASON_FMT = "stage2 sign-off of counted routed unit %s (source %s)"
ROUTED_DB = ("run/results/asap7/*/base/6_final.odb", "run/results/asap7/*/base/5_2_route.odb")
MIN_DB_BYTES = 64 << 10                 # a routed database of any real kit is megabytes; a stub is not a route
OLDEST_MTIME = 978307200                # 2001-01-01: a 1970-dated file is a copy artefact, not a route
LEDGER = "lanes/LOW-STACK-SIGNOFF.tsv"
COLS = ("time", "unit", "kit", "fork", "host", "reason")


def stage1_record(kit):
    for p in glob.glob(os.path.join(glob.escape(str(kit)), "stage1*", "signoff.json")):
        try:
            with open(p) as fh:
                if json.load(fh).get("tier") == "ROUTED":
                    return True
        except (OSError, ValueError, AttributeError):
            pass
    return False


def routed_database(kit):
    """True when the kit itself holds a routed database that passes the checks in the module text (local files only; any error = False, fail closed)"""
    try:
        root = os.path.realpath(str(kit))
        cfg = os.stat(os.path.join(root, "config.mk")).st_mtime
        if not stage1_record(root):
            return False
        for pat in ROUTED_DB:
            for f in glob.glob(os.path.join(glob.escape(root), pat)):
                try:
                    st = os.lstat(f)
                    if (stat.S_ISREG(st.st_mode) and st.st_size >= MIN_DB_BYTES and st.st_mtime >= OLDEST_MTIME and st.st_mtime > cfg
                            and os.path.realpath(f).startswith(root + os.sep)):
                        return True
                except OSError:
                    continue
        return False
    except Exception:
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
    """the fork's own stack_ceiling.json carries the reason, scoped to this path and to stage 2 (replaced, never edited in place: the fork's files are hard links of the
    source's)"""
    p = os.path.join(str(fkit), "stack_ceiling.json")
    try:
        try:
            with open(p) as fh:
                rec = json.load(fh)
            rec = rec if isinstance(rec, dict) else {}
        except (OSError, ValueError):
            rec = {}
        rec["low_stack_reason"] = reason
        rec["low_stack_scope"] = {"scope": "stage2", "path": str(fkit)}
        if os.path.lexists(p):
            os.unlink(p)
        with open(p, "w") as fh:
            json.dump(rec, fh, indent=1)
            fh.write("\n")
        return True
    except OSError:
        return False


def clean(x):
    """one TSV cell: no tab / newline, and text that any encoding can write (a non-UTF-8 kit name arrives as lone surrogates: written as \\udcXX)"""
    return str(x).replace("\t", " ").replace("\r", " ").replace("\n", " ").encode("utf-8", "backslashreplace").decode("utf-8")


def _row(unit, kit, fork, host, reason, now):
    return "\t".join(clean(x) for x in (time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now)), unit, kit, fork, host, reason))


def append_rows_locked(path, rows, head, dedupe=True):
    """append rows to the hub list under an exclusive flock on <list>.lock, RE-READING the list under the lock (so a concurrent writer's rows are seen): -> the rows appended.
    The header is written when the list is missing or empty; a list that lacks its final newline gets one first.  dedupe=True skips a row that is already a line of the list
    (exact text); the list is read as bytes and decoded with errors='replace' (a stray non-UTF-8 byte never stops the writer)"""
    with open(path + ".lock", "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            try:
                with open(path, "rb") as fh:
                    raw = fh.read()
            except FileNotFoundError:
                raw = b""
            have = set(raw.decode("utf-8", "replace").splitlines())
            fresh = []
            for r in rows:
                if dedupe and r in have:
                    continue
                have.add(r)
                fresh.append(r)
            if not fresh:
                return []
            data = b""
            if not raw:
                data += (head + "\n").encode("utf-8", "backslashreplace")
            elif not raw.endswith(b"\n"):
                data += b"\n"
            data += "".join(r + "\n" for r in fresh).encode("utf-8", "backslashreplace")
            with open(path, "ab") as fh:
                fh.write(data)
            return fresh
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)


def record(unit, kit, fork, reason, host=None, now=None, coord=None, run=subprocess.run):
    """append one row to lanes/LOW-STACK-SIGNOFF.tsv and post it with post.sh.  A coord counts as the hub only when it has bin/post.sh (a stray ~/coord/lanes on a build host
    is not the hub: hub reads never see it): then the row is written there, else it is sent to the hub over ssh (OT_STATUS_HUB, default intel2).
    -> 'local' (this host is the hub) / the hub name / '' when it could not be written: the caller keeps the row beside the fork and says so.  Never raises."""
    try:
        host = host or socket.gethostname()
        now = time.time() if now is None else now
        row = _row(unit, kit, fork, host, reason, now)
        head = "\t".join(COLS)
        coord = coord or os.environ.get("COORD_DIR") or os.path.expanduser("~/coord")
        post_text = clean("LOW-STACK-SIGNOFF %s %s on %s: %s" % (unit, kit, host, reason))
        post = os.path.join(coord, "bin", "post.sh")
        if os.path.isdir(os.path.join(coord, "lanes")) and os.path.isfile(post):
            append_rows_locked(os.path.join(coord, LEDGER), [row], head, dedupe=False)
            run(["bash", post, "LOW-STACK-SIGNOFF", post_text, LEDGER], capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
            return "local"
        hub = os.environ.get("OT_STATUS_HUB", "intel2")
        script = ("mkdir -p ~/coord/lanes && f=~/coord/%s && { [ -s \"$f\" ] || printf '%%s\\n' %s >> \"$f\"; } && cat >> \"$f\" && "
                  "{ bash ~/coord/bin/post.sh LOW-STACK-SIGNOFF %s %s || true; }" % (LEDGER, shlex.quote(head), shlex.quote(post_text), LEDGER))
        r = run(["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", hub, script], input=row + "\n", capture_output=True, text=True, timeout=180)
        return hub if r.returncode == 0 else ""
    except Exception:
        return ""
