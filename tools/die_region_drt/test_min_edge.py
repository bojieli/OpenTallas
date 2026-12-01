import sys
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
