from decimal import Decimal as D

import landing_pin_separate as S


def R(x0, y0, x1, y1, layer="M7"):
    return [(layer, D(x0), D(y0), D(x1), D(y1))]


def test_overlapping_seats_slide_apart_in_order():
    rects = {"a": R("1.0", "10.000", "1.032", "10.768"), "b": R("1.0", "10.448", "1.032", "11.216"),
             "c": R("1.0", "10.896", "1.032", "11.664")}
    mv = S.separate(rects, {"a", "b", "c"}, D("0.24"))
    assert "a" not in mv and mv["b"][1] >= D("0.56") and mv["c"][1] > mv["b"][1]
    ys = [(D("10.000"), D("10.768")), (D("10.448") + mv["b"][1], D("11.216") + mv["b"][1]),
          (D("10.896") + mv["c"][1], D("11.664") + mv["c"][1])]
    assert all(ys[i + 1][0] - ys[i][1] >= D("0.24") for i in range(2))


def test_clear_seats_other_tracks_and_layers_untouched():
    rects = {"a": R("1.0", "10", "1.032", "10.768"), "b": R("1.0", "12", "1.032", "12.768"),
             "c": R("5.0", "10.2", "5.032", "10.968"), "d": R("1.0", "10.2", "1.032", "10.968", "M5")}
    assert S.separate(rects, {"a", "b", "c", "d"}, D("0.24")) == {}


def test_movable_seat_clears_a_fixed_pin():
    rects = {"bus": R("1.0", "10", "1.032", "10.4"), "land": R("0.976", "10.3", "1.056", "10.732")}
    mv = S.separate(rects, {"land"}, D("0.24"))
    assert D("10.3") + mv["land"][1] >= D("10.64")


def test_horizontal_seats_move_in_x():
    rects = {"a": R("10", "1.0", "10.768", "1.032"), "b": R("10.448", "1.0", "11.216", "1.032")}
    mv = S.separate(rects, {"a", "b"}, D("0.24"))
    assert mv["b"][1] == 0 and mv["b"][0] >= D("0.56")


def test_lef_rects():
    t = "  PIN p\n    PORT\n      LAYER M7 ;\n        RECT 1.0 2.0 3.0 4.0 ;\n    END\n  END p\n"
    assert S.lef_rects(t) == {"p": [("M7", D("1.0"), D("2.0"), D("3.0"), D("4.0"))]}


def test_supply_pins_are_not_seats():
    t = "  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M7 ;\n        RECT 1.0 2.0 3.0 4.0 ;\n    END\n  END VDD\n"
    assert S.lef_rects(t) == {}


def test_track_at_the_outline_top_is_swept_downward():
    rects = {"a": R("1.0", "98.0", "1.032", "98.768"), "b": R("1.0", "98.448", "1.032", "99.216"), "x": R("1.0", "50", "1.032", "50.768")}
    mv = S.separate(rects, {"a", "b", "x"}, D("0.24"), size=(D("10"), D("99.5")))
    assert "b" not in mv and mv["a"][1] <= D("-0.56") and "x" not in mv
    assert D("98.448") - (D("98.768") + mv["a"][1]) >= D("0.24")
