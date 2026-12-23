"""Mount a sealed die source as the read-only lower of a terminal row gate."""
import json
import os
from pathlib import Path
import pwd
import grp
import runpy
import shlex
import shutil
import stat
import hashlib
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate_resume as RZ  # noqa: E402


INNER = "OT_ROW_GATE_COW_TREE"
LEDGER = "OT_ROW_GATE_COW_LEDGER"
SHARED_PRE_CACHE = Path("/srv/opentallas-scratch2/claude/.cache/pre-base")
SHARED_PRE_SLOTS = Path("/tmp/ot-pre-slots")


def publish_pre_baselines(pending, shared):
    """Persist completed baseline facts after leaving the read-only COW namespace."""
    from pre_diff import completed_findings, context_key, write_record

    for path in pending.glob("*.json"):
        try:
            record = json.loads(path.read_text())
            context = record.get("context")
            if (isinstance(context, dict) and context.get("launch")
                    and record.get("key") == path.stem == context_key(context)
                    and completed_findings(record.get("result"), record.get("fails"))):
                write_record(shared / path.name, record, publish=True)
        except (OSError, ValueError, AttributeError):
            continue


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_extra(specs, src):
    """--extra-ro REL=ABS[:SHA256] -> [{rel, path, sha256}].  A file outside the sealed source (an as-built, a landing sidecar) that the gate
    reads at REL inside the tree: it is mounted read-only into the overlay, nothing is copied, the lower tree is not touched.
    Refused: a REL that is absolute / climbs out / already exists in the source (it would shadow a sealed file) / is listed twice, an ABS that is
    not an existing regular file (a symlink is not one), a pinned SHA256 that differs from the file."""
    src = Path(src)
    out, seen = [], set()
    for spec in specs or []:
        rel, sep, rest = str(spec).partition("=")
        if not sep or not rel or not rest:
            raise ValueError(f"--extra-ro needs REL=ABSOLUTE_PATH[:SHA256]: {spec!r}")
        path, _, pin = rest.partition(":")
        r = Path(rel)
        if r.is_absolute() or ".." in r.parts or rel.endswith("/"):
            raise ValueError(f"--extra-ro REL must be a relative path inside the tree: {rel}")
        if rel in seen:
            raise ValueError(f"--extra-ro lists {rel} twice")
        seen.add(rel)
        if os.path.lexists(src / r):
            raise ValueError(f"--extra-ro {rel} already exists in the sealed source: it would shadow a sealed file")
        p = Path(path)
        if not p.is_absolute() or p.is_symlink() or not p.is_file():
            raise ValueError(f"--extra-ro {rel}: {path} is not an existing regular file (absolute path, no symlink)")
        digest = _sha256(p)
        if pin and pin != digest:
            raise ValueError(f"--extra-ro {rel}: sha256 {digest} differs from the pinned {pin}")
        out.append(dict(rel=rel, path=str(p), sha256=digest))
    return out


def root_mounts(environ=None):
    """the namespace root: the whole host read-only, or -- when the gate runs as a DECLARED action (tools/fleet/ot_action.py --declared,
    OT_DECLARED_INPUTS) -- only the system, ~/.local and the declared paths, so an undeclared read fails instead of going unkeyed (TOOL-CAS)"""
    env = os.environ if environ is None else environ
    try:
        declared = json.loads(env.get("OT_DECLARED_INPUTS") or "null")
    except ValueError:
        declared = None
    if not isinstance(declared, list):
        return ["--ro-bind", "/", "/"]
    home = os.path.expanduser("~")
    m = ["--proc", "/proc"]
    for d in ("/usr", "/bin", "/sbin", "/lib", "/lib32", "/lib64", "/libx32", "/etc", "/opt", "/sys", "/snap", "/var/lib", home + "/.local"):
        m += ["--ro-bind-try", d, d]
    for d in ("/var/tmp", home + "/.cache"):
        m += ["--bind-try", d, d]
    for d in declared:
        if isinstance(d, str) and d.startswith("/"):
            m += ["--ro-bind", d, d]
    return m


def gid_wrap(src, argv, *, gid=None, uid=None, which=shutil.which):
    """TOOLFIX 12-23 (COORD, repro on epyc8): bwrap --unshare-user maps only the process's PRIMARY gid.  Started under `sg docker` (gid 109) on a source tree of gid 1000,
    every directory copy-up fails with Errno 75 deep inside the gate.  -> argv unchanged when the gids agree; when they differ and the tree's group is the user's OWN login
    group, `sg <group> -c '<argv>'`; otherwise ValueError naming both gids (stop at once, before anything is built)."""
    gid = os.getgid() if gid is None else gid
    uid = os.getuid() if uid is None else uid
    want = os.stat(src).st_gid
    if gid == want:
        return list(argv)
    login = pwd.getpwuid(uid).pw_gid
    if want == login and which("sg"):
        return ["sg", grp.getgrgid(want).gr_name, "-c", shlex.join(argv)]
    raise ValueError(f"copy-on-write: this process runs with primary gid {gid} but the source tree {src} has gid {want}: bwrap --unshare-user maps only the primary gid, "
                     f"so every copy-up would fail with Errno 75; start it with gid {want} (e.g. `sg {want} -c ...`, only possible when {want} is your own login group)"
                     + ("" if want == login else f" (it is not: your login gid is {login})"))


def run(argv, src, out, ledger=None, extras=()):
    """Invoke the same gate in a private mount namespace with writable OUT."""
    bwrap = shutil.which("bwrap")
    if not bwrap:
        raise ValueError("bwrap with kernel overlay support is required")
    if out == src or out.is_relative_to(src) or src.is_relative_to(out):
        raise ValueError("source and output trees overlap")
    if ledger:
        ledger = Path(ledger).resolve()
        if ledger == src or ledger.is_relative_to(src):
            raise ValueError("ledger must not write into the sealed source")
    gid_wrap(src, ["true"])                              # a gid that cannot be mapped stops here, before anything is created under OUT
    out.mkdir(parents=True, exist_ok=True)
    if RZ.enabled() and (out / RZ.CKPT).is_dir():
        # GATE-RESUME: an earlier attempt with checkpoints.  The new overlay is empty; the checkpoints put back what the good steps
        # wrote.  The caller holds OUT/GATE.lock, so no gate is running here.
        view = out / "tree"
        if view.is_symlink() or (view.is_dir() and any(view.iterdir())):
            raise ValueError(f"{view} holds a materialized fork (an ordinary-fork gate used this directory): use a new --out for --cow")
        for p in ("tree", "launch", ".cow-upper", ".cow-work", ".cow-ledger", ".pre-base", ".pre-base-findings"):
            if os.path.lexists(out / p):
                RZ.remove_own(out / p)
        RZ.rotate_outputs(out)
    for p in ("tree", "launch", "ROW-READY.json", ".cow-upper", ".cow-work", ".pre-base", ".pre-base-findings"):
        if os.path.lexists(out / p):
            raise ValueError(f"copy-on-write requires a new attempt directory ({out / p} exists)")
    if RZ.enabled():
        (out / RZ.CKPT).mkdir(exist_ok=True)
    upper, work = out / ".cow-upper", out / ".cow-work"
    view, cache = out / "tree", out / ".pre-base"
    for d in (upper, work, view, cache):
        d.mkdir()
    # Keep host-wide PRE admission even though this process gets a private
    # /tmp. The rest of the host remains read-only inside the namespace.
    if SHARED_PRE_SLOTS.is_symlink():
        raise ValueError(f"shared PRE slot directory is a symlink: {SHARED_PRE_SLOTS}")
    SHARED_PRE_SLOTS.mkdir(mode=0o1777, parents=True, exist_ok=True)
    mounts = ["--bind", str(SHARED_PRE_SLOTS), str(SHARED_PRE_SLOTS),
              "--bind", str(out), str(out)]
    if SHARED_PRE_CACHE.is_dir():
        # Read existing base findings and launch trees without permitting a
        # scoped row script to mutate the common cache.
        mounts += ["--overlay-src", str(SHARED_PRE_CACHE), "--tmp-overlay", str(cache)]
    extra_mounts = []
    for e in extras:                                      # read-only files at a path inside the tree: the mount point is made in the upper layer
        extra_mounts += ["--ro-bind", e["path"], str(view / e["rel"])]
    cmd = gid_wrap(src, [
            bwrap, "--unshare-user", "--die-with-parent", *root_mounts(),
            "--dev-bind", "/dev", "/dev", "--tmpfs", "/tmp", *mounts,
            "--overlay-src", str(src), "--overlay", str(upper), str(work), str(view), *extra_mounts,
            "--setenv", INNER, str(view), "--setenv", "OT_PRE_BASE_CACHE", str(cache),
            "--setenv", "OT_PRE_BASE_PENDING", str(out / ".pre-base-findings"),
            "--setenv", "OT_PRE_SLOT_DIR", str(SHARED_PRE_SLOTS),
            "--setenv", LEDGER, str(out / ".cow-ledger"),
            sys.executable, "-I", *argv,
        ])
    try:
        rc = subprocess.run(cmd).returncode
    finally:
        # The mount lives only in bwrap. Remove its empty placeholder so the
        # ordinary gate cannot mistake it for an already materialized fork.
        view.rmdir()
    publish_pre_baselines(out / ".pre-base-findings", SHARED_PRE_CACHE)
    if ledger:
        for record in (out / ".cow-ledger").glob("*.json"):
            ledger.mkdir(parents=True, exist_ok=True)
            tmp = ledger / f".{record.name}.{os.getpid()}"
            shutil.copyfile(record, tmp)
            tmp.replace(ledger / record.name)
    return rc


def light_choice(src, rt, types, keep, env=None):
    """P-POSTPUBLISH-DISK (FLEET-OPS-R4 11-26): the light fork.  A gate that only needs to READ a sealed source runs in the kernel overlay
    (sparse upper = only the files the gate writes) instead of a full private copy (about 60 GB per run).  -> (use_cow, reason).
    Any doubt falls back to the ordinary ot-tree-fork copy; light never turns a gate into NOT-READY by itself."""
    env = os.environ if env is None else env
    if types == "all":
        return False, "whole-die gate needs --cow with R8 pins (explicit)"
    if keep:
        return False, "--keep-tree/--keep-fork needs a materialized fork"
    if not shutil.which("bwrap"):
        return False, "no bwrap"
    yosys = env.get("OT_BIND_YOSYS")
    if not yosys or not shutil.which(yosys, path=env.get("PATH")):
        return False, "no OT_BIND_YOSYS executable pin (Docker cannot see the overlay)"
    try:
        fleet = runpy.run_path(str(Path(rt) / "tools/fleet/ot-tree-fork"))
        ident = fleet["src_identity"](str(src))
    except Exception as e:  # noqa: BLE001
        return False, f"source identity unreadable: {e}"
    if not ident.get("src_manifest_hash") or not ident.get("src_sealed"):
        return False, "source is not an immutable sealed manifest tree"
    if (Path(src) / ".fork.json").exists():          # P-FORK-QUEUE-TIMEOUT (COORD 11-29): a published fork (root read-only, every listed file
        why = fleet["same_manifest"](str(src), ident["src_manifest_hash"])   # read-only and present) is as immutable as a snap: gates of
        if why:                                       # the same base share it through the overlay instead of queueing for a full fork
            return False, f"source is a fork that is not sealed read-only ({why})"
    return True, "bwrap-overlay"


def mounted(out):
    view = out / "tree"
    if os.environ.get(INNER) != str(view):
        return False
    if not view.is_mount():
        raise ValueError("copy-on-write tree is not an isolated mount")
    return True


def prepare(src, tree, rt, base, asbuilt, lane, table_paths, extras=()):
    """Enforce stock source/link rules and prepare the known writable paths."""
    fleet = runpy.run_path(str(Path(rt) / "tools/fleet/ot-tree-fork"))
    identity = fleet["src_identity"](str(src))
    digest = identity.get("src_manifest_hash")
    if not digest or not identity["src_sealed"]:      # a fork is accepted when sealed: same_manifest below checks every file read-only
        raise ValueError("copy-on-write requires an immutable sealed source tree")
    why = fleet["same_manifest"](str(src), digest)
    if why:
        raise ValueError(f"sealed source verification failed: {why}")
    for e in extras:                                      # prove inside the gate that the mounted file is the file that was named
        view = Path(tree) / e["rel"]
        if not view.is_file() or _sha256(view) != e["sha256"]:
            raise ValueError(f"extra read-only file {e['rel']} is not in the tree with sha256 {e['sha256']}")
    inventory = fleet["plan"](str(src), str(tree))
    if inventory["refused"] or inventory["specials"]:
        problems = inventory["refused"] + inventory["specials"]
        raise ValueError(f"copy-on-write refused source entries: {problems[:4]}")

    def owned(path):
        path = Path(path)
        if not path.resolve().is_relative_to(tree):
            raise ValueError(f"copy-on-write path leaves scoped tree: {path}")
        return path

    def allow_write(path):
        path = owned(path)
        path.chmod(path.stat().st_mode | stat.S_IWUSR)

    # Sealed inputs frequently have read-only directories. Only parents of
    # writes used by the gate need metadata copy-up. Absolute internal links
    # are rewritten to the same relative destinations as the normal fork.
    allow_write(tree)
    for rel, expected in inventory["links"]:
        link = tree / rel
        if os.readlink(link) != expected:
            allow_write(link.parent)
            link.unlink()
            link.symlink_to(expected)
    for path in (tree / base, tree / asbuilt):
        owned(path)
    allow_write((tree / base).parent)
    # TOOL-CAS 11-29 (PROP-CLKTAPS gate on a sealed 0555 snap): a row script writes beside the plan (plan_of_record/sink_bins/tap_derive/...),
    # not only the plan itself.  Every directory under the plan dir gets owner write (overlay metadata copy-up only, no file data).
    for d in sorted((tree / base).parent.rglob("*")):
        if d.is_dir() and not d.is_symlink():
            allow_write(d)
    main, extra = table_paths(tree, asbuilt)
    for path in ([main] + extra if main is not None else ()):
        allow_write(owned(path).parent)

    meta = dict(src=str(src), src_real=str(src), lane=lane, method="bwrap-overlay", **identity)
    fleet["write_fork_json"](str(tree / ".fork.json"), meta)
    return {"method": "bwrap-overlay", "src_manifest_hash": digest,
            "logical_source_bytes": inventory["bytes"]}
