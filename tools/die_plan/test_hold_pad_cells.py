import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hold_pad_cells as H

# the 8 hd_ctl arm A ends (hold shortfall FF ps, setup room TT ps), AUTO-CLOSE2 12-11
ENDS = [(41.45, 55.2), (35.75, 49.4), (23.55, 50.0), (22.17, 75.2), (21.77, 75.2), (21.62, 81.1), (3.73, 57.5), (1.80, 3.3)]


def test_smallest_cell_that_fixes_hold_and_keeps_setup():
    assert H.choose(22.0, 75.0)["cell"].startswith("HB2xp67")           # HB1 gives 20.8 ps FF: not enough; HB2 29.7
    assert H.choose(10.0, 75.0)["cell"].startswith("HB1xp67")
    assert H.choose(1.8, 3.3)["cell"] is None                           # room 3.3 ps: no pad fits
    r = H.choose(35.75, 49.4)
    assert r["cell"] is None and "FF/TT ratio" in r["reason"]           # HB3 FF 38.8 ok but TT 52.8 > 49.4 - 2


def test_toy_path_the_chosen_pad_never_breaks_setup():
    for need, room in ENDS:
        r = H.choose(need, room)
        if r["cell"]:
            assert r["ff_ps"] >= need and r["tt_ps"] <= room - 2.0


def test_scale_from_measured_in_place_delay_changes_the_choice():
    assert H.choose(22.0, 75.0, scale=1.0)["cell"].startswith("HB2xp67")
    assert H.choose(22.0, 75.0, scale=2.0)["cell"] is None or H.choose(22.0, 75.0, scale=2.0)["cell"].startswith("HB1xp67")
    assert H.choose(41.45, 55.2, scale=2.0)["cell"] is None


def test_two_stage_pad_when_allowed():
    r = H.choose(41.45, 90.0, max_stack=2)
    assert r["cell"] and r["n"] in (1, 2) and r["ff_ps"] >= 41.45
