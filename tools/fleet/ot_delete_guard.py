#!/usr/bin/env python3
"""ot_delete_guard: THE shared pre-delete check of every fleet cleaner (ot-autoclean delete(), wt-reaper, ot_disk_autoprune, ot_cleanup_*).
CLEAN-ALL-1115 postmortem (11-16): an urgent deleter descended into a tree it had kept as a whole and deleted every child that had no
reference of its own, hollowing live die source trees (and removed whole the src tree kit_wave.json names).  This module makes both
impossible.  refuse(target) -> None (may delete) or the reason string.  A target is refused when
  1. it is a symlink or its realpath differs (no aliases: the epyc4 loss),
  2. it IS, CONTAINS or lies INSIDE a protected path: kit_wave.json dies[*].src / item_inputs[*].src / plan dirs, any tree_switch_*.json
     marker tree, a bind of record (kit_rtl bind_out/asbuilt/script + dirs), prov_view_sources dirs,
  3. a live process names it by cwd, open file or command line, or it overlaps a live Explorer service dataset,
  4. it is a STRICT DESCENDANT of a source tree root (<lane>/kw45/<tree>/x, <lane>/src_*/x): trees are deleted WHOLE or not at all.
The protected list is built on the hub (build_protected) and pushed to every host as protected.txt (header '# built <epoch>'); a missing
or older-than-MAX_AGE_H list fails CLOSED for any tree root.  usage: ot_delete_guard.py build COORD_DIR OUT | check PATH [LIST]"""
import re
import stat
import subprocess
import glob, json, math, os, re, sys, time
import importlib.util as _ilu


# MARKER-READ-1216 (COORD, after PR #90): the non-blocking open and the marker read live in ot_marker now -- one home for the FIFO, byte,
# non-directory and message rules, after the same class was fixed four times on one predicate.  Loaded BY PATH, like not_record below: this guard
# is itself loaded by path by some callers, so a plain import would not find a sibling.  Re-exported here, so every existing caller of
# G.open_regular / G.NotRegular keeps working unchanged.
_om = _ilu.spec_from_file_location("ot_marker", os.path.join(os.path.dirname(os.path.realpath(__file__)), "ot_marker.py"))
_omm = _ilu.module_from_spec(_om); _om.loader.exec_module(_omm)
NotRegular = _omm.NotRegular
open_regular = _omm.open_regular
read_marker_line = _omm.read_marker_line
_nr = _ilu.spec_from_file_location("not_record", os.path.join(os.path.dirname(os.path.realpath(__file__)), "not_record.py"))   # the shared canary / test predicate, loaded by path (the guard itself is loaded by path)
_nrm = _ilu.module_from_spec(_nr); _nr.loader.exec_module(_nrm)
NOT_RECORD = _nrm.NOT_RECORD

DEFAULT_LIST = os.path.expanduser("~/.local/state/ot-delete-guard/protected.txt")
ALLOW_EXACT = os.path.expanduser("~/.local/state/ot-delete-guard/allow_exact.txt")   # COORD-ruled narrow exceptions: "<path>\t<expiry epoch>\t<reason>" per line
CURRENT_TREES = os.path.expanduser("~/.local/state/ot-delete-guard/current_trees.json")   # hub-built: {src_<die prefix>_: {"tree": name, "adopted_at": epoch}}
MAX_AGE_H = float(os.environ.get("OT_GUARD_MAX_AGE_H", "6"))
TREE_ROOT = re.compile(r"^(?P<root>/srv/opentallas-scratch[0-9]*/claude/(?:kw45/snap_[^/]+/[^/]+|kw45/[^/]+|[^/]+/src_[^/]+))(?:/(?P<rest>.+))?$")   # kw45/snap_<die>/<tree>: each snapshot is its own tree (CLEAN-AGGR-1121)
ROUTED_GRACE_H = float(os.environ.get("OT_GUARD_ROUTED_GRACE_H", "2"))
# CLEAN-AGGR-R2 (COORD / FABLE-FLOW-2000 item 5, 11-21): a signed result is kept until EXPORTED.  The hub signed store holds only the sign-off json, so it is
# not an export.  exported_records.txt is written by auto_export drain on the hub (sha256 of each exported sign-off record = AGIdock/rtx INDEX 'record' column,
# plus each INDEX ODB sha) and pushed to every host; hold_ids.txt lists autopilot ids / unit names / paths that must not be retired (COUNT-REVOKED, open re-LEC).
EXPORTED_LIST = os.path.expanduser("~/.local/state/ot-delete-guard/exported_records.txt")
HOLD_LIST = os.path.expanduser("~/.local/state/ot-delete-guard/hold_ids.txt")
EXPORTED_MAX_AGE_H = float(os.environ.get("OT_GUARD_EXPORTED_MAX_AGE_H", "48"))
SIGNED_VERDICT = re.compile(r"^(SIGNED|LOCAL_PASS|NEEDS_PARENT)")
SRV = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+")


def canon(p):
    return re.sub(r"opentallas-scratch[0-9]+", "opentallas-scratch2", p).replace("opentallas-scratch/", "opentallas-scratch2/").rstrip("/")


def _add(s, p):
    if isinstance(p, str) and p.startswith("/srv/"):
        s.add(canon(p))
        s.add(canon(os.path.dirname(p)) if os.path.basename(p) in ("bind_report.json", "asbuilt.json", "asbuilt.json.zst", "asbuilt.json.gz", "asbuilt_sources.json") else canon(p))


# COORD 11-18 (intel1 scratch2 at 5 GB, cleanup refused everything): a path in a die's work_root (a container of every attempt dir) or in free-text / history keys (note_*, *_prev*, evidence, gate,
# hold reasons: provenance prose and revert notes) is NOT a live owner of a tree.  Those keys are skipped, except for dies named in HISTORY_KEEP_DIES (HBM stays parked: its src_prev_* trees are wanted).
HISTORY_KEY = re.compile(r"^(work_root|job|dir_prev.*|note.*|.*_note|.*_notes|evidence|reason|enable_note|plan_note|tools_note|gate|retry_fix|hold_items.*|src_prev.*|queue_src_prev.*|plan_prev.*|gen_host_prev.*|.*_prev_.*|.*_prev|prev_.*)$")
HISTORY_KEEP_DIES = ("hbm",)


def _walk_paths(s, o, skip_history=False):
    if isinstance(o, dict):
        for k, v in o.items():
            if skip_history and HISTORY_KEY.match(str(k)):
                continue
            _walk_paths(s, v, skip_history)
    elif isinstance(o, list):
        for v in o:
            _walk_paths(s, v, skip_history)
    elif isinstance(o, str):
        for m in SRV.finditer(o):
            t = m.group().rstrip("/.-")
            if t.count("/") >= 5:                     # /srv/<scratch>/claude/<lane>/...: never the lane root itself, never a shorter prefix
                s.add(canon(t))


def build_protected(coord, marker_dir=None):
    """coord may be one dir or a list (hub clone + hub-coord copy): the union is protected"""
    if isinstance(coord, (list, tuple)):
        s = set()
        for c in coord:
            try:
                s |= build_protected(c, marker_dir)
            except (OSError, ValueError, KeyError):
                pass
        return s
    s = set(); cfg = json.load(open(os.path.join(coord, "autopilot/kit_wave.json")))["dies"]
    for d in cfg.values():
        for it in [d] + [i for i in (d.get("item_inputs") or {}).values() if isinstance(i, dict)]:
            _add(s, it.get("src")); _add(s, os.path.dirname(str(it.get("plan") or "")))
            kr = it.get("kit_rtl") or {}
            for k in ("bind_out", "asbuilt", "script"):
                _add(s, kr.get(k))
        for lst in (d.get("prov_view_sources") or {}).values():
            for c in lst if isinstance(lst, list) else [lst]:
                if isinstance(c, dict):
                    _add(s, c.get("dir")); _add(s, c.get("base"))
    # FLEET-OPS-R (COORD 11-16, E8 wave-src 364 GB): every absolute scratch path in a die block of kit_wave.json is a protected root, whatever its key
    # (src_prev_*, item_inputs, kit_rtl, plan dirs, prov_view_sources ...).  The named keys above are only the common ones; a path under any other key
    # (dies.hbm.src_prev_kw43fsp = .../wave-src/20261110hbm2/hbm) must protect its tree too.
    # superseded_trees is the recognized retirement queue, not a live owner.
    # Drop only a well-formed direct die queue; other/nested keys stay protected.
    # Manual protected paths are never subtracted from an existing list.
    for name, d in cfg.items():
        paths = d
        if isinstance(d, dict):
            queue = d.get("superseded_trees")
            if isinstance(queue, list) and all(isinstance(p, str) and os.path.isabs(p) for p in queue):
                paths = {k: v for k, v in d.items() if k != "superseded_trees"}
        _walk_paths(s, paths, skip_history=(name not in HISTORY_KEEP_DIES))
    for f in glob.glob(os.path.join(marker_dir or os.path.join(coord, "lanes/handoff"), "tree_switch_*.json")):
        try:
            _add(s, json.load(open(f)).get("tree"))
        except (OSError, ValueError):
            pass
    s.discard("")
    return s


def write_list(s, out):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True); tmp = out + ".tmp"
    with open(tmp, "w") as fh:
        fh.write("# built %d\n" % time.time()); fh.write("\n".join(sorted(s)) + "\n")
    os.replace(tmp, out)


def load_list(path=None, now=None):
    path = path or os.environ.get("OT_GUARD_LIST") or DEFAULT_LIST
    try:
        lines = open(path).read().splitlines()
        built = float(lines[0].split()[2]) if lines and lines[0].startswith("# built") else os.path.getmtime(path)
    except (OSError, ValueError, IndexError):
        return None, "protected list missing/unreadable"
    if (now or time.time()) - built > MAX_AGE_H * 3600:
        return None, "protected list older than %gh" % MAX_AGE_H
    me = self_alias()
    out = set()
    for l in lines:
        if l.startswith("/srv/"):
            out.add(canon(l))
        elif l.startswith("@") and " /srv/" in l:   # CLEAN-AGGR-R3: host-scoped (hub ot-run --hosts): applies on those hosts; unknown host = applies
            hs, p = l[1:].split(" ", 1)
            if me is None or me in hs.split(","):
                out.add(canon(p.strip()))
    return out, None


HOST_ALIAS = {"key-cardinal": "intel1", "tolerant-swine": "intel2", "dear-crayfish": "epyc2", "loved-redfish": "epyc7",
              "outgoing-giraffe": "epyc8", "renewed-glider": "epyc9", "civil-redfish": "epyc10", "mighty-parakeet": "epyc13", "exact-sole": "epyc14", "helped-puma": "intel3", "viable-ram": "epyc11", "open-snipe": "epyc12"}


def self_alias():
    """fleet alias of this host (ot-run --hosts names), or None when unknown (then every host-scoped line applies: fail closed)"""
    import socket
    h = os.environ.get("OT_HOST_ALIAS") or socket.gethostname()
    return HOST_ALIAS.get(h, h if h in HOST_ALIAS.values() else None)


_SSH_OPTS_WITH_VALUE = set("bcDEeFIiJLlmOopQRSWw")      # ssh options that take the next argument as a value


def cmd_targets(argv):
    """TOOLFIX 12-23 (COORD: a process on host B named the same absolute path as the delete on host A): the fleet aliases a client command line is ABOUT, or None when that is
    not clear (None = the line counts on every host, exactly as before).  Only two forms are scoped:
      ot-run --strict-host ... --hosts A[,B]   (argv[0] ot-run, or python .../ot-run): the job runs ONLY on A / B.  Without --strict-host --hosts is a candidate list (PIN-FALLBACK / spill
                                               may run it elsewhere): unclear;
      ssh [opts] HOST CMD...                   (CMD without ot-run / ssh / ot-fleet-hold): a scan / ls / du on HOST.
    Every host name must be a known fleet alias; `--hosts` given twice, a variable, a glob, any other word, and a SECOND fleet alias anywhere else in the command (`ssh B rsync A:/srv/..`,
    `ot-run --hosts B -- scp A:..`: the path is on A too) make the line unclear (PR-REVIEW-4 on #841)."""
    a = [x for x in argv if x != ""]
    if not a:
        return None
    base = lambda x: x.rsplit("/", 1)[-1]
    known = set(HOST_ALIAS.values())
    word = lambda h: re.compile(r"(?<![A-Za-z0-9_.-])" + re.escape(h) + r"(?![A-Za-z0-9_-])")

    def mentions_other(words, mine):
        return any(word(h).search(w) for w in words for h in known if h not in mine)
    if base(a[0]).startswith("python"):
        i = next((k for k, x in enumerate(a[1:], 1) if not x.startswith("-")), 0)
        if not i or base(a[i]) != "ot-run":
            return None
        a = a[i:]
    if base(a[0]) == "ot-run":
        if "--strict-host" not in a or a.count("--hosts") != 1 or a.index("--hosts") + 1 >= len(a):
            return None
        k = a.index("--hosts")
        hs = a[k + 1].split(",")
        if not hs or not all(h in known for h in hs):
            return None
        return None if mentions_other(a[1:k] + a[k + 2:], set(hs)) else frozenset(hs)
    if base(a[0]) == "ssh":
        k = 1
        while k < len(a) and a[k].startswith("-"):
            k += 2 if (len(a[k]) == 2 and a[k][1] in _SSH_OPTS_WITH_VALUE) else 1
        if k >= len(a):
            return None
        dest = a[k].rsplit("@", 1)[-1]
        if dest not in known:
            return None
        rest = a[k + 1:]
        if any(x in " ".join(rest) for x in ("ot-run", "ssh ", "ot-fleet-hold")) or mentions_other(rest, {dest}):
            return None                       # a remote ot-run decides by its own --hosts, a hop / copy names a second host: unclear
        return frozenset([dest])
    return None


def cmd_elsewhere(cmdline_text, me=None):
    """True when the command line (NUL or newline separated) is scoped to hosts that do NOT include this one (so it does not protect a path HERE); unknown self or unclear = False"""
    me = me or self_alias()
    if not me:
        return False
    tg = cmd_targets(cmdline_text.replace("\0", "\n").split("\n"))
    return tg is not None and me not in tg


_CACHE = {"t": float("-inf"), "v": ""}    # monotonic stamps (live_text): -inf, so no first call -- even seconds after boot -- reads as a fresh scan

# These managed Explorer/fleet-viz settings each name one absolute local path.
# Other environment values are never retained or searched.
EXPLORER_DATA_KEYS = {b"LV_STORE", b"FLEET_VIZ_REPO", b"FLEET_VIZ_STATE", b"DESIGN_INDEX",
                      b"TOKEN_DESIGN_MAP", b"EXPLORER_STATE"}
EXPLORER_CODE_DIRS = ("/tools/explorer", "/tools/fleet_viz", "/.local/share/fleet-viz")
SCRATCH_DATASET = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/[^/]+(?:/[^/].*)?")


class LiveText(str):
    """The usual process text plus separate canonical service datasets for overlap checks.
    kit_paths (KIT-SCOPE 12-17): the cwd and open-file paths of every process the scan could read, EXCEPT this process itself and real fleet input
    holders (ot_input_holder.py: they pin only their exact path, owner rule 6).  The parent and every further ancestor ARE included."""

    def __new__(cls, text, datasets, kit_paths=(), blind=None, hidden=0):
        entry = super().__new__(cls, text)
        entry.datasets = frozenset(datasets)
        entry.kit_paths = frozenset(kit_paths)
        entry.t = time.monotonic()              # when the scan was taken (monotonic: a wall-clock step cannot make an old scan look new)
        entry.blind = blind                     # why some other user's processes could not be read even as root (None: the scan saw every process)
        entry.hidden = hidden
        return entry


def explorer_process(cmdline, cwd):
    for arg in cmdline.split(b"\0", 6)[:6]:
        name = os.fsdecode(arg)
        if os.path.basename(name) == "design_dev_server.py":
            return True
        if os.path.basename(name) == "server.py":
            folder = os.path.dirname(os.path.normpath(os.path.join(cwd, name)))
            if folder.endswith(EXPLORER_CODE_DIRS):
                return True
    return False


def explorer_datasets(proc):
    try:
        with open(proc + "/environ", "rb") as f:
            env = f.read()
    except OSError:
        return set()
    paths = set()
    for field in env.split(b"\0"):
        key, _, value = field.partition(b"=")
        if key not in EXPLORER_DATA_KEYS:
            continue
        path = os.fsdecode(value)
        if SCRATCH_DATASET.fullmatch(path):
            path = os.path.realpath(path)
            if SCRATCH_DATASET.fullmatch(path):
                paths.add(path)
    return paths


def service_dataset_refusal(target, process_text):
    paths = getattr(process_text, "datasets", ())
    if paths:
        target = os.path.realpath(target)
        if any(path == target or path.startswith(target + "/") or target.startswith(path + "/") for path in paths):
            return "live Explorer service dataset"
    return None


def ancestor_pids(pid=None, proc="/proc"):
    """CLEAN-AGGR-R3 11-21: the caller's own process chain (pid -> init).  `timeout N ot-delete <path>` or an ssh `bash -c '... <path>'`
    named the target in an ANCESTOR cmdline, so the live check refused every delete run that way (s81-die-r3-e8 on epyc2/intel1)."""
    out, pid = set(), os.getpid() if pid is None else pid
    while pid > 1 and pid not in out:
        out.add(pid)
        try:
            pid = int(open(f"{proc}/{pid}/stat").read().rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            break
    return out


INPUT_HOLDER = "ot_input_holder.py"
PYTHON_EXE = re.compile(r"^python[0-9.]*$")
# KIT-SCOPE: the holder scripts that count -- a DEPLOYED runtime copy only (rt/current or rt/<12 hex>/tools/fleet/ot_input_holder.py), by realpath;
# the guard's own sibling (a lane worktree's copy) is not a holder
HOLDER_RT = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/rt/(?:current|[0-9a-f]{12})/tools/fleet/" + re.escape(INPUT_HOLDER) + r"$")   # as ot_copy_class.RT_TOOL
HOLDER_RT_REL = re.compile(r"^(?:current|[0-9a-f]{12})/tools/fleet/" + re.escape(INPUT_HOLDER) + r"$")
# on some hosts claude/rt is a symlink (to /home/ubuntu/hub-standby/rt): a deployed holder's realpath then lies under that root's realpath
HOLDER_RT_ROOTS = {os.path.realpath(r) for r in glob.glob("/srv/opentallas-scratch*/claude/rt")}
PYTHON_FLAGS = re.compile(r"^-[BdEhiIOqsSuvx]+$")     # interpreter flags without an argument that may stand before the script (python3 -u holder.py)


def input_holder_process(cmdline, cwd):
    """True only when the process IS the fleet's ot_input_holder.py: argv[0] is the script, or argv[0] is a python interpreter and argv[1] the script,
    and that argument's realpath (relative to the process cwd) is a deployed rt/(current|<12 hex>)/tools/fleet copy (HOLDER_RT, or under a symlinked
    rt root: HOLDER_RT_ROOTS).  The guard's own sibling (a lane worktree's copy) is not a holder.
    A wrapper that merely mentions the name (bash -c '... ot_input_holder.py', vim, tail -f) or a copy of that name anywhere else is a consumer."""
    argv = [os.fsdecode(a) for a in cmdline.split(b"\0")[:8]]
    if not argv or not argv[0]:
        return False
    script = ""
    if os.path.basename(argv[0]) == INPUT_HOLDER:
        script = argv[0]
    elif PYTHON_EXE.match(os.path.basename(argv[0])):
        rest = argv[1:]
        while rest and PYTHON_FLAGS.match(rest[0]):
            rest = rest[1:]
        script = rest[0] if rest else ""
    if os.path.basename(script) != INPUT_HOLDER:
        return False
    real = os.path.realpath(os.path.join(cwd, script))
    if not os.path.isfile(real):
        return False
    if HOLDER_RT.match(real):
        return True
    return any(real.startswith(r + "/") and HOLDER_RT_REL.match(real[len(r) + 1:]) for r in HOLDER_RT_ROOTS)


def live_text(skip=(), ttl=20):
    if time.monotonic() - _CACHE["t"] < ttl and not skip:
        return _CACHE["v"]
    v = _live_text(skip); _CACHE.update(t=time.monotonic(), v=v)
    return v


PROC_SUDO_S = float(os.environ.get("OT_GUARD_PROC_SUDO_S", "60"))


def _sudo_proc(paths, timeout):
    """`sudo -n find /proc/<pid>/cwd /proc/<pid>/fd ... -maxdepth 1 -printf '%p %l\\n'`: the root re-read of the /proc entries this user may not read
    (another user's process: EACCES).  Non-interactive, as ot-delete's sudo_rm.  The one seam for tests."""
    return subprocess.run(["sudo", "-n", "env", "LC_ALL=C", "find"] + list(paths) + ["-maxdepth", "1", "-printf", "%p %l\\n"], capture_output=True, text=True, timeout=timeout)


def _strip_deleted(x):
    return x[:-len(" (deleted)")] if x.endswith(" (deleted)") else x


def _proc_paths(p):
    """-> (cwd, [cwd and open-file links]) of the process dir p.  A process whose LEADER thread exited (ENOENT on <pid>/cwd while <pid> still
    exists; its <pid>/fd is then empty or EACCES) is read through its live threads, <pid>/task/<tid>/{cwd,fd} (PR #154 round 7, F1).
    PermissionError: another user's process (re-read as root by the caller); FileNotFoundError: the process is gone."""
    try:
        cwd = os.readlink(p + "/cwd")
        dirs, out = [p], [cwd]
    except FileNotFoundError:
        if not os.path.isdir(p):
            raise
        dirs, out, cwd = [], [], ""
        for tid in os.listdir(p + "/task"):
            d = p + "/task/" + tid
            try:
                c = os.readlink(d + "/cwd")
            except FileNotFoundError:
                continue                      # the exited leader, or a thread gone meanwhile
            cwd = cwd or c
            dirs.append(d); out.append(c)
        if not dirs:
            raise                             # no live thread: a zombie, as good as gone
    for d in dirs:
        try:
            names = os.listdir(d + "/fd")
        except PermissionError:
            raise
        except OSError:
            continue
        for f in names:
            try:
                out.append(os.readlink(d + "/fd/" + f))
            except OSError:
                pass
    return cwd, out


def _root_read(paths, timeout):
    """-> ({pid: [(kind, link)]}, blind reason or None) for /proc/<pid>[/task/<tid>]/{cwd,fd} read as root (_sudo_proc).  ENOENT (a process or
    thread that exited meanwhile) is not a failure; any other error, a failed run with no output, or no sudo makes the result blind."""
    per = {}
    try:
        r = _sudo_proc(paths, timeout)
    except Exception as e:  # noqa: BLE001
        return per, "sudo -n find failed (%s)" % type(e).__name__
    bad = [ln for ln in (r.stderr or "").splitlines() if ln.strip() and "No such file or directory" not in ln]   # a process that exited meanwhile is fine
    if r.returncode != 0 and (bad or not r.stdout):
        return per, "sudo -n find rc %s: %s" % (r.returncode, (bad[0] if bad else (r.stderr or "no output").strip())[:200])
    for ln in r.stdout.splitlines():
        path, _, link = ln.partition(" ")
        m = re.match(r"^/proc/(\d+)/(?:task/\d+/)?(cwd|fd/\d+)$", path)
        if m and link.startswith("/"):
            per.setdefault(int(m.group(1)), []).append((m.group(2), _strip_deleted(link)))
    return per, None


def _live_text(skip=()):
    ppid = os.getppid()
    t, datasets, kit_paths, me = [], set(), set(), {os.getpid(), ppid, *skip}
    anc = ancestor_pids()
    hidden = {}                          # pid -> (cmdline, kit_only): /proc entries this user may not read (another user's process)
    for p in glob.glob("/proc/[0-9]*"):
        pid = int(p[6:])
        # KIT-SCOPE (PR #154 re-review): the parent stays out of the process TEXT as before, but its cwd / open files are read for kit_paths: a stage-2
        # driver shell sitting in <kit>/s2close that calls ot-delete is a consumer of the kit.  Only this process itself (and explicit skips) is excluded.
        kit_only = pid == ppid and pid not in skip and pid != os.getpid()
        if pid in me and not kit_only:
            continue
        own, cwd = [], ""
        try:
            cmdline = b""
            if pid not in anc:            # an ancestor's cmdline is the delete request itself; its cwd / open files still count
                with open(p + "/cmdline", "rb") as f:
                    cmdline = f.read()
                ctext = cmdline.decode("latin1")
                if not cmd_elsewhere(ctext):          # TOOLFIX 12-23: `ssh epyc7 ls <path>` / `ot-run --hosts epyc9 --dir <path>` here protect the path on THAT host only
                    t.append(ctext.replace("\0", "\n"))   # RETIRE-FIX 12-06: argv is NUL separated; an argument that IS the dir was never matched
            cwd, own = _proc_paths(p)
            if not kit_only:
                t.extend(own)
            if b".py" in cmdline and explorer_process(cmdline, cwd):
                datasets.update(explorer_datasets(p))
        except PermissionError:
            hidden[pid] = (cmdline, kit_only)     # re-read as root below (PR #154 re-review B1: 447 of 1252 processes were silently dropped)
            continue
        except OSError:
            continue                              # gone
        # KIT-SCOPE: every process except this one and real input holders: the parent and every further ancestor (a watcher shell, a timeout / sudo
        # wrapper, an ot-run job) keep their cwd and open files
        if not input_holder_process(cmdline, cwd):
            kit_paths.update(canon_text(_strip_deleted(x)) for x in own if x.startswith("/"))
    blind, sudo_read = None, 0
    if hidden:
        # another user's process: its cwd and open files are re-read as root (sudo -n), like the root walk of run_find.  When that cannot be done,
        # the scan is BLIND for those processes: live_usage_refusal and kit-scope refuse instead of reading "not seen" as "not used".
        args = [q for pid in sorted(hidden) for q in ("/proc/%d/cwd" % pid, "/proc/%d/fd" % pid)]
        per, blind = _root_read(args, PROC_SUDO_S)
        if not blind:
            # F1: a hidden process whose leader thread exited has no <pid>/cwd: read its live threads' cwd / fd as root
            lead_gone = [pid for pid in sorted(hidden) if not any(kind == "cwd" for kind, _x in per.get(pid, ())) and os.path.isdir("/proc/%d" % pid)]
            targs = []
            for pid in lead_gone:
                try:
                    tids = os.listdir("/proc/%d/task" % pid)
                except OSError:
                    continue
                targs += [q for tid in tids for q in ("/proc/%d/task/%s/cwd" % (pid, tid), "/proc/%d/task/%s/fd" % (pid, tid))]
            if targs:
                per2, blind = _root_read(targs, PROC_SUDO_S)
                for pid, entries in per2.items():
                    per.setdefault(pid, []).extend(entries)
        if not blind:
            for pid, entries in per.items():
                cmdline, kit_only = hidden.get(pid, (b"", False))
                cwd = next((x for kind, x in entries if kind == "cwd"), "")
                for _kind, x in entries:
                    if not kit_only:
                        t.append(x)
                if not input_holder_process(cmdline, cwd):
                    kit_paths.update(canon_text(x) for _kind, x in entries)
                sudo_read += 1
    _CACHE["n"] = len(t)
    EVID["proc_hidden"] = {"n": len(hidden), "read_as_root": sudo_read, **({"blind": blind} if blind else {})}
    return LiveText("\n".join(t).replace("opentallas-scratch3", "opentallas-scratch2"), datasets, kit_paths, blind=blind, hidden=len(hidden))


def load_allow_exact(path=None, now=None):
    """{canon path} of the unexpired exact exceptions.  An exception lets ONE directory be deleted although a protected ancestor (a rows dir) contains it; it never lifts the protection of
    the directory itself, of anything protected INSIDE it, the live-process check or the newer-than-current rule."""
    now = time.time() if now is None else now
    out = set()
    try:
        for ln in open(path or ALLOW_EXACT):
            f = ln.rstrip("\n").split("\t")
            if len(f) >= 2 and f[0].startswith("/srv/") and float(f[1]) > now:
                out.add(canon(f[0]))
    except (OSError, ValueError):
        pass
    return out


def newer_than_current(target, current=None):
    """COORD 11-17 (QC M5T was retired while its apply was pending): a source tree whose manifest is NEWER than the moment its die adopted the current tree is an adoption in progress,
    never a superseded tree.  current = {prefix: {"tree": name, "adopted_at": epoch}} (default: the hub-built current_trees.json).  -> reason or ''"""
    if current is None:
        try:
            current = json.load(open(CURRENT_TREES))
        except (OSError, ValueError):
            return ""
    name = os.path.basename(os.path.abspath(target).rstrip("/"))
    # COORD RULING 11-22 03:05 (hub 6d564bb7): a lane's own superseded private work tree (name contains "_work") named EXACTLY in
    # OT_DELETE_SUPERSEDED_PRIVATE (colon list of tree roots) is retired by ruling, not an adoption in progress.  Every other check still applies.
    ok = [q.rstrip("/") for q in os.environ.get("OT_DELETE_SUPERSEDED_PRIVATE", "").split(":") if q]
    if "_work" in name and os.path.abspath(target).rstrip("/") in ok:
        return ""
    for prefix, row in (current or {}).items():
        if name.startswith(prefix) and name != row.get("tree") and not name.endswith((".part", ".building")):
            for f in (os.path.join(target, ".src-manifest.json"), target):
                try:
                    mt = os.stat(f).st_mtime
                    break
                except OSError:
                    continue
            else:
                return ""
            if mt > float(row.get("adopted_at") or 0) + 60:
                return "newer than the die's current tree %s (published after its adoption: apply pending / in progress)" % row.get("tree")
    return ""


ATTEMPT_DIR = re.compile(r"^(?P<item>.*/items/[^/]+)/attempt_(?P<n>\d+)(?:/|$)")
ROUTED_FILES = ("5_2_route.odb", "6_final.odb")


def _routed(attempt_dir):
    return any(glob.glob(os.path.join(attempt_dir, "**", "run", "results", "asap7", "*", "base", f), recursive=True) for f in ROUTED_FILES)


def routed_unsigned_refusal(t):
    """FABLE-FLOW-1555 (B): slice_station__t47 (14:06) and hd_ctl (14:58) lost their routed results to grt_arm_reclaim / auto_retire.attempt_candidates.  The one choke point refuses any target at or inside a
    kit-wave attempt dir that holds 5_2_route.odb or 6_final.odb, unless that attempt is SIGNED (a signoff.json with verdict SIGNED under it) or a NEWER attempt of the same item also holds routed results.
    -> reason or None"""
    m = ATTEMPT_DIR.match(t)
    if not m:
        return None
    ad = t[:m.end()].rstrip("/")
    if not os.path.isdir(ad) or not _routed(ad):
        return None
    # CLEAN-AGGR-1121 (OWNER 11-12: unsigned / failed results are deleted directly, 2 h grace after the job ends): a routed unsigned result older than the grace is
    # protected only by what protects any attempt -- a live / queued row listing it (build_protected_live.live_attempt_paths), PROTECTED-DBS, a live process.
    newest = max((os.path.getmtime(f) for x in ROUTED_FILES for f in glob.glob(os.path.join(ad, "**", "run", "results", "asap7", "*", "base", x), recursive=True)), default=0)
    if time.time() - newest > ROUTED_GRACE_H * 3600:
        return None
    for so in glob.glob(os.path.join(ad, "**", "signoff*.json"), recursive=True):
        try:
            if SIGNED_VERDICT.match(str(json.load(open_regular(so)).get("verdict") or "")):
                return None
        except (OSError, ValueError, AttributeError):
            continue
    n = int(m.group("n"))
    for other in glob.glob(m.group("item") + "/attempt_*"):
        k = re.search(r"attempt_(\d+)$", other)
        if k and int(k.group(1)) > n and _routed(other):
            return None
    return "routed result not signed and not superseded by a newer routed attempt (5_2_route.odb / 6_final.odb): " + os.path.basename(ad)


def attempt_dir_of(t):
    """the kit-wave attempt dir (.../items/<item>/attempt_N) t is or lies inside, else None"""
    m = ATTEMPT_DIR.match(t)
    return t[:m.end()].rstrip("/") if m else None


# CLEAN-AGGR-R3 (COORD 11-21: QC-RELAUNCH-R1 failed private slw_su_c kits refused because the die work_root kit-wave is protected whole):
# a private-spec kit dir .../kit-wave/<die>/<plan>/private/<LANE>/<kit> is a unit like attempt_N: an ANCESTOR entry does not protect it.
PRIVATE_KIT_DIR = re.compile(r"^.*/kit-wave/[^/]+/[^/]+/private/[^/]+/[^/]+(?=/|$)")


# CLEAN-DISK-0750 (COORD ruling 11-24): the old kw43-wave-1109 layout has no attempt_N dir: .../kit-wave/<die>/<event>/items/<item>/gen/... is the unit.  Like an attempt it is
# not held by the rows-container ANCESTOR entry, but only when it is old (LEGACY_MIN_AGE_H) and has no attempt_* child; listed-itself entries, .keep, leases, live
# processes and a signed record that is not exported still refuse (signed_unexported_refusal), unsigned old rows with no live ref may go.
LEGACY_ITEM_DIR = re.compile(r"^.*/kit-wave/[^/]+/[^/]+/items/[^/]+(?=/|$)")
LEGACY_MIN_AGE_H = 6.0


def legacy_item_dir_of(t):
    m = LEGACY_ITEM_DIR.match(t)
    if not m:
        return None
    d = t[:m.end()].rstrip("/")
    try:
        if not os.path.isdir(d) or os.path.islink(d) or any(n.startswith("attempt_") for n in os.listdir(d)):
            return None
        if time.time() - os.stat(d).st_mtime < LEGACY_MIN_AGE_H * 3600:
            return None
    except OSError:
        return None
    return d


def unit_dir_of(t):
    """the attempt_N dir or private-spec kit dir t is or lies inside, else None"""
    ad = attempt_dir_of(t)
    if ad:
        return ad
    m = PRIVATE_KIT_DIR.match(t)
    return m.group(0).rstrip("/") if m else None


# CLEAN-AGGR-R3 (COORD 11-21): a kit carries COPIES of its child views' sign-offs as inputs (gen/<item>/ft_physical/<child>/signoff.json, the view
# cache, rtl/, plandir/); a copied record is not this unit's result and must not make a failed kit "signed".
COPIED_INPUT_DIRS = {"ft_physical", ".cache", "rtl", "plandir"}


def attempt_signed(ad):
    """a signoff*.json with verdict SIGNED / LOCAL_PASS* / NEEDS_PARENT under the attempt dir (LOCAL_PASS counts as signed, CLEAN-AGGR-R2),
    not counting copies inside the unit's input dirs (COPIED_INPUT_DIRS)"""
    for so in glob.glob(os.path.join(ad, "**", "signoff*.json"), recursive=True):
        if COPIED_INPUT_DIRS & set(os.path.relpath(so, ad).split(os.sep)[:-1]):
            continue
        try:
            if SIGNED_VERDICT.match(str(json.load(open_regular(so)).get("verdict") or "")):
                return True
        except FileNotFoundError:
            continue                  # dangling link / vanished
        except OSError:
            return True               # FIFO, device, unreadable: a record that cannot be read protects (fail closed)
        except (ValueError, AttributeError):
            continue
    return False


def load_exported(path=None, now=None):
    """-> set of exported sha256 (records and ODBs), or None when the list is missing, unreadable or older than EXPORTED_MAX_AGE_H (callers fail closed)"""
    now = time.time() if now is None else now
    try:
        with open(path or EXPORTED_LIST) as f:
            head = f.readline()
            m = re.match(r"# built (\d+)", head)
            if not m or now - int(m.group(1)) > EXPORTED_MAX_AGE_H * 3600:
                return None
            return {ln.split("\t")[0].strip() for ln in f if re.match(r"[0-9a-f]{64}", ln)}
    except OSError:
        return None


def load_hold(path=None):
    """-> set of hold tokens (autopilot ids, unit dir names, /srv paths); missing file = empty"""
    try:
        return {ln.split("\t")[0].strip() for ln in open(path or HOLD_LIST) if ln.strip() and not ln.startswith("#")}
    except OSError:
        return set()


def signed_records(t):
    """-> [(sha256 of the sign-off bytes, relpath)] of every SIGNED / LOCAL_PASS* / NEEDS_PARENT signoff json at or under t (symlinks not followed)"""
    import hashlib
    out = []
    for d, ds, fs in os.walk(t):
        ds[:] = [x for x in ds if not os.path.islink(os.path.join(d, x))]
        for f in fs:
            if f != "signoff.json" and not f.endswith(".signoff.json"):
                continue
            p = os.path.join(d, f)
            try:
                if not os.path.islink(p) and os.path.lexists(p) and not os.path.isfile(p):
                    out.append(("non-regular:" + os.path.relpath(p, t), os.path.relpath(p, t)))     # FIFO etc.: never in the export list -> refused
                    continue
                if os.path.islink(p) or os.path.getsize(p) > 8e6:
                    continue
                raw = open_regular(p).read()
                if SIGNED_VERDICT.match(str(json.loads(raw).get("verdict") or "")):
                    out.append((hashlib.sha256(raw).hexdigest(), os.path.relpath(p, t)))
            except (OSError, ValueError, AttributeError):
                continue
    return out


CLOSED_PART = re.compile(r"/autopilot/closed(/|$)")


def closed_unit_refusal(t, exported=None, hold=None):
    """CLEAN-AGGR-R2: a target at, inside or above an autopilot/closed unit is refused while (1) it holds a signed / LOCAL_PASS record that is not
    exported (record sha not in exported_records.txt; a missing or stale list exports nothing), or (2) the unit is on hold (COUNT-REVOKED, open re-LEC).
    -> reason or None.  Only autopilot/closed targets are walked (the unit dirs are small apart from their DBs)."""
    if not CLOSED_PART.search(t) and not os.path.isdir(os.path.join(t, "autopilot", "closed")) and not t.endswith("/autopilot"):
        return None
    if not os.path.isdir(t):
        return None
    hold = load_hold() if hold is None else hold
    if hold:
        for d, ds, fs in os.walk(t):
            ds[:] = [x for x in ds if not os.path.islink(os.path.join(d, x)) and x not in ("run", "results", "base", "objects")]
            if os.path.basename(d) in hold or d in hold or canon(d) in hold:
                return "unit on hold (hold_ids.txt: COUNT-REVOKED / open re-LEC): " + os.path.basename(d)
            if "AUTOPILOT.json" in fs:
                try:
                    if str(json.load(open_regular(os.path.join(d, "AUTOPILOT.json"))).get("id")) in hold:
                        return "unit on hold (hold_ids.txt autopilot id): " + os.path.basename(d)
                except NotRegular:
                    return "unit on hold check cannot read AUTOPILOT.json (not a regular file; fail closed): " + os.path.basename(d)
                except (OSError, ValueError, AttributeError):
                    pass
    recs = signed_records(t)
    if not recs:
        return None
    exported = load_exported() if exported is None else exported
    if exported is None:
        return "signed record(s) present and exported_records.txt missing or stale (signed results are kept until exported): " + recs[0][1]
    miss = [r for s_, r in recs if s_ not in exported]
    if miss:
        return "signed record not exported (%d of %d, e.g. %s)" % (len(miss), len(recs), miss[0])
    return None


def own_signed_records(t, host=None):
    """Signed result records under t, including a returned result whose exact final ODB is local.

    Imported child views and repo content remain outside the result inventory.
    """
    import hashlib, socket
    host = host or socket.gethostname()
    root = os.path.realpath(t)
    out = []
    for d, ds, fs in os.walk(t):
        ds[:] = [x for x in ds if not os.path.islink(os.path.join(d, x)) and x not in COPIED_INPUT_DIRS
                 and not (x in ("die_plan", "ref_tile") and os.path.basename(d) == "physical" and os.path.isdir(os.path.join(d, "die_plan")))]
        # physical/die_plan + physical/ref_tile of a source tree (has physical/die_plan) = git-tracked plan / signed view content (in main), not a result
        # (CLEAN-AGGR-R3 11-22: 13 main ref_tile views refused every tree copy on intel2 at 96 %)
        for f in fs:
            if f != "signoff.json" and not f.endswith(".signoff.json"):
                continue
            q = os.path.join(d, f)
            try:
                if not os.path.islink(q) and os.path.lexists(q) and not os.path.isfile(q):
                    out.append(("non-regular:" + os.path.relpath(q, t), os.path.relpath(q, t)))     # FIFO etc.: never in the export list -> refused
                    continue
                if os.path.islink(q) or os.path.getsize(q) > 8e6:
                    continue
                raw = open_regular(q).read()
                rec = json.loads(raw)
                if not SIGNED_VERDICT.match(str(rec.get("verdict") or "")):
                    continue
                if rec.get("host") and str(rec.get("host")) != host:
                    # A sealed return keeps the producer hostname but can leave the last final DB here.
                    inputs = rec.get("inputs")
                    odb = inputs.get("odb") if isinstance(inputs, dict) else None
                    if (not isinstance(odb, str) or not os.path.isabs(odb)
                            or os.path.basename(odb) != "6_final.odb"
                            or os.path.commonpath((root, os.path.realpath(odb))) != root
                            or os.path.islink(odb) or not os.path.isfile(odb)):
                        continue
                out.append((hashlib.sha256(raw).hexdigest(), os.path.relpath(q, t)))
            except (OSError, ValueError, AttributeError):
                continue
    return out


def _record_scope(t, rel):
    """the part of a record's path the canary / test predicate looks at: below the scratch lane root (.../claude/), so a test or tmp ancestor of the
    scratch disk (pytest-of-x/test_y) never turns a real kit into a 'test run'; without a /claude/ component only t's own name and below."""
    full = os.path.join(os.path.abspath(t), rel)
    i = full.rfind("/claude/")
    return full[i:] if i >= 0 else "/" + os.path.join(os.path.basename(os.path.abspath(t)), rel)


def signed_unexported_refusal(t, exported=None, host=None):
    """CLEAN-AGGR-R3 (COORD 11-22 class bug: sle_st_b_v2__cl14c98df5__pv41c959f3 attempt_2 went to ot-auto-retire 11-21 17:01 and its closed unit to ot-delete at
    19:24 while its SIGNED record 8f88a85b... was never exported): ANY target -- attempt, lane dir, kit, tree -- holding this host's signed record whose sha256 is
    not in exported_records.txt (the auto_export ledger / rtx-pro INDEX record column) is refused; a missing or stale list exports nothing (fail closed)."""
    if not os.path.isdir(t) or os.path.islink(t):
        return None
    recs = own_signed_records(t, host)
    # DISK-RECLAIM 11-25 (COORD ruling): a canary / test run is never exported (auto_export sets it aside), so it is never "not exported": same predicate
    recs = [(s_, r) for s_, r in recs if not NOT_RECORD.search(_record_scope(t, r))]
    if not recs:
        return None
    exported = load_exported() if exported is None else exported
    if exported is None:
        return "signed record(s) present and exported_records.txt missing or stale (signed results are kept until exported): " + recs[0][1]
    miss = [r for s_, r in recs if s_ not in exported]
    if miss:
        return "signed record not exported (%d of %d, e.g. %s)" % (len(miss), len(recs), miss[0])
    return None


def signed_attempt_exported(ad, exported=None):
    """True when the attempt holds own signed records and every one is in the verified archive index; a missing / stale index, no own record or any
    unexported record -> False (fail closed: the ancestor protection stays)"""
    try:
        recs = own_signed_records(ad)
        return bool(recs) and signed_unexported_refusal(ad, exported) is None
    except OSError:
        return False


# P-CLEANUP-LIVE-STORE / ELEMB-CV-LOSS (COORD 11-27 10:41): a recovery-tier or archive-tier tree went to ot-delete although a kit DB under it had a SIGNED
# sign-off (the second json in its signoff dir) and was not in the artifact INDEX; the filter had read only the first json.  Here: in a tree whose path names a
# recovery / archive tier, EVERY json of a kit's signoff dir is read, and one SIGNED verdict makes each 6_final.odb under that kit hold until its DB sha256 is in
# the INDEX sha256 column (the artifact INDEX.tsv).  No readable INDEX = refuse (fail closed).
TIER_RE = re.compile(r"recover|archive|signed-export|wave-recovery", re.I)
SIGNED_INDEX_PATHS = [os.path.expanduser("~/signed-export-1114/INDEX.tsv")]


def _index_db_shas(paths=None):
    out = set()
    ok = False
    for pth in (paths or ([os.environ["OT_SIGNED_INDEX"]] if os.environ.get("OT_SIGNED_INDEX") else SIGNED_INDEX_PATHS)):
        try:
            with open(pth, errors="replace") as f:
                hdr = f.readline().rstrip("\n").split("\t")
                col = hdr.index("sha256") if "sha256" in hdr else 7
                for ln in f:
                    c = ln.rstrip("\n").split("\t")
                    if len(c) > col and re.fullmatch(r"[0-9a-f]{64}", c[col]):
                        out.add(c[col])
            ok = True
        except OSError:
            continue
    return out if ok else None


def _sha256_file(pth):
    import hashlib
    h = hashlib.sha256()
    with open_regular(pth) as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def recovery_tier_refusal(t, index=None):
    t = os.path.abspath(t)
    if not TIER_RE.search(t) and not any(TIER_RE.search(x) for x in [os.path.basename(t)]):
        return None
    if not os.path.isdir(t) or os.path.islink(t):
        return None
    idx = _index_db_shas() if index is None else index
    held = []
    for dp, dn, fn in os.walk(t):
        if os.path.basename(dp) != "signoff":
            continue
        signed = False
        for f in fn:
            if f.endswith(".json"):
                try:
                    d = json.load(open_regular(os.path.join(dp, f)))
                except FileNotFoundError:
                    continue
                except OSError:
                    return "recovery/archive tier signoff record unreadable or not a regular file (fail closed): " + os.path.join(dp, f)
                except ValueError:
                    continue
                if isinstance(d, dict) and str(d.get("verdict") or d.get("status")) == "SIGNED":
                    signed = True
        if not signed:
            continue
        kit = os.path.dirname(dp)
        for xp, xd, xf in os.walk(kit):
            if "6_final.odb" in xf:
                held.append(os.path.join(xp, "6_final.odb"))
    if not held:
        return None
    if idx is None:
        return "recovery/archive tier holds SIGNED kit DB(s) and no readable artifact INDEX (fail closed): " + held[0]
    for odb in held:
        try:
            sha = _sha256_file(odb)
        except OSError:
            return "recovery/archive tier SIGNED kit DB unreadable: " + odb
        if sha not in idx:
            return "recovery/archive tier holds a SIGNED kit DB whose sha256 %s is not in the artifact INDEX (export before cleanup): %s" % (sha[:12], odb)
    return None



# FLEET-R3 12-03: the one .keep the repository itself tracks; every source copy carries it, it is nobody's hold
TRACKED_KEEP = "/results/rtl/dsrom_recovery_20261004/levers/.keep"


def nested_keep(target):
    """the first .keep strictly below directory `target` (symlinks not followed), or None"""
    if os.path.islink(target) or not os.path.isdir(target):
        return None
    for dp, _dns, fns in os.walk(target):
        if ".keep" in fns or ".keep" in _dns:
            k = os.path.join(dp, ".keep")
            if not k.endswith(TRACKED_KEEP):
                return k
    return None


def keep_refusal(target):
    """ROMW-LOSS-1124 (COORD 11-24): a .keep file at or above the target keeps it.  Until now only ot-autoclean honoured .keep, so ot-delete of
    romw-1119/ckpt, head, logs, venv, wt ... (lane dir held a .keep) removed 323 GB of checkpoints on 11-23.  No list, allow_exact entry or flag
    bypasses this; only removing the .keep file does."""
    t = os.path.abspath(target)
    d = t
    while True:
        k = os.path.join(d, ".keep")
        try:
            os.lstat(k)
            return ".keep file keeps it (%s; remove the .keep file to delete)" % k
        except OSError:
            pass
        nd = os.path.dirname(d)
        if nd == d:
            break
        d = nd
    # FLEET-R3 12-03: whole-tree deletes now also unseal mode-555 dirs, so a .keep below the target keeps the tree too
    k = nested_keep(t)
    return ".keep file below keeps it (%s; remove the .keep file to delete)" % k if k else None


# KEEP-TREE 12-22 (COORD, FLEET-FIX: epyc7's own ot-sweep deleted the bind-source tree S81-INT-R3/formG, 7.5 M files, 791 GB, owner-ordered no-dry-run sweep 12-20 04:22 UTC; the guard had
# nothing to stop it: no process, no lease, and the protected list names bind sources only in the legacy rule set).  A directory that holds a file named KEEP-TREE keeps its WHOLE subtree
# against every cleaner that asks refuse() (ot-delete, ot-sweep, ot-autoclean ...): a path AT or BELOW such a directory is refused, a directory that CONTAINS one below it is refused too
# (else the marker could be removed with its parent), and the marker file itself is refused.  It is the one hold that survives OWNER RULE 6's running-only rule, because it is written by
# a human or COORD for a tree that is hard to rebuild (bind sources), never by a lane tool.  Content (all optional, `key: value` lines):  owner: ...   reason: ...   expires: <...>.
# EXPIRY.  Recommended for bind-source trees: NO expires line (the hold lasts until the file is removed by hand).  An accepted expires is an epoch in seconds (1e9 .. 1e11), YYYY-MM-DD (holds
# through the END of that UTC day) or an ISO date-time with a time of day.  Anything else (20270101, 2027, nan, inf, 1e30, words) is not a time and HOLDS, with the reason in the message.  An
# expired marker still holds for KEEP_TREE_GRACE_S (24 h) and says so loudly (alerts.log + the refusal text + the sweep summary) before it stops holding.
# FAIL CLOSED.  Only ENOENT / ENOTDIR mean "no marker".  Any other error (a directory this user cannot search, an unreadable file, a non-regular file, a FIFO, a symlink) HOLDS; a directory
# that cannot be searched is re-read as root (sudo -n find, as run_find does) and holds when that says a marker is there or cannot answer.
# COPIES inherit the marker (ot-tree-fork / ot-tree-cow / ot-tree-replicate / cp -a / rsync -a), and nothing releases it: a fork of a marked tree stays held until its KEEP-TREE is removed by
# hand.  Every refusal names the marker's own path and owner (and ot-sweep lists them in its summary, `keep_tree_markers`), so a stray one is easy to find.
# NOT covered, by design: a person or lane with a shell (`mv`, a script, an ssh string, a container running as root) and the deleters that do not ask refuse() (see the PR body).
KEEP_TREE = "KEEP-TREE"
KEEP_TREE_SCAN_S = float(os.environ.get("OT_GUARD_KEEPTREE_SCAN_S", "900"))
KEEP_TREE_GRACE_S = float(os.environ.get("OT_GUARD_KEEPTREE_GRACE_S", str(24 * 3600)))
_KT_ALERTED = set()
_KT_DATE = re.compile(r"^\d{4}-\d\d-\d\d$")
_KT_DATETIME = re.compile(r"^\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d(\.\d+)?)?(Z|[+-]\d\d:?\d\d)?$")


def _kt_alert(msg):
    """one guard alert per message per process (a bulk pass asks refuse() for every file)"""
    if msg in _KT_ALERTED:
        return
    _KT_ALERTED.add(msg)
    try:
        guard_alert(msg)
    except Exception:  # noqa: BLE001 - the alert never changes the verdict
        pass


def _keep_tree_expiry(v):
    """-> epoch seconds, or None when v is not an unambiguous time (then the marker holds: fail closed)"""
    import datetime
    v = (v or "").strip()
    try:
        if _KT_DATE.match(v):
            d = datetime.datetime.strptime(v, "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc)
            return d.timestamp() + 86400                       # a date means "through that day"
        if _KT_DATETIME.match(v):
            d = datetime.datetime.fromisoformat(v.replace("Z", "+00:00"))
            if d.tzinfo is None:
                d = d.replace(tzinfo=datetime.timezone.utc)
            return d.timestamp()
        f = float(v)
    except (ValueError, OverflowError):
        return None
    return f if math.isfinite(f) and 1e9 <= f <= 1e11 else None


def _kt_root_has_marker(d):
    """the root re-read for a directory this user cannot search: -> a hold reason (a marker is there, or we cannot tell), or None when root says there is none"""
    try:
        r = _sudo_find(["-P", d, "-maxdepth", "1", "-name", KEEP_TREE, "-print0"], 60)
    except Exception as e:  # noqa: BLE001
        return "KEEP-TREE: %s cannot be searched by this user and the root re-read failed (%s): cannot tell whether a marker holds it (holds)" % (d, type(e).__name__)
    if r.returncode != 0:
        return "KEEP-TREE: %s cannot be searched by this user and the root re-read failed (rc %s): cannot tell whether a marker holds it (holds)" % (d, r.returncode)
    if r.stdout.strip("\0 \n"):
        return "KEEP-TREE marker %s (in a directory this user cannot search; present per the root re-read, owner unknown)" % os.path.join(d, KEEP_TREE)
    return None


def keep_tree_read(path, now=None):
    """-> None when the marker at `path` holds nothing (absent, or expired past the grace), else a one-line description of why it holds.  Only ENOENT / ENOTDIR are 'absent'."""
    now = now or time.time()
    try:
        st = os.lstat(path)
    except (FileNotFoundError, NotADirectoryError):
        return None
    except OSError:
        return _kt_root_has_marker(os.path.dirname(path))
    if not stat_isreg(st.st_mode):
        return "KEEP-TREE marker %s is not a regular file (holds, fail closed)" % path
    try:
        with _omm.open_regular(path) as fh:                  # O_NONBLOCK + fstat: a FIFO swapped in after the lstat never blocks
            text = fh.read(4096).decode("utf-8", "replace")
    except OSError:
        return "KEEP-TREE marker %s is unreadable or not a regular file (holds, fail closed)" % path
    kv = {}
    for ln in text.splitlines():
        k, sep, v = ln.partition(":")
        if sep and k.strip().lower() in ("owner", "reason", "expires") and k.strip().lower() not in kv:
            kv[k.strip().lower()] = v.strip()
    note = ""
    if "expires" in kv:
        until = _keep_tree_expiry(kv["expires"])
        if until is None:
            note = "; expires %r is not an unambiguous time (epoch seconds, YYYY-MM-DD or ISO date-time), so it holds" % kv["expires"][:40]
        elif now >= until:
            over = now - until
            if over >= KEEP_TREE_GRACE_S:
                _kt_alert("KEEP-TREE marker %s EXPIRED %s and its %g h grace is over: it no longer holds %s" % (path, time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(until)), KEEP_TREE_GRACE_S / 3600, os.path.dirname(path)))
                return None
            note = "; EXPIRED %s, holds for %.1f more h (grace): renew or remove it" % (time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(until)), (KEEP_TREE_GRACE_S - over) / 3600)
            _kt_alert("KEEP-TREE marker %s EXPIRED %s: still holding %s for %.1f h (grace), then it stops" % (path, time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(until)), os.path.dirname(path), (KEEP_TREE_GRACE_S - over) / 3600))
        else:
            note = "; until %s" % time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(until))
    return "KEEP-TREE marker %s (owner %s; reason %s%s)" % (path, kv.get("owner", "?")[:60] or "?", kv.get("reason", "?")[:120] or "?", note)


def keep_tree_up(target, now=None):
    """the cheap half: the target itself, every directory above it, the marker file, on the given AND the real path (a few lstat calls, no walk).  -> a refusal reason or None"""
    ab = os.path.abspath(target)
    paths = [ab]
    rp = os.path.realpath(ab)
    if rp != ab:
        paths.append(rp)
    for p in paths:
        if os.path.basename(p.rstrip("/")) == KEEP_TREE:
            return "KEEP-TREE marker itself is never deleted (%s)" % p
        d = p
        while True:                                    # the directory itself (if it is one) and every ancestor
            if os.path.isdir(d):
                why = keep_tree_read(os.path.join(d, KEEP_TREE), now)
                if why:
                    return why
            nd = os.path.dirname(d)
            if nd == d:
                break
            d = nd
    return None


def keep_tree_below(target, scan_s=None, now=None):
    """the walk: a directory target is searched for a marker below it (`find -P`, root re-read through run_find, capped); a search that cannot finish refuses ('cannot tell')"""
    cap = KEEP_TREE_SCAN_S if scan_s is None else scan_s
    ab = os.path.abspath(target)
    for p in dict.fromkeys([ab, os.path.realpath(ab)]):
        if os.path.isdir(p) and not os.path.islink(p):
            ev = {}
            r, err = run_find(["-P", p, "-name", KEEP_TREE, "-print0"], cap, ev)
            if r is None:
                return "KEEP-TREE scan below %s %s: cannot tell whether a %s holds it (retried next pass)" % (p, err, KEEP_TREE)
            for m in sorted(x for x in r.stdout.split("\0") if x):
                why = keep_tree_read(m, now)
                if why:
                    return "a directory below keeps the tree: " + why
    return None


# SEALED-BELOW 12-25 (COORD, DISK red controls KV-HGI-WIDE/tree_i2 and KV-AREA/hgiland): sealed_refusal() looks at the target and ABOVE it, so a parent of a sealed tree was
# deletable together with the tree.  Every marker of SEALED_MARKERS counts, but a SHA256SUMS only beside one of SOURCE_DIRS: most are ordinary checksum lists of job or result
# folders (epyc9 12-25: 310 of 312).  A tree_mat/source_* folder below counts without a marker, as it does for a target inside it.
SEALED_BELOW_MARKERS = (".fork.json", "sealed.json", "SHA256SUMS")
SOURCE_DIRS = ("rtl", "tools", "physical")
# KEEP-STAGE-ODBS 12-25 (COORD, FLEET): ot-sweep deleted four folders on epyc10 with a kit below them whose .keep_stage_odbs keeps its step databases.  It is most often empty, and
# holds the kit's folder, everything in it and every folder above it; whoever set it takes it away.
STAGE_KEEP = ".keep_stage_odbs"
MARKERS_CHECKED = False      # ot-delete sets it: it has asked keep_markers.check, which knows this marker too and may hold a release for the path


def stage_keep_up(target, ptext=None):
    """-> a refusal reason when target, or a folder above it up to the lane dir, holds a .keep_stage_odbs; None otherwise"""
    if MARKERS_CHECKED:
        return None
    ab = os.path.abspath(target)
    for p in dict.fromkeys([ab, os.path.realpath(ab)]):
        parts = p.split("/")
        for n in range(len(parts), 4, -1):
            d = "/".join(parts[:n])
            if os.path.lexists(os.path.join(d, STAGE_KEEP)) and not _in_free_partial(d, ptext):
                return "step databases are kept (%s holds %s)" % (d, STAGE_KEEP)
    return None


def below_refusal(target, ptext=None, sealed_ok=False, scan_s=None, now=None, inner=()):
    """one walk below a directory target for KEEP-TREE and for the markers of a sealed tree; a walk that cannot finish refuses.  sealed_ok = the target's own marker is answered
    by a verified archive receipt (sealed_delete.py): only that one, a sealed tree further below still refuses.
    inner = marker files further below that the USER-approved manifest of the target lists itself (sealed_delete.user_approved_delete): these don't refuse either.  A marker inside an abandoned replicate partial does not count."""
    cap = KEEP_TREE_SCAN_S if scan_s is None else scan_s
    ab = os.path.abspath(target)
    names = [KEEP_TREE, *SEALED_BELOW_MARKERS, *([] if MARKERS_CHECKED else [STAGE_KEEP])]
    pred = [x for n in names for x in ("-o", "-name", n)][1:]
    for p in dict.fromkeys([ab, os.path.realpath(ab)]):
        if not os.path.isdir(p) or os.path.islink(p):
            continue
        r, err = run_find(["-P", p, "(", "-type", "d", "-path", "*/tree_mat/source_*", "-prune", "-o", *pred, ")", "-print0"], cap, {})
        if r is None:
            return "KEEP-TREE / sealed-tree scan below %s %s: cannot tell whether a %s or a sealed tree is in it (retried next pass)" % (p, err, KEEP_TREE)
        for m in sorted(x for x in r.stdout.split("\0") if x):
            d, name = os.path.split(m)
            if name == KEEP_TREE:
                why = keep_tree_read(m, now)
                if why:
                    return "a directory below keeps the tree: " + why
            elif name == STAGE_KEEP:
                if not _in_free_partial(d, ptext):
                    return "step databases below it are kept (%s holds %s)" % (d, STAGE_KEEP)
            elif name not in SEALED_BELOW_MARKERS:
                if not _in_free_partial(m, ptext):
                    return "a sealed source tree lies below it (%s)" % m
            elif name == "SHA256SUMS" and not any(os.path.isdir(os.path.join(d, x)) for x in SOURCE_DIRS):
                continue
            elif not (sealed_ok and (d == p or m in inner)) and not _in_free_partial(d, ptext):
                return "a sealed source tree lies below it (%s holds %s)" % (d, name)
    return None


def _in_free_partial(d, ptext=None):
    """True when d is at or below a `*.replicating-<pid>` partial that nothing holds: its copied marker seals nothing (sealed_refusal, FLEET-FIX 12-18)"""
    parts = d.split("/")
    for n in range(5, len(parts) + 1):
        if REPLICATING.match(parts[n - 1]):
            return _partial_holder("/".join(parts[:n]), ptext) is None
    return False


def protected_below(target, protected):
    """entries of the protected list at or below target.  Information only (OWNER 12-06: listings do not hold a folder back)"""
    t = canon(os.path.abspath(target))
    return sorted(p for p in protected or () if p == t or p.startswith(t + "/"))


def keep_tree_refusal(target, scan_s=None, now=None):
    """-> a refusal reason when `target` (or its real path) is at or below a directory holding KEEP-TREE, is a KEEP-TREE file, or is a directory with a KEEP-TREE below it; None otherwise"""
    return keep_tree_up(target, now) or keep_tree_below(target, scan_s, now)


# JOBROOT-KEEP-1124 (COORD: CLEAN-DISK ot-delete removed epyc9 ot-jobs/.return and ot-jobs/.ot-isolated.json): the ot-run job root's own
# entries are infrastructure, never cleanup targets.  .ot-isolated.json marks the root as ot-run-owned (ot-lifecycle / autoclean skip it);
# .return holds HUB-FETCH return stages that a pending copy-back still reads.  Both are re-made on demand, but deleting them races live jobs.
# Per-job dirs and single .return/<pid>-<t> stages keep their ordinary rules.
JOBROOT_KEEP = (".ot-isolated.json", ".return")


def jobroot_refusal(t):
    parent, base = os.path.split(t.rstrip("/"))
    if base in JOBROOT_KEEP and os.path.basename(parent) == "ot-jobs":
        return f"ot-run job root entry {base} (never deleted: JOBROOT-KEEP-1124)"
    return ""


PROBE_RE = re.compile(r"/(private|ot-jobs)/")
PROBE_ROOT_RE = re.compile(r"^.*/(?:private/[^/]+|ot-jobs)/[^/]+(?=/)")
PROBE_HOLD_S = 12 * 3600


def young_probe_refusal(target, now=None, hold_s=PROBE_HOLD_S, trimmed_dirs=None):
    """FLEET-OPS 11-25 (COORD: aggressive cleanup deleted the HEAD-SERDES-REFLOOR v2 place-probe job dir on epyc10 about 10 min after it finished, before its odb and path reports were reviewed):
    a probe / private-kit job dir (under .../private/ or .../ot-jobs/) with ANY file written in the last 12 h is refused, for every caller of the guard (ot-delete, autoclean, auto-retire).  The walk stops at the
    first fresh file; a dir that cannot be read is treated as fresh.  OT_PROBE_HOLD_S overrides (0 = off)."""
    try:
        hold_s = float(os.environ.get("OT_PROBE_HOLD_S", hold_s))
    except ValueError:
        pass
    if hold_s <= 0:
        return None
    t = os.path.abspath(target)
    if not PROBE_RE.search(t + "/"):
        return None
    now = time.time() if now is None else now
    try:
        target_stat = os.lstat(t)
        if now - target_stat.st_mtime < hold_s:
            return "young probe dir: written < %g h ago (probe / kit dirs keep their odb and reports 12 h for review)" % (hold_s / 3600)
    except OSError:
        return None
    scan_root = t
    file_target = stat.S_ISREG(target_stat.st_mode)
    if file_target:
        # Class-c trim passes individual ODBs. An old file still belongs to
        # the review window if any checkpoint or report in its probe is fresh.
        match = PROBE_ROOT_RE.match(t)
        if not match:
            return "young probe dir: cannot identify the probe root for this file (kept)"
        scan_root = match.group(0)
        try:
            if now - os.lstat(scan_root).st_mtime < hold_s:
                return "young probe dir: probe root written < %g h ago (kept)" % (hold_s / 3600)
        except OSError:
            return "young probe dir: unreadable (kept)"
    trimmed_dirs = trimmed_dirs or {}
    stack, seen = [scan_root], 0
    while stack:
        d = stack.pop()
        try:
            with os.scandir(d) as it:
                for e in it:
                    seen += 1
                    try:
                        st = e.stat(follow_symlinks=False)
                    except OSError:
                        continue
                    directory = stat.S_ISDIR(st.st_mode)
                    # Ignore only the directory timestamp produced by an
                    # earlier unlink in this same intermediate trim batch.
                    trim_mtime = trimmed_dirs.get(e.path) if file_target and directory else None
                    if trim_mtime != st.st_mtime_ns and now - st.st_mtime < hold_s:
                        return "young probe dir: %s written < %g h ago (probe / kit dirs keep their odb and reports 12 h for review)" % (os.path.relpath(e.path, scan_root), hold_s / 3600)
                    if directory:
                        stack.append(e.path)
                    if seen > 50000:
                        return "young probe dir: file review window could not be established (kept)" if file_target else None
        except OSError:
            return "young probe dir: unreadable (kept)"
    return None


# PROTECT-D-1205 (COORD 12-05: ot-retire-superseded removed kv-int-r4 kv_c3_pub_current_1201, kv_row6_pub_1203 and tree_closegate_1130 on all
# six live hosts although each was listed in protect.d/hub-kit_wave.txt; only wt-reaper / ot-autoclean read those lists, this guard did not).
# A target that IS a listed path, or HOLDS an existing listed path, is refused.  protected-dbs.txt (ot-autoclean's self-fed union) is not a source.
def protect_d_dir():
    return os.environ.get("OT_PROTECT_D") or os.path.expanduser("~/.local/state/wt-reaper/protect.d")


def protect_d_lists():
    d = protect_d_dir()
    try:
        return [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith(".txt") and n != "protected-dbs.txt"]
    except OSError:
        return []


def protect_d_refusal(target):
    """-> reason when target is, or holds, a path listed in a protect.d list (unreadable list = refuse), else None"""
    t = canon(os.path.abspath(target))
    for f in protect_d_lists():
        try:
            lines = open(f, errors="replace").read().splitlines()
        except OSError:
            return "protect.d list unreadable (fail closed): " + f
        for ln in lines:
            ln = ln.strip()
            if not ln.startswith("/"):
                continue
            raw = ln.split("\t")[0].split(" ")[0].rstrip("/")
            p = canon(raw)
            if p == t or (p.startswith(t + "/") and os.path.lexists(raw)):
                return "listed in protect.d/%s: %s" % (os.path.basename(f), raw)
    return None


SPOOL_MAX_H = float(os.environ.get("OT_GUARD_SPOOL_MAX_H", "6"))


def spool_dirs():
    base = os.environ.get("OT_AUTO_EXPORT_SPOOL") or os.path.expanduser("~/.local/state/ot-auto-export/spool")
    return [base, os.path.join(base, "failed")]


SPOOL_UNREADABLE = "\0unreadable:"


def spooled_export_paths():
    """EXPORT-RESCUE 12-06: every signoff path named by a queued (spool/) or set-aside (spool/failed/) auto-export unit on this host.  A unit is queued from
    its sign-off until the hub writes the INDEX row and drops the spool file; the pull still needs its source, so it counts as a running client."""
    out = []
    for d in spool_dirs():
        try:
            names = os.listdir(d)
        except OSError:
            continue
        for n in names:
            if not n.endswith(".json"):
                continue
            try:
                if time.time() - os.path.getmtime(os.path.join(d, n)) > SPOOL_MAX_H * 3600:
                    continue          # bounded: an export stuck for hours must not hold a dir for ever (archive never blocks)
            except OSError:
                continue
            try:
                with open_regular(os.path.join(d, n)) as fh:
                    j = json.load(fh)
            except FileNotFoundError:
                continue
            except Exception:  # noqa: BLE001 - FIFO, unreadable or corrupt JSON: a queue record we cannot read is not "no record"
                out.append(SPOOL_UNREADABLE + os.path.join(d, n))
                continue
            if not isinstance(j, dict):
                out.append(SPOOL_UNREADABLE + os.path.join(d, n))
                continue
            for k in ("signoff", "odb"):
                v = j.get(k)
                if isinstance(v, str) and v.startswith("/"):
                    out.append(canon(v))
    return out


def _may_hold_export(t):
    """True when t is, or holds (symlinks not followed), a 6_final.odb or a signoff.json / *.signoff.json"""
    def hit(n):
        return n == "6_final.odb" or n == "signoff.json" or n.endswith(".signoff.json")
    if not os.path.isdir(t) or os.path.islink(t):
        return hit(os.path.basename(t))
    for _dp, _ds, fs in os.walk(t):
        if any(hit(f) for f in fs):
            return True
    return False


def spool_refusal(t, paths=None):
    paths = spooled_export_paths() if paths is None else paths
    for v in paths:
        if v.startswith(SPOOL_UNREADABLE):
            # scoped: the unreadable record could name any export, so it refuses only a target that could hold one (a 6_final.odb or a signoff.json)
            if _may_hold_export(t):
                return "a queued auto-export spool record cannot be read (unreadable or corrupt; fail closed for a tree holding a DB / signoff): " + v[len(SPOOL_UNREADABLE):][:200]
            continue
        if v == t or v.startswith(t + "/"):
            return "a queued auto-export unit (spool) still needs it: " + v[:200]
        d = os.path.dirname(v)
        while len([x for x in d.split("/") if x]) >= 5:    # the signoff folder and its parents, never above job-folder depth
            if t == d:
                return "a queued auto-export unit (spool) still needs it: " + v[:200]
            d = os.path.dirname(d)
    return None


DOCKER_S = float(os.environ.get("OT_GUARD_DOCKER_S", "30"))


def _docker(args, timeout):
    """docker <args>; when this process lacks the docker group (measured 12-06: every user-service process on epyc8/9/10, i.e. the hourly sweep and wave retire,
    got "permission denied ... docker API" and had never seen one container mount), run it through `sg docker` (the account is in the group in /etc/group)."""
    r = subprocess.run(["docker"] + args, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0 and "permission denied" in (r.stderr or "").lower():
        import shlex
        r = subprocess.run(["sg", "docker", "-c", " ".join(shlex.quote(x) for x in ["docker"] + args)], capture_output=True, text=True, timeout=timeout)
        EVID["docker_via"] = "sg"
    return r


def container_mount_text(timeout=None):
    """mount sources of the running containers.  "" = no container (or no docker on this machine); None = docker did NOT answer
    (DELETE-SAFETY 12-06: a timeout / error used to read as "no container", so a busy daemon made every container-only path deletable)."""
    timeout = DOCKER_S if timeout is None else timeout
    try:
        r = _docker(["ps", "-q"], timeout)
    except FileNotFoundError:
        EVID["docker"] = "no-docker"
        return ""
    except Exception:  # noqa: BLE001
        EVID["docker"] = "no-answer"
        return None
    if r.returncode != 0:
        EVID["docker"] = "no-answer rc %s" % r.returncode
        return None
    ids = r.stdout.split()
    EVID["docker"] = "ok %d containers" % len(ids)
    if not ids:
        return ""
    try:
        r = _docker(["inspect", "--format", "{{range .Mounts}}{{.Source}}{{println}}{{end}}"] + ids, timeout)
    except Exception:  # noqa: BLE001
        EVID["docker"] = "no-answer (inspect)"
        return None
    if r.returncode != 0 and not r.stdout.strip():
        EVID["docker"] = "no-answer (inspect rc %s)" % r.returncode
        return None
    return r.stdout


REPLICATING = re.compile(r"^.+\.replicating-[0-9]+$")      # ot-tree-replicate stage dir: <final path>.replicating-<pid>
SEALED_MARKERS = (".fork.json", "sealed.json", "SHA256SUMS")      # a tree root (or any ancestor below the lane dir) holding one is a sealed source / reference tree
RECENT_MIN = float(os.environ.get("OT_GUARD_RECENT_MIN", "15"))
RECENT_CTIME = os.environ.get("OT_GUARD_RECENT_CTIME", "0") == "1"      # FLEET-FIX 12-17: the recent-write scan tests ctime as well as mtime
# The copied-data window (a ctime move that is NOT a plain write: cp -p / cp -a / rsync -a / tar x / hard-link restore / chmod / rename, i.e. ctime more than
# RECENT_CTIME_SKEW_S AHEAD of mtime) is wider than the mtime window: three hourly sweep cycles (PR-REVIEW-175 round 2).  A plain write moves ctime together with
# mtime, so it is idle after RECENT_MIN as before.  Beyond the window only a lease / .ot-keep-until protects copied data.  OT_GUARD_RECENT_CTIME_MIN overrides;
# never narrower than the mtime window.
RECENT_CTIME_MIN = float(os.environ.get("OT_GUARD_RECENT_CTIME_MIN", "180"))
RECENT_CTIME_SKEW_S = float(os.environ.get("OT_GUARD_RECENT_CTIME_SKEW_S", "60"))      # ctime this far ahead of mtime = not a plain write
CLOCK = time.time        # the guard's "now"; a test seam (tests age fixtures by moving this, not by touching ctime, which os.utime cannot set back)


SEALED_FILES = (
    # wave reference record kit provenance reads on every host (sha256 ce5717cc...0a26, 6830 bytes); restored hourly by tree_verify.py
    "/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h10_r2__t1__cl99efd374__pv9ae398c2/gen/col_h10_r2__t1__cl99efd374__pv9ae398c2/kit_env_provenance.json",
)


def sealed_file_refusal(t):
    """a named sealed FILE is never removed: refuse the file itself and every directory above it"""
    for f in SEALED_FILES:
        if f == t or f.startswith(t + "/"):
            return "holds sealed file %s" % f
    return None


PARTIAL_HOLD_TTL_S = float(os.environ.get("OT_GUARD_PARTIAL_TTL_S", "5"))
_PARTIAL_HOLD = {}       # partial dir -> (monotonic stamp, partial dir mtime_ns, answer): one fresh process scan per partial per TTL, not one per file inside it


def _partial_mtime(partial):
    try:
        return os.stat(partial).st_mtime_ns
    except OSError:
        return None


def _partial_holder(partial, ptext=None):
    """Who holds a `*.replicating-<pid>` partial.  Two sources, either one refuses:
      * a caller-supplied ptext (an ADDITION, never a substitute: callers pass a /proc snapshot taken at batch start or a 20 s cached one, which cannot see
        a holder that started later and has no fail-closed 'cannot read other users processes' signal; an empty or stale ptext hides nothing);
      * a fresh process scan.  ot-autoclean asks once per FILE (~70 ms per fresh scan: hours for a 67 GB partial), so this answer is kept for
        PARTIAL_HOLD_TTL_S seconds per partial dir, and dropped as soon as the partial dir's mtime moves (a resumed rsync adds entries at its top level).
    RESIDUAL, accepted and tested: a holder that starts inside the TTL window without touching the partial dir's own entries is not seen until the window
    ends (<= PARTIAL_HOLD_TTL_S, default 5 s).  ot-delete re-scans fresh right before it deletes; ot-autoclean does not, so for that caller this window is
    the whole protection against an rsync resumed into an old partial."""
    if ptext is not None:
        held = live_usage_refusal(partial, ptext)
        if held:
            return held
    now = time.monotonic()
    mt = _partial_mtime(partial)
    hit = _PARTIAL_HOLD.get(partial)
    if hit is not None and now - hit[0] < PARTIAL_HOLD_TTL_S and hit[1] == mt:
        return hit[2]
    held = live_usage_refusal(partial, fresh=True)      # a fresh process list: the 20 s cache could miss an rsync started a moment ago
    _PARTIAL_HOLD[partial] = (time.monotonic(), mt, held)
    return held


def sealed_refusal(t, ptext=None, root_marker_ok=False):
    """COORD 12-06 safety: never delete a sealed-source tree or anything inside one.  Markers: .fork.json, sealed.json, SHA256SUMS at the tree root (checked on t
    and every ancestor below /srv/<scratch>/claude/<lane>), plus any path through tree_mat/source_*."""
    sf = sealed_file_refusal(t)
    if sf:
        return sf
    if "/tree_mat/source_" in t + "/":
        return "inside tree_mat/source_* (sealed source)"
    parts = t.split("/")
    # FLEET-FIX 12-18 (COORD, DISK-EPYC10): a failed or misdirected ot-tree-replicate partial `<tree>.replicating-<pid>` COPIES the source root's .fork.json /
    # .src-manifest.*, so it read as a sealed tree for ever (67 GB on epyc7).  Markers AT or BELOW the shallowest `*.replicating-<digits>` component are ignored
    # when no process names or holds that partial; markers on any ancestor ABOVE it (a sealed COMPLETED tree) and the completed `tree` beside it still refuse.
    skip_from = None
    for n in range(5, len(parts) + 1):
        if REPLICATING.match(parts[n - 1]):
            skip_from = n
            break
    if skip_from is not None:
        partial = "/".join(parts[:skip_from])
        held = _partial_holder(partial, ptext)
        if held:
            return "sealed source tree partial %s is in use (%s)" % (partial, held)
    for n in range(len(parts), 4, -1):          # t itself .. the lane dir (/srv/<scratch>/claude/<lane> = 5 parts incl. leading '')
        if skip_from is not None and n >= skip_from:
            continue
        d = "/".join(parts[:n])
        if root_marker_ok and d == t:           # SEALED-DELETE 12-22: the tree's OWN markers are what a verified archive receipt answers (sealed_delete.py); every ancestor marker still refuses
            continue
        for m in SEALED_MARKERS:
            if os.path.isfile(os.path.join(d, m)) and d != "/".join(parts[:4]):
                return "sealed source tree (%s holds %s)" % (d, m)
    return None


RECENT_SCAN_S = float(os.environ.get("OT_GUARD_RECENT_SCAN_S", "900"))


def _sudo_find(args, timeout):
    """`sudo -n find <args>`: the root re-read of a walk the ubuntu user could not finish (COORD 12-17, as ot-delete's sudo_rm: non-interactive, no password
    prompt).  The one seam for tests."""
    return subprocess.run(["sudo", "-n", "env", "LC_ALL=C", "find"] + args, capture_output=True, text=True, timeout=timeout)


def _denied(stderr):
    """every path find could not read (all of them: the log says which paths needed root)"""
    return [ln.strip()[:300] for ln in (stderr or "").splitlines() if "ermission denied" in ln]


def run_find(args, cap, ev):
    """-> (completed find, None) when the walk read the whole tree, else (None, reason).  A walk that exits non-zero (an unreadable dir, a vanished dir,
    an unsupported predicate) is repeated ONCE as root (sudo -n find, COORD 12-17) and the paths that needed it are logged in ev["sudo"]; when that
    fails too, or sudo is not available, the reason says so and the caller refuses (fail closed).  A timeout is never retried."""
    try:
        r = subprocess.run(["find"] + args, capture_output=True, text=True, timeout=cap, env=dict(os.environ, LC_ALL="C"))   # English messages (_denied)
    except subprocess.TimeoutExpired:
        ev["result"] = "timeout"
        return None, "did not finish in %g s" % cap
    except Exception as e:  # noqa: BLE001
        ev["result"] = "error %s" % type(e).__name__
        return None, "failed (%s)" % type(e).__name__
    if r.returncode == 0:
        return r, None
    err = (r.stderr or "").strip().splitlines()
    first = "find rc %s: %s" % (r.returncode, (err[0] if err else "no stderr")[:200])
    ev.setdefault("sudo", {})[args[0]] = _denied(r.stderr) or [first]     # per walk root: one kit's list never overwrites another's
    try:
        r2 = _sudo_find(args, cap)
    except subprocess.TimeoutExpired:
        ev["result"] = "timeout (sudo)"
        return None, "%s; sudo -n find did not finish in %g s" % (first, cap)
    except Exception as e:  # noqa: BLE001
        ev["result"] = "find rc %s, sudo error %s" % (r.returncode, type(e).__name__)
        return None, "%s; sudo -n find failed (%s)" % (first, type(e).__name__)
    if r2.returncode == 0:
        ev.setdefault("sudo_ok", []).append(args[0])
        return r2, None
    e2 = (r2.stderr or "").strip().splitlines()
    ev["result"] = "find rc %s, sudo rc %s" % (r.returncode, r2.returncode)
    return None, "%s; sudo -n find rc %s: %s; unreadable: %s" % (first, r2.returncode, (e2[0] if e2 else "no stderr")[:200], "; ".join(ev["sudo"][args[0]]))


def recent_guard_mode():
    """the recent-write rule as configured (recorded in every ot-sweep summary row): both times, or the former mtime-only rule"""
    return "mtime+ctime" if RECENT_CTIME else "mtime-only"


def recent_write_refusal(t, minutes=None, timeout=None, marks=None):
    """blind-spot insurance (not an age rule): a file under t written in the last 15 min (mtime) means a job we mis-see is still writing; an idle dir passes after 15 min.
    FLEET-FIX 12-17: a file whose ctime moved without a plain write (ctime more than 60 s ahead of mtime: copy, restore, link, chmod, rename) is refused for 180 min.
    A plain write is NOT covered for 180 min: its ctime moves with its mtime.
    DELETE-SAFETY 12-06: the scan had a 60 s cap and a scan that hit it read as "idle", so exactly the large trees (the ones a loaded host cannot walk in 60 s)
    lost this check.  Now the cap is OT_GUARD_RECENT_SCAN_S (900 s; the delete walks the same tree anyway) and a scan that does not finish REFUSES this pass.
    DISK-EPYC10 12-16: the same single walk also lists every .ot-keep-until below t; a valid one (same cap and floor as keep_marker_refusal) refuses t.
    A dir is walked even when the recent-write rule is off (minutes <= 0), so the descendant markers are always read.
    COORD 12-17 (PR #154): a walk find could not finish (an unreadable dir, a vanished dir) read as "idle"; it is repeated as root (run_find) and refuses
    when that fails too."""
    mins = RECENT_MIN if minutes is None else minutes
    marks = KEEP_MARKERS if marks is None else marks      # OWNER RULE 6 (12-06, COORD 12-18): a marker below the target keeps nothing unless OT_GUARD_KEEP_MARKERS=1
    want_marks = marks and os.path.isdir(t) and not os.path.islink(t) and not _below_keep_floor(t)   # under the floor every marker is void: no walk for them
    if mins <= 0 and not want_marks:
        return None
    cap = RECENT_SCAN_S if timeout is None else timeout
    t0 = time.time()
    ev = EVID.setdefault("recent", {})
    ev.update(mins=mins, cap_s=cap)
    args = [t]
    if want_marks:
        args += ["(", "-name", KEEP_MARK, "-type", "f", "-printf", "K%p\\0", ")"]
    if mins > 0:
        # FLEET-FIX 12-17 (SIGN-QC-HEAD-R2 handoff_stage2_freeze / mdrc_i12 deleted by ot-sweep 05:08Z): mtime alone is blind to data that was COPIED or
        # RESTORED with its original mtimes (cp -p, rsync -a, tar x, hard-link restores): nothing "written in the last 15 min" by mtime, yet the copy is
        # brand new.  ctime moves on every copy, link creation, chmod and rename and cannot be set by the copier.  But a plain write moves ctime WITH mtime,
        # so "ctime in the last 180 min" alone would refuse every write for 180 min (measured +5/+20/+60/+170 refused: PR-REVIEW-175 round 2).  The rule is:
        #   R  mtime within `mins`                                                 (a job we mis-see is still writing; idle after 15 min)
        #   C  ctime within the copy window AND ctime more than RECENT_CTIME_SKEW_S ahead of mtime   (the copy / restore / link / chmod / rename class)
        # find lists the ctime-fresh candidates with both times; the skew test is made here (find cannot compare a file's two times).
        # OT_GUARD_RECENT_CTIME=0 restores the mtime-only test (tests, emergencies).
        now_c = int(CLOCK())
        expr = ["(", "-newermt", "@%d" % (now_c - int(mins * 60)), "-printf", "R%p\\0", "-quit", ")"]
        if RECENT_CTIME:
            expr += ["-o", "(", "-newerct", "@%d" % (now_c - int(max(mins, RECENT_CTIME_MIN) * 60)), "-printf", "C%T@ %C@ %p\\0", ")"]
        args += ([","] if want_marks else []) + ["("] + expr + [")"]
    r, err = run_find(args, cap, ev)
    if err:
        ev["secs"] = round(time.time() - t0, 1)
        what = "keep-marker scan" if mins <= 0 else "recent-write scan"
        if ev.get("result") == "timeout":
            if mins <= 0:
                return "keep-marker scan did not finish in %g s: cannot tell whether a %s below holds it (retried next pass)" % (cap, KEEP_MARK)
            return "recent-write scan did not finish in %g s: cannot tell whether a job still writes here (retried next pass)" % cap
        return "%s could not read the whole tree (%s): cannot tell whether a job still writes here" % (what, err)
    hit, now, copied = "", time.time(), ""
    for rec in r.stdout.split("\0"):
        if rec.startswith("R") and not hit:
            hit = rec[1:]
        elif rec.startswith("C") and not copied:
            try:
                mt, ct, path = rec[1:].split(" ", 2)
                if float(ct) - float(mt) > RECENT_CTIME_SKEW_S:
                    copied = "%s (ctime %.0f s ahead of mtime)" % (path, float(ct) - float(mt))
            except ValueError:
                pass
        elif rec.startswith("K"):
            d = os.path.dirname(rec[1:])
            if d.rstrip("/") == t.rstrip("/") or is_lane_root(d):
                continue                     # t's own marker: keep_marker_refusal's (it ran first); a lane dir's: ot_sweep only (COORD 12-16)
            raw = _read_marker(rec[1:])
            km = _marker_reason(d, raw, now, where=" below, on %s" % d) if raw and raw[2] else None      # explicit markers only (COORD 12-16)
            if km:
                ev.update(result="keep-marker", secs=round(time.time() - t0, 1))
                return km
    ev.update(result="hit" if (hit or copied) else "none", secs=round(time.time() - t0, 1))
    if hit and mins > 0:
        return "written in the last %g min: %s" % (mins, hit[:200])
    if copied and mins > 0:
        return "copied, restored or relinked in the last %g min (ctime ahead of mtime: cp -a / rsync -a / tar x / link / chmod / rename): %s" % (max(mins, RECENT_CTIME_MIN), copied[:200])
    return None


def canon_text(text):
    """alias forms of one scratch root (opentallas-scratch, -scratch2, -scratch3) are the same path: the 12-06 P3-OVERFLOW run dir was deleted while running
    because a live path in one alias form never matched the target in another"""
    return re.sub(r"opentallas-scratch[0-9]*(?=/)", "opentallas-scratch2", text)


# KIT-SCOPE (DISK-EPYC10 12-17): epyc9 02:45:27Z, a lane watcher ran `ot-delete .../KV-PV-STRAP/relay/kv3_pv_v8/run` and the guard said "delete" -- no process in
# run/, no write in run/ for 15 min, no counted sha.  But run/ was the INPUT of the kit's running stage-2 chain: the sibling s2close/ queued signoff.py and
# hold_eco_internal_run.py with --base .../run/results/asap7/dp_kv3_pv_v8/base, and s2close was being written that hour.  The guard only looked at the path
# it was handed.  Now a target inside a KIT is judged with the kit around it:
#   kit roots = EVERY dir from the target up (target included, at most KIT_SCOPE_MAX_UP levels, strictly BELOW the lane dir) holding config.mk, s2close/
#   or a *.queue.log (dot-named too), or that cannot be listed (unknown = a kit);  refused when, for ANY kit root, anywhere in it OUTSIDE the target:
#   (a) a past-dated regular file was written in the last KIT_SCOPE_RECENT_H (a future-dated file is not "recent");
#   (b) a live path: the cwd / an open file of a process (only this process and real fleet input holders excluded) or a container mount at, above or
#       below the kit root -- always from a scan at most KIT_LIVE_MAX_AGE_S old (ot-delete repeats this part just before the rm: kit_live_refusal);
#   (c) a symlink the walk does not follow: one to a directory outside the kit, one to a file outside the kit written in the window, or one that cannot be
#       resolved (loop, unreadable).  A link that resolves inside the kit is covered by the walk itself; a dangling link has nothing behind it.
#   No kit root: nothing changes.  The target's own recency / liveness stays the other checks' job.  FAIL CLOSED (COORD 12-17): a walk that cannot
#   finish even as root (run_find), a timeout, no docker answer, no process path list or an unlistable kit refuses, with the cause in the reason.
KIT_SCOPE = "kit-scope"
KIT_SCOPE_RECENT_H = float(os.environ.get("OT_GUARD_KIT_RECENT_H", "0"))      # 0 = no age hold (owner rule 6); 48 restores the 12-17 rule
KIT_SCOPE_MAX_UP = 7                 # COORD 12-17: <kit>/run/results/<tool>/<design>/base/<file> is 6 below the kit
KIT_SCOPE_CACHE_S = 20.0             # the recent-file memory: it only ever REFUSES (a recent file seen in the last walk, re-checked by lstat), never allows
KIT_LIVE_MAX_AGE_S = 5.0             # the oldest process scan / container mount list the kit check accepts (a supplied ptext older than this is rescanned)
KIT_MARK_FILE, KIT_MARK_DIR, KIT_MARK_SUFFIX = "config.mk", "s2close", ".queue.log"
_KIT_HIT = {}                        # kit root -> (monotonic time, a recent file the last walk found)


def is_kit_root(d):
    """True when d holds an entry named config.mk, s2close or *.queue.log (dot-named included; any type), or when d cannot be listed (unknown: a kit)"""
    try:
        names = os.listdir(d)
    except OSError:
        return True
    # a marker is present when its NAME exists, whatever it is (re-review F1): config.mk / s2close as a broken or looping link, config.mk as a dir,
    # s2close as a file all mark the kit; the walk then judges what is there (an unresolvable link refuses)
    return KIT_MARK_FILE in names or KIT_MARK_DIR in names or any(n.endswith(KIT_MARK_SUFFIX) for n in names)


def kit_roots_of(t):
    """-> every kit root of t, nearest first (see KIT-SCOPE above).  Never the lane dir itself, nor anything above it."""
    parts = t.rstrip("/").split("/")
    floor = _lane_root_n(parts) + 1          # the shortest candidate: one level below the lane dir
    out = []
    for n in range(len(parts), max(len(parts) - KIT_SCOPE_MAX_UP, floor) - 1, -1):
        d = "/".join(parts[:n])
        if os.path.isdir(d) and not os.path.islink(d) and is_kit_root(d):
            out.append(d)
    return out


def kit_root_of(t):
    """-> the nearest kit root of t, or None"""
    r = kit_roots_of(t)
    return r[0] if r else None


def _under(p, d):
    return p == d or p.startswith(d + "/")


def _in_window(mt, now):
    return KIT_SCOPE_RECENT_H > 0 and now - KIT_SCOPE_RECENT_H * 3600 < mt <= now + 1


def _kit_link_refusal(link, k, now):
    """-> reason when the symlink `link` in kit k hides something the walk cannot judge, else None"""
    try:
        st = os.stat(link)
    except FileNotFoundError:
        return None                          # dangling: nothing behind it to be in use
    except OSError as e:
        return "symlink %s cannot be resolved (%s)" % (link[:200], e.strerror or type(e).__name__)
    real = os.path.realpath(link)
    if _under(real, os.path.realpath(k)):
        return None                          # inside the kit: the walk covers it
    if stat.S_ISDIR(st.st_mode):
        return "symlink %s -> %s leads to a directory outside the kit (not walked)" % (link[:200], real[:200])
    if stat.S_ISREG(st.st_mode) and _in_window(st.st_mtime, now):
        return "symlink %s -> %s leads to a file outside the kit written in the last %g h" % (link[:200], real[:200], KIT_SCOPE_RECENT_H)
    return None


def _kit_recent(k, t, now, cap, ev):
    """-> (reason or None, None) or (None, walk error).  Every call walks the kit (a dir-mtime key cannot see a write to an existing file); the last
    recent file is remembered for KIT_SCOPE_CACHE_S and re-checked by lstat, so a recent kit refuses the next file without a walk.  The same walk lists
    every symlink outside t (_kit_link_refusal)."""
    c = _KIT_HIT.get(k)
    if c and time.monotonic() - c[0] < KIT_SCOPE_CACHE_S and not _under(c[1], t):
        try:
            st = os.lstat(c[1])
            if stat.S_ISREG(st.st_mode) and _in_window(st.st_mtime, now):
                ev["cache"] = "hit"
                return "kit %s was written in the last %g h outside the target: %s" % (k, KIT_SCOPE_RECENT_H, c[1][:200]), None
        except OSError:
            pass
    ev["cache"] = "walk"
    cut = now - KIT_SCOPE_RECENT_H * 3600      # window (cut, now]: a file dated in the future (skewed clock, restored archive) is not a recent write
    expr = [k, "(", "-samefile", t, "-prune", ")", "-o", "(", "-type", "l", "-printf", "L%p\\0", ")"]
    if KIT_SCOPE_RECENT_H > 0:
        expr += ["-o", "(", "-type", "f", "-newermt", "@%d" % int(cut), "!", "-newermt", "@%d" % (int(now) + 1), "-printf", "R%p\\0", "-quit", ")"]
    r, err = run_find(expr, cap, ev)
    if err:
        return None, err
    links = []
    for rec in r.stdout.split("\0"):
        if rec.startswith("R"):
            if len(_KIT_HIT) > 10000:
                _KIT_HIT.clear()
            _KIT_HIT[k] = (time.monotonic(), rec[1:])
            return "kit %s was written in the last %g h outside the target: %s" % (k, KIT_SCOPE_RECENT_H, rec[1:][:200]), None
        if rec.startswith("L"):
            links.append(rec[1:])
    ev["links"] = len(links)
    for ln in links:
        why = _kit_link_refusal(ln, k, now)
        if why:
            return "kit %s: %s" % (k, why), None
    return None, None


def _fresh_live(ptext=None, mounts=None, not_before=None):
    """-> (kit_paths or None, mount text or None): a process scan and a container mount list at most KIT_LIVE_MAX_AGE_S old and, when not_before is
    given, taken at or after it (kit_scope_refusal: after its walks started, so a consumer that started during a long walk is seen).  A supplied ptext
    that fails either test (kit_slim passes a scan taken at its start) or has no path list is replaced by a fresh scan; an explicit mounts text is used."""
    def ok(t0):
        return time.monotonic() - t0 <= KIT_LIVE_MAX_AGE_S and (not_before is None or t0 >= not_before)
    pt = ptext if hasattr(ptext, "kit_paths") and ok(getattr(ptext, "t", 0)) else live_text(ttl=KIT_LIVE_MAX_AGE_S)
    if hasattr(pt, "kit_paths") and not ok(getattr(pt, "t", 0)):
        pt = live_text(ttl=0)
    if mounts is None:
        c = _CACHE.get("mounts")
        if c and ok(c[0]):
            mounts = c[1]
        else:
            mounts = container_mount_text()
            if mounts is not None:
                _CACHE["mounts"] = (time.monotonic(), mounts)
    return getattr(pt, "kit_paths", None), mounts, getattr(pt, "blind", None)


def _kit_live(k, t, live, mounts):
    kc, tc = canon(k), canon(t)
    for p in sorted(live):
        p = p.rstrip("/")
        if _under(p, kc) and not _under(p, tc):
            return "kit %s is in use outside the target (process cwd / open file %s)" % (k, p[:200])
    for m in canon_text(mounts).split("\n"):
        m = m.strip().rstrip("/")
        if not m.startswith("/") or len(m.split("/")) < _lane_root_n(kc.split("/")):
            continue                     # above the kit's lane dir: too broad to name one kit (as live_dir_above)
        if (_under(m, kc) and not _under(m, tc)) or kc.startswith(m + "/"):
            return "a running container mounts %s (kit %s)" % (m[:200], k)
    return None


def kit_live_refusal(target, ptext=None, mounts=None, levels=None):
    """the LIVE part of kit-scope only (no walk): ot-delete repeats it just before the rm, so a consumer that started in the kit after refuse() is seen.
    levels: the kit levels (paths) refuse() judged (EVID["kit_levels"]).  A level that is not among them (a marker created after the verdict, even when
    another marker went away) is refused; the reason also says what that level's recency walk found."""
    t = os.path.realpath(target)
    kits = [k for k in kit_roots_of(t) if k != t.rstrip("/")]
    new = [k for k in kits if levels is not None and k not in levels]
    if new:
        ev = {}
        why, err = _kit_recent(new[0], t, time.time(), RECENT_SCAN_S, ev)
        seen = "recent: %s" % why if why else ("walk: %s" % err if err else "nothing written in the window")
        return "%s: kit level %s was not judged when the delete was decided (a kit marker appeared after the verdict; %s)" % (KIT_SCOPE, new[0], seen)
    if not kits:
        return None
    live, mounts, blind = _fresh_live(ptext, mounts)
    if blind:
        return "%s: cannot read other users' processes even as root (%s): cannot tell whether kit %s is in use (fail closed)" % (KIT_SCOPE, blind, kits[0])
    if live is None:
        return "%s: the process scan gave no path list: cannot tell whether kit %s is in use" % (KIT_SCOPE, kits[0])
    if mounts is None:
        return "%s: docker did not answer: cannot tell whether a container uses kit %s (retried next pass)" % (KIT_SCOPE, kits[0])
    for k in kits:
        why = _kit_live(k, t, live, mounts)
        if why:
            return "%s: %s" % (KIT_SCOPE, why)
    return None


# KIT-CONSUMER (COORD 12-18, replaces the 48 h hold by STATE; owner rule 6: only a running thing keeps a path).  A kit root K above the target is held by:
#   (1) a LIVE STAGE-2 HOLDER: K/.stage2-queue.lock is held (read from /proc/locks: nothing is locked by the probe; stage2_queue.sh takes the lock after the stage-1 record
#       wait and holds it for the whole stage 2; a holder the process scan cannot see -- another user, another namespace -- still shows here).  A held lock protects whatever
#       the queue log says (the holder is RUNNING, owner rule 6); the log's terminal state is only recorded in the evidence.  Checked for every kit root ABOVE, AT or BELOW
#       (<= KIT_CONSUMER_DEPTH levels) a directory target;
#   (2) a LIVE UNIT NAMING THE KIT: a process command line or container mount that names K (ot-run / ot-heavy / stage2_close.py --kit K / --base K/...).
# stage2_queue.sh marks a step done in these ways, all TERMINAL: K/s2close/S2CLOSE.json exists (stage 2 finished), K/.no_stage2 exists, or the last STAGE2-QUEUE line of a
# *.queue.log says "stage2_close exit N", "dropped from stage 2", "HELD by", "already went through stage 2", "no routed database" or "gives the kit up".  A
# non-terminal queue log whose holder is dead (lock free, nothing names the kit) keeps NOTHING: a queued step with no running holder is not a consumer (rule 6).
S2_TERMINAL = ("stage2_close exit", "dropped from stage 2", "HELD by", "already went through stage 2", "no routed database", "gives the kit up")
S2_LOCK = ".stage2-queue.lock"


def stage2_terminal(k):
    """True when stage 2 of kit k is finished or dropped: S2CLOSE.json / .no_stage2 exist, or the last STAGE2-QUEUE line of a *.queue.log is terminal"""
    if os.path.lexists(os.path.join(k, "s2close", "S2CLOSE.json")) or os.path.lexists(os.path.join(k, ".no_stage2")):
        return True
    last = None
    try:
        for n in sorted(os.listdir(k)):
            if not n.endswith(KIT_MARK_SUFFIX):
                continue
            try:
                with open(os.path.join(k, n), "rb") as fh:
                    fh.seek(0, os.SEEK_END)
                    fh.seek(max(0, fh.tell() - 65536))
                    for ln in fh.read().decode("utf-8", "replace").splitlines():
                        if "STAGE2-QUEUE" in ln:
                            last = ln
            except OSError:
                continue
    except OSError:
        return False
    return bool(last) and any(x in last for x in S2_TERMINAL)


KIT_CONSUMER_DEPTH = 4               # how far below a directory target the kit roots are looked for
KIT_CONSUMER_MAX_DIRS = 2000000      # PR-REVIEW-276 R2: the walk is cheap (48,000 dirs in 0.26 s); past this many dirs, or KIT_CONSUMER_WALK_S seconds, the held locks are tested directly
KIT_CONSUMER_WALK_S = 5.0
KIT_CONSUMER_MAX_UNRESOLVED = 50     # held locks on the target's device no readable descriptor shows: looked up by inode in the tree up to this many, else refuse


def _proc_lock_rows(path="/proc/locks"):
    """[(pid, (major, minor, inode))] of every lock in /proc/locks (flock, POSIX, OFD: same token); device major:minor is HEX, the inode decimal.  None when unreadable"""
    out = []
    try:
        with open(path) as fh:
            for ln in fh:
                f = ln.split()
                for i, tok in enumerate(f):
                    if tok.count(":") == 2 and all(re.fullmatch(r"[0-9a-fA-F]+", x) for x in tok.split(":")) and i >= 1 and f[i - 1].isdigit():
                        mj, mn, ino = tok.split(":")
                        out.append((int(f[i - 1]), (int(mj, 16), int(mn, 16), int(ino))))
                        break
    except OSError:
        return None
    return out


def _proc_locks(path="/proc/locks"):
    """{(major, minor, inode)} of every file with a lock held anywhere on the host (/proc/locks), or None when it cannot be read"""
    rows = _proc_lock_rows(path)
    return None if rows is None else {k for _p, k in rows}


def stage2_lock_held(k, locks=None):
    """True when K/.stage2-queue.lock is held by a live holder.  NON-INTRUSIVE (PR-REVIEW-276): the lock file's inode is looked up in /proc/locks; nothing is locked here,
    so a probe that lands while stage2_queue.sh runs its own `flock -n` cannot make that run drop its stage 2 ("already has a stage-2 holder").  An absent lock file is not
    held; /proc/locks unreadable with a lock file present is HELD (fail closed)."""
    p = os.path.join(k, S2_LOCK)
    try:
        st = os.stat(p)
    except OSError:
        return False
    held = _proc_locks() if locks is None else locks
    if held is None:
        return True
    return (os.major(st.st_dev), os.minor(st.st_dev), st.st_ino) in held


def held_stage2_kits(rows=None, proc="/proc"):
    """-> ([kit dir of every held .stage2-queue.lock], [(major, minor, inode) of held locks no readable fd could be matched to], unlistable pid count), found WITHOUT walking any
    tree.  The pid column of /proc/locks is NOT trusted (PR-REVIEW-276 R3: stage2_queue.sh does `exec {fd}>lock; flock -n $fd`: the flock(1) CHILD takes the lock and exits,
    the shell keeps the open file, so the row's pid is dead): every readable /proc/<pid>/fd is scanned for a descriptor whose (st_dev, st_ino) is a held lock's and whose
    path is named .stage2-queue.lock ("(deleted)" suffix stripped).  A held lock no readable descriptor matches (a root-owned container, an unlistable pid) is returned
    in the second list.  None when /proc/locks cannot be read."""
    rows = _proc_lock_rows() if rows is None else rows
    if rows is None:
        return None
    wanted = {k for _p, k in rows}
    found, other, unlistable = {}, set(), 0
    try:
        pids = [d for d in os.listdir(proc) if d.isdigit()]
    except OSError:
        return None
    for pid in pids:
        try:
            fds = os.listdir("%s/%s/fd" % (proc, pid))
        except OSError:
            unlistable += 1
            continue
        for fd in fds:
            p = "%s/%s/fd/%s" % (proc, pid, fd)
            try:
                st = os.stat(p)
                key = (os.major(st.st_dev), os.minor(st.st_dev), st.st_ino)
                if key not in wanted:
                    continue
                real = os.readlink(p).replace(" (deleted)", "")
            except OSError:
                continue
            if os.path.basename(real) == S2_LOCK:
                found[key] = os.path.dirname(real)
            else:
                other.add(key)
    unresolved = sorted(wanted - set(found) - other)
    return sorted(set(found.values())), unresolved, unlistable


def kits_at_or_below(t):
    """-> (kit roots at or below directory t down to KIT_CONSUMER_DEPTH levels, True when the walk was cut off: more than KIT_CONSUMER_MAX_DIRS directories or
    KIT_CONSUMER_WALK_S seconds).  Never follows a symlink."""
    out, n = [], [0]
    t_end = time.monotonic() + KIT_CONSUMER_WALK_S

    def walk(d, depth):
        n[0] += 1
        if n[0] > KIT_CONSUMER_MAX_DIRS or (n[0] % 1024 == 0 and time.monotonic() > t_end):
            n[0] = KIT_CONSUMER_MAX_DIRS + 1
            return
        if n[0] > KIT_CONSUMER_MAX_DIRS:
            return
        if is_kit_root(d):
            out.append(d)
        if depth >= KIT_CONSUMER_DEPTH:
            return
        try:
            with os.scandir(d) as it:
                subs = [e.path for e in it if e.is_dir(follow_symlinks=False)]
        except OSError:
            return
        for s in subs:
            walk(s, depth + 1)
    t = t.rstrip("/")
    if os.path.isdir(t) and not os.path.islink(t):
        walk(t, 0)
    return out, n[0] > KIT_CONSUMER_MAX_DIRS


def kit_consumer_refusal(t, ptext=None, mounts=None, fresh=False):
    """-> "kit-consumer: ..." when (a) a kit root AT or BELOW the directory target (the kit itself, or its parent such as <lane>/relay) has a live stage-2 holder, or (b) a kit root
    ABOVE the target has one or is named by a live process / container (see the block above), else None.  A held lock protects whatever the queue log says: the holder is
    RUNNING (rule 6).  fresh: a process scan taken now (ot_sweep / ot-delete repeat this check right before the delete)."""
    ev = EVID.setdefault("kit_consumer", {})
    t = t.rstrip("/")
    inner, capped = kits_at_or_below(t)
    locks = _proc_locks()
    res = held_stage2_kits()      # the descriptor scan (0.014 s): it sees a holder whose lock FILE was unlinked (readlink "... (deleted)"), which a stat of the lock path cannot (PR-REVIEW-276 R4)
    if res is not None:
        for hk in res[0]:
            if _under(hk, t):
                ev.update(kit=hk, result="lock-inside (fd scan)", terminal=stage2_terminal(hk))
                return "kit-consumer: stage-2 holder alive on kit %s inside the target (found through the holder's open lock descriptor)" % hk
            if _under(t, hk):
                ev.update(kit=hk, result="lock (fd scan)", terminal=stage2_terminal(hk))
                return "kit-consumer: stage-2 holder alive on kit %s above the target (found through the holder's open lock descriptor)" % hk
    if capped:
        # the walk was cut off: test the held stage-2 locks directly (no tree walk) and KEEP the kits the partial walk found (they are checked below).  Refuse when a held
        # .stage2-queue.lock is at or below the target, or when a held lock on the target's device cannot be matched to any readable descriptor (fail closed, with an alert)
        ev["capped"] = True
        if res is None:
            msg = "kit-consumer: %s is too big to walk (cap %d dirs / %g s) and /proc/locks cannot be read: cannot tell whether a stage-2 holder is inside (fail closed)" % (t, KIT_CONSUMER_MAX_DIRS, KIT_CONSUMER_WALK_S)
            guard_alert(msg)
            return msg
        held, unresolved, unlistable = res
        try:
            sd = os.stat(t).st_dev
            tdev = (os.major(sd), os.minor(sd))
        except OSError:
            tdev = None
        same = [u for u in unresolved if tdev is None or (u[0], u[1]) == tdev]
        if same:
            # held locks on the target's device that no readable descriptor shows (a root-owned container, an unlistable pid): most are unrelated, so ask whether any of THEM
            # is a file inside the target (find -inum, one pass); a hit, a find that cannot finish or too many to ask about refuses, loudly
            inums = sorted({u[2] for u in same})
            fev = {}
            why = None
            if len(inums) > KIT_CONSUMER_MAX_UNRESOLVED:
                why = "%d held locks on its device cannot be matched to a readable process descriptor (too many to look up)" % len(inums)
            else:
                expr = []
                for n in inums:
                    expr += (["-o"] if expr else []) + ["-inum", str(n)]
                r, err = run_find([t, "-xdev", "(", *expr, ")", "-printf", "%p\\0", "-quit"], RECENT_SCAN_S, fev)      # -xdev: an equal inode number on a mount below the target is not the lock
                if err:
                    why = "%d held lock(s) on its device cannot be matched to a readable process descriptor and the look-up for them in the tree failed (%s)" % (len(inums), err)
                elif r.stdout.strip("\0"):
                    why = "a lock file %s inside it is held by a process no readable descriptor shows" % r.stdout.split("\0")[0][:200]
            if why:
                msg = "kit-consumer: %s is too big to walk and %s (%d pids unlistable): cannot tell whether a stage-2 holder is inside (fail closed)" % (t, why, unlistable)
                ev.update(result="unresolved lock", unresolved=len(inums))
                guard_alert(msg)
                return msg
    for k in inner:
        if stage2_lock_held(k, locks):
            ev.update(kit=k, result="lock-inside", terminal=stage2_terminal(k))
            return "kit-consumer: stage-2 holder alive on kit %s inside the target (%s is held)" % (k, S2_LOCK)
    kits = [k for k in kit_roots_of(t) if k != t]
    txt = None
    for k in kits:
        if stage2_lock_held(k, locks):
            ev.update(kit=k, result="lock", terminal=stage2_terminal(k))
            return "kit-consumer: stage-2 holder alive on kit %s (%s is held)" % (k, S2_LOCK)
        if txt is None:
            pt = ptext if ptext is not None else live_text(ttl=0 if fresh else 20)
            m = mounts if mounts is not None else container_mount_text()
            if m is None:
                ev["result"] = "no docker answer"
                return "kit-consumer: docker did not answer: cannot tell whether a container uses kit %s (retried next pass)" % k
            txt = canon_text(str(pt) + "\n" + m)
        if names_path(txt, canon(k)):
            ev.update(kit=k, result="named")
            return "kit-consumer: a running process or container names kit %s" % k
    return None


def kit_scope_refusal(t, ptext=None, mounts=None, now=None, timeout=None):
    """-> "kit-scope: ..." when t lies in a kit (any marker level) whose other parts are live or were written in the last KIT_SCOPE_RECENT_H, else None.
    t is the real filesystem path.  ptext: a LiveText at most KIT_LIVE_MAX_AGE_S old (else a fresh scan is taken); mounts: container mount text (default:
    a list at most KIT_LIVE_MAX_AGE_S old, else container_mount_text()).  Every 'cannot tell' refuses."""
    if not os.path.lexists(t):
        return None
    kits = [k for k in kit_roots_of(t) if k != t.rstrip("/")]     # the target as its own kit root has nothing outside it; its outer kits still count
    EVID["kit_levels"] = list(kits)      # ot-delete's pre-rm recheck refuses when a level it did not judge exists then (a marker created after this verdict)
    if not kits:
        return None
    ev = EVID.setdefault("kit_scope", {})
    ev["kits"] = kits
    now = time.time() if now is None else now
    cap = RECENT_SCAN_S if timeout is None else timeout
    t_walk = time.monotonic()
    for k in kits:                       # the walks first ...
        ev["kit"] = k
        try:
            os.listdir(k)
        except OSError as e:
            ev["result"] = "unlistable"
            return "%s: kit %s cannot be listed (%s): cannot tell whether it is in use (fail closed)" % (KIT_SCOPE, k, e.strerror or type(e).__name__)
        t0 = time.time()
        why, err = _kit_recent(k, t, now, cap, ev)
        ev["secs"] = round(time.time() - t0, 1)
        if err:
            ev["result"] = "scan error"
            return "%s: kit scan of %s could not read the whole kit (%s): cannot tell whether the kit is still in use (fail closed)" % (KIT_SCOPE, k, err)
        if why:
            ev["result"] = "recent" if " was written in the last " in why else "symlink"
            return "%s: %s%s" % (KIT_SCOPE, why, _sudo_note(ev, k))
    # ... the live check LAST, on a process scan and mount list taken after the walks started (re-review F2: a walk can take minutes, and most callers
    # delete straight after refuse())
    live, mounts, blind = _fresh_live(ptext, mounts, not_before=t_walk)
    if blind:
        ev["result"] = "blind"
        return "%s: cannot read other users' processes even as root (%s): cannot tell whether kit %s is in use (fail closed)" % (KIT_SCOPE, blind, kits[0])
    if live is None:
        ev["result"] = "no process paths"
        return "%s: the process scan gave no path list: cannot tell whether kit %s is in use" % (KIT_SCOPE, kits[0])
    if mounts is None:
        ev["result"] = "no docker answer"
        return "%s: docker did not answer: cannot tell whether a container uses kit %s (retried next pass)" % (KIT_SCOPE, kits[0])
    for k in kits:
        why = _kit_live(k, t, live, mounts)
        if why:
            ev["kit"], ev["result"] = k, "live"
            return "%s: %s" % (KIT_SCOPE, why)
    ev["result"] = "none"
    return None


def _sudo_note(ev, k):
    """the paths of kit k that were read as root, for the refusal text (all of them are in EVID)"""
    paths = (ev.get("sudo") or {}).get(k)
    return " (read as root: %d path(s): %s)" % (len(paths), "; ".join(paths)) if paths else ""


def live_dir_above(text, t, min_comps=4, rx=None):
    """a live directory (docker mount source, process cwd, directory named in a command line) that CONTAINS t protects it: P3-OVERFLOW/v1/run was removed
    under a job whose mount / --dir was an ancestor.  Directories above the lane level (/srv/<scratch>/claude) are too broad to count."""
    seen = set()
    for m in (rx or SRV).finditer(text):
        p = m.group(0).rstrip("/")
        if p in seen:
            continue
        seen.add(p)
        if len([x for x in p.split("/") if x]) >= min_comps and t.startswith(p + "/") and os.path.isdir(p):
            return p
    return None


FLEET_LIVE = os.path.expanduser("~/.local/state/ot-delete-guard/fleet_live.txt")
FLEET_MAX_MIN = float(os.environ.get("OT_GUARD_FLEET_MAX_MIN", "30"))
FLEET_ROOT = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/")


def fleet_live(path=None, now=None):
    """-> (text, age_s) of the hub-merged list of /srv paths that ot-run clients and containers on EVERY machine name (fleet_live_sync.py, every 2 min);
    (None, None) when missing / unreadable"""
    path = path or os.environ.get("OT_GUARD_FLEET_LIVE") or FLEET_LIVE
    try:
        with open(path, errors="replace") as f:
            txt = f.read()
    except OSError:
        return None, None
    m = re.match(r"# built (\d+)", txt)
    if not m:
        return None, None
    return txt, (now or time.time()) - int(m.group(1))


def fleet_text_here(txt, me=""):
    """the fleet list as it applies on THIS host: a line `@A[,B] /srv/..` (an ot-run client with explicit --hosts, a container on host A) counts only when this host is named
    (this host unknown = counts, fail closed); a bare path line counts everywhere, as before.  The `@hosts ` prefix is dropped."""
    me = self_alias() if me == "" else me                  # "" = this host; None = unknown (everything counts)
    out = []
    for ln in txt.split("\n"):
        if ln.startswith("@") and " /srv/" in ln:
            hs, _, p = ln[1:].partition(" ")
            if me is None or me in hs.split(","):
                out.append(p.strip())
        else:
            out.append(ln)
    return "\n".join(out)


def fleet_refusal(t):
    """DELETE-SAFETY 12-06: a running process on ANOTHER machine protects the path too.  Measured 18:38 PST: 483 ot-run clients on the hub named 199
    --dir values, 188 of them on build hosts where no local process names the dir until the unit starts (a queued or spilled job: S81 t40 lost its
    item dir on epyc10 at 13:33 while its PLACE ran on epyc9).  A missing / stale list fails CLOSED for fleet paths: "cannot tell" is not "idle"."""
    if os.environ.get("OT_GUARD_FLEET") == "0":
        return None
    if not FLEET_ROOT.match(t) and not os.environ.get("OT_GUARD_FLEET_LIVE"):
        return None                     # not a fleet job path (tests, home dirs): the local check decides
    txt, age = fleet_live()
    EVID["fleet_age_s"] = None if age is None else int(age)
    if txt is None or age > FLEET_MAX_MIN * 60:
        return "fleet live list missing or older than %g min: cannot tell whether a queued or remote job names it" % FLEET_MAX_MIN
    txt = fleet_text_here(txt)
    ct = canon_text(txt)
    if names_path(ct, t):
        return "a running ot-run client or container on another host names it (fleet live list)"
    above = live_dir_above(ct, t)
    if above:
        return "inside a directory a running ot-run client or container on another host names: " + above
    return None


def _cmd_around(cmd, t, n=400):
    """the command line for a refusal text: the first n characters, or, when the path the refusal names lies beyond them, the head plus a window around that path
    (PR-REVIEW-4 on #755: a cut at 160 characters could cut off the very path it was to name)"""
    if len(cmd) <= n:
        return cmd
    i = cmd.find(t) if t else -1
    if i < 0 or i + len(t) <= n:
        return cmd[:n]
    return cmd[:80] + " ... " + cmd[max(80, i - 100):i + len(t) + 100]


def users_of(t, limit=4, proc="/proc"):
    """COORD 12-22: WHO uses `t` (canonical path): [(pid, 'cmdline')] of the readable processes whose command line names it, or whose cwd / open files are it or inside it.
    Only read for the refusal text (one more /proc pass); another user's process we cannot read is not listed."""
    out = []
    for p in sorted(glob.glob(proc + "/[0-9]*"), key=lambda x: int(x.rsplit("/", 1)[1])):
        if int(p.rsplit("/", 1)[1]) == os.getpid():
            continue                                  # this delete request itself names the target
        try:
            with open(p + "/cmdline", "rb") as f:
                cmd = f.read().decode("latin1")
            hit = names_path(canon_text(cmd.replace("\0", "\n")), t)
            if not hit:
                cwd, own = _proc_paths(p)
                hit = any(canon_text(_strip_deleted(x)) == t or canon_text(_strip_deleted(x)).startswith(t + "/") for x in own if x.startswith("/"))
        except OSError:
            continue
        if hit:
            out.append((int(p.rsplit("/", 1)[1]), _cmd_around(cmd.replace("\0", " ").strip(), t)))
            if len(out) >= limit:
                break
    return out


def users_text(t):
    u = users_of(t)
    return (" [" + "; ".join("pid %d: %s" % x for x in u) + "]") if u else " [no readable process names it now: a container, or another user's process]"


def live_usage_refusal(target, ptext=None, *, fresh=False):
    """Check current process and container use without walking the target tree."""
    t = canon(os.path.abspath(target))
    if ptext is None:
        ptext = live_text(ttl=0) if fresh else live_text()
        EVID["procs"] = _CACHE.get("n")
        EVID["live_age_s"] = round(time.monotonic() - _CACHE["t"], 1)
    if getattr(ptext, "blind", None):
        return "cannot read the cwd / open files of %d other users' process(es) even as root (%s): cannot tell whether one uses it (fail closed)" % (ptext.hidden, ptext.blind)
    mounts = container_mount_text()
    if mounts is None:
        return "docker did not answer: cannot tell which containers use it (retried next pass)"
    _CACHE["mounts"] = (time.monotonic(), mounts)     # KIT-SCOPE reuses this answer within the live-scan TTL instead of a second docker ps / inspect
    pt = canon_text(ptext + "\n" + mounts)
    if names_path(pt, t):
        return "a running process or container uses it" + users_text(t)
    above = live_dir_above(pt, t)
    if above:
        return "inside a directory a running process or container uses: " + above + users_text(canon(above))
    return fleet_refusal(t)


EVID = {}                                # what the last refuse() looked at; liveness_row() turns it into the per-delete record
LIVENESS_LOG = os.path.expanduser("~/.local/state/ot-liveness/log.jsonl")
_SELF = {}


def _self_ids():
    if not _SELF:
        import hashlib
        try:
            with open(os.path.abspath(__file__), "rb") as f:
                _SELF["guard"] = hashlib.sha256(f.read()).hexdigest()[:12]
        except OSError:
            _SELF["guard"] = "?"
        _SELF["rt"] = os.path.basename(os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
        _SELF["host"] = self_alias()
    return _SELF


def liveness_row(target, tool, verdict, why=None, **extra):
    """ONE deletion-time liveness record (DELETE-SAFETY 12-06; RETIRE-FIX could not say after the fact which deleted paths had been live): who deleted
    what with which tool copy, and exactly what the liveness check saw at that moment (processes scanned and how old that scan was, docker answer,
    fleet-list age, recent-write scan result and duration)."""
    me = _self_ids()
    row = {"t": int(time.time()), "host": me["host"], "tool": tool, "pid": os.getpid(), "rt": me["rt"], "guard": me["guard"],
           "path": os.path.abspath(target), "verdict": verdict}
    if why:
        row["why"] = str(why)[:300]
    row["saw"] = {k: v for k, v in EVID.items()}
    row.update(extra)
    return row


def log_liveness(row, path=None):
    """append + fsync BEFORE the delete starts (the 12-06 sweeps were killed with their log unflushed).  Never raises.  Paths outside /srv are logged only
    when OT_LIVENESS_LOG is set (tests)."""
    try:
        p = path or os.environ.get("OT_LIVENESS_LOG")
        if not p:
            if not str(row.get("path", "")).startswith(("/srv/", "/dev/shm/")):
                return False
            p = LIVENESS_LOG
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a") as f:
            f.write(json.dumps(row) + "\n")
            f.flush()
            os.fsync(f.fileno())
        return True
    except Exception:  # noqa: BLE001
        return False


EXPORT_OK = ("ot-run", "ot-fleet-hold")          # only job clients (and explicit remote holders) count across hosts: a `tail`, `grep` or cleaner cmdline never does


def live_export(proc="/proc"):
    """the /srv paths this machine's ot-run clients (local or `ssh host ... ot-run ...`) and running containers name -> sorted list.  Fed to the hub by
    fleet_live_sync.py; the merged list is what fleet_refusal() reads on every host."""
    out = set()
    for p in glob.glob(proc + "/[0-9]*"):
        try:
            with open(p + "/cmdline", "rb") as f:
                c = f.read().decode("latin1").replace("\0", "\n")
        except OSError:
            continue
        if not any(k in c for k in EXPORT_OK):
            continue
        for m in SRV.finditer(c):
            out.add(m.group(0).rstrip("/"))
    for m in SRV.finditer(container_mount_text() or ""):
        out.add(m.group(0).rstrip("/"))
    return sorted(out)


_LEGACY_SAID = []


def keep_dbs_refusal(target):
    """KEEP-DBS 12-25 (COORD): no rule set, switch or marker lets a target go that holds a database of COUNT's keep list (keep_dbs.py beside this file; without it
    nothing is deleted)"""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        if here not in sys.path:
            sys.path.append(here)
        import keep_dbs
        return keep_dbs.refusal(os.path.abspath(target), hosts={os.uname().nodename, self_alias()})
    except Exception as e:                            # noqa: BLE001  whatever goes wrong here must not let a database go
        return "KEEP-DBS: the check against COUNT's keep list failed (%s: %s): nothing is deleted" % (type(e).__name__, str(e)[:160])


def refuse(target, protected=None, ptext=None, why_list=None, current=None, allow=None, trimmed_dirs=None, sealed_ok=False, parts=None, inner=()):
    """_refuse_rules(), and when these let the target go, COUNT's keep list.  parts = the paths of the target that would go, when a folder nobody can list stays
    behind (sealed_delete.user_approved_delete): every other rule still looks at the whole target.  inner: see below_refusal()"""
    why = _refuse_rules(target, protected, ptext, why_list, current, allow, trimmed_dirs, sealed_ok, inner)
    if not why:
        why = keep_dbs_refusal(target) if parts is None else next(filter(None, map(keep_dbs_refusal, parts)), None)
        EVID["why"] = why
    return why


def _refuse_rules(target, protected=None, ptext=None, why_list=None, current=None, allow=None, trimmed_dirs=None, sealed_ok=False, inner=()):
    """OWNER 12-06 (COORD relay, hosts being terminated): NO hold-back rule.  Only (a) a symlink / alias, (b) a path too shallow to be a job folder and
    (c) a path a RUNNING process or container uses (cwd, open file, command line, docker mount) is refused.  Listings, protect.d, leases, .keep,
    ages, signed-unexported, ancestor protects: all gone.  Exceptions kept since: sealed trees, the bounded .ot-keep-until marker (R34-1209; since
    DISK-EPYC10 12-16 on the target; an EXPLICIT one (lane / COORD text, not a keep_renew auto marker) also on any dir above it strictly below the lane
    dir, or any dir below a dir target; 48 h cap, 20 GB floor; a lane dir's own
    marker only makes ot_sweep skip the lane), counted DBs, spool, and the kit around the target (KIT-SCOPE 12-17: a live or 48 h-recent kit protects every part of it).  OT_GUARD_LEGACY=1 restores the old rule set (tests of those rules only)
    EXCEPT the rule for sealed trees, KEEP-TREE and .keep_stage_odbs below the target (12-25) and the counted-db rule (ARCHIVED-BYTES 12-16, COORD): legacy mode runs counted_db_refusal first, against the same verified-bytes list, and
    says so on stderr and in alerts.log whenever it refuses."""
    kt0_ = keep_tree_up(target) or stage_keep_up(target, ptext)                           # KEEP-TREE 12-22: the cheap half first (target + ancestors), in the running-only and the legacy rule set alike
    if kt0_:
        EVID.clear()
        EVID["why"] = kt0_
        return kt0_
    if os.environ.get("OT_GUARD_LEGACY") == "1":
        if not _LEGACY_SAID:
            _LEGACY_SAID.append(1)
            sys.stderr.write("ot_delete_guard: OT_GUARD_LEGACY=1 is set: legacy rule set active (the counted-db rule still applies)\n")
        cd_ = counted_db_refusal(os.path.abspath(target))           # the path itself (canon() may name a scratch root this host does not have)
        if cd_:
            sys.stderr.write("ot_delete_guard: OT_GUARD_LEGACY=1 is set (legacy rule set active); the counted-db rule still applies: %s\n" % cd_)
            guard_alert("OT_GUARD_LEGACY=1 active; counted-db rule enforced: " + cd_)
            return cd_
        return refuse_legacy(target, protected, ptext, why_list, current, allow, trimmed_dirs) or below_refusal(target, ptext, sealed_ok, inner=inner)      # the legacy switch does not turn the walk below off
    EVID.clear()
    why = _refuse_running_only(target, ptext, sealed_ok)
    if not why:
        why = below_refusal(target, ptext, sealed_ok, inner=inner)     # the walk only when nothing cheaper refused (a tree a job uses is refused with no walk)
    EVID["why"] = why
    return why


# OWNER RULE 6 (12-06) + COORD 12-18: only a RUNNING process / container keeps a path.  The .ot-keep-until marker (target, ancestors, below a dir target), the 48 h kit
# recency hold and the copied-data ctime clause are OFF in the default path; OT_GUARD_KEEP_MARKERS=1, OT_GUARD_KIT_RECENT_H=48 and OT_GUARD_RECENT_CTIME=1 restore them
# (tests, emergencies).  A kit between steps is held by its STATE (kit_consumer_refusal), not by an age.
KEEP_MARKERS = os.environ.get("OT_GUARD_KEEP_MARKERS", "0") == "1"
KEEP_MARK = _omm.KEEP_MARK        # R34-1209 (COORD, DIE-S81-KV t2_att bind loss): a result dir an owner has not exported yet
KEEP_MAX_S = _omm.KEEP_MAX_S     # bounded: the marker never protects for more than 48 h from its own mtime (disk never blocks, OWNER 12-06)
# OPS-LANE 12-14 (COORD): the floor was 150 GB, which on hosts at 87-98 % used voided EVERY marker (epyc8 MERGED-DRC-2/mdrc8 swept with a lane marker to 12-28,
# epyc10 S81-T9-BIND/rows).  A marker is the owner's explicit hold; only a real emergency (free space under this floor) may override it.
KEEP_DISK_FLOOR_GB = float(os.environ.get("OT_GUARD_KEEP_FLOOR_GB", "20"))


# COORD 12-16 (PR #37, KEEP-MARKER-AUDIT): almost every marker on the fleet is a keep_renew AUTO marker ("[FLEET keep_renew: new lane-root entry ...]"
# on every new entry of a lane, renewed while anything is written), so a tree-wide hold for those would hold everything written in the last day
# against every cleaner.  Only an EXPLICIT marker -- one whose text, once the epoch and keep_renew's own "[renewed by ...]" tags are removed, states
# something a lane or COORD wrote -- holds the dirs below it (ancestor rule) and above it (descendant rule).  A bare epoch, a renewed-only marker and a
# fleet-made marker hold only their own dir, exactly as before this change.
_RENEW_TAG = re.compile(r"\[renewed by FLEET keep_renew\]")
_AUTO_TAG = re.compile(r"\[FLEET (?:keep_renew:|R41 renewed expired marker)")


_RENEW_TAG_TEXT = "[renewed by FLEET keep_renew]"
_NUMLIKE = re.compile(r"^[-+.]?[0-9]")    # a leading word that starts like a number (1797000000.5, 1.797e9, 2026-12-26T03:05:25Z, 1797x): a time or a broken one, not a statement


def marker_is_explicit(line):
    """True when the marker's first line carries lane / COORD text, False for a bare epoch, keep_renew renew tags only, or a fleet auto marker.
    PR #37 review: a cut-off renew tag at the end (keep_renew cut the text at 200 chars) and number-like leading words (a non-integer first word
    keep_renew's isdigit() rejected and kept as text) are not lane text either."""
    words = line.split()[1:]
    while words and _NUMLIKE.match(words[0]):
        words = words[1:]
    rest = " ".join(words)
    if _AUTO_TAG.search(rest):
        return False
    rest = _RENEW_TAG.sub(" ", rest)
    i = rest.rfind("[")
    if i >= 0 and "]" not in rest[i:] and _RENEW_TAG_TEXT.startswith(rest[i:].rstrip()):
        rest = rest[:i]
    return bool(rest.strip())


def _read_marker(mk):
    """-> (until or None for "no first-line epoch", mtime, explicit) of a marker file, or None (absent, garbage); a non-regular or unreadable marker is PRESENT (no epoch, not explicit)"""
    try:
        st = os.lstat(mk)
    except OSError:
        return None                          # absent
    if not stat_isreg(st.st_mode):
        return None, st.st_mtime, False      # a FIFO / symlink / device where the marker should be: PRESENT (protects its own dir, not propagated), never absent
    line, _mt, state = read_marker_line(mk)   # MARKER-READ-1216: the one safe read (FIFO + byte rules); st.st_mtime is kept as the lstat above saw it
    if state == _omm.ABSENT:
        return None
    if state != _omm.OK:
        return None, st.st_mtime, False      # unreadable / swapped for a non-regular file: present, fail closed
    try:
        first = line.split()
        until = float(first[0]) if first else None
    except ValueError:
        return None
    if until is not None and math.isnan(until):
        return None                          # "nan": garbage, like any other unparsable first word (it would make the verdict raise); "inf" -> the cap
    return until, st.st_mtime, marker_is_explicit(line)


def _marker_reason(d, raw, now, max_s=None, where=""):
    """the R34-1209 verdict on the marker of dir d: expiry, the KEEP_MAX_S cap from the file's mtime and the KEEP_DISK_FLOOR_GB floor"""
    if raw is None:
        return None
    until, mtime = raw[0], raw[1]
    cap_s = KEEP_MAX_S if max_s is None else max_s
    cap = mtime + cap_s
    until = min(mtime + KEEP_MAX_S if until is None else until, cap)      # no epoch on the first line: 48 h from mtime, whatever the cap
    if now >= until:
        return None
    try:
        sv = os.statvfs(d)
        if sv.f_bavail * sv.f_frsize / 2**30 < KEEP_DISK_FLOOR_GB:
            return None
    except OSError:
        return None
    return "keep marker %s%s (owner's result dir, until %d, max %g h)" % (KEEP_MARK, where, int(until), cap_s / 3600)


def keep_marker_refusal(t, now=None, max_s=None):
    """-> reason when <t>/.ot-keep-until (first line: epoch seconds the owner wants it kept until, optional text after) is valid: not expired,
    not older than KEEP_MAX_S counted from the file's mtime, and the filesystem has at least KEEP_DISK_FLOOR_GB free.  Never raises."""
    import time as _t
    now = now or _t.time()
    return _marker_reason(t, _read_marker(os.path.join(t, KEEP_MARK)), now, max_s)


# DISK-EPYC10 12-16: a marker held only its own dir as an exact target: `ot-delete rec/<name>/6_final.odb` and `ot-delete rec/` both passed a marked
# rec/<name>/.  A marker now also holds every path BELOW its dir (ancestor walk strictly below the lane dir: a lane dir's own marker stays ot_sweep's only, COORD 12-16) and every dir ABOVE it (descendant markers, found by
# the one tree walk recent_write_refusal already does).  Same cap and floor as the target's own marker.  Bulk callers (ot-autoclean per-file deletes) call
# refuse() once per file: the ancestor lookups are cached per directory for KEEP_CACHE_S, so a deep tree costs one lstat per directory, not per file.
# A marker written during a long bulk pass is seen within KEEP_CACHE_S for the dirs above the file being deleted (the file's own dir and a dir target's
# own / descendant markers are read fresh every call).
KEEP_CACHE_S = float(os.environ.get("OT_GUARD_KEEP_CACHE_S", "15"))
_KEEP_CACHE = {}                 # dir -> (monotonic time read, _read_marker result)


def _cached_marker(d):
    now = time.monotonic()
    hit = _KEEP_CACHE.get(d)
    if hit is not None and now - hit[0] < KEEP_CACHE_S:
        return hit[1]
    if len(_KEEP_CACHE) > 100000:
        _KEEP_CACHE.clear()
    raw = _read_marker(os.path.join(d, KEEP_MARK))
    _KEEP_CACHE[d] = (now, raw)
    return raw


def _below_keep_floor(d):
    try:
        sv = os.statvfs(d)
        return sv.f_bavail * sv.f_frsize / 2**30 < KEEP_DISK_FLOOR_GB
    except OSError:
        return True


def _lane_root_n(parts):
    """number of leading path parts that make the lane dir: <...>/claude/<lane> at the OUTERMOST 'claude' component (a nested 'claude' dir inside a
    lane is not a lane root), else the 4-component dir (/srv/<scratch>/claude/<lane> = parts[:5])"""
    for i, c in enumerate(parts):
        if c == "claude" and i + 1 < len(parts):
            return i + 2
    return 5


def is_lane_root(d):
    parts = d.rstrip("/").split("/")
    return len(parts) == _lane_root_n(parts)


def ancestor_keep_refusal(t, now=None):
    """-> reason when a dir strictly above t and strictly below the lane dir (/srv/<scratch>/claude/<lane>) holds a valid marker.
    Only EXPLICIT markers propagate (marker_is_explicit, COORD 12-16).  COORD 12-16 (PR #37): the lane dir's own marker is NOT propagated.  keep_renew renews lane markers, so a lane marker would freeze a whole lane's space
    for every cleaner; it keeps only its ot_sweep meaning (skip the lane, 7 days).  Entry-level and deeper markers propagate.
    A valid marker file is held by its own dir like any other file (a per-file bulk pass must not delete the marker first and then the tree it
    held); a hold is released by removing the marker by hand or by expiry.  The parent dir is read fresh, higher dirs through the per-directory cache.
    Every marker has the 48 h cap."""
    now = now or time.time()
    parts = t.rstrip("/").split("/")
    for n in range(len(parts) - 1, max(_lane_root_n(parts), 4), -1):
        d = "/".join(parts[:n])
        raw = _read_marker(os.path.join(d, KEEP_MARK)) if n == len(parts) - 1 else _cached_marker(d)
        if not raw or not raw[2]:
            continue                         # absent, or not explicit (bare / renewed-only / fleet auto marker): holds only its own dir
        r = _marker_reason(d, raw, now, where=" on %s" % d)
        if r:
            return r
    return None


def stat_isreg(mode):
    import stat as _s
    return _s.S_ISREG(mode)


# FLEET 12-11 (COORD, after the kit_start_b / sweep audit: an evidence tarball never holds the routed DB, so a tree delete is irreversible): a tree that
# holds the routed database of a COUNTED unit (STAGE1-TALLY.tsv stage1=yes, odb_sha256) is refused until that sha is archived.
# ARCHIVED-BYTES 12-16 (COORD ruling): "archived" means VERIFIED BYTES, read from archived_dbs.txt, never from exported_records.txt.  exported_records.txt
# listed every INDEX ODB sha, and 674 of the 905 counted shas rested only on RTX-FULL-AGI-META rows whose rtx-pro 6_final.odb no longer exists anywhere:
# the guard released them as "archived".  archived_dbs.txt is written by the hub drain (auto_export.write_guard_archived): one row per INDEX file whose
# bytes were seen (exists, INDEX size, INDEX sha256) on AGIdock or reported by rtx-pro, under a '# archived-bytes-verified <epoch>' header.  A list
# without that header (legacy '# built', '# archived-bytes-UNVERIFIED' when a source was unreachable), unparseable, missing or older than
# ARCHIVED_MAX_AGE_H releases NOTHING: every counted sha is refused, with an alert (archive bytes can vanish, so an old verification is not reused).
# counted_dbs.txt is built on the hub by counted_dbs.py and pushed with the other guard lists; its header says whether the rule is on ("# enabled 1"): the
# header value is informational, the rule always refuses.  A MISSING or UNPARSEABLE counted list fails CLOSED (any *.odb is refused, with an alert); a STALE
# but parseable one is still used (the counted set only grows, so it can only under-list new units) with an alert once it is older than LIST_WARN_AGE_H.  A pending sha is only searched for in files named *.odb (>= 1 MiB),
# hashed once per (path, size, mtime).
COUNTED_LIST = os.path.expanduser("~/.local/state/ot-delete-guard/counted_dbs.txt")
ARCHIVED_LIST = os.path.expanduser("~/.local/state/ot-delete-guard/archived_dbs.txt")
ARCHIVED_MAX_AGE_H = float(os.environ.get("OT_GUARD_ARCHIVED_MAX_AGE_H", "12"))   # older verified list: releases nothing (bytes may have gone since)
ARCHIVED_SOURCES = ("agidock", "rtx-pro")
LIST_WARN_AGE_H = float(os.environ.get("OT_GUARD_LIST_WARN_AGE_H", "12"))      # either list older than this: alert (the list is still used)
GUARD_ALERTS = os.path.expanduser("~/.local/state/ot-delete-guard/alerts.log")
ODB_SHA_CACHE = os.path.expanduser("~/.local/state/ot-delete-guard/odb_sha_cache.json")


def guard_alert(msg, path=None, now=None):
    """append one line to alerts.log (the hub collects it and posts it to COORD); at most one identical line per 30 min; never raises"""
    try:
        path = path or GUARD_ALERTS
        now = time.time() if now is None else now
        os.makedirs(os.path.dirname(path), exist_ok=True)
        last = None
        try:
            with open(path) as f:
                for ln in f:
                    if ln.rstrip("\n").split("\t", 2)[-1] == msg:
                        last = float(ln.split("\t", 1)[0])
        except (OSError, ValueError):
            pass
        if last is not None and now - last < 1800:
            return
        with open(path, "a") as f:
            f.write("%d\t%s\t%s\n" % (now, os.uname().nodename, msg))
    except OSError:
        pass


def load_counted(path=None, now=None):
    """-> (enabled, {odb_sha256: unit}, built_epoch) or (None, reason, None) when the list is missing, unreadable or has no '# built' header.  Age is NOT
    checked here: a stale parseable list is still used by counted_db_refusal (which alerts)."""
    now = time.time() if now is None else now
    try:
        with open(path or COUNTED_LIST) as f:
            head = f.readline()
            m = re.match(r"# built (\d+)(?: enabled (\d))?", head)      # enabled: 0 off, 1 REFUSE, 2 WARN (alert line, delete proceeds)
            if not m:
                return None, "counted_dbs.txt has no '# built <epoch>' header", None
            out = {}
            for ln in f:
                a = ln.rstrip("\n").split("\t")
                if re.fullmatch(r"[0-9a-f]{64}", a[0]):
                    out[a[0]] = a[1] if len(a) > 1 else ""
            return int(m.group(2) or 0), out, int(m.group(1))
    except OSError as e:
        return None, "counted_dbs.txt unreadable: %s" % e.strerror, None


def load_archived(path=None, now=None):
    """-> (set of sha256 whose archive bytes were verified, None) or (None, reason) when the list cannot be trusted: missing, unreadable, without the
    '# archived-bytes-verified <epoch>' header (a legacy '# built' list or an '# archived-bytes-UNVERIFIED' one), dated in the future or older than
    ARCHIVED_MAX_AGE_H.  Rows: <sha256>\t<agidock|rtx-pro>\t<path>\t<size>\t<seen epoch>; a row seen more than ARCHIVED_MAX_AGE_H ago (or in the future) and any malformed row are ignored."""
    now = time.time() if now is None else now
    try:
        with open(path or ARCHIVED_LIST) as f:
            head = f.readline().rstrip("\n")
            m = re.match(r"# archived-bytes-verified (\d+)(\s|$)", head)
            if not m:
                return None, "archived_dbs.txt is not a verified list (header %r)" % head[:120]
            built = int(m.group(1))
            if built > now + 600:
                return None, "archived_dbs.txt is dated in the future (%d)" % built
            if now - built > ARCHIVED_MAX_AGE_H * 3600:
                return None, "archived_dbs.txt is %.1f h old (> %g h)" % ((now - built) / 3600, ARCHIVED_MAX_AGE_H)
            out = set()
            for ln in f:
                a = ln.rstrip("\n").split("\t")
                if len(a) == 5 and re.fullmatch(r"[0-9a-f]{64}", a[0]) and a[1] in ARCHIVED_SOURCES and a[2].startswith("/") and a[3].isdigit() \
                        and a[4].isdigit() and -600 <= now - int(a[4]) <= ARCHIVED_MAX_AGE_H * 3600:     # each row's own seen epoch: an old row never releases
                    out.add(a[0])
            return out, None
    except (OSError, UnicodeDecodeError) as e:
        return None, "archived_dbs.txt unreadable: %s" % (getattr(e, "strerror", None) or e)


HELD_MAX_AGE_H = 3.0      # a fleet copy proven to be on hold longer ago than this no longer counts


def trials_only(path=None, now=None):
    """FLEET 12-25: {sha: [(host, path)]} of the databases whose verified archive copy lies only in the trials archive (source 'agidock-trials'), with the fleet
    copies of the same bytes that were proven to be on hold without an end date (rows 'held', path = /<host>:<path>).  {} for a list load_archived() does not trust."""
    now = time.time() if now is None else now
    if load_archived(path, now)[0] is None:
        return {}
    trials, held = {}, []
    try:
        with open(path or ARCHIVED_LIST) as f:
            f.readline()
            for ln in f:
                a = ln.rstrip("\n").split("\t")
                if len(a) != 5 or not re.fullmatch(r"[0-9a-f]{64}", a[0]) or not a[4].isdigit() or a[1] not in ("agidock-trials", "held"):
                    continue
                age = now - int(a[4])
                if a[1] == "agidock-trials" and -600 <= age <= ARCHIVED_MAX_AGE_H * 3600:
                    trials[a[0]] = []
                m = re.fullmatch(r"/([\w.-]+):(/.+)", a[2])
                if a[1] == "held" and m and -600 <= age <= HELD_MAX_AGE_H * 3600:
                    held.append((a[0], m.group(1), m.group(2)))
    except (OSError, UnicodeDecodeError):
        return {}
    for s_, host, p in held:
        if s_ in trials:
            trials[s_].append((host, p))
    return trials


def other_held_copy(copies, target, p):
    """a proven held copy that survives the deletion of `target` (which contains the file p), or None: on another host, or here neither p itself (by path or
    inode) nor anything below the target"""
    here, top = os.uname().nodename, os.path.realpath(target)
    for host, q in copies:
        if host != here:
            return "%s:%s" % (host, q)
        try:
            if os.path.samefile(q, p):
                continue
        except OSError:
            continue                                  # gone, or not readable: it proves nothing
        rq = os.path.realpath(q)
        if rq != top and not rq.startswith(top + "/"):
            return "%s:%s" % (host, q)
    return None


def archived_paths(sha, path=None, now=None):
    """-> [AGIdock paths] of `sha` in a list load_archived() trusts (header, age) with a row seen within ARCHIVED_MAX_AGE_H; [] otherwise"""
    now = time.time() if now is None else now
    ok, _why = load_archived(path, now)
    if not ok or sha not in ok:
        return []
    out = []
    try:
        with open(path or ARCHIVED_LIST) as f:
            f.readline()
            for ln in f:
                a = ln.rstrip("\n").split("\t")
                if len(a) == 5 and a[0] == sha and a[1] == "agidock" and a[2].startswith("/") and a[4].isdigit() and -600 <= now - int(a[4]) <= ARCHIVED_MAX_AGE_H * 3600:
                    out.append(a[2])
    except (OSError, UnicodeDecodeError):
        return []
    return out


COUNTED_HASH_MAX_BYTES = int(float(os.environ.get("OT_GUARD_COUNTED_HASH_MAX_GB", "64")) * (1 << 30))   # uncached bytes one delete may hash


def _file_sha256(p, st, cache):
    import hashlib
    key = "%s|%d|%d" % (p, st.st_size, st.st_mtime_ns)
    if key in cache:
        return cache[key]
    h = hashlib.sha256()
    with open_regular(p) as f:
        for b in iter(lambda: f.read(8 << 20), b""):
            h.update(b)
    cache[key] = h.hexdigest()
    return cache[key]


def _odb_files(t):
    """regular *.odb files of t (t itself when it is one), as (name, path, lstat)"""
    if os.path.isfile(t) and not os.path.islink(t):
        walk = [(os.path.dirname(t), [], [os.path.basename(t)])]
    else:
        walk = os.walk(t)
    for dp, dn, fn in walk:
        for f in fn:
            if not f.endswith(".odb"):
                continue
            p = os.path.join(dp, f)
            try:
                st = os.lstat(p)
            except FileNotFoundError:
                continue
            except OSError:
                yield f, p, None
                continue
            if stat.S_ISREG(st.st_mode):
                yield f, p, st


def _save_sha_cache(cp, cache):
    try:
        os.makedirs(os.path.dirname(cp), exist_ok=True)
        tmp = cp + ".tmp%d" % os.getpid()
        json.dump(cache, open(tmp, "w"))
        os.replace(tmp, cp)
    except OSError:
        pass


def warm_odb_cache(roots, cache_path=None, budget_s=None):
    """hash every *.odb under roots into the sha cache so a delete never has to hash on demand; -> number of newly hashed files.  budget_s (cron use,
    ARCHIVED-BYTES 12-16: fewer counted shas are released now, so more deletes need the hash): no new file is started after budget_s seconds and the
    cache is saved every 20 new hashes, so a bounded run resumes where the last one stopped."""
    cp = cache_path or ODB_SHA_CACHE
    try:
        cache = json.load(open(cp))
    except (OSError, ValueError):
        cache = {}
    n, t0 = 0, time.time()
    for r in roots:
        for f, p, st in _odb_files(r):
            if st is None or st.st_size < (1 << 20):
                continue
            if budget_s is not None and time.time() - t0 > budget_s and "%s|%d|%d" % (p, st.st_size, st.st_mtime_ns) not in cache:
                continue
            k = len(cache)
            try:
                _file_sha256(p, st, cache)
            except OSError:
                continue
            n += len(cache) - k
            if len(cache) != k and n % 20 == 0:
                _save_sha_cache(cp, cache)
    _save_sha_cache(cp, cache)
    return n


def counted_db_refusal(t, counted=None, archived=None, cache_path=None, alert_path=None):
    """-> reason when t (a tree, or a single file) holds a *.odb that must not be deleted: its sha256 is a counted unit's database whose archive bytes are
    not VERIFIED (archived_dbs.txt, ARCHIVED-BYTES 12-16).  BLOCKING and FAIL-CLOSED: a missing / unparseable counted list refuses any *.odb (a stale
    parseable one is used, with an alert past LIST_WARN_AGE_H); an archived list that cannot be trusted (load_archived) releases nothing, so every counted
    database is refused, with an alert; a file that cannot be read or hashed within the per-delete byte bound (warm the cache: counted_dbs.py --warm) is
    refused; a copy in the trials archive only releases a file while another fleet copy of the same bytes is on hold (trials_only); the counted list header's off / warn values (0, 2) no longer weaken the rule, and there is no environment override: the only release is the
    same sha in a trusted archived_dbs.txt."""
    if not os.path.lexists(t) or os.path.islink(t):
        return None
    files = list(_odb_files(t))
    if not files:
        return None
    first = files[0]
    now = time.time()
    if counted is None:
        on, c, built = load_counted()
        if on is None:
            guard_alert("counted-db guard FAIL-CLOSED: " + c, alert_path)
            return "counted-db guard cannot read the counted-database list (%s): %s is refused (fail closed)" % (c, first[1])
        counted = c
        if now - built > LIST_WARN_AGE_H * 3600:
            guard_alert("counted-db guard: counted_dbs.txt is %.1f h old (> %g h); still used, matching shas refused" % ((now - built) / 3600, LIST_WARN_AGE_H), alert_path)
    untrusted, trials = "", {}
    if archived is None:
        archived, why = load_archived(now=now)
        trials = trials_only(now=now)
        if archived is None:
            guard_alert("counted-db guard FAIL-CLOSED: %s; no counted database is released" % why, alert_path)
            archived, untrusted = set(), "; archive list untrusted, nothing released: " + why
    pending = {s_: u for s_, u in counted.items() if s_ not in archived}
    if not pending:
        return None
    cp = cache_path or ODB_SHA_CACHE
    try:
        cache = json.load(open(cp))
    except (OSError, ValueError):
        cache = {}
    before = len(cache)
    hit = None
    budget = COUNTED_HASH_MAX_BYTES
    for f, p, st in files:
        if st is None:
            hit = "counted-db guard cannot read database %s (fail closed): %s" % (f, p)
            break
        if st.st_size < (1 << 20):
            continue                                  # no routed database is under 1 MiB
        if "%s|%d|%d" % (p, st.st_size, st.st_mtime_ns) not in cache:
            budget -= st.st_size
            if budget < 0:
                hit = "counted-db guard cannot verify %s within the %g GiB hash bound (fail closed; warm the sha cache with counted_dbs.py --warm)" % (p, COUNTED_HASH_MAX_BYTES / (1 << 30))
                break
        try:
            sh = _file_sha256(p, st, cache)
        except FileNotFoundError:
            continue
        except OSError:
            hit = "counted-db guard cannot read database %s (fail closed): %s" % (f, p)
            break
        if sh in pending and trials.get(sh) and other_held_copy(trials[sh], t, p):
            continue                                  # archived in the trials archive only, and another fleet copy stays on hold
        if sh in pending and sh in trials:
            hit = ("counted unit %s database %s (sha256 %s) is archived in the trials archive only, and no OTHER fleet copy is proven to be on hold without an end date: %s"
                   % (pending[sh] or "?", f, sh[:12], p))
            break
        if sh in pending:
            hit = "counted unit %s database %s (sha256 %s) is not archived (no verified archive copy in archived_dbs.txt%s): %s" % (pending[sh] or "?", f, sh[:12], untrusted, p)
            break
    if len(cache) != before:
        _save_sha_cache(cp, cache)
    return hit


SHM = "/dev/shm"
SHM_OK = False                       # ot-delete sets it (it has asked who the caller is); for every other caller of refuse() a path near /dev/shm stays too shallow


def _sudo_grep(text, files):
    return subprocess.run(["sudo", "-n", "env", "LC_ALL=C", "grep", "-lF", "--", text] + files, capture_output=True, text=True, timeout=60)


def shm_refusal(t):
    """SHM 12-25 (FLEET: lanes' own folders /dev/shm/NAME filled the quota and nothing could remove them): why t is not a folder or file below /dev/shm that is
    wholly ours and mapped by nobody, or None.  All other rules (open files, markers, counted databases, COUNT's keep list) are asked as for every path"""
    if not t.startswith(SHM + "/") or os.path.realpath(t) != t or not (os.path.isdir(t) or os.path.isfile(t)):
        return "not a folder or regular file below %s" % SHM
    uid, dev = os.getuid(), os.lstat(SHM).st_dev

    def stop(e):
        raise e
    try:
        for r, ds, fs in os.walk(t, onerror=stop) if os.path.isdir(t) else [(t, [], [])]:
            for p in [r] + [os.path.join(r, n) for n in ds + fs]:
                st = os.lstat(p)
                if st.st_uid != uid:
                    return "%s belongs to another user" % p
                if st.st_dev != dev:
                    return "%s is on another file system" % p
        rest = []
        for q in os.listdir("/proc"):
            if q.isdigit():
                try:
                    with open("/proc/%s/maps" % q, errors="replace") as f:
                        if any(" %s/" % t in ln or ln.rstrip("\n").endswith(" " + t) for ln in f):
                            return "pid %s has a file of it mapped" % q
                except (FileNotFoundError, ProcessLookupError):
                    continue
                except PermissionError:
                    rest.append("/proc/%s/maps" % q)
        if rest:                                            # other users' processes; one that has ended meanwhile is not an error
            r = _sudo_grep(" %s%s" % (t, "/" if os.path.isdir(t) else ""), rest)
            if r.stdout.strip():
                return "%s has a file of it mapped" % r.stdout.split()[0]
            if any("No such" not in ln for ln in r.stderr.splitlines()):
                return "the mapped files of other users' processes can't be read: %s" % r.stderr.strip()[:120]
    except (OSError, subprocess.SubprocessError) as e:
        return "%s can't be checked (%s)" % (getattr(e, "filename", None) or t, type(e).__name__)
    return None


def _refuse_running_only(target, ptext=None, sealed_ok=False):
    ab = os.path.abspath(target)
    t = canon(ab)
    if os.path.islink(target) or canon(os.path.realpath(target)) != t:
        return "symlink or realpath differs"
    if ab.startswith(SHM + "/"):
        why = shm_refusal(ab)
        if why:
            return why
    if len([x for x in t.split("/") if x]) < 5 and not (SHM_OK and ab.startswith(SHM + "/")):
        return "too shallow to be a job folder"
    sr_ = sealed_refusal(t, ptext, root_marker_ok=sealed_ok)
    if sr_:
        return sr_
    rp = os.path.realpath(ab)            # markers are read on the real filesystem path (canon() maps every scratch root to scratch2)
    if KEEP_MARKERS:
        km_ = keep_marker_refusal(rp) or ancestor_keep_refusal(rp)
        if km_:
            return km_
    cd_ = counted_db_refusal(t)
    if cd_:
        return cd_
    used = live_usage_refusal(t, ptext)
    if used:
        return used
    sp_ = spool_refusal(t)
    if sp_:
        return sp_
    rw_ = recent_write_refusal(rp)
    if rw_:
        return rw_
    kc_ = kit_consumer_refusal(rp, ptext)
    if kc_:
        return kc_
    return kit_scope_refusal(rp, ptext)      # last: the target's own checks first, then the kit around it (KIT-SCOPE 12-17)


def refuse_legacy(target, protected=None, ptext=None, why_list=None, current=None, allow=None, trimmed_dirs=None):
    """None = allowed.  protected/ptext may be passed in (tests, batch callers); otherwise loaded.  protect.d only ever adds a refusal: a target the
    other rules already refuse keeps its own reason."""
    return (_refuse(target, protected=protected, ptext=ptext, why_list=why_list, current=current, allow=allow, trimmed_dirs=trimmed_dirs)
            or protect_d_refusal(target))


def _refuse(target, protected=None, ptext=None, why_list=None, current=None, allow=None, trimmed_dirs=None):
    t = canon(os.path.abspath(target))
    jr = jobroot_refusal(os.path.abspath(target))
    if jr:
        return jr
    if os.path.islink(target) or os.path.realpath(target) != os.path.abspath(target):
        if canon(os.path.realpath(target)) != t:
            return "symlink or realpath differs"
    kr = keep_refusal(target)
    if kr:
        return kr
    yp = young_probe_refusal(target, trimmed_dirs=trimmed_dirs)
    if yp:
        return yp
    rr = routed_unsigned_refusal(t)
    if rr:
        return rr
    cr = closed_unit_refusal(os.path.abspath(target))
    if cr:
        return cr
    m = TREE_ROOT.match(t)
    if m and m.group("rest"):
        return "partial delete inside source tree %s (whole trees only)" % os.path.basename(m.group("root"))
    if m and not m.group("rest"):
        nt = newer_than_current(t if os.path.isdir(t) else target, current)
        if nt:
            return nt
    if protected is None:
        protected, err = load_list()
        if protected is None:
            if m:
                return err                     # a source tree needs the normal protected list
            return service_dataset_refusal(target, live_text() if ptext is None else ptext)
    allow = load_allow_exact() if allow is None else allow
    # FLOW-OPS-1300 item 13 (FLEET-WATCH-R7: ~97 % of 4,400 idle failed / superseded attempt dirs per host refused): a die's work_root (the rows container
    # .../runs/<die>/kit-wave) is protected as a whole, so every old attempt_N inside it was refused.  Owner rule 11-12 (keep only live jobs, live / queued refs, signed until
    # archived): an attempt_N dir is NOT protected by an ANCESTOR entry.  It stays refused when it is listed itself (the latest attempts of live / queued rows,
    # build_protected_live.live_attempt_paths), holds something listed (PROTECTED-DBS, binds of record), holds a signed result, holds an unsigned routed result
    # (routed_unsigned_refusal above), or a live process / ot-run command line names it (below).
    ad = unit_dir_of(t)
    # CLEAN-DISK-0750 (COORD 11-24): a SIGNED attempt whose every own record is in the verified archive index (exported_records.txt, sha256 match) is not held by
    # the rows-container ancestor either; before this every signed attempt stayed refused for ever after its export (1.37 TB fleet-wide).  Still refused when
    # listed itself, holding something listed, .keep / lease / live process, and a signed attempt with any unexported record (signed_unexported_refusal).
    ld = None if ad else legacy_item_dir_of(t)
    unit = ad or ld
    ad_free = bool(unit) and (not attempt_signed(unit) or signed_attempt_exported(unit))
    for p in protected:
        if t.startswith(p + "/") and t in allow:
            continue                                  # exact exception: only a protected ANCESTOR is skipped
        if ad_free and unit.startswith(p + "/"):
            continue                                  # an ancestor of the attempt dir (the rows container): not a protection of the attempt
        if p == t or p.startswith(t + "/") or t.startswith(p + "/"):
            if p.endswith("/."):                      # OPS-SUPPORT-R1: "<lane dir>/." = a lane dir a handoff / post of the last 24 h names (build_protected_live.lane_root_paths)
                return "live lane dir (named by a handoff or lane post updated in the last 24 h; delete its idle trees, not the lane dir): " + p[:-2]
            return "protected (kit_wave.json src/bind of record/marker/prov): " + p
    su = signed_unexported_refusal(os.path.abspath(target))      # after the list: a protected tree keeps its own reason
    if su:
        return su
    rt_ = recovery_tier_refusal(os.path.abspath(target))
    if rt_:
        return rt_
    lr = lease_refusal(t)
    if lr:
        return lr
    pt = live_text() if ptext is None else ptext
    sr = service_dataset_refusal(target, pt)
    if sr:
        return sr
    if names_path(pt, t):
        return "live process cwd/open file/cmdline under it"
    if ad and ad != t and names_path(pt, ad):
        return "live process cwd/open file/cmdline under its attempt dir"
    return None


def names_path(text, p):
    """CLEAN-AGGR-R3 (FABLE-FLOW-2200: a live specA7 run-item kept specA): p occurs in text as a whole path -- followed by '/', the end, or a
    character that cannot continue a path component -- not as the prefix of a longer name"""
    if p not in text:
        return False
    return re.search(re.escape(p) + r"(?=$|[/\s\x00'\";:,)=|&<>\]}*?`])", text) is not None


def lease_refusal(t):
    """CLEAN-AGGR-R3 leases (tools/fleet/ot_lease.py): a live lease on t, inside t or containing t keeps it"""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import ot_lease
    except ImportError:
        return None
    r = ot_lease.covering(t, ot_lease.leases())
    if r:
        return "leased by %s until %s: %s" % (r.get("owner"), time.strftime("%F %T", time.localtime(float(r.get("expires") or 0))), r.get("path"))
    return None


if __name__ == "__main__":
    if sys.argv[1] == "live-export":
        print("# host %s %d" % (self_alias(), time.time())); print("\n".join(live_export())); sys.exit(0)
    if sys.argv[1] == "build":
        s = build_protected(sys.argv[2].split(",")); write_list(s, sys.argv[3]); print(len(s), "protected paths ->", sys.argv[3])
    else:
        r = refuse(sys.argv[2], *(([load_list(sys.argv[3])[0]] if len(sys.argv) > 3 else [])))
        print("REFUSE: " + r if r else "ok"); sys.exit(1 if r else 0)
