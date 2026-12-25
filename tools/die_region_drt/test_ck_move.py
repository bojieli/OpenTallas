import ck_move as C

RPT = """  violation type: Short
	srcs: net:ck_n1 obstruction:
	bbox = ( 1.000, 2.000) - ( 1.100, 2.100) on Layer M2
  violation type: Short
	srcs: net:sig obstruction:
	bbox = ( 1.000, 2.000) - ( 1.100, 2.100) on Layer M2
  violation type: Metal Spacing
	srcs: net:ck_n1 obstruction:
	bbox = ( 1.000, 2.000) - ( 1.100, 2.100) on Layer M2
"""


def test_only_clock_to_obstruction_shorts():
    got = C.markers(RPT)
    assert len(got) == 1 and got[0][0] == "M2" and got[0][2] == {"ck_n1"}


def test_nearest_free_site_skips_obstacle_and_cells():
    rows = [(0, 0, 100, 54, "R0"), (270, 0, 100, 54, "MX")]
    got = C.nearest_site((540, 0), 108, 270, rows, [(480, 0, 700, 270)], [(300, 0, 408, 270)], 0, 2000)
    assert got is not None and got != (540, 0, "R0")
    x, y, _ = got
    assert C.clear([(480, 0, 700, 270), (300, 0, 408, 270)], (x, y, x + 108, y + 270))


def test_no_site_returns_none():
    assert C.nearest_site((0, 0), 108, 270, [(0, 0, 10, 54, "R0")], [(-10**6, -10**6, 10**6, 10**6)], [], 0, 500) is None
