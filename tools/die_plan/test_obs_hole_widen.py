import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pytest
import obs_hole_widen as H

NEED8 = 40 + 2 * 40


def test_t46_12_m8_hole_40nm_widened_to_120():
    lo = (28151237, 7614300, 28195845, 7614420)
    hi = (28151237, 7614460, 28195845, 7614580)
    out, rep = H.widen([lo, hi], "y", NEED8, 40)
    assert rep["widened"] == 1 and rep["refused"] == []
    # the strips overlap over their whole length, so the whole pair is trimmed 40 nm each: hole 7614380..7614500 = 120 nm, strips never grow
    assert sorted(out) == [(28151237, 7614300, 28195845, 7614380), (28151237, 7614500, 28195845, 7614580)]


def test_window_is_the_overlap_of_the_two_strips():
    a = (0, 0, 1000, 120)
    b = (400, 160, 2000, 280)           # gap 40, overlap x 400..1000
    out, rep = H.widen([a, b], "y", NEED8, 40)
    assert rep["widened"] == 1
    trimmed = [r for r in out if r[1] == 0 and r[3] == 80]
    assert trimmed == [(400, 0, 1000, 80)]
    assert (400, 200, 1000, 280) in out and (1000, 160, 2000, 280) in out


def test_m1_vertical_layer_x_axis():
    need = 18 + 2 * 18                   # 54
    a = (0, 0, 100, 500)
    b = (118, 100, 300, 400)             # gap 18 in x, overlap y 100..400
    out, rep = H.widen([a, b], "x", need, 40)
    assert rep["widened"] == 1
    assert (82, 100, 100, 400) not in out and (0, 100, 82, 400) in out or (0, 100, 82, 400) in out
    gap_min = min(r[0] for r in out if 118 <= r[0] + 36) if False else None
    mid_a = [r for r in out if r[1] == 100 and r[3] == 400 and r[0] == 0][0]
    mid_b = [r for r in out if r[1] == 100 and r[3] == 400 and r[2] == 300][0]
    assert mid_b[0] - mid_a[2] >= need


def test_wide_gap_and_zero_gap_untouched_and_never_grows():
    a = (0, 0, 100, 100)
    for b in ((0, 100, 100, 200), (0, 220, 100, 300), (500, 140, 600, 200)):   # touching, gap 120, no x overlap
        out, rep = H.widen([a, b], "y", NEED8, 40)
        assert rep["widened"] == 0 and sorted(out) == sorted([a, b])


def test_trim_above_bloat_is_refused_not_applied():
    a = (0, 0, 100, 100)
    b = (0, 110, 100, 200)               # gap 10, shortfall 110 -> 55 each > 40
    out, rep = H.widen([a, b], "y", NEED8, 40)
    assert rep["widened"] == 0 and len(rep["refused"]) == 1 and sorted(out) == sorted([a, b])
    out, rep = H.widen([a, b], "y", NEED8, 60)
    assert rep["widened"] == 1


def test_bad_need():
    with pytest.raises(ValueError):
        H.widen([(0, 0, 1, 1)], "y", 0, 40)
