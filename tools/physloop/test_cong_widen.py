import cong_monotone as M
import cong_widen_plan as W


def typ():
    return {"outline_um": [100.0, 50.0], "buses": [{"face": "N", "window_um": [60.0, 70.0]}, {"face": "E", "window_um": [1.0, 2.0]}],
            "hard_cores": [{"inst": "a", "origin_um": [10.0, 5.0], "outline_um": [20.0, 10.0], "halo_um": 1.0},
                           {"inst": "b", "origin_um": [40.0, 5.0], "outline_um": [20.0, 10.0]}],
            "relay_sites": {"r": [80.0, 1.0]}, "reset": {"consumer_sites_um": [["clk", 90.0, 2.0]]}}


def test_stretch_widens_only():
    new, n = W.stretch(typ(), "x", 35.0, 12.0)
    assert new["outline_um"] == [112.0, 50.0]
    assert new["hard_cores"][0]["origin_um"] == [10.0, 5.0]
    assert new["hard_cores"][1]["origin_um"] == [52.0, 5.0]
    assert new["buses"][0]["window_um"] == [72.0, 82.0] and new["buses"][1]["window_um"] == [1.0, 2.0]
    assert new["relay_sites"]["r"] == [92.0, 1.0] and new["reset"]["consumer_sites_um"][0][1] == 102.0
    assert M.check(M.from_plan_type(typ()), M.from_plan_type(new)) == []


def test_monotone_refuses_taking_space():
    t = typ()
    t["hard_cores"][1]["origin_um"] = [45.0, 5.0]   # moved without growth: gap a|b grows, b's east strip shrinks
    v = M.check(M.from_plan_type(typ()), M.from_plan_type(t))
    assert any("edge gap E" in x for x in v)
    t = typ()
    t["hard_cores"][0]["halo_um"] = 0.5
    assert any("halo" in x for x in M.check(M.from_plan_type(typ()), M.from_plan_type(t)))


def test_keep_pins_leaves_die_pins_and_pin_bands():
    t = typ()
    t["outline_um"] = [100.0, 500.0]
    t["relay_sites"] = {"pin": [80.0, 5.0], "mid": [80.0, 200.0]}
    new, _ = W.stretch(t, "x", 35.0, 12.0, keep_pins=True)
    assert new["buses"] == t["buses"] and new["relay_sites"] == {"pin": [80.0, 5.0], "mid": [92.0, 200.0]}
    assert new["outline_um"] == [112.0, 500.0] and new["hard_cores"][1]["origin_um"] == [40.0 + 12.0, 5.0]
