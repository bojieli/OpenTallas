"""bind_emit_par: the per-type emit of a die bind in parallel forked workers (FABLE-PIPELINE-R1, OWNER 11-21 "why does bind take hours").

Binder.emit runs emit_type + the per-type RTL passes for every bound type, one after the other, on one core: the long pole of a strict
bind (QC N4 1056 s of ~40 min, BIND-SPEED-1118).  The types do not read each other's emit results, but they share the Binder object, so
threads cannot split them.  Here each type runs in a FORKED child (a private copy-on-write Binder), and the child sends back only what
it changed:

    child:   snapshot Binder.__dict__  ->  Binder._emit_one(tn, ps, out, files)  ->  delta ops + new files + captured stdout/stderr
    parent:  applies the deltas in SORTED TYPE ORDER (the serial order), replays the output in that order, and goes on with emit_top.

The delta is generic (no list of attributes to keep in step with bind.py): attributes whose pickle is small (< DEEP_MAX) are compared
deeply; objects that are big or do not pickle are followed into their own attributes; big containers (the elaborated netlist) one level
deep (new / replaced keys, list tails).  Ops: set (dict key / attribute /
whole value), extend (list tail), union (set).  Anything else (a removed key, a list edited in place, two types setting one path to
values that do not merge) is UNSAFE: the parent raises ParUnsafe before touching its state and the caller reruns the plain serial loop, so a
form this module does not understand costs time, never a wrong bind.

    OT_BIND_EMIT_J=N     workers (default `auto` = allocated CPUs that fit within the unit's memory; 1 = the plain serial loop)
    OT_BIND_EMIT_PAR_REC=FILE   per-type wall / worker private memory record (default OUT/bind_emit_par.json)

Proof duty of a caller that turns it on for a new die: one serial and one parallel bind of the same inputs, `diff -r` of the two out
directories (tools/die_plan/test_bind_emit_par.py does it on a synthetic Binder; ot-build records the real-die comparisons)."""
import copy
import io
import json
import os
import pickle
import re
import sys
import tempfile
import time
import traceback
from pathlib import Path

DEEP_MAX = int(os.environ.get("OT_BIND_EMIT_DEEP_MAX", str(16 << 20)))
_ABSENT = object()


class ParUnsafe(Exception):
    """a state change the delta cannot express, or a cross-type conflict: the caller falls back to the serial loop"""


DEFAULT_J = "auto"         # proven byte-identical to the serial loop on KV D27d3 (OPUS-PIPELINE-R2 11-21); OT_BIND_EMIT_J=1 = serial
WORKER_FRAC = 0.8          # a worker's private (dirtied) memory per byte of the parent's RSS: KV D27d3 ~6 GB per 8 GB parent


# BIND-MEM-1201 (OWNER 12-01: bind uses 48-96 workers): measured on the S81 formG2f bind (403 types, J=10, 27 chunks, emit wall 1488 s): a worker
# dirties 0.6-1.75 GB (median 0.78 GB) while it emits its types; the ~19 GB "private" per worker is made by the DELTA that walks the whole state
# against the snapshot (refcount writes copy the parent's pages), a 10-45 s burst at the end of the chunk.  So memory needs
# slots * WORKER_FRAC * rss + J * WORKER_PRE_FRAC * rss, not J * WORKER_FRAC * rss: the deltas queue on DELTA_SLOTS flock slots (a worker holds its
# slot until it exits and frees its pages).  Scheduling only: the parent merges chunk results in sorted type order exactly as before.
DELTA_SLOTS = 6            # OT_BIND_EMIT_DELTA_SLOTS (0 = every worker may delta at once, the old memory model)
WORKER_PRE_FRAC = 0.15     # a worker's private memory per byte of parent RSS before its delta (measured max 1.75 GB on a ~25 GB parent)


def delta_slots():
    try:
        return max(0, int(os.environ.get("OT_BIND_EMIT_DELTA_SLOTS", str(DELTA_SLOTS))))
    except ValueError:
        return DELTA_SLOTS


def _acquire_delta_slot(dirpath, n):
    """block until one of n flock slots in dirpath is ours; held until the process exits (its pages are freed then) -> seconds waited"""
    import fcntl
    t0 = time.time()
    fds = [os.open(os.path.join(dirpath, f"delta{i}.lock"), os.O_CREAT | os.O_RDWR, 0o644) for i in range(n)]
    while True:
        for fd in fds:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return round(time.time() - t0, 2)
            except OSError:
                pass
        time.sleep(0.05)


def _mem_limit_bytes():
    """-> the tightest memory limit over this process's cgroup (v2 memory.max up the tree) and MemAvailable + own RSS"""
    lims = []
    reserved = positive_int(os.environ.get("OT_HEAVY_MEM_GB"))
    if reserved:
        lims.append(reserved << 30)
    try:
        for ln in open("/proc/meminfo"):
            if ln.startswith("MemAvailable:"):
                lims.append(int(ln.split()[1]) * 1024 + _rss_bytes())
    except OSError:
        pass
    try:
        rel = [ln.split(":", 2)[2].strip() for ln in open("/proc/self/cgroup") if ln.startswith("0::")]
        p = "/sys/fs/cgroup" + (rel[0] if rel else "")
        while p.startswith("/sys/fs/cgroup"):
            try:
                v = open(os.path.join(p, "memory.max")).read().strip()
                if v != "max":
                    used = int(open(os.path.join(p, "memory.current")).read().strip())
                    lims.append(int(v) - used + _rss_bytes())
            except (OSError, ValueError):
                pass
            if p == "/sys/fs/cgroup":
                break
            p = os.path.dirname(p)
    except OSError:
        pass
    return min(lims) if lims else None


UNRESERVED_JOBS = 4       # EPYC13-MEM 12-22: fork workers of a process with no memory of its own (see has_own_memory_limit)


def has_own_memory_limit(env=None):
    """-> True when this process runs inside a memory reservation or limit of its own: $OT_HEAVY_MEM_GB (ot-run / ot-heavy) or a
    finite cgroup memory.max up the tree.  Without one the only bound left is the host's MemAvailable, which every other job on
    the host shares: a pool sized on it took epyc13 twice on 12-22 (binds started outside ot-run forked 65, 75 and 96 workers)."""
    env = os.environ if env is None else env
    if positive_int(env.get("OT_HEAVY_MEM_GB")):
        return True
    try:
        rel = [ln.split(":", 2)[2].strip() for ln in open("/proc/self/cgroup") if ln.startswith("0::")]
        p = "/sys/fs/cgroup" + (rel[0] if rel else "")
        while p.startswith("/sys/fs/cgroup"):
            try:
                if open(os.path.join(p, "memory.max")).read().strip() != "max":
                    return True
            except OSError:
                pass
            if p == "/sys/fs/cgroup":
                break
            p = os.path.dirname(p)
    except OSError:
        pass
    return False


def unreserved_cap(env=None):
    """-> UNRESERVED_JOBS for a process without a memory limit of its own, else None (no extra cap)"""
    return None if has_own_memory_limit(env) else UNRESERVED_JOBS


def _rss_bytes():
    try:
        for ln in open("/proc/self/status"):
            if ln.startswith("VmRSS:"):
                return int(ln.split()[1]) * 1024
    except OSError:
        pass
    return 0


def mem_jobs(rss=None, limit=None):
    """-> how many workers fit next to the parent in the memory this process may use (at least 1)"""
    rss = _rss_bytes() if rss is None else rss
    limit = _mem_limit_bytes() if limit is None else limit
    if not rss or not limit:
        return 8
    old = max(1, int((limit - 1.1 * rss) // (WORKER_FRAC * rss)))
    k = delta_slots()
    if not k:
        return old
    new = int((limit - 1.1 * rss - k * WORKER_FRAC * rss) // (WORKER_PRE_FRAC * rss))
    return max(old, new)


def positive_int(value):
    try:
        n = int(value)
    except (TypeError, ValueError):
        return None
    return n if n > 0 else None


def allocated_cpus(env=None):
    """Return the smallest CPU limit from affinity, the fleet lease and cgroup quota."""
    env = os.environ if env is None else env
    try:
        cores = len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        cores = os.cpu_count() or 1
    for key in ("OT_HEAVY_THREADS", "OT_RUN_THREADS"):
        request = positive_int(env.get(key))
        if request:
            cores = min(cores, request)
    try:
        rel = next((line[3:].strip() for line in open("/proc/self/cgroup") if line.startswith("0::")), "")
        root = Path("/sys/fs/cgroup")
        path = root / rel.lstrip("/")
        while path == root or root in path.parents:
            try:
                quota, period = (path / "cpu.max").read_text().split()
                if quota != "max":
                    cores = min(cores, max(1, (int(quota) + int(period) - 1) // int(period)))
            except (OSError, ValueError, ZeroDivisionError):
                pass
            if path == root:
                break
            path = path.parent
    except OSError:
        pass
    return max(1, cores)


def serial_override():
    return os.environ.get("OT_BIND_EMIT_J", "").strip() == "1"


def jobs(scoped=False, bounded=False):
    """Choose emit workers, treating an explicit count as a cap inside a production lease."""
    setting = os.environ.get("OT_BIND_EMIT_J", DEFAULT_J).strip() or DEFAULT_J
    if setting == "auto":
        cpu = allocated_cpus()
        cap = positive_int(os.environ.get("OT_BIND_EMIT_JMAX")) or min(8 if scoped else cpu, unreserved_cap() or cpu)
        return max(1, min(cap, cpu, mem_jobs()))
    requested = positive_int(setting) or 1
    if bounded and requested > 1:
        return min(requested, allocated_cpus(), mem_jobs(), positive_int(os.environ.get("OT_BIND_EMIT_JMAX")) or unreserved_cap() or requested)
    return requested


# ---- snapshots ------------------------------------------------------------------------------------------------------------------
def _try_pickle(v, cap):
    """-> pickle bytes when the value pickles and is at most cap bytes, else None (big or not picklable)"""
    class _Cap(io.BytesIO):
        def write(self, b):
            if self.tell() + len(b) > cap:
                raise OverflowError
            return super().write(b)
    buf = _Cap()
    try:
        pickle.Pickler(buf, protocol=pickle.HIGHEST_PROTOCOL).dump(v)
    except (OverflowError, RecursionError, pickle.PicklingError, TypeError, AttributeError, ValueError):
        return None
    return buf.getvalue()


def _shallow(v):
    """one-level fingerprint of a big / unpicklable value"""
    if isinstance(v, dict):
        # BIND-SPEED-1124: keys and value identities as two C-built lists (one compare per chunk delta, no per-item bytecode);
        # _fp_dict gives the {key: id} form the change analysis reads when they differ
        return ("dictl", list(v), list(map(id, v.values())))
    if isinstance(v, list):
        return ("list", len(v), list(map(id, v)))
    if isinstance(v, (set, frozenset)):
        return ("set", set(v))
    if hasattr(v, "__dict__") and not isinstance(v, type):
        return ("obj", id(v), {k: id(x) for k, x in vars(v).items()})
    return ("id", id(v))


def _fp_dict(fp):
    """("dictl", keys, ids) -> ("dict", {key: id}); any other fingerprint as it is"""
    return ("dict", dict(zip(fp[1], fp[2]))) if fp[0] == "dictl" else fp


def snapshot(state, deep_max=None, depth=0, seen=None):
    """child, before its type: per entry of the state dict (Binder.__dict__, or vars() of an object it holds)
         ("deep", pickle)            small and picklable: compared exactly afterwards
         ("obj", ref, {..})          an object that is big or does not pickle: its own attributes, the same way (4 levels)
         ("shallow", fp, ref)        a big container: one level (keys / length / item identities)"""
    deep_max = DEEP_MAX if deep_max is None else deep_max
    seen = set() if seen is None else seen
    snap = {}
    for k, v in state.items():
        b = _try_pickle(v, deep_max)
        if b is not None:
            snap[k] = ("deep", b)
        elif id(v) in seen:
            snap[k] = ("alias", v)                   # the Binder itself (self.pc.B) or an object already followed: reported at its first path
        elif hasattr(v, "__dict__") and not isinstance(v, type) and depth < 4 \
                and not callable(v) and type(v).__module__ != "builtins":
            seen.add(id(v))
            snap[k] = ("obj", v, snapshot(vars(v), deep_max, depth + 1, seen))
        else:
            snap[k] = ("shallow", _shallow(v), v)
    return snap


def kinds(snap, pre=""):
    out = {}
    for k, s in snap.items():
        if s[0] == "obj":
            out[pre + str(k)] = "obj"
            out.update(kinds(s[2], pre + str(k) + "."))
        else:
            out[pre + str(k)] = s[0]
    return out


# ---- delta ----------------------------------------------------------------------------------------------------------------------
def _diff(old, new, path, ops):
    """structural diff of two plain values -> ops; raises ParUnsafe on a change no op expresses"""
    if type(old) is not type(new):
        ops.append(("set", path, new))           # includes None -> value (a lazily computed memo)
        return
    if isinstance(new, dict):
        gone = [k for k in old if k not in new]
        if gone:
            raise ParUnsafe(f"{_p(path)}: key(s) removed {gone[:3]}")
        for k, v in new.items():
            if k not in old:
                _new(path + (("k", k),), v, ops)
            elif old[k] != v or _retyped(old[k], v):
                _diff(old[k], v, path + (("k", k),), ops)
        return
    if isinstance(new, list):
        if len(new) >= len(old) and new[:len(old)] == old:
            if len(new) > len(old):
                ops.append(("extend", path, new[len(old):]))
            return
        if len(new) == len(old):                 # same length, items edited in place: item-wise
            for i, (a, b) in enumerate(zip(old, new)):
                if a != b:
                    _diff(a, b, path + (("i", i),), ops)
            return
        raise ParUnsafe(f"{_p(path)}: list changed other than by append ({len(old)} -> {len(new)} items)")
    if isinstance(new, set):
        if old - new:
            raise ParUnsafe(f"{_p(path)}: set items removed")
        if new - old:
            ops.append(("union", path, new - old))
        return
    if hasattr(new, "__dict__") and not isinstance(new, type) and type(new).__eq__ is object.__eq__:
        _diff(vars(old), vars(new), path + (("o",),), ops)
        return
    if old != new:
        if _num(old) and _num(new):
            ops.append(("add", path, new - old))     # a number that moved: its increment (a statistics counter sums over the types)
        else:
            ops.append(("set", path, new))


COUNTER_RE = re.compile(r"(^|_)(stats?|counts?|counters?|emitted|total|n)(_|$)")


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _is_counter(path):
    """a number changed by MORE than one type is summed only where the name says it is a count (self.pc.stats['cells_emitted']);
    any other shared number (a maximum, a last-writer value) stays ParUnsafe"""
    return any(step[0] == "k" and isinstance(step[1], str) and COUNTER_RE.search(step[1]) for step in path)


def _new(path, v, ops):
    """a value that did not exist before (or replaces None): sent whole; the parent merges what several types created at one path"""
    ops.append(("set", path, v))


# EMIT-PAR-MERGE-1123 (COORD 11-23: QC V4 l0b / l1r / l1a / l0su binds fell back to serial after 5255-5945 s of parallel work on
# "self.bound_group_products: set by more than one type"): attributes every type APPENDS its own entries to (bound_groups.py: one product
# dir per bound group).  Merged in sorted type order (the serial loop's order) as a + the entries of b not already in a.
APPEND_LISTS = frozenset({"bound_group_products"})


def merge_set(a, b, path):
    """two types set one path.  Equal non-numeric values are one memo / flag (computed by whichever type came first: once); two dicts
    are merged key by key (`self.__dict__.setdefault("_receipts", {})[tn] = r`); two sets are united.  Everything else -- equal
    numbers (a counter: 0 -> 1 in every worker), different lists or scalars (last writer) -- is a cross-type value: ParUnsafe."""
    if _num(a) and _num(b) and _is_counter(path):
        return a + b                                 # a count first created by the workers themselves (stats.get(k, 0) + n): absent = 0
    if isinstance(a, list) and isinstance(b, list) and len(path) == 1 and path[0][0] == "k" and path[0][1] in APPEND_LISTS:
        return a + [x for x in b if x not in a]      # EMIT-PAR-MERGE-1123: per-type appends
    if type(a) is type(b):
        if isinstance(a, dict):
            out = copy.copy(a)                       # keeps a defaultdict / Counter what it is
            for k, v in b.items():
                if k not in a:
                    out[k] = v
                elif not _num(v) and _same_pickle(a[k], v):
                    out[k] = a[k]                    # one cache entry / record both types computed the same (Plan._reset_tree_cache)
                else:
                    out[k] = merge_set(a[k], v, path + (("k", k),))
            return out
        if isinstance(a, (set, frozenset)):
            return a | b
        try:
            same = a == b
        except Exception:
            same = False
        if same is not True and not isinstance(a, (int, float, list, tuple, str, bytes)):
            try:                                     # an object without __eq__ (a lazily built plan record): equal when it pickles the same
                same = pickle.dumps(a, protocol=4) == pickle.dumps(b, protocol=4)
            except Exception:
                same = False
        if same is True and (isinstance(a, bool) or not isinstance(a, (int, float))):
            return a
        if hasattr(a, "__dict__") and not isinstance(a, type) and type(a).__eq__ is object.__eq__:
            # a lazily built record object that every type created and then filled with its OWN cache entries
            # (clock_landings._physical_clock_plan = schema.Plan: _reset_tree_cache[(kind, type)]): merged attribute by
            # attribute -- an attribute that pickles the same everywhere is one value, dicts merge key by key, anything else
            # follows the rules above (a clash stays ParUnsafe).  The serial loop ends with the same union of entries.
            va, vb = vars(a), vars(b)
            merged = dict(va)
            for k, y in vb.items():                  # a cache attribute only some types created (a lazy memo of the record): taken whole
                if k not in va:
                    merged[k] = y
                    continue
                x = va[k]
                if not (_num(x) and _is_counter(path + (("o",), ("k", k)))) and _same_pickle(x, y):
                    merged[k] = x
                else:
                    merged[k] = merge_set(x, y, path + (("o",), ("k", k)))
            out = copy.copy(a)
            out.__dict__.clear()
            out.__dict__.update(merged)
            return out
    raise ParUnsafe(f"{_p(path)}: set by more than one type to values that do not merge (a counter / last-writer value)")


def _same_pickle(x, y):
    if x is y:
        return True
    try:
        return pickle.dumps(x, protocol=4) == pickle.dumps(y, protocol=4)
    except Exception:
        return False


def _retyped(a, b):
    return type(a) is not type(b)


def _p(path):
    out = "self"
    for n, step in enumerate(path):
        if step[0] == "k":
            prev_obj = n == 0 or path[n - 1][0] == "o"
            out += ("." + str(step[1])) if prev_obj else "[%r]" % (step[1],)
        elif step[0] == "i":
            out += "[%d]" % step[1]
    return out


def delta(snap, state, pre=(), prof=None):
    """child, after its type: ops that turn the snapshot state into the state now.  prof: {key: seconds} per entry of this level"""
    ops = []
    for k in snap:
        if k not in state:
            raise ParUnsafe(f"{_p(pre + (('k', k),))}: attribute deleted")
    if prof is not None:
        for k in list(state):
            t = time.perf_counter()
            ops.extend(delta({k: snap[k]} if k in snap else {}, {k: state[k]}, pre))
            prof[str(k)] = prof.get(str(k), 0.0) + time.perf_counter() - t
        return ops
    for k, v in state.items():
        path = pre + (("k", k),)
        if k not in snap:
            _new(path, v, ops)
            continue
        s = snap[k]
        if s[0] == "deep":
            nb = _try_pickle(v, len(s[1]) * 8 + (64 << 20))
            if nb == s[1]:
                continue
            old = pickle.loads(s[1])
            if nb is None:
                ops.append(("set", path, v))
                continue
            _diff(old, pickle.loads(nb), path, ops)          # diff on plain copies: identical object graphs on both sides
            continue
        if s[0] == "alias":
            if v is not s[1]:
                ops.append(("set", path, v))
            continue
        if s[0] == "obj":
            if v is not s[1]:
                ops.append(("set", path, v))
            else:
                ops.extend(delta(s[2], vars(v), path + (("o",),)))
            continue
        _, fp, ref = s
        if v is not ref:
            ops.append(("set", path, v))
            continue
        now = _shallow(v)
        if now == fp:
            continue
        if "dictl" in (fp[0], now[0]):
            fp, now = _fp_dict(fp), _fp_dict(now)
            if now == fp:
                continue                         # same keys and values, other insertion order
        if fp[0] == "dict":
            if any(q not in now[1] for q in fp[1]):
                raise ParUnsafe(f"{_p(path)}: key(s) removed from a large dict")
            for q, i in now[1].items():
                if q not in fp[1]:
                    _new(path + (("k", q),), v[q], ops)
                elif fp[1][q] != i:
                    ops.append(("set", path + (("k", q),), v[q]))
        elif fp[0] == "list":
            if now[1] < fp[1] or now[2][:fp[1]] != fp[2]:
                raise ParUnsafe(f"{_p(path)}: large list changed other than by append")
            ops.append(("extend", path, v[fp[1]:]))
        elif fp[0] == "set":
            if fp[1] - now[1]:
                raise ParUnsafe(f"{_p(path)}: items removed from a large set")
            ops.append(("union", path, now[1] - fp[1]))
        elif fp[0] == "obj":
            if any(q not in now[2] for q in fp[2]):
                raise ParUnsafe(f"{_p(path)}: attribute removed from an object")
            for q, i in now[2].items():
                if q not in fp[2]:
                    _new(path + (("o",), ("k", q)), vars(v)[q], ops)
                elif fp[2][q] != i:
                    ops.append(("set", path + (("o",), ("k", q)), vars(v)[q]))
        else:
            ops.append(("set", path, v))
    return ops


def _resolve(state, path):
    """-> (container, last step) so the op applies to container at last step"""
    cur = state
    for step in path[:-1]:
        cur = _get(cur, step)
    return cur, path[-1]


def _get(cur, step):
    if step[0] in ("k", "i"):
        return cur[step[1]]
    if step[0] == "o":
        return vars(cur)
    raise ParUnsafe(f"path step {step!r}")


def apply(state, per_type_ops):
    """parent: apply [(type, ops)] in the given (sorted type) order; every conflict is found by plan_merge BEFORE anything is applied"""
    _apply_planned(state, per_type_ops, plan_merge(per_type_ops))


def plan_merge(per_type_ops):
    """the checks of apply(), without a state (also run offline on kept worker results: OT_BIND_EMIT_PAR_KEEP):
    one path set by several types must merge (merge_set); an op of one type under / over a path another type set is a
    cross-type dependency.  -> ParUnsafe, state untouched."""
    sets, owners, under = {}, {}, {}
    for tn, ops in per_type_ops:
        for op, path, val in ops:
            if op != "set":
                continue
            if path in sets:
                sets[path] = merge_set(sets[path], val, path)
            else:
                sets[path] = val
            owners.setdefault(path, set()).add(tn)
            for n in range(1, len(path)):
                under.setdefault(path[:n], set()).add(tn)
    adders = {}
    for tn, ops in per_type_ops:
        for op, path, val in ops:
            if op == "add":
                adders.setdefault(path, set()).add(tn)
    for path, who in adders.items():
        if len(who) > 1 and not _is_counter(path):
            raise ParUnsafe(f"{_p(path)}: a number changed by {len(who)} types ({sorted(who)[0]}, ..) and not named as a counter")
    for tn, ops in per_type_ops:
        for op, path, val in ops:
            for n in range(1, len(path) + (0 if op == "set" else 1)):
                o = owners.get(path[:n])
                if o and o != {tn}:
                    raise ParUnsafe(f"{_p(path)}: changed by {tn} under {_p(path[:n])}, which {sorted(o - {tn})[0]} set")
            if op == "set" and (under.get(path) or {tn}) != {tn}:
                raise ParUnsafe(f"{_p(path)}: set by {tn}, changed inside by {sorted(under[path] - {tn})[0]}")
    return sets


def _apply_planned(state, per_type_ops, sets):
    did, done_sets = set(), set()                # one list / set reached by two attribute paths (an alias) is extended once per type
    for tn, ops in per_type_ops:
        for op, path, val in ops:
            try:
                cont, last = _resolve(state, path)
                if op == "set":
                    if path in done_sets:
                        continue
                    done_sets.add(path)
                    if last[0] == "o":
                        raise ParUnsafe(f"{_p(path)}: object replaced")
                    cont[last[1]] = sets[path]
                    continue
                if op == "add":
                    if (tn, id(cont), last, op) in did:
                        continue
                    did.add((tn, id(cont), last, op))
                    if last[0] == "o":
                        raise ParUnsafe(f"{_p(path)}: object replaced")
                    cont[last[1]] = cont[last[1]] + val
                    continue
                tgt = _get(cont, last)
                if (tn, id(tgt), op) in did:
                    continue
                did.add((tn, id(tgt), op))
                if op == "extend":
                    tgt.extend(val)
                elif op == "union":
                    tgt |= val
                else:
                    raise ParUnsafe(f"op {op!r}")
            except (KeyError, IndexError, TypeError) as e:
                raise ParUnsafe(f"{_p(path)}: cannot apply {op} from {tn}: {e!r}") from e


# ---- workers --------------------------------------------------------------------------------------------------------------------
def _private_mb():
    try:
        for ln in open("/proc/self/smaps_rollup"):
            if ln.startswith("Private_Dirty:"):
                return int(ln.split()[1]) // 1024
    except OSError:
        pass
    return None


def _child(B, chunk, out, res_path, log_path, snap=None, kd=None):
    """one forked worker: the types of `chunk` (consecutive in sorted type order) one after the other on one private copy of the
    Binder, as the serial loop runs them, then ONE delta against the parent's snapshot (BIND-SPEED-1124)"""
    rc = 0
    try:
        fd = os.open(log_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(fd, 1)
        os.dup2(fd, 2)
        sys.stdout = os.fdopen(1, "w", closefd=False)    # whatever the parent had installed (a capture, a tee): the worker logs to its file
        sys.stderr = os.fdopen(2, "w", closefd=False)
        t0 = time.time()
        if snap is None:
            snap = snapshot(B.__dict__, seen={id(B)})
        t_snap = time.time() - t0
        files, exc, recs, logs = [], None, [], []
        for tn, ps in chunk:
            t1 = time.time()
            n0 = len(files)
            try:
                B._emit_one(tn, ps, out, files)
            except Exception as e:               # a BindError stops the serial loop too: the parent re-raises it in type order
                exc = e
                tb = traceback.format_exc()
            sys.stdout.flush()
            sys.stderr.flush()
            logs.append((tn, os.lseek(1, 0, os.SEEK_CUR), [str(f) for f in files[n0:]]))
            recs.append(dict(type=tn, wall_s=round(time.time() - t1, 2)))
            if exc is not None:
                break                            # the serial loop stops at this type: so does the chunk
        t1 = time.time()
        if kd is None:
            kd = kinds(snap)
        priv0 = _private_mb()
        k = delta_slots()
        wait_s = _acquire_delta_slot(os.path.dirname(res_path) or ".", k) if k else 0.0
        prof = {}
        pdir = os.environ.get("OT_BIND_EMIT_DELTA_PROF")    # diagnosis: a cProfile of each chunk's delta in this directory
        try:
            if pdir:
                import cProfile
                pr = cProfile.Profile()
                ops = pr.runcall(delta, snap, B.__dict__, (), prof)
                pr.dump_stats(os.path.join(pdir, os.path.basename(res_path) + ".prof"))
            else:
                ops = delta(snap, B.__dict__, (), prof)
            res = dict(ops=ops, files=[str(f) for f in files], types=logs)
        except ParUnsafe as e:
            res = dict(unsafe=str(e))
        if exc is not None:
            res["exc_type"] = logs[-1][0]
            try:
                pickle.dumps(exc)
                res["exc"] = exc
            except Exception:
                res["exc_text"] = tb
        priv = _private_mb()
        crec = dict(types=[r["type"] for r in recs], wall_s=round(time.time() - t0, 2), snap_s=round(t_snap, 2),
                    delta_s=round(time.time() - t1 - wait_s, 2), delta_wait_s=wait_s, private_mb=priv, private_mb_pre_delta=priv0,
                    delta_top=sorted(([k, round(v, 2)] for k, v in prof.items() if v >= 0.05), key=lambda x: -x[1])[:12])
        for r in recs:
            r["private_mb"] = priv
        res["rec"] = recs
        res["chunk"] = crec
        res["shallow"] = sorted(k for k, v in kd.items() if v == "shallow")
        sys.stdout.flush()
        sys.stderr.flush()
        try:
            blob = pickle.dumps(res, protocol=pickle.HIGHEST_PROTOCOL)
        except Exception as e:
            blob = pickle.dumps(dict(unsafe=f"{chunk[0][0]}..: the state delta does not pickle ({e!r})", rec=recs, chunk=crec))
        tmp = res_path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(blob)
        os.replace(tmp, res_path)
    except BaseException:
        rc = 1
        try:
            traceback.print_exc()
            sys.stderr.flush()
        except Exception:
            pass
    finally:
        os._exit(rc)


HIST = os.path.expanduser(os.environ.get("OT_BIND_EMIT_HIST", "~/.local/state/bind-emit/type_walls.json"))


def hist_load(out=None, path=None):
    """EMIT-SCHED-1123: type -> last measured emit wall (s): this host's history file, then the previous bind_emit_par.json of this OUT"""
    h = {}
    for f in (path or HIST, os.path.join(os.path.dirname(os.path.abspath(str(out))), "bind_emit_par.json") if out else None):
        try:
            d = json.load(open(f)) if f else {}
        except (OSError, ValueError):
            continue
        if isinstance(d, dict) and isinstance(d.get("per_type"), list):
            d = {r.get("type"): r.get("wall_s") for r in d["per_type"] if isinstance(r, dict)}
        for k, v in (d or {}).items():
            if isinstance(k, str) and isinstance(v, (int, float)):
                h[k] = max(float(v), h.get(k, 0.0))
    return h


def hist_save(recs, path=None):
    """record the per-type walls of this run (newest wins), atomically; never raises"""
    path = path or HIST
    try:
        try:
            d = json.load(open(path))
        except (OSError, ValueError):
            d = {}
        d = d if isinstance(d, dict) and "per_type" not in d else {}
        for r in recs:
            if r.get("type") and isinstance(r.get("wall_s"), (int, float)):
                d[r["type"]] = r["wall_s"]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}"
        with open(tmp, "w") as f:
            json.dump(d, f, indent=0, sort_keys=True)
        os.replace(tmp, path)
    except OSError:
        pass


def weight(B, tn, ps):
    """a rough per-type cost for largest-first scheduling (only order, never results, depends on it)"""
    try:
        m = getattr(B, "members", {}).get(ps[0])
        return len(m) if m is not None else 0
    except Exception:
        return 0


def run(B, out, files, j, rec_path=None, beat=None):
    t0 = time.time()
    try:
        return _run(B, out, files, j, rec_path, beat)
    except ParUnsafe as e:
        raise ParUnsafe(f"{e} (parallel attempt cost {time.time() - t0:.0f} s)") from e


CHUNKS_PER_JOB = 3       # BIND-SPEED-1124: consecutive-type chunks per worker (OT_BIND_EMIT_CHUNKS; 0 = one type per worker, the 11-21 form)


def chunks_per_job():
    try:
        return max(0, int(os.environ.get("OT_BIND_EMIT_CHUNKS", str(CHUNKS_PER_JOB))))
    except ValueError:
        return CHUNKS_PER_JOB


def make_chunks(order, j, est, per_job=None):
    """BIND-SPEED-1124 (S81 c8 11-24: 403 types, J=8, emit 18018 s; the workers spent 63644 of 68906 type-seconds pickling the Binder
    before (snapshot) and after (delta) each ~13 s type, at ~25 GB private memory each).  -> the sorted types cut into CONSECUTIVE runs
    of about equal estimated cost (est: type -> seconds), about per_job runs per worker.  One worker runs one run in sorted order, as the
    serial loop does, and pays one delta; runs stay consecutive so the parent still applies every change in sorted type order."""
    per_job = chunks_per_job() if per_job is None else per_job
    if per_job and j > 12 and delta_slots() and "OT_BIND_EMIT_CHUNKS" not in os.environ:
        per_job = 1          # every chunk pays one ~47 s delta (S81), queued on the slots: at J > 12 one chunk per worker
    if per_job <= 0 or len(order) <= j:
        return [[kv] for kv in order]
    n = min(len(order), j * per_job)
    cost = [max(0.0, float(est(tn))) for tn, _ in order]
    if not sum(cost):
        cost = [1.0] * len(order)
    cap = sum(cost) / n
    out, cur, acc = [], [], 0.0
    for kv, c in zip(order, cost):
        if cur and c >= cap:                     # a type as costly as a whole chunk runs on its own
            out.append(cur)
            cur, acc = [], 0.0
        cur.append(kv)
        acc += c
        if acc >= cap - 1e-9:
            out.append(cur)
            cur, acc = [], 0.0
    if cur:
        out.append(cur)
    return out


def _run(B, out, files, j, rec_path=None, beat=None):
    """Emit every type of B.by_type with j forked workers; on return B and `files` are as after the serial loop.
    Raises ParUnsafe (B untouched, files untouched; type files on disk are rewritten by the serial rerun) or the first type's
    own exception in sorted type order, like the serial loop.
    BIND-SPEED-1124: the snapshot of the Binder is taken ONCE here before the first fork (the children inherit it copy-on-write and
    would each have computed the same bytes), and each worker runs a chunk of consecutive types (make_chunks) with one delta."""
    import gc
    from pathlib import Path
    order = sorted((getattr(B, "_emit_set", None) or B.by_type).items())     # PROBE-ONLY-1123: the emitted subset
    if j <= 1 or len(order) <= 1 or not hasattr(os, "fork"):
        raise ParUnsafe("nothing to parallelise")
    t0 = time.time()
    keep = os.environ.get("OT_BIND_EMIT_PAR_KEEP")       # diagnosis: keep every worker's result (<i>.res pickles) in this directory
    if keep:
        os.makedirs(keep, exist_ok=True)
    work = keep or tempfile.mkdtemp(prefix="bind_emit_par_", dir=os.environ.get("TMPDIR") or None)
    # EMIT-SCHED-1123 (QC V4 l0x / l1b: coll_ftc alone is 3018-3575 s of a 4756-5070 s emit; the next type ~130 s): the types with the
    # longest measured emit go first (history by type name), then the member-count weight; only the order changes, never results
    _h = hist_load(out)
    _known = sorted(v for k, v in _h.items() if k in dict(order))
    _mid = _known[len(_known) // 2] if _known else 1.0
    chunks = make_chunks(order, j, lambda tn: _h.get(tn, _mid))
    ccost = [sum(_h.get(tn, _mid) for tn, _ in c) for c in chunks]
    todo = sorted(range(len(chunks)), key=lambda i: (-ccost[i], -sum(weight(B, tn, ps) for tn, ps in chunks[i]), i))
    live, done = {}, {}
    sys.stdout.flush()
    sys.stderr.flush()
    gc.collect()
    ts = time.time()
    snap = snapshot(B.__dict__, seen={id(B)})
    kd = kinds(snap)
    snap_s = round(time.time() - ts, 2)
    snap_mb = round(_snap_bytes(snap) / 2 ** 20)
    if hasattr(gc, "freeze"):
        gc.freeze()                              # keep the children's GC from dirtying (copying) the parent's pages
    ndone = 0
    try:
        while todo or live:
            while todo and len(live) < j:
                i = todo.pop(0)
                rp, lp = os.path.join(work, f"{i}.res"), os.path.join(work, f"{i}.log")
                pid = os.fork()
                if pid == 0:
                    _child(B, chunks[i], out, rp, lp, snap, kd)
                live[pid] = (i, rp, lp)
            # The bind also owns a concurrent plan-gate child. Collect only
            # workers so the gate's caller can still join its own status.
            if beat is not None:                 # EMIT-HEARTBEAT-1123: progress line from the poll loop (no thread across fork)
                beat.done = ndone
                beat.phase = f"types j={j}, running " + ",".join(sorted(f"{chunks[v[0]][0][0]}+{len(chunks[v[0]]) - 1}"
                                                                         for v in live.values()))[:160]
                beat.beat()
            for pid in live:
                ready, st = os.waitpid(pid, os.WNOHANG)
                if ready:
                    break
            else:
                time.sleep(0.02)
                continue
            i, rp, lp = live.pop(pid)
            done[i] = (st, rp, lp)
            ndone += len(chunks[i])
    finally:
        if hasattr(gc, "unfreeze"):
            gc.unfreeze()
        for pid in list(live):                   # an exception in the parent: do not leave workers behind
            try:
                os.kill(pid, 15)
                os.waitpid(pid, 0)
            except OSError:
                pass
    del snap
    t_join = time.time()
    results, recs, crecs, shallow = [], [], [], set()
    for i in range(len(chunks)):
        st, rp, lp = done[i]
        tn = chunks[i][0][0]
        try:
            log = open(lp, errors="replace").read()
        except OSError:
            log = ""
        if st != 0 or not os.path.isfile(rp):
            _cleanup(work)
            raise ParUnsafe(f"worker of type {tn} died (wait status {st}): {log[-400:]}")
        with open(rp, "rb") as f:
            res = pickle.load(f)
        if "unsafe" in res:
            _cleanup(work)
            raise ParUnsafe(f"{tn}: {res['unsafe']}")
        results.append((tn, res, log))
        recs.extend(res["rec"])
        crecs.append(res["chunk"])
        shallow.update(res.get("shallow", []))
    _cleanup(work)
    t_read = time.time()
    # everything read: apply in sorted type order up to (and including the state of) the first failing type, like the serial loop
    upto, err = [], None
    for tn, res, log in results:
        upto.append((tn, res["ops"]))
        if "exc" in res or "exc_text" in res:
            err = (res.get("exc_type", tn), res)
            break
    apply(B.__dict__, upto)
    t_apply = time.time()
    for tn, res, log in results[:len(upto)]:
        if log:
            sys.stdout.write(log if log.endswith("\n") else log + "\n")
        files.extend(Path(f) for f in res["files"])
    sys.stdout.flush()
    rec = dict(schema="opentallas.bind_emit_par.v1", jobs=j, types=len(order), wall_s=round(time.time() - t0, 1),
               serial_sum_s=round(sum(r["wall_s"] for r in recs), 1), max_private_mb=max([r.get("private_mb") or 0 for r in recs] or [0]),
               shallow_attrs=sorted(shallow), chunks=len(chunks), snap_s=snap_s, snap_mb=snap_mb,
               delta_sum_s=round(sum(c["delta_s"] for c in crecs), 1), head_s=round(ts - t0, 1),
               read_s=round(t_read - t_join, 1), apply_s=round(t_apply - t_read, 1), replay_s=round(time.time() - t_apply, 1),
               per_type=sorted(recs, key=lambda r: -r["wall_s"]), per_chunk=sorted(crecs, key=lambda r: -r["wall_s"]))
    hist_save(rec["per_type"])
    print(f"bind: emit parallel j={j}: {len(order)} types in {len(chunks)} chunks in {rec['wall_s']} s (sum of type walls "
          f"{rec['serial_sum_s']} s, snapshot {snap_s} s / {snap_mb} MB once, deltas {rec['delta_sum_s']} s, "
          f"max worker private {rec['max_private_mb']} MB; head {rec['head_s']} s, read {rec['read_s']} s, apply {rec['apply_s']} s, "
          f"replay {rec['replay_s']} s)", flush=True)
    try:
        p = rec_path or os.environ.get("OT_BIND_EMIT_PAR_REC") or str(Path(out).parent / "bind_emit_par.json")
        Path(p).write_text(json.dumps(rec, indent=1) + "\n")
    except OSError:
        pass
    if err is not None:
        tn, res = err
        if "exc" in res:
            raise res["exc"]
        raise RuntimeError(f"emit of type {tn} failed in its worker:\n{res['exc_text']}")
    return rec


def _snap_bytes(snap):
    n = 0
    for s in snap.values():
        if s[0] == "deep":
            n += len(s[1])
        elif s[0] == "obj":
            n += _snap_bytes(s[2])
    return n


def _cleanup(work):
    if os.environ.get("OT_BIND_EMIT_PAR_KEEP"):
        return
    try:
        for f in os.listdir(work):
            os.unlink(os.path.join(work, f))
        os.rmdir(work)
    except OSError:
        pass
