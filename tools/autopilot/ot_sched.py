#!/usr/bin/env python3
"""ot_sched.py -- event-driven dispatch for the kit wave (TOOL-SCHED, FABLE-INFRA-GAPS G2-A, OWNER 11-28: "build it the way commercial tools do").

Why.  The autopilot tick is a oneshot pass that re-derives the whole fleet state, then sleeps 120 s.  It ran 589-1404 s per pass on 11-28/29, 56 of
1033 passes were killed by the unit timeout, every dependency step waits one pass (S81 unpark -> launch took 55 min for three steps of seconds), and
at 00:26 421 of 624 cores were idle with 48 rows waiting.  A dry `kit_wave.py plan --probe` (the decision kernel alone) takes 47 s for all dies: the
pass time is housekeeping, not decisions.  This daemon takes the decision out of the pass, the way Slurm / LSF do it.

Model (Slurm-like).
  * EVENTS.  A long-running daemon wakes on events, never on a clock:
      config / hold / park / plan   a commit that changes autopilot/kit_wave.json (HEAD of the hub checkout, what the wave reads), diffed per die and
                                    classified by the keys that moved (hold_items/route_hold_items -> hold, parked -> park, plan/event/src_sha -> plan)
      receipt                       a commit on origin/coord/state that changes lanes/PLAN-VISUAL-REVIEW.tsv, lanes/GEOM-REVIEW.md, lanes/VIS-COVERAGE.tsv
                                    (what AP.read_coord reads); the die is taken from the added lines when they name one
      stage                         a row of autopilot/kit_wave_state.json (or a launch-journal line) changed status / stage; the result.json of a
                                    RUNNING attempt changed (a stage finished before the tick collected it)
      bind                          autopilot/bind_probe changed (a detached bind probe finished)
      rows                          autopilot/OWNERS.tsv changed
      host                          the resource poller saw a host free memory or slots (ot-run --status every 15 s; cgroup cpu / memory every 60 s)
      notify                        `ot_sched.py notify KIND ...` from any producer (ot-run, kit_wave_edit, plan_visual_review ...): a spool file,
                                    durable across a daemon restart, never an error for the caller
    Files are watched with inotify (ctypes, no root); a 5 s stat sweep is the fallback, so a missed inotify event costs seconds, not a pass.
  * INCREMENTAL CONSTRAINTS.  An event marks only its die(s) dirty.  After a 2 s debounce the dirty dies are evaluated with the wave's OWN code
    (kit_wave.plan_dies for gate / park / hold / bind-probe / plan-visual / capacity, then launch_safe's gates per row), never a re-implementation, so
    a shadow decision can only differ from the tick by inputs or timing.  Each row's launch-gate verdict is cached under kit_wave.launch_safe_key (all of
    its inputs: config, state rows, coverage files, tools content): a row whose inputs did not change is not re-run.  A 10 min reconcile pass over all
    dies finds what the events missed and logs it as MISSED-EVENT (the coverage test of the event model).
  * PRIORITY QUEUE + RESOURCES.  Eligible rows queue in the wave's own order (cores first, then replicas; plan_dies' rotation); each is fitted to a host
    from the measured host table (ot-run admission GB + cgroup used cores) before it would be dispatched; rows that fit nowhere stay queued and are
    re-tried on the next host event.
  * SHADOW (default).  Every evaluation runs in a forked child with AP.DRY = True and a CPython audit hook that refuses any file write outside the
    sched dir and any mutating subprocess (systemd-run, systemctl, coord-commit, post.sh, git commit/push, ot-run without --status).  Decisions go to
    <sched>/decisions.jsonl; `ot_sched.py compare` matches them with the tick's KIT-WAVE LAUNCH lines (agree / tick-late / divergent, with the delay).
  * DRIVE (per die, off).  kit_wave.json "sched": {"drive_dies": [...]} plus the tick-side SCHED-OWNED hook hand a die's launches to the daemon; the
    tick keeps launching that die whenever the daemon heartbeat is older than sched.heartbeat_s (fail-over).  Not enabled by this commit.

    ot_sched.py serve [--once] [--dies d1,d2]       run the daemon (shadow); --once: one full evaluation, print, exit
    ot_sched.py notify KIND [--die D] [--item I] [k=v ...]
    ot_sched.py compare [--hours H] [--json]        shadow vs tick decisions
    ot_sched.py status                              heartbeat, queue, host table, last evaluations

State dir: $OT_SCHED_DIR (default ~/.local/state/ot-sched; never inside the ~/coord checkout, so the hub sync never commits it).
"""
import argparse
import ctypes
import ctypes.util
import copy
import hashlib
import json
import os
import re
import select
import signal
import socket
import struct
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

HOME = Path.home()
SCHEMA = "opentallas.ot_sched.v1"
SCHED_DIR = Path(os.environ.get("OT_SCHED_DIR", str(HOME / ".local/state/ot-sched")))
AP_DIR = Path(os.environ.get("AP_DIR", str(HOME / "coord" / "autopilot")))
COORD = Path(os.environ.get("AP_COORD", str(HOME / "coord")))
RT_CURRENT = Path(os.environ.get("OT_SCHED_RT", "/srv/opentallas-scratch2/claude/rt/current"))
OT_RUN = os.environ.get("AP_OT_RUN", str(HOME / ".local/lib/kw44/ot-run"))
HUB_NAME = os.environ.get("OT_HUB_NAME", "intel2")

CFG_REL = "autopilot/kit_wave.json"
RECEIPT_RELS = ("lanes/PLAN-VISUAL-REVIEW.tsv", "lanes/GEOM-REVIEW.md", "lanes/VIS-COVERAGE.tsv")
ROWS_RELS = ("lanes/NEAR-COUNT.tsv",)
DEBOUNCE_S = float(os.environ.get("OT_SCHED_DEBOUNCE_S", "2"))
COALESCE_MAX_S = float(os.environ.get("OT_SCHED_COALESCE_MAX_S", "10"))
SWEEP_S = float(os.environ.get("OT_SCHED_SWEEP_S", "5"))
HOST_POLL_S = float(os.environ.get("OT_SCHED_HOST_POLL_S", "15"))
CGROUP_POLL_S = float(os.environ.get("OT_SCHED_CGROUP_POLL_S", "60"))
RECONCILE_S = float(os.environ.get("OT_SCHED_RECONCILE_S", "600"))
NO_SSH_HOSTS = frozenset(os.environ.get("OT_SCHED_NO_SSH", "epyc3 epyc4 epyc5 epyc6 epyc11 epyc12").split())
TIMER_S = float(os.environ.get("OT_SCHED_TIMER_S", "300"))         # re-check dies whose refusal is time-based (retry / probe / eta / no-host waits)
TIME_REFUSAL = re.compile(r"(?i)retry|probe|defer|eta\b|release_on|no.host|NO-HOST|wait|cooldown|after \d|hours?\b|\bmin\b|since")
COUNTER_CACHE = Path(os.environ.get("OT_SCHED_COUNTER_CACHE", str(Path.home() / ".local/state/fleet-viz/release_tree_plan_cache.json")))
EVAL_TIMEOUT_S = float(os.environ.get("OT_SCHED_EVAL_TIMEOUT_S", "600"))
LOG_ROTATE_BYTES = int(os.environ.get("OT_SCHED_ROTATE_BYTES", str(64 << 20)))
HOST_FREE_GB = 16                       # a host admission rise of at least this much (or a finished job) is a host event
HOST_FREE_CORES = 8

# kinds an event may carry; anything else from notify is kept as "notify"
KINDS = ("config", "hold", "park", "plan", "receipt", "stage", "bind", "rows", "host", "notify", "reconcile", "start")
HOLD_KEYS = ("hold_items", "route_hold_items", "hold_records", "hold_release_on", "only_items", "retry")
PARK_KEYS = ("parked", "enabled", "coord_enable")
PLAN_KEYS = ("plan", "event", "src", "src_sha", "plan_sha", "tools_sha", "bind", "kit_rtl", "item_inputs")


def now_s(t=None):
    return time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(time.time() if t is None else t))


def _sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


# ------------------------------------------------------------------------------------------------ durable logs
def append_jsonl(path, rec):
    """one JSON line, fsync'd; the file is rotated to <name>.1 past LOG_ROTATE_BYTES (one generation kept)"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        if path.exists() and path.stat().st_size > LOG_ROTATE_BYTES:
            os.replace(path, path.with_name(path.name + ".1"))
    except OSError:
        pass
    with open(path, "a") as f:
        f.write(json.dumps(rec, sort_keys=True, default=str) + "\n")
        f.flush()
        os.fsync(f.fileno())


def read_jsonl(path, since=0.0):
    out = []
    for p in (Path(str(path) + ".1"), Path(path)):
        try:
            for ln in p.read_text(errors="replace").splitlines():
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue                    # a torn last line
                if float(r.get("t") or 0) >= since:
                    out.append(r)
        except OSError:
            continue
    return out


def write_json_atomic(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}")
    tmp.write_text(json.dumps(obj, sort_keys=True, default=str, indent=1))
    os.replace(tmp, path)


# ------------------------------------------------------------------------------------------------ events: producers
def spool_dir(sched_dir=None):
    return Path(sched_dir or SCHED_DIR) / "spool"


def notify(kind, die=None, item=None, src="cli", sched_dir=None, **kv):
    """drop one event in the spool (atomic rename; the daemon wakes on it by inotify).  Never raises: a producer must not fail because the
    scheduler is down -> the spool path, or None"""
    try:
        d = spool_dir(sched_dir)
        d.mkdir(parents=True, exist_ok=True)
        ev = {"t": time.time(), "kind": kind if kind in KINDS else "notify", "die": die or "*", "item": item or "", "src": src,
              "detail": {k: str(v)[:400] for k, v in kv.items()}}
        if kind not in KINDS:
            ev["detail"]["kind"] = str(kind)[:40]
        name = f"{time.time_ns()}-{os.getpid()}-{threading.get_ident() % 100000}.json"
        tmp = d / f".{name}"
        tmp.write_text(json.dumps(ev, sort_keys=True))
        os.replace(tmp, d / name)
        return d / name
    except Exception:                    # noqa: BLE001  a producer never fails on the scheduler
        return None


def drain_spool(sched_dir=None):
    """the spooled events, oldest first; each file is removed once read (it is logged to events.jsonl by the caller)"""
    d = spool_dir(sched_dir)
    out = []
    try:
        names = sorted(n for n in os.listdir(d) if n.endswith(".json") and not n.startswith("."))
    except OSError:
        return out
    for n in names:
        p = d / n
        try:
            ev = json.loads(p.read_text())
            if isinstance(ev, dict):
                out.append(ev)
        except (OSError, ValueError):
            pass
        try:
            p.unlink()
        except OSError:
            pass
    return out


# ------------------------------------------------------------------------------------------------ events: inotify (ctypes, rootless)
IN_MODIFY, IN_CLOSE_WRITE, IN_MOVED_TO, IN_CREATE, IN_DELETE = 0x2, 0x8, 0x80, 0x100, 0x200
IN_NONBLOCK, IN_CLOEXEC = 0o4000, 0o2000000


class Inotify:
    """minimal inotify: watch directories, wait for any change of a name we care about.  Unavailable (no libc symbol) -> fd None, the caller sweeps"""

    def __init__(self):
        self.fd, self.wd = None, {}
        try:
            libc = ctypes.CDLL(ctypes.util.find_library("c") or "libc.so.6", use_errno=True)
            fd = libc.inotify_init1(IN_NONBLOCK | IN_CLOEXEC)
            if fd >= 0:
                self.libc, self.fd = libc, fd
        except (OSError, AttributeError):
            self.fd = None

    def add(self, directory, mask=IN_CLOSE_WRITE | IN_MOVED_TO | IN_CREATE | IN_DELETE):
        if self.fd is None:
            return False
        try:
            wd = self.libc.inotify_add_watch(self.fd, str(directory).encode(), mask)
        except Exception:                # noqa: BLE001
            return False
        if wd < 0:
            return False
        self.wd[wd] = str(directory)
        return True

    def wait(self, timeout):
        """-> set of (dir, name) changed within timeout seconds (empty on timeout)"""
        if self.fd is None:
            time.sleep(max(0.0, timeout))
            return set()
        got = set()
        try:
            r, _, _ = select.select([self.fd], [], [], max(0.0, timeout))
        except (OSError, ValueError):
            return got
        if not r:
            return got
        while True:
            try:
                buf = os.read(self.fd, 65536)
            except BlockingIOError:
                break
            except OSError:
                break
            if not buf:
                break
            i = 0
            while i + 16 <= len(buf):
                wd, mask, _cookie, ln = struct.unpack_from("iIII", buf, i)
                name = buf[i + 16:i + 16 + ln].split(b"\0", 1)[0].decode(errors="replace")
                got.add((self.wd.get(wd, ""), name))
                i += 16 + ln
        return got


# ------------------------------------------------------------------------------------------------ events: watched sources
def file_sig(p):
    try:
        s = Path(p).stat()
        return (s.st_mtime_ns, s.st_size)
    except OSError:
        return None


def git(args, cwd=None, timeout=60):
    try:
        p = subprocess.run(["git", "-C", str(cwd or COORD)] + list(args), capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""


def die_digests(cfg_text):
    """{die: {key-class: digest}} of a kit_wave.json text, so a commit diff names the dies and the kind of change"""
    try:
        cfg = json.loads(cfg_text)
    except (ValueError, TypeError):
        return {}
    out = {"*": {"top": _sha({k: v for k, v in cfg.items() if k != "dies"})}}
    for die, d in (cfg.get("dies") or {}).items():
        if not isinstance(d, dict):
            continue
        out[die] = {"hold": _sha({k: d.get(k) for k in HOLD_KEYS}),
                    "park": _sha({k: d.get(k) for k in PARK_KEYS}),
                    "plan": _sha({k: d.get(k) for k in PLAN_KEYS}),
                    "config": _sha({k: v for k, v in d.items() if k not in HOLD_KEYS + PARK_KEYS + PLAN_KEYS})}
    return out


def config_events(old_text, new_text):
    """events of one kit_wave.json change: per die the kinds whose digest moved; a top-level change dirties every die ('*')"""
    a, b = die_digests(old_text), die_digests(new_text)
    out = []
    if a.get("*") != b.get("*"):
        out.append(("config", "*", "top-level keys changed"))
    for die in sorted(set(a) | set(b)):
        if die == "*":
            continue
        da, db = a.get(die) or {}, b.get(die) or {}
        for kind in ("park", "plan", "hold", "config"):
            if da.get(kind) != db.get(kind):
                out.append((kind, die, f"{kind} keys changed" if da else "die added"))
    return out


DIE_TOKEN_RE = re.compile(r"\b(qwen_compute|qwen_kvsys|s81_head|s81|hbm)\b")


def receipt_dies(added_text):
    """dies named by added receipt lines; '*' when a line names none (a type-only row)"""
    dies = set()
    for ln in (added_text or "").splitlines():
        m = DIE_TOKEN_RE.findall(ln)
        if m:
            dies.update(m)
        elif ln.strip():
            dies.add("*")
    return dies or {"*"}


class GitSource:
    """one ref of the hub checkout (HEAD: what kit_wave reads config from; origin/coord/state: what AP.read_coord reads receipts from).
    poll() -> events for the paths changed since the last seen commit"""

    def __init__(self, ref, coord=None, paths_cfg=True, paths_receipt=True):
        self.ref, self.coord = ref, Path(coord or COORD)
        self.paths_cfg, self.paths_receipt = paths_cfg, paths_receipt
        self.last = self.head()

    def head(self):
        rc, out = git(["rev-parse", self.ref], self.coord, timeout=30)
        return out.strip() if rc == 0 else ""

    def poll(self):
        new = self.head()
        if not new or new == self.last:
            return []
        old = self.last
        evs = []
        rc, names = git(["diff", "--name-only", old, new], self.coord) if old else (1, "")
        if rc != 0:                                       # unreadable diff (or no base): every die, and keep the base for the next try
            if old:
                return [{"kind": "config", "die": "*", "src": f"git:{self.ref}", "detail": {"commit": new[:12], "why": "diff unreadable"}}]
            self.last = new
            return [{"kind": "config", "die": "*", "src": f"git:{self.ref}", "detail": {"commit": new[:12], "why": "no base commit"}}]
        self.last = new
        changed = set(names.split())
        if self.paths_cfg and CFG_REL in changed:
            _, ot = git(["show", f"{old}:{CFG_REL}"], self.coord)
            _, nt = git(["show", f"{new}:{CFG_REL}"], self.coord)
            for kind, die, why in config_events(ot, nt):
                evs.append({"kind": kind, "die": die, "src": f"git:{self.ref}", "detail": {"commit": new[:12], "why": why}})
        if self.paths_receipt:
            for rel in RECEIPT_RELS:
                if rel in changed:
                    _, diff = git(["diff", "--unified=0", old, new, "--", rel], self.coord)
                    added = "\n".join(ln[1:] for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++"))
                    for die in sorted(receipt_dies(added)):
                        evs.append({"kind": "receipt", "die": die, "src": f"git:{self.ref}", "detail": {"commit": new[:12], "file": rel}})
            for rel in ROWS_RELS:
                if rel in changed:
                    evs.append({"kind": "rows", "die": "*", "src": f"git:{self.ref}", "detail": {"commit": new[:12], "file": rel}})
        return evs


def state_rows(text):
    """{key: (die, item, status, stage, unit)} of a kit_wave_state.json text"""
    try:
        items = (json.loads(text).get("items") or {})
    except (ValueError, AttributeError):
        return {}
    out = {}
    for k, v in items.items():
        if isinstance(v, dict):
            out[k] = (v.get("die") or "", v.get("item") or "", v.get("status") or "", v.get("stage") or "", v.get("unit") or "",
                      str(v.get("class") or ""), str(v.get("q_status") or ""), str(v.get("blocked") or ""), str(v.get("no_host_at") or ""),
                      str(v.get("kill_host") or ""))
    return out


GATE_BOOKS = ("struct_stops", "fail_keys", "fail_sigs", "repeat_stop", "dedup_released", "flow_guard", "retry_probe", "hold_release_pilot",
              "retry_refused", "refused_once", "bind_preflight", "src_incomplete_last")


def books_digest(text):
    """digest of the state books the launch gates read (a struct-force, a fail key, a repeat release...): a change is an all-die event"""
    try:
        d = json.loads(text)
    except ValueError:
        return ""
    if not isinstance(d, dict):
        return ""
    return hashlib.sha256(json.dumps({k: d.get(k) for k in GATE_BOOKS}, sort_keys=True, default=str).encode()).hexdigest()[:16]


def state_events(old, new):
    """stage events per die from two state_rows maps (status / stage / unit moved, row added)"""
    by_die = {}
    for k, row in new.items():
        if old.get(k) != row:
            by_die.setdefault(row[0] or "*", []).append(f"{row[1]}:{(old.get(k) or ('', '', '-'))[2]}->{row[2]}")
    return [{"kind": "stage", "die": die, "src": "state", "detail": {"rows": " ".join(sorted(rows)[:8]), "n": len(rows)}}
            for die, rows in sorted(by_die.items())]


class StateSource:
    """kit_wave_state.json + the launch journal + the result.json of RUNNING attempts (a stage finished before the tick collected it)"""

    def __init__(self, ap_dir=None):
        self.ap_dir = Path(ap_dir or AP_DIR)
        self.sig = {n: file_sig(self.ap_dir / n) for n in ("kit_wave_state.json", "kit_wave_launch_journal.jsonl")}
        self.rows, self.results, self._live = {}, {}, {}
        self._load(initial=True)
        self.results = {k: file_sig(rp) for k, (_d, _i, rp) in self._live.items()}

    def _load(self, initial=False):
        p = self.ap_dir / "kit_wave_state.json"
        try:
            text = p.read_text()
        except OSError:
            text = ""
        rows = state_rows(text)
        evs = [] if initial else state_events(self.rows, rows)
        bd = books_digest(text) if text else ""
        if not initial and bd and bd != getattr(self, "books", ""):
            evs.append({"kind": "stage", "die": "*", "src": "state-books", "detail": {"digest": bd}})
        self.books = bd or getattr(self, "books", "")
        self.rows = rows
        self._live = self.running_results(text)
        return evs

    @staticmethod
    def running_results(text):
        out = {}
        try:
            items = json.loads(text).get("items") or {}
        except (ValueError, AttributeError):
            return out
        for k, v in items.items():
            if isinstance(v, dict) and v.get("status") in ("RUNNING", "LAUNCHING") and v.get("dir"):
                out[k] = (v.get("die") or "*", v.get("item") or "", Path(str(v["dir"])) / "result.json")
        return out

    def poll(self):
        evs = []
        for name in ("kit_wave_state.json", "kit_wave_launch_journal.jsonl"):
            s = file_sig(self.ap_dir / name)
            if s != self.sig.get(name):
                first = name not in self.sig
                self.sig[name] = s
                if not first and name == "kit_wave_state.json":
                    evs += self._load()
                elif not first:
                    evs.append({"kind": "stage", "die": "*", "src": "journal", "detail": {"file": name}})
        for k, (die, item, rp) in list(self._live.items()):
            s = file_sig(rp)
            if s is not None and s != self.results.get(k):
                if k in self.results:
                    evs.append({"kind": "stage", "die": die, "item": item, "src": "result.json", "detail": {"file": str(rp)}})
                self.results[k] = s
        return evs


class FileSource:
    """plain files / dirs whose signature change is an event of a fixed kind"""

    def __init__(self, kind, paths, die="*"):
        self.kind, self.die = kind, die
        self.paths = [Path(p) for p in paths]
        self.sig = {str(p): self._sig(p) for p in self.paths}

    @staticmethod
    def _sig(p):
        s = file_sig(p)
        if s is None or not Path(p).is_dir():
            return s
        try:                                     # a dir: newest entry mtime + count
            ents = list(os.scandir(p))
            return (max([e.stat(follow_symlinks=False).st_mtime_ns for e in ents] or [0]), len(ents))
        except OSError:
            return s

    def poll(self):
        evs = []
        for p in self.paths:
            s = self._sig(p)
            if s != self.sig.get(str(p)):
                self.sig[str(p)] = s
                evs.append({"kind": self.kind, "die": self.die, "src": "file", "detail": {"path": str(p)}})
        return evs


class GlobSource(FileSource):
    """files matching a glob, appearing / changing / disappearing; die from the name (kit_wave.<die>.stop)"""

    def __init__(self, kind, folder, pattern, die_re=None):
        self.kind, self.folder, self.pattern = kind, Path(folder), pattern
        self.die_re = re.compile(die_re) if die_re else None
        self.sig = self._scan()

    def _scan(self):
        try:
            return {str(p): file_sig(p) for p in self.folder.glob(self.pattern)}
        except OSError:
            return {}

    def poll(self):
        cur = self._scan()
        evs = []
        for p in sorted(set(cur) | set(self.sig)):
            if cur.get(p) != self.sig.get(p):
                m = self.die_re.search(Path(p).name) if self.die_re else None
                evs.append({"kind": self.kind, "die": m.group(1) if m else "*", "src": "file", "detail": {"path": p}})
        self.sig = cur
        return evs


# ------------------------------------------------------------------------------------------------ resources: host table
STATUS_RE = re.compile(r"([A-Za-z0-9_.-]+) admits (-?\d+) GB.*?load (\d+(?:\.\d+)?)/(\d+)\b.*?\brun (\d+)(?:.*?\bthreads (\d+)/(\d+))?")

CGROUP_PROBE = r"""
import json, os
o = {"cores": os.cpu_count()}
def rd(p):
    try:
        return open(p).read()
    except OSError:
        return ""
for ln in rd("/sys/fs/cgroup/cpu.stat").splitlines():
    k, _, v = ln.partition(" ")
    if k == "usage_usec":
        o["usage_usec"] = int(v)
for ln in rd("/proc/meminfo").splitlines():
    k, _, v = ln.partition(":")
    if k in ("MemAvailable", "MemTotal"):
        o[k] = int(v.split()[0]) // 1024
u = rd("/sys/fs/cgroup/user.slice/memory.current").strip()
o["user_slice_mb"] = int(u) // (1 << 20) if u.isdigit() else None
p = rd("/sys/fs/cgroup/cpu.pressure").split()
o["cpu_some_avg10"] = float(p[1].split("=")[1]) if len(p) > 1 and "=" in p[1] else None
import time; o["t"] = time.time()
print(json.dumps(o))
"""


def parse_status(text):
    """ot-run --status -> {host: {admit, load, cores, run, threads}} (the same fields kit_wave.parse_otrun_status reads)"""
    out = {}
    for part in (text or "").split("|"):
        m = STATUS_RE.search(part)
        if m:
            out[m.group(1)] = {"admit": int(m.group(2)), "load": float(m.group(3)), "cores": int(m.group(4)), "run": int(m.group(5)),
                               "threads": int(m.group(6)) if m.group(6) else None}
    return out


def host_events(old, new, free_gb=HOST_FREE_GB, free_cores=HOST_FREE_CORES):
    """'host' events: a host admits free_gb more, or runs fewer jobs, or (cgroup) uses free_cores fewer cores than at the last poll"""
    evs = []
    for h, n in sorted(new.items()):
        o = old.get(h)
        if not o:
            if old:                                      # a host (re)appears in the status
                evs.append({"kind": "host", "die": "*", "src": "hosts", "detail": {"host": h, "why": "host back in ot-run status"}})
            continue
        why = []
        if float(o.get("load") or 0) - float(n.get("load") or 0) >= free_cores:
            why.append(f"load {o.get('load')}->{n.get('load')}")
        if n.get("admit", 0) - o.get("admit", 0) >= free_gb:
            why.append(f"admit {o.get('admit')}->{n.get('admit')} GB")
        if n.get("run", 0) < o.get("run", 0):
            why.append(f"run {o.get('run')}->{n.get('run')}")
        if o.get("used_cores") is not None and n.get("used_cores") is not None and o["used_cores"] - n["used_cores"] >= free_cores:
            why.append(f"used cores {o['used_cores']:.0f}->{n['used_cores']:.0f}")
        if why:
            evs.append({"kind": "host", "die": "*", "src": "hosts", "detail": {"host": h, "why": "; ".join(why)}})
    return evs


class Hosts:
    """measured host table: ot-run admission (memory, slots, as the wave and ot-run admit) every HOST_POLL_S, cgroup cpu use + MemAvailable every
    CGROUP_POLL_S over ssh (rootless reads of /sys/fs/cgroup and /proc).  .status is in kit_wave.parse_otrun_status form."""

    def __init__(self, ot_run=OT_RUN, hub=HUB_NAME, run=subprocess.run):
        self.ot_run, self.hub, self.run = ot_run, hub, run
        self.status, self.cg, self.t_status, self.t_cg, self.raw = {}, {}, 0.0, 0.0, ""

    def poll_status(self):
        try:
            p = self.run([self.ot_run, "--status"], capture_output=True, text=True, timeout=120)
            self.raw = p.stdout if p.returncode == 0 else ""
        except (OSError, subprocess.TimeoutExpired):
            self.raw = ""
        new = parse_status(self.raw)
        self.t_status = time.time()
        return new

    def poll_cgroups(self, hosts):
        from concurrent.futures import ThreadPoolExecutor
        hosts = [h for h in hosts if h not in NO_SSH_HOSTS]   # terminated hosts are never contacted, whatever a status line says

        def one(h):
            cmd = ["python3", "-I", "-c", CGROUP_PROBE] if h in ("localhost", self.hub) else \
                ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", h, "python3 -I -c " + json.dumps(CGROUP_PROBE)]
            try:
                p = self.run(cmd, capture_output=True, text=True, timeout=30)
                return h, json.loads(p.stdout.strip().splitlines()[-1]) if p.returncode == 0 and p.stdout.strip() else None
            except (OSError, subprocess.TimeoutExpired, ValueError, IndexError):
                return h, None
        with ThreadPoolExecutor(max_workers=max(1, min(8, len(hosts)))) as ex:
            got = dict(ex.map(one, hosts))
        for h, o in got.items():
            if not o:
                continue
            prev = self.cg.get(h)
            if prev and o.get("usage_usec") and prev.get("usage_usec") and o["t"] > prev["t"]:
                o["used_cores"] = (o["usage_usec"] - prev["usage_usec"]) / 1e6 / (o["t"] - prev["t"])
            self.cg[h] = o
        self.t_cg = time.time()

    def tick(self, now=None):
        """poll what is due -> host events"""
        now = time.time() if now is None else now
        evs = []
        if now - self.t_status >= HOST_POLL_S:
            new = self.poll_status()
            if new:
                for h, v in new.items():
                    cg = self.cg.get(h) or {}
                    if cg.get("used_cores") is not None:
                        v["used_cores"] = cg["used_cores"]
                evs = host_events(self.status, new)
                self.status = new
        if now - self.t_cg >= CGROUP_POLL_S and self.status:
            self.poll_cgroups(sorted(self.status))
            for h, v in self.status.items():
                cg = self.cg.get(h) or {}
                if cg.get("used_cores") is not None:
                    v["used_cores"] = round(cg["used_cores"], 1)
                if cg.get("MemAvailable") is not None:
                    v["mem_avail_gb"] = cg["MemAvailable"] // 1024
        return evs

    def table(self):
        return {"t_status": self.t_status, "t_cgroup": self.t_cg, "hosts": self.status}


def fit_hosts(rows, status, allowed=None, mem_of=None, thr_of=None):
    """priority-order bin packing of would-launch rows onto the measured hosts: a row takes the host with the most admission that holds its memory
    and has free cores (cores - max(load, cgroup used cores)).  -> [(row, host or None)]; the table is decremented as rows are placed."""
    free = {}
    for h, v in (status or {}).items():
        used = max(float(v.get("load") or 0), float(v.get("used_cores") or 0))
        free[h] = [float(v.get("admit") or 0), float(v.get("cores") or 0) - used]
    out = []
    for r in rows:
        mem = float(mem_of(r) if mem_of else r.get("mem_gb") or 32)
        thr = float(thr_of(r) if thr_of else r.get("threads") or 8)
        al = allowed(r) if allowed else r.get("hosts")
        hosts = [h for h in free if not al or h in al]
        ok = [h for h in hosts if free[h][0] >= mem and free[h][1] >= thr]
        h = max(ok, key=lambda x: (free[x][0], free[x][1], x)) if ok else None
        if h:
            free[h][0] -= mem
            free[h][1] -= thr
        out.append((r, h))
    return out


# ------------------------------------------------------------------------------------------------ evaluation sandbox (forked child)
MUTATING_ARGV = ("systemd-run", "systemctl", "coord-commit.sh", "coord-commit", "post.sh", "kit_wave_edit.py", "kit_wave_edit", "ot-push-main",
                 "ot-delete", "docker", "ot-heavy", "ot-job")


SYSTEMCTL_READ = ("show", "status", "list-units", "list-timers", "is-active", "is-failed", "is-enabled", "cat", "list-unit-files")
GIT_MUTATING = ("commit", "push", "reset", "checkout", "switch", "merge", "rebase", "stash", "am", "apply", "tag", "update-ref", "gc", "worktree",
                "fetch", "pull", "clean", "rm", "mv", "add", "notes", "branch", "restore", "cherry-pick", "revert", "prune")


def git_subcommand(args):
    """the git subcommand of `git [-C dir] [-c k=v] [--opt] SUB ...`"""
    i = 0
    while i < len(args):
        x = str(args[i])
        if x in ("-C", "-c", "--git-dir", "--work-tree", "--namespace"):
            i += 2
            continue
        if x.startswith("-"):
            i += 1
            continue
        return x
    return ""


def _cmd_word(name):
    """regex: `name` used as a command word (start, after a separator or a path /), not inside a longer path or name"""
    return r"(?:^|[\s;&|(/])" + re.escape(name) + r"(?=$|[\s;&|)])"


def argv_mutates(argv):
    """True for a subprocess the shadow child must never start: a unit / service start, a coord or git write, a job submission
    (ot-run other than --status), a remote nohup / rm / mv.  Read-only probes (git show / rev-parse / cat-file, ssh test -e, ot-run --status) pass."""
    a = [str(x) for x in (argv if isinstance(argv, (list, tuple)) else [argv])]
    if not a:
        return False
    base = os.path.basename(a[0])
    if base == "git":
        return git_subcommand(a[1:]) in GIT_MUTATING
    if base == "systemctl":                              # read-only unit queries (the live-controller probe of launch) pass
        sub = next((x for x in a[1:] if not x.startswith("-")), "")
        return sub not in SYSTEMCTL_READ
    flat = " ".join(a)
    if base in ("sh", "bash") and len(a) > 2:
        flat = a[-1]
        if re.match(r"\s*(?:exec\s+)?python3?\b", flat):
            return False                                 # AP.rpy on the hub itself (bash -c instead of ssh): the same read-mostly probe
    elif base == "ssh":
        flat = a[-1]                                     # the remote command
        if re.match(r"\s*(?:exec\s+)?python3?\b", flat):
            return False                                 # AP.rpy: python source of a read-mostly probe, not a shell line (its text names commands)
    else:
        flat = " ".join(a)
    if any(re.search(_cmd_word(m), flat) for m in MUTATING_ARGV):
        return True
    if re.search(_cmd_word("git"), flat):               # git inside a shell string
        return bool(re.search(r"(?:^|[\s;&|(/])git(?:\s+-[Cc]\s+\S+)*\s+(?:" + "|".join(GIT_MUTATING) + r")\b", flat))
    if re.search(_cmd_word("ot-run"), flat):
        return not re.search(r"--status\b|--list\b|--json-status\b", flat)
    if base == "ssh" or base in ("sh", "bash"):
        return bool(re.search(_cmd_word("nohup") + "|" + _cmd_word("setsid") + r"|(?:^|[\s;&|])rm\s+-|(?:^|[\s;&|])mv\s", flat))
    return False


class ShadowViolation(PermissionError):
    """an OSError, so the wave's own `except OSError` around a diagnostic write (kit_wave_phase_split.log in plan_dies) keeps the pass going
    exactly as an unwritable file would; every refusal is still recorded in the evaluation's violations"""


SANDBOX_ON = [True]
DRIVE_ENABLED = os.environ.get("OT_SCHED_DRIVE") == "1"   # drive mode needs BOTH this and kit_wave.json sched.drive_dies
DRIVE_FAIL_RELEASE = 3                                    # consecutive failed evaluations of a driven die -> its drive lock is released (the tick takes it)
DRIVE_FAIL_RETRY_S = 3600.0                               # a released die is tried again after this
DRIVE_FAIL_MARKS = ("LAUNCH-ABORT", "LAUNCH-SKIP LAUNCH-LOCK", "DRIVE-SKIP", "DRIVE-OPLOG-LOST", "state file unreadable")
DRIVE_HB_TOUCH_S = 60.0                                   # the daemon re-touches a healthy driven die's heartbeat this often (kit_wave reads 900 s)


def drive_hb_path(ap_dir, die):
    """the same file as kit_wave.drive_hb_path: touched after every evaluation that decided a driven die (the tick's ownership test)"""
    return Path(ap_dir) / f"kit_wave.drive.{re.sub(r'[^A-Za-z0-9_.-]', '_', str(die))}.hb"


def drive_lock_path(ap_dir, die):
    """the same file as kit_wave._die_lock_path(ap_dir, die, "drive")"""
    return Path(ap_dir) / f"kit_wave.drive.{re.sub(r'[^A-Za-z0-9_.-]', '_', str(die))}.lock"


def _die_with_parent():
    """a forked child that could hold an inherited drive lock dies with the daemon (the lock must not outlive the driver)"""
    try:
        libc = ctypes.CDLL(ctypes.util.find_library("c") or "libc.so.6", use_errno=True)
        libc.prctl(1, signal.SIGKILL, 0, 0, 0)          # PR_SET_PDEATHSIG
    except (OSError, AttributeError):
        pass


def install_sandbox(allowed_roots, record):
    """CPython audit hook: file opens for writing outside allowed_roots and mutating subprocesses raise ShadowViolation (recorded).
    Irreversible for the process: only ever called in the forked evaluation child."""
    roots = [str(Path(r).resolve()) for r in allowed_roots] + ["/dev/null", "/dev/stdout", "/dev/stderr"]

    seen = set()

    def note(v):
        if v not in seen:
            seen.add(v)
            record.append(v)

    def hook(event, args):
        if not SANDBOX_ON[0]:                            # drive mode: lifted around a real launch of a driven die only
            return
        if event == "open":
            path, mode, flags = (list(args) + [None, None, None])[:3]
            if path is None or isinstance(path, int):
                return
            w = (isinstance(mode, str) and any(c in mode for c in "wax+")) or (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC))
            if w:
                p = os.path.realpath(os.fsdecode(path))         # a symlink under an allowed root that points out is still outside
                if not any(p == r or p.startswith(r.rstrip("/") + "/") for r in roots):
                    note(f"write {p}")
                    raise ShadowViolation(f"shadow: write refused {p}")
        elif event in ("os.rename", "os.replace", "os.remove", "os.unlink", "os.rmdir", "shutil.rmtree", "os.mkdir", "os.truncate",
                       "os.chmod", "os.chown", "os.utime", "os.link", "os.symlink"):
            paths = args[:2] if event in ("os.rename", "os.replace", "os.link", "os.symlink") else args[:1]   # a rename writes its destination too
            if event == "os.symlink":
                paths = args[1:2]                                    # the link is written, its target is not
            for a_ in paths:
                if isinstance(a_, int):                              # an fd (truncate / chmod / utime on an open fd): opened for write -> seen there
                    continue
                p = os.path.realpath(os.fsdecode(a_)) if isinstance(a_, (str, bytes, os.PathLike)) else ""
                if p and not any(p.startswith(r.rstrip("/") + "/") or p == r for r in roots):
                    if event == "os.mkdir" and os.path.isdir(p):
                        raise FileExistsError(17, "File exists", p)  # what the syscall itself answers (mkdir -p / exist_ok paths go on)
                    note(f"{event} {p}")
                    raise ShadowViolation(f"shadow: {event} refused {p}")
        elif event == "os.kill":
            if len(args) > 1 and args[1] != 0:                       # signal 0 is a liveness probe
                note(f"os.kill {args[0]} {args[1]}")
                raise ShadowViolation(f"shadow: kill refused {args[0]} sig {args[1]}")
        elif event in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn"):
            argv = args[1] if event == "subprocess.Popen" and len(args) > 1 else (args[0] if args else "")
            if argv_mutates(argv):
                note(f"exec {str(argv)[:600]}")
                raise ShadowViolation(f"shadow: subprocess refused {str(argv)[:120]}")
    sys.addaudithook(hook)


def _import_wave(rt_tools):
    """import the wave's autopilot + kit_wave from rt_tools.  Modules already loaded from ANOTHER wave tree (a test process, a conftest) are
    dropped first, so the evaluation never mixes two trees' code."""
    rt_tools = str(Path(rt_tools).resolve())
    for name, mod in list(sys.modules.items()):
        f = getattr(mod, "__file__", None) or ""
        d = os.path.dirname(os.path.abspath(f)) if f else ""
        if d and d != rt_tools and os.path.exists(os.path.join(d, "kit_wave.py")):
            sys.modules.pop(name, None)
    sys.path[:] = [x for x in sys.path if not (x and os.path.exists(os.path.join(x, "kit_wave.py")) and os.path.abspath(x) != rt_tools)]
    if rt_tools not in sys.path:
        sys.path.insert(0, rt_tools)
    import autopilot as AP                      # noqa: E402  (the wave's own AP module)
    import kit_wave as K                        # noqa: E402
    return AP, K


LAUNCH_FUNCS = ("launch", "_launch_body", "_launch_safe_run", "launch_safe")
ROW_WORKERS = int(os.environ.get("OT_SCHED_ROW_WORKERS", "8"))     # row-gate workers per die (1: all rows sequential in this process)
ROWS_PER_CHUNK = int(os.environ.get("OT_SCHED_ROWS_PER_CHUNK", "6"))
BENIGN_VIOLATION = re.compile(r"kit_wave_phase_split\.log")       # a diagnostic append wrapped in its own try (KW plan_dies), no verdict
RESOURCE_REFUSAL = re.compile(r"load_hold|LOAD-HOLD|DRAIN|disk_cap|DISK-CAP|admit|capacity|global-cap", re.I)


def refusal_site(K):
    """-> (start, stop): a line tracer, limited to the wave's launch functions, that records WHERE the launch path returned None (function,
    line, the gate's source text).  Exact for every one of launch()'s ~40 refusal returns without wrapping any gate (gates return bools,
    tuples, reasons: their values are no common protocol; the return site is).  The last executed line of the returning frame is used, so a
    shared bytecode exit block cannot misname the site."""
    import linecache
    hit, last = [], {}
    fname = getattr(K, "__file__", "")

    def local(frame, event, arg):
        if event == "line":
            last[id(frame)] = frame.f_lineno
        elif event == "return":
            ln = last.pop(id(frame), frame.f_lineno)
            if arg is None and not hit:
                hit.append(site(frame.f_code.co_name, ln))
        return local

    def site(name, ln):
        text = linecache.getline(fname, ln).strip()
        cond = text
        if not text.startswith(("if ", "elif ")):
            for k in range(1, 4):                        # the `if ...:` a bare `return None` belongs to
                prev = linecache.getline(fname, ln - k).strip()
                if prev.startswith(("if ", "elif ")):
                    cond = prev + " -> " + text
                    break
        return f"{name}:{ln} {cond[:220]}"

    M = getattr(sys, "monitoring", None)
    codes = {}
    for n in LAUNCH_FUNCS:
        c = getattr(getattr(K, n, None), "__code__", None)
        if c is not None and c.co_filename == fname:
            codes[c] = n
    tid = None
    if M is not None and codes:                          # PEP 669: events on these three code objects only, no cost anywhere else
        for t in range(6):
            if M.get_tool(t) is None:
                tid = t
                break
    if tid is not None:
        M.use_tool_id(tid, "ot_sched")
        lastc = {}

        def on_line(code, line):
            lastc[code] = line

        def on_ret(code, offset, val):
            if val is None and not hit and code in codes:
                hit.append(site(codes[code], lastc.get(code, code.co_firstlineno)))
        M.register_callback(tid, M.events.LINE, on_line)
        M.register_callback(tid, M.events.PY_RETURN, on_ret)

        def start():
            hit.clear()
            lastc.clear()
            for c in codes:
                M.set_local_events(tid, c, M.events.LINE | M.events.PY_RETURN)

        def stop():
            for c in codes:
                M.set_local_events(tid, c, 0)
            return hit[0] if hit else ""
        return start, stop

    def glob(frame, event, arg):                         # < 3.12: a tracer limited to the launch frames (slower, same answer)
        if event == "call" and frame.f_code.co_name in LAUNCH_FUNCS and frame.f_code.co_filename == fname:
            return local
        return None

    def start():
        hit.clear()
        last.clear()
        sys.settrace(glob)

    def stop():
        sys.settrace(None)
        return hit[0] if hit else ""
    return start, stop


SHARED_CACHES = {"digests": ("kw-tools-digests.json", "merge"),        # rt/<sha12> tool-closure digests: pure functions of an immutable tree
                 "host_health": ("host_health.json", "copy")}          # which hosts the tick saw down (its view, refreshed every evaluation)


def seed_caches(sched_dir, state_root=None):
    """private copies of the wave's persistent cache files in <sched>/cache: the digest cache is merged (union; an entry is a content digest
    keyed by the rt sha, so the tick's entries are valid for the shadow and the shadow's for later shadow passes), the host-health book is
    copied fresh.  The tick's files are only read.  -> {name: path}"""
    root = Path(state_root or (HOME / ".local/state"))
    cdir = Path(sched_dir) / "cache"
    cdir.mkdir(parents=True, exist_ok=True)
    out = {}
    for name, (fn, how) in SHARED_CACHES.items():
        dst = cdir / fn
        out[name] = str(dst)
        try:
            src = json.loads((root / fn).read_text())
        except (OSError, ValueError):
            src = None
        if not isinstance(src, dict):
            continue
        if how == "merge":
            try:
                mine = json.loads(dst.read_text())
            except (OSError, ValueError):
                mine = {}
            if not isinstance(mine, dict):
                mine = {}
            if set(src) <= set(mine):
                continue
            mine.update({k: v for k, v in src.items() if k not in mine})
            src = mine
        try:
            write_json_atomic(dst, src)
        except OSError:
            pass
    return out


HOST_INPUTS_MAX_AGE_S = float(os.environ.get("OT_SCHED_HOST_INPUTS_MAX_AGE_S", "600"))   # the tick re-derives them once per ~700 s pass
HOST_INPUTS_REFRESH_S = float(os.environ.get("OT_SCHED_HOST_INPUTS_REFRESH_S", "120"))
HOST_INPUTS_FRESH_KEYS = ("_otrun_status", "_hub", "_ap_dir")      # set from this pass's own status, never from the cache


def _json_sets(o):
    if isinstance(o, (set, frozenset)):
        return sorted(o, key=str)
    raise TypeError(type(o).__name__)


def host_inputs_cached(K, AP, cfg, st, status, sched_dir, max_age=None, refresh=False):
    """kit_wave.host_inputs (ssh probes of every gen host: 30-40 s) once per HOST_INPUTS_REFRESH_S in a background refresher, not in every
    evaluation: the derived cfg fields, st["src_incomplete_last"] and the gen disk floor are kept in <sched>/cache/host_inputs.json and
    applied when younger than max_age (the tick itself re-derives them once per pass).  refresh=True: always probe and write the cache.
    -> "cache <age> s" | "probed" | "probed (not cacheable: <keys>)" """
    path = Path(sched_dir) / "cache" / "host_inputs.json"
    max_age = HOST_INPUTS_MAX_AGE_S if max_age is None else max_age
    if not refresh:
        try:
            c = json.loads(path.read_text())
            age = time.time() - float(c.get("t") or 0)
            if 0 <= age < max_age and c.get("rt") == getattr(K, "__file__", ""):
                for k, v in (c.get("cfg") or {}).items():
                    cfg[k] = v
                if c.get("src_incomplete_last") is not None:
                    st["src_incomplete_last"] = c["src_incomplete_last"]
                if c.get("gen_disk_min_gb") is not None and hasattr(K, "GEN_DISK_MIN_GB"):
                    K.GEN_DISK_MIN_GB = c["gen_disk_min_gb"]
                return f"cache {age:.0f} s"
        except (OSError, ValueError, TypeError):
            pass
    before = {k: cfg[k] for k in cfg if k.startswith("_")}
    K.host_inputs(AP, cfg, st, status, AP.AP_DIR, sweep=False)
    derived, bad = {}, []
    for k, v in cfg.items():
        if not k.startswith("_") or k in HOST_INPUTS_FRESH_KEYS or (k in before and before[k] is v):
            continue
        try:
            derived[k] = json.loads(json.dumps(v, default=_json_sets))
        except (TypeError, ValueError):
            bad.append(k)
    if bad:
        return f"probed (not cacheable: {', '.join(sorted(bad))})"
    try:
        write_json_atomic(path, {"t": time.time(), "rt": getattr(K, "__file__", ""), "cfg": derived,
                                 "src_incomplete_last": st.get("src_incomplete_last"), "gen_disk_min_gb": getattr(K, "GEN_DISK_MIN_GB", None)})
    except (OSError, TypeError, ValueError):
        pass
    return "probed"


def refresh_host_inputs(status_raw, rt_tools, sched_dir, ap_dir=None, coord=None, hub=HUB_NAME):
    """the background refresher (a forked child of the daemon): sandboxed like an evaluation, probes the hosts, writes the cache"""
    violations = []
    sys.dont_write_bytecode = True
    tmp = Path(sched_dir) / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    os.environ["TMPDIR"] = str(tmp)
    install_sandbox([sched_dir], violations)
    AP, K = _import_wave(rt_tools)
    AP.DRY = True
    if ap_dir:
        AP.AP_DIR = K.AP_DIR = Path(ap_dir)
    if coord:
        AP.COORD = Path(coord)
    AP.HUB_NAME = hub
    AP.log = lambda m: None
    AP.coord_append = lambda rel, line: None
    if not hasattr(K, "host_inputs"):
        return {"skipped": "rt has no host_inputs"}
    cfg = K.load_config(K.read_config_text(AP))
    st = K.load_state(AP.AP_DIR)
    status = K.parse_otrun_status(status_raw or "")
    cfg["_otrun_status"], cfg["_hub"] = {h: dict(v) for h, v in status.items()}, hub
    return {"result": host_inputs_cached(K, AP, cfg, st, status, sched_dir, refresh=True), "violations": violations}


PROBE_BOOKS = ("bind_preflight", "bind_probe_host")      # state books the plan's probes fill (ssh to the gen hosts; 130 s on a loaded host)


def _entry_t(v):
    try:
        return max(float(v.get("t") or 0), float(v.get("sig_t") or 0)) if isinstance(v, dict) else 0.0
    except (TypeError, ValueError):
        return 0.0


def probe_books_load(st, sched_dir):
    """merge the shadow's cached probe verdicts into this pass's state copy: an entry the state lacks, or one the shadow probed (or
    re-signed) later than the state's.  The tick keeps the same books across ITS passes in the state file; the shadow never writes the state
    file, so without this every evaluation re-probed every group once the tick's entries passed BIND_SIG_RECHECK_S.  Entries keep the wave's
    own expiry (BIND_PREFLIGHT_TTL_S, the signature recheck) since they are the wave's own records."""
    try:
        c = json.loads((Path(sched_dir) / "cache" / "probe_books.json").read_text())
    except (OSError, ValueError):
        return 0
    n = 0
    for b in PROBE_BOOKS:
        mine = (c.get(b) or {}) if isinstance(c.get(b), dict) else {}
        book = st.setdefault(b, {})
        if not isinstance(book, dict):
            continue
        for k, v in mine.items():
            if k not in book or _entry_t(v) > _entry_t(book.get(k)):
                book[k] = v
                n += 1
    return n


def probe_books_save(st, sched_dir):
    try:
        write_json_atomic(Path(sched_dir) / "cache" / "probe_books.json", {b: st.get(b) or {} for b in PROBE_BOOKS})
    except (OSError, TypeError, ValueError):
        pass


_MISS = object()
DRIVE_LOCK_FDS = set()                                   # fds of the drive locks the daemon holds: every forked child closes its copies (only the
#                                                          daemon holds a die; a child never keeps a released die locked)


def close_drive_fds():
    for fd in list(DRIVE_LOCK_FDS):
        try:
            os.close(fd)
        except OSError:
            pass
    DRIVE_LOCK_FDS.clear()


PURE_MEMO = ("_code_only",)                              # pure text -> text functions the wave calls with the same input many times per pass


def memo_pure(K):
    """memoise the wave's pure text functions for this evaluation (same input -> same output; nothing else read): pin_api_gaps ran
    _code_only 2,937 times over ~1/10 as many distinct files (36 s of the first gated row of every die, hub profile 04:55)"""
    for name in PURE_MEMO:
        fn = getattr(K, name, None)
        if fn is None or getattr(fn, "_ot_sched_memo", False):
            continue
        memo = {}

        def wrapped(txt, _fn=fn, _memo=memo):
            if not isinstance(txt, str):
                return _fn(txt)
            k = hashlib.blake2b(txt.encode("utf-8", "surrogatepass"), digest_size=20).digest()
            if k not in _memo:
                _memo[k] = _fn(txt)
            return _memo[k]
        wrapped._ot_sched_memo = True
        setattr(K, name, wrapped)


def redirect_caches(K, AP, sched_dir):
    """point the wave's AP_DIR cache files at private copies in <sched>/cache: the host-tree receipt cache (copied fresh each pass, the
    shadow's own probe results added to the copy) and the phase-split diagnostic log.  Without this the sandbox refuses those writes and
    the wave recomputes / drops them (no verdict depends on them, but the refusals are noise and cost)."""
    cdir = Path(sched_dir) / "cache"
    cdir.mkdir(parents=True, exist_ok=True)
    rc = cdir / "host_tree_receipts.json"
    if hasattr(K, "_receipt_cache_path"):
        try:
            src = Path(AP.AP_DIR) / "host_tree_receipts.json"
            if src.exists():
                rc.write_bytes(src.read_bytes())
        except OSError:
            pass
        K._receipt_cache_path = lambda _AP: rc
    if hasattr(K, "PHASE_SPLIT_LOG"):
        K.PHASE_SPLIT_LOG = str(cdir / "kit_wave_phase_split.log")
    return {"receipts": str(rc)}


def _infra_rows_compat(K, AP, cfg, st, held):
    """an rt before kit_wave.infra_relaunch_rows: the same scan, as it was inline in _step"""
    for key, rec in K.rotate_dies(list(st["items"].items()), lambda kv: kv[1]["die"], st.get("pass_n")):
        try:
            due = K.infra_relaunch_due(cfg, rec, st)
            if not due or K.counted_now(cfg, st, rec["die"], rec["item"], rec.get("block_sha")):
                continue
            if (cfg.get("dies", {}).get(rec["die"]) or {}).get("block_identity", "raw") != "raw" or K.stop_reason(cfg, rec["die"], AP.AP_DIR):
                continue
            if K.superseded_unstarted(cfg, st, rec):
                continue
            if K.load_hold(cfg, rec["die"], rec["item"], rec.get("parent_item"), K.core_module(rec["item"])):
                held[rec["die"]] = held.get(rec["die"], 0) + 1
                continue
            if hasattr(K, "ensure_plan_view") and not K.ensure_plan_view(AP, st, cfg["dies"].get(rec["die"])):
                continue
        except Exception:                               # noqa: BLE001
            continue
        rec["status"] = "FAIL"
        if rec.get("kill_host"):
            cfg.setdefault("_avoid_host", {})[(rec["die"], rec["item"])] = rec["kill_host"]
        yield rec, {"item": rec["item"], "kind": rec.get("kind", "type"), "parent_item": rec.get("parent_item"),
                    "block_sha": rec.get("block_sha"), "replicas": rec.get("replicas"), "arm": rec.get("arm")}


def evaluate(dies, status_raw, rt_tools, sched_dir, ap_dir=None, coord=None, hub=HUB_NAME, owners_path=None, probe=True, drive=None):
    """one decision pass over `dies` (None = all) with the wave's own code, read-only.  Runs IN THE CALLER's process: call it in a fork.
    -> {"t", "wall_s", "dies": {die: {ok, why, picks, skip}}, "todo": [...], "would": [...], "refused": {die/item: gate}, "violations": [...]}"""
    t0 = time.time()
    violations, logs = [], []
    sys.dont_write_bytecode = True                      # an import must not try to write __pycache__ under the rt (refused by the sandbox)
    tmp = Path(sched_dir) / "tmp"                       # temp files of the wave code go under the sched dir, the only writable root
    tmp.mkdir(parents=True, exist_ok=True)
    os.environ["TMPDIR"] = str(tmp)
    import tempfile
    tempfile.tempdir = str(tmp)
    seeded = seed_caches(sched_dir)                     # the wave's own persistent caches, as private copies the child may write
    os.environ["OT_HOST_HEALTH_FILE"] = seeded["host_health"]
    install_sandbox([sched_dir], violations)
    AP, K = _import_wave(rt_tools)
    if hasattr(K, "DIGEST_CACHE"):
        K.DIGEST_CACHE = seeded["digests"]
    AP.DRY = True
    AP.KW_DETACH_PROBES = False
    if ap_dir:
        AP.AP_DIR = K.AP_DIR = Path(ap_dir)
    if coord:
        AP.COORD = Path(coord)
    AP.HUB_NAME = hub
    real_log, real_coord_append = AP.log, AP.coord_append
    drive = set(drive or ()) if hasattr(K, "DRIVER_DIES") and hasattr(K, "drive_launch") else set()   # an rt without drive v2 is never driven
    K.DRIVER_DIES.update(drive) if drive else None      # this process holds their drive lock (inherited from the daemon)
    real_caches = {n: getattr(K, n) for n in ("_receipt_cache_path", "_launch_safe_save", "PHASE_SPLIT_LOG") if hasattr(K, n)}
    redirect_caches(K, AP, sched_dir)                   # the wave's own cache/log writes go to private copies (they are refused elsewhere)
    memo_pure(K)
    AP.log = lambda m: logs.append(str(m))
    AP.coord_append = lambda rel, line: logs.append(f"[coord_append {rel}] {line}")
    K._launch_safe_save = lambda *a, **k: None          # the tick's refusal cache file is never written by the shadow
    K._launch_safe_path = lambda _AP: Path(sched_dir) / "launch_safe_cache.shadow.json"
    site_start, site_stop = refusal_site(K)
    K.launch_safe_cache_clear()
    cfg = K.load_config(K.read_config_text(AP))
    # the plan runs over ALL dies with the full config (cross-die terms: phase split, cap rotation, fleet, pilot map); `dies` only selects
    # whose rows get their launch gates evaluated
    if hasattr(K, "WJ"):                                # the hosts the wave stops / probes, from this config (as _step)
        try:
            K.WJ.set_fleet(K.WJ.fleet_from_cfg(cfg, hub))
        except Exception as e:                          # noqa: BLE001
            logs.append(f"set_fleet skipped: {type(e).__name__}: {e}")
    K.merge_auto_views(cfg, AP.AP_DIR)
    if hasattr(K, "merge_src_overlay"):
        K.merge_src_overlay(cfg, hub, lambda m: logs.append(str(m)))
    op = Path(owners_path or (Path(AP.AP_DIR) / "OWNERS.tsv"))
    owners = K.parse_owners(op.read_text() if op.exists() else "")
    status = K.parse_otrun_status(status_raw or "")
    st = K.load_state(AP.AP_DIR)
    st.setdefault("items", {})
    if hasattr(K, "pass_inputs"):                       # the pass's own derived inputs (hold records, tree switches, proofs, NEAR-COUNT, hub disk)
        K.pass_inputs(AP, cfg, st, AP.AP_DIR)
    else:                                               # an rt before pass_inputs: the dry `plan --json` inputs only
        try:
            cfg["_near_count"] = AP.parse_near_count(AP.read_coord(AP.NEAR_COUNT_FILE)) if hasattr(AP, "parse_near_count") else set()
        except Exception:                               # noqa: BLE001
            cfg["_near_count"] = set()
    try:
        import source_follow as SF                      # prepared-tree switches the tick applies in memory (collect_prepared is the tick's)
        SF.apply_ready(cfg, st)
    except Exception as e:                              # noqa: BLE001
        logs.append(f"source_follow.apply_ready skipped: {type(e).__name__}: {e}")
    K.prune_stale_retries(cfg, st)
    K.load_counter_signed(cfg)
    if hasattr(K, "host_inputs"):                       # the tick's own per-host derivation (disk fall, gen floor, work_root/spill/src probes)
        out_hi = host_inputs_cached(K, AP, cfg, st, status, sched_dir)
        logs.append(f"host inputs: {out_hi}")
    cfg["_otrun_status"], cfg["_hub"] = {h: dict(v) for h, v in status.items()}, hub
    out = {"t": t0, "dies": {}, "todo": [], "would": [], "refused": {}, "violations": violations, "infra": [], "tainted": {}}
    out["drive_capable"] = hasattr(K, "DRIVER_DIES") and hasattr(K, "drive_launch")
    out["driven"] = sorted(drive)
    keys = ("die", "item", "kind", "replicas", "block_sha", "parent_item", "infra")

    def taint(v0):
        """violations raised since v0 that are not known-benign: a refused write can flip a gate (the wave catches the PermissionError)"""
        return [v for v in violations[v0:] if not BENIGN_VIOLATION.search(v)]

    def attempt_key(die, r):
        """the key and attempt number launch() would use for this row"""
        ev = cfg["dies"][die]["event"]
        key = (r.get("arm") or {}).get("key") or K.item_key(die, ev, r["item"], r.get("block_sha"))
        prev = st["items"].get(key) or {}
        att = max([int(prev.get("attempt", 0))] + [int(v.get("attempt", 0)) for v in st["items"].values()
                                                   if v.get("die") == die and v.get("event") == ev and v.get("item") == r["item"]]) + 1
        return key, att, prev, ev

    def synth(die, r, line):
        """a dry launch leaves no row: put the row the real launch would have put in st, so later rows of this pass see it (one live
        attempt per item, retry-probe cohort, live-elsewhere, capacity), as they do in the tick"""
        try:
            key, att, prev, ev = attempt_key(die, r)
            m = re.search(r" gen (\S+?):", line)
            st["items"][key] = {"die": die, "item": r["item"], "parent_item": r.get("parent_item") or prev.get("parent_item"),
                                "kind": r.get("kind") or "type", "event": ev, "attempt": att, "block_sha": r.get("block_sha"),
                                "replicas": r.get("replicas"), "status": "LAUNCHING", "class": "", "unit": "shadow",
                                "gen_host": m.group(1) if m else None, "started": time.time(), "updated": time.time(), "_shadow": True}
        except Exception as e:                          # noqa: BLE001
            logs.append(f"synthetic row {die}/{r.get('item')}: {type(e).__name__}: {e}")

    def controller_keeps(die, r, unit):
        """the tick probes for a live controller of an existing attempt dir before launching; DRY skips that probe, so do it here (read-only)"""
        try:
            key, att, _, _ = attempt_key(die, r)
            jd = Path(AP.AP_DIR) / "kit_wave" / re.sub(r"[^A-Za-z0-9_.-]", "_", key) / f"a{att}"
            if not jd.is_dir() or not hasattr(K, "active_spec_controller"):
                return ""
            return K.active_spec_controller(AP, re.sub(r"\d+$", "", unit), jd / "spec.json") or ""
        except Exception:                               # noqa: BLE001
            return ""

    def one_row(r, part, gated=True):
        die = r["die"]
        rk = f"{die}/{r['item']}"
        tkey = {k: r.get(k) for k in keys}
        if any(f"{w['die']}/{w['item']}" == rk for w in part["would"]):
            return                                       # a second pick of an item this pass already launches (the tick keeps the first)
        if gated and not r.get("infra"):
            if K.load_hold(cfg, die, r["item"], r.get("parent_item"), K.core_module(r["item"])):
                part["refused"][rk] = "load_hold"
                return
            why = K.retry_probe_defer(cfg, st, die, r)
            if why:
                part["refused"][rk] = f"retry_probe_defer: {str(why)[:200]}"
                return
        if die in drive:
            return drive_row(r, part)
        n0, v0 = len(logs), len(violations)
        site_start()
        try:
            K.launch_safe(AP, cfg, st, die, {k: v for k, v in r.items() if k not in ("die", "infra")}, hub)
        except ShadowViolation as e:
            site_stop()
            part["refused"][rk] = f"TAINTED shadow-violation: {e}"
            part["tainted"][rk] = [str(e)]
            return
        except Exception as e:                          # noqa: BLE001
            site_stop()
            part["refused"][rk] = f"error: {type(e).__name__}: {e}"[:300]
            return
        site = site_stop()
        bad = taint(v0)
        if bad:
            part["refused"][rk] = f"TAINTED {bad[0][:200]}"
            part["tainted"][rk] = bad[:5]
            return
        new = logs[n0:]
        would = [ln for ln in new if ln.startswith(f"KIT-WAVE would launch {rk} ")]
        if would:
            um = re.search(r" unit (\S+?):", would[0])
            keep = controller_keeps(die, r, um.group(1)) if um else ""
            if keep:
                part["refused"][rk] = f"launch:LAUNCH-KEEP live controller {keep}"[:300]
                return
            synth(die, r, would[0])
            w_ = dict(tkey, line=would[0][:400])
            try:
                w_["mem_gb"] = float(K.opt(cfg, die, "place_mem_gb"))
                w_["hosts"] = [("localhost" if h == hub else h) for h in K.opt(cfg, die, "hosts")]
            except Exception:                           # noqa: BLE001
                pass
            part["would"].append(w_)
        else:
            hint = next((ln for ln in new if r["item"] in ln), "")
            part["refused"][rk] = (site or "unknown-return") + (f" | {hint[:240]}" if hint else "")

    def drive_row(r, part):
        """DRIVE MODE: the real launch of a driven die's row through kit_wave.drive_launch, which takes the die's launch lock, replaces `st`
        by the state file + journal, re-checks the in-flight caps, re-runs every gate and journals the launch row plus compare-and-set ops
        for every other state change.  The sandbox is lifted and the wave's real caches / log are restored for this call only; this process
        never writes the state file."""
        die, rk = r["die"], f"{r['die']}/{r['item']}"
        n0 = len(logs)

        def both(m):
            logs.append(str(m))
            real_log(m)
        shadow_caches = {n: getattr(K, n) for n in real_caches}
        AP.log, AP.coord_append = both, real_coord_append
        for n, v in real_caches.items():
            setattr(K, n, v)
        SANDBOX_ON[0], AP.DRY = False, False
        site_start()
        rec, ops = None, []
        try:
            try:
                rec, ops = K.drive_launch(AP, cfg, st, die, {k: v for k, v in r.items() if k not in ("die", "infra", "_item_edits")}, hub,
                                          infra=bool(r.get("infra")), item_edits=r.get("_item_edits"))
            except Exception as e:                      # noqa: BLE001  a raising launch leaves the row as it was (launch_safe's contract)
                rec = None
                part["refused"][rk] = f"drive error: {type(e).__name__}: {e}"[:300]
                both(f"OT-SCHED DRIVE error {rk}: {type(e).__name__}: {e}"[:400])
        finally:
            site = site_stop()
            SANDBOX_ON[0], AP.DRY = True, True
            for n, v in shadow_caches.items():
                setattr(K, n, v)
            AP.log, AP.coord_append = (lambda m: logs.append(str(m))), (lambda rel, line: logs.append(f"[coord_append {rel}] {line}"))
        part.setdefault("drive_n", {})[die] = part.setdefault("drive_n", {}).get(die, 0) + 1
        if rk in part["refused"] and part["refused"][rk].startswith("drive error") or any(
                m in ln for ln in logs[n0:] for m in DRIVE_FAIL_MARKS):
            part.setdefault("drive_bad", {})[die] = part.setdefault("drive_bad", {}).get(die, 0) + 1
        if rec:
            part["would"].append(dict({k: r.get(k) for k in keys}, line=f"LAUNCHED unit {rec.get('unit')}", launched=True,
                                      unit=rec.get("unit"), attempt=rec.get("attempt"), ops=len(ops or [])))
        elif rk not in part["refused"]:
            hint = next((ln for ln in logs[n0:] if r["item"] in ln), "")
            part["refused"][rk] = (site or "unknown-return") + (f" | {hint[:240]}" if hint else "")

    def new_part():
        return {"would": [], "refused": {}, "tainted": {}}

    def absorb(part):
        for k_ in ("drive_n", "drive_bad"):
            for d_, n_ in (part.get(k_) or {}).items():
                out.setdefault(k_, {})[d_] = out.setdefault(k_, {}).get(d_, 0) + n_
        out["would"] += part.get("would") or []
        out["refused"].update(part.get("refused") or {})
        out["tainted"].update(part.get("tainted") or {})

    # 1. the tick's INFRA relaunch scan (shared generator), each row launched (dry) before the next is scanned and before plan_dies
    held = {}
    part = new_part()
    items0 = {k: dict(v) for k, v in (st.get("items") or {}).items() if isinstance(v, dict) and v.get("die") in drive} if drive else {}
    it = (K.infra_relaunch_rows(AP, cfg, st, AP.AP_DIR, held) if hasattr(K, "infra_relaunch_rows")
          else _infra_rows_compat(K, AP, cfg, st, held))
    try:
        for rec, row in it:
            r = dict(row, die=rec["die"], infra=True)
            if rec["die"] in drive:                     # the scan's own edits of the old row (status, _avoid_host ...): drive_launch re-applies
                k_ = next((k for k, v in st["items"].items() if v is rec), None)     # them on the fresh state, the reload would drop them
                if k_ is not None and k_ in items0:
                    r["_item_edits"] = {k_: (items0[k_].get("unit"), {f: v for f, v in rec.items() if items0[k_].get(f, _MISS) != v})}
            out["infra"].append({k: r.get(k) for k in keys} | {"arm": r.get("arm")})
            if dies is None or rec["die"] in dies:
                one_row(r, part, gated=False)
            else:                                       # not evaluated, but the tick would launch it: keep it in the state for plan_dies
                synth(rec["die"], r, "")
    except Exception as e:                              # noqa: BLE001
        logs.append(f"infra-scan: {type(e).__name__}: {e}")
    absorb(part)
    # 2. the plan over all dies (cap, rotation, phase split, tiers are the wave's own)
    v_plan = len(violations)
    probe_books_load(st, sched_dir)                      # the shadow's own probe verdicts of earlier evaluations (the tick keeps its own in its state)
    res, todo = K.plan_dies(AP, cfg, st, owners, status, hub, probe=probe, log=lambda m: logs.append(str(m)))
    probe_books_save(st, sched_dir)
    out["plan_tainted"] = taint(v_plan)[:10]
    t_plan = time.time()
    out["plan_s"] = round(t_plan - t0, 2)
    for die, ok, why, picks, skip in res:
        if dies is not None and die not in dies:
            continue
        out["dies"][die] = {"ok": bool(ok), "why": str(why)[:300], "picks": [p.get("item") for p in picks],
                            "skip": {w: list(its) for w, its in (skip or {}).items()}}
    rows = [dict(r, die=die) for die, r in todo if dies is None or die in dies]
    out["todo"] = [{k: r.get(k) for k in keys} for r in out["infra"] if dies is None or r["die"] in dies] + [{k: r.get(k) for k in keys} for r in rows]
    # 3. launch gates.  The tick gates a die's rows one after the other, each seeing the launches before it.  Here each die is gated in its
    # own worker forked from this planner; in a big die the worker gates the FIRST row itself (warming the per-process memos: tool digests,
    # bind pins; and being first in the wave's order its verdict is the sequential one), then forks chunk workers over the rest, then gates
    # AGAIN, in the wave's order and after the synthetic rows of the WOULD rows before it, every WOULD row after the die's first.  The
    # gates are monotone in earlier launches (one live attempt, probe cohort, capacity, admit charges, claims only refuse more when more
    # launched), so a row refused in parallel is refused sequentially too, and the re-check makes the WOULD set the sequential one.
    by_die = {}
    for r in rows:
        by_die.setdefault(r["die"], []).append(r)
    done_t = {}

    def run_rows(rs):
        p_ = new_part()
        for r in rs:
            one_row(r, p_)
        return p_

    def fork_parts(tasks, fn):
        """[(label, arg)] -> [part] from forked workers (each inherits this process: memos, sandbox, synthetic rows)"""
        kids = []
        for _, arg in tasks:
            rr, ww = os.pipe()
            pid = os.fork()
            if pid == 0:
                try:
                    _die_with_parent()                  # a worker inherits the drive-lock fds: it must not outlive the evaluation
                    os.close(rr)
                    try:
                        res_ = fn(arg)
                        res_["violations"] = list(violations)
                    except BaseException as e:          # noqa: BLE001
                        res_ = {"error": f"{type(e).__name__}: {e}"}
                    with os.fdopen(ww, "wb") as f:
                        f.write(json.dumps(res_, default=str).encode())
                finally:
                    os._exit(0)                         # never unwind into the caller's code (a closed pipe raises past the write)
            os.close(ww)
            kids.append((pid, rr))
            CHILDREN.add(pid)
        got_all = _collect(kids, EVAL_TIMEOUT_S)
        for got in got_all:
            for v in got.pop("violations", None) or []:
                if v not in violations:
                    violations.append(v)
        return got_all

    def gate_die(rs):
        die = rs[0]["die"]
        parts, rest, n_workers = [], rs, 1
        if len(rs) >= 2 * ROWS_PER_CHUNK and ROW_WORKERS > 1:
            first = run_rows(rs[:1])
            if first["would"]:
                synth(die, rs[0], first["would"][0].get("line", ""))
            parts.append(first)
            rest = rs[1:]
        k = max(1, min(ROW_WORKERS, len(rest) // ROWS_PER_CHUNK))
        if k >= 2:
            chunks = [rest[c::k] for c in range(k)]
            for ch, got in zip(chunks, fork_parts([(die, ch) for ch in chunks], run_rows)):
                if got.get("error"):
                    for r in ch:
                        got.setdefault("refused", {})[f"{die}/{r['item']}"] = f"error: row worker: {got['error']}"[:300]
                parts.append(got)
            n_workers = k
        else:
            parts.append(run_rows(rest))
        merged = new_part()
        for pt in parts:
            merged["refused"].update(pt.get("refused") or {})
            merged["tainted"].update(pt.get("tainted") or {})
            merged["would"] += pt.get("would") or []
        order = {r["item"]: n for n, r in enumerate(rs)}
        wl = sorted(merged["would"], key=lambda w: order.get(w["item"], 1 << 30))
        merged["rechecked"] = 0
        if len(parts) > 1 and len(wl) > 1:
            rows_of = {r["item"]: r for r in rs}
            final = new_part()
            if not parts[0]["would"]:                   # the first WOULD came from a worker: its synthetic row is not in this process yet
                synth(die, rows_of[wl[0]["item"]], wl[0].get("line", ""))
            final["would"].append(wl[0])
            for w in wl[1:]:                            # sequential re-check, in order, after the synthetic rows before it
                merged["refused"].pop(f"{die}/{w['item']}", None)
                one_row(rows_of[w["item"]], final)
                merged["rechecked"] += 1
            merged["would"] = final["would"]
            merged["refused"].update(final["refused"])
            merged["tainted"].update(final["tainted"])
        else:
            merged["would"] = wl
        merged["workers"] = n_workers
        return merged

    for die in sorted(set(by_die) & drive):             # driven dies: real launches, sequential, in this process (never in a worker)
        results_d = run_rows(by_die.pop(die))
        done_t[die] = time.time()
        absorb(results_d)
    groups = sorted(by_die.items())
    results = []
    if len(groups) >= 2 and ROW_WORKERS > 1:
        for (die, rs), got in zip(groups, fork_parts(groups, gate_die)):
            if got.get("error"):
                for r in rs:
                    got.setdefault("refused", {})[f"{die}/{r['item']}"] = f"error: die worker: {got['error']}"[:300]
            done_t[die] = got.get("done_t")
            results.append(got)
    else:
        for die, rs in groups:
            results.append(gate_die(rs))
            done_t[die] = time.time()
    out["rechecked"] = sum(int(g.get("rechecked") or 0) for g in results)
    out["row_workers"] = sum(int(g.get("workers") or 1) for g in results)
    for g in results:
        absorb(g)
    out["launched"] = [w for w in out["would"] if w.get("launched")]     # drive mode: real launches (INFRA relaunches included)
    for die in out["dies"]:                             # a die without rows to gate is decided when the plan is
        out.setdefault("die_done_t", {})[die] = done_t.get(die) or (t_plan if die not in by_die else time.time())
    order = {(t["die"], t["item"]): i for i, t in enumerate(out["todo"])}
    out["would"].sort(key=lambda w: order.get((w["die"], w["item"]), 1 << 30))     # the wave's priority order, whatever worker decided it
    for die, v in out["dies"].items():                  # does a host freeing up change this die's decision?  (host events re-evaluate only these)
        n_todo = sum(1 for t in out["todo"] if t["die"] == die)
        res_ref = [k for k, why in out["refused"].items() if k.startswith(die + "/") and RESOURCE_REFUSAL.search(why)]
        v["resource_bound"] = bool(v["ok"] and (len(v["picks"]) > n_todo or res_ref or any(RESOURCE_REFUSAL.search(w) for w in v["skip"])))
    try:
        out["caps"] = {"max_inflight": int(cfg.get("max_inflight", K.DEFAULTS["max_inflight"])), "inflight": int(K.inflight(st))}
    except Exception:                                   # noqa: BLE001  no cap known: no trim
        pass
    out["wall_s"] = round(time.time() - t0, 2)
    out["log_tail"] = logs[-40:]
    return out


def _fork_eval(dies, status_raw, rt_tools, sched_dir, **kw):
    """start evaluate(dies) in a forked child -> (pid, read fd); the child writes one JSON document and exits"""
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:                                         # child
        os.close(r)
        _die_with_parent()
        close_drive_fds()
        code = 0
        try:
            try:
                os.nice(5)
            except OSError:
                pass
            if os.environ.get("OT_SCHED_PROFILE"):
                import cProfile
                import io
                import pstats
                pr = cProfile.Profile()
                res = pr.runcall(evaluate, dies, status_raw, rt_tools, sched_dir, **kw)
                buf_ = io.StringIO()
                pstats.Stats(pr, stream=buf_).sort_stats("cumulative").print_stats(45)
                res["profile"] = buf_.getvalue()[-12000:]
            else:
                res = evaluate(dies, status_raw, rt_tools, sched_dir, **kw)
        except BaseException as e:                       # noqa: BLE001
            res = {"error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
            code = 1
        try:
            data = json.dumps(res, default=str).encode()
            with os.fdopen(w, "wb") as f:
                f.write(data)
        finally:
            os._exit(code)                               # a dead daemon (closed pipe) never unwinds this child into the daemon loop
    os.close(w)
    CHILDREN.add(pid)
    return pid, r


CHILDREN = set()                                         # pids of evaluation children this process forked and has not reaped


def kill_children():
    """SIGTERM path: stop our own evaluation children (exact pids we forked; never a name or pattern)"""
    for pid in list(CHILDREN):
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            CHILDREN.discard(pid)


def reap_all():
    """FLEET-HEALTH 12-05: reap every exited child of this process.  Only called with no evaluation or subprocess in flight (daemon start, before the
    re-exec): the refresher pid was forgotten across os.execv, one zombie per runtime move (75 + 78 unreaped python3 after 6 days)"""
    n = 0
    while True:
        try:
            pid, _ = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            return n
        if not pid:
            return n
        CHILDREN.discard(pid)
        n += 1


def _collect(children, timeout):
    """read every (pid, fd) child to EOF within timeout -> [result dict] in the same order; a child past the deadline is killed (exact pid)"""
    bufs = {fd: b"" for _, fd in children}
    done_t = {}
    open_fds = set(bufs)
    deadline = time.time() + timeout
    while open_fds:
        left = deadline - time.time()
        if left <= 0:
            break
        rl, _, _ = select.select(list(open_fds), [], [], min(left, 5.0))
        for fd in rl:
            chunk = os.read(fd, 1 << 20)
            if chunk:
                bufs[fd] += chunk
            else:
                open_fds.discard(fd)                     # EOF: the child wrote its result and is exiting
                done_t[fd] = time.time()
    out = []
    for pid, fd in children:
        if fd in open_fds:
            try:
                os.kill(pid, signal.SIGKILL)             # our own child, exact pid
            except OSError:
                pass
            os.waitpid(pid, 0)
            CHILDREN.discard(pid)
            os.close(fd)
            out.append({"error": f"evaluation timed out after {timeout:.0f} s"})
            continue
        os.waitpid(pid, 0)
        CHILDREN.discard(pid)
        os.close(fd)
        if not bufs[fd]:
            out.append({"error": "evaluation child ended without a result (killed)"})
            continue
        try:
            got = json.loads(bufs[fd].decode())
            if isinstance(got, dict):
                got["done_t"] = done_t.get(fd)
            out.append(got)
        except ValueError:
            out.append({"error": "evaluation returned no JSON"})
    return out


def evaluate_forked(dies, status_raw, rt_tools, sched_dir, timeout=EVAL_TIMEOUT_S, **kw):
    """evaluate() in one forked child (sandbox + fresh module state per pass)"""
    return _collect([_fork_eval(dies, status_raw, rt_tools, sched_dir, **kw)], timeout)[0]


def merge_results(parts, dies):
    """one result from per-die children.  The global in-flight cap (max_inflight over all dies) is the only cross-die input of a decision: a child
    sees the whole budget, so the would-launch rows are trimmed to the budget in the wave's die order (sorted die names, as plan_dies) and the
    rest are REFUSED global-cap."""
    out = {"dies": {}, "todo": [], "would": [], "refused": {}, "violations": [], "infra": [], "wall_s": 0.0, "errors": {}}
    cap = None
    for die, r in zip(dies, parts):
        if r.get("error"):
            out["errors"][die] = r["error"]
            continue
        for k in ("todo", "would", "infra", "violations"):
            out[k] += r.get(k) or []
        out["dies"].update(r.get("dies") or {})
        out["refused"].update(r.get("refused") or {})
        out["wall_s"] = max(out["wall_s"], float(r.get("wall_s") or 0))
        out.setdefault("die_wall", {})[die] = r.get("wall_s")
        out.setdefault("die_done_t", {})[die] = r.get("done_t")
        c = r.get("caps") or {}
        if c.get("max_inflight") is not None:
            cap = int(c["max_inflight"]) - int(c.get("inflight") or 0)
    out["violations"] = sorted(set(out["violations"]))
    if cap is not None:
        keep, n = [], 0
        for w in sorted(out["would"], key=lambda w: (str(w.get("die")), 0 if w.get("infra") else 1)):
            if n < max(0, cap):
                keep.append(w)
                n += 1
            else:
                out["refused"][f"{w['die']}/{w['item']}"] = f"global-cap: max_inflight leaves {max(0, cap)}"
        out["would"] = keep
    if out["errors"] and not out["dies"]:
        out["error"] = "; ".join(f"{d}: {e}" for d, e in sorted(out["errors"].items()))[:2000]
    return out


def evaluate_one(dies, status_raw, rt_tools, sched_dir, timeout=EVAL_TIMEOUT_S, **kw):
    """the daemon's evaluator: one planner child over all dies (the wave's own cross-die plan), whose die workers evaluate the launch gates
    of the selected dies' rows in parallel.  An error is reported for every selected die (their rows keep their last decision)."""
    r = evaluate_forked(dies, status_raw, rt_tools, sched_dir, timeout=timeout, **kw)
    if r.get("error"):
        r["errors"] = {d: r["error"] for d in (dies or [])}
        r.pop("error", None) if dies else None
    if r.get("dies") is not None:
        r["die_wall"] = {d: round(float(t) - float(r.get("t") or t), 2) for d, t in (r.get("die_done_t") or {}).items() if t}
    return r


def evaluate_parallel(dies, status_raw, rt_tools, sched_dir, timeout=EVAL_TIMEOUT_S, **kw):
    """one forked child per die, all at once (a die's evaluation reads no other die), merged by merge_results"""
    dies = sorted(dies)
    children = [_fork_eval([d], status_raw, rt_tools, sched_dir, **kw) for d in dies]
    return merge_results(_collect(children, timeout), dies)


# ------------------------------------------------------------------------------------------------ the daemon
class RowBook:
    """per row: since when it is eligible (continuously), the event that made it so, the last decision.  Persisted in state.json so a restart
    keeps every row's eligibility clock."""

    def __init__(self, data=None):
        self.rows = dict((data or {}).get("rows") or {})

    def update(self, die_set, result, trigger, now, die_t=None):
        """apply one evaluation of die_set -> decision records (transitions only).  die_t: {die: decision time} when the dies finished at
        different times (a fast die's decision is not stamped with the slowest die's end)"""
        recs = []
        die_t = die_t or {}

        def t_of(key):
            return die_t.get(key.split("/", 1)[0], now)
        would = {f"{w['die']}/{w['item']}": w for w in result.get("would") or []}
        refused = result.get("refused") or {}
        for key, w in would.items():
            cur = self.rows.get(key)
            if not cur or cur.get("state") != "WOULD-LAUNCH":
                self.rows[key] = {"state": "WOULD-LAUNCH", "since": t_of(key), "trigger": trigger, "infra": bool(w.get("infra"))}
                recs.append({"t": t_of(key), "decision": "WOULD-LAUNCH", "row": key, "trigger": trigger, "infra": bool(w.get("infra")),
                             "eval_s": result.get("wall_s"), "host": w.get("host"), "line": w.get("line", "")[:300]})
            else:
                cur["last"] = now
        for key, why in refused.items():
            cur = self.rows.get(key)
            if not cur or cur.get("state") != "REFUSED" or cur.get("why") != why:
                self.rows[key] = {"state": "REFUSED", "since": t_of(key), "why": why, "trigger": trigger}
                recs.append({"t": t_of(key), "decision": "REFUSED", "row": key, "why": why, "trigger": trigger})
        for key, cur in list(self.rows.items()):
            die = key.split("/", 1)[0]
            if (die_set is None or die in die_set) and key not in would and key not in refused:
                if cur.get("state") in ("WOULD-LAUNCH", "REFUSED"):
                    recs.append({"t": t_of(key), "decision": "DROPPED", "row": key, "was": cur.get("state"), "trigger": trigger})
                self.rows.pop(key, None)
        return recs

    def dump(self):
        return {"rows": self.rows}


class Daemon:
    def __init__(self, sched_dir=None, ap_dir=None, coord=None, rt=None, dies=None, evaluator=None, hosts=None, sources=None, log=print):
        self.dir = Path(sched_dir or SCHED_DIR)
        self.ap_dir, self.coord = Path(ap_dir or AP_DIR), Path(coord or COORD)
        self.rt = Path(rt or RT_CURRENT)
        self.only = set(dies) if dies else None
        self.evaluator = evaluator or evaluate_one
        self.drive_enabled = DRIVE_ENABLED
        self.use_hi_refresher = evaluator is None        # the real evaluator only (tests inject their own)
        self.drive_locks = {}
        self.drive_fail = {}                             # die -> consecutive failed evaluations while driven
        self.drive_fail_t = {}                           # die -> when it was released for failing
        self.drive_miss_t = {}                           # die -> last "lock busy" log line
        self.drive_hb_t = {}                             # die -> last heartbeat touch
        self.drive_capable = False                       # the last evaluation's rt has kit_wave.drive_launch
        self.cfg_drive = set()
        self.hosts = hosts if hosts is not None else Hosts()
        self.log = log
        self.dir.mkdir(parents=True, exist_ok=True)
        spool_dir(self.dir).mkdir(parents=True, exist_ok=True)
        try:
            data = json.loads((self.dir / "state.json").read_text())
        except (OSError, ValueError):
            data = {}
        self.book = RowBook(data)
        self.dirty = {}                                  # die -> [event ids]
        self.first_dirty = None
        self.last_event = None
        self.last_reconcile = 0.0
        self.n_events = int(data.get("n_events") or 0)
        self.recent = {}                                 # event id -> (t, kind) of events not yet evaluated
        self.resource_bound = None                       # dies whose last decision a host event can change (None = unknown: all)
        self.t_collect = 0.0
        self.evals = []
        self.rt_target = self._rt_target()
        self.sources = sources if sources is not None else self._default_sources()
        self.ino = Inotify()
        for d in self._watch_dirs():
            self.ino.add(d)
        self.stop = False

    def config_dies(self):
        """the dies of the committed kit_wave.json (what the wave reads); a die the config does not name is OFF in the wave too"""
        rc, text = git(["show", f"HEAD:{CFG_REL}"], self.coord)
        try:
            c = json.loads(text) if rc == 0 else {}
            dies = sorted(c.get("dies") or {})
            self.cfg_drive = set(((c.get("sched") or {}).get("drive_dies")) or [])
        except ValueError:
            dies = []
        return [d for d in dies if self.only is None or d in self.only] or sorted(self.only or [])

    def sync_drive_locks(self):
        """hold the drive lock of every die kit_wave.json sched.drive_dies names (when OT_SCHED_DRIVE=1), release the others -> held set.
        A die another driver holds stays shadow-only here."""
        import fcntl
        if self.drive_enabled:                           # the committed sched.drive_dies, read on every evaluation (not only on reconcile)
            rc, text = git(["show", f"HEAD:{CFG_REL}"], self.coord)
            try:
                if rc == 0:                              # an unreadable config keeps the last known set
                    self.cfg_drive = set(((json.loads(text).get("sched")) or {}).get("drive_dies") or [])
            except (ValueError, AttributeError):
                pass
        want = set(getattr(self, "cfg_drive", set())) if self.drive_enabled else set()
        want -= {d for d, n in self.drive_fail.items() if n >= DRIVE_FAIL_RELEASE}
        if self.only is not None:
            want &= self.only
        for die in sorted(set(self.drive_locks) - want):
            self.release_drive(die)
            self.log(f"OT-SCHED DRIVE released {die}")
        for die in sorted(want - set(self.drive_locks)):
            try:
                f = open(drive_lock_path(self.ap_dir, die), "a")
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                f.close()
                if time.time() - self.drive_miss_t.get(die, 0.0) > 3600:
                    self.drive_miss_t[die] = time.time()
                    self.log(f"OT-SCHED DRIVE lock {die} busy (another driver, or a launcher probing it this instant): shadow only; "
                             "retried every evaluation, logged hourly")
                continue
            except OSError as e:
                self.log(f"OT-SCHED DRIVE lock {die} unavailable: {e}")
                continue
            self.drive_locks[die] = f
            DRIVE_LOCK_FDS.add(f.fileno())
            try:
                drive_hb_path(self.ap_dir, die).touch()  # owned from now: the tick must not wait for the first evaluation
            except OSError:
                pass
            self.log(f"OT-SCHED DRIVE took {die}: real launches for this die; the tick skips it while this daemon lives and decides it")
        return set(self.drive_locks)

    def release_drive(self, die):
        f = self.drive_locks.pop(die, None)
        if f is not None:
            DRIVE_LOCK_FDS.discard(f.fileno())
            f.close()

    def touch_drive_hb(self, die, now=None):
        try:
            p = drive_hb_path(self.ap_dir, die)
            p.touch()
            os.utime(p, None)
            self.drive_hb_t[die] = time.time() if now is None else now
        except OSError as e:
            self.log(f"OT-SCHED DRIVE heartbeat {die} not written: {e} (the tick takes the die once the heartbeat is 900 s old)")

    def drive_health(self, held, res):
        """after an evaluation: count failures per driven die it covered (an evaluation error, a die error, or every driven row of the die
        ending in a drive failure: error / LAUNCH-ABORT / lock skip / op log lost); release a die after DRIVE_FAIL_RELEASE in a row (its lock
        goes, the tick takes the die back at once; tried again after DRIVE_FAIL_RETRY_S).  A die that did not fail gets a fresh heartbeat,
        and only when the rt can drive (an rt without drive_launch drives nothing: the heartbeat ages and the tick takes the die)."""
        now = time.time()
        for die, t in list(self.drive_fail_t.items()):
            if now - t >= DRIVE_FAIL_RETRY_S:
                self.drive_fail.pop(die, None)
                self.drive_fail_t.pop(die, None)
        if not res.get("error"):
            self.drive_capable = bool(res.get("drive_capable"))
        errs = res.get("errors") or {}
        n_, bad = res.get("drive_n") or {}, res.get("drive_bad") or {}
        for die in held:
            failed = bool(res.get("error")) or die in errs or (n_.get(die, 0) > 0 and bad.get(die, 0) >= n_.get(die, 0))
            if failed:
                self.drive_fail[die] = self.drive_fail.get(die, 0) + 1
                if self.drive_fail[die] >= DRIVE_FAIL_RELEASE and die in self.drive_locks:
                    self.release_drive(die)
                    self.drive_fail_t[die] = now
                    self.log(f"OT-SCHED DRIVE released {die}: {self.drive_fail[die]} failed evaluations in a row; the tick launches it "
                             f"(retried after {DRIVE_FAIL_RETRY_S:.0f} s)")
                continue
            self.drive_fail.pop(die, None)
            if self.drive_capable:
                self.touch_drive_hb(die, now)

    def drive_heartbeats(self, now):
        """the daemon loop: a held, healthy die's heartbeat stays fresh between evaluations (an idle die is not evaluated for up to
        RECONCILE_S + EVAL_TIMEOUT_S, beyond kit_wave's 900 s)"""
        if not self.drive_locks or not getattr(self, "drive_capable", False):
            return
        for die in list(self.drive_locks):
            if self.drive_fail.get(die, 0) == 0 and now - self.drive_hb_t.get(die, 0.0) >= DRIVE_HB_TOUCH_S:
                self.touch_drive_hb(die, now)

    def _rt_target(self):
        try:
            return os.readlink(self.rt)
        except OSError:
            return str(self.rt)

    def rt_tools(self):
        """the wave code this daemon evaluates with: rt/<sha>/tools/autopilot, resolved once per rt move"""
        return str((self.rt.parent / self.rt_target if not os.path.isabs(self.rt_target) else Path(self.rt_target)) / "tools" / "autopilot")

    def _default_sources(self):
        return [GitSource("HEAD", self.coord, paths_cfg=True, paths_receipt=False),
                GitSource("origin/coord/state", self.coord, paths_cfg=False, paths_receipt=True),
                StateSource(self.ap_dir),
                FileSource("bind", [self.ap_dir / "bind_probe"]),
                FileSource("rows", [self.ap_dir / "OWNERS.tsv"]),
                FileSource("park", [self.ap_dir / "kit_wave.stop", self.ap_dir / "phase1_done_pct.txt"]),
                GlobSource("park", self.ap_dir, "kit_wave.*.stop", r"^kit_wave\.(.+)\.stop$"),
                FileSource("receipt", [COUNTER_CACHE])]

    def _watch_dirs(self):
        g = self.coord / ".git"
        return [d for d in (spool_dir(self.dir), g / "logs", g / "logs/refs/remotes/origin/coord", g / "refs/remotes/origin/coord",
                            self.ap_dir, self.ap_dir / "bind_probe") if d.is_dir()]

    # -- events
    def add_event(self, ev, now=None):
        now = time.time() if now is None else now
        self.n_events += 1
        ev = dict(ev)
        ev.setdefault("t", now)
        ev["id"] = self.n_events
        ev["seen"] = now
        append_jsonl(self.dir / "events.jsonl", ev)
        self.recent[ev["id"]] = (float(ev.get("t") or now), ev.get("kind"))
        die = ev.get("die") or "*"
        if self.only is not None and die != "*" and die not in self.only:
            return ev
        if ev.get("kind") == "host" and die == "*" and self.resource_bound is not None:
            for d in sorted(self.resource_bound):        # incremental: only dies whose last decision was limited by host resources
                self.dirty.setdefault(d, []).append(ev["id"])
            if self.resource_bound and self.first_dirty is None:
                self.first_dirty = now
            if self.resource_bound:
                self.last_event = now
            return ev
        self.dirty.setdefault(die, []).append(ev["id"])
        if self.first_dirty is None:
            self.first_dirty = now
        self.last_event = now
        return ev

    def collect_events(self, now=None):
        now = time.time() if now is None else now
        if now - self.t_collect < 1.0:                   # log.txt appends wake inotify many times a second: sources are swept at most once a second
            return []
        self.t_collect = now
        evs = drain_spool(self.dir)
        for s in self.sources:
            try:
                evs += s.poll()
            except Exception as e:                       # noqa: BLE001  a source error never stops the daemon
                self.log(f"OT-SCHED source {type(s).__name__} failed: {type(e).__name__}: {e}")
        try:
            evs += self.hosts.tick(now)
        except Exception as e:                           # noqa: BLE001
            self.log(f"OT-SCHED host poll failed: {type(e).__name__}: {e}")
        return [self.add_event(e, now) for e in evs]

    def due(self, now):
        """evaluate when the burst is quiet for DEBOUNCE_S, or has lasted COALESCE_MAX_S"""
        if not self.dirty:
            return False
        return now - (self.last_event or now) >= DEBOUNCE_S or now - (self.first_dirty or now) >= COALESCE_MAX_S

    # -- evaluation
    def run_eval(self, now=None, reconcile=False):
        now = time.time() if now is None else now
        dirty, self.dirty, self.first_dirty = self.dirty, {}, None
        die_set = None if (reconcile or "*" in dirty) else set(dirty)
        if self.only is not None:
            die_set = set(self.only) if die_set is None else die_set & self.only
        ids = sorted({i for v in dirty.values() for i in v})
        trigger = {"events": ids[-20:], "n": len(ids), "first_t": now if not ids else None, "reconcile": reconcile}
        got = [self.recent.pop(i) for i in ids if i in self.recent]
        if got:
            trigger["first_t"] = min(t for t, _ in got)
            trigger["kinds"] = sorted({k for _, k in got if k})
        status_raw = getattr(self.hosts, "raw", "")
        if die_set is None:
            die_set = set(self.config_dies())
        held_all = self.sync_drive_locks()               # all of them: a driven die outside this evaluation is still not "foreign" to it
        held = held_all & set(die_set)
        kw = {"drive": sorted(held_all)} if held_all else {}
        t0 = time.time()
        res = self.evaluator(sorted(die_set), status_raw, self.rt_tools(), str(self.dir), ap_dir=str(self.ap_dir), coord=str(self.coord), **kw)
        t1 = now + (time.time() - t0)                    # decision time = the loop clock + the evaluation wall
        self.drive_health(held, res)
        if res.get("error"):
            self.log(f"OT-SCHED eval error ({sorted(die_set) if die_set else 'all'}): {res['error']}")
            append_jsonl(self.dir / "evals.jsonl", {"t": t1, "dies": sorted(die_set) if die_set else "all", "error": res["error"],
                                                     "trace": res.get("trace", "")[-800:]})
            return res
        placed = fit_hosts(res.get("would") or [], getattr(self.hosts, "status", {}))
        for w, h in placed:
            w["host"] = h
        errs = res.get("errors") or {}
        if errs:
            self.log(f"OT-SCHED eval error in {sorted(errs)}: {'; '.join(str(v)[:200] for v in errs.values())}")
        die_t = {d: now + (float(t) - t0) for d, t in (res.get("die_done_t") or {}).items() if t}
        recs = self.book.update(set(die_set) - set(errs), res, trigger, t1, die_t=die_t)
        rb = set(self.resource_bound or ()) - set(die_set) if self.resource_bound is not None else set()
        known = {d for d, v in (res.get("dies") or {}).items() if v.get("resource_bound")}
        if self.resource_bound is None and set(die_set) >= set(self.config_dies() or die_set):
            self.resource_bound = known
        elif self.resource_bound is not None:
            self.resource_bound = rb | known     # an errored die keeps its rows (no information, no DROPPED)
        if reconcile:
            for r in recs:
                if r["decision"] == "WOULD-LAUNCH":
                    r["missed_event"] = True             # eligible without any event: the event model missed an input
        for w in res.get("launched") or []:             # drive mode: the launch itself, with its event -> launch delay
            t_l = die_t.get(w["die"], t1)
            recs.append({"t": t_l, "decision": "LAUNCHED", "row": f"{w['die']}/{w['item']}", "unit": w.get("unit"), "attempt": w.get("attempt"),
                         "ops": w.get("ops"), "trigger": trigger,
                         "event_to_launch_s": round(t_l - float(trigger.get("first_t") or t_l), 1)})
        for r in recs:
            append_jsonl(self.dir / "decisions.jsonl", r)
        summary = {"t": t1, "dies": sorted(die_set) if die_set else "all", "reconcile": reconcile, "wall_s": round(t1 - t0, 2),
                   "child_s": res.get("wall_s"), "trigger": trigger, "would": len(res.get("would") or []),
                   "refused": len(res.get("refused") or {}), "todo": len(res.get("todo") or []), "violations": res.get("violations") or [],
                   "errors": errs, "die_wall": res.get("die_wall") or {}, "plan_tainted": res.get("plan_tainted") or [],
                   "tainted": len(res.get("tainted") or {}), "row_workers": res.get("row_workers"), "plan_s": res.get("plan_s"),
                   "die_lat": {d: round(t - float(trigger.get("first_t") or now), 1) for d, t in die_t.items()} if trigger.get("n") and not reconcile else {},
                   "decisions": len(recs), "fit": sum(1 for _, h in placed if h), "dies_state": {d: (v.get("ok"), len(v.get("picks") or []))
                                                                                             for d, v in (res.get("dies") or {}).items()}}
        append_jsonl(self.dir / "evals.jsonl", summary)
        if res.get("violations"):
            self.log(f"OT-SCHED SHADOW-VIOLATION {res['violations'][:5]}")
        self.evals = (self.evals + [summary])[-50:]
        self.save(now=t1)
        return res

    def save(self, now=None):
        write_json_atomic(self.dir / "state.json", dict(self.book.dump(), n_events=self.n_events, t=now or time.time(), schema=SCHEMA))
        write_json_atomic(self.dir / "heartbeat.json", {"t": now or time.time(), "pid": os.getpid(), "mode": "shadow", "rt": self.rt_target,
                                                         "queue": sum(1 for r in self.book.rows.values() if r.get("state") == "WOULD-LAUNCH"),
                                                         "hosts": self.hosts.table() if hasattr(self.hosts, "table") else {},
                                                         "last_evals": self.evals[-5:]})

    def sd_notify(self, msg):
        addr = os.environ.get("NOTIFY_SOCKET")
        if not addr:
            return
        try:
            s = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
            s.connect("\0" + addr[1:] if addr.startswith("@") else addr)
            s.send(msg.encode())
            s.close()
        except OSError:
            pass

    def rt_moved(self):
        t = self._rt_target()
        return t != self.rt_target, t

    def refresh_host_inputs_bg(self, now):
        """start the host-input refresher (one at a time, every HOST_INPUTS_REFRESH_S); reap it without blocking"""
        pid = getattr(self, "hi_pid", None)
        if pid:
            try:
                done, _ = os.waitpid(pid, os.WNOHANG)
            except ChildProcessError:
                done = pid
            if not done:
                return
            CHILDREN.discard(pid)
            self.hi_pid = None
        if not self.use_hi_refresher or now - getattr(self, "hi_t", 0.0) < HOST_INPUTS_REFRESH_S:
            return
        self.hi_t = now
        status_raw, rt_tools = getattr(self.hosts, "raw", ""), self.rt_tools()
        pid = os.fork()
        if pid == 0:
            _die_with_parent()
            close_drive_fds()
            try:
                os.nice(10)
                refresh_host_inputs(status_raw, rt_tools, str(self.dir), ap_dir=str(self.ap_dir), coord=str(self.coord))
            except BaseException:                        # noqa: BLE001  a failed refresh leaves the cache to age out: inline probe then
                pass
            os._exit(0)
        CHILDREN.add(pid)
        self.hi_pid = pid

    def step(self, now=None):
        """one loop turn: collect events, evaluate when due, reconcile when due -> evaluated?"""
        now = time.time() if now is None else now
        self.collect_events(now)
        self.refresh_host_inputs_bg(now)
        self.drive_heartbeats(time.time())
        if now - self.last_reconcile >= RECONCILE_S:
            self.last_reconcile = now
            self.add_event({"kind": "reconcile", "die": "*", "src": "timer"}, now)
            self.run_eval(now, reconcile=True)
            return True
        if not self.dirty and now - getattr(self, "last_timer", 0.0) >= TIMER_S:
            self.last_timer = now
            tdies = sorted({k.split("/", 1)[0] for k, v in self.book.rows.items()
                            if v.get("state") == "REFUSED" and TIME_REFUSAL.search(str(v.get("why") or ""))})
            for d in tdies:
                self.add_event({"kind": "timer", "die": d, "src": "timer", "detail": {"why": "time-based refusal"}}, now)
        if self.due(now):
            self.run_eval(now)
            return True
        return False

    def serve(self, max_loops=None):
        reap_all()
        self.add_event({"kind": "start", "die": "*", "src": "daemon", "detail": {"rt": self.rt_target, "pid": os.getpid()}})
        self.last_reconcile = time.time()                # the start event already dirties every die
        self.sd_notify("READY=1")
        def _term(*_):
            self.stop = True
            kill_children()                              # an evaluation in flight ends now (its pipe closes), the loop exits
        signal.signal(signal.SIGTERM, _term)
        n = 0
        while not self.stop and (max_loops is None or n < max_loops):
            n += 1
            moved, tgt = self.rt_moved()
            if moved:
                me = os.path.abspath(sys.argv[0]) if sys.argv and sys.argv[0] else ""
                self.save()
                if me.startswith(str(self.rt) + "/") and os.path.exists(me):
                    self.log(f"OT-SCHED rt moved {self.rt_target} -> {tgt}: re-exec on the new code")
                    kill_children()                      # the new image does not know the refresher's pid: end it and reap before the exec
                    for pid in list(CHILDREN):
                        try:
                            os.waitpid(pid, 0)
                        except ChildProcessError:
                            pass
                        CHILDREN.discard(pid)
                    os.execv(sys.executable, [sys.executable, "-I", me] + sys.argv[1:])
                self.log(f"OT-SCHED rt moved {self.rt_target} -> {tgt}: evaluations use the new wave code")
                self.rt_target = tgt
                self.add_event({"kind": "config", "die": "*", "src": "rt", "detail": {"rt": tgt}})
            try:
                self.step()
            except Exception as e:                       # noqa: BLE001  one bad turn never ends the daemon
                self.log(f"OT-SCHED step failed: {type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
            self.save()
            self.sd_notify("WATCHDOG=1")
            wait = SWEEP_S
            if self.dirty:
                wait = max(0.2, min(wait, DEBOUNCE_S - (time.time() - (self.last_event or time.time()))))
            self.ino.wait(wait)


# ------------------------------------------------------------------------------------------------ compare: shadow vs tick
LAUNCH_RE = re.compile(r"^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) \S+ AUTOPILOT: KIT-WAVE LAUNCH (\S+?)/(\S+) \(")
TICK_RE = re.compile(r"^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) \S+ AUTOPILOT: TICK-TIMES total=(\d+)s")


def parse_ts(s):
    return time.mktime(time.strptime(s, "%Y-%m-%d %H:%M:%S"))


SWEEP_RE = re.compile(r"^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) \S+ AUTOPILOT: KIT-WAVE (?:RESTAGE|RETRY-HOST|HUNG-WATCH CANCEL) (\S+?)/([^\s:@]+)")


def tick_launches(log_path, since, tail_bytes=80 << 20, sweeps=None):
    """[(t, die/item)] of the tick's KIT-WAVE LAUNCH lines at or after since (reads the last tail_bytes of log.txt).  sweeps (a dict): filled
    with {die/item: [t]} of the tick's own RESTAGE / RETRY-HOST lines (collect-sweep relaunch decisions)"""
    out, ticks = [], []
    try:
        with open(log_path, "rb") as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - tail_bytes))
            data = f.read().decode(errors="replace")
    except OSError:
        return out, ticks
    for ln in data.splitlines():
        if "KIT-WAVE LAUNCH " in ln:
            m = LAUNCH_RE.match(ln)
            if m:
                t = parse_ts(m.group(1))
                if t >= since:
                    out.append((t, f"{m.group(2)}/{m.group(3)}"))
        elif sweeps is not None and ("KIT-WAVE RESTAGE " in ln or "KIT-WAVE RETRY-HOST " in ln or "KIT-WAVE HUNG-WATCH CANCEL " in ln):
            m = SWEEP_RE.match(ln)
            if m and parse_ts(m.group(1)) >= since - 3600:
                sweeps.setdefault(f"{m.group(2)}/{m.group(3)}", []).append(parse_ts(m.group(1)))
        elif "TICK-TIMES" in ln:
            m = TICK_RE.match(ln)
            if m and parse_ts(m.group(1)) >= since:
                ticks.append((parse_ts(m.group(1)), int(m.group(2))))
    return out, ticks


def compare(decisions, launches, since, until, grace_s=1800, slack_s=60, late_s=600, sweeps=None, sweep_s=900):
    """join shadow decisions with tick launches, by eligibility INTERVALS (a row is WOULD-LAUNCH from its WOULD record to the next
    REFUSED / DROPPED record of the row).
       agree       the tick launched the row while the shadow had it eligible (interval covers the launch, +-slack_s):
                   delay = launch - interval start (what event dispatch saves)
       tick-only   the tick launched, the shadow had it refused / unknown then: a shadow miss (input, event or timing), to explain;
                   rows the shadow had TAINTED (a refused sandbox write in the gate) are listed apart, not as misses
       shadow-only an eligibility interval longer than grace_s (open or closed) in which the tick never launched the row: tick wrong, or a
                   shadow gate gap (the permissive direction), to explain
    agree_frac = agree / (agree + tick_only + shadow_only)
    -> dict with the rows, the delay distribution and the flap count (rows that went WOULD -> not -> WOULD in the window)"""
    iv, last_ref = {}, {}
    for d in sorted(decisions, key=lambda r: r.get("t") or 0):
        row, t = d.get("row"), float(d.get("t") or 0)
        ivs = iv.setdefault(row, [])
        if d.get("decision") == "WOULD-LAUNCH":
            if not ivs or ivs[-1][1] is not None:
                ivs.append([t, None])
        elif d.get("decision") in ("DROPPED", "REFUSED"):
            if ivs and ivs[-1][1] is None:
                ivs[-1][1] = t
            if d.get("decision") == "REFUSED":
                last_ref.setdefault(row, []).append((t, str(d.get("why") or "")))
    agree, agree_late, tick_only, tainted, tick_sweep, used = [], [], [], [], [], {}
    for t, row in launches:
        hit = None
        for a, b in iv.get(row, []):
            if a <= t + slack_s and (b is None or b >= t - slack_s):
                hit = (a, b)
        late = next(((a, b) for a, b in iv.get(row, []) if t + slack_s < a <= t + late_s), None)
        if hit:
            agree.append({"row": row, "tick_t": t, "shadow_t": hit[0], "delay_s": round(t - hit[0], 1)})
            used.setdefault(row, []).append(t)
        elif late:
            # the same decision, reached after the tick launched: the row became eligible inside the tick's own pass (collect / RETRY-HOST
            # reclassify, which the shadow never runs) and the shadow saw it only on its next evaluation of the saved state
            agree_late.append({"row": row, "tick_t": t, "shadow_t": late[0], "lag_s": round(late[0] - t, 1)})
            used.setdefault(row, []).append(t)
        elif any(t - sweep_s <= x <= t for x in (sweeps or {}).get(row, [])):
            # the tick's collect sweep (RESTAGE / RETRY-HOST: a killed or restaged unit) decided this relaunch and launched it in the same pass;
            # the shadow runs no sweep and sees the row only after the tick saved, by when the new unit is live (LAUNCH-KEEP)
            tick_sweep.append({"row": row, "tick_t": t, "sweep_t": max(x for x in sweeps[row] if t - sweep_s <= x <= t)})
            used.setdefault(row, []).append(t)
        else:
            why = next((w for x, w in reversed(last_ref.get(row, [])) if x <= t + slack_s), "")
            (tainted if why.startswith("TAINTED") else tick_only).append({"row": row, "tick_t": t, "shadow_why": why[:200]})
    shadow_only = []
    for row, ivs in sorted(iv.items()):
        for a, b in ivs:
            end = until if b is None else b
            if a < since or end - a <= grace_s:
                continue
            if any(a - slack_s <= t <= end + slack_s for t in used.get(row, [])):
                continue
            shadow_only.append({"row": row, "eligible_since": a, "until": b, "waiting_s": round(end - a, 1), "open": b is None})
    flaps = sorted(r for r, ivs in iv.items() if sum(1 for a, _ in ivs if a >= since) > 1)
    delays = sorted(a["delay_s"] for a in agree)
    med = delays[len(delays) // 2] if delays else None
    n = len(agree) + len(agree_late) + len(tick_only) + len(shadow_only)
    return {"since": since, "until": until, "agree": agree, "agree_late": agree_late, "tick_sweep": tick_sweep, "tick_only": tick_only,
            "shadow_only": shadow_only,
            "tainted": tainted, "flaps": flaps, "n_tick_launches": len(launches),
            "agree_frac": round((len(agree) + len(agree_late)) / n, 4) if n else None,
            "tick_delay_median_s": med, "tick_delay_p90_s": delays[int(len(delays) * 0.9)] if delays else None}


# ------------------------------------------------------------------------------------------------ CLI
def cmd_compare(a):
    now = time.time()
    since = now - a.hours * 3600
    dec = read_jsonl(SCHED_DIR / "decisions.jsonl", since=since - 6 * 3600)
    sweeps = {}
    launches, ticks = tick_launches(AP_DIR / "log.txt", since, sweeps=sweeps)
    res = compare(dec, launches, since, now, sweeps=sweeps)
    evals = read_jsonl(SCHED_DIR / "evals.jsonl", since=since)
    lat = sorted(v for e in evals if not e.get("error") for v in (e.get("die_lat") or {}).values())     # per dirty die: first event -> its decision
    wl = sorted(round(float(d["t"]) - float(d["trigger"]["first_t"]), 1) for d in dec
                if d.get("decision") == "WOULD-LAUNCH" and float(d.get("t") or 0) >= since and (d.get("trigger") or {}).get("first_t")
                and not (d.get("trigger") or {}).get("reconcile"))
    res["would_launch_event_to_decision_median_s"] = wl[len(wl) // 2] if wl else None
    res["would_launch_n"] = len(wl)
    res["event_to_decision_median_s"] = lat[len(lat) // 2] if lat else None
    res["event_to_decision_p90_s"] = lat[int(len(lat) * 0.9)] if lat else None
    res["evals"] = len(evals)
    res["eval_errors"] = sum(1 for e in evals if e.get("error"))
    res["violations"] = sorted({v for e in evals for v in (e.get("violations") or [])})[:20]
    res["plan_tainted"] = sorted({v for e in evals for v in (e.get("plan_tainted") or [])})[:20]
    res["missed_event"] = sum(1 for d in dec if d.get("missed_event") and float(d.get("t") or 0) >= since)
    res["ticks"] = {"n": len(ticks), "median_s": sorted(x for _, x in ticks)[len(ticks) // 2] if ticks else None}
    if a.json:
        print(json.dumps(res, indent=1, default=str))
        return 0
    print(f"# ot-sched compare {now_s(since)} .. {now_s(now)}: tick launches {res['n_tick_launches']}, agree {len(res['agree'])} "
          f"({res['agree_frac']}; {len(res['agree_late'])} of them decided after the tick's own sweep made the row eligible), "
          f"tick-sweep relaunches {len(res['tick_sweep'])} (decided in the tick's collect sweep; not a dispatch decision), "
          f"tick-only {len(res['tick_only'])}, shadow-only {len(res['shadow_only'])}, tainted {len(res['tainted'])}, "
          f"flapping rows {len(res['flaps'])}; plan-phase taints {res['plan_tainted'] or 'none'}")
    print(f"# tick: eligible->launch median {res['tick_delay_median_s']} s p90 {res['tick_delay_p90_s']} s; passes {res['ticks']}")
    print(f"# shadow: event->decision median {res['event_to_decision_median_s']} s p90 {res['event_to_decision_p90_s']} s over {len(lat)} die evaluations; "
          f"WOULD-LAUNCH rows {res['would_launch_n']} with event->decision median {res['would_launch_event_to_decision_median_s']} s; "
          f"eval errors {res['eval_errors']}; missed-event rows {res['missed_event']}; violations {res['violations'] or 'none'}")
    for k in ("tick_only", "shadow_only", "tainted", "agree_late", "tick_sweep"):
        for r in res[k][:40]:
            print(f"{k}\t{r}")
    return 0


def cmd_status(a):
    try:
        hb = json.loads((SCHED_DIR / "heartbeat.json").read_text())
    except (OSError, ValueError):
        print("ot-sched: no heartbeat (daemon never ran here)")
        return 1
    age = time.time() - float(hb.get("t") or 0)
    print(f"ot-sched {hb.get('mode')} pid {hb.get('pid')} rt {hb.get('rt')} heartbeat {age:.0f} s ago, queue {hb.get('queue')}")
    for e in hb.get("last_evals") or []:
        print(f"  eval {now_s(e['t'])} dies {e.get('dies')} wall {e.get('wall_s')} s would {e.get('would')} refused {e.get('refused')} "
              f"trigger {(e.get('trigger') or {}).get('kinds')}")
    for h, v in sorted(((hb.get("hosts") or {}).get("hosts") or {}).items()):
        print(f"  host {h}: {v}")
    return 0 if age < 120 else 2


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("--once", action="store_true", help="one full evaluation now, print the summary, exit")
    s.add_argument("--dies", default="", help="comma list: only these dies (default all)")
    n = sub.add_parser("notify")
    n.add_argument("kind")
    n.add_argument("--die")
    n.add_argument("--item")
    n.add_argument("--src", default="cli")
    n.add_argument("kv", nargs="*")
    c = sub.add_parser("compare")
    c.add_argument("--hours", type=float, default=12.0)
    c.add_argument("--json", action="store_true")
    sub.add_parser("status")
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["notify"]:                           # a producer call: never an error, whatever its arguments
        try:
            a, extra = ap.parse_known_args(argv)
            kv = dict(x.split("=", 1) for x in list(a.kv) + list(extra) if "=" in x and not x.startswith("-"))
            notify(a.kind, die=a.die, item=a.item, src=a.src, **kv)
        except BaseException:                            # noqa: BLE001
            pass
        return 0
    a = ap.parse_args(argv)
    if a.cmd == "compare":
        return cmd_compare(a)
    if a.cmd == "status":
        return cmd_status(a)
    dies = [d for d in a.dies.split(",") if d] or None
    d = Daemon(dies=dies)
    if a.once:
        d.hosts.tick()
        d.dirty = {"*": [0]}
        res = d.run_eval(reconcile=True)
        print(json.dumps({k: res.get(k) for k in ("wall_s", "error", "violations")} |
                         {"would": [f"{w['die']}/{w['item']}@{w.get('host')}" for w in res.get("would") or []],
                          "refused": res.get("refused"), "dies": {k: (v["ok"], v["why"][:100], len(v["picks"])) for k, v in (res.get("dies") or {}).items()}},
                         indent=1, default=str))
        return 0 if not res.get("error") else 1
    d.serve()
    return 0


if __name__ == "__main__":
    sys.exit(main())
