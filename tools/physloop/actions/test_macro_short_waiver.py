import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import macro_short_waiver as W

RPT = """violation type: Short
	srcs: net:clk_c2 inst:u_bound.u_u_e10_u_w
	bbox = (428.9400, 133.9570) - (428.9640, 134.0110) on Layer M5
violation type: Short
	srcs: net:n1 net:n2
	bbox = (1.0, 1.0) - (1.1, 1.1) on Layer M4
violation type: Short
	srcs: inst:u_bound.u_u_s13 net:net17423
	bbox = (524.3280, 45.8750) - (524.3510, 45.8770) on Layer M4
violation type: Metal Spacing
	srcs: net:a net:b
	bbox = (0, 0) - (1, 1) on Layer M2
"""
PINS = {"u_bound.u_u_e10_u_w": {"master": "rom_he", "pins": [dict(pin="clk", net="clk_c2", layer="M5", rect=[428.940, 133.932, 428.964, 134.016])]},
        "u_bound.u_u_s13": {"master": "cfg", "pins": [dict(pin="a", net="other", layer="M4", rect=[524.0, 45.0, 525.0, 46.0])]}}


def test_only_the_marker_inside_a_same_net_pin_is_waived():
    w, f = W.classify(W.parse_report(RPT), PINS, empty=["rom_he"])
    assert len(w) == 1 and w[0]["pin"] == "clk" and w[0]["gds"].startswith("declared-empty")
    reasons = " | ".join(x["reason"] for x in f)
    assert len(f) == 2 and "not a net-vs-instance" in reasons and "connected to net net17423" in reasons


def test_pin_of_another_net_or_other_layer_or_partial_overlap_fails():
    m = W.parse_report(RPT)[:1]
    for pin in (dict(PINS["u_bound.u_u_e10_u_w"]["pins"][0], net="clk_c3"), dict(PINS["u_bound.u_u_e10_u_w"]["pins"][0], layer="M4"),
                dict(PINS["u_bound.u_u_e10_u_w"]["pins"][0], rect=[428.940, 133.932, 428.964, 134.000])):
        w, f = W.classify(m, {"u_bound.u_u_e10_u_w": {"master": "x", "pins": [pin]}})
        assert not w and len(f) == 1


def test_non_short_markers_are_ignored_and_missing_instance_fails():
    w, f = W.classify(W.parse_report(RPT)[:1], {})
    assert not w and "no pin data" in f[0]["reason"]
    assert W.classify(W.parse_report(RPT)[3:], PINS) == ([], [])
