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
