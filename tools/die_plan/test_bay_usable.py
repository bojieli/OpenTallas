"""bay_usable: a planted real-metal rectangle inside the halo makes a bay unusable; the nearest usable bay is measured"""
import clock_bay_openings as O
import bay_usable as U
from test_clock_bay_openings import wires


def test_halo_makes_a_bay_unusable_and_the_distance_is_measured(tmp_path):
    m = wires(tmp_path)
    xs = [x for x in (0, 1620, 3780, 5994) if m.free(x, 270)]
    x = xs[0]
    # two bands 10 nm below / above the bay (columns y 270..540): every column is within 72 nm of one, none is touched
    metal = {"M5": [(x - 100, 250, x + 1720, 260), (x - 100, 550, x + 1720, 560)]}
    off = U.usable_stats(m, metal, [(x, 270)], halo=False)
    on = U.usable_stats(m, metal, [(x, 270)], halo=True)
    assert off["usable"] == 1 and off["unusable_distance_um"] == []
    assert on["usable"] == 0 and on["bays"] == 1 and len(on["unusable_distance_um"]) == 1
    s = U.summarize(on)
    assert s["unusable"] == 1 and s["distance_max_um"] != 0
    assert O.HALO_NM is None                                                              # the switch is left off
