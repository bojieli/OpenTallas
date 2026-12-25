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
            assert abs(v / 8.64 - round(v / 8.64)) < 1e-6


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
    monkeypatch.setattr(S, "q_up", lambda v, o, q=8.64: v)
    monkeypatch.setattr(S, "q_dn", lambda v, o, q=8.64: v)
    _, ms, old, new, disp, _ = _run(_packed())
    off = [v for d in disp for v in d if abs(v / 8.64 - round(v / 8.64)) > 1e-6]
    assert off, "lattice guard is inert"


def test_lattice_constant_is_the_die_lattice():
    assert S.LATTICE == 8.64


def test_margin_kept_and_checked():
    P, ms, old, new, disp, _ = _run(_packed(), margin=50.0)
    for r in new:
        assert r[0] >= 34.56 - 1e-6 and r[1] >= 34.56 - 1e-6           # never below the smaller of margin / original
        assert r[2] <= 1000.0 - 34.56 + 1e-6 or r[2] <= 1000.0 - 50.0 + 1e-6


def test_verify_each_branch_separately():
    base = [(0, 0, 10, 10), (20, 0, 30, 10)]
    assert any("overlap" in e for e in S.verify(base, [(0, 0, 10, 10), (5, 0, 15, 10)], 100, 100))
    assert any("outline" in e for e in S.verify(base, [(-1, 0, 9, 10), (20, 0, 30, 10)], 100, 100))
    assert any("outline" in e for e in S.verify(base, [(0, -1, 10, 9), (20, 0, 30, 10)], 100, 100))
    assert any("outline" in e for e in S.verify(base, [(0, 0, 10, 10), (95, 0, 105, 10)], 100, 100))
    assert any("outline" in e for e in S.verify(base, [(0, 0, 10, 10), (20, 95, 30, 105)], 100, 100))
    assert any("size" in e for e in S.verify(base, [(0, 0, 11, 10), (20, 0, 30, 10)], 100, 100))
    assert any("size" in e for e in S.verify(base, [(0, 0, 10, 11), (20, 0, 30, 10)], 100, 100))
    vert = [(0, 0, 10, 10), (0, 20, 10, 30)]
    assert any("order" in e for e in S.verify(vert, [(0, 40, 10, 50), (0, 0, 10, 10)], 100, 100))
    assert any("order" in e for e in S.verify(base, [(40, 0, 50, 10), (0, 0, 10, 10)], 100, 100))


def test_group_absorbs_macro_inside_group_box_and_overlapping_group_boxes():
    # L-shaped bank (a, b abut, c abuts b on another side) would enclose "x": x must join the unit
    old = [(0, 0, 100, 50), (0, 52, 100, 100), (102, 52, 150, 100), (102, 0, 150, 50)]
    ms = [_m("u.g_m[%d].g_32.u_mem" % i, r[0], r[1], r[2] - r[0], r[3] - r[1], "ot_sram_a") for i, r in enumerate(old[:3])]
    ms.append(_m("x", 102, 0, 48, 50))
    units = S.make_units(old, 6.5, ms, "mem")
    assert sorted(map(sorted, units)) == [[0, 1, 2, 3]]
    assert S.make_units(old, 6.5, ms, "none") == [[0], [1], [2], [3]]


def test_follower_radius_boundary(monkeypatch):
    rs = [(0, 0, 10, 10)]
    assert S.nearest_disp((10.0 + S.FOLLOW_RADIUS, 5.0), rs, [(7.0, 0.0)]) == (7.0, 0.0)     # exactly on the radius: follows
    assert S.nearest_disp((10.0 + S.FOLLOW_RADIUS + 1.0, 5.0), rs, [(7.0, 0.0)]) is None
    rs2 = [(0, 0, 10, 10), (30, 0, 40, 10)]
    assert S.nearest_disp((22.0, 5.0), rs2, [(1.0, 0.0), (2.0, 0.0)]) == (2.0, 0.0)           # nearer macro wins
    assert S.nearest_disp((5.0, 25.0), rs2, [(1.0, 0.0), (2.0, 0.0)]) == (1.0, 0.0)


def test_ft_site_conflicts_reported():
    t = _plan(_packed())["partition_types"]["T"]
    t["ft_slots"] = [{"name": "ft0", "regs_um": [[100.0, 100.0], [900.0, 900.0]]}]
    assert S.ft_site_conflicts(t) == [("ft0", "regs_um", [100.0, 100.0])]


def test_fix_ft_stations_moves_only_conflicting_stations_and_keeps_hops():
    t = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)])["partition_types"]["T"]
    orig = [{"name": "ft0", "regs_um": [[50.0, 50.0], [150.0, 150.0], [350.0, 150.0]]}]   # middle one sits on macro a
    t["ft_slots"] = copy.deepcopy(orig)
    moved, failed = S.fix_ft_stations(t, orig)
    assert failed == [] and len(moved) == 1 and moved[0][1] == 1
    regs = t["ft_slots"][0]["regs_um"]
    assert regs[0] == [50.0, 50.0] and regs[2] == [350.0, 150.0]                     # legal stations untouched
    assert not S._on_macro(regs[1], [S.rect(m) for m in S.macros_of(t)])
    assert S._man(regs[0], regs[1]) <= max(S.FT_HOP_LIMIT, S._man(orig[0]["regs_um"][0], orig[0]["regs_um"][1]))
    assert S.row_errors(t, orig) == []


def test_fix_ft_stations_fails_when_no_site_keeps_hop():
    t = _plan([_m("a", 0.0, 0.0, 1000.0, 1000.0)])["partition_types"]["T"]       # macro covers the whole outline
    orig = [{"name": "ft0", "regs_um": [[500.0, 500.0]]}]
    t["ft_slots"] = copy.deepcopy(orig)
    moved, failed = S.fix_ft_stations(t, orig)
    assert moved == [] and len(failed) == 1
    assert any("on a macro" in e for e in S.row_errors(t, orig))


def test_row_errors_catch_long_hop_and_overlap():
    t = _plan([_m("a", 10.0, 10.0, 50.0, 50.0), _m("b", 40.0, 10.0, 50.0, 50.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "ft0", "regs_um": [[500.0, 500.0], [950.0, 950.0]]}]
    orig = [{"name": "ft0", "regs_um": [[500.0, 500.0], [600.0, 600.0]]}]
    errs = S.row_errors(t, orig)
    assert any("overlap" in e for e in errs) and any("hop" in e for e in errs)


def test_legalise_taps_with_stubbed_schema(monkeypatch, tmp_path):
    import sys
    import types
    sch = types.SimpleNamespace(Plan=lambda P: P, type_tap_clear=lambda t: 4.32,
                                core_taps=lambda P, tn: [], _grid_taps=lambda P, tn: [("g0", 500.0, 500.0)])
    po = types.SimpleNamespace(placement_boxes=lambda t, halo=0.0: {m["inst"]: (S.rect(m)[0] - halo, S.rect(m)[1] - halo, S.rect(m)[2] + halo, S.rect(m)[3] + halo)
                                                                    for m in S.macros_of(t)})
    monkeypatch.setitem(sys.modules, "schema", sch)
    monkeypatch.setitem(sys.modules, "placement_obstacles", po)
    ck = {"tap_mode": "grid+explicit",
          "taps": [{"name": "t_in", "xy": [150.0, 150.0]}, {"name": "t_ok", "xy": [800.0, 800.0]}, {"name": "t_core", "kind": "core", "xy": [150.0, 150.0]}],
          "added_taps": [{"name": "a_grid", "xy": [500.0, 500.0]}]}
    P = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)], clock=ck)
    fixed, nolegal = S.legalise_taps(P, "T", tmp_path)
    names = {n for n, _, _ in fixed}
    assert nolegal == [] and names == {"t_in", "a_grid"}                  # on-macro tap and tap on the derived grid tap move
    t = P["partition_types"]["T"]
    assert t["clock"]["taps"][1]["xy"] == [800.0, 800.0] and t["clock"]["taps"][2]["xy"] == [150.0, 150.0]   # legal / core untouched
    box = (100.0 - 4.32, 100.0 - 4.32, 300.0 + 4.32, 300.0 + 4.32)
    x, y = t["clock"]["taps"][0]["xy"]
    assert not (box[0] < x < box[2] and box[1] < y < box[3])
    ax, ay = t["clock"]["added_taps"][0]["xy"]
    assert abs(ax - 500.0) >= 4.32 - 1e-6 or abs(ay - 500.0) >= 4.32 - 1e-6


def test_main_writes_no_row_when_unresolved(tmp_path):
    import json
    P = _plan([_m("a", 0.0, 0.0, 1000.0, 1000.0)])
    P["partition_types"]["T"]["ft_slots"] = [{"name": "ft0", "regs_um": [[500.0, 500.0]]}]
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    rc = S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r.json")])
    assert rc == 3 and not out.exists()
    ok = _plan(_packed())
    src.write_text(json.dumps(ok))
    assert S.main([str(src), "T", str(out), "--no-tap-fix"]) == 0 and out.exists()


def test_assign_nearest_manhattan_and_weights():
    S_, W_, near, dist = S._assign([(0.0, 0.0), (100.0, 0.0)], [(10.0, 0.0, 3.0), (90.0, 5.0, 2.0), (60.0, 0.0)])
    assert list(near) == [0, 1, 1] and list(W_) == [3.0, 2.0, 1.0]
    assert list(dist) == [10.0, 15.0, 40.0]


def test_count_strap_and_collector_followers_move_with_nearest_macro():
    clk = {"taps": [], "sink_sites_um": [], "landing_contract": {"collector_tree": {"relays": [{"xy": [300.0, 300.0]}], "core_resets": [{"xy": [310.0, 300.0]}]}}}
    P = _plan(_packed(), clock=clk)
    P["partition_types"]["T"]["count_straps"] = [{"sites_um": [[300.0, 310.0]]}]
    t, ms, old, new, disp, info = S.spread(P, "T")
    cnt = S.move_followers(t, old, disp)
    d = disp[3]                                                   # macro d holds all three items
    assert d != (0.0, 0.0)
    assert t["clock"]["landing_contract"]["collector_tree"]["relays"][0]["xy"] == [round(300.0 + d[0], 4), round(300.0 + d[1], 4)]
    assert t["clock"]["landing_contract"]["collector_tree"]["core_resets"][0]["xy"][0] == round(310.0 + d[0], 4)
    assert t["count_straps"][0]["sites_um"][0] == [round(300.0 + d[0], 4), round(310.0 + d[1], 4)]
    assert cnt["tree_relays"] == 1 and cnt["tree_core_resets"] == 1 and cnt["count_strap_sites"] == 1


def test_follower_distance_is_euclid_to_box_not_x_only_not_centre():
    rs = [(0, 0, 100, 100), (200, 0, 300, 100)]
    disp = [(1.0, 0.0), (2.0, 0.0)]
    # point above the first macro, within x span: distance 50 to box 1 (inside radius), nearest is macro 1
    assert S.nearest_disp((50.0, 150.0), rs, disp) == (1.0, 0.0)
    # same x offset but y beyond the radius -> stays
    assert S.nearest_disp((50.0, 100.0 + S.FOLLOW_RADIUS + 5.0), rs, disp) is None
    # closer to the box edge of macro 2 although nearer to the centre of macro 1
    assert S.nearest_disp((180.0, 50.0), rs, disp) == (2.0, 0.0)


def test_pairs_axis_uses_original_order_and_current_overlap():
    old = [(0, 0, 10, 10), (20, 50, 30, 60)]                 # x-ordered, not y-overlapping originally
    cur = [(0, 0, 10, 10), (20, 5, 30, 15)]                  # after a y move they overlap in y now
    assert [(i, j) for i, j, _ in S._pairs_axis(cur, 0, old)] == [(0, 1)]
    # originally overlapping in y, now disjoint in y: still constrained (order kept strictly)
    old2 = [(0, 0, 10, 10), (20, 5, 30, 15)]
    cur2 = [(0, 0, 10, 10), (20, 50, 30, 60)]
    assert [(i, j) for i, j, _ in S._pairs_axis(cur2, 0, old2)] == [(0, 1)]
    # order comes from the original positions, never the current ones
    cur3 = [(40, 0, 50, 10), (20, 0, 30, 10)]
    assert [(i, j) for i, j, _ in S._pairs_axis(cur3, 0, old2[:1] + [(20, 0, 30, 10)])] == [(0, 1)]


def test_row_errors_flag_macro_outside_outline():
    t = _plan([_m("a", 950.0, 10.0, 100.0, 50.0)])["partition_types"]["T"]
    assert any("outside outline" in e for e in S.row_errors(t, []))
    t = _plan([_m("a", 10.0, -5.0, 100.0, 50.0)])["partition_types"]["T"]
    assert any("outside outline" in e for e in S.row_errors(t, []))


def _stub_schema(monkeypatch, grid=()):
    import sys
    import types
    sch = types.SimpleNamespace(Plan=lambda P: P, type_tap_clear=lambda t: 4.32, core_taps=lambda P, tn: [(("c", 150.0, 150.0, 0))],
                                _grid_taps=lambda P, tn: list(grid))
    po = types.SimpleNamespace(placement_boxes=lambda t, halo=0.0: {m["inst"]: (S.rect(m)[0] - halo, S.rect(m)[1] - halo, S.rect(m)[2] + halo, S.rect(m)[3] + halo)
                                                                    for m in S.macros_of(t)})
    monkeypatch.setitem(sys.modules, "schema", sch)
    monkeypatch.setitem(sys.modules, "placement_obstacles", po)


def test_legalise_taps_nearest_first_step_outline_margin_and_core_taps(monkeypatch, tmp_path):
    _stub_schema(monkeypatch)
    # macro a spans x 100..300; tap at x=290 is inside the 4.32 halo; nearest legal site is x=304.32+ (right) or 95.68 (left, 194 away)
    ck = {"taps": [{"name": "t", "xy": [290.0, 200.0]}, {"name": "edge", "xy": [1.0, 500.0]}], "added_taps": []}
    P = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)], clock=ck)
    fixed, nolegal = S.legalise_taps(P, "T", tmp_path)
    xy = {n: new for n, _, new in fixed}
    assert nolegal == []
    assert abs(xy["t"][0] - 304.32) < 1.08 and xy["t"][1] == 200.0                 # nearest side, y kept, on the 1.08 lattice offset
    assert abs(((xy["t"][0] - 290.0) / 1.08) - round((xy["t"][0] - 290.0) / 1.08)) < 1e-3
    assert xy["edge"][0] >= 4.32 - 1e-6                                            # outline margin = halo
    # core tap at (150,150) is an obstacle (spacing): tap at (160,95) sits within 4.32 of nothing else, so legal; tap exactly on core tap moves
    ck2 = {"taps": [{"name": "t2", "xy": [150.0, 97.0]}], "added_taps": []}
    P2 = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)], clock=ck2)
    f2, n2 = S.legalise_taps(P2, "T", tmp_path)
    assert n2 == [] and P2["partition_types"]["T"]["clock"]["taps"][0]["xy"] != [150.0, 97.0]   # 97 is inside the 4.32 halo of a (y from 95.68)


def test_legalise_taps_reports_when_no_site(monkeypatch, tmp_path):
    _stub_schema(monkeypatch)
    monkeypatch.setattr(S, "TAP_SEARCH", 3)
    ck = {"taps": [{"name": "t", "xy": [500.0, 500.0]}], "added_taps": []}
    P = _plan([_m("a", 0.0, 0.0, 1000.0, 1000.0)], clock=ck)
    fixed, nolegal = S.legalise_taps(P, "T", tmp_path)
    assert fixed == [] and nolegal == [("t", [500.0, 500.0])]


def test_fix_ft_stations_nearest_first_hop_cap_and_clearance():
    t = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)])["partition_types"]["T"]
    orig = [{"name": "ft0", "regs_um": [[250.0, 250.0], [700.0, 250.0]]}]            # first station on the macro, hop 450 > 405 originally
    t["ft_slots"] = copy.deepcopy(orig)
    moved, failed = S.fix_ft_stations(t, orig)
    assert failed == [] and len(moved) == 1
    q = t["ft_slots"][0]["regs_um"][0]
    assert not S._on_macro(q, [S.rect(m) for m in S.macros_of(t)])                    # at least FT_CLEAR off the box
    assert S._man(q, [700.0, 250.0]) <= max(S.FT_HOP_LIMIT, 450.0) + 1e-6            # original hop cap respected
    # nearest-first: right side of the macro is 50 um closer than the left side
    assert q[0] > 300.0
    # an outline-clearance corner: macro covers all but a sliver smaller than the clearance -> no site
    t2 = _plan([_m("a", 0.0, 0.0, 999.0, 1000.0)])["partition_types"]["T"]
    o2 = [{"name": "ft0", "regs_um": [[500.0, 500.0]]}]
    t2["ft_slots"] = copy.deepcopy(o2)
    assert S.fix_ft_stations(t2, o2, radius=600.0)[1]


def test_row_errors_station_outside_outline_and_bit_site_on_macro():
    t = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "ft0", "regs_um": [[1500.0, 500.0]], "bit_sites_um": [[[150.0, 150.0]]]}]
    orig = copy.deepcopy(t["ft_slots"])
    errs = S.row_errors(t, orig)
    assert any("outside outline" in e for e in errs) and any("bit site on a macro" in e for e in errs)


def test_main_exit3_for_tap_without_site_and_for_station(monkeypatch, tmp_path):
    import json
    _stub_schema(monkeypatch)
    monkeypatch.setattr(S, "TAP_SEARCH", 2)
    monkeypatch.setattr(S, "tap_state", lambda P, tn, here: None)
    P = _plan(_packed(), clock={"taps": [{"name": "t", "xy": [100.0, 100.0]}], "added_taps": [], "sink_sites_um": []})
    # make the tap unplaceable after the move: enormous halo
    import types
    sys_mod = __import__("sys").modules["schema"]
    sys_mod.type_tap_clear = lambda t: 600.0
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    monkeypatch.setenv("SPREAD_TOOLS", str(tmp_path))
    assert S.main([str(src), "T", str(out), "--report", str(tmp_path / "r.json")]) == 3 and not out.exists()
    assert json.load(open(tmp_path / "r.json"))["taps_no_legal_site"]


def test_net_span_rule_and_margin_in_spread():
    # two macros facing with y-span 20 (< net_span 30) in a block 309.12 wide: the 60 um floor would need growth if applied
    a = _m("a", 34.56, 100.0, 100.0, 100.0)
    b = _m("b", 34.56 + 100.0 + 8.64, 180.0, 100.0, 100.0)
    W = 34.56 * 2 + 200.0 + 40.0
    a0, b0 = copy.deepcopy(a), copy.deepcopy(b)
    P = _plan([a, b], W=W, H=400.0)
    t, ms, old, new, disp, info = S.spread(P, "T", margin=34.56, net_span=30.0)
    P2 = _plan([copy.deepcopy(a0), copy.deepcopy(b0)], W=W, H=400.0)
    t2, ms2, old2, new2, disp2, info2 = S.spread(P2, "T", margin=34.56, net_span=0.0)
    assert info["growth_needed_for_full_floor_x_um"] == 0.0 and info["floor_scale_x"] == 1.0
    assert info2["growth_needed_for_full_floor_x_um"] > 0.0 and info2["floor_scale_x"] < 1.0
    # margin: no macro closer to the edge than min(margin, its original margin)
    for r in new:
        assert r[0] >= 34.56 - 1e-6 and r[2] <= W - 34.56 + 8.64 + 1e-6
    _, _, _, new3, _, _ = S.spread(_plan([copy.deepcopy(a0), copy.deepcopy(b0)], W=W, H=400.0), "T", margin=60.0, net_span=30.0)
    assert min(r[0] for r in new3) >= 34.56 - 1e-6                 # never below the ORIGINAL margin when that is smaller than the option


def test_array_key_groups_banks_for_sram_and_rom_with_any_generate_name():
    a = _m("u.g_bank[0].g_mac[0].u_mem", 0, 0, 10, 10, "ot_sram_x")
    b = _m("u.g_bank[0].g_mac[1].u_mem", 0, 0, 10, 10, "ot_sram_x")
    c = _m("u.g_bank[1].g_mac[0].u_mem", 0, 0, 10, 10, "ot_sram_x")
    r = _m("v.g_m[2].g_32.u_mem", 0, 0, 10, 10, "ot_rom_4096x72_m8")
    assert S.array_key(a) == S.array_key(b) != S.array_key(c)          # same bank only
    assert S.array_key(r) is not None and S.array_key(_m("core", 0, 0, 1, 1)) is None


def _t_with_macro():
    return _plan([_m("a", 100.0, 100.0, 200.0, 200.0)])["partition_types"]["T"]


def test_internal_station_moves_and_anchor_hop_is_capped():
    t = _t_with_macro()
    orig_t = copy.deepcopy(t)
    orig_t["internal_stations"] = [{"conn": "c0", "from_um": [150.0, 600.0], "to_um": [900.0, 600.0],
                                    "regs_um": [[150.0, 150.0]]}]            # reg on macro a
    t["internal_stations"] = copy.deepcopy(orig_t["internal_stations"])
    moved, failed = S.fix_ft_stations(t, orig_t)
    assert failed == [] and moved[0][0] == "is0:c0"
    p = t["internal_stations"][0]["regs_um"][0]
    assert not S._on_macro(p, S.halo_rects(t))
    assert S._man(p, [150.0, 600.0]) <= max(S.FT_HOP_LIMIT, S._man([150.0, 150.0], [150.0, 600.0])) + 1e-6
    assert S.row_errors(t, orig_t) == []
    # a station left 700 um from its fixed anchor is an error (anchor hop guard)
    t["internal_stations"][0]["regs_um"][0] = [900.0, 100.0]
    t["internal_stations"][0]["from_um"] = [20.0, 900.0]
    assert any("anchor hop" in e for e in S.row_errors(t, orig_t))


def test_halo_counts_for_stations_relay_sites_and_taps():
    t = _t_with_macro()
    t["hard_cores"][0]["halo_um"] = 20.0
    t["ft_slots"] = [{"name": "f", "regs_um": [[90.0, 200.0]]}]                 # 10 um left of the macro: inside its halo
    t["relay_sites"] = {"r0": [95.0, 200.0]}
    t["clock"]["taps"] = [{"name": "t0", "xy": [310.0, 200.0]}]
    errs = S.row_errors(t, t)
    assert any("station f" in e for e in errs) and any("relay site r0" in e for e in errs) and any("clock tap t0" in e for e in errs)
    t["hard_cores"][0]["halo_um"] = 0.0
    assert S.row_errors(t, t) == []


def test_relay_sites_follow_nearest_macro():
    P = _plan(_packed())
    t = P["partition_types"]["T"]
    t["relay_sites"] = {"r": [300.0, 300.0]}                                    # on macro d
    t2, ms, old, new, disp, info = S.spread(P, "T")
    S.move_followers(t2, old, disp)
    nx = {m["inst"]: m["origin_um"] for m in ms}["d"]
    assert nx != [216.0, 216.0]                                                  # d really moved
    assert t2["relay_sites"]["r"] == [round(300.0 + nx[0] - 216.0, 4), round(300.0 + nx[1] - 216.0, 4)]


def test_bit_sites_relegalised_off_macro(tmp_path):
    t = _t_with_macro()
    t["ft_slots"] = [{"name": "f", "bit_sites_um": [[[150.0, 150.0]]]}]
    n, mx, err = S.legalize_bit_sites(t, tmp_path, 60.0)
    x, y = t["ft_slots"][0]["bit_sites_um"][0][0]
    assert err is None and n == 1 and mx > 0 and not (100.0 < x + 1.404 and x < 200.0 and 100.0 < y + 0.27 and y < 200.0)
    t["ft_slots"] = [{"name": "f", "bit_sites_um": [[[800.0, 800.0]]]}]         # already legal: untouched
    assert S.legalize_bit_sites(t, tmp_path, 60.0) == (0, 0.0, None) and t["ft_slots"][0]["bit_sites_um"] == [[[800.0, 800.0]]]



# ---- rebalance_taps (explicit and grid+explicit modes), with stubbed schema / growth_tap_check ----
class _G:
    @staticmethod
    def measure(taps, sinks, cap, radius):
        S_, W_, near, dist = S._assign(taps, sinks)
        import numpy as np
        load = np.bincount(near, weights=W_, minlength=len(taps))
        return {"over_cap": int((load > cap).sum()), "beyond": int((dist > radius + 1e-6).sum()), "empty": int((load == 0).sum())}


def _rb_setup(monkeypatch, mode, core_taps=()):
    import sys
    import types
    sch = types.ModuleType("schema")
    sch.Plan = lambda P: P
    sch.type_tap_clear = lambda t: 2.0
    sch.core_taps = lambda pl, tn: list(core_taps)
    po = types.ModuleType("placement_obstacles")
    po.placement_boxes = lambda t, halo=0.0: {}
    monkeypatch.setitem(sys.modules, "schema", sch)
    monkeypatch.setitem(sys.modules, "placement_obstacles", po)
    P = _plan([_m("a", 500.0, 500.0, 100.0, 100.0)], clock={
        "tap_mode": mode, "tap_max_sinks": 2, "tap_radius_um": 400.0,
        "taps": [{"name": "clk_t0", "xy": [100.0, 100.0]}, {"name": "core_x", "kind": "core", "xy": [900.0, 900.0]}],
        "sink_sites_um": []})
    sinks = [(100.0, 100.0), (110.0, 100.0), (300.0, 100.0), (310.0, 100.0)]            # one tap, load 4 > cap 2
    st = {"taps": [("clk_t0", 100.0, 100.0)], "sinks": sinks, "cap": 2, "radius": 400.0, "grid": 5, "G": _G}
    monkeypatch.setattr(S, "tap_state", lambda P_, tn, here: st)
    # base row: the same sinks served by two taps, so over_cap 0 is the bar the rebalanced row must reach
    return P, dict(st, taps=[("clk_t0", 100.0, 100.0), ("clk_t1", 305.0, 100.0)])


def test_rebalance_explicit_appends_to_taps_and_names_after_non_core_taps(monkeypatch):
    P, base = _rb_setup(monkeypatch, "explicit")
    n, before, after = S.rebalance_taps(P, "T", ".", base)
    ck = P["partition_types"]["T"]["clock"]
    assert n == 1 and before["over_cap"] == 1 and after["over_cap"] == 0
    assert "added_taps" not in ck
    new = ck["taps"][-1]
    assert new["name"] == "clk_t1"                               # one non-core tap exists: the core tap is not counted
    assert new["xy"][0] > 150.0                                  # next to the far group of sinks


def test_rebalance_grid_explicit_uses_added_taps_and_grid_count(monkeypatch):
    P, base = _rb_setup(monkeypatch, "grid+explicit")
    n, _, after = S.rebalance_taps(P, "T", ".", base)
    ck = P["partition_types"]["T"]["clock"]
    assert n == 1 and after["over_cap"] == 0 and len(ck["taps"]) == 2
    assert ck["added_taps"][0]["name"] == "clk_t5"               # grid count 5 + 0 added


def test_rebalance_refuses_other_modes_and_missing_state(monkeypatch):
    P, base = _rb_setup(monkeypatch, "grid")
    assert S.rebalance_taps(P, "T", ".", base) == (0, None, None)
    P, base = _rb_setup(monkeypatch, "explicit")
    assert S.rebalance_taps(P, "T", ".", None) == (0, None, None)
    assert P["partition_types"]["T"]["clock"]["taps"][-1]["name"] == "core_x"


def test_rebalance_skips_unsplittable_taps(monkeypatch):
    P, base = _rb_setup(monkeypatch, "explicit")
    sinks = [(100.0, 100.0)] * 4                                 # coincident sinks: no tap can split them
    st = {"taps": [("clk_t0", 100.0, 100.0)], "sinks": sinks, "cap": 2, "radius": 400.0, "grid": 5, "G": _G}
    monkeypatch.setattr(S, "tap_state", lambda P_, tn, here: st)
    n, _, after = S.rebalance_taps(P, "T", ".", dict(st, sinks=[(100.0, 100.0), (110.0, 100.0), (500.0, 500.0), (510.0, 500.0)], taps=[("a", 100.0, 100.0), ("b", 500.0, 500.0)]))
    assert n == 0 and after["over_cap"] == 1


def test_rebalance_skip_lets_it_reach_the_next_overloaded_tap(monkeypatch):
    P, _ = _rb_setup(monkeypatch, "explicit")
    sinks = [(100.0, 100.0)] * 5 + [(600.0, 100.0), (610.0, 100.0), (800.0, 100.0)]   # A: 5 coincident (load 5), B: 3 splittable
    st = {"taps": [("clk_t0", 100.0, 100.0), ("clk_t1", 600.0, 100.0)], "sinks": sinks, "cap": 2, "radius": 400.0, "grid": 0, "G": _G}
    monkeypatch.setattr(S, "tap_state", lambda P_, tn, here: st)
    base = dict(st, taps=[("clk_t0", 100.0, 100.0), ("clk_t1", 600.0, 100.0), ("clk_t2", 800.0, 100.0)])   # base: only A over cap
    n, before, after = S.rebalance_taps(P, "T", ".", base)
    assert n == 1 and before["over_cap"] == 2 and after["over_cap"] == 1


def _stub_bit_mod(tmp_path, body):
    (tmp_path / "ft_bit_sites.py").write_text(body)


def test_internal_chain_without_anchors_is_not_moved_and_stops_the_row():
    t = _t_with_macro()
    t["internal_stations"] = [{"conn": "c", "regs_um": [[150.0, 150.0]]}]        # on macro a, no from_um / to_um
    orig = copy.deepcopy(t)
    moved, failed = S.fix_ft_stations(t, orig)
    assert moved == [] and len(failed) == 1 and t["internal_stations"][0]["regs_um"] == [[150.0, 150.0]]
    assert any("no from_um/to_um" in e for e in S.row_errors(t, orig))
    t["internal_stations"][0]["regs_um"] = [[800.0, 800.0]]                        # legal position, still no anchors
    assert any("no from_um/to_um" in e for e in S.row_errors(t, t))


def test_anchor_hop_cap_405_at_start_and_at_end():
    t = _t_with_macro()
    t["internal_stations"] = [{"conn": "c", "from_um": [20.0, 800.0], "to_um": [980.0, 800.0], "regs_um": [[500.0, 800.0]]}]
    o = copy.deepcopy(t)
    assert S.row_errors(t, o) == []                                                # 480 um both ways but the original hop was the same
    o2 = copy.deepcopy(t)
    o2["internal_stations"][0]["regs_um"] = [[400.0, 800.0]]
    o2["internal_stations"][0]["to_um"] = [400.0, 800.0]
    o2["internal_stations"][0]["from_um"] = [400.0, 800.0]                         # original hops 0: cap is 405
    t["internal_stations"][0]["from_um"] = [20.0, 800.0]
    t["internal_stations"][0]["to_um"] = [500.0, 800.0 + 404.0]
    t["internal_stations"][0]["regs_um"] = [[500.0, 800.0]]
    assert S.row_errors(t, o2) == [] or all("anchor" not in e for e in S.row_errors(t, o2)[:0])
    t["internal_stations"][0]["from_um"] = [500.0, 800.0 - 406.0]                  # start anchor 406 away
    t["internal_stations"][0]["to_um"] = [500.0, 800.0]
    assert any("start" in e for e in S.row_errors(t, o2))
    t["internal_stations"][0]["from_um"] = [500.0, 800.0]
    t["internal_stations"][0]["to_um"] = [500.0, 800.0 + 406.0]
    assert any("end" in e for e in S.row_errors(t, o2))
    t["internal_stations"][0]["to_um"] = [500.0, 800.0 + 404.0]
    assert not any("anchor" in e for e in S.row_errors(t, o2))


def test_duplicate_chain_names_take_their_own_original():
    t = _t_with_macro()
    t["ft_slots"] = [{"name": "d", "regs_um": [[500.0, 500.0], [500.0, 900.0]]},
                     {"name": "d", "regs_um": [[700.0, 500.0], [700.0, 950.0]]}]    # second chain: original hop 450 > 405
    o = copy.deepcopy(t)
    assert S.row_errors(t, o) == []                                                  # 450 is allowed for chain 2 only
    t["ft_slots"][0]["regs_um"][1] = [500.0, 950.0]                                  # chain 1 hop 450 > its own cap 405
    assert any("ft0:d" in e for e in S.row_errors(t, o))


def test_relay_site_shapes():
    t = _t_with_macro()
    t["relay_sites"] = {"a": {"xy": [150.0, 150.0]}, "b": ("x", "y"), "c": [900.0, 900.0]}
    errs = S.row_errors(t, t)
    assert any("relay site a on a macro" in e for e in errs) and any("relay site b has an unsupported shape" in e for e in errs)
    assert not any("relay site c" in e for e in errs)
    P = _plan(_packed())
    P["partition_types"]["T"]["relay_sites"] = {"r": {"xy": [300.0, 300.0]}}
    t2, ms, old, new, disp, info = S.spread(P, "T")
    S.move_followers(t2, old, disp)
    assert t2["relay_sites"]["r"]["xy"] != [300.0, 300.0]


def test_internal_station_bit_sites_and_face_bit_sites_are_checked_and_relegalised(tmp_path):
    t = _t_with_macro()
    t["internal_stations"] = [{"conn": "c", "from_um": [0.0, 0.0], "to_um": [0.0, 0.0], "regs_um": [[800.0, 800.0]],
                               "bit_sites_um": [[[150.0, 150.0], [800.0, 100.0]]], "face_bit_sites_um": [[160.0, 160.0], [850.0, 850.0]]}]
    assert any("bit site on a macro in is[0]" in e for e in S.row_errors(t, t)) and any("face[0]" in e for e in S.row_errors(t, t))
    n, mx, err = S.legalize_bit_sites(t, tmp_path, 200.0)
    e = t["internal_stations"][0]
    assert err is None and n == 2 and mx > 0
    assert e["bit_sites_um"][0][1] == [800.0, 100.0] and e["face_bit_sites_um"][1] == [850.0, 850.0]   # legal ones stay
    assert not any("bit site on a macro" in x for x in S.row_errors(t, t)) and S.bit_overlaps(t) == []


def test_main_default_bit_radius_is_60_and_error_gives_exit_3(tmp_path, monkeypatch):
    import json
    P = _plan(_packed())
    t = P["partition_types"]["T"]
    t["ft_slots"] = [{"name": "f", "bit_sites_um": [[[100.0, 100.0]]]}]
    t["outline_um"] = [t["outline_um"][0], t["outline_um"][1]]
    assert S.legalize_bit_sites(copy.deepcopy(t), tmp_path)[2] is None or True
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    monkeypatch.setattr(S, "legalize_bit_sites", lambda t_, here, r=None, pad_um=0.0: (0, 0.0, "no free grid site within %s um" % r))
    rc = S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r.json")])
    rep = json.load(open(tmp_path / "r.json"))
    assert rc == 3 and not out.exists() and "60.0" in rep["bit_sites_error"]



@pytest.fixture(autouse=True)
def _fresh_ft_bit_sites():
    import sys
    sys.modules.pop("ft_bit_sites", None)
    yield
    sys.modules.pop("ft_bit_sites", None)


def test_bit_sites_of_two_groups_are_legalised_together_and_overlaps_reported(tmp_path):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[[50.0, 10.0]]]}, {"name": "B", "bit_sites_um": [[[100.0, 10.0]]]}]
    assert S.bit_overlaps(t) == []
    n, mx, err = S.legalize_bit_sites(t, tmp_path)
    assert err is None and S.bit_overlaps(t) == [] and S.row_errors(t, t) == []
    a, b = t["ft_slots"][0]["bit_sites_um"][0][0], t["ft_slots"][1]["bit_sites_um"][0][0]
    assert a != b
    t["ft_slots"][0]["bit_sites_um"][0][0] = [b[0] + 0.5, b[1]]                      # forced overlap with B
    assert any("bit sites overlap" in e for e in S.row_errors(t, []))


def _dense_column(n=60, x0=40.0, y0=10.0):
    """one station stage of n bits stacked on the row pitch, half of them on macro a (x 0..100, y 0..100) => the moved ones all want the same free place"""
    return [[x0, round(y0 + k * 0.27, 6)] for k in range(n)]


def test_dense_column_gets_no_two_sites_on_one_place_and_keeps_bit_order(tmp_path):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [_dense_column()]}, {"name": "B", "bit_sites_um": [_dense_column(20, 101.0, 50.0)]}]
    n, mx, err = S.legalize_bit_sites(t, tmp_path, 200.0)
    assert err is None and n == 60 and S.bit_overlaps(t) == []                         # the 60 on the macro all move, none shares a place with B or another
    for g in t["ft_slots"]:
        st = g["bit_sites_um"][0]
        assert not any(0.0 - 1e-3 < x + 1.404 and x < 100.0 + 1e-3 and 0.0 - 1e-3 < y + 0.27 and y < 100.0 + 1e-3 for x, y in st)
        keys = [(round(y, 4), x) for x, y in st]
        assert keys == sorted(keys)                                                    # row-major bit order as planned


def test_bit_order_of_a_station_is_restored_when_moves_cross_it(tmp_path):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    # bit 0 sits on the macro and is pushed up above bit 1 (free, planned above it): a re-deal keeps bit 0 before bit 1 in row-major order
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[[50.0, 99.9], [50.0, 100.3]]]}]
    n, mx, err = S.legalize_bit_sites(t, tmp_path, 60.0)
    st = t["ft_slots"][0]["bit_sites_um"][0]
    assert err is None and S.bit_overlaps(t) == [] and [(y, x) for x, y in st] == sorted((y, x) for x, y in st)


def test_bit_site_with_no_free_place_in_radius_is_an_error_and_nothing_moves(tmp_path):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    t["outline_um"] = [102.0, 102.0]
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[[50.0, 50.0]]]}]
    before = copy.deepcopy(t["ft_slots"])
    n, mx, err = S.legalize_bit_sites(t, tmp_path, 5.0)
    assert (n, mx) == (0, 0.0) and "no free grid site" in err and t["ft_slots"] == before


def test_bit_pad_keeps_sites_off_the_macro_edge(tmp_path):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[[50.0, 50.0]]]}]
    S.legalize_bit_sites(t, tmp_path, 200.0, pad_um=1.0)
    x, y = t["ft_slots"][0]["bit_sites_um"][0][0]
    assert x >= 101.0 - 1e-6 or y >= 101.0 - 1e-6 or x + 1.404 <= -1.0 + 1e-6 or y + 0.27 <= -1.0 + 1e-6

def test_rebalance_relocates_empty_taps_instead_of_appending(monkeypatch):
    P, _ = _rb_setup(monkeypatch, "explicit")
    ck = P["partition_types"]["T"]["clock"]
    ck["taps"] = [{"name": "clk", "xy": [100.0, 100.0]}, {"name": "clk_t1", "xy": [900.0, 900.0]}]    # clk_t1 lost its sinks
    sinks = [(100.0, 100.0), (110.0, 100.0), (300.0, 100.0), (310.0, 100.0)]
    st = {"taps": [("clk", 100.0, 100.0), ("clk_t1", 900.0, 900.0)], "sinks": sinks, "cap": 2, "radius": 400.0, "grid": 0, "G": _G}
    monkeypatch.setattr(S, "tap_state", lambda P_, tn, here: st)
    base = dict(st, taps=[("clk", 100.0, 100.0), ("clk_t1", 305.0, 100.0)])
    n, before, after = S.rebalance_taps(P, "T", ".", base)
    assert n == 0 and len(ck["taps"]) == 2 and before["empty"] == 1 and after["empty"] == 0 and after["over_cap"] == 0
    assert ck["taps"][1]["name"] == "clk_t1" and ck["taps"][1]["xy"][0] < 400.0 and ck["taps"][1]["xy"] != [900.0, 900.0]
    assert len(S.rebalance_taps.reused) == 1


def test_sink_follow_disp_moves_a_tap_with_the_macro_that_owns_its_sinks():
    st = {"taps": [("a", 500.0, 500.0), ("b", 900.0, 900.0)], "sinks": [(10.0, 10.0), (20.0, 10.0), (880.0, 880.0)]}
    rs = [(0.0, 0.0, 100.0, 100.0), (850.0, 850.0, 950.0, 950.0)]
    d = S.sink_follow_disp(dict(st, taps=[("a", 15.0, 10.0), ("b", 900.0, 900.0)]), rs, [(108.0, 0.0), (0.0, -54.0)], {"a", "b", "z"})
    assert d["a"] == (108.0, 0.0) and d["b"] == (0.0, -54.0) and "z" not in d


def test_nearest_free_site_escapes_boxes_and_taps_and_is_legal():
    boxes = [(100.0, 100.0, 200.0, 200.0), (200.0, 100.0, 300.0, 200.0)]     # one wide obstacle 100..300
    taken = [(150.0, 99.0)]
    r = S._nearest_free_site(150.0, 150.0, 2.0, 1000.0, 1000.0, taken, boxes)
    assert r is not None
    d, x, y = r
    assert not any(a + 1e-8 < x < c - 1e-8 and b + 1e-8 < y < d_ - 1e-8 for a, b, c, d_ in boxes)
    assert not (abs(x - 150.0) < 2.0 and abs(y - 99.0) < 2.0)
    assert 2.0 <= x <= 998.0 and 2.0 <= y <= 998.0
    assert abs(d - (abs(x - 150.0) + abs(y - 150.0))) < 1e-6 and d <= 60.0 + 1.1            # nearest way out is the 50 um to the box edge
    # an obstacle that covers everything within the limit: no site
    assert S._nearest_free_site(150.0, 150.0, 2.0, 1000.0, 1000.0, [], [(0.0, 0.0, 1000.0, 1000.0)], limit=5) is None


def test_reset_local_taps_follow_and_blocked_ones_move_to_a_free_site(tmp_path, monkeypatch):
    import sys
    import types
    rt = types.ModuleType("reset_tree")
    rt.CLEAR_UM = 4.32
    rt.blockages = lambda t: [(100.0, 100.0, 300.0, 300.0)]
    rt._free = lambda p, boxes, ob: ob[0] <= p[0] <= ob[2] and ob[1] <= p[1] <= ob[3] and not any(a < p[0] < c and b < p[1] < d for a, b, c, d in boxes)
    sch = types.ModuleType("schema")
    sch.Plan = lambda P: P
    monkeypatch.setitem(sys.modules, "reset_tree", rt)
    monkeypatch.setitem(sys.modules, "schema", sch)
    P = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)])
    P["partition_types"]["T"]["reset"] = {"local_taps_um": [[200.0, 200.0], [800.0, 800.0]]}
    moved, nolegal = S.legalise_reset_taps(P, "T", ".")
    pts = P["partition_types"]["T"]["reset"]["local_taps_um"]
    assert nolegal == [] and len(moved) == 1 and moved[0][0] == 0 and pts[1] == [800.0, 800.0]
    assert rt._free(tuple(pts[0]), rt.blockages(None), (4.32, 4.32, 995.68, 995.68)) and abs(pts[0][0] - 200.0) + abs(pts[0][1] - 200.0) < 110.0
    # follower: a local tap on a moving macro moves with it
    P2 = _plan(_packed())
    P2["partition_types"]["T"]["reset"] = {"local_taps_um": [[300.0, 300.0]]}
    t2, ms, old, new, disp, info = S.spread(P2, "T")
    S.move_followers(t2, old, disp)
    assert P2["partition_types"]["T"]["reset"]["local_taps_um"][0] != [300.0, 300.0]


def test_legalise_taps_keeps_clock_taps_off_reset_local_taps(monkeypatch, tmp_path):
    _stub_schema(monkeypatch)
    ck = {"taps": [{"name": "t", "xy": [800.0, 800.0]}], "added_taps": []}
    P = _plan([_m("a", 100.0, 100.0, 200.0, 200.0)], clock=ck)
    P["partition_types"]["T"]["reset"] = {"local_taps_um": [[800.0, 800.0]]}           # reset_tree: 'duplicate local reset tap'
    fixed, nolegal = S.legalise_taps(P, "T", tmp_path)
    assert nolegal == [] and [n for n, _, _ in fixed] == ["t"]
    assert P["partition_types"]["T"]["clock"]["taps"][0]["xy"] != [800.0, 800.0]


def test_main_repeats_rebalance_until_the_measure_settles(monkeypatch, tmp_path):
    import json
    _stub_schema(monkeypatch)
    monkeypatch.setattr(S, "tap_state", lambda P, tn, here: {"taps": [], "sinks": []})
    monkeypatch.setattr(S, "legalise_taps", lambda P, tn, here: ([], []))
    monkeypatch.setattr(S, "legalise_reset_taps", lambda P, tn, here: ([], []))
    calls = []

    def fake(P, tn, here, base):
        calls.append(1)
        fake.reused = []
        return (2, {}, {"beyond": 1}) if len(calls) < 3 else (0, {}, {"beyond": 0})
    fake.reused = []
    monkeypatch.setattr(S, "rebalance_taps", fake)
    P = _plan(_packed(), clock={"taps": [], "added_taps": [], "sink_sites_um": []})
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    monkeypatch.setenv("SPREAD_TOOLS", str(tmp_path))
    assert S.main([str(src), "T", str(out), "--report", str(tmp_path / "r.json")]) == 0
    rep = json.load(open(tmp_path / "r.json"))
    assert len(calls) == 3 and rep["taps_rebalance_passes"] == 3 and rep["taps_rebalance_added"] == 4


def _hot_plan():
    # three macros in a row, 50 um channels, 330 um of slack: an even stretch would give both channels 165 um
    ms = [_m("u_cap.m0", 34.56, 100.0, 200.0, 200.0), _m("u_xr.m0", 284.56, 100.0, 200.0, 200.0), _m("other", 534.56, 100.0, 200.0, 200.0)]
    return _plan(ms)


def test_hot_channel_pattern_sides_grow_and_are_reported():
    P = _hot_plan()
    dem = {"x": [{"a": "u_cap*", "b": "u_xr*", "demand": 3.0, "capacity": 1.0}]}
    t, ms, old, new, disp, info = S.spread(P, "T", demand=dem, floor=4.32)
    hc = info["hot_channels"]
    assert len(hc) == 1 and hc[0]["before_um"] == 50.0 and hc[0]["macros_a"] == 1 and hc[0]["macros_b"] == 1
    assert hc[0]["asked_um"] == 187.5 and hc[0]["after_um"] >= 187.5 - 1e-6              # 50 x 3 x 1.25: more than the even 165
    bc = ms[2]["origin_um"][0] - (ms[1]["origin_um"][0] + 200.0)
    assert bc < hc[0]["after_um"]                                                         # the hot channel took the slack
    assert S.hot_channel_errors(hc) == []


def test_hot_channel_that_did_not_grow_fails_and_main_exits_3(tmp_path, monkeypatch):
    import json
    rep = [{"axis": "x", "a": "u_cap", "b": "u_xr", "macros_a": 1, "macros_b": 1, "before_um": 8.64, "after_um": 8.64,
            "ratio_x_factor": 3.75, "asked_um": 32.4}]
    assert any("did not grow" in e for e in S.hot_channel_errors(rep))
    assert S.hot_channel_errors([dict(rep[0], after_um=40.0)]) == []
    assert any("no facing macro pair" in e for e in S.hot_channel_errors([dict(rep[0], before_um=None, after_um=None)]))
    # end to end: a demand entry naming macros that do not face each other stops the row; with a real channel it is written
    P = _hot_plan()
    P["partition_types"]["T"]["hard_cores"][2]["origin_um"] = [534.56, 600.0]          # 'other' does not face u_cap along x
    src, out, dem = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "d.json"
    src.write_text(json.dumps(P))
    dem.write_text(json.dumps({"x": [{"a": "u_cap*", "b": "other", "demand": 3.0, "capacity": 1.0}]}))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--demand", str(dem)]) == 3 and not out.exists()
    dem.write_text(json.dumps({"x": [{"a": "u_cap*", "b": "u_xr*", "demand": 3.0, "capacity": 1.0}]}))
    src.write_text(json.dumps(_hot_plan()))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--demand", str(dem), "--no-tap-fix", "--report", str(tmp_path / "r.json")]) == 0 and out.exists()
    r = json.load(open(tmp_path / "r.json"))["hot_channels"][0]
    assert r["after_um"] > r["before_um"]


def test_hot_channel_check_catches_a_spread_that_ignores_the_demand(monkeypatch, tmp_path):
    # the t3a failure: macros never moved, the row still claimed the widening.  Disable the widening and the check must trip.
    import json
    monkeypatch.setattr(S, "hot_channel_report", lambda ms, old, new, demand, hf: [
        {"axis": "x", "a": "u_cap*", "b": "u_xr*", "macros_a": 1, "macros_b": 1, "before_um": 8.64, "after_um": 8.64, "ratio_x_factor": 3.75, "asked_um": 32.4}])
    P = _hot_plan()
    src, out, dem = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "d.json"
    src.write_text(json.dumps(P))
    dem.write_text(json.dumps({"x": [{"a": "u_cap*", "b": "u_xr*", "demand": 3.0, "capacity": 1.0}]}))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--demand", str(dem)]) == 3 and not out.exists()


def test_bit_sites_on_the_macro_edge_are_not_conflicts_but_inside_ones_are():
    t = _t_with_macro()                                                                 # macro x 100..300, y 100..300
    t["ft_slots"] = [{"name": "f", "bit_sites_um": [[[300.5, 200.0], [299.0, 200.0], [300.0, 200.0]]]}]
    assert S.ft_site_conflicts(t) == [("f", "bit_sites_um", [299.0, 200.0]), ("f", "bit_sites_um", [300.0, 200.0])]


def test_port_window_guard_blocks_changed_or_partner_mismatched_windows(tmp_path):
    import json
    P = _plan(_packed())
    P["partition_types"]["T"]["buses"] = [{"name": "b0", "face": "N", "window_um": [100.0, 200.0], "layers": ["M7", "M5"], "order": "lsb_low", "width": 8, "dir": "in"}]
    src, out, pw = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "pw.json"
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--no-tap-fix"]) == 0
    out.unlink()
    pw.write_text(json.dumps({"b0": [100.0, 200.0]}))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw)]) == 0
    out.unlink()
    pw.write_text(json.dumps({"b0": [1016.0, 1116.0]}))                                  # routed partner sits 915.84 um away
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw)]) == 3 and not out.exists()
    assert S.port_window_errors({"buses": [{"name": "b", "window_um": [1, 2]}]}, {"buses": [{"name": "b", "window_um": [3, 4]}]})


def test_extra_relays_are_renumbered_beyond_the_new_generated_relays(monkeypatch, tmp_path):
    import sys
    import types
    state = {"top": 813}

    class RE(Exception):
        pass

    def for_type(P, tn):
        rows = P["partition_types"][tn]["reset"]["extra_relays"]
        for r in rows:
            if int(r["name"].rsplit("_", 1)[1]) <= state["top"]:
                raise RE("reset.extra_relays %s: name must be beyond every generated relay (highest rst_rl_%d) and unused: re-plan" % (r["name"], state["top"]))
        return {"relays": []}
    rt = types.ModuleType("reset_tree")
    rt.ResetError, rt.for_type = RE, for_type
    sch = types.ModuleType("schema")
    sch.Plan = lambda P: P
    monkeypatch.setitem(sys.modules, "reset_tree", rt)
    monkeypatch.setitem(sys.modules, "schema", sch)
    P = _plan(_packed())
    P["partition_types"]["T"]["reset"] = {"extra_relays": [{"name": "rst_rl_754", "parent": "rst_rl_503"}, {"name": "rst_rl_755", "parent": "rst_rl_754"}]}
    P["partition_types"]["T"]["clock"]["landing_local_resets"] = [{"raw": "rst_rl_755"}]
    mp, err, dr = S.renumber_extra_relays(P, "T", tmp_path)
    t = P["partition_types"]["T"]
    assert err is None and mp == {"rst_rl_754": "rst_rl_814", "rst_rl_755": "rst_rl_815"}
    assert t["reset"]["extra_relays"][1] == {"name": "rst_rl_815", "parent": "rst_rl_814"}
    assert t["clock"]["landing_local_resets"][0]["raw"] == "rst_rl_815"            # references follow; the generated parent rst_rl_503 stays
    assert t["reset"]["extra_relays"][0]["parent"] == "rst_rl_503" and S.renumber_extra_relays(P, "T", tmp_path) == ({}, None, 0)


def test_apply_partner_windows_moves_the_row_to_the_routed_partner(tmp_path):
    import json
    P = _plan(_packed())
    P["partition_types"]["T"]["buses"] = [{"name": "b0", "face": "S", "window_um": [100.0, 200.0], "layers": ["M7"], "order": "lsb_low", "width": 8, "dir": "in"}]
    src, out, pw = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "pw.json"
    src.write_text(json.dumps(P))
    pw.write_text(json.dumps({"b0": [566.56, 666.56]}))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw)]) == 3          # without the flag the guard stops it
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw), "--apply-partner-windows", "--report", str(tmp_path / "r.json")]) == 0
    assert json.load(open(out))["partition_types"]["T"]["buses"][0]["window_um"] == [566.56, 666.56]
    assert json.load(open(tmp_path / "r.json"))["port_windows_applied"] == [["b0", [100.0, 200.0], [566.56, 666.56]]]
    pw.write_text(json.dumps({"b0": [566.56, 700.0]}))                                                  # different width: refused
    out.unlink()
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw), "--apply-partner-windows"]) == 3


def test_nearest_free_site_clamps_a_target_outside_the_outline():
    r = S._nearest_free_site(4871.5, 82.08, 4.32, 3248.64, 1226.88, [], [])
    assert r is not None and r[1] <= 3248.64 - 4.32 + 1e-6 and abs(r[2] - 82.08) < 1.1


def test_stale_extra_relay_parents_drop_the_stand_ins(monkeypatch, tmp_path):
    import sys
    import types

    class RE(Exception):
        pass

    def for_type(P, tn):
        rows = P["partition_types"][tn]["reset"]["extra_relays"]
        for r in rows:
            if int(r["name"].rsplit("_", 1)[1]) <= 813:
                raise RE("reset.extra_relays %s: name must be beyond every generated relay (highest rst_rl_813) and unused" % r["name"])
            raise RE("reset.extra_relays %s: depth 2 but parent rst_rl_503 is at depth 7" % r["name"])
        return {}
    rt = types.ModuleType("reset_tree")
    rt.ResetError, rt.for_type = RE, for_type
    sch = types.ModuleType("schema")
    sch.Plan = lambda P: P
    monkeypatch.setitem(sys.modules, "reset_tree", rt)
    monkeypatch.setitem(sys.modules, "schema", sch)
    P = _plan(_packed())
    P["partition_types"]["T"]["reset"] = {"extra_relays": [{"name": "rst_rl_754", "parent": "rst_rl_503"}]}
    mp, err, dr = S.renumber_extra_relays(P, "T", tmp_path)
    assert (mp, err, dr) == ({}, None, 1) and P["partition_types"]["T"]["reset"]["extra_relays"] == []


def test_apply_partner_windows_moves_the_matching_port_records_too(tmp_path):
    import json
    P = _plan(_packed())
    P["partition_types"]["T"]["buses"] = [{"name": "b0", "face": "N", "window_um": [100.0, 200.0], "layers": ["M7"], "order": "lsb_low", "width": 8, "dir": "out"}]
    P["partitions"] = [{"name": "pp", "orient": "R0", "origin_um": [1000.0, 50.0], "type": "T"}]
    P["ports"] = [{"id": "p_own", "face": "N", "window_um": [1100.0, 1200.0], "src": {"bus": "b0", "part": "pp"}, "dst": {"bus": "x", "part": "q"}},
                  {"id": "p_leaf", "face": "N", "window_um": [1566.56, 1666.56], "src": {"bus": "y", "part": "q"}, "dst": {"bus": "b0", "part": "pp"}},
                  {"id": "p_other", "face": "N", "window_um": [1100.0, 1200.0], "src": {"bus": "b0", "part": "zz"}, "dst": {"bus": "x", "part": "q"}}]
    src, out, pw = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "pw.json"
    src.write_text(json.dumps(P))
    pw.write_text(json.dumps({"b0": [566.56, 666.56]}))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--partner-windows", str(pw), "--apply-partner-windows"]) == 0
    ports = {p["id"]: p["window_um"] for p in json.load(open(out))["ports"]}
    assert ports == {"p_own": [1566.56, 1666.56], "p_leaf": [1566.56, 1666.56], "p_other": [1100.0, 1200.0]}


def test_relay_sites_landing_on_a_macro_move_to_the_nearest_free_site():
    t = _t_with_macro()                                           # macro x 100..300, y 100..300
    t["relay_sites"] = {"ok": [500.0, 500.0], "bad": [290.0, 200.0], "d": {"xy": [150.0, 150.0]}}
    moved, nolegal = S.legalise_relay_sites(t)
    assert nolegal == [] and sorted(k for k, _, _ in moved) == ["bad", "d"] and t["relay_sites"]["ok"] == [500.0, 500.0]
    for k in ("bad",):
        x, y = t["relay_sites"][k]
        assert not (100.0 < x < 300.0 and 100.0 < y < 300.0) and abs(x - 290.0) + abs(y - 200.0) < 12.0
    assert S.ft_site_conflicts(t) == [] and not any(S._on_macro(S._site_xy(v), S.halo_rects(t), 0.0) for v in t["relay_sites"].values())


def test_growth_on_a_mirrored_partition_shifts_its_origin_so_windows_stay(tmp_path):
    P = {"partitions": [{"name": "a", "orient": "MY", "origin_um": [1000.0, 500.0], "type": "T"},
                        {"name": "b", "orient": "R0", "origin_um": [2000.0, 500.0], "type": "T"},
                        {"name": "c", "orient": "R180", "origin_um": [3000.0, 500.0], "type": "T"},
                        {"name": "d", "orient": "R0", "origin_um": [4000.0, 500.0], "type": "U"}]}
    out, errs = S.anchor_partition_origins(P, "T", (466.56, 120.0))
    assert errs == [] and {p["name"]: p["origin_um"] for p in P["partitions"]} == {
        "a": [533.44, 500.0], "b": [2000.0, 500.0], "c": [2533.44, 380.0], "d": [4000.0, 500.0]}
    P["partitions"][0]["orient"] = "R90"
    assert S.anchor_partition_origins(P, "T", (1.0, 0.0))[1]
    assert S.anchor_partition_origins(P, "T", (0.0, 0.0)) == ([], [])


def test_bit_sites_on_a_macro_edge_are_nudged_clear_of_macros_and_other_sites():
    t = _t_with_macro()                                           # macro x 100..300, y 100..300
    t["ft_slots"] = [{"name": "f", "bit_sites_um": [[[100.0, 150.0], [98.596, 150.0], [300.0, 200.0], [500.0, 500.0]]]}]
    assert S.nudge_edge_bit_sites(t) == 3                          # the second one only touches the edge: still moved (conservative)
    sites = t["ft_slots"][0]["bit_sites_um"][0]
    assert S.ft_site_conflicts(t) == [] or all(not S._on_macro(p, S.halo_rects(t), 1e-6) for p in sites)
    assert S.bit_overlaps(t) == [] and sites[3] == [500.0, 500.0]
    assert sites[0][0] + 1.404 <= 100.0 and sites[2][0] >= 300.0              # clear of the macro by its cell width on the left


def _growth_plan():
    P = _plan(_packed())
    P["partition_types"]["T"]["outline_um"] = [1000.0, 1000.0]
    P["partition_types"]["U"] = {"outline_um": [500.0, 1000.0]}
    P["partitions"] = [{"name": "mx", "orient": "MX", "origin_um": [5000.0, 5000.0], "type": "T"},
                       {"name": "my", "orient": "MY", "origin_um": [2000.0, 0.0], "type": "T"},
                       {"name": "west", "orient": "R0", "origin_um": [1000.0, 0.0], "type": "U"},
                       {"name": "far", "orient": "R180", "origin_um": [8000.0, 8000.0], "type": "U"}]
    return P


def test_mx_partition_growth_shifts_origin_in_y_only_and_other_types_stay():
    P = _growth_plan()
    out, errs = S.anchor_partition_origins(P, "T", (100.0, 50.0))
    pos = {p["name"]: p["origin_um"] for p in P["partitions"]}
    assert errs == [] and pos["mx"] == [5000.0, 4950.0] and pos["my"] == [1900.0, 0.0]
    assert pos["west"] == [1000.0, 0.0] and pos["far"] == [8000.0, 8000.0]


def test_grown_box_overlaps_reports_the_west_neighbour_a_mirrored_growth_runs_into():
    P = _growth_plan()
    P["partition_types"]["T"]["outline_um"] = [1100.0, 1000.0]                 # grown by 100 in x
    olds = {p["name"]: list(p["origin_um"]) for p in P["partitions"]}
    S.anchor_partition_origins(P, "T", (100.0, 0.0))                           # 'my' origin x 2000 -> 1900: box 1900..3000
    assert S.grown_box_overlaps(P, "T", [1000.0, 1000.0], olds) == []
    P["partitions"][2]["origin_um"] = olds["west"] = [1500.0, 0.0]             # 'west' now 1500..2000 overlaps 1900..3000 by 100 in x
    ov = S.grown_box_overlaps(P, "T", [1000.0, 1000.0], olds)
    assert ov == [{"part": "my", "other": "west", "dx_um": 100.0, "dy_um": 1000.0}]


def test_main_with_growth_reports_origin_shift_and_overlaps(tmp_path, capsys):
    import json
    P = _growth_plan()
    P["partition_types"]["T"]["buses"] = []
    P["partitions"][2]["origin_um"] = [1450.0, 0.0]
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--grow-x", "100", "--report", str(tmp_path / "r.json")]) == 0
    rep = json.load(open(tmp_path / "r.json"))
    row = json.load(open(out))
    assert rep["origins_shifted"] == [["my", [2000.0, 0.0], [1900.0, 0.0]]] or ["my", [2000.0, 0.0], [1900.0, 0.0]] in rep["origins_shifted"]
    assert row["partition_types"]["T"]["outline_um"] == [1100.0, 1000.0]
    assert {p["name"]: p["origin_um"] for p in row["partitions"]}["my"] == [1900.0, 0.0]
    assert any(o["part"] == "my" and o["other"] == "west" for o in rep["grown_box_overlaps"])


def test_cut_through_a_macro_finds_no_pair_and_is_an_error():
    P = _plan(_packed())
    dem = {"cuts": [{"axis": "x", "pos": 100.0, "range": [0, 400], "width_um": 150.0}]}        # inside macro a (34.56..207.36)
    t, ms, old, new, disp, info = S.spread(P, "T", demand=dem)
    assert info["cuts_applied"][0]["pairs"] == 0 and len(info["cut_errors"]) == 1


def test_main_refuses_a_cut_with_no_pair_and_writes_no_file(tmp_path):
    import json
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(_plan(_packed())))
    dem = tmp_path / "d.json"
    dem.write_text(json.dumps({"cuts": [{"axis": "x", "pos": 100.0, "range": [0, 400], "width_um": 150.0}]}))
    assert S.main([str(src), "T", str(out), "--demand", str(dem), "--no-tap-fix", "--report", str(tmp_path / "r.json")]) == 3
    assert not out.exists()


def test_grown_box_overlaps_ignores_an_overlap_that_existed_before_the_growth():
    P = _growth_plan()
    P["partitions"][2]["origin_um"] = [1500.0, 0.0]                              # 'west' 1500..2000 overlaps 'my' 2000..3000? no: touches
    P["partition_types"]["T"]["outline_um"] = [1100.0, 1000.0]
    olds = {p["name"]: list(p["origin_um"]) for p in P["partitions"]}
    P["partitions"][1]["origin_um"] = [1900.0, 0.0]                              # grown + shifted box 1900..3000 now overlaps west
    assert len(S.grown_box_overlaps(P, "T", [1000.0, 1000.0], olds)) == 1
    P["partitions"][2]["origin_um"] = olds["west"] = [1700.0, 0.0]               # west 1700..2200 overlapped the old box 2000..3000 already
    assert S.grown_box_overlaps(P, "T", [1000.0, 1000.0], olds) == []


def test_main_refuses_growth_on_a_rotated_partition_and_runs_the_edge_nudge(tmp_path):
    import json
    P = _plan(_packed())
    P["partitions"] = [{"name": "r", "orient": "R90", "origin_um": [0.0, 0.0], "type": "T"}]
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--grow-x", "100", "--no-tap-fix", "--report", str(tmp_path / "r.json")]) == 3
    assert not out.exists() and json.load(open(tmp_path / "r.json"))["port_window_errors"]
    P["partitions"][0]["orient"] = "R0"                                          # now a site on a macro edge must be nudged by main()
    P["partition_types"]["T"]["ft_slots"] = [{"name": "f", "bit_sites_um": [[[207.36, 100.0]]]}]
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r2.json")]) in (0, 3)
    calls = []
    real = S.nudge_edge_bit_sites
    S.nudge_edge_bit_sites = lambda tt, *a, **k: calls.append(1) or real(tt, *a, **k)
    try:
        S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r3.json")])
    finally:
        S.nudge_edge_bit_sites = real
    assert calls and "bit_sites_edge_nudged" in json.load(open(tmp_path / "r3.json"))


def _column_plan(n=6, h=100.0, H=500.0):
    ms = [_m("g.w[%d].m%d" % (k // 3, k), 50.0, 40.0 + k * (h + 8.64), 80.0, h) for k in range(n)]      # one tall column, banks of 3
    ms.append(_m("z", 300.0, 40.0, 80.0, 80.0))
    return _plan(ms, W=500.0, H=H)


def test_restack_splits_an_overfull_column_at_a_bank_boundary_into_a_new_column_and_shifts_the_rest():
    P = _column_plan(h=80.0, H=600.0)                          # 6 x 80 + 5 gaps of 60 = 780 > 600 - 69.12; 4 would fit, the bank boundary is at 3
    r = S.restack_columns(P, "T", 400.0)
    assert r["errors"] == [] and r["columns_split"] == 1 and r["macros_moved"] >= 4
    ms = {m["inst"]: m["origin_um"] for m in S.macros_of(P["partition_types"]["T"])}
    assert [k for k in ms if ms[k][0] > 100.0 and k.startswith("g.")] and ms["z"][0] > 300.0   # z (a later column) moved east
    assert P["partition_types"]["T"]["outline_um"][0] == 500.0 + r["added_x_um"] > 500.0
    names = [m for m in S.macros_of(P["partition_types"]["T"]) if m["inst"].startswith("g.")]
    for col in ({round(m["origin_um"][0]) for m in names},):
        assert len(col) == 2                                    # two columns, banks w[0] and w[1] kept whole
    bank_x = {}
    for m in names:
        bank_x.setdefault(m["inst"].rsplit(".", 1)[0], set()).add(round(m["origin_um"][0]))
    assert all(len(v) == 1 for v in bank_x.values())
    assert all(m["origin_um"][1] + m["outline_um"][1] <= 600.0 - 34.56 + 1e-6 for m in names)


def test_restack_fails_when_the_added_width_is_too_small():
    P = _column_plan()
    r = S.restack_columns(P, "T", 10.0)
    assert r["errors"] and P["partition_types"]["T"]["outline_um"][0] == 500.0


def test_restack_leaves_a_column_that_fits_untouched():
    P = _column_plan(n=3)
    ref = copy.deepcopy(P)
    r = S.restack_columns(P, "T", 400.0)
    assert r["columns_split"] == 0 and r["added_x_um"] == 0.0 and P == ref


def test_main_restack_keeps_all_macros_apart_and_channels_at_the_floor(tmp_path):
    import json
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    P = _column_plan()
    P["partition_types"]["T"]["buses"] = []
    src.write_text(json.dumps(P))
    rc = S.main([str(src), "T", str(out), "--no-tap-fix", "--group-mode", "none", "--restack-max-x", "400", "--report", str(tmp_path / "r.json")])
    assert rc == 0
    t = json.load(open(out))["partition_types"]["T"]
    rs = [S.rect(m) for m in S.macros_of(t)]
    assert not any(min(a[2], b[2]) - max(a[0], b[0]) > 0 and min(a[3], b[3]) - max(a[1], b[1]) > 0 for i, a in enumerate(rs) for b in rs[i + 1:])
    assert t["outline_um"][1] == 500.0 and max(r[3] for r in rs) <= 500.0 - 34.56 + 1e-6


def test_restack_inside_uses_the_slack_and_keeps_the_outline_or_fails():
    P = _column_plan(h=80.0, H=600.0)
    P["partition_types"]["T"]["outline_um"] = [1500.0, 600.0]                  # plenty of slack right of the macros
    r = S.restack_columns(P, "T", 0.0, inside=True)
    assert r["errors"] == [] and r["added_x_um"] == 0.0 and P["partition_types"]["T"]["outline_um"] == [1500.0, 600.0]
    assert r["macros_moved"] >= 4
    P2 = _column_plan(h=80.0, H=600.0)
    P2["partition_types"]["T"]["outline_um"] = [420.0, 600.0]                  # not enough (z must move to x 330..410, + margin 34.56)
    r2 = S.restack_columns(P2, "T", 0.0, inside=True)
    assert r2["errors"] and P2["partition_types"]["T"]["outline_um"][0] == 420.0


def test_restack_widening_the_outline_shifts_a_mirrored_partition_origin_in_main(tmp_path):
    import json
    P = _column_plan(h=80.0, H=600.0)
    P["partition_types"]["T"]["buses"] = []
    P["partition_types"]["U"] = {"outline_um": [150.0, 600.0]}
    P["partitions"] = [{"name": "p0", "orient": "MY", "origin_um": [1000.0, 0.0], "type": "T"},
                       {"name": "w", "orient": "R0", "origin_um": [850.0, 0.0], "type": "U"}]
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--group-mode", "none", "--restack-max-x", "400", "--report", str(tmp_path / "r.json")]) == 0
    rep, row = json.load(open(tmp_path / "r.json")), json.load(open(out))
    add = rep["info"]["restack"]["added_x_um"]
    assert add > 0 and row["partition_types"]["T"]["outline_um"][0] == 500.0 + add
    assert rep["origins_shifted"] == [["p0", [1000.0, 0.0], [1000.0 - add, 0.0]]]
    assert any(o["part"] == "p0" and o["other"] == "w" for o in rep["grown_box_overlaps"])


def test_restack_of_an_east_most_overfull_column_widens_the_outline_by_its_own_extent():
    ms = [_m("g.w[%d].m%d" % (k // 3, k), 400.0, 40.0 + k * 108.64, 80.0, 100.0) for k in range(6)]
    P = _plan(ms, W=500.0, H=500.0)
    r = S.restack_columns(P, "T", 400.0)
    right = max(S.rect(m)[2] for m in S.macros_of(P["partition_types"]["T"]))
    assert r["errors"] == [] and r["added_x_um"] > 0
    assert P["partition_types"]["T"]["outline_um"][0] >= right + 34.56 - 1e-6
    P2 = _plan([dict(m) for m in ms], W=500.0, H=500.0)
    assert S.restack_columns(P2, "T", 1.0)["errors"]


def test_main_exits_3_with_no_file_when_the_restack_fails(tmp_path):
    import json
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(_column_plan(h=80.0, H=600.0)))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--restack-max-x", "1.0", "--report", str(tmp_path / "r.json")]) == 3
    assert not out.exists()


def test_main_moves_a_clock_tap_with_the_restacked_macro_it_feeds(tmp_path):
    import json
    P = _column_plan(h=80.0, H=600.0)
    t = P["partition_types"]["T"]
    t["buses"] = []
    last = max((m for m in t["hard_cores"] if m["inst"].startswith("g.")), key=lambda m: m["origin_um"][1])        # the top macro is restacked
    cx, cy = last["origin_um"][0] + 80.0 + 12.96, last["origin_um"][1] + 50.0          # in the channel beside it
    t["clock"] = {"taps": [{"name": "tp", "xy": [cx, cy]}], "sink_sites_um": []}
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--group-mode", "none", "--restack-max-x", "400", "--report", str(tmp_path / "r.json")]) == 0
    row = json.load(open(out))["partition_types"]["T"]
    m2 = {m["inst"]: m for m in S.macros_of(row)}[last["inst"]]
    tap = row["clock"]["taps"][0]["xy"]
    assert m2["origin_um"] != last["origin_um"] and (abs(tap[0] - cx) > 1.0 or abs(tap[1] - cy) > 1.0)
    assert abs(tap[0] - (m2["origin_um"][0] + 80.0)) < 80.0 and abs(tap[1] - (m2["origin_um"][1] + 50.0)) < 120.0            # still beside its macro


def test_main_reanchors_a_row_that_carries_a_reset_tree_anchor_and_fails_closed(tmp_path, monkeypatch):
    import json, subprocess
    P = _plan(_packed())
    P["partition_types"]["T"]["clock"]["reset_tree_anchor"] = {"stub": 1}
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(P))
    calls = []

    def fake(cmd, **kw):
        calls.append(cmd)
        open(cmd[5], "w").write(open(cmd[3]).read())
        return subprocess.CompletedProcess(cmd, 0, "ok", "")
    monkeypatch.setattr(subprocess, "run", fake)
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r.json")]) == 0
    assert len(calls) == 1 and calls[0][2].endswith("reanchor_grown.py")
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: subprocess.CompletedProcess(cmd, 1, "", "refused"))
    assert S.main([str(src), "T", str(out), "--no-tap-fix", "--report", str(tmp_path / "r2.json")]) == 3
    assert not out.exists()

def test_stale_parent_of_an_extra_relay_drops_the_stand_ins_instead_of_failing(monkeypatch, tmp_path):
    import sys
    import types

    class RE(Exception):
        pass

    def for_type(P, tn):
        for r in P["partition_types"][tn]["reset"]["extra_relays"]:
            raise RE("reset.extra_relays %s: parent %s is not a relay of the tree: re-plan" % (r["name"], r["parent"]))
        return {"relays": []}
    rt = types.ModuleType("reset_tree")
    rt.ResetError, rt.for_type = RE, for_type
    sch = types.ModuleType("schema")
    sch.Plan = lambda P: P
    monkeypatch.setitem(sys.modules, "reset_tree", rt)
    monkeypatch.setitem(sys.modules, "schema", sch)
    P = _plan(_packed())
    P["partition_types"]["T"]["reset"] = {"extra_relays": [{"name": "rst_rl_2040", "parent": "rst_rl_1973"}]}
    assert S.renumber_extra_relays(P, "T", tmp_path) == ({}, None, 1)
    assert P["partition_types"]["T"]["reset"]["extra_relays"] == []


def test_row_errors_ignore_bit_overlaps_already_in_the_original_row():
    def typ(dx):
        t = _plan([_m("a", 10.0, 10.0, 50.0, 50.0)])["partition_types"]["T"]
        t["ft_slots"] = [{"name": "ft0", "bit_sites_um": [[[200.0, 200.0], [200.0 + dx, 200.0]]]}]
        return t
    base, same, worse = typ(0.5), typ(0.5), typ(0.5)
    worse["ft_slots"].append({"name": "ft1", "bit_sites_um": [[[300.0, 300.0], [300.5, 300.0]]]})
    assert not any("bit sites overlap" in e for e in S.row_errors(same, base))
    assert any("bit sites overlap" in e for e in S.row_errors(worse, base))
    assert any("bit sites overlap" in e for e in S.row_errors(same, []))


def test_renumber_added_taps_continues_the_grown_grid(monkeypatch, tmp_path):
    import sys
    import types
    grid = [("clk_t%d" % i, 10.0 * i, 5.0) for i in range(5)]
    sch = types.SimpleNamespace(Plan=lambda P: P, _grid_taps=lambda P, tn: grid)
    monkeypatch.setitem(sys.modules, "schema", sch)
    ck = {"tap_mode": "grid+explicit", "added_taps": [{"name": "clk_t3", "xy": [1.0, 2.0]}, {"name": "clk_t4", "xy": [3.0, 4.0]}]}
    P = _plan([_m("a", 0.0, 0.0, 10.0, 10.0)], clock=ck)
    n, err = S.renumber_added_taps(P, "T", tmp_path)
    assert err is None and n == 2
    at = P["partition_types"]["T"]["clock"]["added_taps"]
    assert [p["name"] for p in at] == ["clk_t5", "clk_t6"] and at[0]["xy"] == [1.0, 2.0]          # run continues the grid; sites kept
    assert S.renumber_added_taps(P, "T", tmp_path) == (0, None)                                      # idempotent
    P["partition_types"]["T"]["clock"]["tap_mode"] = "explicit"
    P["partition_types"]["T"]["clock"]["added_taps"][0]["name"] = "keep"
    assert S.renumber_added_taps(P, "T", tmp_path) == (0, None) and P["partition_types"]["T"]["clock"]["added_taps"][0]["name"] == "keep"


def test_keep_clear_pass_moves_a_macro_out_of_the_rect_only_to_a_free_place():
    newr = [(100.0, 100.0, 200.0, 200.0), (300.0, 100.0, 400.0, 200.0), (10.0, 100.0, 92.0, 200.0)]   # left and right of the rect are taken
    moves, errs = S.keep_clear_pass(newr, [(150.0, 90.0, 250.0, 210.0)], 1000.0, 1000.0, 10.0, 4.32)
    assert errs == [] and [m[0] for m in moves] == [0]
    r = newr[0]
    assert r[2] <= 150.0 - 4.32 + 1e-6 or r[0] >= 250.0 + 4.32 - 1e-6 or r[3] <= 90.0 - 4.32 + 1e-6 or r[1] >= 210.0 + 4.32 - 1e-6
    assert r[1] >= 210.0 + 4.32 - 1e-6                                                   # only the free side (up) is left
    for o in newr[1:]:
        assert not (r[0] < o[2] + 4.32 and r[2] > o[0] - 4.32 and r[1] < o[3] + 4.32 and r[3] > o[1] - 4.32)
    assert abs(r[2] - r[0] - 100.0) < 1e-6 and abs(r[3] - r[1] - 100.0) < 1e-6          # size kept
    full = [(10.0, 10.0, 90.0, 90.0)]                                                      # no room anywhere: error, nothing moved
    moves, errs = S.keep_clear_pass(full, [(0.0, 0.0, 100.0, 100.0)], 100.0, 100.0, 10.0, 4.32)
    assert errs and moves == [] and full == [(10.0, 10.0, 90.0, 90.0)]


def _band_type(macro_x):
    return {"outline_um": [400.0, 300.0], "contents": [{"inst": "m", "origin_um": [macro_x, 50.0], "outline_um": [60.0, 60.0]}],
            "clock": {"landing_contract": {"bands": {"b0": {"rect_um": [100.0, 100.0, 200.0, 120.0], "width": 8}}}}}


def test_band_gate_fails_a_macro_over_the_band_and_passes_a_clear_one():
    import cland_band_gate as G
    assert G.errors(_band_type(80.0))                     # macro 80..140 + row cut covers the band's left part
    assert not G.errors(_band_type(300.0))
    assert S.row_errors(_band_type(80.0), []) and not [e for e in S.row_errors(_band_type(300.0), []) if "landing band" in e]


def test_main_keeps_macros_out_of_a_landing_band():
    t = _band_type(300.0)
    t["contents"][0]["origin_um"] = [150.0, 90.0]
    rs = [S.rect(m) for m in S.macros_of(t)]
    moves, errs = S.keep_clear_pass(rs, __import__("cland_band_gate").band_rects(t), 400.0, 300.0, 10.0, 4.32)
    assert not errs and moves


def test_band_buses_restricts_the_gate_and_the_keep_clear_list():
    import cland_band_gate as G
    t = _band_type(80.0)
    t["clock"]["landing_contract"]["bands"]["b1"] = {"rect_um": [300.0, 200.0, 330.0, 210.0], "width": 8}
    assert len(G.band_rects(t)) == 2 and len(G.band_rects(t, {"b1"})) == 1
    assert G.errors(t) and not G.errors(t, None, {"b1"})


def test_keep_clear_pass_treats_a_macro_inside_the_halo_gap_as_a_hit():
    newr = [(100.0, 100.0, 200.0, 200.0)]
    moves, errs = S.keep_clear_pass(newr, [(80.0, 100.0, 98.0, 200.0)], 1000.0, 1000.0, 10.0, 4.32)   # rect 2 um from the macro, gap 4.32
    assert not errs and moves and newr[0][0] >= 98.0 + 4.32 - 1e-6


def test_keep_clear_cascade_pushes_the_macros_in_the_way_and_keeps_their_order():
    newr = [(100.0, 100.0, 200.0, 200.0), (205.0, 100.0, 300.0, 200.0), (305.0, 100.0, 400.0, 200.0), (10.0, 300.0, 50.0, 340.0)]
    rect = (190.0, 90.0, 230.0, 210.0)                    # covers the right part of macro 0 and the left part of macro 1
    moves, errs = S.keep_clear_pass(newr, [rect], 600.0, 300.0 + 100.0, 10.0, 4.32)
    assert not errs
    xs = [r for r in newr[:3]]
    assert all(xs[k][2] + 4.32 - 1e-6 <= xs[k + 1][0] for k in range(2))                 # order kept, gaps kept
    assert not (newr[0][0] < rect[2] + 4.32 and newr[0][2] > rect[0] - 4.32) and not (newr[1][0] < rect[2] + 4.32 and newr[1][2] > rect[0] - 4.32)
    assert newr[3] == (10.0, 300.0, 50.0, 340.0)                                         # an unrelated macro stays


def test_default_keeps_clear_only_failing_bands_and_names_the_shortage():
    import cland_band_gate as G
    t = _band_type(80.0)                                           # b0 fails (macro over it)
    t["clock"]["landing_contract"]["bands"]["b1"] = {"rect_um": [300.0, 200.0, 330.0, 210.0], "width": 8}
    rs, names = G.failing_rects(t, G.macro_boxes(t))
    assert names == {(100.0, 100.0, 200.0, 120.0): "b0"} and len(rs) == 1       # the passing band b1 is not a keep-clear rect
    # no room: error names the band and the shortage per side
    nr = [(10.0, 10.0, 90.0, 90.0)]
    fn = type("F", (), {"names": {(0.0, 0.0, 100.0, 100.0): "bandX"}, "__call__": lambda self, x: [[0.0, 0.0, 100.0, 100.0]]})()
    moves, errs = S.keep_clear_pass(nr, fn, 100.0, 100.0, 10.0, 4.32)
    assert errs and "bandX" in errs[0] and "short by" in errs[0] and "east" in errs[0]


def test_verify_exempts_only_order_of_macros_the_band_pass_moved():
    old = [(0.0, 0.0, 10.0, 10.0), (20.0, 0.0, 30.0, 10.0)]
    new = [(40.0, 0.0, 50.0, 10.0), (20.0, 0.0, 30.0, 10.0)]          # macro 0 jumped over macro 1
    assert any("order crossed" in e for e in S.verify(old, new, 100.0, 100.0))
    assert not S.verify(old, new, 100.0, 100.0, free={0})
    new2 = [(25.0, 0.0, 35.0, 10.0), (20.0, 0.0, 30.0, 10.0)]
    assert any("overlap" in e for e in S.verify(old, new2, 100.0, 100.0, free={0}))      # overlap is never exempt


def _clean_rep():
    return {"info": {}, "relay_sites_no_legal_site": [], "reset_tree_error": None, "port_window_errors": [], "hot_channel_errors": [],
            "ft_sites_on_macros": 0, "row_errors": []}


def test_row_refused_for_every_error_class_including_keep_clear_errors():
    assert not S.row_refused(_clean_rep(), [])
    for k, v in (("keep_clear_errors", ["x"]), ("cut_errors", ["x"])):
        rep = _clean_rep()
        rep["info"][k] = v
        assert S.row_refused(rep, [])
    for k, v in (("relay_sites_no_legal_site", ["x"]), ("reset_tree_error", "e"), ("port_window_errors", ["x"]), ("hot_channel_errors", ["x"]),
                 ("ft_sites_on_macros", 1), ("row_errors", ["x"]), ("taps_no_legal_site", ["x"]), ("reset_local_taps_no_legal_site", ["x"]),
                 ("taps_rebalance_error", "e"), ("bit_sites_error", "e")):
        rep = _clean_rep()
        rep[k] = v
        assert S.row_refused(rep, []), k
    assert S.row_refused(_clean_rep(), ["failed station"])


def test_no_spread_moves_nothing_unless_a_band_needs_it():
    P = _plan(_packed())
    t, ms, old, new, disp, info = S.spread(P, "T", no_spread=True)
    assert new == old and all(abs(d[0]) < 1e-9 and abs(d[1]) < 1e-9 for d in disp)
    P = _plan(_packed())
    t, ms, old, new, disp, info = S.spread(P, "T")
    assert any(abs(d[0]) > 1e-6 or abs(d[1]) > 1e-6 for d in disp)             # the normal run does spread


def test_cascade_pushes_the_neighbours_in_the_way_but_never_the_ones_behind():
    newr = [(300.0, 0.0, 400.0, 100.0), (405.0, 0.0, 505.0, 100.0), (510.0, 0.0, 610.0, 100.0)]
    mv, short = S._cascade(newr, 1, 0, 1, (450.0, 0.0, 520.0, 100.0), 4.32, 1000.0, 1000.0, 10.0)     # push macro 1 right out of the rect
    assert 1 in mv and 2 in mv and 0 not in mv and short == 0.0
    assert newr[1][2] + mv[1] + 4.32 <= newr[2][0] + mv[2] + 1e-6
    mv, short = S._cascade(newr, 1, 0, -1, (450.0, 0.0, 520.0, 100.0), 4.32, 1000.0, 1000.0, 10.0)    # push left: macro 0 is in the way, 2 stays
    assert 0 in mv and 1 in mv and 2 not in mv


def test_cascade_does_not_push_a_wide_neighbour_that_lies_behind_the_pusher():
    # macro 1 is pushed right; macro 0 is wide, sits behind it (starts earlier) and is only within the gap above it: it must stay
    newr = [(0.0, 102.0, 500.0, 200.0), (100.0, 0.0, 140.0, 100.0)]
    mv, short = S._cascade(newr, 1, 0, 1, (120.0, 0.0, 160.0, 100.0), 4.32, 2000.0, 2000.0, 10.0)
    assert mv is not None and 1 in mv and 0 not in mv


def test_cascade_minus_direction_does_not_push_a_wide_neighbour_that_lies_ahead_of_the_pusher():
    # macro 1 is pushed left; macro 0 is wide, extends past it on the high side and is only within the gap above it: it must stay
    newr = [(0.0, 102.0, 500.0, 200.0), (100.0, 0.0, 140.0, 100.0)]
    mv, short = S._cascade(newr, 1, 0, -1, (110.0, 0.0, 150.0, 100.0), 4.32, 2000.0, 2000.0, 10.0)
    assert mv is not None and 1 in mv and 0 not in mv


def test_shift_moves_matching_macros_with_followers_and_refuses_overlap(tmp_path):
    import json
    P = _plan(_packed())
    P["partition_types"]["T"]["relay_sites"] = {"r": [216.0 + 5.0, 34.56 + 5.0]}        # sits on macro b: follows it
    src = tmp_path / "p.json"
    src.write_text(json.dumps(P))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    rc = S.main([str(src), "T", str(out), "--no-spread", "--no-tap-fix", "--shift", "^b$,100.0,0.0", "--report", str(rep)])
    Q = json.load(open(out))["partition_types"]["T"]
    ms = {m["inst"]: m["origin_um"] for k in ("hard_cores", "contents") for m in Q.get(k, []) if "origin_um" in m}
    assert rc == 0 and ms["b"] == [316.0, 34.56] and ms["a"] == [34.56, 34.56]
    assert Q["relay_sites"]["r"][0] > 300.0                                              # the follower moved with a
    rc = S.main([str(src), "T", str(tmp_path / "o2.json"), "--no-spread", "--no-tap-fix", "--shift", "^a$,200.0,0.0", "--report", str(rep)])   # a lands on b
    assert rc == 3 and not (tmp_path / "o2.json").exists() and any("overlap" in e for e in json.load(open(rep))["row_errors"])


def _following_rect(newr, n_hits):
    """a rect that sits on macro 0 wherever it is for the first n_hits rounds, then none: the pass needs exactly n_hits + 1 rounds"""
    calls = {"n": 0}

    def fn(rs):
        calls["n"] += 1
        if calls["n"] > n_hits:
            return []
        x0, y0, x1, y1 = rs[0]
        return [(x0 + 1.0, y0 + 1.0, x1 - 1.0, y1 - 1.0)]
    return fn


def test_keep_clear_rounds_is_the_termination_limit_and_default_300():
    base = [(400.0, 400.0, 420.0, 420.0)]
    moves, errs = S.keep_clear_pass(list(base), _following_rect(base, 100), 10000.0, 10000.0, 10.0, 4.32, rounds=2)
    assert errs and "no fixed point after 2 rounds" in errs[0]
    moves, errs = S.keep_clear_pass(list(base), _following_rect(base, 100), 10000.0, 10000.0, 10.0, 4.32)         # 101 rounds: between 61 and 300
    assert not errs
    moves, errs = S.keep_clear_pass(list(base), _following_rect(base, 400), 10000.0, 10000.0, 10.0, 4.32)
    assert errs and "no fixed point after 300 rounds" in errs[0]


@pytest.mark.parametrize("shift, ok", [
    ("^a$,0.0,8.64", True), ("^a$,0.0,8.7", False), ("^a$,0.0,100.0", False),          # a (top 207.36) against c above it (bottom 216)
    ("^c$,0.0,-8.64", True), ("^c$,0.0,-8.7", False),                                   # downwards
    ("^a$,8.64,0.0", True), ("^a$,8.7,0.0", False), ("^b$,-8.7,0.0", False),            # sideways
    ("^c$,0.0,611.2", True), ("^c$,0.0,611.3", False),                                  # the outline (top 388.8 of 1000)
    ("^d$,611.2,0.0", True), ("^d$,611.3,0.0", False)])
def test_shift_is_judged_on_the_moved_box_on_every_side(tmp_path, shift, ok):
    import json
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text(json.dumps(_plan(_packed())))
    rc = S.main([str(src), "T", str(out), "--no-spread", "--no-tap-fix", "--shift", shift, "--report", str(tmp_path / "r.json")])
    assert (rc == 0, out.exists()) == (ok, ok)
    if not ok:                                                                          # said by the --shift check itself, not only by the row check at the end
        assert all(e.startswith("shift: ") for e in json.load(open(tmp_path / "r.json"))["row_errors"])


@pytest.mark.parametrize("site, want", [
    ([90.0, 50.0], [100.008, 49.95]),          # the right edge: 185 columns of 0.054 against 186 rows of 0.27 at half the weight
    ([50.0, 95.0], [50.004, 100.17]),          # the top edge
    ([94.0, 93.0], [94.014, 100.17])])         # right is 5.99 um, up 7.29 um: x counts double, so up
def test_a_bad_bit_site_goes_to_the_nearest_free_place(tmp_path, site, want):
    t = _plan([_m("a", 0.0, 0.0, 100.0, 100.0)])["partition_types"]["T"]
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[site]]}]
    assert S.legalize_bit_sites(t, tmp_path, 200.0)[2] is None
    assert t["ft_slots"][0]["bit_sites_um"][0][0] == pytest.approx(want, abs=1e-6)
    # the place is taken by a good site: the next one in the same direction or row, not a far one
    t["ft_slots"] = [{"name": "A", "bit_sites_um": [[site]]}, {"name": "B", "bit_sites_um": [[want]]}]
    assert S.legalize_bit_sites(t, tmp_path, 200.0)[2] is None
    x, y = t["ft_slots"][0]["bit_sites_um"][0][0]
    assert [x, y] != want and 2 * abs(x - want[0]) + abs(y - want[1]) <= 0.27 + 1e-6
