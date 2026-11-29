"""ot_setup_repeat: NOT-RUN SETUP fingerprints and the unexpanded-variable check (P-LAUNCH-SETUP-FAIL, COORD 2.12).

Why: 28 identical NOT-RUN SETUP deaths in one hour (STAGEBAL 8 / 16 posts of the same missing input, SEQHOST 6, KV `--dir $PWD` literal):
lanes and loops relaunched the same command with the same cause, each one a fresh death.

fingerprint = (key, class SETUP, normalized cause); state file $OT_SETUP_REPEAT_STATE (default ~/.local/state/ot-setup-repeat.json):
  {key: {cause, count, first, last, rt, sig}}
A death records/increments it (count restarts when the cause, the rt sha or the input signature changed).  A launch whose key has
count >= LIMIT (2) deaths with the same cause, the same rt sha and the same input signature within WINDOW_S (2 h) is a REPEAT.
sig = mtimes of the absolute paths of the command, --dir and the paths in the cause: a landed fix (a file written / changed) changes it.
Stdlib only; every function is safe (a state problem never blocks a launch)."""
import hashlib
import json
import os
import re
import time

LIMIT = int(os.environ.get("OT_SETUP_REPEAT_LIMIT", "2"))
WINDOW_S = int(os.environ.get("OT_SETUP_REPEAT_WINDOW_S", "7200"))
_PATH = re.compile(r"/(?:srv|home|tmp)/[^\s;&|<>\"'()]+")
_NORM = [(re.compile(r"\b[0-9a-f]{7,40}\b"), "H"), (re.compile(r"\d{6,}"), "N"), (re.compile(r"_\d{8,}\b"), "_N")]


def state_path():
    return os.environ.get("OT_SETUP_REPEAT_STATE") or os.path.join(os.path.expanduser("~"), ".local", "state", "ot-setup-repeat.json")


def normalize(cause):
    """cause text without run-unique digits / hashes / epoch suffixes (seqhost__t1_1129024004 and ..._1129020642 are the same cause)"""
    s = str(cause or "")
    for rx, rep in _NORM:
        s = rx.sub(rep, s)
    return re.sub(r"\s+", " ", s).strip()[:300]


def key_of(lane, d, cmd):
    return "%s:%s" % (lane or "-", hashlib.sha1(("\0".join([str(d or "")] + [str(x) for x in cmd])).encode("utf-8", "replace")).hexdigest()[:10])


def signature(cmd, d, cause=""):
    paths, cpaths = [], []
    for t in list(cmd) + [d or ""]:
        paths += _PATH.findall(str(t))
    cpaths = _PATH.findall(str(cause or ""))
    out = []
    for p in sorted(set(x.rstrip("/,.:") for x in paths + cpaths))[:60]:
        try:
            out.append("%s=%d" % (p, int(os.stat(p).st_mtime)))
        except OSError:
            if p not in cpaths or p in paths:     # a missing path named only by the cause is run-unique text: it counts once it exists (the fix landed)
                out.append("%s=0" % p)
    return hashlib.sha1("\n".join(out).encode()).hexdigest()[:12]


def rt_of(script):
    p = os.path.realpath(script)
    return os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(p))))


def _load():
    try:
        return json.load(open(state_path()))
    except (OSError, ValueError):
        return {}


def _save(st, now):
    try:
        os.makedirs(os.path.dirname(state_path()), exist_ok=True)
        st = {k: v for k, v in st.items() if now - v.get("last", 0) <= 2 * WINDOW_S}
        tmp = "%s.%d.tmp" % (state_path(), os.getpid())
        with open(tmp, "w") as f:
            json.dump(st, f, sort_keys=True)
        os.replace(tmp, state_path())
    except OSError:
        pass


def record_death(key, cause, rt="", sig="", now=None):
    """count one SETUP death; -> new count"""
    now = time.time() if now is None else now
    try:
        st = _load()
        c, e = normalize(cause), st.get(key) or {}
        same = e and e.get("cause") == c and e.get("rt") == rt and e.get("sig") == sig and now - e.get("last", 0) <= WINDOW_S
        st[key] = dict(cause=c, count=(e.get("count", 0) + 1) if same else 1, first=e.get("first", now) if same else now, last=now, rt=rt, sig=sig)
        _save(st, now)
        return st[key]["count"]
    except Exception:
        return 0


def check_repeat(key, rt="", sig="", now=None):
    """-> (cause, count) when this launch repeats LIMIT identical SETUP deaths with nothing changed since, else None"""
    now = time.time() if now is None else now
    try:
        e = _load().get(key)
        if e and e.get("count", 0) >= LIMIT and e.get("rt") == rt and e.get("sig") == sig and now - e.get("last", 0) <= WINDOW_S:
            return e["cause"], e["count"]
    except Exception:
        pass
    return None


def repeat_text(key, cause, count):
    return "NOT-RUN-REPEAT SETUP key=%s cause=%s count=%d: fix the cause or pass --force-repeat" % (key, cause, count)


# unexpanded shell variable in a path-valued argument: a lane script single-quoted `--dir $PWD`, or ssh / ot-run passed it through unexpanded
_UNEXP = re.compile(r"^(?:--?[A-Za-z][\w-]*=)?(\$PWD|\$HOME|\$\{[^}]*\}|\$[A-Za-z_][A-Za-z0-9_]*)(?:/|$)")


def unexpanded_var(d, cmd):
    """-> refusal text (without the NOT-RUN prefix) or None.  --dir, and any argv token of the job command that starts with a literal $VAR
    path (the script of `bash -c` / `python -c` is a shell line that expands it itself: skipped)"""
    cmd = list(cmd or [])
    if d and _UNEXP.match(d) or (d and re.match(r"^(?:\$PWD|\$HOME|\$\{[^}]*\})(?:/|$)", d)):
        return "SETUP unexpanded shell variable in --dir %s (the launch string held a literal variable; pass the expanded path)" % d
    skip = -1
    for i, t in enumerate(cmd[:3]):
        if i and t in ("-c", "-lc", "-ec", "-m"):
            skip = i + 1
            break
    for i, t in enumerate(cmd):
        if i == skip:
            continue
        m = _UNEXP.match(t)
        if m and (i or t.startswith("$")):
            return "SETUP unexpanded shell variable in path argument %s of the job command (pass the expanded path)" % t[:120]
    return None


def retry_hold(key, cause, death_id, rt="", sig="", now=None):
    """autopilot retry paths: called for each pending retry of a row whose last death was a SETUP refusal.  A new death_id (the row's update stamp)
    counts one death; -> (cause, count) when the retry would be the LIMIT+1-th launch with the same cause and nothing changed, else None"""
    try:
        st = _load()
        if (st.get(key) or {}).get("did") != str(death_id):
            record_death(key, cause, rt, sig, now)
            st = _load()
            if key in st:
                st[key]["did"] = str(death_id)
                _save(st, time.time() if now is None else now)
        return check_repeat(key, rt, sig, now)
    except Exception:
        return None
