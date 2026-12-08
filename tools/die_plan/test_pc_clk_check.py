"""pc_clk_check: pure parts (placement transform, verdict never passes on nothing)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pc_clk_check as P


def test_place_keeps_the_rect_inside_the_placed_box():
    for o, w, h in (("R0", 10, 4), ("R180", 10, 4), ("MX", 10, 4), ("MY", 10, 4)):
        x0, y0, x1, y1 = P.place((100, 200), o, w, h, (1, 1, 3, 2))
        assert 100 <= x0 < x1 <= 100 + w and 200 <= y0 < y1 <= 200 + h and (x1 - x0, y1 - y0) == (2, 1)
    assert P.place((0, 0), "MX", 10, 4, (1, 1, 3, 2)) == (1, 2, 3, 3)


def test_verdict_never_passes_without_something_checked():
    ok = dict(real_rects=2, reaches_real_pin=True)
    assert P.verdict([], 0) == "NOT-RUN"
    assert P.verdict([dict(ok, real_rects=0)], 1) == "NOT-RUN"
    assert P.verdict([ok, dict(ok, reaches_real_pin=False)], 2) == "OPEN"
    assert P.verdict([ok], 1) == "PASS"
