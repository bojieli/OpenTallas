"""HEAD-REBUILD 12-22 (hd_spn): route_bind check exempts a clock/NDR Metal Spacing marker on ANY metal layer, but only where the measured gap
reaches every default rule of that layer (route_geom.tech rule_min = largest of SPACING, corner spacing, end-of-line end-to-end spacing).

The real case: M3, VDD against clknet_0_clk_t9, measured gap 35.8 nm against SPACING 18 / CORNERSPACING 20 / ENDTOEND 31.  The other source is a
supply net: the check must cover signal against PG as well.  A planted M3 marker with a true violation (gap below the rules) stays a violation; a
missing measurement (no rule_min, no gap, bool, nan) is a violation; M1/M2 behave as before and keep their receipt text."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402
import route_geom as G  # noqa: E402
from test_route_bind import sha  # noqa: E402
from test_route_bind_check_exempt import Check, entry, key, numbers, refused, rewrite, SAVED  # noqa: E402,F401

M3 = dict(spacing=18, rule_min=31, inst_on_net=True, gap=35.8)          # measured on hd_spn db3e142513b9 (both markers)
BOX2 = (0.3, 0.1, 0.337, 0.127)

TECH_M3 = """LAYER M3
  TYPE ROUTING ;
  DIRECTION VERTICAL ;
 WIDTH 0.018 ;
 SPACING 0.018 ;
 PROPERTY LEF58_SPACING
 " SPACING 0.018 ENDOFLINE 0.025 WITHIN 0.0125 ENDTOEND 0.031
 PARALLELEDGE 0.025 WITHIN 0.02 ; " ;
 PROPERTY LEF58_CORNERSPACING "
 CORNERSPACING CONVEXCORNER WIDTH 0.0 SPACING 0.02
   ;
 " ;
END M3
LAYER M4
  TYPE ROUTING ;
  DIRECTION HORIZONTAL ;
 WIDTH 0.024 ;
 SPACING 0.024 ;
END M4
"""


@pytest.fixture
def chk(tmp_path, monkeypatch):
    return Check(tmp_path, monkeypatch)


def test_the_tech_lef_gives_the_largest_default_rule_of_the_layer():
    L = G.tech(TECH_M3, 1000)["layers"]
    assert (L["M3"]["default"], L["M3"]["spacing"], L["M3"]["rule_min"]) == (18, 20, 31)        # spacing, corner, end-to-end
    assert (L["M4"]["default"], L["M4"]["rule_min"]) == (24, 24)                                  # a layer without the extra rules


def test_the_hd_spn_case_an_m3_clock_marker_against_vdd_at_a_legal_gap_is_exempt_and_the_receipt_says_so(chk):
    r = entry("net:VDD net:clknet_0_clk_t9", layer="M3", box=(481.698, 526.787, 481.731, 526.801))
    e = chk.run(r, special=("clknet_0_clk_t9",), gaps={key(r): M3})
    assert numbers(e) == (0, 1, 1, 1)
    assert e["exempt_rule"] == RB.EXEMPT_RULE_ANY and e["measured"] == [dict(marker=key(r), **M3)]
    assert "1 of 1 markers clock/NDR exempt (measured)" in e["how"] and "M1/M2" not in e["how"]
    assert RB.fault(chk.tmp / "base", e) is None and RB.find_receipt(chk.tmp / "base", None, sha(chk.p))["drc"] == 0


@pytest.mark.parametrize("layer", ["M3", "M4", "M5", "M9", "M10", "M13"])
def test_every_metal_layer_above_m2_follows_the_same_rule(chk, layer):
    r = entry("net:VDD net:clk", layer=layer)
    assert numbers(chk.run(r, gaps={key(r): M3}))[:3] == (0, 1, 1)


@pytest.mark.parametrize("gap,exempt", [(0, False), (10.0, False), (17.9, False), (18.0, False), (20.0, False), (30.9, False),
                                        (31.0, True), (35.8, True), (80.0, True)])
def test_the_gap_must_reach_every_default_rule_not_only_the_spacing(chk, gap, exempt):
    r = entry("net:VDD net:clk", layer="M3")
    e = chk.run(r, gaps={key(r): dict(M3, gap=gap)})
    assert (e["drc"], e.get("markers_exempt", 0)) == ((0, 1) if exempt else (1, 0))


@pytest.mark.parametrize("info", [
    dict(spacing=18, inst_on_net=True, gap=35.8),                       # no rule_min: the OLD measurement shape is not enough above M2
    dict(M3, rule_min=None), dict(M3, rule_min=True), dict(M3, rule_min=float("nan")), dict(M3, rule_min="31"),
    dict(M3, gap=None), dict(M3, gap=True), dict(M3, spacing=None), dict(M3, spacing=0)])
def test_a_missing_or_malformed_measurement_is_a_violation(chk, info):
    r = entry("net:VDD net:clk", layer="M3")
    e = chk.run(r, gaps={key(r): info})
    assert (e["drc"], e.get("markers_exempt", 0)) == (1, 0)


def test_the_planted_m3_violation_stays_a_violation_beside_a_legal_marker(chk):
    legal = entry("net:VDD net:clk", layer="M3")
    planted = entry("net:VDD net:clk", layer="M3", box=BOX2)           # a TRUE violation: 14 nm between the two shapes, SPACING 18
    e = chk.run(legal + planted, gaps={key(legal): M3, key(planted): dict(M3, gap=14.0)})
    assert numbers(e) == (1, 2, 1, 2) and e["exempt_first"] == [key(legal)]


def test_a_signal_net_pair_without_a_clock_or_ndr_net_is_never_exempt_on_any_layer(chk):
    r = entry("net:sig_a net:sig_b", layer="M3")
    assert chk.run(r, special=("clk",), gaps={key(r): M3})["drc"] == 1


def test_a_single_source_marker_above_m2_is_never_exempt(chk):
    r = entry("net:clk", layer="M3")
    e = chk.run(r, gaps={key(r): dict(M3, notch_clear=True)})          # even with a legal gap in the measurement: one source cannot be a gap
    assert e["drc"] == 1


@pytest.mark.parametrize("rule", ["Short", "Lef58EolKeepOut", "Corner Spacing", "Lef58SpacingEndOfLine"])
def test_another_rule_on_an_m3_clock_net_is_still_counted(chk, rule):
    r = entry("net:VDD net:clk", layer="M3", rule=rule)
    assert chk.run(r, gaps={key(r): M3})["drc"] == 1


def test_m1_and_m2_keep_their_old_rule_text_and_behaviour(chk):
    r = entry("net:VDD net:clk", layer="M2")
    e = chk.run(r, gaps={key(r): dict(spacing=18, inst_on_net=True, gap=18.0)})
    assert numbers(e) == (0, 1, 1, 1) and e["exempt_rule"] == RB.EXEMPT_RULE and "M1/M2 exempt" in e["how"]


@pytest.fixture
def genuine(chk):
    SAVED.clear()
    ok = entry("net:VDD net:clk", layer="M3")
    bad = entry("net:VDD net:clk", layer="M3", box=BOX2)
    chk.run(ok + bad, gaps={key(ok): M3, key(bad): dict(M3, gap=14.0)})
    d = chk.tmp / "base"
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is not None and numbers(RB.receipts(d)[0]) == (1, 2, 1, 2)
    return d, ok, bad


def test_turning_the_planted_violation_into_an_exemption_by_editing_the_receipt_is_refused(chk, genuine):
    d, ok, bad = genuine
    both = [dict(marker=key(ok), **M3), dict(marker=key(bad), **dict(M3, gap=14.0))]          # the genuine measurement of the planted marker
    assert refused(chk, d, drc=0, markers_exempt=2, measured=both, exempt_first=sorted([key(ok), key(bad)]))
    # (a receipt forged consistently in EVERY field with a legal-looking gap is the stated limit of any re-derivation, see exempt_fault)


def test_the_any_layer_receipt_cannot_wear_the_old_rule_text_and_the_old_text_cannot_be_dropped_in(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, exempt_rule=RB.EXEMPT_RULE) and refused(chk, d, exempt_rule="anything")


def test_a_measurement_below_the_rules_cannot_be_listed_as_exempt(chk, genuine):
    d, ok, bad = genuine
    low = [dict(marker=key(ok), **M3), dict(marker=key(bad), **dict(M3, gap=14.0, rule_min=1))]   # rule_min lowered by hand: 14 >= max(18, 1)? no
    assert refused(chk, d, drc=0, markers_exempt=2, measured=low, exempt_first=sorted([key(ok), key(bad)]))


def test_the_other_users_of_exempt_keep_the_old_layer_limit():
    """iter0 / the bind re-check call exempt() without any_layer: M3 stays counted there (their texts and receipts say M1/M2)"""
    r = entry("net:VDD net:clk", layer="M3")
    assert RB.exempt(key(r), M3, {"clk"}) is False and RB.exempt(key(r), M3, {"clk"}, any_layer=True) is True
    r1 = entry("net:VDD net:clk", layer="M1")
    assert RB.exempt(key(r1), dict(spacing=18, inst_on_net=True, gap=18.0), {"clk"}) is True


# M4..M7 of the real tech LEF (asap7_tech_1x_201209.lef) carry a SPACINGTABLE: wide metal (width >= 25 nm) needs 72 nm;
# M8/M9 up to 500 nm for wide long runs. rule_min has to include those values.
TECH_WIDE = """
LAYER M4
  TYPE ROUTING ;
 WIDTH 0.024 ;
 SPACING 0.024 ;
 PROPERTY LEF58_SPACING "
 SPACING 0.024 ENDOFLINE 0.025 WITHIN 0.04 ENDTOEND 0.04 ; " ;
 PROPERTY LEF58_CORNERSPACING "
 CORNERSPACING CONVEXCORNER CORNERONLY 0.048
 WIDTH 0.0 SPACING 0.04 ;
 " ;
  SPACINGTABLE
 PARALLELRUNLENGTH 0.0
 WIDTH 0.0 0.024
 WIDTH 0.025 0.072 ;
END M4
LAYER M8
  TYPE ROUTING ;
 WIDTH 0.04 ;
 SPACING 0.04 ;
  SPACINGTABLE
 PARALLELRUNLENGTH 0.0 0.39975 1.19975 1.79975
 WIDTH 0.0 0.04 0.04 0.04 0.04
 WIDTH 0.49975 0.04 0.04 0.04 0.5 ;
END M8
LAYER M5
  TYPE ROUTING ;
 WIDTH 0.024 ;
 SPACING 0.024 ;
  SPACINGTABLE TWOWIDTHS WIDTH 0.0 PRL 0.0 0.024 ;
END M5
"""


def test_the_spacing_table_values_are_part_of_rule_min():
    L = G.tech(TECH_WIDE, 1000)["layers"]
    assert L["M4"]["rule_min"] == 72 and L["M8"]["rule_min"] == 500
    assert L["M5"]["rule_min"] is None                      # a table form the parser does not read: never exempt
    assert "M10" not in L and "M13" not in L                # absent from the LEF: no measurement record, so no exemption


@pytest.mark.parametrize("gap,exempt", [(41, False), (50, False), (60, False), (71, False), (72, True), (73, True)])
def test_wide_metal_on_m4_needs_the_table_spacing(chk, gap, exempt):
    rm = G.tech(TECH_WIDE, 1000)["layers"]["M4"]["rule_min"]
    r = entry("net:VDD net:clk", layer="M4")
    e = chk.run(r, gaps={key(r): dict(spacing=24, rule_min=rm, gap=float(gap), inst_on_net=True)})
    assert (e["drc"], e.get("markers_exempt", 0)) == ((0, 1) if exempt else (1, 0))


def test_an_unreadable_table_gives_no_exemption_at_any_gap(chk):
    r = entry("net:VDD net:clk", layer="M5")
    e = chk.run(r, gaps={key(r): dict(spacing=24, rule_min=G.tech(TECH_WIDE, 1000)["layers"]["M5"]["rule_min"], gap=500.0, inst_on_net=True)})
    assert (e["drc"], e.get("markers_exempt", 0)) == (1, 0)


# ---- test debt named by PR-REVIEW-2 on #784 (fb08a44c134f): five mutants that survived -------------------------------------------------------

class FakeSide:
    """just what route_geom.measure reads: tech, library, unit, and the routed DEF as lines"""
    def __init__(self, T, layer, gap_x):
        self.T, self.lib, self.dbu = T, {}, 1000
        self.lines = ["SPECIALNETS 1 ;", "- VDD + USE POWER + ROUTED %s 36 ( 1000 0 ) ( 1000 1000 ) ;" % layer, "END SPECIALNETS",
                      "NETS 1 ;", "- clk + USE CLOCK + ROUTED %s ( %d 0 ) ( %d 1000 ) ;" % (layer, gap_x, gap_x), "END NETS"]

    def source(self):
        return iter(self.lines)


def marker_text(layer):
    return "Metal Spacing | srcs: net:VDD net:clk | bbox = (1.018, 0.200) - (1.061, 0.220) on Layer %s" % layer


@pytest.mark.parametrize("layer,expect", [("M3", 31), ("M4", 24)])
def test_measure_delivers_rule_min_above_m2(layer, expect):
    """if measure() stopped attaching rule_min the whole feature would silently turn off (hd_spn back to 2 markers)"""
    T = G.tech(TECH_M3, 1000)
    rec = G.measure(FakeSide(T, layer, 1070), [marker_text(layer)])[marker_text(layer)]
    assert rec["rule_min"] == expect and rec["gap"] > 0 and rec["spacing"] == T["layers"][layer]["default"]


def test_measure_leaves_rule_min_out_on_m1_and_m2():
    T = G.tech(TECH_M3.replace("LAYER M3", "LAYER M2").replace("END M3", "END M2"), 1000)
    rec = G.measure(FakeSide(T, "M2", 1070), [marker_text("M2")])[marker_text("M2")]
    assert "rule_min" not in rec


@pytest.mark.parametrize("layer", ["M2", "M14", "M20", "M0", "M30", "M1"])
def test_only_m3_to_m13_take_the_any_layer_exemption(chk, layer):
    """the layer regex is exact: M14 and above (a LEF that carries them) and M0 are not exempt at any gap; M1/M2 keep the old rule (spacing only)"""
    r = entry("net:VDD net:clk", layer=layer)
    e = chk.run(r, gaps={key(r): dict(spacing=18, rule_min=31, inst_on_net=True, gap=500.0)})
    if layer in ("M1", "M2"):
        assert e["drc"] == 0 and e["exempt_rule"] == RB.EXEMPT_RULE                           # the old rule, not the any-layer text
    else:
        assert e["drc"] == 1 and e.get("markers_exempt", 0) == 0


@pytest.mark.parametrize("bad", ["31", True, float("nan"), -1, 0, None, [31]])
def test_a_receipt_whose_rule_min_is_not_a_positive_number_is_refused(chk, bad):
    r = entry("net:VDD net:clk", layer="M3")
    e = chk.run(r, gaps={key(r): M3})
    d = json.loads((chk.tmp / "base" / "route_binding.json").read_text())
    d["entries"][-1]["measured"][0]["rule_min"] = bad
    (chk.tmp / "base" / "route_binding.json").write_text(json.dumps(d))
    why = RB.exempt_fault(d["entries"][-1], "")
    assert why is not None
    if bad != 0:                              # zero is a number: the type check passes it, exempt() re-derivation refuses it; everything else is stopped by the type check itself
        assert "rule_min must be a finite nonnegative measurement" in why


def test_the_width_in_a_table_row_is_not_a_spacing():
    """WIDTH 0.9 0.04: the first number of a row is the wire width, not a spacing; rule_min stays 40 nm"""
    tech = "LAYER M6\n  TYPE ROUTING ;\n WIDTH 0.032 ;\n SPACING 0.032 ;\n  SPACINGTABLE\n PARALLELRUNLENGTH 0.0\n WIDTH 0.0 0.032\n WIDTH 0.9 0.04 ;\nEND M6\n"
    assert G.tech(tech, 1000)["layers"]["M6"]["rule_min"] == 40
