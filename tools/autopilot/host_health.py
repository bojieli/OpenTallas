"""host_health: one ssh gate for every autopilot / kit_wave host probe (FLEET-OPS-R5 P-TICK-HANG-DEAD-HOST, P-HOST-DOWN-UNALERTED).  Stdlib only.

A dead host (ssh rc 255 / timeout) made each probe wait its ssh timeout, so one tick against epyc10/11/12 took ~17 min (900 s TimeoutStartSec).

guard_argv(argv)      -> None to run it, else (255, "", "skipped: host down ...  (not checked: rc 255)") for a host that already failed
note_argv(argv, rc, out, err)   records the outcome (fail = rc 255/124 with no output; success = any other rc)
clamp(argv)           ConnectTimeout=8 (never longer) + ServerAlive options, so a dead or hung host ends in seconds
run(argv, **kw)       subprocess.run drop-in for ssh argv (guard + clamp + note); a non-ssh argv goes straight to subprocess.run

Memo: in this process a failed host is skipped at once; across processes ~/.local/state/host_health.json (OT_HOST_HEALTH_FILE) holds
state UP/DOWN + timestamps, a DOWN host is retried at most once per RETRY_S (300) and is UP again on its first success.
State changes post ONE hub line each to HOST-WATCH (HOST-DOWN <host> since <time>: <err> / HOST-UP <host> after <min>) via hub_post.post
with the per-process wall budget; a post that did not go out is retried later, one that went out is never repeated.

FLAP-GATE-1129 (FLEET-OPS-R5): (1) a HOST-DOWN is only POSTED once the host stayed DOWN for OT_HOST_DOWN_POST_S (default 90 s); a recovery before that is silent
(posted stays UP, no DOWN and no UP line) - one banner timeout on a host at load 60-75 flapped DOWN/UP a second apart.  The in-process skip (MEM_DOWN) and RETRY_S pacing
are unchanged, so a tick never hangs on a dead host.  A still-down host gets its HOST-DOWN from a later _flush: the guard's skip path, probe_hosts (which now also flushes
every DOWN host in the book first), or the recovery itself (a host down >= 90 s whose DOWN was never flushed posts DOWN then UP).  (2) _flush claims the post under the
book lock (posted=state + claim_at/claim_prev) BEFORE posting, so two processes never post the same line; a failed post restores the old posted value under the lock
(only if the claim is still ours)."""
import fcntl
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

RETRY_S = 300
DOWN_POST_S = 90          # OT_HOST_DOWN_POST_S overrides (read at call time)
CONNECT_S = 8
LANE = "HOST-WATCH"
FAIL_RCS = (255, 124)
_OPT_ARG = frozenset("bcDEeFIiJLlmOopQRSWw")          # ssh flags that take an argument (-o is one of them)

_LOCK = threading.RLock()
MEM_DOWN = {}            # host -> last error: failed in this process, skipped for the rest of it
MEM_PROBING = set()      # hosts whose due retry is in flight in this process (other threads skip meanwhile)
MEM_STATE = {}           # file-less (pytest) state book
POST_FN = None           # tests replace: f(lane, text) -> bool
CLOCK = time.time        # tests replace


def state_path():
    p = os.environ.get("OT_HOST_HEALTH_FILE")
    if p:
        return Path(p)
    if "pytest" in sys.modules:
        return None
    return Path.home() / ".local/state/host_health.json"


def reset():
    with _LOCK:
        MEM_DOWN.clear(); MEM_PROBING.clear(); MEM_STATE.clear()


def ssh_host(argv):
    """host an ssh argv talks to (None when argv is not an ssh call); accepts a leading `timeout N`"""
    a = [str(x) for x in argv]
    i = 0
    if a[:1] == ["timeout"] and len(a) > 2:
        i = 2
    if a[i:i + 1] != ["ssh"]:
        return None
    i += 1
    while i < len(a):
        x = a[i]
        if x.startswith("-") and len(x) > 1:
            i += 2 if (len(x) == 2 and x[1] in _OPT_ARG) else 1
            continue
        h = x.split("@")[-1]
        return None if h in ("", "localhost") else h
    return None


def clamp(argv):
    a = [str(x) for x in argv]
    out, i, seen = [], 0, False
    while i < len(a):
        if a[i] == "-o" and i + 1 < len(a) and a[i + 1].startswith("ConnectTimeout="):
            out += ["-o", f"ConnectTimeout={CONNECT_S}"]; seen = True; i += 2; continue
        out.append(a[i]); i += 1
    k = (2 if a[:1] == ["timeout"] else 0) + 1
    if ssh_host(a) is None:
        return list(argv)
    ins = [] if seen else ["-o", f"ConnectTimeout={CONNECT_S}"]
    ins += ["-o", "ServerAliveInterval=5", "-o", "ServerAliveCountMax=3"]
    return out[:k] + ins + out[k:]


def _load(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return {}


def _is_hub():
    import socket
    return os.environ.get("OT_HOST_HEALTH_ANY_POST") == "1" or socket.gethostname().split(".")[0] == os.environ.get("OT_HUB_NODE", "tolerant-swine")


class _Book:
    """read-modify-write of the state book under a flock (file) or in memory"""
    def __enter__(self):
        self.path = state_path()
        if self.path is None:
            self.book = MEM_STATE
            return self.book
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.fd = os.open(str(self.path) + ".lock", os.O_CREAT | os.O_RDWR, 0o644)
            fcntl.flock(self.fd, fcntl.LOCK_EX)
        except OSError:
            self.fd = None
        self.book = _load(self.path)
        return self.book

    def __exit__(self, *exc):
        if self.path is not None:
            try:
                tmp = self.path.with_name(self.path.name + f".{os.getpid()}.tmp")
                tmp.write_text(json.dumps(self.book, indent=1, sort_keys=True))
                os.replace(tmp, self.path)
            except OSError:
                pass
            if getattr(self, "fd", None) is not None:
                try:
                    os.close(self.fd)
                except OSError:
                    pass
        return False


def down_post_s():
    try:
        return float(os.environ.get("OT_HOST_DOWN_POST_S", DOWN_POST_S))
    except ValueError:
        return float(DOWN_POST_S)


def _peek(host):
    p = state_path()
    return (MEM_STATE if p is None else _load(p)).get(host)


def _stamp(t):
    return time.strftime("%m-%d %H:%M UTC", time.gmtime(t))


def _flush(host):
    """post the pending state change of host (one line); a posted state is never posted again.  A DOWN is pending only after down_post_s() seconds down."""
    with _LOCK:
        with _Book() as book:
            e = book.get(host) or {}
            if not e or e.get("posted") == e.get("state"):
                return False
            if not _is_hub():                       # R40-1210 (COORD item 49): a build host's own book (its ssh cannot even resolve intel3 / epyc14) kept DOWN entries from 12-08 and posted
                return False                        # 'HOST-DOWN intel3 since 12-08' at 14:13 while intel3 ran 26 jobs: only the hub's view is authoritative, a build host never posts
            state, since, err, prev = e.get("state"), float(e.get("since") or 0), e.get("last_err", ""), float(e.get("down_since") or 0)
            if state == "DOWN" and CLOCK() - since < down_post_s():
                return False                        # maybe a flap: not posted (yet)
            claim = f"{os.getpid()}-{CLOCK():.3f}-{threading.get_ident()}"
            e["claim_prev"] = e.get("posted", "UP")
            e["posted"] = state                     # CLAIM under the lock: a second process sees posted==state and stays out
            e["claim_at"] = claim
            book[host] = e
            old = e["claim_prev"]
        if state == "DOWN":
            text = f"HOST-DOWN {host} since {_stamp(since)}: {err or 'ssh failed'}"
        else:
            text = f"HOST-UP {host} after {max(0, int((since - prev) / 60))} min"
        try:
            import hub_post as HP
            ok = bool(HP.post(LANE, text, post_fn=POST_FN, budgeted=True))
        except Exception:
            ok = False
        with _Book() as book:
            cur = book.get(host) or {}
            if cur.get("claim_at") == claim:
                if not ok:
                    cur["posted"] = old             # the post did not go out: pending again
                cur.pop("claim_at", None); cur.pop("claim_prev", None)
                book[host] = cur
        return ok


def guard_argv(argv):
    host = ssh_host(argv)
    if host is None:
        return None
    skip = None
    with _LOCK:
        if host in MEM_DOWN or host in MEM_PROBING:
            skip = MEM_DOWN.get(host, "retry in flight")
        else:
            now = CLOCK()
            with _Book() as book:
                e = book.get(host) or {}
                if e.get("state") == "DOWN":
                    if now - float(e.get("last_try") or 0) < RETRY_S:
                        skip = e.get("last_err", "")
                        MEM_DOWN[host] = skip
                    else:
                        e["last_try"] = now          # this process holds the retry of the 5-min window
                        book[host] = e
                        MEM_PROBING.add(host)
    if skip is None:
        return None
    _flush(host)
    return 255, "", f"skipped: host {host} down ({str(skip)[:100]}) (not checked: rc 255)"


def note_argv(argv, rc, out="", err=""):
    host = ssh_host(argv)
    if host is None:
        return
    failed = rc in FAIL_RCS and not (out or "").strip()
    if not failed and rc in FAIL_RCS:
        return                                      # rc 255 with output: the remote command's own code, no verdict
    now = CLOCK()
    if not failed and (_peek(host) or {}).get("state") == "DOWN":
        _flush(host)                                # down >= down_post_s and never flushed: its HOST-DOWN goes out before the HOST-UP (a flap stays silent)
    why = ("timeout" if rc == 124 else (str(err or "").strip().splitlines() or ["rc 255"])[-1])[:140]
    with _LOCK:
        MEM_PROBING.discard(host)
        with _Book() as book:
            e = book.get(host) or {}
            if failed:
                MEM_DOWN[host] = why
                if e.get("state") == "DOWN":
                    e.update(last_err=why, last_try=now)
                else:
                    e = {"state": "DOWN", "since": now, "down_since": now, "last_err": why, "last_try": now, "posted": e.get("posted", "UP")}
            else:
                MEM_DOWN.pop(host, None)
                if e.get("state") == "DOWN":
                    e = {"state": "UP", "since": now, "down_since": float(e.get("since") or now), "last_err": e.get("last_err", ""), "posted": e.get("posted", "UP")}
                else:
                    return
            book[host] = e
    _flush(host)


HEALTH_PROBE_HOSTS = ["epyc9", "epyc10", "epyc13", "epyc14", "intel3"]   # removed from every die host list: no phase probes them, so HOST-DOWN / HOST-UP would never fire for them
PROBE_KEY = "__probe_at__"                                     # book key: {host: time of the last probe of an UP / unknown host}


def probe_hosts(hosts=None, runner=None):
    """P-HOST-WATCH-EPYC12 (FLEET-OPS-R5): one `ssh true` per host of HEALTH_PROBE_HOSTS, through the same gate (guard + clamp + note), so the tick posts HOST-DOWN on a failure and
    HOST-UP on the first success.  A host that is DOWN is retried by the guard's own RETRY_S memo (a still-down host stays quiet: a skipped call posts nothing new); a host that is UP
    or unknown is probed at most once per RETRY_S (book[__probe_at__]).  -> the hosts actually probed this call"""
    hosts = list(HEALTH_PROBE_HOSTS if hosts is None else hosts)
    runner = runner or run
    done = []
    with _Book() as book0:
        pend = [h for h, v in book0.items() if h != PROBE_KEY and isinstance(v, dict) and v.get("state") == "DOWN" and v.get("posted") != "DOWN"]
    for h in pend:
        _flush(h)                                   # a DOWN that outlived down_post_s since its last failing probe gets posted by any later tick
    for h in hosts:
        now = CLOCK()
        with _LOCK:
            with _Book() as book:
                pa = book.setdefault(PROBE_KEY, {})
                if (book.get(h) or {}).get("state") != "DOWN" and now - float(pa.get(h) or 0) < RETRY_S:
                    continue                                # a DOWN host is paced by the guard's own memo
                pa[h] = now
        try:
            runner(["ssh", "-o", "ConnectTimeout=25", "-o", "BatchMode=yes", "-o", "ControlPath=none", h, "true"], capture_output=True, text=True, timeout=45)   # 12-09 FLEET: 8 s read the loaded hub (load 130-170) as down three times
        except Exception:
            pass                                            # a timeout was noted by run(); a probe never stops the tick
        done.append(h)
    return done


def run(argv, **kw):
    """subprocess.run for an ssh argv with the host gate; the skipped result is rc 255 and looks like an unreachable host"""
    if ssh_host(argv) is None:
        return subprocess.run(argv, **kw)
    skip = guard_argv(argv)
    if skip is not None:
        text = kw.get("text") or kw.get("universal_newlines")
        piped = kw.get("capture_output") or kw.get("stdout") == subprocess.PIPE
        cap = (lambda s: s if text else s.encode()) if piped else (lambda s: None)
        return subprocess.CompletedProcess(argv, 255, cap(""), cap(skip[2] + "\n"))
    argv = clamp(argv)
    try:
        r = subprocess.run(argv, **kw)
    except subprocess.TimeoutExpired:
        note_argv(argv, 124)
        raise
    out = r.stdout if isinstance(r.stdout, str) else (r.stdout or b"").decode("utf-8", "replace") if r.stdout else ""
    err = r.stderr if isinstance(r.stderr, str) else (r.stderr or b"").decode("utf-8", "replace") if r.stderr else ""
    note_argv(argv, r.returncode, out, err)
    return r
