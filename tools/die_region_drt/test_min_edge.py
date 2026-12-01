import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import min_edge as M  # noqa: E402

# HEAD window: M8 stub from the VIA78 on the M7 track (x 912) to the wide wire on the M9 track (x 920)
JOG = [(872, 120, 960, 200), (880, 120, 960, 240), (872, 120, 952, 200)]


def test_stacked_via_offset_is_a_short_edge_and_the_fill_removes_it():
    assert M.short_edges(JOG) == [(872, 200, 880, 200)]
    add, left = M.fills(JOG)
    assert add == [(872, 120, 960, 240)] and left == []
    assert M.short_edges(JOG + add) == []


def test_clean_metal_is_left_alone():
    clean = [(0, 0, 1000, 80), (920, 0, 1000, 600), (0, 0, 80, 80)]
    assert M.short_edges(clean) == [] and M.fills(clean) == ([], [])


def test_a_fill_stays_local_on_a_long_wire():
    r = [(0, 0, 100000, 80), (-8, 0, 72, 80), (0, 0, 80, 200), (-8, 40, 72, 120)]
    add, left = M.fills(r)
    assert left == [] and all(f[2] <= 200 for f in add)


def test_sweep_matches_a_unit_grid_reference():
    def reference(rects, n):
        cells = {(x, y) for x0, y0, x1, y1 in rects for x in range(x0, x1) for y in range(y0, y1)}
        out = []
        for swap in (False, True):
            for a in range(31):
                start, side = 0, None
                for b in range(32):
                    lo, hi = (((b, a - 1), (b, a)) if swap else ((a - 1, b), (a, b)))
                    now = (lo in cells) if (lo in cells) != (hi in cells) else None
                    if now != side:
                        if side is not None and b - start < n:
                            out.append((start, a, b, a) if swap else (a, start, a, b))
                        start, side = b, now
        return sorted(out)

    rng = random.Random(7)
    for _ in range(400):
        rects = []
        for _ in range(rng.randint(1, 8)):
            x, y = rng.randrange(24), rng.randrange(24)
            rects.append((x, y, x + rng.randint(1, 6), y + rng.randint(1, 6)))
        assert M.short_edges(rects, 4) == reference(rects, 4), rects


def test_a_long_net_with_thousands_of_shapes_is_quick():
    rects = [(i * 100, 0, i * 100 + 180, 80) for i in range(5000)]
    t = time.time()
    assert M.short_edges(rects) == [] and time.time() - t < 5
