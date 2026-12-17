"""MARKER-READ-1216 (COORD, after PR #90): the four rules of ot_marker, one test file, plus a DISCOVERY test that fails when any call site reads a
marker without coming through the helper.

Why a discovery test and not a list of the sites we know: this bug class has been fixed FOUR times on one predicate (PR #63 in the guard, then two
fixes to ot_sweep's copy in a single review round, plus two more of its own), and the audit that prompted this helper found a FIFTH and SIXTH site
nobody had named -- keep_renew.classify and keep_renew.marker_left_s -- and a sixth copy of the open primitive in delete_manifest.  Enumerating the
known sites is exactly the check that would have passed while those existed."""
import ast
import os
import pathlib
import subprocess
import sys
import time

import pytest

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import ot_marker as M

MARK = M.KEEP_MARK


def mk(d, text="COORD B1 hold", until_in=6 * 3600):
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, MARK)
    open(p, "w").write("%d %s\n" % (int(time.time()) + until_in, text))
    return p


def _run(code, *args, timeout=20):
    """run in a CHILD process with the timeout enforced from OUTSIDE it.

    NOTE for whoever writes the next FIFO test -- do NOT reach for an in-process signal.alarm + TimeoutError probe, which is the obvious first
    instinct.  TimeoutError IS a subclass of OSError, so an `except OSError` arm in the code under test SWALLOWS the probe and returns a tidy
    "cannot tell", and the test then certifies the hang as absent while the hang is exactly what is happening.  That is a probe whose own failure
    mode is indistinguishable from the success it is testing for.  Proven on PR #90: the real 4-second block was only visible with a non-OSError
    alarm exception.  A subprocess timeout cannot be swallowed by the code under test, so it is the honest form."""
    try:
        return subprocess.run([sys.executable, "-c", "import sys, os; sys.path.insert(0, %r); import ot_marker as M\n%s" % (str(H), code), *map(str, args)],
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        pytest.fail("reading the marker BLOCKED: the FIFO rule is not being applied")


# ---- rule 1: FIFO / non-regular ----

def test_rule1_fifo_marker_is_unreadable_and_does_not_block(tmp_path):
    os.mkfifo(tmp_path / MARK)
    r = _run("print(M.read_marker_line(sys.argv[1])[2])", tmp_path / MARK)
    assert r.stdout.strip() == M.UNREADABLE, r.stdout + r.stderr      # PRESENT but cannot be read -- never ABSENT


def test_rule1_open_regular_refuses_non_regular_but_follows_symlinks(tmp_path):
    """every non-regular case runs in a CHILD process.  Not fussiness: asserting pytest.raises(NotRegular) in-process means that if O_NONBLOCK is
    ever dropped, this test HANGS instead of failing -- the suite then stalls indefinitely rather than going red, which is the very failure mode
    (a check indistinguishable from "still working") this helper exists to stamp out.  Proven: with the O_NONBLOCK mutation and the in-process
    form, the file produced no result at all and had to be killed by an outer timeout."""
    (tmp_path / "real").write_text("x")
    os.symlink(tmp_path / "real", tmp_path / "link")
    os.mkfifo(tmp_path / "f")
    os.symlink(tmp_path / "f", tmp_path / "lf")
    r = _run("""
p = sys.argv[1]
assert M.open_regular(p + '/real').read() == b'x'
assert M.open_regular(p + '/link').read() == b'x'          # a symlinked record still protects
for n in ('f', 'lf', ''):                                   # FIFO, symlinked FIFO, and a directory where a marker should be
    try:
        M.open_regular(p + '/' + n if n else p)
    except M.NotRegular:
        continue
    raise SystemExit('opened ' + (n or 'the directory'))
assert isinstance(M.NotRegular(22, 'x'), OSError)           # so every caller's `except OSError` already covers it
print('ok')
""", tmp_path)
    assert r.stdout.strip() == "ok", r.stdout + r.stderr


def test_rule1_unreadable_marker_is_present_not_absent(tmp_path):
    p = mk(str(tmp_path))
    os.chmod(p, 0o000)
    try:
        line, mtime, state = M.read_marker_line(p)
        if os.geteuid() == 0:
            pytest.skip("root reads a mode-000 file")
        assert state == M.UNREADABLE and line is None
        assert mtime is not None            # we still know WHEN it appeared, which is what a cap needs
    finally:
        os.chmod(p, 0o600)


# ---- rule 2: bytes ----

def test_rule2_non_utf8_marker_reads_and_never_raises(tmp_path):
    p = os.path.join(str(tmp_path), MARK)
    open(p, "wb").write(b"%d \xff\xfe COORD B1 hold\n" % (int(time.time()) + 6 * 3600))
    line, mtime, state = M.read_marker_line(p)
    assert state == M.OK and line and mtime
    assert line.split()[0].isdigit()


def test_rule2_the_two_readers_agree_on_the_same_file(tmp_path):
    """COORD: pin the two readers AGREEING, not merely "the new one does not crash".  ot_sweep raised UnicodeDecodeError out of run() on a file
    ot_delete_guard read as a valid explicit marker -- two readers of one file disagreeing about whether it is a marker at all."""
    import ot_delete_guard as G
    import ot_sweep as S
    cases = {
        "utf8-lane": b"%d COORD B1 hold\n" % (int(time.time()) + 6 * 3600),
        "non-utf8-lane": b"%d \xff\xfe COORD B1 hold\n" % (int(time.time()) + 6 * 3600),
        "non-utf8-auto": b"%d \xff [FLEET keep_renew: new lane-root entry < 24 h, auto marker]\n" % (int(time.time()) + 6 * 3600),
        "bare": b"%d\n" % (int(time.time()) + 6 * 3600),
    }
    for name, raw in cases.items():
        d = tmp_path / name
        d.mkdir()
        p = str(d / MARK)
        open(p, "wb").write(raw)
        guard = G._read_marker(p)
        assert guard is not None and guard[0] is not None, name       # the guard reads it as a marker with an epoch
        explicit = guard[2]
        assert S._marker_live(p, time.time()) is explicit, name        # and the sweep agrees, for every one of them
    os.mkfifo(str(tmp_path / (MARK + "-fifo")))


# ---- rule 3: non-directory ----

def test_rule3_a_non_directory_holds_no_marker(tmp_path):
    f = tmp_path / "a-file"
    f.write_text("x")
    assert M.is_marker_dir(str(tmp_path)) and not M.is_marker_dir(str(f))     # the one predicate both callers use
    assert M.read_marker_in(str(f)) == (None, None, M.ABSENT)          # ABSENT, not an error the caller reads as "cannot tell"
    real = tmp_path / "real"
    mk(str(real))
    link = tmp_path / "a-link"
    os.symlink(real, link)
    assert M.read_marker_in(str(link))[2] == M.ABSENT                  # even though the target carries a live marker
    assert M.read_marker_in(str(tmp_path / "gone"))[2] == M.ABSENT
    assert M.read_marker_in(str(real))[2] == M.OK


# ---- rule 4: message formatting ----

def test_rule4_a_percent_in_the_path_does_not_raise(tmp_path):
    p = str(tmp_path / "100%done")
    msg = M.cannot_tell(p, "PermissionError")
    assert "100%done" in msg and "PermissionError" in msg and "cannot tell" in msg
    import ot_sweep as S
    assert S._cls(msg) == "scan-unfinished"          # worded so the sweep's histogram classes it as a scan that could not answer


# ---- the 48 h cap has ONE home (COORD pattern A: a shipped default asserted nowhere) ----

def test_keep_max_s_has_a_single_home_and_is_asserted():
    """keep_renew.marker_left_s carried a bare 172800 -- a THIRD hand-written copy of this cap, asserted nowhere.  The value is now defined once and
    every other module aliases it, so a drift between two copies cannot happen silently."""
    import ot_delete_guard as G
    assert M.KEEP_MAX_S == 48 * 3600
    # == and not `is`: ot_delete_guard loads ot_marker BY PATH (it is itself loaded by path), so it holds a SECOND module instance with its own
    # equal int.  Harmless -- ot_marker is constants and pure functions -- but a test that monkeypatches one instance will not affect the other.
    assert G.KEEP_MAX_S == M.KEEP_MAX_S
    assert G.open_regular.__module__ == M.open_regular.__module__ == "ot_marker"
    # keep_renew is deliberately NOT imported: it is a script, not a module -- importing it runs the whole audit against KEEP_RENEW_ROOT (the real
    # /srv root by default) and prints to stdout, which is why test_keep_renew.py only ever invokes it through subprocess.
    defs = []
    for f in _tracked_py():
        if f.name.startswith("test_"):
            continue
        try:
            src = f.read_text(errors="replace")
        except OSError:
            continue
        for node in ast.walk(ast.parse(src)) if src.strip() else []:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "KEEP_MAX_S" for t in node.targets):
                seg = ast.get_source_segment(src, node.value) or ""
                if "KEEP_MAX_S" not in seg:             # an alias is fine; a fresh literal is a second source of truth
                    defs.append("%s:%d KEEP_MAX_S = %s" % (f.name, node.lineno, seg))
    assert defs == ["ot_marker.py:26 KEEP_MAX_S = 48 * 3600"], defs


def test_no_shipped_module_hard_codes_the_cap_in_seconds():
    """172800 / 48*3600 spelled out where the marker cap is meant: the form that made the third copy invisible"""
    bad = []
    for f in _tracked_py():
        if f.name in {"ot_marker.py"} or f.name.startswith("test_"):
            continue
        try:
            src = f.read_text(errors="replace")
        except OSError:
            continue
        if M.KEEP_MARK not in src and "KEEP_MARK" not in src:
            continue                                    # only modules that deal with markers: 48 h means other things elsewhere
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Constant) and node.value == 172800:
                bad.append("%s:%d" % (f.name, node.lineno))
    assert not bad, "the marker cap is hard-coded again instead of using ot_marker.KEEP_MAX_S: " + ", ".join(bad)


# ---- DISCOVERY: no call site may read a marker outside the helper ----

def _tracked_py():
    out = subprocess.run(["git", "ls-files", "-z", "*.py"], cwd=str(H.parent.parent), capture_output=True, text=True, check=True)
    return [H.parent.parent / p for p in out.stdout.split("\0") if p.endswith(".py")]


READ_PRIMS = {"open", "read_text", "read_bytes"}


def test_discovery_no_static_marker_read_outside_the_helper():
    """static net: any SHIPPED file that names the marker must not read it with a bare primitive.  Writes (mode w/a/x) are fine -- keep_renew
    writes markers.  test_*.py is exempt: a test reads its own fixture, never a marker a FIFO could be swapped into, and the runtime net below
    covers the production paths whatever their call sites look like."""
    allowed = {"ot_marker.py"}
    bad = []
    for f in _tracked_py():
        if f.name in allowed or f.name.startswith("test_"):
            continue
        try:
            src = f.read_text(errors="replace")
        except OSError:
            continue
        if MARK not in src and "KEEP_MARK" not in src:
            continue
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not node.args:
                continue
            fn = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
            if fn not in READ_PRIMS:
                continue
            arg = ast.get_source_segment(src, node.args[0]) or ""
            if MARK not in arg and "KEEP_MARK" not in arg:
                continue
            mode = ast.get_source_segment(src, node.args[1]) if len(node.args) > 1 else ""
            if mode and any(c in mode for c in "wax"):
                continue                      # writing a marker, not reading one
            bad.append("%s:%d %s(%s)" % (f.name, node.lineno, fn, arg))
    assert not bad, "read a marker outside ot_marker.read_marker_line:\n  " + "\n  ".join(bad)


def test_discovery_every_executed_marker_read_goes_through_the_helper(tmp_path):
    """runtime net, and the one that matters: an audit hook records EVERY open() of a marker path, however the path was computed, so it catches a
    call site the static scan cannot see -- e.g. `open(m)` where m arrived as a function parameter, which is exactly the form keep_renew used.
    ot_marker.open_regular is the only reader that passes O_NONBLOCK, so "read without O_NONBLOCK" IS the violation."""
    root = tmp_path / "srv" / "x" / "y" / "claude"
    (root / "laneA" / "entry" / "rows").mkdir(parents=True)
    mk(str(root / "laneA" / "entry" / "rows"))
    mk(str(root / "laneA" / "entry"))
    mk(str(root / "laneA"))
    code = """
import os, sys, time
bad, mark = [], M.KEEP_MARK
def hook(ev, a):
    if ev == "open" and str(a[0]).endswith(mark):
        flags = a[2] or 0
        if not (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)) and not (flags & os.O_NONBLOCK):
            bad.append(str(a[0]))
sys.addaudithook(hook)
root = sys.argv[1]
os.environ["OT_SWEEP_MIN_MB"] = "0"; os.environ["OT_GUARD_LEGACY"] = "0"; os.environ["KEEP_RENEW_ROOT"] = root
os.environ["OT_LIVENESS_LOG"] = os.devnull
import ot_delete_guard as G, ot_sweep as S, keep_renew as KR
entry = root + "/laneA/entry"
G.keep_marker_refusal(entry); G._read_marker(entry + "/" + mark); G.ancestor_keep_refusal(entry + "/rows")
S._marker_live(entry + "/" + mark, time.time()); S.marker_below(entry, time.time())
S.main(["--roots", root])
KR.classify(entry + "/" + mark); KR.marker_left_s(entry + "/" + mark)
print("BAD:" + ",".join(sorted(set(bad))))
"""
    r = _run(code, root, timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
    line = [x for x in r.stdout.splitlines() if x.startswith("BAD:")]
    assert line, r.stdout + r.stderr
    assert line[0] == "BAD:", "these marker reads bypassed ot_marker.open_regular (no O_NONBLOCK): " + line[0][4:]


def test_discovery_net_itself_catches_a_bare_read(tmp_path):
    """the discovery tests must fail when the thing they guard is broken, so prove the runtime net on a deliberate bare read"""
    p = mk(str(tmp_path))
    code = """
import os, sys
bad, mark = [], M.KEEP_MARK
def hook(ev, a):
    if ev == "open" and str(a[0]).endswith(mark):
        flags = a[2] or 0
        if not (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)) and not (flags & os.O_NONBLOCK):
            bad.append(str(a[0]))
sys.addaudithook(hook)
open(sys.argv[1]).readline()
print("BAD:" + ",".join(sorted(set(bad))))
"""
    r = _run(code, p)
    assert r.stdout.strip().startswith("BAD:") and MARK in r.stdout, r.stdout + r.stderr
