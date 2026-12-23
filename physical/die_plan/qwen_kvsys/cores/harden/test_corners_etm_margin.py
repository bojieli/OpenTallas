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
    (tmp_path / "m_ff.lib").write_text(lib)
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
    assert not (tmp_path / "m_ff.lib.tmp").exists()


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
    spawn = code.index("exec [info nameofexecutable] -exit [info script]")
    assert spawn < code.index("read_lef") and spawn < code.index("read_db")
    assert code.count("set_clock_latency -source 0") == 1 and code.index("set_clock_latency -source 0") < w
    assert code.index("set_propagated_clock $k") < w  # forwarded clocks stay propagated for the model
