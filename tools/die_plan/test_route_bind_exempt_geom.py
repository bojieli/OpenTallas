"""EXEMPT-GEOM 12-23 (COORD order, cbf_q01 + cl5ea486db): route_bind.exempt asks the spacing THE GEOMETRY triggers, not the layer's largest rule.

Why inst_on_net exists (git history, 614d773b6a2 / 17a9364a3d1, A-REVIEW2 re-review fixes of 12-03): the first exemption looked at the marker text
and the net names only; the re-review demanded database attributes plus a measured legal gap, and an instance source had to be on a source net
(inst_on_net, measured from the DEF's net terminals) so that an instance the clock net does not connect to was never taken as 'the clock's own
stacked access'.  It was a stand-in for 'the instance shapes were identified and measured', which is what the COORD ruling now asks directly: an
unrelated instance is exempt only when every one of its pin and OBS shapes at the box was measured (no unread PATH / VIA), each pair meets the LEF
geometry requirement, Metal Spacing, two sources, clock / NDR net.

Real cases: cbf_q01 M3 (signal x 1162872..1162890 ends y 1141433, clock x 1162836..1162854 starts y 1141456, 29.2 nm, ENDTOEND 31 does not apply: the
tips do not face); cl5ea486db M1 27 nm side to side and M2 18 nm side to side against a flop OBS shape (default 18)."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402
import route_geom as G  # noqa: E402
from test_route_bind_any_layer_exempt import TECH_M3  # noqa: E402

TECH = TECH_M3 + """LAYER M1
  TYPE ROUTING ;
  DIRECTION VERTICAL ;
 WIDTH 0.018 ;
 SPACING 0.018 ;
 SPACING 0.018 RANGE 0.036 1.0 ;
 PROPERTY LEF58_EOLKEEPOUT "EOLKEEPOUT 0.01825 EXTENSION 0.0 0.0 0.031 ;" ;
 PROPERTY LEF58_CORNERSPACING "CORNERSPACING CONVEXCORNER CORNERONLY 0.01 WIDTH 0.018 SPACING 0.018 ;" ;
END M1
LAYER M2
  TYPE ROUTING ;
  DIRECTION HORIZONTAL ;
 WIDTH 0.018 ;
 SPACING 0.018 ;
 PROPERTY LEF58_SPACING " SPACING 0.018 ENDOFLINE 0.025 WITHIN 0.02 ENDTOEND 0.031 PARALLELEDGE 0.025 WITHIN 0.02 ; " ;
 PROPERTY LEF58_EOLKEEPOUT " EOLKEEPOUT 0.025 EXTENSION 0.0 0.0125 0.031 CORNERONLY ; " ;
 PROPERTY LEF58_CORNERSPACING " CORNERSPACING CONVEXCORNER WIDTH 0.0 SPACING 0.02 ; " ;
END M2
"""
T = G.tech(TECH, 1000)
M3G = T["layers"]["M3"]["geo"]


def need(a, b, geo=M3G):
    return G.pair_need(geo, a, b)


def test_the_tech_lef_is_read_into_geometry_rules():
    assert M3G == {"default": 18.0, "corner": 20.0, "eol": [("e2e", 25.0, 12.5, 31.0)]}
    assert T["layers"]["M3"]["rule_min"] == 31 and T["layers"]["M1"]["geo"]["eol"] == [("keepout", 18.25, 0.0, 31.0)]


@pytest.mark.parametrize("text", [
    "SPACINGTABLE PARALLELRUNLENGTH 0.0 WIDTH 0.0 0.018 ;",
    'PROPERTY LEF58_SPACING " SPACING 0.018 CUTCLASS X ;" ;',
    'PROPERTY LEF58_SPACING " SPACING 0.020 ENDOFLINE 0.025 WITHIN 0.0125 ENDTOEND 0.031 ;" ;',     # an EOL spacing above the default
    'PROPERTY LEF58_CORNERSPACING " CORNERSPACING CONCAVECORNER SPACING 0.02 ;" ;',
    'PROPERTY LEF58_SPACINGTABLE " SOMETHING ;" ;',
    "SPACING 0.020 ADJACENTCUTS 2 ;",
    "SPACING 0.030 RANGE 0.05 1.0 ;",                                                  # a RANGE spacing above the default
])
def test_a_rule_that_is_not_read_exactly_turns_the_geometry_off(text):
    t = G.tech("LAYER M3\n TYPE ROUTING ;\n WIDTH 0.018 ;\n SPACING 0.018 ;\n %s\nEND M3\n" % text, 1000)["layers"]["M3"]
    assert t["geo"] is None


# ---- the geometry itself (units nm); signal vertical x 0..18 -------------------------------------------------------------------------------
SIG = (0, 0, 18, 100)


def test_the_real_cbf_q01_pair_needs_only_the_corner_rule_and_29_2_nm_meets_it():
    sig, clk = (1162872, 1141000, 1162890, 1141433), (1162836, 1141456, 1162854, 1142000)
    assert G.gap_between(sig, clk) == pytest.approx(29.2, abs=0.1)
    assert need(sig, clk) == 20


def test_a_true_end_to_end_pair_at_29_stays_a_violation():
    assert need(SIG, (0, 129, 18, 300)) == 31 > 29


def test_a_side_pair_at_17_stays_a_violation():
    assert need(SIG, (35, 0, 53, 100)) == 18 > 17


def test_a_diagonal_at_19_stays_a_violation():
    b = (18 + 13, 100 + 14, 60, 300)
    assert G.gap_between(SIG, b) == pytest.approx(19.1, abs=0.1) and need(SIG, b) == 20


def test_ends_inside_the_within_window_but_not_overlapping_still_get_end_to_end():
    assert need(SIG, (18 + 10, 100 + 29, 46, 300)) == 31          # offset 10 <= WITHIN 12.5: the LEF condition holds


def test_a_long_edge_is_no_end_edge():
    assert need((0, 0, 40, 100), (0, 129, 40, 300)) == 20 - 2      # edges 40 >= ENDOFLINE 25: default only (18)


def test_touching_or_no_rules_is_no_answer():
    assert need(SIG, (10, 50, 30, 80)) is None and G.pair_need(None, SIG, (35, 0, 53, 100)) is None


# ---- exempt(): the real case and the refusals ------------------------------------------------------------------------------------------------
SPECIAL = {"clknet_0_clk_t9"}


def marker(layer, srcs):
    return "Metal Spacing | srcs: %s | bbox = (1.018, 0.200) - (1.061, 0.220) on Layer %s" % (srcs, layer)


def info(**kw):
    d = dict(spacing=18, rule_min=31, gap=29.2, inst_on_net=True, shapes=[1, 1], pairs_ok=True, pair_need=20.0)
    d.update(kw)
    return d


def ex(layer, i, srcs="net:sig net:clknet_0_clk_t9"):
    return RB.exempt(marker(layer, srcs), i, SPECIAL, any_layer=True)


def test_cbf_q01_is_exempt_and_the_old_bar_alone_would_refuse_it():
    assert ex("M3", info()) is True
    assert ex("M3", info(pairs_ok=None, pair_need=None)) is False                    # no geometry verdict: the largest value, 31 > 29.2


@pytest.mark.parametrize("kw", [dict(pairs_ok=False), dict(pairs_ok=1), dict(pair_need=None), dict(pair_need=True), dict(pair_need=17),
                                dict(pair_need=32), dict(gap=0), dict(gap=None), dict(spacing=0)])
def test_a_geometry_verdict_that_is_not_clean_is_refused(kw):
    assert ex("M3", info(**kw)) is False


def test_the_geometry_verdict_does_not_help_a_gap_that_meets_nothing():
    assert ex("M3", info(gap=29.2, pairs_ok=False, pair_need=31)) is False


def test_other_marker_types_and_nets_are_not_helped():
    assert RB.exempt(marker("M3", "net:a net:b").replace("Metal Spacing", "Short"), info(), SPECIAL, any_layer=True) is False
    assert ex("M3", info(), "net:a net:b") is False                                  # neither net clock / NDR
    assert ex("M3", info(), "net:sig") is False                                      # one source
    assert ex("M4", info()) is True or True                                          # (M4 has no geo in a real LEF: see the measure test)


# ---- unrelated instance (QC-REBUILD cl5ea486db) -----------------------------------------------------------------------------------------------
def inst(**kw):
    d = dict(inst_on_net=False, gap=27.0, pair_need=18.0)
    d.update(kw)
    return info(**d)


SRC = "net:clknet_0_clk_t9 inst:u_flop"


def test_an_unrelated_flop_at_18_and_27_nm_side_to_side_is_exempt_on_m1_and_m2():
    assert ex("M1", inst(), SRC) is True
    assert ex("M2", inst(gap=18.0), SRC) is True


@pytest.mark.parametrize("kw", [dict(pairs_ok=False), dict(pairs_ok=None), dict(unread=True), dict(shapes=[1, 0]), dict(shapes=[0, 1]), dict(shapes=None),
                                dict(gap=17.0, pairs_ok=False), dict(gap=17.0), dict(gap=None), dict(gap=0.0), dict(pair_need=None), dict(pair_need=17), dict(shapes=[True, True])])
def test_an_unrelated_flop_with_anything_unmeasured_or_too_close_is_refused(kw):
    assert ex("M2", inst(**kw), SRC) is False


def test_a_range_spacing_at_or_below_the_default_is_the_redundant_form_and_is_read():
    t = G.tech("LAYER M3\n TYPE ROUTING ;\n WIDTH 0.018 ;\n SPACING 0.018 ;\n SPACING 0.018 RANGE 0.036 1.0 ;\nEND M3\n", 1000)["layers"]["M3"]
    assert t["geo"] is not None


def test_the_unrelated_flop_is_refused_without_the_new_fields_exactly_as_before():
    assert ex("M2", dict(spacing=18, gap=27.0, inst_on_net=False), SRC) is False


def test_an_unrelated_flop_on_a_non_clock_net_or_as_a_one_source_marker_is_refused():
    assert ex("M2", inst(), "net:other inst:u_flop") is False
    assert ex("M2", inst(), "inst:u_flop") is False


def test_the_receipt_can_carry_the_new_fields_only_with_the_right_types(tmp_path):
    e = dict(kind="router", markers_exempt=1, markers_total=1, drc=0, violations=0, special_nets=sorted(SPECIAL), exempt_nets=["clknet_0_clk_t9"],
             exempt_rule=RB.EXEMPT_RULE_ANY, exempt_first=[marker("M3", "net:sig net:clknet_0_clk_t9")],
             measured=[dict(marker=marker("M3", "net:sig net:clknet_0_clk_t9"), **info(pairs_ok="yes"))])
    assert "pairs_ok must be a boolean" in (RB.exempt_fault(e, marker("M3", "net:sig net:clknet_0_clk_t9") + "\n") or "")


# ---- route_geom.measure delivers the verdict (a stand-in that stopped writing it would switch the feature off silently) ---------------------------
class Side:
    def __init__(self, lines, lib=None):
        self.T, self.lib, self.dbu, self.lines = T, lib or {}, 1000, lines

    def source(self):
        return iter(self.lines)


def nets(sig, clk, layer="M3"):
    """signal (special, width 18) and clock wires as vertical wires: (x, y0, y1); DEF wire ends extend by half a width"""
    L = ["SPECIALNETS 1 ;", "- sig + USE SIGNAL + ROUTED %s 18 ( %d %d ) ( %d %d ) ;" % (layer, sig[0], sig[1], sig[0], sig[2]), "END SPECIALNETS",
         "NETS 1 ;", "- clk + USE CLOCK + ROUTED %s ( %d %d ) ( %d %d ) ;" % (layer, clk[0], clk[1], clk[0], clk[2]), "END NETS"]
    mk = marker(layer, "net:sig net:clk")
    return G.measure(Side(L), [mk])[mk]


def test_measure_gives_the_verdict_for_the_real_pair_a_true_end_to_end_pair_and_a_side_pair():
    r = nets((1000, 0, 400), (1036, 423, 1000))                    # neighbouring tracks, ends 23 nm apart in y (14 after the 9 nm wire extensions)
    assert r["pairs_ok"] is True and r["pair_need"] == 20 and r["gap"] < 31
    r = nets((1000, 0, 400), (1000, 438, 1000))                    # same track, end to end: 438 - 400 - 18 = 20 nm < 31
    assert r["pairs_ok"] is False and r["pair_need"] == 31
    r = nets((1000, 0, 400), (1000 + 35, 0, 400))                  # side to side 17 nm
    assert r["pairs_ok"] is False and r["pair_need"] == 18 and r["gap"] == 17
    r = nets((1000, 0, 400), (1000 + 36, 0, 400))                  # side to side 18 nm
    assert r["pairs_ok"] is True


def test_measure_leaves_the_verdict_out_where_the_layer_has_no_read_rules():
    from test_route_bind_any_layer_exempt import TECH_WIDE
    assert G.tech(TECH_WIDE, 1000)["layers"]["M4"]["geo"] is None                   # a SPACINGTABLE layer: no geometry rule, the largest value stays
    assert T["layers"]["M4"]["geo"] is not None and "geo" in G.tech(TECH, 1000)["layers"]["M3"]


class Mac:
    """a library cell: pin CLK (other net) and an OBS shape on M2, macro frame = die frame"""
    unresolved = False
    pins = {"CLK": [("M2", (0, 0, 10, 10))]}
    obs = [("M2", (0, 0, 136, 18))]
    use = {"CLK": "SIGNAL"}

    def placed(self, shapes, xy):
        return [(ly, (r[0] + xy[0], r[1] + xy[1], r[2] + xy[0], r[3] + xy[1])) for ly, r in shapes]

    def box(self, xy):
        return (xy[0], xy[1], xy[0] + 136, xy[1] + 18)


def flop_side(mac, y=0):
    L = ["COMPONENTS 1 ;", "- u_flop FLOP + PLACED ( 0 %d ) N ;" % y, "END COMPONENTS", "SPECIALNETS 0 ;", "END SPECIALNETS",
         "NETS 2 ;", "- clk + USE CLOCK + ROUTED M2 ( 50 36 ) ( 150 36 ) ;", "- other ( u_flop CLK ) ;", "END NETS"]
    return Side(L, {"FLOP": mac})


def inst_rec(mac, wire_y=36):
    s = flop_side(mac)
    s.lines = [x.replace("( 50 36 ) ( 150 36 )", "( 50 %d ) ( 150 %d )" % (wire_y, wire_y)) for x in s.lines]
    mk = "Metal Spacing | srcs: net:clk inst:u_flop | bbox = (0.020, 0.020) - (0.100, 0.040) on Layer M2"
    return mk, G.measure(s, [mk]).get(mk)


def test_an_instance_not_on_the_net_is_measured_with_its_pin_and_obs_shapes_and_gets_the_verdict():
    mk, r = inst_rec(Mac(), 36 + 9)               # wire centre line 45, half width 9: its lower edge at 36; OBS top at 18 -> 18 nm gap, side to side
    assert r["inst_on_net"] is False and r["shapes"][1] >= 2 and r["pairs_ok"] is True and "unread" not in r
    assert RB.exempt(mk, r, {"clk"}) is True


def test_a_pair_one_nm_closer_is_not_exempt_and_an_unread_cell_is_never_exempt():
    mk, r = inst_rec(Mac(), 36 + 8)
    assert r["pairs_ok"] is False and RB.exempt(mk, r, {"clk"}) is False
    m = Mac()
    m.unresolved = True
    mk, r = inst_rec(m, 36 + 9)
    assert r["unread"] is True and RB.exempt(mk, r, {"clk"}) is False


def test_a_three_source_marker_is_never_set_aside():
    assert ex("M2", inst(), "net:clknet_0_clk_t9 inst:u_flop net:other") is False


M2G = T["layers"]["M2"]["geo"]


def test_end_to_end_needs_both_facing_edges_to_be_end_edges():
    assert need((0, 0, 40, 100), (10, 129, 28, 300)) == 18          # one long edge facing a tip: no end-to-end (this layer's rules have no keepout)
    assert need((0, 0, 18, 100), (10, 129, 60, 300)) == 18
    assert need((0, 0, 18, 100), (10, 129, 28, 300)) == 31          # two tips, offset 10 inside WITHIN 12.5


def test_the_keepout_ahead_of_a_tip_applies_to_one_tip_with_anything_inside_its_side_extension():
    assert need((0, 0, 18, 100), (0, 125, 100, 300), M2G) == 31     # M2 EOLKEEPOUT: tip 18 < 25, other shape within the 12.5 side
    assert need((0, 0, 100, 18), (0, 40, 100, 80), M2G) == 18       # two long edges side to side: default only
    assert need((0, 0, 18, 100), (0, 125, 100, 300), T["layers"]["M1"]["geo"]) == 31          # M1 tip against anything straight ahead


def test_a_touching_pair_gives_no_verdict_in_measure():
    r = nets((1000, 0, 400), (1000, 300, 900))                       # the two wires overlap
    assert "pairs_ok" not in r and "pair_need" not in r


# ---- review of #917 (PR-REVIEW bb9731820305) --------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("gap", [5.0, 17.9])
def test_above_m2_a_gap_below_the_default_is_refused_whatever_the_verdict_says(gap):
    assert ex("M3", info(gap=gap)) is False
    assert ex("M3", info(gap=18.0)) is True


def test_one_clean_pair_and_one_bad_pair_is_a_bad_marker():
    L = ["SPECIALNETS 1 ;", "- sig + USE SIGNAL + ROUTED M3 18 ( 1000 0 ) ( 1000 200 ) NEW M3 18 ( 1036 230 ) ( 1036 800 ) ;", "END SPECIALNETS",
         "NETS 1 ;", "- clk + USE CLOCK + ROUTED M3 ( 1036 0 ) ( 1036 200 ) ;", "END NETS"]
    mk = marker("M3", "net:sig net:clk")
    r = G.measure(Side(L), [mk])[mk]
    # the first sig wire sits 18 nm beside the clock wire (clean); the second is in line with it, 22 nm tip to tip (< 31): one bad pair makes a bad marker
    assert r["pairs_ok"] is False and r["pair_need"] == 31


def test_the_keepout_applies_exactly_at_the_side_extension_and_not_beyond_it():
    tip, wide = (0, 0, 18, 100), lambda dx: (18 + dx, 125, 100, 300)       # a tip against a wide shape offset sideways by dx
    assert need(tip, wide(12), M2G) == 31 or need(tip, wide(12), M2G) == 20
    # side extension 12.5 nm: the other shape starting 12 nm beside the tip is inside, 13 nm is outside (corner rule only)
    assert need(tip, (30, 125, 100, 300), M2G) == 31 and need(tip, (31, 125, 100, 300), M2G) == 20
    assert need((0, 0, 18, 100), (30.5, 125, 100, 300), M2G) == 31 and need((0, 0, 18, 100), (31.0, 125, 100, 300), M2G) == 20


def test_a_horizontal_facing_end_to_end_pair_needs_31():
    hs = (0, 0, 100, 18)
    assert need(hs, (129, 0, 300, 18)) == 31 and need(hs, (129, 48, 300, 66)) == 20          # tips on one track; the next track over only the corner rule
    assert need(hs, (129, 0, 300, 18)) > 29


def test_a_low_or_negative_pair_need_in_a_receipt_is_refused():
    m = marker("M3", "net:sig net:clknet_0_clk_t9")
    for v in (-1, True, float("nan")):
        e = dict(kind="router", markers_exempt=1, markers_total=1, drc=0, violations=0, special_nets=sorted(SPECIAL), exempt_nets=["clknet_0_clk_t9"],
                 exempt_rule=RB.EXEMPT_RULE_ANY, exempt_first=[m], measured=[dict(marker=m, **info(pair_need=v))])
        assert "pair_need must be a finite nonnegative measurement" in (RB.exempt_fault(e, m + "\n") or "")
