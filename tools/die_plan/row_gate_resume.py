"""GATE-RESUME (12-08, OWNER "resume never restart"): step checkpoints for row_gate.

A gate that stops at any step is run again with the SAME command and the same --out and continues from the last good step, in the
ordinary-fork and the --cow form.  Steps: apply -> normalize -> g0 -> elab -> bind, and pre (off g0).  OUT/ckpt/<step>/ holds what the
step changed in the die tree and in OUT, and the ROW-READY facts it produced.

A checkpoint is used only when (1) every input of the step and of all steps before it has the same hash (source tree, base plan,
as-built, rows and the files they name, row meta, tool tree, bind env, the options), (2) the checkpoint it follows is the very one it
was made from, and (3) every stored file still has its recorded sha256.  Anything else: it and every step after it are run again.
Only a step that succeeded is stored.  Memory options (--mem, --bind-mem) and job / thread counts are not inputs: raise them and resume.

NOT tracked: a file that a tool reads from outside the source tree, the rt snapshot and the paths named by rows, row sources, plans,
options and env values.  After changing such a file use --rerun-from STEP (or --rerun-from apply for everything)."""
import contextlib
import fcntl
import gzip
import hashlib
import json
import os
import re
import shutil
import stat
from pathlib import Path

VERSION = 1
CKPT = "ckpt"
LOCK = "GATE.lock"
LOCKED_ENV = "OT_ROW_GATE_LOCKED"
STEPS = ("apply", "normalize", "g0", "pre", "elab", "bind")
PARENT = dict(apply=None, normalize="apply", g0="normalize", pre="g0", elab="g0", bind="elab")
INDEX = "tree.index.json.gz"
# gate outputs in OUT that an earlier attempt may have left: moved to OUT/prev before a run, so no step can read a stale one
OUTPUTS = ("ROW-READY.json", "work", "bind", "g0", "tables", "pair_regen", "bind_inputs", "normalize_plan.json", "tap_derive.json",
           "tap_reach.json", "collector_reattach.json", "widen_check.json", "widen_reattach.json", "pre.json", "pre_advisory.json",
           "pre_gendry.json", "latency.json", "plan.json", "ROW-WRITES.json")
# OUT entries that are never part of a step's result
NOT_RESULT = ("tree", "launch", "launch.lock", CKPT, "prev", "inputs", LOCK, "GATE-FORK.json", "PREFLIGHT.json", "ROW-READY.json",
              "logs/gate.log", ".cow-upper", ".cow-work", ".cow-ledger", ".pre-base", ".pre-base-findings", ".ot-action")
PRE_FILES = ("pre.json", "logs/pre.log")
BESIDE_PRE = PRE_FILES + ("pre_advisory.json", "logs/pre_advisory.log")
NOISE = re.compile(r"(\.(log|out|err|pid|lock|exit|status|tmp|pyc)$)|(^nohup)")
# process bookkeeping and resource knobs: not inputs of a result
ENV_DROP = re.compile(r"^(OT_HEAVY_|OT_RUN_|OT_LANE$|OT_JOB|OT_TICKET|OT_ACTION_|OT_CAS_|OT_STORE$|OT_DECLARED_|OT_BUILD_HASH_CACHE$|OT_PUSH_|"
                      r"OT_TOOLSTALE_RT$|OT_RT_CURRENT$|OT_SCRATCH$|OT_ROW_GATE_|OT_PRE_|OT_HUB|OT_STATUS|OT_VL_JCAP|OT_DIE_MEM_|OT_STOP_|OT_SPILL_|OT_TAR_|"
                      r"OT_GUARD_EXTRA_COORDS$)"
                      r"|(_J|_JOBS|_JMAX|_THREADS|_MEM_GB)$")
ENV_READ = re.compile(r"""(?:environ(?:\.get\(|\.pop\(|\[)|getenv\()\s*["']([A-Za-z_][A-Za-z0-9_]*)["']""")
ABS_LITERAL = re.compile(r"(?<![\w.}-])/[\w.@+=-]+(?:/[\w.@+=-]+)+")
CONTENT_MAX = 64 << 20
DIR_CONTENT_MAX = 40000


def enabled(environ=None):
    return (os.environ if environ is None else environ).get("OT_ROW_GATE_RESUME", "1") != "0"


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


# ------------------------------------------------------------------ one gate per --out
@contextlib.contextmanager
def gate_lock(out):
    """-> True while this process (or the gate process that started it) holds OUT; False when another gate is running there"""
    out = Path(out).resolve()
    if os.environ.get(LOCKED_ENV) == str(out):
        yield True
        return
    out.mkdir(parents=True, exist_ok=True)
    fd = os.open(out / LOCK, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            yield False
            return
        os.environ[LOCKED_ENV] = str(out)
        try:
            yield True
        finally:
            os.environ.pop(LOCKED_ENV, None)
    finally:
        os.close(fd)


# ------------------------------------------------------------------ removing the gate's own leftovers
def remove_own(path):
    """remove a file or directory of this gate dir; read-only and mode-000 directories (overlay work) are opened first.  Links are
    removed, never followed."""
    path = Path(path)
    if path.is_symlink() or path.is_file():
        path.unlink()
        return
    if not path.is_dir():
        return
    todo = [str(path)]
    while todo:
        d = todo.pop()
        st = os.lstat(d)
        if st.st_mode & 0o700 != 0o700:
            os.chmod(d, stat.S_IMODE(st.st_mode) | 0o700)
        with os.scandir(d) as it:
            todo += [e.path for e in it if e.is_dir(follow_symlinks=False)]
    shutil.rmtree(path)


def rotate_outputs(out):
    """move the outputs of an earlier attempt to OUT/prev (only the last attempt is kept); an old ROW-READY never stays visible"""
    out = Path(out)
    names = list(OUTPUTS)
    try:
        carried = json.loads((out / "ROW-READY.json").read_text())["plan"]["inputs_carried"]
        names += [r for r in carried if not Path(r).is_absolute() and ".." not in Path(r).parts]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    if (out / "logs").is_dir():
        names += [f"logs/{p.name}" for p in (out / "logs").iterdir() if p.name != "gate.log"]
    names = [n for n in dict.fromkeys(names) if os.path.lexists(out / n)]
    if not names:
        return []
    remove_own(out / "prev")
    for n in names:
        if not os.path.lexists(out / n):          # moved with its parent
            continue
        dst = out / "prev" / n
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.rename(out / n, dst)
    return names


# ------------------------------------------------------------------ input identities
def scan(root, skip=()):
    """{rel: record} of everything under root (links not followed); record = ["d"] | ["l", target] | ["f", size, mtime_ns, ctime_ns, mode]"""
    out, todo = {}, [("", str(root))]
    while todo:
        pre, d = todo.pop()
        try:
            with os.scandir(d) as it:
                entries = list(it)
        except FileNotFoundError:
            continue
        for e in entries:
            rel = pre + e.name
            if rel in skip or e.name == "__pycache__":
                continue
            try:
                if e.is_symlink():
                    out[rel] = ["l", os.readlink(e.path)]
                elif e.is_dir(follow_symlinks=False):
                    out[rel] = ["d"]
                    todo.append((rel + "/", e.path))
                elif e.is_file(follow_symlinks=False):
                    s = e.stat(follow_symlinks=False)
                    out[rel] = ["f", s.st_size, s.st_mtime_ns, s.st_ctime_ns, stat.S_IMODE(s.st_mode)]
            except FileNotFoundError:
                continue
    return out


def tree_identity(src):
    """the source tree by name, size, mtime and link text (not by a manifest, which an edited tree keeps)"""
    return digest(sorted((r, v[:3] if v[0] == "f" else v) for r, v in scan(src).items() if v[0] != "d" and not r.endswith(".pyc")))


def file_identity(p):
    s = os.stat(p)
    return _sha(p) if s.st_size <= CONTENT_MAX else f"stat:{s.st_size}:{s.st_mtime_ns}"


def path_files(p, out=None):
    """{name: identity} of a path a row, plan, option or env value names.  A directory: its files, without logs, caches and gate dirs."""
    p = Path(p)
    try:
        if p.is_file():
            return {"": file_identity(p)}
        if not p.is_dir() or len(p.resolve().parts) < 4:
            return {"": "dir" if p.is_dir() else "absent"}
        res, n = {}, 0
        for d, dirs, files in os.walk(p):
            keep = []
            for x in dirs:
                q = Path(d, x)
                if x in ("__pycache__", ".git") or (out and q.resolve() == Path(out).resolve()):
                    continue
                if any((q / m).exists() for m in ("ROW-READY.json", "PREFLIGHT.json", CKPT, "GATE-FORK.json")):
                    continue
                keep.append(x)
            dirs[:] = keep
            for f in files:
                q = os.path.join(d, f)
                if NOISE.search(f) or not os.path.isfile(q):
                    continue
                n += 1
                s = os.stat(q)
                res[os.path.relpath(q, p)] = file_identity(q) if n <= DIR_CONTENT_MAX and s.st_size <= 8 << 20 else f"stat:{s.st_size}:{s.st_mtime_ns}"
        return res
    except OSError as e:
        return {"": f"unreadable:{type(e).__name__}"}


def json_paths(p):
    """absolute paths named by string values of a JSON file that exist as files (views and tables a plan points at)"""
    try:
        todo = [json.loads(Path(p).read_text())]
    except (OSError, ValueError, UnicodeDecodeError):
        return []
    found = set()
    while todo:
        v = todo.pop()
        if isinstance(v, dict):
            todo.extend(v.values())
        elif isinstance(v, list):
            todo.extend(v)
        elif isinstance(v, str) and v.startswith("/") and 8 < len(v) < 1024 and "\n" not in v:
            found.add(v)
    return sorted(x for x in found if os.path.isfile(x))


def _within(p, roots):
    p = os.path.realpath(p)
    return any(p == r or p.startswith(r + os.sep) for r in roots)


def script_autopilot_dir(path):
    """The sibling import directory used by die-plan scripts from a separate runtime release."""
    die_plan = Path(path).resolve().parent
    autopilot = die_plan.parent / "autopilot"
    if die_plan.name == "die_plan" and die_plan.parent.name == "tools" and autopilot.is_dir():
        return autopilot
    return None


def row_inputs(specs, src, rt, out):
    """-> ({label: {name: identity}}, env names the row sources read).  The row files, the python files beside each row script, the
    paths in its arguments and source text, and the files that JSON rows name."""
    comps, env_names = {}, set()
    covered = [os.path.realpath(src), os.path.realpath(rt)]
    for i, s in enumerate(specs):
        comps[f"row{i}"] = {"": digest([s["kind"], s.get("args"), s["path"], s.get("base")])}
        for k in ("path", "base"):
            if s.get(k):
                comps[f"row{i}.{k}"] = path_files(s[k])
        named = set()
        if s["kind"] == "script":
            if not _within(Path(s["path"]).parent, covered[1:]):          # (rt scripts: in the tool tree identity)
                comps[f"row{i}.siblings"] = {f.name: path_files(f)[""] for f in sorted(Path(s["path"]).parent.glob("*.py"))}
                if autopilot := script_autopilot_dir(s["path"]):
                    comps[f"row{i}.autopilot"] = path_files(autopilot, out)
            try:
                text = Path(s["path"]).read_text(errors="replace")
            except OSError:
                text = ""
            env_names |= set(ENV_READ.findall(text))
            named |= {x for x in ABS_LITERAL.findall(text) if os.path.isfile(x)}
            named |= set(ABS_LITERAL.findall(s.get("args") or ""))
        else:
            for k in ("path", "base"):
                if s.get(k):
                    named |= set(json_paths(s[k]))
        for q in sorted(named):
            if os.path.exists(q) and not _within(q, covered + [os.path.realpath(out)]) and not q.startswith(("/usr/", "/proc/", "/dev/", "/etc/")):
                comps[f"row{i}.names.{q}"] = path_files(q, out)
    return comps, env_names


def env_inputs(bind_env, option_env, row_env_names, environ, out):
    """the env the steps see: the die bind env, --env, exported OT_* and the names a row source reads; paths in the values by content"""
    env = {k: str(v) for k, v in environ.items() if k.startswith("OT_") or k in row_env_names}
    env.update({k: str(v) for k, v in bind_env.items() if not k.startswith("_")})
    env.update(dict(str(kv).partition("=")[::2] for kv in option_env or []))
    comps = {}
    for k, v in sorted(env.items()):
        if ENV_DROP.search(k):
            continue
        comps[f"env.{k}"] = {"": v}
        if v.startswith("/") and os.path.exists(v) and not os.path.realpath(v).startswith(os.path.realpath(out) + os.sep):
            comps[f"env.{k}.content"] = path_files(v, out)
    return comps


def tool_identity(rt, here):
    """content of the tool trees the gate runs from"""
    res = {}
    for label, d in (("rt.tools", Path(rt) / "tools"), ("rt.common_flow", Path(rt) / "physical" / "common_flow"), ("gate.tools", Path(here).parent)):
        if label == "gate.tools" and os.path.realpath(d) == os.path.realpath(Path(rt) / "tools"):
            continue
        res[label] = {"": digest(sorted((r, file_identity(d / r) if v[0] == "f" else v) for r, v in scan(d).items()
                                        if v[0] != "d" and not r.endswith(".pyc")))} if d.is_dir() else {"": "absent"}
    return res


def changed_inputs(old, new, after=None):
    """names of the inputs that differ.  A file inside a named directory that appeared during the step itself (a row writing a receipt
    beside its inputs) and is unchanged since is not a change."""
    res = []
    for label in sorted(set(old) | set(new)):
        a, b = old.get(label), new.get(label)
        if a == b:
            continue
        if isinstance(a, dict) and isinstance(b, dict):
            made = (after or {}).get(label) or {}
            b = {k: v for k, v in b.items() if k in a or made.get(k) != v}
            if a == b:
                continue
        res.append(label)
    return res


# ------------------------------------------------------------------ writing into an owned tree
@contextlib.contextmanager
def _writable_parent(root, path):
    """make path's parent exist and be writable for one change; refuses a parent that leaves root"""
    root = Path(root).resolve()
    parent = Path(path).parent
    probe = parent
    while not os.path.lexists(probe):
        probe = probe.parent
    r = probe.resolve()
    if r != root and not r.is_relative_to(root):
        raise ValueError(f"restore path leaves {root}: {path}")
    missing = []
    q = parent
    while not os.path.lexists(q):
        missing.append(q)
        q = q.parent
    opened = []
    for d in [q]:
        m = stat.S_IMODE(os.stat(d).st_mode)
        if not m & stat.S_IWUSR:
            os.chmod(d, m | stat.S_IWUSR)
            opened.append((d, m))
    for d in reversed(missing):
        os.mkdir(d)
    try:
        yield
    finally:
        for d, m in opened:
            os.chmod(d, m)


def _put(root, rel, kind, source=None, target=None):
    """replace root/rel by a copy of `source` or a link to `target`; never writes through a link or a shared inode"""
    dst = Path(root) / rel
    with _writable_parent(root, dst):
        if dst.is_symlink() or dst.is_file():
            dst.unlink()
        elif dst.is_dir() and kind != "d":
            remove_own(dst)
        if kind == "d":
            if not dst.is_dir():
                dst.mkdir()
        elif kind == "l":
            os.symlink(target, dst)
        else:
            shutil.copy2(source, dst)


def _delete(root, rel):
    p = Path(root) / rel
    if not os.path.lexists(p):
        return
    with _writable_parent(root, p):
        if p.is_dir() and not p.is_symlink():
            remove_own(p)
        else:
            p.unlink()


def delta(before, after):
    changed = sorted(r for r, v in after.items() if before.get(r) != v and not (v[0] == "d" and before.get(r, [""])[0] == "d"))
    deleted = sorted(r for r in before if r not in after)
    return changed, deleted


# ------------------------------------------------------------------ the store
class Store:
    def __init__(self, out, tree, on=True, log=print):
        self.out, self.tree = Path(out), Path(tree)
        self.dir = self.out / CKPT
        self.on, self.log = on, log
        self.inputs, self.ok, self.restored, self.rerun = {}, {}, [], {}

    # fork index (ordinary fork only: a --cow tree is a new, empty overlay on every run)
    def write_index(self, src_id):
        if not self.on:
            return
        try:
            self.dir.mkdir(parents=True, exist_ok=True)
            tmp = self.dir / (INDEX + ".tmp")
            with gzip.open(tmp, "wt", compresslevel=1) as f:
                json.dump(dict(src=src_id, tree=scan(self.tree, skip=(".fork.json",))), f)
            os.replace(tmp, self.dir / INDEX)
        except (OSError, ValueError) as e:
            self.disable(f"no fork index: {e}")

    def read_index(self):
        try:
            with gzip.open(self.dir / INDEX, "rt") as f:
                j = json.load(f)
            return j if isinstance(j.get("tree"), dict) else None
        except (OSError, ValueError, EOFError, AttributeError):
            return None

    def revert(self, src, src_id):
        """put a kept ordinary fork back to its state right after the fork -> True; False = it cannot be, fork again"""
        j = self.read_index()
        if j is None or j.get("src") != src_id:
            return False
        want = j["tree"]
        try:
            changed, gone = delta(want, scan(self.tree, skip=(".fork.json",)))
            for rel in sorted((r for r in changed if r not in want), key=len, reverse=True):
                _delete(self.tree, rel)
            for rel in sorted([r for r in changed if r in want] + gone, key=len):
                v = want[rel]
                if v[0] == "f":
                    s = Path(src) / rel
                    if s.is_symlink() or not s.is_file() or s.stat().st_size != v[1]:
                        return False
                    _put(self.tree, rel, "f", source=s)
                    os.chmod(self.tree / rel, v[4])
                else:
                    _put(self.tree, rel, v[0], target=v[1] if v[0] == "l" else None)
        except (OSError, ValueError) as e:
            self.log(f"row_gate: RESUME fork could not be reverted: {e}")
            return False
        self.write_index(src_id)
        return True

    def disable(self, why):
        if self.on:
            self.log(f"row_gate: RESUME checkpoints off: {why}")
        self.on = False

    def drop(self, *steps):
        """remove these steps and every step after them"""
        todo = set(steps)
        for s in STEPS:
            if PARENT[s] in todo:
                todo.add(s)
        for s in todo:
            self.ok.pop(s, None)
            for p in (self.dir / s, self.dir / (s + ".tmp")):
                if os.path.lexists(p):
                    remove_own(p)

    def _key(self, step):
        up = PARENT[step]
        return digest([VERSION, step, self.ok.get(up) if up else None])

    def _read(self, step):
        """the stored record when it is whole: CKPT.json self digest and every stored file's size and sha256 -> (record, why)"""
        d = self.dir / step
        try:
            rec = json.loads((d / "CKPT.json").read_text())
            body = {k: v for k, v in rec.items() if k != "digest"}
            if rec.get("digest") != digest(body) or rec.get("step") != step:
                return None, "checkpoint record is damaged"
            for area in ("tree", "out"):
                for rel, v in rec[area]["put"].items():
                    if v[0] == "f":
                        q = d / area / rel
                        if not q.is_file() or q.stat().st_size != v[1] or _sha(q) != v[2]:
                            return None, f"stored file {area}/{rel} is missing or damaged"
        except FileNotFoundError:
            return None, None
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            return None, "checkpoint record is unreadable"
        return rec, None

    def restore(self, step, inputs):
        """-> the step's saved state after putting its files back, or None (run the step).  `inputs` = this step's own inputs now."""
        self.inputs[step] = inputs
        if not self.on:
            return None
        up = PARENT[step]
        why = None
        if up and up not in self.ok:
            rec = None
            why = f"{up} runs again" if (self.dir / step).exists() else None
        else:
            rec, why = self._read(step)
        if rec is not None:
            diff = changed_inputs(rec["inputs"], inputs, rec.get("inputs_after"))
            if diff:
                rec, why = None, "changed input(s): " + ", ".join(diff[:6]) + (f" (+{len(diff) - 6})" if len(diff) > 6 else "")
            elif rec["key"] != self._key(step):
                rec, why = None, "made from an older earlier step"
        if rec is None:
            if why:
                self.rerun[step] = why
                self.log(f"row_gate: RESUME step {step} runs again: {why}")
            self.drop(step)
            return None
        d = self.dir / step
        try:
            for area, root in (("tree", self.tree), ("out", self.out)):
                for rel in rec[area]["deleted"]:
                    _delete(root, rel)
                for rel, v in sorted(rec[area]["put"].items(), key=lambda kv: len(kv[0])):
                    _put(root, rel, v[0], source=d / area / rel, target=v[1] if v[0] == "l" else None)
        except (OSError, ValueError) as e:
            # the tree is now half restored: stop here (never go on); the next run starts from a clean tree and runs this step
            self.drop(step)
            raise SystemExit(f"row_gate: RESUME step {step} could not be restored ({e}); its checkpoint is removed, run the same command again")
        self.ok[step] = rec["digest"]
        self.restored.append(step)
        self.log(f"row_gate: RESUME step {step} restored from its checkpoint ({rec['made']}), not run again")
        return rec["state"]

    def begin(self, tree=True, files=None):
        """the state before a step runs"""
        if not self.on:
            return None
        return dict(tree=scan(self.tree, skip=(".fork.json",)) if tree else None,
                    out=None if files else scan(self.out, skip=NOT_RESULT), files=files)

    def save(self, step, mark, state, made, inputs_after=None, exclude=()):
        """store a step that SUCCEEDED.  Never fails the gate: any error leaves the step without a checkpoint."""
        if not self.on or mark is None or (PARENT[step] and PARENT[step] not in self.ok):
            return False
        d, tmp = self.dir / step, self.dir / (step + ".tmp")
        try:
            self.drop(step)
            tmp.mkdir(parents=True)
            areas = {}
            for area, root in (("tree", self.tree), ("out", self.out)):
                put, deleted = {}, []
                if area == "out" and mark["files"]:
                    after = {}
                    for rel in mark["files"]:
                        if (root / rel).is_file():
                            after[rel] = ["f"]
                    changed = sorted(after)
                elif mark[area] is None:
                    after, changed = {}, []
                else:
                    after = scan(root, skip=(".fork.json",) if area == "tree" else NOT_RESULT)
                    changed, deleted = delta(mark[area], after)
                    if area == "out":
                        changed = [r for r in changed if r not in exclude and not r.endswith((".out", ".pid", ".sh"))]
                        deleted = [r for r in deleted if r not in exclude]
                for rel in changed:
                    kind = after[rel][0]
                    if kind == "f":
                        q = tmp / area / rel
                        q.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(root / rel, q)
                        shutil.copystat(root / rel, q)
                        os.chmod(q, stat.S_IMODE(os.stat(q).st_mode) | stat.S_IRUSR)
                        put[rel] = ["f", q.stat().st_size, _sha(q)]
                    else:
                        put[rel] = [kind] + ([after[rel][1]] if kind == "l" else [])
                areas[area] = dict(put=put, deleted=deleted)
            rec = dict(step=step, key=self._key(step), inputs=self.inputs.get(step) or {}, inputs_after=inputs_after, state=state,
                       made=made, **areas)
            rec = json.loads(json.dumps(rec, default=str))
            rec["digest"] = digest(rec)
            (tmp / "CKPT.json").write_text(json.dumps(rec))
            os.replace(tmp, d)
        except (OSError, ValueError, TypeError) as e:
            self.log(f"row_gate: RESUME step {step} has no checkpoint: {type(e).__name__}: {str(e)[:300]}")
            with contextlib.suppress(OSError):
                remove_own(tmp)
            return False
        self.ok[step] = rec["digest"]
        return True

    def discard(self):
        """a READY gate needs no checkpoints"""
        with contextlib.suppress(OSError):
            if os.path.lexists(self.dir):
                remove_own(self.dir)
