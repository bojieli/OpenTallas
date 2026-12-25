import collections
from pathlib import Path

src = Path(__file__).resolve().parent.joinpath("bay_box_open.py").read_text()
a = src.index("def sub("); b = src.index("stat = collections.Counter()")
assert "M7,M8" in src[:src.index("boxes = []")]  # M8 is opened by default
ns = {"collections": collections}
exec(src[a:b], ns)
sub = ns["sub"]


def cells(rs):
    return {(x, y) for x0, y0, x1, y1 in rs for x in range(x0, x1) for y in range(y0, y1)}


def test_cut_keeps_exactly_the_cover_outside_the_box():
    cover, box = (0, 0, 20, 6), (8, 2, 12, 4)
    pieces = sub(cover, box)
    assert cells(pieces) == cells([cover]) - cells([box]) and len(pieces) == 4
    assert all(p[0] < p[2] and p[1] < p[3] for p in pieces)


def test_box_outside_or_covering_the_rect():
    assert sub((0, 0, 4, 4), (10, 10, 12, 12)) == [(0, 0, 4, 4)]
    assert sub((2, 2, 4, 4), (0, 0, 10, 10)) == []


def test_real_add_is_bloated_clipped_to_box_and_optionally_to_the_cover():
    real_add = ns["real_add"]
    assert real_add((10, 10, 12, 12), (0, 0, 20, 20), None, 3) == (7, 7, 15, 15)
    assert real_add((10, 10, 12, 12), (9, 9, 20, 20), None, 3) == (9, 9, 15, 15)
    assert real_add((10, 10, 12, 12), (0, 0, 20, 20), (0, 0, 11, 30), 3) == (7, 7, 11, 15)
    assert real_add((50, 50, 52, 52), (0, 0, 20, 20), None, 3) is None
