"""kitless.synth_sdc_lint takes the insertion bound the archived record STATES, FF or TT by name (SIGN-HEAD 12-23, COORD).
Record shape of SIGN-S81 dsdv_idx_tx_n32 (database 5cf8b78f6ea4, record a307853e68a4): policy.insertion_bound null, ff_vclk bound-ff,
ff_vclk_bound_ps 592.8; its archived 6_final.sdc carries one vclk source latency, 722.72 ps."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as K  # noqa: E402

SDC = "create_clock -name clk -period 833 [get_ports {ck}]\ncreate_clock -name vclk -period 833\nset_clock_latency -source 722.7200 [get_clocks {vclk}]\n"


def rec(policy):
    base = {"period_ps": 833.0, "uncertainty_setup_ps": 0.0, "uncertainty_hold_ps": 25.0}
    base.update(policy)
    return {"policy": base, "corners": {"tt": {"clock_ports": ["ck"], "inputs": ["a"], "outputs": ["b"]}, "ff": {}}}


IDX = {"insertion_bound": None, "ff_vclk": "bound-ff", "ff_vclk_bound_ps": 592.8, "insertion_tol_ps": 40.0}


def test_idx_record_ff_bound_by_name_and_tt_from_sdc_latency():
    notes = []
    c = K.synth_sdc_lint(rec(IDX), SDC, notes)
    assert c["insertion_ff_ps"] == 592.8 and c["insertion_ps"] == 722.72 and c["insertion_tol_ps"] == 40.0
    assert len(notes) == 2 and "ff_vclk_bound_ps" in notes[0] and "READ FROM SDC" in notes[1]
    notes2 = []
    K.synth_sdc_lint(rec(IDX), SDC + "set_clock_latency -source 410 [get_clocks {clk}]\n", notes2)      # a latency on the real clock is ignored
    assert "insertion_ps 722.72 READ FROM SDC" in notes2[1]


def test_sdc_without_vclk_refuses_and_other_clock_latency_ignored():
    assert K.sdc_vclk_latencies("set_clock_latency -source 410 [get_clocks {clk}]\n") == []
    assert K.sdc_vclk_latencies(SDC + "set_clock_latency -source 410 [get_clocks {clk}]\n") == [722.72]


def test_ff_only_without_exactly_one_sdc_latency_refuses():
    for sdc in ("create_clock -name vclk -period 833\n",
                "create_clock -name clk -period 833 [get_ports {ck}]\nset_clock_latency -source 410 [get_clocks {clk}]\n",       # real clock only
                SDC + "set_clock_latency -source 410 [get_clocks {clk}]\nset_clock_latency -source 600.0 [get_clocks {vclk}]\n", SDC + "set_clock_latency -source 600.0 [get_clocks {vclk}]\n", None):
        with pytest.raises(K.KitlessError, match="refusing to guess"):
            K.synth_sdc_lint(rec(IDX), sdc)


def test_neither_bound_stated_refuses_as_before():
    with pytest.raises(K.KitlessError, match="no insertion binding / ports"):
        K.synth_sdc_lint(rec({"insertion_bound": None}), SDC)
    with pytest.raises(K.KitlessError, match="no insertion binding / ports"):
        K.synth_sdc_lint(rec({"ff_vclk": "rebind", "ff_vclk_bound_ps": 592.8}), SDC)   # a bound is stated by name only under bound-ff


def test_tt_only_bound_refuses():
    with pytest.raises(K.KitlessError, match="no FF bound: refusing"):
        K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "tol": 40.0}}), SDC)


def test_source_field_record_or_sdc_kind():
    assert K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "ff": 202.5}}))["insertion_ps_source"] == "record"
    assert K.synth_sdc_lint(rec(IDX), SDC)["insertion_ps_source"] == "post-route SDC"
    assert K.synth_sdc_lint(rec(IDX), SDC, None, "golden SDC")["insertion_ps_source"] == "golden SDC"


def test_stated_ff_has_precedence_over_policy_ff_vclk_bound():
    c = K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "ff": 202.5}, "ff_vclk": "bound-ff", "ff_vclk_bound_ps": 592.8}))
    assert c["insertion_ff_ps"] == 202.5


def test_records_own_tolerance_and_clock_ports():
    assert K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "ff": 202.5, "tol": 55.0}}))["insertion_tol_ps"] == 55.0
    assert K.synth_sdc_lint(rec(dict(IDX, insertion_tol_ps=33.0)), SDC)["insertion_tol_ps"] == 33.0
    r = rec(IDX)
    assert K.synth_sdc_lint(r, SDC)["clock_ports"] == ["ck"]
    r["corners"]["tt"]["clock_ports"] = []
    with pytest.raises(K.KitlessError, match="no insertion binding / ports"):
        K.synth_sdc_lint(r, SDC)


def test_full_binding_unchanged_and_sdc_text_not_consulted():
    c = K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "ff": 202.5, "tol": 40.0}}))
    assert (c["insertion_ps"], c["insertion_ff_ps"], c["insertion_tol_ps"]) == (250.0, 202.5, 40.0)
    assert c == K.synth_sdc_lint(rec({"insertion_bound": {"tt": 250.0, "ff": 202.5, "tol": 40.0}}), SDC)
