from pin_guide_fix import plan, neighbours


def test_m10_pin_with_only_m12_guides_gets_m10_and_m11():
    r = plan("M10", (6003620, 13965779, 6003868, 13965841), {"M12": True, "M13": True}, 2700)
    assert r == [("M10", (6002100, 13964400, 6004800, 13967100)), ("M11", (6002100, 13964400, 6004800, 13967100))]


def test_nothing_when_layer_already_guided_or_nothing_above():
    assert plan("M10", (0, 0, 10, 10), {"M10": True, "M12": True}, 2700) == []
    assert plan("M10", (0, 0, 10, 10), {"M9": True}, 2700) == []
    assert plan("M10", (0, 0, 10, 10), {}, 2700) == []


def test_neighbours_are_the_four_adjacent_gcells_per_box():
    r = neighbours([("M10", (0, 0, 10, 10))], 10)
    assert sorted(r) == sorted([("M10", (10, 0, 20, 10)), ("M10", (-10, 0, 0, 10)), ("M10", (0, 10, 10, 20)), ("M10", (0, -10, 10, 0))])
