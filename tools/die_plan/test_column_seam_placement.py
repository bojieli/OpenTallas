import pytest

from column_seam_placement import place_pair


@pytest.mark.parametrize("orientation,half,centre,offset", [
    ("R0", 17388, 259308, 241920 + 39852),
    ("MY", 925476, 717228, -(208248 + 39852)),
])
def test_exact_gap_on_both_placement_phases(orientation, half, centre, offset):
    # Restrict the pins to a phase that requires moving the halves by one site.
    target = half + 108
    x, c = place_pair(half, centre, 241920, 208248, 39852, orientation,
                      ([target % 48], 48), ([(target + offset) % 48], 48), 108)
    assert (x, c) == (target, target + offset)
    assert (x - half) % 108 == (c - centre) % 108 == 0


def test_incompatible_tracks_fail():
    with pytest.raises(ValueError, match="no common"):
        place_pair(0, 0, 48, 48, 0, "R0", ([0], 48), ([24], 48), 108)
