"""ETM-MARGIN 12-23: corners.tcl writes a hold-margin line into every ETM library it produces, after write_timing_model
(the model is written by ORFS' command, so the line can only be added by rewriting the file afterwards).  The marked block is
run in tclsh on a real lib text: line 1 stays first, the line sits at line 2, nothing else changes, no .tmp is left."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

T = (Path(__file__).with_name("corners.tcl")).read_text()
BLOCK = re.search(r"# ETM-MARGIN-BEGIN\n(.*?)# ETM-MARGIN-END", T, re.S).group(1)
LIB = "library (m_ff) {\n  comment : \"\";\n  cell (a) { }\n}\n"


def _run(tmp_path, lib=LIB):
    (tmp_path / "m_ff.lib.tmp").write_text(lib)  # the child writes <lib>.tmp; the block adds the line and renames it to <lib>
    script = tmp_path / "blk.tcl"
    script.write_text("set c ff\n" + BLOCK)
    r = subprocess.run(["tclsh", str(script)], capture_output=True, text=True,
                       env={"OT_OUT": str(tmp_path), "OT_MOD": "m", "PATH": "/usr/bin:/bin"})
    return r, (tmp_path / "m_ff.lib").read_text()


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_block_inserts_five_ps_line_at_line_two_and_changes_nothing_else(tmp_path):
    r, out = _run(tmp_path)
    assert r.returncode == 0, r.stderr
    lines = out.split("\n")
    assert lines[0] == "library (m_ff) {"
    assert re.fullmatch(r"  /\* OT_ETM_HOLD_MARGIN_PS: 5 -- .* \*/", lines[1])
    assert "\n".join(lines[:1] + lines[2:]) == LIB
    assert not (tmp_path / "m_ff.lib.tmp").exists() and not (tmp_path / "m_ff.lib.m").exists()


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_missing_lib_leaves_no_partial_file(tmp_path):
    script = tmp_path / "blk.tcl"
    script.write_text("set c ff\n" + BLOCK)
    r = subprocess.run(["tclsh", str(script)], capture_output=True, text=True, env={"OT_OUT": str(tmp_path), "OT_MOD": "m", "PATH": "/usr/bin:/bin"})
    assert r.returncode != 0 and not list(tmp_path.glob("m_ff.lib*"))


def test_block_runs_after_the_model_is_written_and_before_done():
    w = T.index("write_timing_model")
    assert w < T.index("# ETM-MARGIN-BEGIN") < T.index("# ETM-MARGIN-END") < T.index("OT_ETM_DONE")


def test_model_is_written_by_a_child_run_before_any_timing_query():
    """ORDER 12-23: any timing query (worst_slack, find_timing_paths, report_checks, get_property arrival_*, all_registers -clock_pins)
    before write_timing_model moved every clock-to-output arc of QC sle_su_l0 by +3.35 ps (FF) / +4.65 ps (TT) against a separate
    single-corner run (0.00 ps when nothing is queried first).  The sta json needs those queries, so the model is written by a child
    openroad run of this script (OT_ETM_ONLY) that never reaches them: the one write_timing_model and the source-latency reset sit in
    the child branch, which exits before the first query; the parent spawns the child before it reads anything."""
    code = "\n".join(ln for ln in T.split("\n") if not ln.lstrip().startswith("#"))
    assert code.count("write_timing_model -library_name") == 1
    w = code.index("write_timing_model -library_name")
    branch_end = code.index("exit\n}", w)
    assert code.index("if {[info exists ::env(OT_ETM_ONLY)]} {") < w < branch_end < code.index("proc ot_ck")
    for q in ("worst_slack", "find_timing_paths", "report_checks", "arrival_max_rise", "all_registers -clock_pins", "total_negative_slack"):
        assert code.index(q) > branch_end, f"{q!r} must stay behind the child branch"
    spawn = code.index("exec $ot_bin -exit [info script]")
    assert spawn < code.index("read_lef") and spawn < code.index("read_db")
    assert code.count("set_clock_latency -source 0") == 1 and code.index("set_clock_latency -source 0") < w
    assert code.index("set_propagated_clock $k") < w  # forwarded clocks stay propagated for the model


# ---- executed parent/child test: the real spawn block, the real child branch (stub commands), a fake child binary --------------------
def _between(a, b):
    return T[T.index(a):T.index(b) + len(b)]


SPAWN = _between("# ETM-SPAWN-BEGIN", "# ETM-SPAWN-END")
CHILD = _between("# ETM-CHILD-BEGIN", "# ETM-CHILD-END")
STUBS = r"""
proc all_clocks {} { return {clk} }
proc set_clock_latency {args} { }
proc write_timing_model {args} {
  set f [open [lindex $args end] w]; puts -nonewline $f "library (m_ff) {\n  comment : \"\";\n}\n"; close $f
  puts stderr "\[STA-1212\] warning on stderr, like every liberty read"
}
"""


def _parent(tmp_path, spawn=SPAWN, child=CHILD, stale=True, fake_fail=False, nomargin=False):
    (tmp_path / "fake_openroad").write_text(
        "#!/bin/sh\n[ -n \"$FAKE_FAIL\" ] && exit 3\n"
        "[ -n \"$FAKE_NOMARGIN\" ] && { printf 'library (x) {\\n}\\n' > \"$OT_OUT/m_ff.lib\"; exit 0; }\nexec tclsh \"$2\"\n")
    (tmp_path / "fake_openroad").chmod(0o755)
    if stale:
        (tmp_path / "m_ff.lib").write_text("library (stale) {\n  /* OT_ETM_HOLD_MARGIN_PS: 5 -- stale */\n}\n")
        (tmp_path / "m_ff.lib.tmp").write_text("stale tmp\n")
    script = tmp_path / "corners_fake.tcl"
    script.write_text(STUBS + spawn + "\nset c $::env(OT_CORNER)\n" + child + '\nputs "PARENT_OK"\n')
    env = {"OT_OUT": str(tmp_path), "OT_MOD": "m", "OT_CORNER": "ff", "OT_OPENROAD": str(tmp_path / "fake_openroad"), "PATH": "/usr/bin:/bin"}
    if fake_fail:
        env["FAKE_FAIL"] = "1"
    if nomargin:
        env["FAKE_NOMARGIN"] = "1"
    return subprocess.run(["tclsh", str(script)], capture_output=True, text=True, env=env)


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_executed_parent_spawns_the_child_and_checks_the_library(tmp_path):
    r = _parent(tmp_path)
    assert r.returncode == 0 and "PARENT_OK" in r.stdout, r.stdout + r.stderr
    lib = (tmp_path / "m_ff.lib").read_text().split("\n")
    assert lib[0] == "library (m_ff) {" and "OT_ETM_HOLD_MARGIN_PS: 5" in lib[1]  # the child's, not the stale one
    assert "stale" not in "".join(lib) and not (tmp_path / "m_ff.lib.tmp").exists()
    assert "[STA-1212]" in r.stderr  # the child's stderr reaches ours and does not make exec fail


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_executed_failed_child_is_an_error_and_a_stale_library_does_not_pass(tmp_path):
    r = _parent(tmp_path, fake_fail=True)
    assert r.returncode != 0 and "PARENT_OK" not in r.stdout
    assert not (tmp_path / "m_ff.lib").exists()  # the stale one was removed before the child started


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
@pytest.mark.parametrize("mutant", [
    (lambda t: t.replace("if {![info exists ::env(OT_ETM_ONLY)]} {", "if {0} {", 1), "child never runs"),
    (lambda t: t.replace("  unset ::env(OT_ETM_ONLY)\n", "", 1), "parent keeps OT_ETM_ONLY and takes the child branch"),
    (lambda t: t.replace(" >@ stdout 2>@ stderr", " >@ stdout", 1), "child stderr makes exec fail"),
    (lambda t: t.replace("file delete -force $ot_final $ot_final.tmp $ot_final.m\n", "", 1), "stale library survives"),
])
def test_executed_mutants_of_the_spawn_block_are_caught(tmp_path, mutant):
    fn, why = mutant
    spawn = fn(SPAWN)
    assert spawn != SPAWN, why
    r = _parent(tmp_path, spawn=spawn, fake_fail=("stale" in why))
    ok = r.returncode == 0 and "PARENT_OK" in r.stdout and (tmp_path / "m_ff.lib").exists() and "stale" not in (tmp_path / "m_ff.lib").read_text()
    assert not ok, why


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_executed_child_that_exits_zero_without_the_margin_line_is_an_error(tmp_path):
    r = _parent(tmp_path, nomargin=True)
    assert r.returncode != 0 and "PARENT_OK" not in r.stdout and "margin line" in r.stderr
    # and the check itself is what catches it: with the check disabled the same run is accepted
    off = SPAWN.replace('if {![string match "*OT_ETM_HOLD_MARGIN_PS*" $ot_l2]} {', "if {0} {", 1)
    assert off != SPAWN
    r2 = _parent(tmp_path, spawn=off, nomargin=True)
    assert r2.returncode == 0 and "PARENT_OK" in r2.stdout
