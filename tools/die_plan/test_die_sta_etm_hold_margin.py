"""ETM-MARGIN 12-23: die STA FF hold in etm mode adds the fixed ETM_HOLD_MARGIN_PS (5 ps) to the existing hold uncertainty and prints it;
setup uncertainty, TT and the other modes are unchanged."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as D  # noqa: E402


def _tcl(tmp_path, mode, corner):
    return D.sta_tcl(tmp_path / "top.v", "top", {"u0": "m"}, {"m": {"v": "m.v"}}, corner, ["std.lib"], str(tmp_path / "o.txt"),
                     mode, 833.0, {}, etm_libs=["m_ff.lib"])


def _unc(t, kind):
    return float(re.search(rf"set_clock_uncertainty ([0-9.]+) -{kind} \[all_clocks\]", t).group(1))


def test_margin_is_five_ps():
    assert D.ETM_HOLD_MARGIN_PS == 5.0


def test_ff_etm_hold_uncertainty_adds_the_margin_and_is_reported(tmp_path):
    t = _tcl(tmp_path, "etm", "FF")
    assert _unc(t, "hold") == D.UNC_HOLD_PS + D.ETM_HOLD_MARGIN_PS
    assert "etm_hold_margin_ps 5.0000" in t


def test_setup_uncertainty_unchanged(tmp_path):
    assert _unc(_tcl(tmp_path, "etm", "FF"), "setup") == D.UNC_SETUP_PS == _unc(_tcl(tmp_path, "etm", "TT"), "setup")


def test_tt_etm_and_other_modes_hold_unchanged(tmp_path):
    assert _unc(_tcl(tmp_path, "etm", "TT"), "hold") == D.UNC_HOLD_PS
    t = _tcl(tmp_path, "flat", "FF")
    assert _unc(t, "hold") == D.UNC_HOLD_PS and "etm_hold_margin_ps 0.0000" in t


def test_etm_libs_are_written_per_corner_in_one_scene(tmp_path):
    """etm_tcl reads only the libs it is given (the caller passes one corner's lib list) and writes one model: no second scene"""
    t = D.etm_tcl("n.v", None, "m", ["a_ff.lib"], ["clk"], "FF", 833.0, "o.lib")
    assert t.count("write_timing_model") == 1 and "define_corners" not in t and "-scene" not in t
