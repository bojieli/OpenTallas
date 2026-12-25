import pytest
import pin_gap_rules as R
import view_pin_gap as G


def test_m7_directional_values():
    assert (R.min_gap_nm("M7", "x"), R.min_gap_nm("M7", "y")) == (32, 40)


def test_stops_on_empty_unknown_or_bad_axis():
    for args in (("M7", "x", {}), ("M99", "x", None), ("M7", "z", None)):
        with pytest.raises(R.RuleError):
            R.min_gap_nm(*args)


def test_dbu_conversion():
    assert R.to_nm(713552, 1000) == 713552 and R.to_nm(7135520, 10000) == 713552
    with pytest.raises(R.RuleError):
        R.to_nm(5, 3000)


@pytest.mark.parametrize("gap,bad", [(4, 1), (8, 1), (13, 1), (14, 1), (31, 1), (32, 0), (39, 0)])
def test_x_gaps(gap, bad):
    # minimum-width (32 nm) M7 wires: the 32 nm side rule
    assert R.violates((0, 0, 32, 432), (32 + gap, 0, 64, 432), "M7") == bool(bad)


@pytest.mark.parametrize("layer,w,gap,bad", [("M7", 33, 71, 1), ("M7", 33, 72, 0), ("M7", 80, 71, 1), ("M7", 80, 72, 0),
                                              ("M7", 32, 40, 0), ("M7", 32, 31, 1)])
def test_wide_m7_needs_72_in_x(layer, w, gap, bad):
    assert R.violates((0, 0, w, 432), (w + gap, 0, 2 * w + gap, 432), layer) == bool(bad)


def test_wide_wire_rule_applies_if_only_one_wire_is_wide():
    assert R.violates((0, 0, 32, 432), (32 + 60, 0, 32 + 60 + 80, 432), "M7")
    assert not R.violates((0, 0, 32, 432), (32 + 72, 0, 32 + 72 + 80, 432), "M7")


@pytest.mark.parametrize("layer,w,gap,bad", [("M4", 24, 24, 0), ("M4", 24, 23, 1), ("M4", 25, 71, 1), ("M4", 25, 72, 0),
                                              ("M6", 32, 32, 0), ("M6", 33, 71, 1), ("M6", 33, 72, 0)])
def test_horizontal_layers_side_is_y(layer, w, gap, bad):
    assert R.violates((0, 0, 500, w), (0, w + gap, 500, 2 * w + gap), layer) == bool(bad)


def test_m4_tip_to_tip_40_and_m2_m3_tip_31():
    assert R.violates((0, 0, 100, 24), (139, 0, 239, 24), "M4") and not R.violates((0, 0, 100, 24), (140, 0, 240, 24), "M4")
    assert R.violates((0, 0, 100, 18), (130, 0, 230, 18), "M2") and not R.violates((0, 0, 100, 18), (131, 0, 231, 18), "M2")
    assert R.violates((0, 0, 18, 100), (0, 130, 18, 230), "M3") and not R.violates((0, 0, 18, 100), (0, 131, 18, 231), "M3")


def test_table_matches_the_lef_file_when_present():
    import os, re
    here = os.path.dirname(os.path.abspath(__file__))
    lef = os.path.join(here, "..", "..", "physical", "common_flow", "stack13", "stack13.lef")
    if not os.path.exists(lef):
        pytest.skip("stack13.lef not in this checkout")
    txt = open(lef).read()
    for L, t in R.LEF_TECH.items():
        blk = re.search(r"^LAYER %s\s*$(.*?)^END %s" % (L, L), txt, re.S | re.M).group(1)
        assert round(float(re.search(r"^\s*WIDTH ([\d.]+) ;", blk, re.M).group(1)) * 1000) == t["width"], L
        assert abs(float(re.search(r"^\s*AREA ([\d.]+) ;", blk, re.M).group(1)) * 1e6 - t["area"]) < 1e-6, L
        assert ("VERTICAL" in re.search(r"DIRECTION (\w+)", blk).group(1)) == (t["dir"] == "V"), L
        if t["wide_w"]:
            m = re.search(r"WIDTH 0\.0 ([\d.]+)\s+WIDTH ([\d.]+) ([\d.]+) ;", blk)
            assert (round(float(m.group(1)) * 1000), round(float(m.group(2)) * 1000), round(float(m.group(3)) * 1000)) == \
                   (t["side"], t["wide_w"], t["wide_gap"]), L


def test_corner_uses_lef_corner_spacing():
    assert R.violates((0, 0, 32, 100), (32 + 33, 100 + 1, 100, 200), "M7")      # euclid 33.0 < 40
    assert not R.violates((0, 0, 32, 100), (32 + 30, 100 + 30, 100, 200), "M7")  # euclid 42.4 >= 40


def test_trim_check_area_width_coverage():
    old = (0, 0, 32, 400)
    assert R.trim_check(old, (0, 0, 32, 100), "M7") == []                       # 3200 nm2 >= 2187.5
    assert any(s.startswith("area") for s in R.trim_check(old, (0, 0, 32, 60), "M7"))      # 1920 < 2187.5
    assert R.trim_check(old, (0, 0, 32, 60), "M7", same_net_metal=[(0, 60, 32, 90)]) == []  # merged same-net metal restores the area
    assert any(s.startswith("width") for s in R.trim_check(old, (0, 0, 30, 400), "M7"))
    assert any(s.startswith("coverage") for s in R.trim_check(old, (0, 0, 32, 100), "M7", must_cover=[(0, 90, 32, 120)]))
    assert any(s.startswith("inside") for s in R.trim_check(old, (0, 0, 32, 500), "M7"))
    assert R.min_area_nm2("M4") == 2000 and R.min_area_nm2("M8") == 7520


@pytest.mark.parametrize("gap,bad", [(4, 1), (8, 1), (13, 1), (14, 1), (39, 1), (40, 0)])
def test_y_gaps(gap, bad):
    assert R.violates((0, 0, 80, 432), (0, 432 + gap, 80, 864), "M7") == bool(bad)


def test_same_pin_pair_is_skipped():
    rows = [("a", "M7", 0, 0, 0.08, 0.432), ("a", "M7", 0, 0.436, 0.08, 0.9), ("b", "M7", 0, 0.9 + 0.004, 0.08, 1.3)]
    got = G.check(rows, G.DEFAULT_RULES)
    assert [(p, q) for p, q, *_ in got] == [("a", "b")]      # a-a (4 nm) skipped, a-b reported


@pytest.mark.parametrize("a,b,kind,bad", [
    ((0, 0, 80, 100), (100, 120, 180, 220), "corner", 1),      # dx 20, dy 20, euclid 28.3 < 40 (LEF corner spacing)
    ((0, 0, 80, 100), (110, 130, 190, 230), "corner", 0),      # dx 30, dy 30: euclid 42.4 >= 40
    ((0, 0, 80, 100), (90, 136, 170, 236), "corner", 1),       # dx 10, dy 36: euclid 37.4 < 40
    ((0, 0, 80, 100), (90, 150, 170, 250), "corner", 0),       # dx 10, dy 50: euclid 51 >= 40
])
def test_corner_rule(a, b, kind, bad):
    g, k, m = R.pair_gap_nm(a, b, "M7")
    assert k == kind and (g < m) == bool(bad)


def test_view_pin_gap_and_pinfix_use_the_same_wide_rule():
    import pinfix_core as C
    rows = [("a", "M7", 0, 0, 0.08, 0.432), ("b", "M7", 0.08 + 0.05, 0, 0.21, 0.432)]      # 80 nm wires, 50 nm apart: < 72
    assert G.check(rows, G.DEFAULT_RULES)
    boxes = [["M7", 0, 0, 80, 432, "a"], ["M7", 130, 0, 210, 432, "b"]]
    rep, _ = C.analyse("m", boxes, R.min_gap_nm, 1000, pair_rule=R.pair_min_xy, max_rule=R.max_gap_nm)
    assert len(rep) == 1 and rep[0]["rule_x_nm"] == 72
    thin = [("a", "M7", 0, 0, 0.032, 0.432), ("b", "M7", 0.032 + 0.05, 0, 0.114, 0.432)]
    assert not G.check([thin[0], ("b", "M7", 0.082, 0, 0.114, 0.432)], G.DEFAULT_RULES)       # both 32 nm wide, 50 nm apart: fine


# ---- rules_wide (COORD 12-24): the 72 nm tip-to-tip rule of the stack13.lef SPACINGTABLE PARALLELRUNLENGTH 0 row is a SEPARATE verdict --------------
def _old_pair_gap_nm(a, b, layer, table=None):
    """the deck-level pair_gap_nm as merged on main before the rules_wide split (reference for the differential test below)"""
    rx, ry = R.min_gap_nm(layer, "x", table), R.min_gap_nm(layer, "y", table)
    dx = max(b[0] - a[2], a[0] - b[2])
    dy = max(b[1] - a[3], a[1] - b[3])
    tech = R.LEF_TECH.get(layer) if table is None else None
    wide = bool(tech and tech["wide_w"] and max(R._width(a), R._width(b)) >= tech["wide_w"])
    if dx < 0 and dy < 0:
        return 0.0, "overlap", max(rx, ry)
    if dy < 0:
        return dx, "gap-in-x", (tech["wide_gap"] if wide and tech["dir"] == "V" else rx)
    if dx < 0:
        return dy, "gap-in-y", (tech["wide_gap"] if wide and tech["dir"] == "H" else ry)
    if dx == 0 or dy == 0:
        side_x = tech is not None and tech["dir"] == "V"
        if dy == 0 and dx > 0:
            return dx, "gap-in-x", (tech["wide_gap"] if wide and side_x else rx)
        if dx == 0 and dy > 0:
            return dy, "gap-in-y", (tech["wide_gap"] if wide and tech is not None and tech["dir"] == "H" else ry)
    g = (dx * dx + dy * dy) ** 0.5
    if tech:
        return g, "corner", tech["corner"]
    return g, "corner", rx if dx >= dy else ry


def test_deck_pair_gap_is_unchanged_by_the_rules_wide_split():
    import random
    rnd = random.Random(931)
    for _ in range(4000):
        layer = rnd.choice(["M2", "M4", "M5", "M6", "M7", "M8", "M9"])
        def box():
            x, y = rnd.randrange(0, 300), rnd.randrange(0, 300)
            return (x, y, x + rnd.choice([24, 25, 32, 33, 40, 80]), y + rnd.choice([32, 90, 432]))
        a, b = box(), box()
        assert R.pair_gap_nm(a, b, layer) == _old_pair_gap_nm(a, b, layer), (a, b, layer)
        assert R.pair_gap_nm(a, b, layer, {layer: (32, 40)}) == _old_pair_gap_nm(a, b, layer, {layer: (32, 40)})


@pytest.mark.parametrize("gap,deck_bad,wide_bad", [(33, 1, 1), (39, 1, 1), (40, 0, 1), (71, 0, 1), (72, 0, 0)])
def test_wide_pin_tip_to_tip_is_clean_at_40_for_the_deck_and_needs_72_for_rules_wide(gap, deck_bad, wide_bad):
    """80 nm wide M7 pin above a 32 nm pin (the b2b pairs): the deck has tip-to-tip 40; SPACINGTABLE PARALLELRUNLENGTH 0 gives 72 for any facing edges"""
    a = (0, 0, 80, 432); b = (24, 432 + gap, 56, 432 + gap + 768)
    assert R.violates(a, b, "M7") == bool(deck_bad) and R.violates_wide(a, b, "M7") == bool(wide_bad)
    g, kind, m = R.pair_gap_wide_nm(a, b, "M7")
    assert kind == "gap-in-y" and g == gap and m == 72
    assert R.pair_gap_nm(a, b, "M7")[2] == 40


@pytest.mark.parametrize("layer,a,b", [("M4", (0, 0, 432, 25), (0, 25 + 50, 432, 25 + 50 + 25)),            # M4 horizontal: side by side in y
                                       ("M5", (0, 0, 25, 432), (25 + 50, 0, 25 + 50 + 25, 432)),            # M5 vertical: side by side in x
                                       ("M6", (0, 0, 432, 33), (0, 33 + 50, 432, 33 + 50 + 33)),
                                       ("M7", (0, 0, 33, 432), (33 + 50, 0, 33 + 50 + 33, 432))])
def test_wide_side_by_side_is_72_in_both_verdicts(layer, a, b):
    assert R.violates(a, b, layer) and R.violates_wide(a, b, layer)


def test_rules_wide_keeps_thin_wires_corners_overlap_and_the_other_layers_at_the_deck_values():
    assert R.violates_wide((0, 0, 32, 432), (0, 432 + 39, 32, 900), "M7") and not R.violates_wide((0, 0, 32, 432), (0, 432 + 40, 32, 900), "M7")   # 32 nm wires: 40
    assert not R.violates_wide((0, 0, 80, 432), (80 + 30, 432 + 30, 112 + 30, 900), "M7")          # corner distance 42.4 >= 40: the width table does not apply
    assert R.pair_gap_wide_nm((0, 0, 80, 432), (50, 100, 130, 500), "M7")[1] == "overlap"
    for L in ("M8", "M9"):                                                                             # no wide row on M8 / M9
        assert not R.violates_wide((0, 0, 80, 432), (0, 432 + 40, 80, 900), L) and R.pair_gap_wide_nm((0, 0, 80, 432), (0, 472, 80, 900), L)[2] == 40
    assert R.pair_gap_wide_nm((0, 0, 80, 432), (0, 432 + 40, 80, 900), "M7", {"M7": (32, 40)})[2] == 40   # a caller-supplied table is never raised


def test_pair_min_xy_stays_the_deck_pair_minimum_wide_lifts_the_side_by_side_axis_only():
    wide, thin = (0, 0, 80, 432), (200, 0, 232, 432)
    assert R.pair_min_xy(wide, thin, "M7") == (72, 40) and R.pair_min_xy(thin, wide, "M7") == (72, 40)      # V layer: x is side by side, y is tip to tip
    assert R.pair_min_xy(thin, (400, 0, 432, 432), "M7") == (32, 40)
    assert R.pair_min_xy((0, 0, 432, 80), (0, 200, 432, 232), "M6") == (40, 72)                            # H layer: y is side by side
    assert R.pair_min_xy(wide, thin, "M7", table={"M7": (32, 40)}) == (32, 40)
