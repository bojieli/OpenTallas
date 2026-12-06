"""Verify tap reach boundaries, tie order and relative-distance eligibility."""
import pytest

from test_clock_taps_cap_recheck import run


def test_negative_coordinates_keep_ties_in_tap_order_and_refresh_full_recipients(tmp_path):
    body = """
    addtap clk -26
    addtap clk_t1 -127
    addtap clk_t2 75
    fills a 4 -26
    ff left -127
    ff right 75
    """
    env = """
    set ::env(OT_TAP_MAX_SINKS) 2
    set ::env(OT_TAP_REASSIGN_UM) 101
    """
    _, nets, counts = run(tmp_path, body, env)
    assert counts["sinks"] == {"clk": 2, "clk_t1": 2, "clk_t2": 2}
    assert nets["a0"] == "n_clk_t1"
    assert nets["a1"] == "n_clk_t2"


@pytest.mark.parametrize(("absolute", "moved"), [(False, 1), (True, 0)])
def test_absolute_and_relative_limits_with_the_same_extra_distance(tmp_path, absolute, moved):
    body = """
    addtap clk 0
    addtap clk_t1 900
    fills a 2 400
    """
    env = """
    set ::env(OT_TAP_MAX_SINKS) 1
    set ::env(OT_TAP_PITCH_UM) 200
    """
    if absolute:
        env += "\nset ::env(OT_TAP_REASSIGN_UM) 100"
    _, nets, _ = run(tmp_path, body, env)
    assert sum(net == "n_clk_t1" for net in nets.values()) == moved
