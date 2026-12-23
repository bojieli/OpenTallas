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


@pytest.mark.parametrize("gap,bad", [(4, 1), (8, 1), (13, 1), (14, 1), (39, 1), (40, 1), (71, 1), (72, 0)])
def test_y_gaps(gap, bad):
    # 80 nm wide pins: wide class, 72 nm tip to tip too (SPACINGTABLE PARALLELRUNLENGTH 0); min-width wires keep 40 (test below)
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


@pytest.mark.parametrize("gap,bad", [(33, 1), (40, 1), (71, 1), (72, 0)])
def test_wide_pin_tip_to_tip_needs_72_when_projections_overlap(gap, bad):
    """80 nm wide M7 pin above a 32 nm pin (the b2b pairs): the LEF SPACINGTABLE PARALLELRUNLENGTH 0 row gives 72 nm for any facing edges, not only side by side"""
    a = (0, 0, 80, 432); b = (24, 432 + gap, 56, 432 + gap + 768)
    assert R.violates(a, b, "M7") == bool(bad)
    g, kind, m = R.pair_gap_nm(a, b, "M7")
    assert kind == "gap-in-y" and g == gap and m == 72


def test_thin_tip_to_tip_stays_40_and_wide_corner_stays_40():
    assert R.violates((0, 0, 32, 432), (0, 432 + 39, 32, 900), "M7") and not R.violates((0, 0, 32, 432), (0, 432 + 40, 32, 900), "M7")
    assert not R.violates((0, 0, 80, 432), (80 + 30, 432 + 30, 112 + 30, 900), "M7")        # corner distance 42.4 >= 40: the width table does not apply


def test_pair_min_xy_raises_both_axes_for_a_wide_wire_and_keeps_thin_values():
    # rx is the side-by-side minimum, ry the tip-to-tip minimum: a wide wire (>= 33 nm on M7) lifts BOTH to the LEF 72 nm
    wide, thin = (0, 0, 80, 432), (200, 0, 232, 432)
    assert R.pair_min_xy(wide, thin, "M7") == (72, 72)
    assert R.pair_min_xy(thin, wide, "M7") == (72, 72)
    assert R.pair_min_xy(thin, (400, 0, 432, 432), "M7") == (32, 40)      # two thin wires keep the plain directional values
    assert R.pair_min_xy(wide, thin, "M7", table={"M7": (32, 40)}) == (32, 40)   # a caller-supplied table is never raised
