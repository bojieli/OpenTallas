#!/usr/bin/env python3
"""keep_markers.py -- KEEP-MARKERS (COORD 12-25): ot-delete refuses a path a keep marker holds, wherever the marker sits.

12-25: 265 paths were deleted below a marker, 22 of them while the marker's date was still running (hub evidence/DISK/DELETED-BELOW-MARKER-1225.tsv): the
check in use looked at the path itself, not at its parents.  Now every ot-delete call looks for .keep* (.keep_stage_odbs too), KEEP*, .ot-keep-until and
.fork.json in the path itself, in every parent up to the scratch root and in everything below a folder.  Any hit refuses and prints marker, date and text.

The one exception is a release per path, on the command line:   ot-delete --release PATH WHO REASON PATH
It is written to the release log before anything is deleted, and it does not count while a date in a marker still runs (the epoch in the first word of
.ot-keep-until, or a date in the text of any marker; a day without a time runs to its end, UTC).  A marker that cannot be read, and a walk that did not
finish, cannot be released: nobody knows what they say.  A release lifts this check only, never a refusal of ot_delete_guard.

The guard itself is unchanged (owner rule 6: only a running process keeps a path); the tools that delete through the guard's module without ot-delete do
not come through here."""
import calendar
import fcntl
import json
import os
import re
import socket
import subprocess
import time

import ot_marker as _om

NAMES = (".keep*", "KEEP*", _om.KEEP_MARK, ".fork.json")
_NAME = re.compile(r"\.keep.*|KEEP.*|\.ot-keep-until|\.fork\.json", re.S)
TRACKED = "/results/rtl/dsrom_recovery_20261004/levers/.keep"      # a file of the repository itself (= ot_delete_guard.TRACKED_KEEP): every source copy carries it
SCRATCH = re.compile(r"/srv/opentallas-scratch[0-9]*")
AGAIN = " (already refused today)"
SCAN_S = float(os.environ.get("OT_KEEP_MARKERS_SCAN_S", "900"))
READ_MAX = 65536
_ISO = re.compile(r"(?<!\d)(20\d\d)-(\d\d)-(\d\d)(?!\d)(?:[T ]+(\d\d):?(\d\d)(?::?(\d\d))?(?:\.\d+)?\s*(Z|UTC|[+-]\d\d:?\d\d)?)?")
_SHORT = re.compile(r"\b(?:until|till|through|thru|to|by|expires?|expiry|bis)\b[\s:=]*(\d\d)-(\d\d)(?![-\d])(?:[T ]+(\d\d):(\d\d))?", re.I)
_EPOCH = re.compile(r"(?<![\d.])(1[6-9]\d{8}|2\d{9})(?!\d)")


def _utc(y, mo, d, h=None, mi=None, s=None, tz=None):
    """epoch seconds, or None for a date that does not exist"""
    y, mo, d = int(y), int(mo), int(d)
    if not (1 <= mo <= 12 and 1 <= d <= calendar.monthrange(y, mo)[1]):
        return None
    if h is None:
        return calendar.timegm((y, mo, d, 23, 59, 59))
    t = calendar.timegm((y, mo, d, int(h), int(mi), int(s or 0)))
    if tz and tz[0] in "+-":
        t -= (1 if tz[0] == "+" else -1) * (int(tz[1:3]) * 3600 + int(tz[-2:]) * 60)
    return t


def latest_date(text, mtime):
    """the latest point in time the marker's text names (epoch, ISO date, 'until 12-28'), or None"""
    out = [float(m[1]) for m in _EPOCH.finditer(text)]
    out += [_utc(*m.groups()) for m in _ISO.finditer(text)]
    for m in _SHORT.finditer(text):
        y = time.gmtime(mtime).tm_year
        t = _utc(y, *m.groups())
        if t is not None and t < mtime - 180 * 86400:                 # 'until 01-05' written in December
            t = _utc(y + 1, *m.groups())
        out.append(t)
    out = [t for t in out if t is not None]
    return max(out) if out else None


def read(path):
    """-> dict(path, mtime, text, until, unreadable) of one marker"""
    st = os.lstat(path)
    r = dict(path=path, mtime=st.st_mtime, text="", until=None, unreadable=None)
    if os.path.isdir(path) and not os.path.islink(path):
        return dict(r, text="(a directory)")
    try:
        with _om.open_regular(path) as f:                              # never blocks on a FIFO
            text = f.read(READ_MAX).decode(errors="replace")
    except OSError as e:
        return dict(r, unreadable=type(e).__name__)
    return dict(r, text=" ".join(text.split()), until=latest_date(text, st.st_mtime))


def is_marker(path):
    return bool(_NAME.fullmatch(os.path.basename(path))) and not path.endswith(TRACKED)


def parents(target):
    """the folders above target up to and with its scratch root (outside a scratch root: up to /)"""
    out, d = [], os.path.dirname(target)
    while d not in ("/", ""):
        out.append(d)
        if SCRATCH.fullmatch(d):
            break
        d = os.path.dirname(d)
    return out


def above(target):
    """-> ([marker paths at the target itself and in every parent], why it cannot be told or None).  The path as given and its real path"""
    hits = []
    for t in dict.fromkeys((os.path.abspath(target), os.path.realpath(target))):
        if is_marker(t):
            hits.append(t)
        for d in parents(t):
            try:
                names = os.listdir(d)
            except OSError as e:
                return hits, "%s cannot be listed (%s)" % (d, type(e).__name__)
            hits += [p for p in (os.path.join(d, n) for n in sorted(names)) if p != t and is_marker(p)]
    return list(dict.fromkeys(hits)), None


def _find(args, cap, _ev):
    try:
        r = subprocess.run(["find"] + args, capture_output=True, text=True, timeout=cap)
    except (OSError, subprocess.SubprocessError) as e:
        return None, "failed (%s)" % type(e).__name__
    return (r, None) if r.returncode == 0 else (None, "find rc %s: %s" % (r.returncode, r.stderr.strip()[:200]))


def below(target, find=None):
    """-> ([marker paths inside a folder], why it cannot be told or None)"""
    if not os.path.isdir(target) or os.path.islink(target):
        return [], None
    pred = [x for n in NAMES for x in ("-o", "-name", n)][1:]
    r, err = (find or _find)(["-P", target, "-mindepth", "1", "("] + pred + [")", "-print0"], SCAN_S, {})
    if r is None:
        return [], "the walk below %s %s" % (target, err)
    return sorted(p for p in r.stdout.split("\0") if p and is_marker(p)), None


def _stamp(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def describe(m, now):
    if m["unreadable"]:
        return "%s (cannot be read: %s)" % (m["path"], m["unreadable"])
    date = "no date" if m["until"] is None else "date %s %s" % (_stamp(m["until"]), "STILL RUNNING" if m["until"] > now else "expired")
    return "%s (%s; set %s; text: %s)" % (m["path"], date, _stamp(m["mtime"]), m["text"][:200] or "empty")


GATE_STATE = "GATE-FORK.json"
OTHER_SEALS = ("sealed.json", "SHA256SUMS")      # ot_delete_guard.SEALED_MARKERS without .fork.json, the one the run id answers


def own_fork(target, run):
    """OWN-FORK 12-25 (COORD: row_gate / row_compose release exactly the fork they made) -> why it is not one, or None.  The run id must stand in the fork's
    own .fork.json (ot-tree-fork writes $OT_FORK_RUN) AND in GATE-FORK.json of the gate folder that holds it: a copy elsewhere, or another fork, has not both.
    The launch tree beside the fork only links to the fork's .fork.json: it is answered by the same pair"""
    if not re.fullmatch(r"[0-9a-f]{32}", run) or os.path.islink(target) or os.path.realpath(target) != os.path.abspath(target):
        return "no run id, or a link"
    for n in OTHER_SEALS:                                             # the caller tells the guard that the seal at the top is answered: that covers these two as well
        if os.path.lexists(os.path.join(target, n)):
            return "%s is sealed by something else too" % os.path.join(target, n)
    here, mark = os.path.dirname(target), os.path.join(target, ".fork.json")
    if os.path.islink(mark) and os.path.realpath(mark) == os.path.join(here, "tree", ".fork.json"):
        mark = os.path.realpath(mark)
    for p in (mark, os.path.join(here, GATE_STATE)):
        if os.path.islink(p):
            return "%s is a link" % p
        try:
            with _om.open_regular(p) as f:
                if json.loads(f.read(1 << 20)).get("run") != run:
                    return "%s names another run" % p
        except (OSError, ValueError, AttributeError) as e:
            return "%s cannot be read (%s)" % (p, type(e).__name__)
    return None


def dead_seal_link(p, target):
    """a link named .fork.json below target to a file that would lie in target too and is gone: the launch folders beside a removed fork.  Nothing is left to read, and
    what it named was part of the same tree"""
    if os.path.basename(p) != ".fork.json" or not os.path.islink(p) or os.path.exists(p):
        return False
    t, to = os.path.realpath(target), os.path.realpath(p)
    return os.path.realpath(os.path.dirname(p)).startswith(t + "/") and to.startswith(t + "/")


def check(target, released=False, find=None, now=None, own=False, user_ok=False):
    """-> (refusal or None, [markers]).  A marker at the path or above it refuses without the walk below: an hourly cleaner asks again and again.
    user_ok (ot-delete --user-approved, the tree is compared with its manifest afterwards): a release also answers dead_seal_link()"""
    now = time.time() if now is None else now
    up, err = above(target)
    if not err and (released or not up):
        down, err = below(target, find)
        up += [p for p in down if p not in up]
    if err:
        return "keep markers cannot be told (%s); a release does not lift this" % err, []
    if own:                                                           # proved by own_fork(): the fork's own marker, nothing else
        up = [p for p in up if p != os.path.join(os.path.abspath(target), ".fork.json")]
    marks = []
    for p in up:
        try:
            m = read(p)
            if m["unreadable"] and user_ok and dead_seal_link(p, target):
                m = dict(m, unreadable=None, text="(a link to a seal in the same tree that is gone)")
            marks.append(m)
        except FileNotFoundError:
            continue                                                  # went away between the listing and the read
        except OSError as e:
            marks.append(dict(path=p, mtime=0, text="", until=None, unreadable=type(e).__name__))
    if not marks:
        return None, []
    hard = [m for m in marks if m["unreadable"] or (m["until"] is not None and m["until"] > now)]
    if released and not hard:
        return None, marks
    show = hard + [m for m in marks if m not in hard]
    return ("keep marker " + "; ".join(describe(m, now) for m in show[:5]) + (" (+%d more)" % (len(show) - 5) if len(show) > 5 else "")
            + ("; the release does not count: a date still runs or a marker cannot be read" if released else
               "" if hard else "; exception: --release PATH WHO REASON")), marks


def refusal_log():
    return os.environ.get("OT_MARKER_REFUSAL_LOG") or os.path.expanduser("~/.local/state/ot-delete-guard/marker_refusals.jsonl")


def log_refusal(target, why, caller="", now=None):
    """one line per refused path and day (UTC), so an hourly cleaner does not fill the log -> True when this path was already refused today.  Never raises"""
    day = _stamp(time.time() if now is None else now)[:10]
    p = refusal_log()
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a+") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            head = '{"day": %s, "path": %s,' % (json.dumps(day), json.dumps(target))
            if any(ln.startswith(head) for ln in f):
                return True
            f.write(json.dumps(dict(day=day, path=target, host=socket.gethostname(), caller=caller, why=why[:1000])) + "\n")
    except OSError:
        pass
    return False


def log_path():
    return os.environ.get("OT_MARKER_RELEASE_LOG") or os.path.expanduser("~/.local/state/ot-delete-guard/marker_releases.jsonl")


def log_release(target, who, reason, marks, caller=""):
    """one fsynced line per released path, before the delete; raises OSError (then nothing is deleted)"""
    p = log_path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    row = dict(time=_stamp(time.time()), host=socket.gethostname(), path=target, released_by=who, reason=reason, caller=caller,
               markers=[dict(path=m["path"], set=_stamp(m["mtime"]), date=_stamp(m["until"]) if m["until"] else None, text=m["text"][:400]) for m in marks[:50]], n_markers=len(marks))
    with open(p, "a") as f:
        f.write(json.dumps(row) + "\n")
        f.flush()
        os.fsync(f.fileno())
