"""ETM-MARGIN 12-23: corners.tcl writes a hold-margin line into every ETM library it produces, after write_timing_model
(the model is written by ORFS' command, so the line can only be added by rewriting the file afterwards)."""
import re
from pathlib import Path

T = (Path(__file__).with_name("corners.tcl")).read_text()


def test_margin_line_is_added_after_the_model_is_written():
    w = T.index("write_timing_model")
    m = T.index("OT_ETM_HOLD_MARGIN_PS", w)
    assert m > w and T.index("OT_ETM_DONE") > m


def test_margin_is_five_ps_and_inserted_after_the_library_line():
    assert re.search(r"OT_ETM_HOLD_MARGIN_PS: 5 --", T)
    assert "string first" in T and "string range $ot_txt 0 $ot_nl" in T   # keeps line 1 (library (...) {) first


def test_rewrite_targets_the_same_file_write_timing_model_wrote():
    wtm = re.search(r"write_timing_model [^\n]*(\$::env\(OT_OUT\)/\$::env\(OT_MOD\)_\$c\.lib)", T).group(1)
    assert T.count(wtm) >= 3          # write_timing_model, read, write back
