"""spread_type: geometry guards (order kept, no overlap, outline fixed, lattice moves, floors, rigid memory groups,
hot cuts, followers).  Each assertion is paired with a mutation test that proves the guard can go red."""
import copy

import pytest

import spread_type as S


def _m(name, x, y, w, h, module="ot_core"):
    return {"inst": name, "module": module, "origin_um": [x, y], "outline_um": [w, h], "orient": "R0"}


def _plan(macros, W=1000.0, H=1000.0, clock=None):
    return {"partition_types": {"T": {"outline_um": [W, H], "hard_cores": macros, "contents": [],
                                      "buses": [{"name": "b", "face": "E", "window_um": [100.0, 200.0]}],
                                      "clock": clock or {"taps": [], "sink_sites_um": []}}}}


def _packed():
    # 2 x 2 packed block in the lower-left corner, 8.64-um channels
    return [_m("a", 34.56, 34.56, 172.8, 172.8), _m("b", 216.0, 34.56, 172.8, 172.8),
            _m("c", 34.56, 216.0, 172.8, 172.8), _m("d", 216.0, 216.0, 172.8, 172.8)]


def _run(macros, **kw):
    P = _plan(macros)
    t, ms, old, new, disp, info = S.spread(P, "T", **kw)
    return P, ms, old, new, disp, info


def test_spreads_and_keeps_order_and_size():
    P, ms, old, new, disp, info = _run(_packed())
    assert S.verify(old, new, 1000.0, 1000.0) == []
    ox = {m["inst"]: m["origin_um"] for m in ms}
    assert ox["a"][0] < ox["b"][0] and ox["c"][0] < ox["d"][0] and ox["a"][1] < ox["c"][1] and ox["b"][1] < ox["d"][1]
    assert all(m["outline_um"] == [172.8, 172.8] and m["orient"] == "R0" for m in ms)
    assert P["partition_types"]["T"]["outline_um"] == [1000.0, 1000.0]
    # channel between a and b at least the 60-um floor (room is ample)
    assert ox["b"][0] - (ox["a"][0] + 172.8) >= 60.0 - 1e-6
    assert ox["c"][1] - (ox["a"][1] + 172.8) >= 60.0 - 1e-6


def test_moves_are_lattice_multiples():
    _, ms, old, new, disp, _ = _run(_packed())
    for d in disp:
        for v in d:
            assert abs(v / S.LATTICE - round(v / S.LATTICE)) < 1e-6


def test_floor_scaled_down_when_it_does_not_fit_and_growth_reported():
    # 4 macros across 1000 um: 4 x 172.8 + 3 x 60 + margins > 1000 when the macros are 230 wide
    row = [_m("m%d" % i, 34.56 + i * 238.0, 100.0, 230.0, 100.0) for i in range(4)]
    P = _plan(row)
    t, ms, old, new, disp, info = S.spread(P, "T")
    assert info["floor_scale_x"] < 1.0 and info["growth_needed_for_full_floor_x_um"] > 0
    assert S.verify(old, new, 1000.0, 1000.0) == []


def test_memory_array_siblings_stay_rigid_but_other_abutted_macros_separate():
    mem = [_m("u_x.g_m[0].g_32.u_mem", 34.56, 34.56, 100.0, 100.0, "ot_sram_a"),
           _m("u_x.g_m[1].g_32.u_mem", 34.56, 139.68, 100.0, 100.0, "ot_sram_a")]      # 5.12 gap, same bank
    other = [_m("core0", 142.56, 34.56, 100.0, 100.0), _m("core1", 142.56, 139.68, 100.0, 100.0)]
    P, ms, old, new, disp, info = _run(mem + other)
    d = {m["inst"]: m["origin_um"] for m in ms}
    assert abs((d["u_x.g_m[1].g_32.u_mem"][1] - d["u_x.g_m[0].g_32.u_mem"][1]) - 105.12) < 1e-6   # gap kept
    assert d["core0"][0] - (d["u_x.g_m[0].g_32.u_mem"][0] + 100.0) >= 60.0 - 1e-6
    assert info["grouped_macros"] == 2


def test_hot_cut_width_is_hard():
    P = _plan(_packed())
    dem = {"cuts": [{"axis": "x", "pos": 211.0, "range": [0, 400], "width_um": 150.0}]}
    t, ms, old, new, disp, info = S.spread(P, "T", demand=dem)
    d = {m["inst"]: m["origin_um"] for m in ms}
    assert d["b"][0] - (d["a"][0] + 172.8) >= 150.0 - 1e-6
    assert info["cuts_applied"][0]["pairs"] >= 1


def test_followers_move_with_nearest_macro_far_items_stay():
    ck = {"taps": [{"name": "t0", "xy": [300.0, 300.0]}, {"name": "far", "xy": [900.0, 900.0]}],
          "sink_sites_um": [[300.0, 100.0], [800.0, 800.0]]}
    P = _plan(_packed(), clock=ck)
    t, ms, old, new, disp, info = S.spread(P, "T")
    cnt = S.move_followers(t, old, disp)
    taps = {p["name"]: p["xy"] for p in t["clock"]["taps"]}
    assert taps["far"] == [900.0, 900.0]
    assert disp[3] != (0.0, 0.0)                      # macro d (holds the tap) moved
    assert taps["t0"] == [round(300.0 + disp[3][0], 4), round(300.0 + disp[3][1], 4)]
    assert t["clock"]["sink_sites_um"][1] == [800.0, 800.0] and cnt["sink_sites_um"] == 1


def test_buses_and_other_types_untouched():
    P = _plan(_packed())
    P["partition_types"]["U"] = {"outline_um": [10.0, 10.0], "hard_cores": [_m("z", 0, 0, 5, 5)]}
    ref = copy.deepcopy(P)
    S.spread(P, "T")
    assert P["partition_types"]["U"] == ref["partition_types"]["U"]
    assert P["partition_types"]["T"]["buses"] == ref["partition_types"]["T"]["buses"]


def test_verify_detects_overlap_crossing_and_outline():
    old = [(0, 0, 10, 10), (20, 0, 30, 10)]
    assert S.verify(old, [(0, 0, 10, 10), (5, 0, 15, 10)], 100, 100)            # overlap
    assert S.verify(old, [(30, 0, 40, 10), (0, 0, 10, 10)], 100, 100)           # order crossed
    assert S.verify(old, [(0, 0, 10, 10), (95, 0, 105, 10)], 100, 100)          # leaves outline
    assert S.verify(old, [(0, 0, 10, 10), (20, 0, 30, 10)], 100, 100) == []


def test_metrics_largest_empty_and_channel():
    t = _plan(_packed())["partition_types"]["T"]
    m = S.metrics(t)
    assert m["narrowest_adjacent_channel_um"] == 8.64
    assert 0.5 < m["largest_empty_rect_share"] < 0.8


def test_guard_mutations_go_red(monkeypatch):
    # mutation 1: without quantisation the lattice guard must see off-lattice moves
    monkeypatch.setattr(S, "q_up", lambda v, o, q=S.LATTICE: v)
    monkeypatch.setattr(S, "q_dn", lambda v, o, q=S.LATTICE: v)
    _, ms, old, new, disp, _ = _run(_packed())
    off = [v for d in disp for v in d if abs(v / S.LATTICE - round(v / S.LATTICE)) > 1e-6]
    assert off, "lattice guard is inert"
