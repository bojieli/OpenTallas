"""die_pg_cell_stacks: column search and clash test (no OpenROAD).  Via boxes are the ASAP7 tech vias."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_pg_cell_stacks as S  # noqa: E402

LOWER = [[("M1", (-9, -11, 9, 11)), ("M2", (-14, -9, 14, 9)), ("V1", (-9, -9, 9, 9))],
         [("M6", (-27, -16, 27, 16)), ("M7", (-16, -27, 16, 27)), ("V6", (-16, -16, 16, 16))]]
TOP = [("M7", (-16, -27, 16, 27)), ("M8", (-27, -20, 27, 20)), ("V7", (-16, -16, 16, 16))]
CELL = (1000, 0, 1400, 270)
STRIPES = [(1920, 2400, 0, 10000), (6240, 6720, 0, 10000)]


def search(obstacles=(), other=(), stripes=STRIPES, y=0):
    o, p = S.Index(), S.Index()
    for lay, b in obstacles:
        o.add(lay, b, "sig")
    for lay, b in other:
        p.add(lay, b, "VDD")
    return S.find_stack(CELL, y, stripes, LOWER, TOP, o, p)


def test_clash_margin_and_abutment():
    i = S.Index(100)
    i.add("M1", (0, 0, 10, 10), "n1")
    assert i.clash("M1", (10, 0, 20, 10)) is None                  # abutting is not an overlap
    assert i.clash("M1", (10, 0, 20, 10), 1) == "n1"
    assert i.clash("M1", (28, 0, 40, 10), 18) is None and i.clash("M1", (27, 0, 40, 10), 18) == "n1"
    assert i.clash("M2", (0, 0, 10, 10)) is None
    i.add("M1", (90, 90, 450, 110), "long")                        # spans several bins
    assert i.clash("M1", (400, 100, 401, 101)) == "long"


def test_free_cell_takes_first_column_and_nearest_stripe():
    x, yc, shapes, strap, marg = search()
    assert (x, yc, marg) == (1040, 2160, S.MARG)
    assert strap == (1024, -27, 1056, 2187) and ("M7", strap) in shapes
    assert not any(lay == "M8" for lay, _b in shapes)              # the M8 pad lands on its own stripe


def test_column_moves_past_a_signal_shape():
    x, _yc, shapes, _strap, marg = search(obstacles=[("M7", (1000, 500, 1100, 600))])    # across the strap
    assert x == 1148 and marg == S.MARG                            # 1100 + MARG <= x - 16 on the 18 dbu grid from 1040
    assert all(b[0] >= 1100 + S.MARG for lay, b in shapes if lay == "M7")


def test_zero_margin_fallback_and_no_column():
    # M1 free only in 1103..1121, exactly one VIA12 pad wide: only column 1112 fits, and only at zero margin
    obst = [("M1", (900, -5, 1103, 5)), ("M1", (1121, -5, 1500, 5))]
    x, _yc, _s, _t, marg = search(obstacles=obst)
    assert (x, marg) == (1112, 0)
    assert search(obstacles=[("M2", (900, -5, 1500, 5))]) is None


def test_other_net_stack_is_an_obstacle():
    x = search(other=[("M7", (1030, 100, 1050, 200))])[0]
    assert x > 1050 + S.MARG


def test_stripe_piece_must_cover_the_column():
    x, yc = search(stripes=[(1920, 2400, 1200, 10000), (6240, 6720, 0, 10000)])[:2]
    assert (x, yc) == (1040, 6480)                                 # nearest piece does not cover x: the next one
    assert search(stripes=[(1920, 2400, 5000, 10000)]) is None


def test_nearest_stripes_order():
    st = [(y - 240, y + 240, 0, 1) for y in range(0, 100000, 1000)]
    want = sorted(st, key=lambda s: abs((s[0] + s[1]) // 2 - 50500))[:60]
    assert S.nearest_stripes(st, 50500) == want
    assert S.nearest_stripes(st, 0, 2) == st[:2]


def test_rails_follow_the_placed_pins():
    r0 = [("VSS", (0, -9, 108, 9)), ("VDD", (0, 261, 108, 279))]
    assert S.rail_ys(r0) == {"VSS": 0, "VDD": 270}
    flipped = [("VSS", (0, 261, 108, 279)), ("VDD", (0, -9, 108, 9))]
    assert S.rail_ys(flipped) == {"VSS": 270, "VDD": 0}
    with pytest.raises(ValueError, match="VDD"):
        S.rail_ys(r0[:1])


def test_cell_selection():
    blocks = [(0, 0, 1000, 1000)]
    boxes = {"in": (10, 10, 20, 20), "out": (2000, 0, 2100, 270), "edge": (990, 0, 1090, 270)}
    with pytest.raises(ValueError, match="edge"):
        S.select_cells(boxes, blocks, [])
    assert S.select_cells(boxes, blocks, ["edge"]) == ["edge", "out"]
    assert S.select_cells(boxes, blocks, ["edge", "in"]) == ["edge", "in", "out"]
    with pytest.raises(ValueError, match="nope"):
        S.select_cells(boxes, blocks, ["nope"])
