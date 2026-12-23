"""ETM-MARGIN 12-23: die STA FF hold gets the largest OT_ETM_HOLD_MARGIN_PS of the loaded ETM libs (corners.tcl header
line) on top of its hold uncertainty; a lib without the line counts as 5 ps, never 0; reported in the die STA output."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as D  # noqa: E402


def _lib(p, line=None):
    p.write_text("library (m_ff) {\n" + (f"  /* OT_ETM_HOLD_MARGIN_PS: {line} -- x */\n" if line is not None else "") + "  comment : \"\";\n}\n")
    return str(p)


def test_largest_header_value_wins_and_missing_line_is_five(tmp_path):
    assert D.etm_hold_margin_ps([_lib(tmp_path / "a.lib", 3), _lib(tmp_path / "b.lib", 8)]) == 8.0
    assert D.etm_hold_margin_ps([_lib(tmp_path / "c.lib", 2)]) == 2.0
    assert D.etm_hold_margin_ps([_lib(tmp_path / "d.lib")]) == 5.0
    assert D.etm_hold_margin_ps([_lib(tmp_path / "e.lib", 2), _lib(tmp_path / "f.lib")]) == 5.0
    assert D.etm_hold_margin_ps([]) == 0.0


def _tcl(tmp_path, mode, corner, etm):
    return D.sta_tcl(tmp_path / "top.v", "top", {"u0": "m"}, {"m": {"v": "m.v"}}, corner, ["std.lib"], str(tmp_path / "o.txt"),
                     mode, 833.0, {}, etm_libs=etm)


def test_ff_etm_hold_uncertainty_includes_margin_and_is_reported(tmp_path):
    t = _tcl(tmp_path, "etm", "FF", [_lib(tmp_path / "a.lib", 5)])
    assert f"set_clock_uncertainty {D.UNC_HOLD_PS + 5:.4f} -hold [all_clocks]" in t
    assert "etm_hold_margin_ps 5.0000" in t


def test_tt_and_non_etm_modes_do_not_get_it(tmp_path):
    assert f"set_clock_uncertainty {D.UNC_HOLD_PS:.4f} -hold" in _tcl(tmp_path, "etm", "TT", [_lib(tmp_path / "a.lib", 5)])
