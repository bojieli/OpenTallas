"""ROUTE-THREADS (TOOLFIX 12-24): openroad runs ONE thread unless a count is set (nk_t5: stage3.tcl called detailed_route with no
set_thread_count: NLWP 2, CPU time = elapsed, ~2 h per router iteration; `ot-run --threads N` does not reach openroad).

1. every tracked script that CALLS detailed_route carries a thread count (set_thread_count / -threads / --threads / NUM_CORES in the file),
   or is on ALLOW below with the reason -- so a new script cannot repeat it;
2. the block added to the 13 repo scripts is byte-identical everywhere, and (when an openroad binary is on the machine) it is executed for real:
   OT_THREADS=4 -> 4, unset -> 16, a caller's `openroad -threads 8` survives (never lowered).
"""
import functools, os, re, shutil, subprocess, tempfile
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
CALL = re.compile(r"""(^|[;{\[ \t"'])detailed_route([ \t]|$)""")
HAS_THREADS_CMD = re.compile(r"(^|[\s;{\[\"'])(set_thread_count\b|-{1,2}threads\b|NUM_CORES=)")


def has_threads(text):
    """a REAL thread command: comment lines and trailing `# ...` comments are removed first, so a comment that only mentions it does not count"""
    for ln in text.splitlines():
        ln = re.sub(r"(^|[\s;])#.*$", "", ln)
        if HAS_THREADS_CMD.search(ln):
            return True
    return False
EXT = (".tcl", ".tcl.in", ".sh", ".mk", ".py", ".in")
SKIP = ("results/", "tools/w2_c1_eco_current/", "tools/physloop/tests/")
CHANGED = """physical/die_plan/qwen_compute/cores/legacy/hold_1s.tcl
physical/die_plan/s81/cores/holdeco_1030/dsfd_rstg/holdeco_eco_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81c_attn_hcore/eco1_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81c_attn_hcore/eco2_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81sl_ve_m/eco1_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81sl_vq/eco1_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81sl_vq/eco2_tail.tcl
physical/die_plan/s81/cores/holdeco_1030/ot_s81sl_vq/eco3_tail.tcl
tools/die_plan/complete_clock_landing/route.tcl""".split()
# files that contain the word/call but get their threads elsewhere, or only mention it in prose
ALLOW = {
    "physical/qwen_o4_int8_shard/detailed_route.tcl": "sha bound in results/physical_hdc/asap7/qwen_o4_int8_shard/global_route.json; not edited",
    "physical/qwen_o4_scale_ingress/detailed_route.tcl": "sha bound in results/physical_hdc/asap7/qwen_o4_scale_ingress/physical.json; not edited",
    "physical/qwen_o4_scale_ingress/route_registered.tcl": "sha bound in results/physical_hdc/asap7/qwen_o4_scale_ingress/registered/physical.json; not edited",
    "tools/qwen_o4_int8_arith_droute.tcl": "sha bound in 3000+ physical/ref_tile gate_result.json / source_binding_history records and results/.../direct_route.json; not edited",
    "tools/die_plan/clk_freeze.tcl": "library sourced into sessions that own the thread count; detailed_route only in comments/puts text",
    "tools/die_plan/post_route_drv/eco_drt_guard.tcl": "wrapper around detailed_route, sourced by sessions that call set_thread_count (hold_eco*, eco2_session, capskew_eco_route)",
    "tools/die_plan/merged_seam_obs.py": "docstring only",
    "tools/die_plan/route_opts.py": "builds a detailed_route ARGUMENT list for hold_eco_internal_route.tcl, which has set_thread_count; no call",
    "tools/hbm_static/lg_parent_escape.py": "source hash is bound in physical/ref_tile/dsdv_gunit_l0*/gate_result.json; not edited (247 um fixture)",
}


def _hit_lines(text):
    return sum(1 for ln in text.splitlines() if CALL.search(ln) and not ln.lstrip().startswith("#"))


@functools.lru_cache(maxsize=1)
def _scan():
    """{path: n call lines}.  Default: walk this checkout (no git needed).  OT_RT_SCAN_REPO + OT_RT_SCAN_REF: `git grep` that repo's ref instead
    (for a sparse checkout, where the walk would see only a few files)."""
    hits = {}
    ref = os.environ.get("OT_RT_SCAN_REF")
    if not ref:
        for d, dirs, files in os.walk(ROOT):
            rel_d = os.path.relpath(d, ROOT).replace(os.sep, "/")
            dirs[:] = [x for x in dirs if x != ".git" and not (rel_d + "/" + x + "/" if rel_d != "." else x + "/").startswith(SKIP)]
            for fn in files:
                f = (rel_d + "/" + fn) if rel_d != "." else fn
                if not f.endswith(EXT) or fn.startswith("test_"):
                    continue
                try:
                    n = _hit_lines(Path(d, fn).read_text(errors="replace"))
                except OSError:
                    continue
                if n:
                    hits[f] = n
        return hits
    repo = os.environ.get("OT_RT_SCAN_REPO", str(ROOT))
    cmd = ["git", "-C", repo, "-c", "core.packedGitWindowSize=16m", "-c", "core.packedGitLimit=256m", "grep", "-I", "-n", "-E", CALL.pattern, ref, "--",
           "*.tcl", "*.sh", "*.py", "*.in", "*.mk", ":!results", ":!tools/w2_c1_eco_current", ":!tools/physloop/tests"]
    for _ in range(6):  # a loaded host sometimes fails to mmap a pack: retry
        out = subprocess.run(cmd, capture_output=True, text=True)
        if out.returncode in (0, 1):
            break
    else:
        pytest.fail("git grep failed 6x: " + out.stderr[:200])
    for ln in out.stdout.splitlines():
        ln = ln[len(ref) + 1:]
        f, _, rest = ln.split(":", 2)
        if not f.endswith(EXT) or f.startswith(SKIP) or os.path.basename(f).startswith("test_") or rest.lstrip().startswith("#"):
            continue
        hits[f] = hits.get(f, 0) + 1
    return hits


def _text(f):
    p = ROOT / f
    if p.exists():
        return p.read_text(errors="replace")
    repo, ref = os.environ.get("OT_RT_SCAN_REPO", str(ROOT)), os.environ.get("OT_RT_SCAN_REF")
    return subprocess.run(["git", "-C", repo, "show", (ref or "") + ":" + f], capture_output=True, text=True).stdout


def test_every_detailed_route_script_has_threads():
    bad = []
    for f in sorted(_scan()):
        if f in ALLOW:
            continue
        if not has_threads(_text(f)):
            bad.append(f)
    assert not bad, "scripts calling detailed_route with NO thread count (openroad runs 1 thread): %s" % bad


def _tracked_but_absent(f):
    """True when F is not in this checkout although git tracks it (sparse worktree / tools-only snapshot): the walk cannot judge it.
    A file that is neither on disk nor tracked (deleted/renamed) is NOT excused: its ALLOW entry is stale."""
    if (ROOT / f).exists():
        return False
    r = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", "HEAD", "--", f], capture_output=True, text=True)
    return r.returncode != 0 or f in r.stdout.split()


def test_allowlist_is_live():
    """an ALLOW entry that no longer mentions detailed_route (or now has threads) is stale: remove it.  An entry whose file is absent from an
    incomplete checkout (sparse worktree) cannot be judged and is skipped -- but not when the file is also gone from git."""
    hits = _scan()
    ref = os.environ.get("OT_RT_SCAN_REF")
    judged = [f for f in ALLOW if ref or not _tracked_but_absent(f)]
    stale = [f for f in judged if f not in hits or has_threads(_text(f))]
    assert not stale, stale
    if not judged:
        pytest.skip("checkout holds none of the ALLOW files (sparse): liveness not judgeable here")


def _block(f):
    t = _text(f).splitlines()
    i = next(k for k, l in enumerate(t) if l.startswith("# ROUTE-THREADS"))
    blk = "\n".join(t[i:i + 4])
    assert blk.splitlines()[2].startswith("if {[sta::thread_count] <= 1} { set_thread_count ")
    assert blk.splitlines()[3].startswith('puts "ECO THREADS (sta::thread_count) ')
    # the block precedes the first non-comment command and the detailed_route call
    first_call = min(k for k, l in enumerate(t) if CALL.search(l) and not l.lstrip().startswith("#"))
    assert i < first_call
    return blk


def test_block_identical_in_all_changed_files():
    blocks = {_block(f) for f in CHANGED}
    assert len(blocks) == 1


@pytest.mark.skipif(shutil.which("openroad") is None, reason="no openroad binary on this machine (run on a host with openroad)")
@pytest.mark.parametrize("env,args,want", [({"OT_THREADS": "4"}, [], "4"), ({}, [], "16"), ({"OT_THREADS": ""}, [], "16"), ({}, ["-threads", "8"], "8"),
                                           ({"OT_THREADS": "4"}, ["-threads", "8"], "8")])
def test_block_executes_in_openroad(env, args, want):
    blk = _block(CHANGED[0])
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "t.tcl").write_text(blk + "\n")
        e = {k: v for k, v in os.environ.items() if k != "OT_THREADS"}
        e.update(env)
        r = subprocess.run(["openroad", "-no_init", *args, "-exit", str(Path(d) / "t.tcl")], capture_output=True, text=True, env=e, timeout=120)
    assert "ECO THREADS (sta::thread_count) %s\n" % want in r.stdout, r.stdout + r.stderr


def test_has_threads_needs_a_real_command():
    assert has_threads("read_db x\nset_thread_count 8\ndetailed_route\n")
    assert has_threads("openroad -threads 4 -exit x.tcl")
    assert has_threads("if {[sta::thread_count] <= 1} { set_thread_count 16 }")
    assert not has_threads("# set_thread_count 8 would help\ndetailed_route\n")
    assert not has_threads("detailed_route -verbose 1 ;# no -threads here\n")
    assert not has_threads("read_db x\ndetailed_route\n")
