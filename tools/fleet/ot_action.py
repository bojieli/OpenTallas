#!/usr/bin/env python3
"""ot_action.py: run one flow stage as a cached, sandboxed ACTION (TOOL-CAS, FABLE-INFRA-GAPS G1 + G11; OWNER 11-29 "the way commercial tools
do": Bazel action cache + sandbox, ccache direct mode for discovered inputs).

  ot_action.py run --stage S --work W [--root TOK=PATH ...] [--token TOK=STR ...] [--sandbox auto|on|off] [--lookup-only] [--no-lookup]
                   [--peers] [--exclude GLOB ...] [--store ST] -- CMD [ARG ...]
  ot_action.py key  (same arguments)        print the primary key and the canonical action description (G11: the hermetic key of a stage)

WHAT AN ACTION IS.  CMD run with cwd = the caller's cwd, writing ONLY into the work dir W (the kit / attempt dir).  Its result is
  * the W DELTA: every file created or changed under W (content, mode), every path deleted, the full listing of every directory it created
    or changed; W/logs/ (ot-run's own logs) and W/.ot-action/ (receipts) are never part of it;
  * its stdout and stderr (replayed on a hit: kit_wave parses stage output) and rc (only rc 0 is cached).
ROOTS make the action relocatable: W is always root W; the caller adds the launch tree (T), the rt (RT), ... Every occurrence of a root path
(and of a --token string such as the rt sha) in argv, cwd, env, the files it reads and the files it writes is replaced by @@OTA:<TOK>@@
before hashing / storing, and the current values are substituted back when a result is materialised.  So a new attempt dir, or an rt move,
hits the cache whenever the CONTENT the stage read is unchanged.  A binary output that contains a root path is not rewritten: its entry is
pinned to those root values (only hits where they are equal).

KEY (two levels, ccache "direct mode").  pk = sha256 of the normalized description (stage, argv, cwd, kept env, root tokens, system
fingerprint, schema).  Under pk, each entry records the READ SET the stage actually used, discovered by strace on the run that made it:
every file opened for reading (F: sha256 of its normalized content), every directory listed (D: sha of the sorted names), every path
probed by stat / access / readlink (S:<type> / L:<target>), every probe that found nothing (M), every binary executed (F).  For paths under
W the fingerprint is of W's state BEFORE the stage (a file the stage rewrote is keyed on what it read, not on what it wrote).  System
paths (/usr, /lib, /etc, /proc, /dev, ~/.local, ...) are covered by the system fingerprint instead; content-keyed tool memo caches
(/var/tmp/ot-*, ~/.cache, __pycache__) are ignored.  A lookup HITS the most recently used entry whose every read matches now.
On a miss the reason is printed: the first read that differs (Bazel --explain).

SANDBOX.  --sandbox auto|on: CMD runs under bwrap with the host read-only except W, a private /tmp, /var/tmp, ~/.cache and /dev/shm.
A write anywhere else fails inside the sandbox; under auto, a stage that then fails with a write refused outside W is re-run once without
the sandbox (SANDBOX-ESCAPE, never cached).  Without bwrap (or --sandbox off) the trace still catches every write outside W.
IMPURE actions are run but never cached: a write outside W (and the allowed caches), a network connect, an ssh / scp / rsync / curl / docker
exec (a container's reads cannot be traced; declare such steps through their own inputs instead), an untraceable relative path.

Exit: CMD's rc (hit: 0); --lookup-only miss: 10; usage 2.  Every run appends one line to <store>/ac/log.jsonl (ot_cas.py ac-stats) and
writes W/.ot-action/<stage>.json (key, entry, event, read and output counts, seconds).  Stdlib only."""
import argparse
import fnmatch
import hashlib
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_cas as CAS  # noqa: E402
import ot_store as OS  # noqa: E402

SCHEMA = "opentallas.ot_action.v2"      # v2 (TOOL-CAS-REVIEW B1-B7): v1 entries are never served
MISS_RC = 10
TOKEN_FMT = "@@OTA:{}@@"
SYSTEM_PREFIX = ("/usr/", "/lib/", "/lib32/", "/lib64/", "/libx32/", "/bin/", "/sbin/", "/etc/", "/proc/", "/sys/", "/dev/", "/run/",
                 "/snap/", "/var/lib/", "/var/cache/", "/opt/")
HOME = os.path.expanduser("~")
USER_SYSTEM = (HOME + "/.local/lib/", HOME + "/.local/bin/", HOME + "/.local/share/", HOME + "/.local/state/", HOME + "/.cache/",
               HOME + "/.config/")          # NOT ~/.local/opentallas-tools: the pinned yosys / verilator / OpenROAD builds are hashed like any tool
# content-keyed tool memo caches (a hit there returns what a miss would compute) and byte code: neither a read nor a write there is an input
# or an impurity.  /var/tmp/ot-*: the bind-gate memo; claude/.cache: the PRE base-findings cache (pre_diff context_key); /tmp/ot-pre-slots: the
# host-wide PRE admission slots.  OT_ACTION_MEMO adds ':'-separated dirs.
MEMO_DIRS = ("/srv/opentallas-scratch2/claude/.cache", "/tmp/ot-pre-slots") + tuple(d.rstrip("/") for d in os.environ.get("OT_ACTION_MEMO", "").split(":") if d.startswith("/"))
IGNORE_GLOBS = ("*/__pycache__", "*/__pycache__/*", "*.pyc", "/var/tmp/ot-*") + tuple(g for d in MEMO_DIRS for g in (d, d + "/*"))
WRITE_OK_PREFIX = ("/dev/", HOME + "/.cache/", "/var/tmp/ot-")    # + the action's private tmp (all of /tmp inside the sandbox)
NET_TOOLS = ("ssh", "scp", "sftp", "rsync", "curl", "wget", "docker", "podman", "nc", "git-remote-http", "git-remote-https",
             "systemd-run", "systemctl", "ot-run", "ot-run-wave", "ot-job", "ot-heavy")
EXCLUDE = ("logs", "logs/*", ".ot-action", ".ot-action/*", ".cow-work", ".cow-work/*")   # .cow-work: row_gate --cow overlay workdir
# The key's AMBIENT environment: what the scheduler passes through (kit_wave exports a stage's flow env inside its command, which is argv).
# PATH and HOME are not in it: every binary a stage executes is a traced, hashed read.  Dropped: ot-run / ot-heavy job bookkeeping, the
# TOOLSTALE reference (the rt/current of the moment, a label, not an input), resource caps, terminal noise.
ENV_KEEP = re.compile(r"^(OT_|PYTHON|LD_LIBRARY_PATH$|LD_PRELOAD$|LANG$|LC_ALL$|LC_CTYPE$|LC_NUMERIC$|TZ$|YOSYS|VERILATOR|OPENROAD|ORFS|FLOW_|PLATFORM$|DESIGN_)")
ENV_DROP = re.compile(r"^(OT_HEAVY_|OT_RUN_|OT_LANE$|OT_JOB|OT_TICKET|OT_ACTION_|OT_CAS_|OT_STORE$|OT_BUILD_HASH_CACHE$|OT_PUSH_|"
                      r"OT_TOOLSTALE_RT$|OT_VL_JCAP_|OT_SCRATCH$|PYTHONDONTWRITEBYTECODE$|PYTHONUNBUFFERED$)")
TRACE_SYSCALLS = ("open,openat,openat2,creat,execve,execveat,stat,lstat,newfstatat,statx,access,faccessat,faccessat2,readlink,readlinkat,"
                  "getdents64,rename,renameat,renameat2,unlink,unlinkat,mkdir,mkdirat,rmdir,link,linkat,symlink,symlinkat,truncate,connect,"
                  "chdir,fchdir,clone,clone3,fork,vfork")


def tok(name):
    return TOKEN_FMT.format(name)


# ---- normalization ------------------------------------------------------------------------------------------------------------------------------
class Roots:
    """root tokens <-> current values.  Both the path as given and its realpath map to the token; longer values are replaced first.
    A value is replaced only as a whole name: a root path not followed by a name character (so /x/w never matches inside /x/w2), a token
    string (an rt sha, an attempt file name) not touching a letter or digit on either side (so a sha12 never matches the head of a sha40)."""

    PATH_TAIL = r"(?![A-Za-z0-9])"
    TOK_HEAD, TOK_TAIL = r"(?<![A-Za-z0-9])", r"(?![A-Za-z0-9])"      # a root path may follow a flag letter (-I/srv/..): no head rule for paths

    def __init__(self, roots=(), tokens=()):
        self.paths = {}                      # token -> current value (as given)
        self.pairs = []                      # (value, token, is_path)
        for name, p in roots:
            p = p.rstrip("/") or "/"
            self.paths[name] = p
            for v in {p, os.path.realpath(p)}:
                self.pairs.append((v, tok(name), True))
        for name, s in tokens:
            if s:
                self.paths[name] = s
                self.pairs.append((s, tok(name), False))
        self.pairs.sort(key=lambda x: -len(x[0]))
        pat = lambda v, isp: (re.escape(v) + self.PATH_TAIL) if isp else (self.TOK_HEAD + re.escape(v) + self.TOK_TAIL)  # noqa: E731
        self.rx = [(v, re.compile(pat(v, isp)), t) for v, t, isp in self.pairs]
        self.brx = [(v.encode(), re.compile(pat(v, isp).encode()), t.encode()) for v, t, isp in self.pairs]
        self.salt = CAS.sha_bytes(CAS.canon(sorted(self.pairs)))[:16]

    def norm(self, s):
        for v, rx, t in self.rx:
            if v in s:
                s = rx.sub(lambda _m, t=t: t, s)
        return s

    def norm_b(self, b):
        for v, rx, t in self.brx:
            if v in b:
                b = rx.sub(lambda _m, t=t: t, b)
        return b

    def denorm(self, s):
        for name, v in self.paths.items():
            s = s.replace(tok(name), v)
        return s

    def denorm_b(self, b):
        for name, v in self.paths.items():
            b = b.replace(tok(name).encode(), v.encode())
        return b

    def tokens_in(self, b):
        return sorted({t.decode()[6:-2] for v, rx, t in self.brx if v in b and rx.search(b)})

    def path_of(self, npath):
        """normalized path -> current absolute path"""
        return self.denorm(npath)


def is_text(b):
    return b"\x00" not in b[:65536]


def sysfp():
    """what stands in for every system path: interpreter, distribution, machine"""
    osr = ""
    try:
        osr = "".join(ln for ln in open("/etc/os-release") if ln.startswith(("ID=", "VERSION_ID=")))
    except OSError:
        pass
    py = ""
    try:
        py = subprocess.run(["python3", "-c", "import sys;print(sys.version)"], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return {"machine": platform.machine(), "os": osr.strip(), "python3": py}


ENV_FIXED = ("PATH", "HOME")                     # keyed and passed
# passed to the stage but not keyed: scheduler bookkeeping, resource caps, the store, terminal identity (none changes what a stage writes)
ENV_PASS = re.compile(r"^(OT_HEAVY_|OT_RUN_|OT_LANE$|OT_JOB|OT_TICKET|OT_ACTION_|OT_CAS_|OT_STORE$|OT_BUILD_HASH_CACHE$|OT_VL_JCAP_|OT_SCRATCH$|"
                      r"PYTHONDONTWRITEBYTECODE$|PYTHONUNBUFFERED$|USER$|LOGNAME$|TERM$|SHELL$|XDG_RUNTIME_DIR$|DBUS_SESSION_BUS_ADDRESS$)")
SCRUB = set()                                    # --env-scrub NAME: removed from the stage env and the key (a label the stage never reads)
FORCE_KEY = set()                                # --env-key NAME: keyed and passed although the default rules drop it (OT_TOOLSTALE_RT for a gate)


def kept_env(environ, roots):
    return {k: roots.norm(v) for k, v in sorted(environ.items())
            if k not in SCRUB and (k in ENV_FIXED or k in FORCE_KEY or ENV_KEEP.match(k) and not ENV_DROP.match(k))}


def stage_env(environ):
    """exactly what the stage sees: the keyed variables plus the unkeyed pass list"""
    return {k: v for k, v in environ.items()
            if k not in SCRUB and (k in ENV_FIXED or k in FORCE_KEY or ENV_KEEP.match(k) and not ENV_DROP.match(k) or ENV_PASS.match(k))}


def tool_digest():
    """the action runner's own code: a fix to how reads are keyed must not serve entries recorded by the old code"""
    h = hashlib.sha256()
    d = os.path.dirname(os.path.abspath(__file__))
    for n in ("ot_action.py", "ot_cas.py", "ot_store.py"):
        try:
            h.update(n.encode() + b"\0" + open(os.path.join(d, n), "rb").read())
        except OSError:
            h.update(n.encode() + b"\0-")
    return h.hexdigest()[:16]


def description(stage, argv, cwd, environ, roots, system=None):
    return {"schema": SCHEMA, "tool": tool_digest(), "stage": stage, "argv": [roots.norm(a) for a in argv], "cwd": roots.norm(cwd),
            "env": kept_env(environ, roots), "roots": sorted(roots.paths), "sys": system if system is not None else sysfp(),
            "salt": os.environ.get("OT_ACTION_SALT", "")}


def primary_key(desc):
    return CAS.sha_bytes(CAS.canon(desc))


# ---- fingerprints -------------------------------------------------------------------------------------------------------------------------------
# Bookkeeping receipts that carry wall-clock stamps and are rewritten by uncached stages (kit_resume.RUN_BIND_FILE: "rewritten at every
# stage, never a kit input").  In a content key: None = the file's content is not keyed (its name still is); a set = those JSON keys
# (any depth) and any entry named after a None file are dropped before hashing.  TOOL-CAS 11-29 (COORD item 2): preflight missed on them.
VOLATILE = {".rt_pin_run.json": None, ".kw_inputs.json": {"written"}, "tools_rev.json": {"t"}}


def _drop_volatile(x, keys):
    if isinstance(x, dict):
        return {k: _drop_volatile(v, keys) for k, v in x.items() if k not in keys and VOLATILE.get(k, 0) is not None}
    if isinstance(x, list):
        return [_drop_volatile(v, keys) for v in x]
    return x


def volatile_digest(path, roots):
    """-> the key digest of a VOLATILE receipt, or None when the file is not one (or is not JSON: then it is keyed as it is)"""
    keys = VOLATILE.get(os.path.basename(path), 0)
    if keys == 0:
        return None
    if keys is None:
        return "volatile"
    try:
        with open(path, "rb") as fh:
            doc = json.loads(roots.norm_b(fh.read()))
    except (OSError, ValueError):
        return None
    if os.path.basename(path) == ".kw_inputs.json" and isinstance(doc.get("files") if isinstance(doc, dict) else None, dict):
        doc["files"] = {k: _receipt_entry(os.path.dirname(path), k, v) for k, v in doc["files"].items()}
    return CAS.sha_bytes(json.dumps(_drop_volatile(doc, keys), sort_keys=True).encode())


def _receipt_entry(base, rel, sha):
    """a .kw_inputs.json entry is the raw sha256 of base/rel when that stage ran.  Some of those files hold the attempt path or a stamp, so the
    sha differs per attempt although the files are keyed equal (normalised); what the reader can act on is whether the receipt still
    matches the file next to it -> "=" when it does (exact for that question), else the sha itself"""
    try:
        h = hashlib.sha256()
        with open(os.path.join(base, rel), "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 20), b""):
                h.update(blk)
        return "=" if h.hexdigest() == sha else sha
    except OSError:
        return sha


def file_digest(path, roots, hc, st=None, raw=False):
    """content digest with root paths written as tokens (salt = the root values); raw: the bytes as they are (salt ''), cacheable across
    attempts -- used for declared input trees outside W, where a root path inside a file is content (a stricter key, never a looser one)"""
    st = st or os.stat(path)
    if not raw:
        v = volatile_digest(path, roots)
        if v is not None:
            return v
    salt = "" if raw else roots.salt
    d = hc.get(st, salt) if hc else None
    if d:
        hc.n_hit += 1
        return d
    with open(path, "rb") as fh:
        data = fh.read()
    d = CAS.sha_bytes(data if raw else roots.norm_b(data))
    if hc:
        hc.put(st, salt, d)
        hc.n_hash += 1
    return d


def names_digest(names, roots=None):
    return CAS.sha_bytes("\n".join(sorted(roots.norm(n) if roots else n for n in names if n != "__pycache__")).encode())


def listing(path, W=None, excl=(), roots=None):
    """sha of the sorted (token-normalized) names; under the work dir the excluded entries (logs, receipts) are not part of a listing"""
    names = sorted(os.listdir(path))
    if W is not None:
        rd = os.path.relpath(path, W)
        rd = "" if rd == "." else rd
        names = [n for n in names if not excluded(os.path.join(rd, n), excl) and not n.startswith(".ota.")]
    return names_digest(names, roots)


def ftype(st):
    return "d" if stat.S_ISDIR(st.st_mode) else "l" if stat.S_ISLNK(st.st_mode) else "f" if stat.S_ISREG(st.st_mode) else "o"


def tree_digest(path, roots, hc, W=None):
    """content digest of a whole tree (names, file contents + exec bits, link texts); under the work dir the excluded entries are left out"""
    h = hashlib.sha256()
    base = os.path.abspath(path)
    for d, dirs, files in os.walk(base):
        rd = os.path.relpath(d, base)
        rd = "" if rd == "." else rd
        if W is not None:
            dirs[:] = [n for n in dirs if not excluded(os.path.join(rd, n), EXCLUDE) and n != "__pycache__"]
        dirs.sort()
        h.update(b"D\0" + roots.norm(rd).encode() + b"\0")
        for n in sorted(files + [x for x in dirs if os.path.islink(os.path.join(d, x))]):
            rel = os.path.join(rd, n)
            if W is not None and (excluded(rel, EXCLUDE) or n.startswith(".ota.")):
                continue
            q = os.path.join(d, n)
            st = os.lstat(q)
            if stat.S_ISLNK(st.st_mode):
                h.update(b"L\0" + roots.norm(rel).encode() + b"\0" + roots.norm(os.readlink(q)).encode() + b"\0")
            elif stat.S_ISREG(st.st_mode):
                h.update(b"F\0" + roots.norm(rel).encode() + b"\0" + file_digest(q, roots, hc, st, raw=W is None).encode()
                         + (b"x" if st.st_mode & 0o111 else b"-") + b"\0")
    return h.hexdigest()


def name_tree_digest(W, roots):
    """the work dir's NAME tree (every kept path, its type and exec bit; no contents): with the contents of the files a stage opened
    (inotify, ReadWatch) this keys a DECLARED stage on what it read in W, so a bookkeeping receipt it never opens does not split the key"""
    return name_tree_of(snapshot(W, EXCLUDE), roots)


def name_tree_of(snap, roots):
    h = hashlib.sha256()
    for rel, m in sorted(snap["files"].items()):
        if not os.path.basename(rel).startswith(".ota."):
            h.update(b"F\0" + roots.norm(rel).encode() + (b"x" if m[3] & 0o111 else b"-") + b"\0")
    for rel, t in sorted(snap["links"].items()):
        h.update(b"L\0" + roots.norm(rel).encode() + b"\0" + roots.norm(t).encode() + b"\0")
    for rel in sorted(snap["dirs"]):
        h.update(b"D\0" + roots.norm(rel).encode() + b"\0")
    return h.hexdigest()


def walk_dirs(top):
    out = []
    for d, dn, _fn in os.walk(top):
        dn[:] = [n for n in dn if n != "__pycache__" and not os.path.islink(os.path.join(d, n))]
        out.append(d)
    return out


class ReadWatch:
    """inotify IN_OPEN on every directory of the work dir that exists before the stage: the files any process opens there (the stage, its
    children, a container with the dir bind-mounted -- inotify is per inode, not per path).  No ptrace, so no per-syscall stop.  A stat()
    is not an event: existence is covered by the name tree, contents by the opened set.  On a queue overflow or a watch failure the
    caller keys the whole work dir by content instead (.complete is False)."""
    IN_OPEN, IN_Q_OVERFLOW, IN_ISDIR = 0x20, 0x4000, 0x40000000

    def __init__(self, dirs):
        """dirs: absolute directories to watch; .opened = absolute files opened, .listed = watched dirs opened (listed)"""
        import ctypes
        import struct
        self._struct = struct
        self.opened, self.listed, self.complete, self.wd = set(), set(), True, {}
        self._libc = ctypes.CDLL(None, use_errno=True)
        self.fd = self._libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
        if self.fd < 0:
            self.complete = False
            return
        for d in dirs:
            w = self._libc.inotify_add_watch(self.fd, d.encode(), self.IN_OPEN)
            if w < 0:
                self.complete = False
                break
            self.wd[w] = d
        self._stop = threading.Event()
        self._t = threading.Thread(target=self._loop, daemon=True)
        self._t.start()

    def _drain(self):
        import select
        while True:
            r, _, _ = select.select([self.fd], [], [], 0.2)
            if not r:
                return False
            try:
                buf = os.read(self.fd, 1 << 16)
            except BlockingIOError:
                return False
            i = 0
            while i + 16 <= len(buf):
                wd, mask, _cookie, ln = self._struct.unpack_from("iIII", buf, i)
                name = buf[i + 16:i + 16 + ln].split(b"\0", 1)[0].decode("utf-8", "surrogateescape")
                i += 16 + ln
                if mask & self.IN_Q_OVERFLOW:
                    self.complete = False
                elif mask & self.IN_OPEN and wd in self.wd:
                    if not name:
                        self.listed.add(self.wd[wd])
                    elif not mask & self.IN_ISDIR:
                        self.opened.add(os.path.join(self.wd[wd], name))

    def _loop(self):
        while not self._stop.is_set():
            self._drain()

    def stop(self):
        if self.fd < 0:
            return
        if self.wd:
            self._stop.set()
            self._t.join()
            self._drain()
        os.close(self.fd)


def fingerprint(path, kind, roots, hc, W=None):
    """kind: F content, D listing, S stat type, L readlink, T whole-tree content, I immutable (named) root -> fingerprint string as of now"""
    try:
        if kind == "I":
            return ("I:" + roots.norm(path)) if os.path.isdir(path) else "M"
        if kind == "N":
            return ("N:" + name_tree_digest(path, roots)) if os.path.isdir(path) else "M"
        if kind == "T":
            if os.path.isdir(path):
                return "T:" + tree_digest(path, roots, hc, W if W and os.path.abspath(path) == os.path.abspath(W) else None)
            kind = "F"
        if kind == "L":
            return "L:" + roots.norm(os.readlink(path))
        st = os.stat(path)
    except FileNotFoundError:
        return "M"
    except NotADirectoryError:
        return "M"
    except OSError as e:
        return f"E:{e.errno}"
    if kind == "F":
        if not stat.S_ISREG(st.st_mode):
            return "S:" + ftype(st)
        return "F:" + file_digest(path, roots, hc, st)
    if kind == "D":
        if not stat.S_ISDIR(st.st_mode):
            return "S:" + ftype(st)
        return "D:" + listing(path, W if W and under(path, W) else None, EXCLUDE, roots)
    if stat.S_ISREG(st.st_mode):                       # B1: stat / access of a file = its content and exec bit
        return "F:" + file_digest(path, roots, hc, st) + (":x" if st.st_mode & 0o111 else "")
    return "S:" + ftype(st)


# ---- work-dir snapshots -------------------------------------------------------------------------------------------------------------------------
def excluded(rel, excl):
    return any(fnmatch.fnmatch(rel, g) for g in excl)


def snapshot(W, excl=EXCLUDE):
    """-> {"files": {rel: (ino, size, mtime_ns, mode)}, "links": {rel: target}, "dirs": {rel: sorted names}}"""
    files, links, dirs = {}, {}, {}
    for dp, dns, fns in os.walk(W):
        rd = os.path.relpath(dp, W)
        rd = "" if rd == "." else rd
        keep_d = []
        for dn in dns:
            rel = os.path.join(rd, dn)
            if excluded(rel, excl) or dn == "__pycache__":    # bytecode caches are derived (and embed the work-dir path): never outputs
                continue
            if os.path.islink(os.path.join(dp, dn)):
                fns.append(dn)
            else:
                keep_d.append(dn)
        dns[:] = keep_d
        names = []
        for fn in fns:
            rel = os.path.join(rd, fn)
            if excluded(rel, excl) or fn.endswith(".pyc"):
                continue
            names.append(fn)
            p = os.path.join(dp, fn)
            st = os.lstat(p)
            if stat.S_ISLNK(st.st_mode):
                links[rel] = os.readlink(p)
            elif stat.S_ISREG(st.st_mode):
                files[rel] = (st.st_ino, st.st_size, st.st_mtime_ns, stat.S_IMODE(st.st_mode))
        dirs[rd] = sorted(names + keep_d)
    return {"files": files, "links": links, "dirs": dirs}


def pre_digests(W, snap, roots, hc):
    return {rel: file_digest(os.path.join(W, rel), roots, hc) for rel in snap["files"]}


# ---- strace parsing -----------------------------------------------------------------------------------------------------------------------------
_CSTR = re.compile(r'"((?:[^"\\]|\\.)*)"(\.\.\.)?')
_DIRFD = re.compile(r'^(AT_FDCWD|-?\d+)<([^>]*)>')
_LINE = re.compile(r"^(\d+)\s+(.*)$")
AT_CALLS = frozenset(("openat", "openat2", "newfstatat", "statx", "faccessat", "faccessat2", "readlinkat", "renameat", "renameat2",
                      "unlinkat", "mkdirat", "linkat", "symlinkat", "execveat"))


def _unescape(s):
    if "\\" not in s:
        return s
    try:
        return s.encode("latin-1", "backslashreplace").decode("unicode_escape").encode("latin-1").decode("utf-8", "replace")
    except (UnicodeDecodeError, UnicodeEncodeError):
        return s


def trace_lines(fh):
    """yield (pid, complete syscall text) with <unfinished ...> / <... resumed> joined"""
    pend = {}
    for raw in fh:
        m = _LINE.match(raw.rstrip("\n"))
        if not m:
            continue
        pid, body = m.group(1), m.group(2)
        if body.endswith("<unfinished ...>"):
            pend[pid] = body[: -len("<unfinished ...>")].rstrip()
            continue
        if body.startswith("<..."):
            head = pend.pop(pid, None)
            i = body.find("resumed>")
            if head is None or i < 0:
                continue
            body = head + body[i + len("resumed>"):]
        yield pid, body


class Trace:
    """the read set, writes and impurities of one traced run"""

    def __init__(self):
        self.reads = {}            # abs path -> kind (F > D > L > S > M)
        self.writes = set()        # abs paths written / created / removed (outside-W check)
        self.impure = []
        self.unresolved = 0
        self.unresolved_samples = []
        self.erofs = []            # writes refused inside the sandbox
        self.cwd = {}              # pid -> cwd (chdir / fork inheritance), for the non-*at calls
        self.resolved = {}         # opened path -> the real path the kernel opened (strace -y), when they differ

    RANK = {"F": 5, "D": 4, "L": 3, "S": 2, "M": 1}

    def miss(self, body):
        self.unresolved += 1
        if len(self.unresolved_samples) < 5:
            self.unresolved_samples.append(body[:200])

    def read(self, p, kind):
        if not p.startswith("/"):
            self.unresolved += 1
            return
        p = os.path.normpath(p)
        old = self.reads.get(p)
        if old is None or self.RANK[kind] > self.RANK[old]:
            self.reads[p] = kind


def _path_arg(args, idx_str=0, at=False, cwd=None):
    """-> (absolute path or None) of the idx-th string argument, resolved against the dirfd annotation for *at calls and against the
    tracked cwd of the process for the others"""
    strs = _CSTR.findall(args)
    if len(strs) <= idx_str:
        return None
    s, trunc = strs[idx_str]
    if trunc:
        return None
    s = _unescape(s)
    if s.startswith("/"):
        return s
    if at:
        # the dirfd that precedes this string
        pre = args[: args.find('"' + strs[idx_str][0] + '"')]
        parts = [x.strip() for x in pre.split(",") if x.strip()]
        m = _DIRFD.match(parts[-1]) if parts else None
        if m and m.group(2).startswith("/"):
            return os.path.join(m.group(2), s) if s else m.group(2)
        return None
    if cwd and s:
        return os.path.join(cwd, s)
    return None


def parse_trace(path, cwd0=None):
    T = Trace()
    with open(path, errors="replace") as fh:
        lines = list(trace_lines(fh))
    parent = {}
    for pid, body in lines:                          # pass 1: who forked whom (a child's lines can precede its parent's resumed clone)
        if body.startswith(("clone(", "clone3(", "fork(", "vfork(")):
            r = body.rpartition(") = ")[2].strip().split()
            if r and r[0].isdigit():
                parent.setdefault(r[0], pid)
    for pid, body in lines:
        if True:
            name, _, rest = body.partition("(")
            args, sep, ret = rest.rpartition(") = ")
            if not sep:
                continue
            ret = ret.strip()
            if pid not in T.cwd:                     # first line of a process: the cwd of its parent at that point
                T.cwd[pid] = T.cwd.get(parent.get(pid), cwd0)
            cwd = T.cwd[pid]
            if name in ("clone", "clone3", "fork", "vfork"):
                child = ret.split()[0] if ret and ret.split()[0].isdigit() else None
                if child and child not in T.cwd:
                    T.cwd[child] = cwd
                continue
            if name == "chdir":
                if ret.startswith("0"):
                    p = _path_arg(args, 0, cwd=cwd)
                    if p:
                        T.cwd[pid] = os.path.normpath(p)
                continue
            if name == "fchdir":
                m = _DIRFD.match(args.strip())
                if ret.startswith("0") and m and m.group(2).startswith("/"):
                    T.cwd[pid] = m.group(2)
                continue
            ok = not ret.startswith("-1") and not ret.startswith("?")
            err = ret.split()[1] if ret.startswith("-1") and len(ret.split()) > 1 else ""
            at = name in AT_CALLS
            if name in ("open", "openat", "openat2", "creat"):
                p = _path_arg(args, 0, at=name != "open" and name != "creat", cwd=cwd)
                flags = args.rsplit('"', 1)[-1]
                wr = name == "creat" or any(f in flags for f in ("O_WRONLY", "O_RDWR", "O_CREAT", "O_TRUNC"))
                if p is None:
                    if not ok:
                        continue
                    m = re.search(r"<([^>]*)>", ret)
                    p = m.group(1) if m else None
                    if p is None:
                        T.miss(body)
                        continue
                if wr:
                    T.writes.add(os.path.normpath(p))
                    if err in ("EROFS", "EACCES", "EPERM"):
                        T.erofs.append(os.path.normpath(p))
                    if ok and "O_RDWR" in flags:
                        T.read(p, "F")
                    continue
                if not ok:
                    if err in ("ENOENT", "ENOTDIR"):
                        T.read(p, "M")
                    continue
                kind = "S" if ("O_DIRECTORY" in flags or "O_PATH" in flags) else "F"
                T.read(p, kind)
                m = re.search(r"^\d+<([^>]*)>", ret)
                if m and m.group(1).startswith("/") and os.path.normpath(m.group(1)) != os.path.normpath(p):
                    T.read(m.group(1), kind)
                    T.resolved[os.path.normpath(p)] = os.path.normpath(m.group(1))
            elif name in ("stat", "lstat", "newfstatat", "statx", "access", "faccessat", "faccessat2"):
                p = _path_arg(args, 0, at=at, cwd=cwd)
                if p is None:
                    if '""' not in args:         # fstat-by-fd (empty path) is not a probe
                        T.miss(body)
                    continue
                if ok:
                    T.read(p, "S")
                elif err in ("ENOENT", "ENOTDIR"):
                    T.read(p, "M")
            elif name in ("readlink", "readlinkat"):
                p = _path_arg(args, 0, at=at, cwd=cwd)
                if p is None:
                    T.miss(body)
                elif ok:
                    T.read(p, "L")
                elif err in ("ENOENT", "ENOTDIR"):
                    T.read(p, "M")
                else:
                    T.read(p, "S")
            elif name == "getdents64":
                m = _DIRFD.match(args.strip())
                if m and m.group(2).startswith("/"):
                    T.read(m.group(2), "D")
            elif name in ("execve", "execveat"):
                p = _path_arg(args, 0, at=name == "execveat", cwd=cwd)
                if p is None:
                    continue
                if ok:
                    T.read(p, "F")
                    if os.path.basename(p) in NET_TOOLS:
                        T.impure.append(f"exec {os.path.basename(p)}")
                elif err in ("ENOENT", "ENOTDIR"):
                    T.read(p, "M")
            elif name in ("rename", "renameat", "renameat2", "link", "linkat", "symlink", "symlinkat"):
                n = len(_CSTR.findall(args))
                for i in range(n):
                    if name.startswith("symlink") and i == 0:
                        continue                           # a symlink's first argument is its target text
                    p = _path_arg(args, i, at=at, cwd=cwd)
                    if p:
                        T.writes.add(os.path.normpath(p))
                        if err in ("EROFS", "EACCES", "EPERM"):
                            T.erofs.append(os.path.normpath(p))
            elif name in ("unlink", "unlinkat", "mkdir", "mkdirat", "rmdir", "truncate"):
                p = _path_arg(args, 0, at=at, cwd=cwd)
                if p:
                    T.writes.add(os.path.normpath(p))
                    if err in ("EROFS", "EACCES", "EPERM"):
                        T.erofs.append(os.path.normpath(p))
            elif name == "connect":
                if "AF_INET" in args:
                    T.impure.append("network connect")
                elif "docker.sock" in args or "containerd" in args or "/systemd/" in args or "/bus" in args:
                    T.impure.append("daemon socket " + (re.search(r'"([^"]+)"', args) or re.search(r"(.*)", args)).group(1)[:80])
    return T


def ignored(p, private=()):
    if p.startswith(SYSTEM_PREFIX) or p.startswith(USER_SYSTEM) or p.startswith(tuple(private)) or p in ("/", "/srv", "/home", HOME, "/tmp"):
        return True
    return any(fnmatch.fnmatch(p, g) for g in IGNORE_GLOBS)


def under(p, root):
    return p == root or p.startswith(root.rstrip("/") + "/")


# ---- sandbox ------------------------------------------------------------------------------------------------------------------------------------
def bwrap_argv(W, tmpdir, cwd):
    b = shutil.which("bwrap")
    if not b:
        return None
    a = [b, "--unshare-user", "--die-with-parent", "--ro-bind", "/", "/", "--dev-bind", "/dev", "/dev",
         "--bind", tmpdir, tmpdir, "--bind", W, W]
    for d in ("/tmp", "/var/tmp", HOME + "/.cache", "/dev/shm") + MEMO_DIRS:   # writable, but a write there is still checked by the trace
        if os.path.isdir(d) and os.access(d, os.W_OK):
            a += ["--bind", d, d]
    return a + ["--chdir", cwd, "--"]


def changed_files(W, pre):
    """True when the stage wrote or changed any file under W (a verdict-coded exit with no output is a setup failure)"""
    post = snapshot(W, EXCLUDE)
    return any(pre["files"].get(r) != m for r, m in post["files"].items())


SYSTEM_RO = ("/usr", "/bin", "/sbin", "/lib", "/lib32", "/lib64", "/libx32", "/etc", "/opt", "/sys", "/snap", "/var/lib", "/proc", "/dev",
             "/var/tmp")                                   # /tmp inside is a private tmpfs, not the host /tmp


def undeclared_links(W, pre, visible):
    """DECLARED: symlinks the stage made in W whose target exists on the host but was not visible inside the sandbox.  A tolerant
    reader that globbed or linked an undeclared tree (a glob left as a literal '*', a link to a file it could not see) exits 0 with
    wrong bytes; such a link is the trace it leaves.  -> list of (rel, target)"""
    vis = tuple(os.path.abspath(v).rstrip("/") for v in visible) + SYSTEM_RO + (HOME + "/.local", HOME + "/.cache")
    out = []
    for d, dn, fn in os.walk(W):
        for n in dn + fn:
            p = os.path.join(d, n)
            if not os.path.islink(p):
                continue
            rel = os.path.relpath(p, W)
            t = os.readlink(p)
            if pre["links"].get(rel) == t:
                continue
            ta = os.path.normpath(t if t.startswith("/") else os.path.join(d, t))
            if under(ta, W) or any(under(ta, v) for v in vis):
                continue
            q = ta                                    # the target, or (a literal glob) its nearest existing parent dir
            while "*" in os.path.basename(q) or "?" in os.path.basename(q):
                q = os.path.dirname(q)
            if os.path.lexists(q) and q not in ("/", ""):
                out.append((rel, ta))
    return out


# Learned inputs.  A declared stage that fails because a path it was handed indirectly (named inside a sealed file, e.g. a signed kit dir in a
# views provenance.json) is not visible re-runs plain, uncached; the missing path is recorded per action (stage + key without the learned
# set) and declared on the next run, so the action converges to its real input set.  The learned set is part of the key.
_MISSING = (re.compile(rb"No such file or directory: '(/[^']+)'"), re.compile(rb"(?m)(?:^|\s|: )(/[^\s:'\"]+): No such file or directory"),
            re.compile(rb"cannot (?:access|open|stat) '(/[^']+)'"))


def learned_path(store, stage, pk0):
    return os.path.join(str(store), "learned", f"{stage}-{pk0[:32]}.json")


def read_learned(f):
    try:
        with open(f) as fh:
            v = json.load(fh)
        return [x for x in v if isinstance(x, str) and x.startswith("/")] if isinstance(v, list) else []
    except (OSError, ValueError):
        return []


_PATH_RX = re.compile(rb"/[A-Za-z0-9._+@=,-]+(?:/[A-Za-z0-9._+@=,-]+)+")
_REF_SUFFIX = (".json", ".jsonl", ".txt", ".tcl", ".sdc", ".f", ".yaml", ".yml", ".cfg", ".tsv", ".csv", ".sh", ".mk", ".list")


def _ref_texts(W, cap=1 << 20, budget=256 << 20):
    """-> {path: bytes} of W's small text files (the files a stage takes indirect paths from)"""
    out, used = {}, 0
    for dp, dns, fns in os.walk(W):
        dns[:] = [d for d in dns if d not in (".git", "__pycache__", ".cow-work")]
        for fn in fns:
            if not fn.endswith(_REF_SUFFIX):
                continue
            q = os.path.join(dp, fn)
            try:
                if os.path.islink(q) or os.path.getsize(q) > cap:
                    continue
                with open(q, "rb") as fh:
                    out[q] = fh.read()
            except OSError:
                continue
            used += len(out[q])
            if used > budget:
                return out
    return out


def _small_texts(d, cap=1 << 20):
    """-> {path: bytes} of the small text files directly in dir d"""
    out = {}
    try:
        names = os.listdir(d)
    except OSError:
        return out
    for fn in names:
        q = os.path.join(d, fn)
        if not fn.endswith(_REF_SUFFIX):
            continue
        try:
            if os.path.isfile(q) and os.path.getsize(q) <= cap:
                with open(q, "rb") as fh:
                    out[q] = fh.read()
        except OSError:
            continue
    return out


def learn_by_reference(missing, vis, W):
    """Input discovery by reference.  A path missing inside the sandbox was named by a file (a landing view's provenance.json in
    the sealed snap names its signed kit dir); the files of the same name beside it name their own roots.  The naming file is
    looked for in W's small text files, then in the dirs W's files name whose basename is a component of the missing path (one
    hop: W/rtl/kit_rtl.json names views_n4/<kit>/, whose provenance.json names the kit).  -> each existing, not yet visible dir
    (a named file: its dir) that the naming file and its same-named siblings (<parent>/*/<name>) name."""
    if not W or not os.path.isdir(W) or not missing:
        return []
    texts = _ref_texts(W)
    namers = set()
    for p in missing:
        comps = {c for c in p.split("/") if len(c) >= 6}
        hop = {}
        for t in texts.values():
            for m in _PATH_RX.findall(t):
                c = os.path.normpath(m.decode("utf-8", "replace"))
                if os.path.basename(c) in comps and c.count("/") >= 4 and c not in hop and os.path.isdir(c):
                    hop[c] = None
        pool = dict(texts)
        for d in list(hop)[:64]:
            pool.update(_small_texts(d))
        a = p
        while a.count("/") >= 4:
            hit = [q for q, t in pool.items() if a.encode() in t]
            if hit:
                namers.update(hit)
                break
            a = os.path.dirname(a)
    files = set(namers)
    for q in namers:                                  # the same-named files beside it (views_n4/*/provenance.json)
        par, fn = os.path.dirname(os.path.dirname(q)), os.path.basename(q)
        try:
            for sib in os.listdir(par)[:4096]:
                f2 = os.path.join(par, sib, fn)
                if os.path.isfile(f2) and os.path.getsize(f2) <= 1 << 20:
                    files.add(f2)
        except OSError:
            pass
    got = []
    for q in sorted(files):
        try:
            with open(q, "rb") as fh:
                t = fh.read()
        except OSError:
            continue
        for m in _PATH_RX.findall(t):
            c = os.path.normpath(m.decode("utf-8", "replace"))
            if not os.path.exists(c) or any(under(c, v) for v in vis):
                continue
            d = c if os.path.isdir(c) else os.path.dirname(c)
            if d.count("/") >= 4 and d not in got:
                got.append(d)
    return got


def learn_missing(text, visible, f, W=None):
    """-> the input dirs newly learned from a failed declared run's output (paths reported missing that exist on the host, and with
    W the roots the same-named W files name, see learn_by_reference, so a stage handed N kit dirs converges in one run, not N)"""
    vis = tuple(os.path.abspath(v).rstrip("/") for v in visible)
    got, missing = [], []
    for rx in _MISSING:
        for m in rx.findall(text or b""):
            p = os.path.normpath(m.decode("utf-8", "replace"))
            if not os.path.exists(p) or any(under(p, v) for v in vis):
                continue
            missing.append(p)
            d = p if os.path.isdir(p) else os.path.dirname(p)
            if d.count("/") >= 4 and d not in got:
                got.append(d)
    for d in learn_by_reference(missing, vis, W):
        if d not in got:
            got.append(d)
    got = [d for d in got if not any(d != e and under(d, e) for e in got)]   # a learned root covers the dirs under it
    if not got:
        return []
    old = read_learned(f)
    new = [d for d in got if d not in old]
    if new:
        os.makedirs(os.path.dirname(f), exist_ok=True)
        tmp = f"{f}.{os.getpid()}.tmp"
        with open(tmp, "w") as fh:
            json.dump(sorted(set(old + new)), fh)
        os.replace(tmp, f)
    return new


def docker_image_id(name):
    try:
        r = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", name], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def declared_argv(W, tmpdir, cwd, inputs, sealed, docker=False):
    """DECLARED mode (Bazel-style): an empty root with the system read-only, the declared inputs read-only, W and the private tmp writable,
    no network.  A read of anything else fails inside the stage instead of going unkeyed."""
    b = shutil.which("bwrap")
    if not b:
        return None
    a = [b, "--unshare-user", "--unshare-net", "--die-with-parent", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp"]
    for d in ("/usr", "/bin", "/sbin", "/lib", "/lib32", "/lib64", "/libx32", "/etc", "/opt", "/sys", "/snap", "/var/lib", HOME + "/.local"):
        a += ["--ro-bind-try", d, d]
    for d in ("/var/tmp", HOME + "/.cache") + MEMO_DIRS:
        if os.path.isdir(d):
            a += ["--bind", d, d]
    for d in list(inputs) + list(sealed):
        a += ["--ro-bind-try", d, d]                  # a missing input is keyed as missing ("M") and stays missing inside
    if docker:
        for sk in ("/run/docker.sock", "/var/run/docker.sock"):
            if os.path.exists(sk):
                a += ["--bind", sk, sk]
    a += ["--bind", tmpdir, tmpdir, "--bind", W, W, "--chdir", cwd, "--"]
    return a


def sandbox_works(W, tmpdir):
    a = bwrap_argv(W, tmpdir, "/")
    if not a:
        return False
    try:
        return subprocess.run(a + ["true"], capture_output=True, timeout=60).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _pump(src, sinks):
    for chunk in iter(lambda: src.read1(65536) if hasattr(src, "read1") else src.read(65536), b""):
        for s in sinks:
            if hasattr(s, "buffer"):
                s.buffer.write(chunk)
                s.flush()
            else:
                s.write(chunk)


def run_traced(cmd, cwd, W, tmpdir, sandbox, environ, declared=None):
    """-> (rc, stdout bytes, stderr bytes, trace path); declared: the DECLARED-mode bwrap prefix (no tracer)"""
    tr = os.path.join(tmpdir, "trace.txt")
    if declared is not None:
        argv = list(declared) + cmd
        open(tr, "w").close()
    else:
        st = shutil.which("strace")
        if not st:
            raise RuntimeError("strace is required to record an action")
        argv = [st, "-f", "-qq", "-y", "-s", "16384", "--seccomp-bpf", "-e", "trace=" + TRACE_SYSCALLS, "-o", tr, "--"] + cmd
        if sandbox:
            argv = bwrap_argv(W, tmpdir, cwd) + argv
    out, err = bytearray(), bytearray()

    class Buf:
        def __init__(self, b):
            self.b = b

        def write(self, c):
            self.b.extend(c)
    environ = dict(environ, TMPDIR=tmpdir)            # temp files go to the private tmp (TMPDIR is not part of the key)
    p = subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=environ)
    t1 = threading.Thread(target=_pump, args=(p.stdout, [sys.stdout, Buf(out)]))
    t2 = threading.Thread(target=_pump, args=(p.stderr, [sys.stderr, Buf(err)]))
    t1.start()
    t2.start()
    rc = p.wait()
    t1.join()
    t2.join()
    return rc, bytes(out), bytes(err), tr


# ---- recording ----------------------------------------------------------------------------------------------------------------------------------
SEALED = []                                      # --sealed ROOT: (root, realpath) of sealed source trees accepted for this run


def sealed_ok(root):
    """a sealed source tree: its manifest digest names every file and its content (.src-manifest.sha256, made by the seal), and the tree
    is read-only (root and top directories without owner write).  Reads under it are keyed by that digest alone, not file by file
    (a whole-tree verify stats 330k files).  -> the manifest digest path, or None (the root is then traced like any other path)."""
    m = os.path.join(root, ".src-manifest.sha256")
    try:
        if not os.path.isfile(m) or not os.path.isfile(os.path.join(root, ".src-manifest.json")):
            return None
        for d in [root] + [os.path.join(root, n) for n in os.listdir(root)]:
            if os.path.isdir(d) and not os.path.islink(d) and os.stat(d).st_mode & 0o200:
                return None
    except OSError:
        return None
    return m


_REF_PATH = re.compile(r"(?<![\w.~-])/[\w.@+=-]+(?:/[\w.@+=-]+)+")


def ref_trees(f):
    """-> the snap roots named by the absolute paths in file f: for each path, the nearest ancestor holding .src-manifest.sha256"""
    try:
        with open(f, encoding="utf-8", errors="replace") as fh:
            text = fh.read(64 << 20)
    except OSError:
        return []
    out = set()
    for m in set(_REF_PATH.findall(text)):
        d = os.path.normpath(m)
        while d not in ("/", "") and d.count("/") >= 3:
            if os.path.isfile(os.path.join(d, ".src-manifest.sha256")):
                out.add(d)
                break
            d = os.path.dirname(d)
    return sorted(out)


def ref_files(f):
    """-> the existing regular files named by an absolute path in file f.  A stage may compare such a file tolerantly (kit_rtl
    records same_bytes null for an absent recorded source), so under DECLARED it must be mounted and keyed, not discovered."""
    try:
        with open(f, encoding="utf-8", errors="replace") as fh:
            text = fh.read(64 << 20)
    except OSError:
        return []
    return sorted({p for p in map(os.path.normpath, set(_REF_PATH.findall(text))) if os.path.isfile(p)})


def _sealed_root(p):
    for r, rr in SEALED:
        if under(p, r) or under(p, rr):
            return r
    return None


def _link_prefix(rel, links):
    """the longest pre-state symlink that is rel or a parent of rel"""
    parts = rel.split("/")
    for i in range(len(parts), 0, -1):
        q = "/".join(parts[:i])
        if q in links:
            return q
    return None


def build_entry(pk, desc, W, pre, pre_dig, post, T, roots, hc, store, stdout, stderr, rc, wall, private=(), t_start=None):
    """-> (entry, why_impure list).  private: the action's own tmp prefixes (its reads are self-made, its writes are free)"""
    why = list(T.impure)
    Wr = os.path.realpath(W)
    private = tuple(x.rstrip("/") + "/" for x in private)
    outside = sorted(p for p in T.writes if not (under(p, W) or under(p, Wr)) and not p.startswith(WRITE_OK_PREFIX + private)
                     and not any(fnmatch.fnmatch(p, g) for g in IGNORE_GLOBS))
    if outside:
        why.append("writes outside W: " + ", ".join(outside[:5]) + (f" (+{len(outside) - 5})" if len(outside) > 5 else ""))
    if T.unresolved:
        why.append(f"{T.unresolved} path(s) the trace could not resolve, e.g. " + " | ".join(T.unresolved_samples[:3]))
    reads = {}
    for r, _rr in SEALED:                             # the seal digest stands for every read under the sealed tree
        m = os.path.join(r, ".src-manifest.sha256")
        reads[roots.norm(m)] = fingerprint(m, "F", roots, hc)
    for p, kind in sorted(T.reads.items()):
        if ignored(p, private) or _sealed_root(p):
            continue
        rel = None
        for base in (W, Wr):
            if under(p, base):
                rel = os.path.relpath(p, base)
                rel = "" if rel == "." else rel
        if rel is not None:
            if excluded(rel, EXCLUDE):
                continue
            lp = _link_prefix(rel, pre["links"]) if rel else None
            if lp is not None:                        # read through a W symlink: the link text is keyed here, its target by its real path
                reads[tok("W") + "/" + roots.norm(lp)] = "L:" + roots.norm(pre["links"][lp])
                rp = T.resolved.get(p) or os.path.realpath(p)
                if not (under(rp, W) or under(rp, Wr)) and not ignored(rp, private):
                    reads[roots.norm(rp)] = fingerprint(rp, kind, roots, hc)
                continue
            np = tok("W") + ("/" + roots.norm(rel) if rel else "")
            # the W state BEFORE the stage
            if rel in pre["files"]:
                reads[np] = "F:" + pre_dig[rel]          # B1: any read of a W file, a stat included, is keyed on its content
            elif rel in pre["dirs"]:
                reads[np] = ("D:" + names_digest(pre["dirs"][rel], roots)) if kind == "D" else "S:d"
            else:
                reads[np] = "M"
            continue
        np = roots.norm(p)
        reads[np] = fingerprint(p, kind, roots, hc)
        if t_start is not None and reads[np][0] == "F":   # B3 (files; a dir listing is compared as it is after the stage): an input that changed while the stage ran is not what the stage read
            try:
                st = os.stat(p)
                if max(st.st_mtime_ns, st.st_ctime_ns) >= int((t_start - 0.02) * 1e9):
                    why.append(f"input changed during the stage: {p}")
            except OSError:
                pass
    # B5: every W path the stage wrote, renamed, linked or removed is keyed on its state before the stage (append, mv, rm of a stale file)
    for p in sorted(T.writes):
        for base in (W, Wr):
            if under(p, base) and p != base:
                rel = os.path.relpath(p, base)
                if excluded(rel, EXCLUDE) or any(fnmatch.fnmatch(p, g) for g in IGNORE_GLOBS) or _link_prefix(rel, pre["links"]) is not None:
                    break
                np = tok("W") + "/" + roots.norm(rel)
                if np not in reads:
                    reads[np] = ("F:" + pre_dig[rel]) if rel in pre["files"] else ("D:" + names_digest(pre["dirs"][rel], roots)) \
                        if rel in pre["dirs"] else "M"
                break
    # outputs: the W delta
    files, links, dirs, reloc, pinned, hardlinks = {}, {}, [], [], {}, {}
    for rel, meta in sorted(post["files"].items()):
        old = pre["files"].get(rel)
        if old and old[:3] == meta[:3] and old[3] == meta[3]:
            continue
        p = os.path.join(W, rel)
        with open(p, "rb") as fh:
            data = fh.read()
        if is_text(data):
            nd = roots.norm_b(data)
            if nd != data:
                reloc.append(roots.norm(rel))
                if any(tok(n).encode() in data for n in roots.paths):   # only a RELOCATED file is token-expanded on restore: a file that
                    why.append(f"output {rel} already contains a root token")  # holds token text but no root path is stored raw (ot_action.py)
        else:
            nd = data
            for n in roots.tokens_in(data):
                pinned[n] = roots.paths[n]
        files[roots.norm(rel)] = [OS.put_bytes(store, nd), len(nd), bool(meta[3] & 0o111)]
        if LINK_ROOTS and nd == data and not meta[3] & 0o222:   # a read-only copy of a read-only file under an immutable root (a launch
            src = link_source(p, rel, files[roots.norm(rel)][0], hc)   # tree composed from rt/<sha>): restored as a hardlink of it
            if src:
                hardlinks[roots.norm(rel)] = roots.norm(src)
        if old:                                           # rewritten in place: keyed on its content before the stage
            reads.setdefault(tok("W") + "/" + roots.norm(rel), "F:" + pre_dig[rel])
    for rel, t in sorted(post["links"].items()):
        if pre["links"].get(rel) != t:
            links[roots.norm(rel)] = roots.norm(t)
    deleted = sorted(roots.norm(x) for x in (set(pre["files"]) - set(post["files"]) | set(pre["links"]) - set(post["links"])
                                             | {d for d in pre["dirs"] if d and d not in post["dirs"]}))
    listings = {}
    for d, names in sorted(post["dirs"].items()):
        if pre["dirs"].get(d) != names:
            listings[roots.norm(d)] = sorted(roots.norm(n) for n in names)
            if d not in pre["dirs"]:
                dirs.append(roots.norm(d))
    tree = {"schema": OS.TREE_SCHEMA, "files": files, "links": links, "dirs": sorted(dirs)}
    tree_sha = OS.put_bytes(store, json.dumps(tree, sort_keys=True, separators=(",", ":")).encode())
    std = {"stdout": roots.norm_b(stdout).decode("utf-8", "replace"), "stderr": roots.norm_b(stderr).decode("utf-8", "replace")}
    std_sha = OS.put_bytes(store, CAS.canon(std))
    modes = {roots.norm(rel): meta[3] for rel, meta in post["files"].items() if roots.norm(rel) in files}
    entry = {"pk": pk, "stage": desc["stage"], "desc": desc, "reads": reads, "outputs": tree_sha, "modes": modes, "reloc": reloc, "hardlinks": hardlinks,
             "pinned_roots": pinned, "deleted": deleted, "listings": listings, "stdout": std_sha, "rc": rc, "wall_s": round(wall, 1),
             "host": os.uname().nodename, "recorded_at": time.time(), "n_outputs": len(files), "out_bytes": sum(v[1] for v in files.values())}
    return entry, why


# ---- lookup / materialise -----------------------------------------------------------------------------------------------------------------------
INPUT_OBJ_MAX = 512 << 20                         # a declared input file above this is not copied into the store (it must exist on the host)


def input_closure(reads, W, roots, store):
    """TOOL-CAS acceptance 4: the bytes of every declared input FILE the action read (outside W) go into the content store, and the names of
    every input DIR it listed are kept, so a host that lacks those paths can verify the entry against fetched copies (fetch_inputs).
    -> {"input_objects": {normalised path: sha256}, "input_listings": {normalised dir: [names]}}"""
    objs, lists = {}, {}
    for np, want in reads.items():
        if np.startswith(tok("W")) or np.startswith("docker-image:"):
            continue
        p = roots.path_of(np)
        try:
            if want.startswith("F:") and os.path.isfile(p) and os.path.getsize(p) <= INPUT_OBJ_MAX:
                objs[np] = OS.put_file(store, p)
            elif want.startswith("D:") and os.path.isdir(p):
                lists[np] = sorted(os.listdir(p))
        except (OSError, OS.StoreError):
            continue
    return {"input_objects": objs, "input_listings": lists}


def check_entry(e, roots, hc, W, fetch=None):
    """-> None (hit) or the first differing read 'path: was X, now Y'.  fetch(sha) -> local object path or None: a read whose path is absent
    on this host is checked against the entry's stored copy of it (acceptance 4: a host without the tree fetches its inputs)"""
    objs, lists = (e.get("input_objects") or {}), (e.get("input_listings") or {})
    for n, v in (e.get("pinned_roots") or {}).items():
        if roots.paths.get(n) != v:
            return f"binary output pinned to {n}={v}, now {roots.paths.get(n)}"
    reads = e.get("reads") or {}
    # W reads first (cheap, most likely to differ), then the rest
    order = sorted(reads, key=lambda k: (not k.startswith(tok("W")), k))
    for np in order:
        want = reads[np]
        if np.startswith("docker-image:"):
            got = "IMG:" + (docker_image_id(np[len("docker-image:"):]) or "M")
            if got != want or want == "IMG:M":
                return f"{np}: was {want[:24]}, now {got[:24]}"
            continue
        p = roots.path_of(np)
        kind = want[0] if want[0] in "FDLSTIN" else ("S" if want == "M" else "S")
        if kind == "F" and want.endswith(":x"):          # recorded by a stat / access of an executable file: only the stat form carries
            kind = "S"                                   # the exec bit, so the content form could never match it (a permanent miss)
        if want == "M":
            got = "M" if not os.path.lexists(p) else "exists"
        elif want.startswith("E:"):
            continue
        elif fetch is not None and not os.path.lexists(p) and not np.startswith(tok("W")):
            got = fetched_fingerprint(np, want, kind, objs, lists, roots, hc, fetch)
        else:
            got = fingerprint(p, kind, roots, hc, W)
        if got != want:
            return f"{np}: was {want[:20]}, now {got[:20]}"
    return None


def fetched_fingerprint(np, want, kind, objs, lists, roots, hc, fetch):
    if np in objs:
        q = fetch(objs[np])
        return fingerprint(q, kind, roots, hc) if q else "M"
    if want.startswith("D:") and np in lists:
        return "D:" + names_digest(lists[np], roots)
    if want == "S:d" and any(k.startswith(np + "/") for k in list(objs) + list(lists)):
        return want                                    # a directory: its fetched files are under it
    return "M"


LINK_ROOTS = []      # immutable roots (--immutable): an output that is a hardlink of a file under one is recorded as such (COORD item 3)


def link_source(p, rel, sha, hc):
    """-> a read-only file under an immutable root with the same bytes as output p (sha, raw), matched on a trailing part of rel, or None.
    Read-only on both sides, so a later in-place write fails instead of reaching the root (same device: a hardlink cannot cross one)."""
    try:
        st = os.stat(p)
    except OSError:
        return None
    parts = rel.split("/")
    for R in LINK_ROOTS:
        for i in range(len(parts)):
            c = os.path.join(R, *parts[i:])
            try:
                cs = os.stat(c)
            except OSError:
                continue
            if cs.st_dev == st.st_dev and cs.st_size == st.st_size and stat.S_ISREG(cs.st_mode) and not cs.st_mode & 0o222 \
                    and file_digest(c, None, hc, cs, raw=True) == sha:
                return c
    return None


def materialise(e, W, roots, store, read_obj, hc=None):
    tree = json.loads(read_obj(e["outputs"]))
    std = json.loads(read_obj(e["stdout"]))
    D = roots.denorm
    for rel in list(tree.get("files") or {}) + list(tree.get("links") or {}) + list(e.get("deleted") or []) + list(tree.get("dirs") or []):
        q = os.path.normpath(os.path.join(W, D(rel)))
        if not under(q, W) or q == W:
            raise CAS.CasError(f"entry path {rel!r} leaves the work dir")
    hl = e.get("hardlinks") or {}
    linked = {}
    for rel, src in hl.items():                       # link only when the source still holds the recorded bytes (rt moved = other bytes)
        sp_ = roots.denorm(src)
        try:
            if rel in tree["files"] and os.path.isfile(sp_) and file_digest(sp_, roots, hc, raw=True) == tree["files"][rel][0]:
                linked[rel] = sp_
        except OSError:
            pass
    blobs = {sha: read_obj(sha) for r_, (sha, _size, _exe) in tree["files"].items() if r_ not in linked}
    for rel in e.get("deleted") or []:
        p = os.path.join(W, D(rel))
        if os.path.islink(p) or os.path.isfile(p):
            os.unlink(p)
        elif os.path.isdir(p):
            shutil.rmtree(p)
    for d in sorted(set(tree.get("dirs") or []) | set(e.get("listings") or {})):
        p = os.path.join(W, D(d))
        if os.path.lexists(p) and not os.path.isdir(p):
            os.unlink(p)
        os.makedirs(p, exist_ok=True)
    reloc = set(e.get("reloc") or [])
    modes = e.get("modes") or {}
    for rel, (sha, _size, exe) in sorted(tree["files"].items()):
        if rel in linked:
            p = os.path.join(W, D(rel))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if os.path.isdir(p) and not os.path.islink(p):
                shutil.rmtree(p)
            tmp = os.path.join(os.path.dirname(p), ".ota.ln." + os.path.basename(p))
            if os.path.lexists(tmp):
                os.unlink(tmp)
            os.link(linked[rel], tmp)
            os.replace(tmp, p)
            continue
        data = blobs[sha]
        if rel in reloc:
            data = roots.denorm_b(data)
        p = os.path.join(W, D(rel))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.isdir(p) and not os.path.islink(p):
            shutil.rmtree(p)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".ota.")
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, int(modes.get(rel, 0o755 if exe else 0o644)))
        os.replace(tmp, p)
    for rel, t in sorted((tree.get("links") or {}).items()):
        p = os.path.join(W, D(rel))
        if os.path.lexists(p):
            if os.path.isdir(p) and not os.path.islink(p):
                shutil.rmtree(p)
            else:
                os.unlink(p)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        os.symlink(roots.denorm(t), p)
    return std


def receipt(W, stage, rec):
    d = os.path.join(W, ".ot-action")
    try:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, stage + ".json"), "w") as fh:
            json.dump(rec, fh, indent=1, sort_keys=True)
    except OSError:
        pass


# ---- main ---------------------------------------------------------------------------------------------------------------------------------------
def parse_kv(items, what):
    out = []
    for x in items or []:
        if "=" not in x:
            raise SystemExit(f"ot_action: {what} {x!r} is not NAME=VALUE")
        k, v = x.split("=", 1)
        if not re.fullmatch(r"[A-Z][A-Z0-9_]*", k) or k == "W" and what == "--root":
            raise SystemExit(f"ot_action: bad {what} name {k!r}")
        out.append((k, v))
    return out


def object_fetcher(store, host=None):
    """-> fetch(sha): the local path of object sha, copied from host's store first when it is not here (None when unavailable)"""
    def fetch(sha):
        try:
            if not OS.have(store, sha) and host:
                CAS.fetch_many(store, [sha], host)
            return OS.obj_path(store, sha) if OS.have(store, sha) else None
        except (CAS.CasError, OS.StoreError, OSError, subprocess.SubprocessError):
            return None
    return fetch


# FLOW-RESUME 12-06 (OWNER "cached failure replays"; LEAF-REG RA200 / RB100 gate attempt 2 replayed attempt 1's ModuleNotFoundError from the cache after
# the tool copy was repaired): a non-zero exit whose output carries a TOOL failure is not a verdict.  It is never stored, and a stored entry that
# carries one (written before this rule) is never replayed: the stage runs.  OT_ACTION_CACHE_TOOLFAIL=1 stores them as before.  = tools/autopilot/flow_fail.py classes missing-module / flow-script /
# tool-crash / read-only / disk-full (this file is copied to hosts alone, so the signatures are repeated here; test_ot_action_toolfail keeps them equal).
TOOL_FAIL_RE = re.compile(rb"Traceback \(most recent call last\)|ModuleNotFoundError|ImportError: |No module named |FileNotFoundError|"
                          rb"No such file or directory|command not found|Segmentation fault|Signal (?:6|11) received|core dumped|"
                          rb"Read-only file system|No space left on device|bwrap: |Permission denied|can't read \"|invalid command name \"")


def tool_failure(*blobs):
    """the first tool-failure line of a stage's stdout / stderr (bytes or str), or '' when it carries none"""
    for b in blobs:
        b = b.encode("utf-8", "replace") if isinstance(b, str) else (b or b"")
        m = TOOL_FAIL_RE.search(b)
        if m:
            a_ = b.rfind(b"\n", 0, m.start()) + 1
            z_ = b.find(b"\n", m.start())
            return b[a_:z_ if z_ >= 0 else len(b)].decode("utf-8", "replace").strip()[:240]
    return ""


def entry_tool_failure(e, read_obj):
    """'' or the tool-failure line a stored non-zero entry carries (its recorded stdout / stderr)"""
    if not int(e.get("rc") or 0):
        return ""
    try:
        std = json.loads(read_obj(e["stdout"]))
    except Exception:                                   # noqa: BLE001 - unreadable record: materialise reports it
        return ""
    return tool_failure(std.get("stdout") or "", std.get("stderr") or "")


def lookup(store, pk, roots, hc, W, peers=False, log=print, fetch_inputs=False):
    """-> (entry, read_obj, why_miss)"""
    entries = CAS.ac_entries(store, pk)
    why = "no entry for this action key" if not entries else ""
    for e in entries:
        r = check_entry(e, roots, hc, W, object_fetcher(store) if fetch_inputs else None)
        if r is None:
            tf = entry_tool_failure(e, lambda s: CAS.read_object(store, s))
            if tf:
                log(f"OT-ACTION TOOLFAIL-ENTRY {e.get('eid', '')[:12]} rc {e.get('rc')}: the cached result was a tool failure, not a verdict ({tf}); not replayed")
                why = why or "cached result was a tool failure (invalidated): " + tf
                continue
            return e, (lambda s: CAS.read_object(store, s)), ""
        why = why or r
    if peers:
        for host, e in CAS.peer_entries(pk, store):
            r = check_entry(e, roots, hc, W, object_fetcher(store, host) if fetch_inputs else None)
            if r is None:
                try:
                    tree_sha = e["outputs"]
                    CAS.fetch_many(store, [tree_sha, e["stdout"]], host)
                    CAS.ac_put(store, e)
                except (CAS.CasError, OSError, subprocess.SubprocessError) as x:
                    log(f"OT-ACTION peer {host} entry unusable: {x}")
                    continue
                e = CAS.ac_entries(store, pk)[0] if CAS.ac_entries(store, pk) else e
                return e, (lambda s: CAS.read_object(store, s)), ""
            why = why or f"peer {host}: {r}"
    return None, None, why


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--" not in argv:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    i = argv.index("--")
    head, cmd = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser(prog="ot_action.py")
    ap.add_argument("op", choices=("run", "key"))
    ap.add_argument("--stage", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--root", action="append", default=[])
    ap.add_argument("--token", action="append", default=[])
    ap.add_argument("--store")
    ap.add_argument("--sandbox", choices=("auto", "on", "off"), default=os.environ.get("OT_ACTION_SANDBOX", "auto"))
    ap.add_argument("--lookup-only", action="store_true")
    ap.add_argument("--no-lookup", action="store_true")
    ap.add_argument("--no-store", action="store_true")
    ap.add_argument("--peers", action="store_true")
    ap.add_argument("--fetch-inputs", action="store_true", default=os.environ.get("OT_ACTION_FETCH_INPUTS") == "1",
                    help="a read path absent on this host is verified against the entry's stored copy (fetched from the peer that "
                         "recorded it); implies --peers")
    ap.add_argument("--exclude", action="append", default=[])
    ap.add_argument("--env-scrub", action="append", default=[], help="a variable removed from the stage env and the key (a label the stage never reads)")
    ap.add_argument("--declared", action="store_true", help="DECLARED mode: no tracer; the stage sees only the system, --input / --immutable / "
                                                            "--sealed paths (read-only), W and its tmp; key = their digests + the W state")
    ap.add_argument("--inner-sandbox", action="store_true", help="DECLARED: the stage builds the visibility sandbox itself from "
                                                                 "OT_DECLARED_INPUTS (row_gate --cow); no outer bwrap")
    ap.add_argument("--docker-image", action="append", default=[], help="DECLARED: the stage runs this container image through the host docker "
                                                                        "daemon (socket bound in); keyed by the image id. The container must "
                                                                        "mount only paths under W")
    ap.add_argument("--no-learn", action="store_true", help="DECLARED: do not learn inputs from a failed run's missing-path errors")
    ap.add_argument("--whole-inputs", action="store_true", help="DECLARED: key each --input tree by its whole content (no inotify read set)")
    ap.add_argument("--whole-w", action="store_true", help="DECLARED: key the whole work dir by content (no inotify read set)")
    ap.add_argument("--input", action="append", default=[], help="DECLARED: an input file or tree (keyed by content)")
    ap.add_argument("--immutable", action="append", default=[], help="DECLARED: an immutable named snapshot dir (rt/<sha>): keyed by its path")
    ap.add_argument("--refs", action="append", default=[], help="a file (JSON or text; a missing one names nothing) whose absolute paths name "
                                                                "source trees the stage reads through it (a bind's provenance): each "
                                                                "named path's snap root (the dir holding .src-manifest.sha256) is --sealed")
    ap.add_argument("--ref-files", action="append", default=[], help="DECLARED: a file (a bind's asbuilt_sources.json) whose absolute "
                                                                     "paths name files the stage reads through it: each existing one "
                                                                     "is an --input")
    ap.add_argument("--sealed", action="append", default=[], help="a sealed read-only source tree: its reads are keyed by its manifest digest")
    ap.add_argument("--env-key", action="append", default=[], help="a variable keyed and passed although the default rules drop it")
    ap.add_argument("--cache-rc", default="0", help="comma list of exit codes that are a deterministic result and are cached (a gate: 0,1 = READY / NOT READY)")
    a = ap.parse_args(head)
    if not cmd or not re.fullmatch(r"[A-Za-z0-9_.-]+", a.stage):
        ap.error("need a stage name and a command")
    W = os.path.abspath(a.work)
    if not os.path.isdir(W):
        print(f"OT-ACTION USAGE: work dir {W} does not exist", file=sys.stderr)
        return 2
    global EXCLUDE
    EXCLUDE = tuple(EXCLUDE) + tuple(a.exclude)
    SCRUB.update(a.env_scrub)
    FORCE_KEY.update(a.env_key)
    refs = sorted({t for f in a.refs for t in ref_trees(f)})
    for r in a.sealed + refs:
        r = os.path.abspath(r).rstrip("/")
        if sealed_ok(r):
            SEALED.append((r, os.path.realpath(r)))
        else:
            print(f"OT-ACTION NOTE: {r} is not a sealed read-only tree; its reads are keyed file by file", file=sys.stderr)
            if a.declared and os.path.exists(r) and r not in a.input:
                a.input.append(r)                     # DECLARED: still visible (read-only) and keyed by content
    if a.declared:
        covered = [os.path.abspath(x).rstrip("/") for x in a.input + a.immutable + a.sealed + refs] + [W]
        for x in sorted({p for f in a.ref_files for p in ref_files(f)}):
            if not any(under(x, c) for c in covered):
                a.input.append(x)
    try:
        cache_rc = {int(x) for x in a.cache_rc.split(",") if x.strip()}
    except ValueError:
        ap.error("--cache-rc takes exit codes")
    roots = Roots([("W", W)] + parse_kv(a.root, "--root"), parse_kv(a.token, "--token"))
    cwd = os.getcwd()
    desc = description(a.stage, cmd, cwd, os.environ, roots)
    if a.declared:                                    # the declared set is part of the action: an entry made with fewer declared inputs
        desc["declared"] = {"input": sorted(roots.norm(os.path.abspath(x).rstrip("/")) for x in a.input),   # (a tolerant reader saw
                            "immutable": sorted(roots.norm(os.path.abspath(x).rstrip("/")) for x in a.immutable),  # them missing) never
                            "sealed": sorted(roots.norm(os.path.abspath(x).rstrip("/")) for x in a.sealed),         # serves this one
                            "inner": bool(a.inner_sandbox), "refs": [roots.norm(x) for x in refs]}
    learned_f = None
    if a.declared and not a.no_learn:                 # inputs an earlier run of this action showed it needs (see learn_missing)
        learned_f = learned_path(a.store or CAS.store_for(W), a.stage, primary_key(desc))
        learned = [x for x in read_learned(learned_f) if os.path.exists(x)]
        for x in learned:
            if x not in a.input:
                a.input.append(x)
        desc["declared"]["learned"] = sorted(roots.norm(x) for x in learned)
    pk = primary_key(desc)
    LINK_ROOTS[:] = [os.path.abspath(x).rstrip("/") for x in a.immutable]
    if a.op == "key":
        print(json.dumps({"pk": pk, "desc": desc}, indent=1, sort_keys=True))
        return 0
    store = a.store or CAS.store_for(W)
    hc = CAS.HashCache(store)
    t0 = time.time()
    rec = {"stage": a.stage, "pk": pk}
    try:
        if not a.no_lookup:
            e, read_obj, why = lookup(store, pk, roots, hc, W, peers=a.peers or a.fetch_inputs, log=lambda m: print(m, file=sys.stderr),
                                      fetch_inputs=a.fetch_inputs)
            lk = time.time() - t0
            if e:
                try:
                    std = materialise(e, W, roots, store, read_obj, hc)
                except (CAS.CasError, OSError, ValueError, KeyError) as x:
                    print(f"OT-ACTION BROKEN-ENTRY {a.stage} {e.get('eid', '')[:12]}: {x}; running the stage", file=sys.stderr, flush=True)
                    e, why = None, f"stored entry unusable: {x}"
            if e:
                CAS.touch_used(e)
                sys.stdout.write(roots.denorm(std.get("stdout") or ""))
                sys.stdout.flush()
                sys.stderr.write(roots.denorm(std.get("stderr") or ""))
                saved = float(e.get("wall_s") or 0)
                print(f"OT-ACTION HIT {a.stage} pk {pk[:12]} entry {e['eid'][:12]} (recorded on {e.get('host')}, {len(e.get('reads') or {})} reads "
                      f"verified, {e.get('n_outputs')} outputs materialised in {time.time() - t0:.1f} s; the stage took {saved:.0f} s)", file=sys.stderr, flush=True)
                rec.update(event="hit", eid=e["eid"], lookup_s=round(time.time() - t0, 2), saved_s=saved, reads=len(e.get("reads") or {}))
                CAS.log(store, rec)
                receipt(W, a.stage, rec)
                return int(e.get("rc") or 0)
            print(f"OT-ACTION MISS {a.stage} pk {pk[:12]}: {why} (lookup {lk:.1f} s)", file=sys.stderr, flush=True)
            rec.update(event="miss", why=why[:300], lookup_s=round(lk, 2))
            CAS.log(store, dict(rec))
            if a.lookup_only:
                receipt(W, a.stage, rec)
                return MISS_RC
        decl_inputs = [os.path.abspath(x).rstrip("/") for x in a.input + a.immutable]
        if a.declared and not shutil.which("bwrap"):
            print(f"OT-ACTION NOSANDBOX {a.stage}: declared mode needs bwrap; running the stage plain, not cached", file=sys.stderr, flush=True)
            return subprocess.run(cmd, cwd=cwd, env=stage_env(os.environ), stdin=subprocess.DEVNULL).returncode
        if not a.declared and not shutil.which("strace"):   # M8: no tracer = no cache, never a failed stage
            print(f"OT-ACTION NOTRACE {a.stage}: strace not installed here; running the stage plain, not cached", file=sys.stderr, flush=True)
            return subprocess.run(cmd, cwd=cwd, env=stage_env(os.environ), stdin=subprocess.DEVNULL).returncode
        tmpdir = tempfile.mkdtemp(prefix="ota-", dir=OS._tmp(store))
        try:
            pre = snapshot(W, EXCLUDE)
            pre_dig = pre_digests(W, pre, roots, hc)
            sandbox = a.sandbox != "off" and sandbox_works(W, tmpdir)
            decl = None
            if a.declared:
                vis = decl_inputs + [r for r, _rr in SEALED]
                # --inner-sandbox: the stage enforces visibility itself (row_gate --cow builds ONE namespace from OT_DECLARED_INPUTS;
                # user namespaces do not nest under the hosts' apparmor policy)
                decl = declared_argv(W, tmpdir, cwd, decl_inputs, [r for r, _rr in SEALED], docker=bool(a.docker_image)) \
                    if not a.inner_sandbox else []
                decl_reads = {tok("W"): fingerprint(W, "T", roots, hc, W)}
                for x in a.input:                         # an input tree is keyed whole only with --whole-inputs or when the read watch
                    x = os.path.abspath(x).rstrip("/")    # fails (then at record time: it is mounted read-only); a file input is keyed here
                    if a.whole_inputs or not os.path.isdir(x):
                        decl_reads[roots.norm(x)] = fingerprint(x, "T", roots, hc)
                for x in a.immutable:
                    x = os.path.abspath(x).rstrip("/")
                    decl_reads[roots.norm(x)] = fingerprint(x, "I", roots, hc)
                for x in a.docker_image:
                    decl_reads["docker-image:" + x] = "IMG:" + (docker_image_id(x) or "M")
                sandbox = bool(decl)
                if decl:
                    try:
                        ok = subprocess.run(decl + ["true"], capture_output=True, timeout=60).returncode == 0
                    except (OSError, subprocess.SubprocessError):
                        ok = False
                    if not ok:
                        print(f"OT-ACTION NOSANDBOX {a.stage}: the declared sandbox cannot start here; running plain, not cached", file=sys.stderr, flush=True)
                        return subprocess.run(cmd, cwd=cwd, env=stage_env(os.environ), stdin=subprocess.DEVNULL).returncode
            if a.sandbox == "on" and not sandbox:
                print("OT-ACTION SANDBOX-UNAVAILABLE: bwrap cannot run here (--sandbox on)", file=sys.stderr)
                return 2
            t1 = time.time()
            env = stage_env(os.environ)
            if a.declared:
                env["OT_DECLARED_INPUTS"] = json.dumps(vis + [W, tmpdir])
            rw = None
            if a.declared and not a.whole_w:               # W dirs, and the dirs of each declared input tree unless --whole-inputs
                wdirs = [os.path.join(W, d) if d else W for d in pre["dirs"]]
                idirs = [] if a.whole_inputs else [d for x in a.input if os.path.isdir(x) for d in walk_dirs(os.path.abspath(x).rstrip("/"))]
                if len(wdirs) + len(idirs) < 200000:
                    rw = ReadWatch(wdirs + idirs)
            try:
                rc, out, err, trp = run_traced(cmd, cwd, W, tmpdir, sandbox, env, declared=decl)
            finally:
                if rw is not None:
                    rw.stop()
            wall = time.time() - t1
            t2 = time.time()
            T = parse_trace(trp, cwd0=cwd)
            t_parse = time.time() - t2
            Wr = os.path.realpath(W)
            escaped = sorted({p for p in T.erofs if not (under(p, W) or under(p, Wr) or under(p, tmpdir))   # M4: a refused pycache / memo
                              and not any(fnmatch.fnmatch(p, g) for g in IGNORE_GLOBS)})                   # write is not an escape
            if rc != 0 and sandbox and a.sandbox == "auto" and escaped and not a.declared:
                print(f"OT-ACTION SANDBOX-ESCAPE {a.stage}: writes refused outside W ({', '.join(escaped[:4])}); "
                      "re-running without the sandbox, result not cached", file=sys.stderr, flush=True)
                rec.update(event="impure", why="sandbox escape: " + ", ".join(escaped[:4]))
                CAS.log(store, dict(rec))
                receipt(W, a.stage, rec)
                return subprocess.run(cmd, cwd=cwd, env=env).returncode
            hidden = undeclared_links(W, pre, vis + [tmpdir]) if a.declared and (sandbox or a.inner_sandbox) else []
            if hidden:
                print(f"OT-ACTION DECLARED-FAIL {a.stage}: links to paths not visible in the sandbox (an undeclared input): "
                      + ", ".join(f"{r} -> {t}" for r, t in hidden[:3]) + "; re-running plain, result not cached", file=sys.stderr, flush=True)
                for r, _t in hidden:                      # those links are the blind run's wrong outputs: the plain run makes them again
                    try:
                        os.unlink(os.path.join(W, r))
                    except OSError:
                        pass
                rec.update(event="impure", why="declared run linked undeclared paths: " + ", ".join(t for _r, t in hidden[:3]))
                CAS.log(store, dict(rec))
                receipt(W, a.stage, rec)
                return subprocess.run(cmd, cwd=cwd, env=stage_env(os.environ), stdin=subprocess.DEVNULL).returncode
            tfail = tool_failure(out, err) if (rc != 0 and not os.environ.get("OT_ACTION_CACHE_TOOLFAIL")) else ""
            if a.declared and a.sandbox != "on" and (rc not in cache_rc or (rc != 0 and (tfail or not changed_files(W, pre)))):
                if learned_f:
                    new = learn_missing(out + b"\n" + err, vis + [W, tmpdir], learned_f, W=W)
                    if new:
                        print(f"OT-ACTION LEARNED {a.stage}: undeclared input(s) {', '.join(new[:4])} -- declared from the next run on",
                              file=sys.stderr, flush=True)
                print(f"OT-ACTION DECLARED-FAIL {a.stage}: rc {rc} inside the declared sandbox (possibly an undeclared input); "
                      "re-running plain, result not cached", file=sys.stderr, flush=True)
                rec.update(event="impure", why=f"declared run rc {rc}")
                CAS.log(store, dict(rec))
                receipt(W, a.stage, rec)
                return subprocess.run(cmd, cwd=cwd, env=stage_env(os.environ), stdin=subprocess.DEVNULL).returncode
            if tfail:
                print(f"OT-ACTION TOOLFAIL {a.stage}: rc {rc} with a tool failure in its output ({tfail}): not a verdict, not cached", file=sys.stderr, flush=True)
            if rc not in cache_rc or a.no_store or tfail:
                rec.update(event="failed" if rc else "nostore", rc=rc, wall_s=round(wall, 1), **({"toolfail": tfail} if tfail else {}))
                CAS.log(store, dict(rec))
                receipt(W, a.stage, rec)
                return rc
            post = snapshot(W, EXCLUDE)
            t3 = time.time()
            with OS.lock(store):
                entry, why = build_entry(pk, desc, W, pre, pre_dig, post, T, roots, hc, store, out, err, rc, wall,
                                         private=(tmpdir, os.path.realpath(tmpdir)), t_start=t1)
                if rc != 0 and not entry["n_outputs"]:      # a non-zero code is a verdict only when the stage wrote one
                    why.append(f"rc {rc} with no output (a setup failure, not a verdict)")
                if a.declared:
                    if rw is not None and rw.complete:     # W keyed by its name tree + the pre-existing files the stage opened
                        decl_reads[tok("W")] = "N:" + name_tree_of(pre, roots)
                        for ap_ in sorted(rw.opened):
                            rel = os.path.relpath(ap_, W) if under(ap_, W) else None
                            if rel and rel in pre_dig and not excluded(rel, EXCLUDE) and rel.split("/")[-1] != "__pycache__":
                                decl_reads[tok("W") + "/" + roots.norm(rel)] = "F:" + pre_dig[rel]
                        entry["w_opened"] = sum(1 for x in rw.opened if under(x, W))
                        if not a.whole_inputs:            # an input tree keyed on what the stage opened: its files' content and the
                            for x in a.input:             # listings of the dirs it listed (Python's import finder lists every dir it
                                x = os.path.abspath(x).rstrip("/")   # searches), not the whole tree -- a tool change outside that
                                if not os.path.isdir(x):             # closure still hits (COORD item 4, Bazel action inputs)
                                    continue
                                decl_reads[roots.norm(x)] = fingerprint(x, "S", roots, hc)
                                for f in sorted(p_ for p_ in rw.opened if under(p_, x) and "/__pycache__/" not in p_ and not p_.endswith(".pyc")):
                                    decl_reads[roots.norm(f)] = fingerprint(f, "F", roots, hc)
                                for d in sorted(p_ for p_ in rw.listed if under(p_, x) or p_ == x):
                                    decl_reads[roots.norm(d)] = fingerprint(d, "D", roots, hc)
                            entry["inputs_opened"] = sum(1 for p_ in rw.opened if not under(p_, W))
                    if not (rw is not None and rw.complete) and not a.whole_inputs:
                        for x in a.input:                 # no complete read set: each input tree keyed by its whole content
                            x = os.path.abspath(x).rstrip("/")
                            if os.path.isdir(x):
                                decl_reads[roots.norm(x)] = fingerprint(x, "T", roots, hc)
                    entry["reads"].update(decl_reads)
                    entry["declared"] = True
                    entry.update(input_closure(entry["reads"], W, roots, store))   # acceptance 4: a host without the inputs can fetch them
                    for x in a.input:                     # B3 for declared files
                        try:
                            st_ = os.stat(x)
                            if os.path.isfile(x) and max(st_.st_mtime_ns, st_.st_ctime_ns) >= int((t1 - 0.02) * 1e9):
                                why.append(f"input changed during the stage: {x}")
                        except OSError:
                            pass
                if why:
                    print(f"OT-ACTION IMPURE {a.stage}: {'; '.join(why)[:600]} (ran, not cached)", file=sys.stderr, flush=True)
                    rec.update(event="impure", why="; ".join(why)[:600], wall_s=round(wall, 1))
                else:
                    eid = CAS.ac_put(store, entry)
                    print(f"OT-ACTION STORED {a.stage} pk {pk[:12]} entry {eid[:12]}: {len(entry['reads'])} reads, {entry['n_outputs']} outputs "
                          f"({entry['out_bytes'] / 2**20:.1f} MB), stage {wall:.0f} s, sandbox {'on' if sandbox else 'off'}; record: pre {t1 - t0:.1f} s, "
                          f"trace parse {t_parse:.1f} s, reads+outputs {time.time() - t3:.1f} s ({hc.n_hash} hashed, {hc.n_hit} cached)",
                          file=sys.stderr, flush=True)
                    rec.update(event="stored", eid=eid, wall_s=round(wall, 1), reads=len(entry["reads"]), outputs=entry["n_outputs"],
                               sandbox=sandbox)
            CAS.log(store, dict(rec))
            receipt(W, a.stage, rec)
            return rc
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)
    finally:
        hc.close()


if __name__ == "__main__":
    sys.exit(main())
