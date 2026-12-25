import copy

import pytest

import die_frame_stretch as D
import schema as S


def core(inst, x, y, w=100.0, h=100.0):
    return {"inst": inst, "origin_um": [x, y], "outline_um": [w, h], "orient": "R0"}


def bus(name, face, lo, hi, d="in"):
    return {"name": name, "dir": d, "face": face, "window_um": [lo, hi], "layers": ["M5"], "width": 4}


def plan(orient_b="R0"):
    """columns a | b (b optionally mirrored) and c on top of a; station s (another family, no cores) east of b; row r under all"""
    col = lambda cores, buses: {"outline_um": [400.0, 300.0], "hard_cores": cores, "buses": buses,
                                 "clock": {"taps": [{"name": "t0", "xy": [150.0, 50.0]}], "tap_um": [10.0, 10.0]},
                                 "relay_sites": {"r": [250.0, 250.0]}, "band": {"rect_um": [0.0, 0.0, 400.0, 300.0]}}
    w, e = ("W", "E") if orient_b == "R0" else ("E", "W")
    types = {
        "col_a": col([core("a", 0, 0), core("b", 110, 0), core("c", 0, 110), core("d", 300, 200)],
                     [bus("e", "E", 20.0, 60.0, "out"), bus("n", "N", 300.0, 340.0, "out")]),
        "col_b": col([core("a", 10, 10), core("b", 120, 10)], [bus("w", w, 20.0, 60.0), bus("e2", e, 200.0, 240.0, "out")]),
        "col_c": col([core("a", 10, 10)], [bus("s", "S", 300.0, 340.0)]),
        "sta": {"outline_um": [400.0, 300.0], "buses": [bus("w", "W", 200.0, 240.0), bus("s", "S", 100.0, 140.0)],
                "ft_slots": [{"name": "f", "regs_um": [[200.0, 150.0]]}]},
        "row": {"outline_um": [1200.0, 100.0], "hard_cores": [core("m", 100, 0, 600.0, 50.0)], "buses": [bus("n", "N", 900.0, 940.0, "out")]},
    }
    parts = [{"name": "a", "type": "col_a", "origin_um": [0.0, 100.0]},
             {"name": "b", "type": "col_b", "origin_um": [400.0, 100.0], "orient": orient_b},
             {"name": "c", "type": "col_c", "origin_um": [0.0, 400.0]}, {"name": "s", "type": "sta", "origin_um": [800.0, 100.0]},
             {"name": "r", "type": "row", "origin_um": [0.0, 0.0]}]
    ports = [{"id": "ab", "src": {"part": "a", "bus": "e"}, "dst": {"part": "b", "bus": "w"}, "face": "E", "window_um": [120.0, 160.0],
              "layers": ["M5"], "width": 4},
             {"id": "ac", "src": {"part": "a", "bus": "n"}, "dst": {"part": "c", "bus": "s"}, "width": 4},
             {"id": "bs", "src": {"part": "b", "bus": "e2"}, "dst": {"part": "s", "bus": "w"}, "face": "E", "window_um": [300.0, 340.0],
              "layers": ["M5"], "width": 4},
             {"id": "rs", "src": {"part": "r", "bus": "n"}, "dst": {"part": "s", "bus": "s"}, "width": 4}]
    return {"die": {"outline_um": [1200.0, 700.0], "channels": [{"reason": "ring", "rect_um": [0.0, 0.0, 1200.0, 0.0]}]},
            "partition_types": types, "partitions": parts, "ports": ports,
            "clock": {"feed": {"tap": {"a": [10.0, 110.0], "s": [1000.0, 250.0]}}}, "reset": {"in_sites": {"col_a": [150.0, 50.0]}}}


def geoms(raw):
    """die-frame geometry of every declared side of every port (schema.Plan.port_geom_from)"""
    P = object.__new__(S.Plan)
    P.raw, P.types, P.parts = raw, raw["partition_types"], {p["name"]: p for p in raw["partitions"]}
    out = {}
    for pr in raw["ports"]:
        g = [P.port_geom_from(pr, s) for s in ("src", "dst")]
        g = [(x[0], tuple(x[1])) for x in g if x]
        if "window_um" in pr:
            g.append((pr["face"], tuple(pr["window_um"])))
        out[pr["id"]] = g
    return out


def one(g):
    return len({(f, tuple(round(v, 6) for v in w)) for f, w in g}) == 1


def gaps_ok(t, gap):
    bx = [D.CS.box(c) for c in t["hard_cores"]]
    for a in bx:
        for b in bx:
            for ax in (0, 1):
                o = 1 - ax
                sep = b[ax] - a[ax + 2]
                if min(a[o + 2], b[o + 2]) - max(a[o], b[o]) > 1e-6 and -1e-6 <= sep < gap - 1e-6:
                    return False
    return True


@pytest.mark.parametrize("orient_b", ["R0", "MY"])
def test_ports_agree_gaps_hold_and_partitions_abut(orient_b):
    raw = plan(orient_b)
    assert all(one(g) for g in geoms(raw).values())                   # the fixture itself is consistent
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, passive=("rigid", "elastic"))
    assert not rep["placement_errors"]
    assert all(one(g) for g in geoms(new).values())
    T = new["partition_types"]
    assert all(gaps_ok(T[t], 50.0) for t in ("col_a", "col_b", "col_c"))
    R = {p["name"]: D.part_rect(p, T) for p in new["partitions"]}
    assert R["a"][2] == R["b"][0] and R["a"][3] == R["c"][1] and R["b"][2] == R["s"][0]                 # still abutted
    assert R["a"][1] == R["r"][3] and T["row"] == raw["partition_types"]["row"]       # the rigid row under the columns keeps its type
    assert new["die"]["outline_um"][0] > 1200.0 and new["die"]["outline_um"][1] > 700.0
    assert new["die"]["channels"][0]["rect_um"] == [0.0, 0.0, new["die"]["outline_um"][0], 0.0]       # rows on the die outline stay on it
    assert T["col_a"]["band"]["rect_um"] == [0.0, 0.0] + T["col_a"]["outline_um"]                     # region rects stretch corner by corner
    assert not rep["unknown_rows"]


def test_passive_type_is_cut_in_y_and_keeps_its_x():
    raw = plan()
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, passive=("rigid", "elastic"))
    T = new["partition_types"]
    assert T["sta"]["outline_um"][0] == 400.0 and T["sta"]["outline_um"][1] == T["col_b"]["outline_um"][1] > 300.0    # x whole, y with its row
    assert rep["rigid_cut"] == {"x": ["r"], "y": []}                # the row is cut in x and follows the uncut station it has a port with
    assert "sta" in rep["types"] and not rep["types"]["sta"]["selected"]
    assert new["reset"]["in_sites"]["col_a"] == T["col_a"]["clock"]["taps"][0]["xy"]
    a = next(p for p in new["partitions"] if p["name"] == "a")
    assert new["clock"]["feed"]["tap"]["a"] == [a["origin_um"][0] + 10.0, a["origin_um"][1] + 10.0]


def test_point_inside_a_cut_core_follows_the_core():
    raw = plan()
    # a wide core in col_c spans the x step that the cores of col_a open below it: a point inside it keeps its offset to the core
    raw["partition_types"]["col_c"]["hard_cores"] = [core("w", 10, 10, 380.0, 50.0)]
    raw["partition_types"]["col_c"]["relay_sites"] = {"r": [350.0, 30.0]}
    new, _ = D.apply(raw, "^col_", gap=50.0, grid=10.0)
    t = new["partition_types"]["col_c"]
    assert t["relay_sites"]["r"][0] - t["hard_cores"][0]["origin_um"][0] == 340.0 and t["outline_um"][0] > 400.0


def test_rigid_cluster_without_one_move_is_refused():
    raw = plan()
    # s (not elastic) is cut in y by the columns beside it; without its port to the row it has no uncut rigid neighbour to follow
    raw["ports"] = [p for p in raw["ports"] if p["id"] != "rs"]
    raw["partition_types"]["sta"]["buses"].pop()
    raw["partition_types"]["row"]["buses"].pop()
    with pytest.raises(SystemExit, match="rigid cluster"):
        D.apply(copy.deepcopy(raw), "^col_", gap=50.0, grid=10.0, passive=("rigid", "rigid"))


def test_multi_window_port_moves_as_one_body():
    raw = plan()
    pr = raw["ports"][0]                                   # a.e -> b.w on the E face of a, die y 120..160
    pr["segments"] = [{"pins": 2, "window_um": [120.0, 130.0]}, {"pins": 2, "window_um": [150.0, 160.0]}]
    new, _ = D.apply(raw, "^col_", gap=50.0, grid=10.0)
    q = new["ports"][0]
    ws = [s["window_um"] for s in q["segments"]]
    assert [min(w[0] for w in ws), max(w[1] for w in ws)] == q["window_um"]
    assert ws[1][0] - ws[0][0] == 30.0 and all(one(g) for g in geoms(new).values())


def test_added_tap_that_the_new_grid_covers_is_resited(monkeypatch):
    new = {"partition_types": {"t": {"outline_um": [400.0, 300.0], "hard_cores": [],
                                     "clock": {"tap_mode": "grid+explicit", "added_taps": [{"name": "clk_t1", "xy": [200.0, 150.0]}]}}}}
    monkeypatch.setattr(S, "Plan", lambda raw, path=None: None)
    monkeypatch.setattr(S, "_grid_taps", lambda P, tn: [("clk", 200.0, 150.0)])
    moved = D.legalize_added_taps(new, ["t"], None)
    x, y = new["partition_types"]["t"]["clock"]["added_taps"][0]["xy"]
    assert moved["t"][0][0] == "clk_t1" and (abs(x - 200.0) >= 8.64 - 1e-6 or abs(y - 150.0) >= 8.64 - 1e-6)


def test_cluster_keeps_its_spacing_and_is_pushed_from_the_rest():
    raw = plan()
    t = raw["partition_types"]["col_a"]
    t["hard_cores"] = [core("u_s1", 0, 0), core("u_c1_0", 110, 0), core("x", 220, 0), core("d", 300, 200)]
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, cluster_re=r"^u_[sc](\d+)(?:_\d+)?$")
    s, c, x = (D.CS.box(k) for k in new["partition_types"]["col_a"]["hard_cores"][:3])
    assert c[0] - s[2] == 10.0                       # inside the cluster: the spacing of the input plan
    assert x[0] - c[2] >= 50.0 - 1e-6                # cluster | other core: the gap
    assert rep["clusters"]["n"] == 1 and rep["clusters"]["x"]["cluster_pairs"] == 1
    assert all(one(g) for g in geoms(new).values())


def test_free_core_between_cluster_members_joins_the_body_and_other_rows_still_step():
    raw = plan()
    t = raw["partition_types"]["col_a"]
    # k sits between the two members and faces the second from the low side: stepping it alone would push it into u_c1_0
    t["hard_cores"] = [core("u_s1", 0, 0, 50.0), core("k", 60, 0, 50.0), core("u_c1_0", 120, 0, 50.0), core("d", 300, 200)]
    # col_c (the row above col_a) has two cores inside the x span of that cluster: they must still get their gap
    raw["partition_types"]["col_c"]["hard_cores"] = [core("p", 10, 10, 40.0), core("q", 60, 10, 40.0)]
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, cluster_re=r"^u_[sc](\d+)(?:_\d+)?$")
    s, k, c = (D.CS.box(x) for x in new["partition_types"]["col_a"]["hard_cores"][:3])
    assert k[0] - s[2] == 10.0 and c[0] - k[2] == 10.0
    assert rep["clusters"]["x"]["absorbed_cores"] == 1
    p, q = (D.CS.box(x) for x in new["partition_types"]["col_c"]["hard_cores"])
    assert q[0] - p[2] >= 50.0 - 1e-6
    assert all(one(g) for g in geoms(new).values())


def test_reset_pick_keeps_the_place_and_prefers_the_same_depth():
    import die_frame_reset as R
    rel = [{"q": "rst_rl_1", "depth": 7, "xy": [10.0, 10.0]}, {"q": "rst_rl_2", "depth": 8, "xy": [100.0, 0.0]},
           {"q": "rst_rl_3", "depth": 8, "xy": [900.0, 0.0]}, {"q": "rst_rl_4", "depth": 8, "xy": [101.0, 0.0]}]
    assert R.pick(8, [110.0, 0.0], rel, 300.0)[0]["q"] == "rst_rl_4" and R.pick(8, [110.0, 0.0], rel, 300.0)[1] == "same_depth"
    assert R.pick(8, [110.0, 0.0], rel, 300.0, ported={"rst_rl_4"})[0]["q"] == "rst_rl_2"       # a ported relay is never picked
    r, c = R.pick(9, [12.0, 10.0], rel, 300.0)                                                  # no relay of that depth: nearest place
    assert (r["q"], c) == ("rst_rl_1", "resited")
    r, c = R.pick(7, [880.0, 0.0], rel, 300.0)                                                  # same depth exists but 880 um away
    assert (r["q"], c) == ("rst_rl_3", "resited")
    assert R.pick(8, [0.0, 0.0], [], 300.0) == (None, "unresolved")


def test_reset_resite_rewrites_references_through_the_map(monkeypatch):
    import die_frame_reset as R
    import reset_anchor as RA
    import reset_tree as RT
    old = {"partition_types": {"t": {"clock": {"landing_local_resets": [{"raw": "rst_rl_5"}], "landing_contract": {"collector_egress_um": [{"node": "rst_rl_5"}]},
                                               "reset_tree_anchor": {"tol_um": 300.0, "relays": {"rst_rl_5": {"depth": 3, "xy": [100.0, 50.0]}}}}}}}
    new = copy.deepcopy(old)
    tree = {"relays": [{"q": "rst_rl_9", "depth": 3, "xy": [100.0, 550.0]}, {"q": "rst_rl_5", "depth": 3, "xy": [100.0, 2000.0]}]}
    monkeypatch.setattr(S, "Plan", lambda raw, path=None: None)
    monkeypatch.setattr(RT, "wavefront", lambda P: True)
    monkeypatch.setattr(RT, "for_type", lambda P, tn: tree)
    monkeypatch.setattr(RA, "ported", lambda tr: set())
    monkeypatch.setattr(RA, "record", lambda t, tr, root, tol: {"tol_um": tol, "relays": {n: 1 for n in sorted({c[k] for c, k in RA.refs(t)})}})
    rep = R.resite(old, new, {"t": lambda q: [q[0], q[1] + 500.0]}, None, None)
    ck = new["partition_types"]["t"]["clock"]
    assert ck["landing_local_resets"][0]["raw"] == "rst_rl_9" and ck["landing_contract"]["collector_egress_um"][0]["node"] == "rst_rl_9"
    assert list(ck["reset_tree_anchor"]["relays"]) == ["rst_rl_9"] and rep["classes"] == {"same_depth": 1} and not rep["errors"]


def test_split_multi_gives_a_differently_cut_instance_its_own_type():
    raw = plan()
    # two instances of one type: u1 over the columns (cut by their x steps), u2 over the station (no x step)
    raw["partition_types"]["sta2"] = {"outline_um": [400.0, 100.0], "buses": []}
    raw["partitions"] += [{"name": "u1", "type": "sta2", "origin_um": [0.0, 700.0]}, {"name": "u2", "type": "sta2", "origin_um": [800.0, 700.0]}]
    raw["die"]["outline_um"] = [1200.0, 800.0]
    raw["reset"]["in_sites"]["sta2"] = [350.0, 50.0]
    raw["budgets"] = {"some_types": ["sta2", "row"]}
    with pytest.raises(SystemExit, match="cut differently"):
        D.apply(copy.deepcopy(raw), "^col_", gap=50.0, grid=10.0)
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, split_multi=True)
    T = new["partition_types"]
    assert rep["split_types"] == {"sta2__i1": "sta2"} and T["sta2__i1"]["outline_um"] != T["sta2"]["outline_um"]
    assert {p["name"]: p["type"] for p in new["partitions"]}["u2"] == "sta2__i1"
    assert new["budgets"]["some_types"] == ["sta2", "row", "sta2__i1"] and "sta2__i1" in new["reset"]["in_sites"]
    assert not rep["placement_errors"]


def test_split_copy_taps_are_rederived_from_the_parent_type(monkeypatch):
    # LEAF-REG2 RDA100r: KeyError serdes__t16__i1 in rederive_taps (the copy is not a type of the input plan)
    raw = plan()
    raw["partition_types"]["sta2"] = {"outline_um": [400.0, 100.0], "buses": [], "clock": {"tap_mode": "grid+explicit"}}
    raw["partitions"] += [{"name": "u1", "type": "sta2", "origin_um": [0.0, 700.0]}, {"name": "u2", "type": "sta2", "origin_um": [800.0, 700.0]}]
    raw["die"]["outline_um"] = [1200.0, 800.0]
    seen = []
    monkeypatch.setattr(D.CS, "rederive_taps", lambda old, new, tn, ops, path, mpt_fn=None: seen.append((tn, old["partition_types"][tn] is raw["partition_types"]["sta2"])) or {})
    monkeypatch.setattr(D, "legalize_added_taps", lambda new, tns, path: {})
    D.apply(raw, "^col_", gap=50.0, grid=10.0, split_multi=True, plan_path="x.json")
    assert ("sta2__i1", True) in seen


def test_physical_parts_of_a_content_move_as_one_body_and_the_pg_domain_follows():
    """WIDEN-BIND 12-06 (RDA100 serdes__t13: KITFIT-OVERLAP u_chn / u_ptx, pg domain 'phy_macro_um differs from actual bound PHY body'):
    contents[].physical_parts stayed behind; they are one rigid body and die.pg.domains[].phy_macro_um is their die-frame union"""
    raw = plan()
    sta = raw["partition_types"]["sta"]
    sta["contents"] = [{"inst": "u_phy", "module": "ot_pdie_serdes", "physical_parts": [
        {"physical_inst": "u_tx", "origin_um": [50.0, 200.0], "outline_um": [300.0, 40.0], "orient": "MX"},
        {"physical_inst": "u_rx", "origin_um": [50.0, 150.0], "outline_um": [300.0, 40.0], "orient": "MX"}]}]
    raw["die"]["pg"] = {"domains": [{"name": "phy_s", "rect_um": [800.0, 100.0, 1200.0, 400.0], "phy_macro_um": [850.0, 250.0, 1150.0, 340.0],
                                     "phy_macro_binding": {"part": "s", "inst": "u_phy", "module": "ot_pdie_serdes", "physical_parts": ["u_tx", "u_rx"]}}]}
    new, rep = D.apply(copy.deepcopy(raw), "^col_", gap=100.0, grid=10.0)
    q0, q1 = new["partition_types"]["sta"]["contents"][0]["physical_parts"]
    d0 = [q0["origin_um"][i] - 200.0 * i - 50.0 * (1 - i) for i in (0, 1)]
    d1 = [q1["origin_um"][i] - 150.0 * i - 50.0 * (1 - i) for i in (0, 1)]
    assert d0 == d1                                                    # one body: the 10 um between tx and rx is kept
    assert new["partition_types"]["sta"]["outline_um"][1] > 300.0 and d0[1] > 0     # the passive type was cut in y and the body moved
    p = next(x for x in new["partitions"] if x["name"] == "s")
    lo = [p["origin_um"][0] + q1["origin_um"][0], p["origin_um"][1] + q1["origin_um"][1]]
    dom = new["die"]["pg"]["domains"][0]
    assert dom["phy_macro_um"] == [round(lo[0], 6), round(lo[1], 6), round(lo[0] + 300.0, 6), round(lo[1] + 90.0, 6)]
    assert rep["phy_macro_rederived"] == ["phy_s"]
    r = dom["rect_um"]
    assert r[0] <= dom["phy_macro_um"][0] and r[1] <= dom["phy_macro_um"][1] and r[2] >= dom["phy_macro_um"][2] and r[3] >= dom["phy_macro_um"][3]


# ---- KV-AREA 12-08: coordinate rows the walker used to leave behind -----------------------------------------------------------
import pytest as _pytest
from collections import defaultdict as _dd

import die_frame_stretch as _DF

_PT = lambda q: [q[0] + 1000.0 if q[0] >= 500.0 else q[0], q[1]] + list(q[2:])
_RECT = lambda r: _PT(r[:2]) + _PT(r[2:])


@_pytest.mark.parametrize("key", ["export_relay_xy_um", "status_pins_xy_um", "reset_sites_um", "start_sites_um", "leaf_um",
                                  "collector_root_xy", "root", "start_in", "outs", "reach_fix_sinks"])
def test_walker_moves_point_key(key):
    row = {"clock": {key: [[600.0, 10.0, 1.0], [20.0, 30.0, 1.0]]}}
    unknown = _dd(int)
    _DF.walk(row, _PT, _RECT, unknown)
    assert row["clock"][key] == [[1600.0, 10.0, 1.0], [20.0, 30.0, 1.0]] and not unknown


@_pytest.mark.parametrize("key", ["stack_um", "die_islands_um", "freg_rect_um"])
def test_walker_site_rect_moves_and_keeps_size(key):
    row = {"clock": {key: [[600.0, 0.0, 602.0, 1.0], [499.0, 0.0, 501.0, 1.0]]}}
    _DF.walk(row, _PT, _RECT, _dd(int))
    assert row["clock"][key] == [[1600.0, 0.0, 1602.0, 1.0], [499.0, 0.0, 501.0, 1.0]]     # the straddler is not widened


def test_walker_keepout_is_a_band_and_strings_pass():
    row = {"pad_ram": {"keepout_um": [[400.0, 0.0, 600.0, 5.0]]}, "x": {"root": "hub_C"}}
    _DF.walk(row, _PT, _RECT, _dd(int))
    assert row["pad_ram"]["keepout_um"] == [[400.0, 0.0, 1600.0, 5.0]] and row["x"]["root"] == "hub_C"


def test_walker_still_reports_unknown_numeric_rows():
    unknown = _dd(int)
    _DF.walk({"clock": {"mystery_xy": [600.5, 1.5]}}, _PT, _RECT, unknown)
    assert dict(unknown) == {".clock.mystery_xy": 1}


def test_split_copy_names_its_parent_so_the_bind_gives_it_the_parents_plan_cells():
    import bind_plancells as BP
    raw = plan()
    raw["partition_types"]["sta2"] = {"outline_um": [400.0, 100.0], "buses": []}
    raw["partitions"] += [{"name": "u1", "type": "sta2", "origin_um": [0.0, 700.0]}, {"name": "u2", "type": "sta2", "origin_um": [800.0, 700.0]}]
    raw["die"]["outline_um"] = [1200.0, 800.0]
    raw["reset"]["in_sites"]["sta2"] = [350.0, 50.0]
    new, rep = D.apply(raw, "^col_", gap=50.0, grid=10.0, split_multi=True)
    T = new["partition_types"]
    assert T["sta2__i1"]["param_base_type"] == "sta2" and "param_base_type" not in T["sta2"]
    rows = BP.plan_cell_types({"sta2": {"cells": ["u_x"]}}, T)
    assert rows["sta2__i1"] == rows["sta2"] == {"cells": ["u_x"]}


def test_split_copy_that_already_names_an_ancestor_keeps_it():
    raw = plan()
    raw["partition_types"]["sta2"] = {"outline_um": [400.0, 100.0], "buses": [], "landing_base_type": "sta_base"}
    raw["partitions"] += [{"name": "u1", "type": "sta2", "origin_um": [0.0, 700.0]}, {"name": "u2", "type": "sta2", "origin_um": [800.0, 700.0]}]
    raw["die"]["outline_um"] = [1200.0, 800.0]
    raw["reset"]["in_sites"]["sta2"] = [350.0, 50.0]
    new, _ = D.apply(raw, "^col_", gap=50.0, grid=10.0, split_multi=True)
    assert new["partition_types"]["sta2__i1"].get("landing_base_type") == "sta_base" and "param_base_type" not in new["partition_types"]["sta2__i1"]


def test_no_split_plan_is_unchanged_by_the_base_key():
    import json
    a, _ = D.apply(plan(), "^col_", gap=50.0, grid=10.0)
    assert not any("param_base_type" in t for t in a["partition_types"].values())
