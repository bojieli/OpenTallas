"""softcs_spread: a packed column is found and stretched away from the pin-face macro; a sparse set is left alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import softcs_spread as S


def _column(x0=1100.0, nx=30, ny=300):
    return [(x0 + 0.3 * i, 500 + 0.27 * j) for i in range(nx) for j in range(ny)]


def test_pile_found_and_spread_west():
    seats = _column()
    p = S.piles(seats)
    assert len(p) == 1 and p[0][4] == len(seats)
    macros = [(1160.0, 480.0, 1270.0, 600.0), (700.0, 480.0, 900.0, 600.0)]
    side, free = S.room(p[0], macros, 1500.0)
    assert side == -1 and free > 150
    f, move = S.mapping(p[0], side, free, 2.5)
    assert f == 2.5
    after = [(move(x), y) for x, y in seats]
    assert max(x for x, _ in after) <= p[0][1] + 1e-6 and min(x for x, _ in after) < p[0][0] - 10
    assert abs(((move(1100.0) - 1100.0) / S.SITE) % 1) < 1e-6 or abs(((move(1100.0) - 1100.0) / S.SITE) % 1 - 1) < 1e-6


def test_sparse_left_alone():
    assert S.piles([(10.0 * i, 10.0 * i) for i in range(100)]) == []
