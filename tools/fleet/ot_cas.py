#!/usr/bin/env python3
"""ot_cas.py: the ONE content-addressed store of the flow and its action cache (TOOL-CAS, FABLE-INFRA-GAPS G1 / G10 / G11, OWNER 11-29:
"build it the way commercial tools do, not as a workaround").

Commercial model (Bazel CAS + action cache, ccache direct mode): every byte the flow keeps is an object named by its sha256; a flow stage is
an ACTION whose result (output tree + replayed stdout) is stored under an ACTION KEY; a stage whose key is present is not run again.

ONE STORE, ONE NAMESPACE.  Objects live in the per-filesystem ot-store (<fs>/ot-store/objects/<sha[:2]>/<sha>, mode 0444, tools/fleet/ot_store.py:
put / stage / verify / refs / gc / fetch / push are reused unchanged).  The older content-addressed stores are FEDERATED into the same sha256
namespace instead of being copied: locate(sha) answers from
    ot-store objects                       <fs>/ot-store/objects/..          (sealed jobs, action outputs: the only place NEW objects are written)
    kit-store blobs                        <fs>/kit-store/blobs/<sha[:2]>/<sha>   (tools/autopilot/kit_store.py: kit input closures)
    signed-store records (hub)             ~/coord/signed-store records list [rel, size, sha256] of every counted sign-off (AGIdock archive)
so `ot_cas.py get SHA` works for any object any of them holds, and `where SHA` names every holder.  No hardlink is ever made between two
stores (each keeps its own GC rule: a cross-store link would pin both forever).

ACTION CACHE (AC).  <store>/ac/<pk[:2]>/<pk>/<eid>.json, one ENTRY per distinct input set of one primary key (ccache "manifest" mode):
    pk  = sha256 of the canonical action description: stage, argv, cwd and the kept environment, every root path replaced by its token
          (@@OTA:W@@ for the work dir, @@OTA:T@@ for the launch tree, ...), the system fingerprint and the tool schema.  No host, no time,
          no work-dir path, no rt sha (an rt is a ROOT: its path is a token and only the CONTENT of the tool files the action read counts).
    entry = {reads: {normalized path: fingerprint}, outputs (an ot-store TREE of the work-dir delta, root paths tokenized), deleted, listings,
             stdout object, rc, wall_s, host, at}.  A lookup HITS an entry when every recorded read still has the same fingerprint now
             (F:<sha256 of normalized content> | D:<sha of the sorted listing> | S:<type> | M missing).
Each entry is pinned for the store GC by one ref `ac-<eid>` (its output tree + stdout object); `gc-ac` drops entries not used for
OT_CAS_AC_TTL_H (default 96 h) and their refs, after which tools/fleet/ot_store.py gc frees the objects (its own 24 h young rule applies).

HASH CACHE.  <store>/index/hash.sqlite maps (dev, ino, size, mtime_ns, normalization salt) -> sha256 so a lookup over thousands of reads of an
immutable sealed tree costs stats, not re-hashing.

PEERS (G10).  A local miss asks the live peers (OT_CAS_PEERS, default intel2 epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3; never a retired host) for
entries of the same pk (`ac-list`), and fetch_many() pulls the objects of the chosen entry in ONE tar stream per host, every object re-hashed
here before it is installed.  So a host that never ran the stage can be served from another host's cache: no pre-staging by hand.

  ot_cas.py where SHA                       every holder of SHA on this host (+ --peers: on the live peers)
  ot_cas.py get SHA DEST                    copy object SHA to DEST (from any federated holder; fetched from a peer when --peers)
  ot_cas.py ac-list PK                      the entries of PK on this host (json lines; used by peers)
  ot_cas.py ac-stats [--hours H]            hits / misses / seconds saved per stage from <store>/ac/log.jsonl
  ot_cas.py gc-ac [--apply] [--ttl-h H]     drop action entries unused for H hours (dry unless --apply)
Stdlib only."""
import argparse
import hashlib
import io
import json
import os
import shlex
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_store as OS  # noqa: E402

AC = "ac"
ENTRY_SCHEMA = "opentallas.ot_cas.ac_entry.v1"
LOG = "log.jsonl"
PEERS = tuple(h for h in os.environ.get("OT_CAS_PEERS", "intel2 epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3").split() if h)
RETIRED = frozenset(("epyc1", "epyc2", "intel1", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12"))
AC_TTL_H = float(os.environ.get("OT_CAS_AC_TTL_H", "96"))
BUF = 1 << 20


class CasError(Exception):
    pass


def store_for(near=None):
    return OS.default_store(near)


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


# ---- federation: one sha256 namespace over every content-addressed store on this host ------------------------------------------------------------
def _fs_root(store):
    return os.path.dirname(store.rstrip("/"))


def holders(store, sha):
    """-> [path ...] of a local file whose bytes are sha (ot-store object first, then kit-store blobs of the same and the other scratch fs)"""
    out = []
    try:
        p = OS.obj_path(store, sha)
    except OS.StoreError:
        return out
    if os.path.isfile(p):
        out.append(p)
    roots = [_fs_root(store)] + [_fs_root(s) for s in OS.SCRATCH_STORES if _fs_root(s) != _fs_root(store)]
    for r in roots:
        b = os.path.join(r, "kit-store", "blobs", sha[:2], sha)
        if os.path.isfile(b):
            out.append(b)
        if r != _fs_root(store):
            o = os.path.join(r, "ot-store", "objects", sha[:2], sha)
            if os.path.isfile(o):
                out.append(o)
    return out


def signed_holders(sha, records=None):
    """counted sign-off records (hub signed-store) that list sha: [(record id, rel, archive)]"""
    try:
        import signed_store as SS
    except ImportError:
        return []
    out = []
    for e in records if records is not None else SS.read_manifest():
        for f in SS.entry_files(e):
            if len(f) > 2 and f[2] == sha:
                out.append((e.get("id"), f[0], e.get("archive") or e.get("archive_dir")))
    return out


def ensure(store, sha):
    """make sha an ot-store object of `store` (copy from a federated holder; never a link across stores) -> True when present"""
    if OS.have(store, sha):
        return True
    for h in holders(store, sha):
        fd, tmp = tempfile.mkstemp(dir=OS._tmp(store), prefix=".fed.")
        os.close(fd)
        try:
            with open(h, "rb") as a, open(tmp, "wb") as b:
                for blk in iter(lambda: a.read(BUF), b""):
                    b.write(blk)
            if OS.sha_file(tmp) != sha:
                os.unlink(tmp)
                continue
            OS._install(store, tmp, sha)
            return True
        except OSError:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    return False


def read_object(store, sha):
    for h in holders(store, sha):
        with open(h, "rb") as fh:
            data = fh.read()
        if sha_bytes(data) == sha:
            return data
    raise CasError(f"object {sha} not on this host")


# ---- hash cache ---------------------------------------------------------------------------------------------------------------------------------
class HashCache:
    """(dev, ino, size, mtime_ns, ctime_ns, salt) -> digest.  salt names the normalization a digest was made under ('' = raw bytes).
    WAL, synchronous=NORMAL, puts batched into short transactions (<= 500 rows / 2 s; flushed at close): one fsync per file made a 20k-file
    walk on a busy disk take many minutes.  SQLite contention is bounded because the cache is optional.
    A file changed in the last 2 s is never cached (an mtime tick can hide a same-size rewrite)."""

    BUSY_TIMEOUT_S = 0.25
    # SLOW-LOOKUP breaker (COORD 12-22, epyc13): a hit on a 5 GB cache file on the slow disk cost 190 ms (cold random page reads, measured on 300 keys; 0.1 ms on
    # scratch3, 0.9 ms for a miss), so a walk over 20k files took an hour and hashing the file would have been faster.  After SLOW_MIN lookups that found a row,
    # an average above SLOW_MS ms switches this process's cache off (it hashes; nothing else changes).  OT_CAS_HASH_SLOW_MS=0 turns the breaker off.
    SLOW_MIN = 20

    def __init__(self, store, path=None):
        p = path or os.environ.get("OT_CAS_HASH_DB") or os.path.join(store, "index", "hash.sqlite")
        try:
            self.slow_ms = float(os.environ.get("OT_CAS_HASH_SLOW_MS", "20"))
        except ValueError:                           # a malformed value must never stop the action cache: the default
            self.slow_ms = 20.0
        self.n_slow = 0
        self.t_slow = 0.0
        self.disabled = ""
        self.n_hash = self.n_hit = 0
        self.db = None
        self.pending, self.t_flush = {}, time.time()
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            self.db = sqlite3.connect(p, timeout=self.BUSY_TIMEOUT_S, isolation_level=None)
            self.db.execute("pragma journal_mode=wal")
            self.db.execute("pragma synchronous=normal")
            # fewer checkpoint fsyncs under many writers, and a WAL that shrinks again (it had grown to 870 MB on epyc13)
            self.db.execute("pragma wal_autocheckpoint=16384")
            self.db.execute("pragma journal_size_limit=268435456")
            self.db.execute("create table if not exists h2 (dev int, ino int, size int, mtime int, ctime int, salt text, sha text, "
                            "primary key (dev, ino, size, mtime, ctime, salt))")
        except (sqlite3.Error, OSError):
            self.db = None

    def _k(self, st, salt):
        return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns, salt)

    def get(self, st, salt):
        if self.db is None:
            return None
        k = self._k(st, salt)
        if k in self.pending:
            return self.pending[k]
        t0 = time.perf_counter()
        try:
            r = self.db.execute("select sha from h2 where dev=? and ino=? and size=? and mtime=? and ctime=? and salt=?", self._k(st, salt)).fetchone()
        except sqlite3.Error:
            return None
        if r and self.slow_ms > 0:
            self.n_slow += 1
            self.t_slow += time.perf_counter() - t0
            if self.n_slow >= self.SLOW_MIN and self.t_slow / self.n_slow * 1000 > self.slow_ms:
                self.disabled = "OT-CAS hash cache off for this process: %d lookups averaged %.0f ms (> %g ms, slow disk or huge file)" % (
                    self.n_slow, self.t_slow / self.n_slow * 1000, self.slow_ms)
                print(self.disabled, file=sys.stderr)
                self.flush()
                self.db = None
        return r[0] if r else None

    def put(self, st, salt, sha):
        if self.db is None or time.time_ns() - max(st.st_mtime_ns, st.st_ctime_ns) < 2_000_000_000:
            return
        self.pending[self._k(st, salt)] = sha
        if len(self.pending) >= 500 or time.time() - self.t_flush > 2:
            self.flush()

    def flush(self):
        rows = [k + (v,) for k, v in self.pending.items()]
        self.pending = {}
        if self.db is None or not rows:
            return
        try:
            self.db.execute("begin")
            self.db.executemany("insert or replace into h2 values (?,?,?,?,?,?,?)", rows)
            self.db.execute("commit")
        except sqlite3.Error:
            try:
                self.db.execute("rollback")
            except sqlite3.Error:
                pass
        finally:
            # Start the next batch after this transaction has settled.
            self.t_flush = time.time()

    def close(self):
        try:
            self.flush()
            if self.db is not None:
                self.db.close()
        except sqlite3.Error:
            pass


# ---- action cache entries -----------------------------------------------------------------------------------------------------------------------
def ac_dir(store, pk):
    if len(pk) != 64:
        raise CasError(f"bad action key {pk!r}")
    return os.path.join(store, AC, pk[:2], pk)


def ac_entries(store, pk):
    """-> entries of pk, most recently used first"""
    d = ac_dir(store, pk)
    out = []
    for fn in os.listdir(d) if os.path.isdir(d) else []:
        if fn.endswith(".json") and not fn.startswith("."):
            p = os.path.join(d, fn)
            try:
                with open(p) as fh:
                    e = json.load(fh)
                if e.get("schema") == ENTRY_SCHEMA and e.get("pk") == pk:
                    e["_path"] = p
                    e["_used"] = max(os.path.getmtime(p), os.path.getmtime(p + ".used") if os.path.exists(p + ".used") else 0)
                    out.append(e)
            except (OSError, ValueError):
                continue
    return sorted(out, key=lambda e: -e["_used"])


def entry_id(entry):
    return sha_bytes(canon({k: entry[k] for k in ("pk", "reads", "outputs", "deleted", "listings", "stdout", "rc")}))


def entry_objects(entry):
    return [s for s in (entry.get("outputs"), entry.get("stdout")) if s]


def ac_put(store, entry):
    """write an entry (first writer wins: same eid = same content) and pin its objects with ref ac-<eid> -> eid"""
    entry = {k: v for k, v in entry.items() if not k.startswith("_")}
    entry["schema"] = ENTRY_SCHEMA
    eid = entry_id(entry)
    entry["eid"] = eid
    OS.ref(store, "ac-" + eid, entry_objects(entry), note=f"action {entry.get('stage')} pk {entry['pk'][:12]}")
    d = ac_dir(store, entry["pk"])
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, eid + ".json")
    if not os.path.exists(p):
        fd, tmp = tempfile.mkstemp(dir=d, prefix=".e.")
        with os.fdopen(fd, "w") as fh:
            json.dump(entry, fh, sort_keys=True)
        os.replace(tmp, p)
    return eid


def touch_used(entry):
    p = entry.get("_path")
    if p:
        try:
            with open(p + ".used", "a"):
                os.utime(p + ".used", None)
        except OSError:
            pass


def log(store, rec):
    d = os.path.join(store, AC)
    os.makedirs(d, exist_ok=True)
    rec = dict(rec, at=time.time(), host=os.uname().nodename)
    with open(os.path.join(d, LOG), "a") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


def stats(store, hours=24.0, now=None):
    now = now or time.time()
    out = {}
    try:
        lines = open(os.path.join(store, AC, LOG)).read().splitlines()
    except OSError:
        lines = []
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if now - float(r.get("at") or 0) > hours * 3600:
            continue
        s = out.setdefault(r.get("stage") or "?", {"hit": 0, "miss": 0, "stored": 0, "impure": 0, "saved_s": 0.0, "lookup_s": 0.0})
        ev = r.get("event")
        if ev in s:
            s[ev] += 1
        s["saved_s"] += float(r.get("saved_s") or 0)
        s["lookup_s"] += float(r.get("lookup_s") or 0)
    for s in out.values():
        n = s["hit"] + s["miss"]
        s["hit_rate"] = round(s["hit"] / n, 3) if n else None
        s["saved_s"] = round(s["saved_s"], 1)
        s["lookup_s"] = round(s["lookup_s"], 1)
    return out


def gc_ac(store, ttl_h=AC_TTL_H, apply=False, now=None):
    """drop entries unused for ttl_h hours and their ac-<eid> refs -> [eid ...]"""
    now = now or time.time()
    gone = []
    base = os.path.join(store, AC)
    for a in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        if len(a) != 2:
            continue
        for pk in sorted(os.listdir(os.path.join(base, a))):
            for e in ac_entries(store, pk):
                if now - e["_used"] > ttl_h * 3600:
                    gone.append(e["eid"])
                    if apply:
                        OS.unref(store, "ac-" + e["eid"])
                        for p in (e["_path"], e["_path"] + ".used"):
                            try:
                                os.unlink(p)
                            except FileNotFoundError:
                                pass
    return gone


# ---- peers --------------------------------------------------------------------------------------------------------------------------------------
def _ssh(host):
    return ["ssh", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", host]


def live_peers(peers=PEERS, me=None):
    me = me or os.uname().nodename.split(".")[0]
    return [h for h in peers if h not in RETIRED and h != me]


PEER_LIST_PY = r"""
import json, os, sys
d = os.path.join(sys.argv[2], "ac", sys.argv[1][:2], sys.argv[1])
for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
    if fn.endswith(".json") and not fn.startswith("."):
        try:
            print(json.dumps(json.load(open(os.path.join(d, fn))), sort_keys=True))
        except (OSError, ValueError):
            pass
"""


def peer_entries(pk, store, peers=None, runner=subprocess.run, timeout=60):
    """-> [(host, entry)] for pk on the peers, asked in parallel by a stdin script (no checkout needed there); a peer that is down or slow
    is skipped, never an error"""
    import concurrent.futures as CF

    def ask(h):
        try:
            r = runner(["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", h,
                        "python3 -I - " + shlex.quote(pk) + " " + shlex.quote(store)],
                       input=PEER_LIST_PY, capture_output=True, text=True, timeout=timeout)
        except (OSError, subprocess.SubprocessError):
            return []
        out = []
        for ln in (r.stdout or "").splitlines() if r.returncode == 0 else []:
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            if e.get("schema") == ENTRY_SCHEMA and e.get("pk") == pk:
                out.append((h, e))
        return out
    res = []
    hs = list(peers if peers is not None else live_peers())
    if not hs:
        return res
    with CF.ThreadPoolExecutor(max_workers=len(hs)) as ex:
        for got in ex.map(ask, hs):
            res.extend(got)
    return res


def fetch_many(store, shas, host, remote_store=None, runner=subprocess.run, timeout=1800):
    """copy the missing objects of shas (and trees' files) from host in ONE tar stream; each object is re-hashed before install -> n fetched"""
    rs = remote_store or store
    want = sorted({s for s in shas if not OS.have(store, s)})
    got = 0
    for rnd in range(2):                                # round 2: the files of trees fetched in round 1
        if not want:
            break
        rels = [f"{s[:2]}/{s}" for s in want]
        # the member list goes on stdin (tar -T -): a 20k-file output tree overflowed the ssh argument list (E2BIG, TOOL-CAS 11-29)
        cmd = "cd " + shlex.quote(os.path.join(rs, "objects")) + " && tar cf - -T -"
        p = runner([x for x in _ssh(host) if x != "-n"] + [cmd], input=("\n".join(rels) + "\n").encode(), stdout=subprocess.PIPE,
                   stderr=subprocess.PIPE, timeout=timeout)
        if p.returncode != 0 and not p.stdout:
            raise CasError(f"fetch from {host}:{rs} failed rc {p.returncode}: {p.stderr[-300:]!r}")
        with tarfile.open(fileobj=io.BytesIO(p.stdout), mode="r:") as tf:
            for m in tf:
                if not m.isfile():
                    continue
                sha = os.path.basename(m.name)
                data = tf.extractfile(m).read()
                if sha_bytes(data) != sha:
                    raise CasError(f"fetch from {host}: object {sha} is corrupt there")
                OS.put_bytes(store, data)
                got += 1
        nxt = set()
        for s in want:
            t = OS.read_tree(store, s) if OS.have(store, s) else None
            for v in (t or {}).get("files", {}).values():
                if not OS.have(store, v[0]):
                    nxt.add(v[0])
        want = sorted(nxt)
    return got


# ---- cli ----------------------------------------------------------------------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("op", choices=("where", "get", "ac-list", "ac-stats", "gc-ac"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--store")
    ap.add_argument("--peers", action="store_true")
    ap.add_argument("--no-federate", action="store_true")
    ap.add_argument("--hours", type=float, default=24.0)
    ap.add_argument("--ttl-h", type=float, default=AC_TTL_H)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    st = a.store or store_for()
    if a.op == "where":
        sha = a.args[0]
        for h in holders(st, sha):
            print("local", h)
        for rid, rel, arc in signed_holders(sha) if os.path.isdir(os.path.expanduser("~/coord/signed-store")) else []:
            print("signed", rid, rel, arc)
        return 0
    if a.op == "get":
        sha, dest = a.args[0], a.args[1]
        if not ensure(st, sha) and a.peers:
            for h in live_peers():
                try:
                    if fetch_many(st, [sha], h):
                        break
                except (CasError, OSError, subprocess.SubprocessError):
                    continue
        if not OS.have(st, sha):
            print(f"ot_cas: {sha} not found", file=sys.stderr)
            return 1
        OS.stage(st, sha, dest, copy=True)
        return 0
    if a.op == "ac-list":
        for e in ac_entries(st, a.args[0]):
            print(json.dumps({k: v for k, v in e.items() if not k.startswith("_")}, sort_keys=True))
        return 0
    if a.op == "ac-stats":
        print(json.dumps(stats(st, a.hours), indent=1, sort_keys=True))
        return 0
    if a.op == "gc-ac":
        gone = gc_ac(st, a.ttl_h, apply=a.apply)
        print(json.dumps({"entries": len(gone), "applied": a.apply}))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
