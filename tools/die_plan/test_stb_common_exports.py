"""STB-COMMON 11-24 (S81-SERDES-TAPSKEW): plan clock.stb_common -> OT_STB_COMMON exports (default off)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402


def test_absent_or_false_is_off():
    assert G.stb_common_exports({}) == []
    assert G.stb_common_exports({"clock": {"stb_common": False}}) == []


def test_true_and_dict():
    assert "export OT_STB_COMMON = 1" in G.stb_common_exports({"clock": {"stb_common": True}})
    e = G.stb_common_exports({"clock": {"stb_common": {"outlier_ps": 30, "rehome_um": 120, "max_ps": 420}}})
    assert e[1:] == ["export OT_STB_COMMON = 1", "export OT_STB_OUTLIER_PS = 30", "export OT_STB_REHOME_UM = 120",
                     "export OT_STB_COMMON_MAX_PS = 420"]


@pytest.mark.parametrize("bad", [{"x": 1}, {"outlier_ps": -1}, {"max_ps": True}, "yes"])
def test_bad_spec_refused(bad):
    with pytest.raises(ValueError):
        G.stb_common_exports({"clock": {"stb_common": bad}})


def test_tap_scope_and_offsets():
    e = G.stb_common_exports({"clock": {"stb_common": {"scope": "tap", "offset_ps": {"clk_t31": 85, "clk_t2": -5}}}})
    assert e[1] == "export OT_STB_COMMON = tap"
    assert "export OT_STB_PORT_OFFSETS = clk_t2=-5 clk_t31=85" in e
    assert G.stb_common_exports({"clock": {"stb_common": {"scope": "type"}}})[1] == "export OT_STB_COMMON = 1"


@pytest.mark.parametrize("bad", [{"scope": "die"}, {"offset_ps": {"clk t": 1}}, {"offset_ps": {"clk": 400}},
                                 {"offset_ps": [1]}])
def test_bad_tap_spec_refused(bad):
    with pytest.raises(ValueError):
        G.stb_common_exports({"clock": {"stb_common": bad}})


def test_taps_equal_ring_and_port_pad_keys():
    """STB-TAPS-EQUAL / PORT-HOLD-PAD 12-25: opt-in keys, no line when absent, $ doubled for make."""
    e = G.stb_common_exports({"clock": {"stb_common": {"scope": "tap", "rounds": 12, "cap_ports_re": "^clk$", "taps_equal": True,
                                                       "fclk_min_ps": 285, "port_hold_pad": ["arst_n", "start_i"]}}})
    for x in ("OT_STB_ROUNDS = 12", "OT_STB_CAP_PORTS_RE = ^clk$$", "OT_STB_TAPS_EQUAL = 1", "OT_STB_FCLK_MIN_PS = 285",
              "OT_PORT_HOLD_PAD = arst_n start_i"):
        assert "export " + x in e, (x, e)
    old = " ".join(G.stb_common_exports({"clock": {"stb_common": {"scope": "tap", "outlier_ps": 30}}}))
    assert not any(k in old for k in ("ROUNDS", "CAP_PORTS_RE", "TAPS_EQUAL", "FCLK_MIN", "HOLD_PAD")), old


@pytest.mark.parametrize("bad", [{"taps_equal": True}, {"fclk_min_ps": 285}, {"scope": "tap", "rounds": 0},
                                 {"scope": "tap", "port_hold_pad": "arst_n"}, {"scope": "tap", "port_hold_pad": ["a b"]}])
def test_bad_new_keys_refused(bad):
    with pytest.raises(ValueError):
        G.stb_common_exports({"clock": {"stb_common": bad}})
