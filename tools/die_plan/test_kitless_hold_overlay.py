"""kitless.synth_sdc_lint carries the record's hold overlay (STACK-TOOLS 12-12; SIGN-HQ: sle_cland_w517_n_200 re-signed at -20.48 ps vs +18.68)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as K  # noqa: E402


def rec(tt_overlay, ff_overlay=None):
    ff_overlay = tt_overlay if ff_overlay is None else ff_overlay
    return {"policy": {"insertion_bound": {"tt": 74.9, "ff": 60.0, "tol": 40.0}, "period_ps": 855.0},
            "corners": {"tt": {"clock_ports": ["clk"], "inputs": ["a"], "outputs": ["b"], "overlay": tt_overlay},
                        "ff": {"overlay": ff_overlay}}}


def test_record_with_0_and_minus25_is_carried():
    lint = K.synth_sdc_lint(rec("applied vclk in_min 0 out_min -25"))
    assert lint["hold_in_min_ps"] == 0.0 and lint["hold_out_min_ps"] == -25.0


def test_record_with_legacy_minus40_and_0_is_carried_explicitly():
    lint = K.synth_sdc_lint(rec("applied vclk in_min -40 out_min 0"))
    assert lint["hold_in_min_ps"] == -40.0 and lint["hold_out_min_ps"] == 0.0


def test_record_without_overlay_text_keeps_the_legacy_lint():
    lint = K.synth_sdc_lint(rec("skipped vclks 0"))
    assert "hold_in_min_ps" not in lint and "hold_out_min_ps" not in lint
    assert K.record_hold_overlay(rec(None)) is None


def test_corners_that_disagree_fail_loudly():
    with pytest.raises(K.KitlessError):
        K.synth_sdc_lint(rec("applied vclk in_min 0 out_min -25", "applied vclk in_min -40 out_min 0"))


def test_guard_fails_when_the_lint_lacks_the_records_hold():
    r = rec("applied vclk in_min 0 out_min -25")
    with pytest.raises(K.KitlessError):
        K.check_lint_keeps_hold(r, {"insertion_ps": 74.9})
    with pytest.raises(K.KitlessError):
        K.check_lint_keeps_hold(r, {"hold_in_min_ps": -40.0, "hold_out_min_ps": 0.0})
    K.check_lint_keeps_hold(r, {"hold_in_min_ps": 0.0, "hold_out_min_ps": -25.0})


def test_numbers_with_decimals_and_negatives():
    assert K.record_hold_overlay(rec("applied vclk in_min -90 out_min 30.5")) == (-90.0, 30.5)


@pytest.mark.parametrize("logged", ["25", "196.6", "102.1", "86.8"])
def test_positive_logged_out_min_is_written_as_applied_not_refused(logged):
    # sle_fw_v1__cl9d029624 / slw_su_l1__clcc9d0155 / sle_st_a_v1__cl67389ecd / sle_sc_v1__cl115da35f (SIGN-HQ f060): out = hold_out_min -25 + tap window.
    # OUTMIN 12-23 (COORD): a like-for-like re-sign needs no split: the applied value is written (hold_out_min_applied_ps) and sdc_lint checks against it
    c = K.synth_sdc_lint(rec("applied vclk in_min -85 out_min " + logged))
    assert c["hold_out_min_applied_ps"] == float(logged) and c["hold_in_min_ps"] == -85.0 and c["seam_hold_ps"] == 85.0
    assert "out_min split unknown" in c["seam_hold_source"]


def test_negative_and_zero_logged_out_min_still_synthesise():
    for o in ("-25", "0"):
        lint = K.synth_sdc_lint(rec("applied vclk in_min 0 out_min " + o))
        assert lint["hold_out_min_ps"] == float(o) and "tap_window_ps" not in lint
