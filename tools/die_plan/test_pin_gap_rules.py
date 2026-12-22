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
    assert R.violates((0, 0, 80, 432), (80 + gap, 0, 112, 432), "M7") == bool(bad)


@pytest.mark.parametrize("gap,bad", [(4, 1), (8, 1), (13, 1), (14, 1), (39, 1), (40, 0)])
def test_y_gaps(gap, bad):
    assert R.violates((0, 0, 80, 432), (0, 432 + gap, 80, 864), "M7") == bool(bad)


def test_same_pin_pair_is_skipped():
    rows = [("a", "M7", 0, 0, 0.08, 0.432), ("a", "M7", 0, 0.436, 0.08, 0.9), ("b", "M7", 0, 0.9 + 0.004, 0.08, 1.3)]
    got = G.check(rows, G.DEFAULT_RULES)
    assert [(p, q) for p, q, *_ in got] == [("a", "b")]      # a-a (4 nm) skipped, a-b reported


@pytest.mark.parametrize("a,b,kind,bad", [
    ((0, 0, 80, 100), (100, 120, 180, 220), "corner", 1),      # dx 20, dy 20, euclid 28.3 < 32 (x rule, dx >= dy)
    ((0, 0, 80, 100), (110, 130, 190, 230), "corner", 0),      # dx 30, dy 30: euclid 42.4 >= 32
    ((0, 0, 80, 100), (90, 136, 170, 236), "corner", 1),       # dx 10, dy 36: euclid 37.4 < 40 (y rule, dy > dx)
    ((0, 0, 80, 100), (90, 150, 170, 250), "corner", 0),       # dx 10, dy 50: euclid 51 >= 40
])
def test_corner_rule(a, b, kind, bad):
    g, k, m = R.pair_gap_nm(a, b, "M7")
    assert k == kind and (g < m) == bool(bad)
