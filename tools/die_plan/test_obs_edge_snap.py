import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pytest
import obs_edge_snap as S

# M8: horizontal, width 40, spacing 40, pitch 80, track centers y = 40 mod 80 (asap7 tile: 13205400 + 80k)
M8 = [40 + 80 * k for k in range(0, 400)]
R8 = S.reach_nm(40, 40)           # 60
# M1: vertical, 18 wide, 18 spacing, via enclosure 11 along x? use pitch 36 tracks x = 18 mod 36
M1 = [18 + 36 * k for k in range(0, 400)]
R1 = S.reach_nm(18, 18, 9)        # 27


def test_reach():
    assert R8 == 60 and R1 == 27 and S.reach_nm(18, 18, 14) == 32


def test_m8_edge_y180_clears_wire_and_enclosure():
    # obstruction starts at y=.180 above a hole: edge 3 nm / 7 nm off the clearance position
    for e in (5180, 5183, 5187, 5160):                      # 5100 is a track center? 5160=40+80*64
        p = S.snap_low(e, M8, R8)
        assert p <= e                                        # grows into the hole, never shrinks
        t = max(t for t in M8 if t + R8 <= p)
        assert p - (t + 20) >= 40                            # wire on the nearest usable track clears by >= spacing
        assert t + 80 - 20 <= p                             # next track would overlap the obstruction: blocked, not flush


def test_m8_flush_case_from_marker():
    # obstruction edge 1 nm inside the wire-top position of track t (router lays the wire flush on it)
    t = 40 + 80 * 100
    e = t + 20 - 1
    p = S.snap_low(e, M8, R8)
    assert p <= e and p - (t - 80 + 20) >= 40            # highest usable track is t-80 with full spacing
    assert t - 20 <= p                                    # track t itself is now blocked, not flush


def test_high_edge_symmetric():
    for e in (8000, 8003, 8037):
        p = S.snap_high(e, M8, R8)
        assert p >= e
        t = min(t for t in M8 if t - R8 >= p)
        assert (t - 20) - p >= 40


def test_m1_case_vertical_layer_x_edges():
    r = (1000, 5000, 1123, 5400)
    s = S.snap_rect(r, "x", M1, R1)
    assert s[1] == 5000 and s[3] == 5400                     # y untouched on a vertical layer
    assert s[0] <= 1000 and s[2] >= 1123
    t = max(t for t in M1 if t + R1 <= s[0])
    assert s[0] - (t + 9) >= 18
    t2 = min(t for t in M1 if t - R1 >= s[2])
    assert (t2 - 9) - s[2] >= 18


def test_idempotent_and_never_shrinks():
    for e in range(2000, 2400, 7):
        p = S.snap_low(e, M8, R8)
        assert S.snap_low(p, M8, R8) == p and p <= e
        q = S.snap_high(e, M8, R8)
        assert S.snap_high(q, M8, R8) == q and q >= e


def test_bounds_stay_and_empty_tracks():
    r = (0, 0, 500, 500)
    assert S.snap_rect(r, "y", M8, R8, lo_bound=0, hi_bound=500) == r
    with pytest.raises(ValueError):
        S.snap_rect(r, "y", [], R8)
