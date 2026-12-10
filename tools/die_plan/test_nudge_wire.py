from nudge_wire import away_shift, markers, moved_points, shift_ops, straight_segments


def test_away_shift_least_penetration_and_direction():
    via, obs = (0, 133, 54, 187), (-50, 180, 100, 300)          # via top 7 over the strip bottom edge
    assert away_shift(via, obs, 1) == (0, -8)
    assert away_shift((0, 100, 54, 150), obs, 1) == (0, 0)
    assert away_shift((170, 0, 224, 200), (100, 0, 180, 200), 2) == (12, 0)     # px 10 < py 200, shape right of the obstruction centre


WIRE = [("PATH", "M7"), ("POINT_EXT", (832, 100, 0)), ("POINT", (832, 160)),
        ("PATH", "M8"), ("POINT", (640, 160)), ("POINT", (832, 160)),
        ("PATH", "M7"), ("POINT", (832, 160)), ("PATH", "M7"), ("POINT", (640, 160))]


def test_move_pulls_the_horizontal_run_and_all_points_at_the_moved_coordinates():
    segs = straight_segments(WIRE)
    mv = moved_points(segs, (832, 160), (0, -8))
    assert mv == {(832, 160), (640, 160)}
    out = shift_ops(WIRE, mv, (0, -8))
    assert [v for k, v in out if k.startswith("POINT")] == [(832, 100, 0), (832, 152), (640, 152), (832, 152), (832, 152), (640, 152)]
    assert out[0] == WIRE[0] and out[1] == WIRE[1]               # the vertical stub's start point is untouched: it only stretches


def test_vertical_run_is_parallel_to_a_vertical_move_and_not_pulled():
    assert moved_points(straight_segments([("PATH", "M7"), ("POINT", (5, 0)), ("POINT", (5, 50))]), (5, 50), (0, -8)) == {(5, 50)}


def test_markers_filter_layer():
    t = "violation type: Short\n\tbbox = (1.0, 2.0) - (1.5, 2.5) on Layer M8\nviolation type: Short\n\tbbox = (1.0, 2.0) - (1.5, 2.5) on Layer M7\n"
    assert markers(t, "M8") == [(1000, 2000, 1500, 2500)]
