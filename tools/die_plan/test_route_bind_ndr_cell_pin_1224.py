"""MERGED-EDGE 1224 / NDR-ONLY-1224 (COORD, sle_fw_v3 38f6db11 + cl1cbb7497): the clock buffer's own L-shaped M1 output pin faces a flop's M1
obstruction 27 nm away (deck 18, the net's CTS_NDR_0 36).  The old measure judged each rectangle alone: the 18 nm tall end of the pin's horizontal
bar looked like an end-of-line edge (EOLKEEPOUT 31 nm); in the merged polygon the facing edge is 216 nm long, no end-of-line.  Real shapes of the
six boxes (read from the database with the odb API, epyc10 TOOLFIX/sd_fw3/w/shapes_out.json): pin [56416,781677,57708,781695] +
[57690,781677,57708,781893]; flop OBS [57735,781677,57753,781893] + [57735,781677,57794,781695]."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402
import route_geom as G  # noqa: E402
from test_route_bind_exempt_geom import TECH, Side  # noqa: E402
from test_route_bind_check_exempt import chk, entry, key  # noqa: E402,F401

BOX = "bbox = (57.708, 781.677) - (57.735, 781.695) on Layer M1"
MK = "Metal Spacing | srcs: inst:u_flop net:clk | " + BOX
SPECIAL = {"clk"}
PIN = [("M1", (56416, 781677, 57708, 781695)), ("M1", (57690, 781677, 57708, 781893))]       # the L
OBS = [("M1", (57735, 781677, 57753, 781893)), ("M1", (57735, 781677, 57794, 781695))]


class Cell:
    unresolved = False

    def __init__(self, pins=None, obs=None):
        self.pins, self.obs, self.use = pins or {}, obs or [], {p: "SIGNAL" for p in (pins or {})}

    def placed(self, shapes, xy):
        return list(shapes)                       # macro frame = die frame, placed at the origin

    def box(self, xy):
        return (0, 0, 10 ** 7, 10 ** 7)


def side(pin=PIN, obs=OBS, tech=None, wire=None):
    lines = ["COMPONENTS 2 ;", "- buf BUF + PLACED ( 0 0 ) N ;", "- u_flop FLOP + PLACED ( 0 0 ) N ;", "END COMPONENTS", "SPECIALNETS 0 ;",
             "END SPECIALNETS", "NETS 2 ;", "- clk ( buf Y ) + USE CLOCK%s ;" % (wire or ""), "- other ( u_flop D ) ;", "END NETS"]
    s = Side(lines, {"BUF": Cell({"Y": pin}), "FLOP": Cell({"D": [("M1", (900000, 900000, 900001, 900001))]}, obs)})
    if tech:
        s.T = tech
    return s


def run(**kw):
    return G.measure(side(**kw), [MK])[MK]


def test_the_edge_of_an_l_shaped_pin_is_the_merged_edge():
    pin = [r for _, r in PIN]
    assert G.edge_len(pin, pin[0], 0, True) == 216 and G.edge_len(pin, pin[1], 0, True) == 216
    assert G.edge_len([pin[0]], pin[0], 0, True) == 18                      # the bar alone: a real end
    assert G.edge_len([(0, 0, 100, 18), (90, -50, 110, 70)], (0, 0, 100, 18), 0, True) == 0          # the bar ends inside a bigger shape: no edge
    assert G.edge_len([(0, 0, 100, 18), (100, 18, 140, 60)], (0, 0, 100, 18), 0, True) == 18        # touching only at a corner: no join


def test_the_real_case_meets_the_deck_and_is_exempt_as_ndr_only_cell_pin():
    r = run()
    assert r["inst_on_net"] is False and r["gap"] == 27 and r["pair_need"] == 18 and r["pairs_ok"] is True and r["need_rule"] == "default spacing"
    assert r["nearest"]["gap"] == 27 and r["nearest"]["kind_a"] == "cell obstruction" and r["nearest"]["kind_b"] == "cell pin"
    assert RB.exempt(MK, r, SPECIAL) is True and RB.exempt_verdict(MK, r, SPECIAL)[0] == "EXEMPT"
    assert RB.exempt_class(MK, r) == "NDR_ONLY_CELL_PIN"


def test_the_same_pin_cut_to_the_bar_alone_is_a_true_end_of_line_violation_and_stays_red():
    r = run(pin=[PIN[0]])                                              # an 18 nm tall tip 27 nm from the obstruction: EOLKEEPOUT 31 applies
    assert r["pairs_ok"] is False and r["pair_need"] == 31 and r["need_rule"] == "end-of-line keepout"
    assert RB.exempt(MK, r, SPECIAL) is False
    v, why = RB.exempt_verdict(MK, r, SPECIAL)
    assert v == "VIOLATION" and "end-of-line keepout" in why and RB.exempt_class(MK, r) == ""


def test_a_gap_below_the_deck_minimum_stays_red():
    r = run(obs=[("M1", (57725, 781677, 57743, 781893))])              # 17 nm
    assert r["gap"] == 17 and r["pairs_ok"] is False
    assert RB.exempt(MK, r, SPECIAL) is False and RB.exempt_verdict(MK, r, SPECIAL)[0] == "VIOLATION"


def test_a_layer_whose_rules_are_not_read_exactly_stays_red():
    t = G.tech(TECH.replace(" PROPERTY LEF58_EOLKEEPOUT \"EOLKEEPOUT 0.01825 EXTENSION 0.0 0.0 0.031 ;\" ;",
                            " SPACINGTABLE PARALLELRUNLENGTH 0.0 WIDTH 0.0 0.018 ;"), 1000)
    assert t["layers"]["M1"]["geo"] is None
    r = run(tech=t)
    assert "pairs_ok" not in r and RB.exempt(MK, r, SPECIAL) is False
    assert RB.exempt_verdict(MK, r, SPECIAL)[0] == "UNMEASURED"


def test_a_routed_wire_of_the_net_is_not_a_cell_pin_class():
    # the net's own shape at the box is a routed wire (not the buffer's pin): the receipt names NDR_ONLY_WIRE, never NDR_ONLY_CELL_PIN
    r = run(pin=[("M1", (0, 0, 2, 2))], wire=" + ROUTED M1 ( 57699 781677 ) ( 57699 781893 )")
    assert r["pair_kinds"][1] == ["wire"] or r["pair_kinds"][0] == ["wire"]
    assert RB.exempt_class(MK, r) in ("NDR_ONLY_WIRE", "")
    assert RB.exempt_class(MK, r) != "NDR_ONLY_CELL_PIN"


@pytest.mark.parametrize("bad", [None, {}, {"inst_on_net": True, "pairs_ok": True, "pair_kinds": [["cell obstruction"], ["cell pin"]]},
                                 {"inst_on_net": False, "pairs_ok": True, "pair_kinds": "cell pin"},
                                 {"inst_on_net": False, "pairs_ok": True, "pair_kinds": [["cell obstruction"], []]},
                                 {"inst_on_net": False, "pairs_ok": False, "pair_kinds": [["cell obstruction"], ["cell pin"]]}])
def test_the_class_needs_a_real_pair_record(bad):
    assert RB.exempt_class(MK, bad) == ""


def test_the_horizontal_edges_are_merged_too():
    mk = "Metal Spacing | srcs: inst:u_flop net:clk | bbox = (0.000, 0.100) - (0.216, 0.127) on Layer M1"
    pin = [("M1", (0, 0, 18, 100)), ("M1", (0, 82, 216, 100))]                     # an L: the top edge of the bar is part of a 216 nm edge
    obs = [("M1", (0, 127, 216, 145))]
    r = G.measure(side(pin=pin, obs=obs), [mk])[mk]
    assert r["gap"] == 27 and r["pair_need"] == 18 and r["pairs_ok"] is True
    r = G.measure(side(pin=[pin[0]], obs=obs), [mk])[mk]                            # the bar alone: a real 18 nm tip
    assert r["pairs_ok"] is False and r["pair_need"] == 31
    r = G.measure(side(pin=obs, obs=pin), [mk])[mk]                                 # the L on the instance side (the first source) is merged as well
    assert r["gap"] == 27 and r["pair_need"] == 18 and r["pairs_ok"] is True
    r = G.measure(side(pin=obs, obs=[pin[0]]), [mk])[mk]
    assert r["pairs_ok"] is False and r["pair_need"] == 31


def test_the_receipt_names_the_class_of_every_exempt_marker_it_applies_to(chk):
    from test_route_bind_measure_1223 import INST
    m = entry(INST, layer="M2", box=(1205.924, 2462.022, 1205.947, 2462.040))
    info = dict(spacing=18, shapes=[2, 3], inst_on_net=False, gap=31.0, pair_need=31.0, pairs_ok=True,
                pair_kinds=[["cell obstruction"], ["cell pin"]])
    e = chk.run(m, special=("clknet_0_clk_t130",), gaps={key(m): info})
    assert e["markers_exempt"] == 1 and [x.get("exempt_class") for x in e["measured"]] == ["NDR_ONLY_CELL_PIN"] and RB.fault(chk.tmp / "base", e) is None
    e = chk.run(m, special=("clknet_0_clk_t130",), gaps={key(m): dict(info, pair_kinds=[["cell obstruction"], ["wire"]])})
    assert [x.get("exempt_class") for x in e["measured"]] == ["NDR_ONLY_WIRE"]
    e = chk.run(m, special=("clknet_0_clk_t130",), gaps={key(m): {k: v for k, v in info.items() if k != "pair_kinds"}})
    assert "exempt_class" not in e["measured"][0]
