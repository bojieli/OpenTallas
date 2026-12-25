import ast, collections, random, sys
from pathlib import Path
src = Path(__file__).resolve().parent.joinpath("m8_open.py").read_text()
a = src.index("def merge_rects"); b = src.index("stat = collections.Counter()")
ns = {"collections": collections}
exec(src[a:b], ns)
merge_rects = ns["merge_rects"]


def area_cells(rs):
    cells = set()
    for x0, y0, x1, y1 in rs:
        for x in range(x0, x1):
            for y in range(y0, y1):
                cells.add((x, y))
    return cells


def test_merge_keeps_the_union_exactly_and_never_grows_the_count():
    rnd = random.Random(7)
    for _ in range(200):
        rs = []
        for _ in range(rnd.randint(1, 14)):
            x0, y0 = rnd.randint(0, 8), rnd.randint(0, 8)
            rs.append((x0, y0, x0 + rnd.randint(1, 4), y0 + rnd.randint(1, 4)))
        m = merge_rects(rs)
        assert area_cells(m) == area_cells(rs)
        assert len(m) <= len(set(rs))


def test_track_rows_join_into_one_rect():
    rs = [(0, 0, 3, 2), (3, 0, 6, 2), (6, 0, 9, 2), (0, 5, 3, 7)]
    assert merge_rects(rs) == [(0, 0, 9, 2), (0, 5, 3, 7)]
