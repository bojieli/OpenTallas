"""clock.tap_follow_cores: a tap whose sinks ride a re-arranged hard core keeps a successor (without it: none within tol).
Numbers are the measured kv3_pv clk_t73 case (KV-AREA C5 normalize, 12-08)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_remap as LM  # noqa: E402


def _core(x, y, o="MY"):
    return dict(inst="p", origin_um=[x, y], outline_um=[380.16, 190.08], orient=o)


OLD = {"clk_t73": ((178.208, 794.848), frozenset({(167.4, 804.6), (178.2, 793.8), (178.2, 804.6)})),
       "clk_t1": ((900.0, 100.0), frozenset({(900.0, 100.0)}))}
NEW = {"clk_t73": ((258.5, 805.0 + 411.0), frozenset({(1.0, 1.0)})), "clk_t57": ((469.792, 815.392), frozenset({(2.0, 2.0)})),
       "clk_t1": ((900.0, 100.0), frozenset({(900.0, 100.0)}))}
T0 = dict(hard_cores=[_core(14.736, 803.52)])
T1 = dict(hard_cores=[_core(95.04, 1019.52)])


def test_follows_moved_core():
    with pytest.raises(LM.RemapError):
        LM.match_taps(OLD, NEW, 200.0)
    new = dict(NEW, clk_t73=((258.5, 1214.6), frozenset({(1.0, 1.0)})))
    moved = LM.follow_core_moves(OLD, T0, T1, new)
    assert moved["clk_t1"] == OLD["clk_t1"]
    assert LM.match_taps(moved, new, 200.0)["clk_t73"][0] == "clk_t73"


def test_unmoved_core_changes_nothing():
    assert LM.follow_core_moves(OLD, T0, T0, NEW) == OLD


def test_still_fails_when_no_tap_serves_the_image():
    far = {"clk_t9": ((2000.0, 2000.0), frozenset({(3.0, 3.0)})), "clk_t1": NEW["clk_t1"]}
    with pytest.raises(LM.RemapError):
        LM.match_taps(LM.follow_core_moves(OLD, T0, T1, far), far, 200.0, need={"clk_t73"})


def test_mirror():
    g = {"a": ((10.0, 10.0), frozenset({(10.0, 10.0)}))}
    out = LM.follow_core_moves(g, dict(hard_cores=[_core(0.0, 0.0, "R0")]), dict(hard_cores=[_core(100.0, 0.0, "MX")]))
    assert out["a"][1] == frozenset({(110.0, 180.08)})


def test_sink_still_at_its_old_point_does_not_ride():
    """kv3_pv_v4ne clk_t90: die-face seats a few um from a core's old place stay where they are"""
    g = {"clk_t90": ((48.6, 1182.0), frozenset({(48.6, 1161.0), (48.6, 1171.8)}))}
    new = {"clk_t84": ((48.6, 1180.0), frozenset({(48.6, 1161.0), (48.6, 1171.8)}))}
    moved = LM.follow_core_moves(g, dict(hard_cores=[_core(51.84, 1097.28, "R0")]), dict(hard_cores=[_core(596.16, 1019.52, "R0")]), new)
    assert moved == g


def test_export_source_may_be_an_added_tap():
    t = dict(clock=dict(landing_contract=dict(pins=[dict(name="f", kind="clock", dir="out", xy_um=[0.0, 0.0],
                                                         source_clock_port="clk_t1", source_clock_tap="clk_t1")])))
    g = {"clk_t1": ((900.0, 0.0), frozenset())}
    rows = LM.repoint_exports(t, g, {"clk_t1": (900.0, 0.0), "clk_t9": (100.0, 0.0)})
    assert rows[0]["to"] == "clk_t9" and rows[0]["hop_um"] == 100.0
