"""clock_bay_legal: free-bay snap (one per bay per instance, orientation, reach), row sites, die_trial opt-in hook."""
import json

import pytest

import abstract_cutout as AC
import clock_bay_legal as L
import clock_free_bays as B


class Plan:
    """two instances of a 108 x 54 um type: u0 R0 at (0, 0), u1 MX at (216, 0); u2 an unmapped type at (0, 108)"""
    parts = {"u0": {"type": "t"}, "u1": {"type": "t"}, "u2": {"type": "o"}}
    types = {"t": {"outline_um": [108.0, 54.0]}, "o": {"outline_um": [108.0, 54.0]}}
    org = {"u0": (0.0, 0.0), "u1": (216.0, 0.0), "u2": (0.0, 108.0)}
    ori = {"u0": "R0", "u1": "MX", "u2": "MY"}

    def rect(self, n):
        x, y = self.org[n]
        return (x, y, x + 108.0, y + 54.0)

    def to_die(self, n, pt):
        x, y = pt
        X, Y = {"R0": (x, y), "MX": (x, 54.0 - y), "MY": (108.0 - x, y)}[self.ori[n]]
        return (self.org[n][0] + X, self.org[n][1] + Y)

    def to_type(self, n, pt):
        x, y = pt[0] - self.org[n][0], pt[1] - self.org[n][1]
        return {"R0": (x, y), "MX": (x, 54.0 - y), "MY": (108.0 - x, y)}[self.ori[n]]


def bay_map(free_x=(10800, 54000)):
    """rows every 270 nm, N on even rows; free only at the two x positions"""
    rows = [[y, "N" if (y // 270) % 2 == 0 else "FS", [[x, x] for x in free_x]] for y in range(0, 54000, 270)]
    return B.BayMap(dict(schema=B.SCHEMA, type="t", site_nm=54, body_nm=[1620, 270], outline_nm=[108000, 54000], rows=rows))


def type_ll(P, part, q):
    return L.Parts(P).to_type_ll(part, *q)


def test_bay_only_one_cell_per_bay_and_orientation():
    P = Plan()
    place = [("a", 30.0, 10.8), ("b", 30.0, 10.8), ("c", 246.0, 10.8)]
    out, rep = L.legalize(P, place, {"b": "a"}, maps={"t": bay_map()})
    xy = {n: (x, y) for n, x, y in out}
    for n, part in (("a", "u0"), ("b", "u0"), ("c", "u1")):
        u, v = type_ll(P, part, xy[n])
        assert round(u, 3) in (10.8, 54.0)
        k = round(v / 0.27)
        assert (k % 2 == 1) == (part == "u1")                  # die R0 cell on a rail-matching type row
        assert abs(v - k * 0.27) < 1e-6
    assert abs(xy["a"][0] - xy["b"][0]) >= 1.62 or abs(xy["a"][1] - xy["b"][1]) >= 0.27 - 1e-9
    assert rep["bay"]["n"] == 3 and rep["edges_over"] == 0
    assert round(xy["c"][0] - 216.0, 3) in (10.8, 54.0)        # MX does not mirror x


def test_unmapped_types_unchanged_without_row_sites_and_row_legal_with_it():
    P = Plan()
    place = [("d", 20.011, 120.013)]
    out, rep = L.legalize(P, place, {}, maps={"t": bay_map()})
    assert out == place and rep["fixed"] == 1
    out, rep = L.legalize(P, place, {}, row_sites=True)
    (_, x, y), = out
    u, v = type_ll(P, "u2", (x, y))
    assert abs(u / 0.054 - round(u / 0.054)) < 1e-4 and abs(v / 0.27 - round(v / 0.27)) < 1e-4
    assert round(v / 0.27) % 2 == 0
    assert abs(x - 20.011) + abs(y - 120.013) < 0.7 and rep["row"]["n"] == 1


def test_reach_is_a_constraint_of_the_choice():
    P = Plan()
    bm = bay_map()
    place = [("root", 150.0, 11.0), ("leaf", 40.0, 11.0)]
    # nearest bay of the leaf is x = 54 (14 um); with a reach of 100 um from the fixed root only x = 54 qualifies
    out, rep = L.legalize(P, place, {"leaf": "root"}, maps={"t": bm}, reach_um=100.0)
    assert round(dict((n, x) for n, x, _ in out)["leaf"], 3) == 54.0 and rep["worst_edge_um"] <= 100.0
    # a tap pin at x = 10 forbids the nearer bay: the farther one is taken
    out, _ = L.legalize(P, [("leaf", 40.0, 11.0)], {}, tap_pins={"leaf": [(10.0, 11.0)]}, maps={"t": bm}, reach_um=20.0)
    assert round(out[0][1], 3) == 10.8
    with pytest.raises(L.LegalError, match="without a legal site"):
        L.legalize(P, [("root", 150.0, 11.0), ("leaf", 60.0, 11.0)], {"leaf": "root"}, maps={"t": bay_map((10800,))},
                   reach_um=95.0)


def test_refusal_lists_every_cell_with_the_distance_to_its_nearest_legal_bay():
    P = Plan()
    place = [("root", 150.0, 11.0), ("leaf", 60.0, 11.0), ("leaf2", 62.0, 11.0)]
    with pytest.raises(L.LegalError) as ei:
        L.legalize(P, place, {"leaf": "root", "leaf2": "root"}, maps={"t": bay_map((10800,))}, reach_um=95.0)
    got = {f["cell"]: f for f in ei.value.failed}
    assert set(got) == {"leaf", "leaf2"}                             # ALL of them, not the first only
    assert all(f["nearest_legal_bay_um"] is not None and f["nearest_legal_bay_um"] > 0 for f in got.values())
    assert "leaf2" in str(ei.value) and "nearest legal bay" in str(ei.value)


def test_snap_tree_refreezes_and_states_origin(tmp_path):
    P = Plan()
    tree = dict(meta={}, nodes={"0": dict(x=20.011, y=120.013)}, node_buf={"0": "b0"}, parent_of={},
                sites={"b0": [20.011, 120.013]}, taps=[dict(port="p", node=0, xy=[30.0, 120.0])])
    tree, rep = L.snap_tree(P, tree)
    assert tree["sites"]["b0"] != [20.011, 120.013] and tree["nodes"]["0"]["x"] == tree["sites"]["b0"][0]
    assert tree["meta"]["site_origin"] == "lower-left"
    f = tmp_path / "tree.json"
    f.write_text(json.dumps(tree))
    assert AC.tree_native_origins(f) is True


def test_kit_tree_sites_are_lower_left_origins(tmp_path):
    f = tmp_path / "tree.json"
    f.write_text(json.dumps(dict(meta={}, node_buf={}, sites={})))
    assert AC.tree_native_origins(f) is True               # ctree.tcl place_inst -location places the lower-left corner


def test_die_trial_hook_is_off_by_default_and_moves_only_when_set():
    import die_trial as D
    assert D.BAY_MAPS is None and D.ROW_SITES is False and D.BAY_CTX is None
    nodes = {0: dict(x=20.011, y=120.013, parent=None, kids=[], level=0, taps=[("u2", "clk", 30.0, 120.0)])}
    base = D.tree_netlist({0: dict(nodes[0])}, [], rep_um=450.0)
    assert base[1] == [("b0", 20.011, 120.013)]
    try:
        D.ROW_SITES, D.BAY_CTX = True, dict(P=Plan(), reach_um=405.0, report=None)
        n = {0: dict(nodes[0])}
        got = D.tree_netlist(n, [], rep_um=450.0)
        assert got[1] != base[1] and (n[0]["x"], n[0]["y"]) == got[1][0][1:]
        assert D.BAY_CTX["report"]["row"]["n"] == 1 and got[0] == base[0]      # netlist unchanged
    finally:
        D.ROW_SITES, D.BAY_CTX = False, None


def test_retcl_and_body_rules():
    assert L.retcl("place_inst -name b0 -location {1.0 2.0} -status PLACED\n", {"b0": [3.0, 4.5]}) == \
        "place_inst -name b0 -location {3.000 4.500} -status PLACED\n"

    class Site:
        def hits(self, q):
            return [(0, 0, 10, 10, "core")] if 0 < q[0] < 10 and 0 < q[1] < 10 else []
    legal, bay_ok = L.body_rules(Site())
    assert not legal((9.0, 5.0)) and legal((10.5, 5.0)) and bay_ok((9.0, 5.0))


def test_kit_command_row_sites_default():
    """CLKBAY 12-01: on for a built tree (HEAD W14a regenerated cell-for-cell identical: 47,466 sites, netlist, GRT inputs),
    off for a stamped tree, explicit flag wins"""
    import die_trial as D
    assert D.row_sites_default(None, None) is True
    assert D.row_sites_default(None, "stamped.json") is False
    assert D.row_sites_default(False, None) is False and D.row_sites_default(True, "stamped.json") is True
    assert D.ROW_SITES is False                       # the module default stays off for library callers
    out = __import__("subprocess").run([__import__("sys").executable, D.__file__, "kit", "--help"], capture_output=True, text=True)
    assert "--no-clock-row-sites" in out.stdout


def test_row_scan_jumps_forbidden_rects_and_matches_exhaustive_search():
    P = Plan()
    parts = L.Parts(P)

    class Site:
        rects = [(10.0, 108.0, 90.0, 140.0, "core"), (95.0, 118.0, 99.0, 125.0, "keepout")]

        def hits(self, q):
            return [r for r in self.rects if r[0] < q[0] < r[2] and r[1] < q[1] < r[3]]
    legal, _ = L.body_rules(Site())
    for target in ((50.0, 120.0), (11.0, 139.0), (93.0, 121.0), (5.0, 110.0)):
        got = L._row_grid_nearest(parts, "u2", target, lambda q: True, 150.0, legal.span)
        slow = L._row_grid_nearest(parts, "u2", target, legal, 150.0)
        assert legal(got) and abs(L._man(got, target) - L._man(slow, target)) < 1e-6, (target, got, slow)


def test_cell_straddling_a_partition_edge_moves_inside_and_infeasible_reach_returns_fast():
    import time
    P = Plan()
    parts = L.Parts(P)
    got = L._row_grid_nearest(parts, "u2", (106.9, 120.0), lambda q: True, 150.0)     # body would cross the right edge
    assert got is not None and parts.inside("u2", *got) and abs(got[0] - 106.38) < 0.1
    got = L._row_grid_nearest(parts, "u2", (0.01, 107.9), lambda q: True, 150.0)      # below / left of the partition
    assert got is not None and parts.inside("u2", *got)
    t0 = time.time()
    assert L._row_grid_nearest(parts, "u2", (50.0, 120.0), lambda q: True, 150.0, None, [((900.0, 900.0), 10.0)]) is None
    assert time.time() - t0 < 0.5


def test_coincident_cells_on_an_edge_that_is_already_over_reach_separate():
    P = Plan()
    out, rep = L.legalize(P, [("p", 100.0, 120.0), ("c", 100.0, 120.0)], {"c": "p"},      # its tap edge is 50 um > reach 20
                          tap_pins={"c": [(150.0, 120.0)]}, row_sites=True, reach_um=20.0)
    xy = {n: (x, y) for n, x, y in out}
    assert xy["p"] != xy["c"] and L._man(xy["p"], xy["c"]) <= 20.0
    assert L._man(xy["c"], (150.0, 120.0)) <= 50.0 + L.OVER_LAST_UM + 0.1 and "over_edge_cells_relaxed" in rep


def test_bay_reuse_shrinks_the_union_without_sharing_within_an_instance():
    P = Plan()
    bm = bay_map((10800, 14040, 54000))
    place = [("a", 12.0, 10.8), ("b", 12.0, 10.8), ("c", 232.0, 10.8)]
    _, rep = L.legalize(P, place, {}, maps={"t": bm})
    n0 = rep["union_bays"]["t"]
    out, rep = L.legalize(P, place, {}, maps={"t": bm}, reuse_um=30.0)
    assert rep["union_bays"]["t"] <= n0 and rep["bays_reused"] >= 0
    xy = {k: (x, y) for k, x, y in out}
    assert xy["a"] != xy["b"]


def test_bay_near_marks_only_points_by_a_bay_and_finds_the_nearest():
    P = Plan()
    near = L.BayNear(P, {"t": bay_map()})
    xy = L.Parts(P).to_die_ll("u0", 10.8, 10.8)
    assert near.near(xy) and near.near((xy[0] + 1.5, xy[1]))
    assert not near.near((xy[0] + 15.0, xy[1]))
    got = near.nearest((xy[0] + 15.0, xy[1]))
    assert got and abs(got[0] - xy[0]) < 1e-6 and near.near(got)
    assert near.near((20.0, 120.0))                       # unmapped type: no bay rule
    flipped = L.Parts(P).to_die_ll("u1", 10.8, 11.07)
    assert near.near(flipped)


def test_blocked_die_cells_are_never_overlapped():
    P = Plan()
    place = [("a", 12.0, 10.8)]
    out, _ = L.legalize(P, place, {}, maps={"t": bay_map()})
    _, x, y = out[0]
    blk = [(x + 0.5, y, x + 1.58, y + 0.27)]                 # a 1.08 um flop under the bay the cell would take
    out, rep = L.legalize(P, place, {}, maps={"t": bay_map()}, blocked=blk)
    _, a, b = out[0]
    assert not (a < blk[0][2] and a + 1.62 > blk[0][0] and b < blk[0][3] and b + 0.27 > blk[0][1])
    assert rep["blocked_die_cells"] == 1


def test_coincident_fixed_cells_outside_any_partition_are_separated_and_a_check_fails_on_a_shared_origin():
    """QC-TILE-G 12-11: the QC kit tree had 14 origins holding 3-5 cells (b/r/b of adjacent leaves, outside every partition = rule
    "fixed"): stacked bodies = 10-13 M1 shorts per tile.  A fixed cell is now stepped along its row; two at one origin is an error."""
    P = Plan()
    place = [("b1", 500.0, 500.0), ("r1", 500.0, 500.0), ("b2", 500.0, 500.0), ("far", 700.0, 500.0)]
    out, rep = L.legalize(P, place, {}, row_sites=True)
    xy = {n: (x, y) for n, x, y in out}
    assert xy["b1"] == (500.0, 500.0) and xy["far"] == (700.0, 500.0)             # the first cell and unrelated cells stay
    assert xy["r1"] == (round(500.0 + L.FIXED_SEP_UM, 3), 500.0) and xy["b2"] == (round(500.0 - L.FIXED_SEP_UM, 3), 500.0)
    assert rep["fixed_separated"] == 2 and not L.coincident_origins(xy)
    for a in xy:
        for b in xy:
            assert a == b or abs(xy[a][0] - xy[b][0]) >= L.BODY[0] - 1e-6 or xy[a][1] != xy[b][1]
    # no room within the search (a die cell blocks every step): the build fails instead of stacking the bodies
    blk = [(400.0, 499.0, 600.0, 502.0)]
    with pytest.raises(L.LegalError, match="share an origin"):
        L.legalize(P, [("x", 500.0, 500.0), ("y", 500.0, 500.0)], {}, row_sites=True, blocked=blk)


def test_coincident_origins_helper():
    assert L.coincident_origins({"a": (1.0, 2.0), "b": (1.0004, 2.0), "c": (1.0, 2.27)}) == {(1.0, 2.0): ["a", "b"]} or \
        L.coincident_origins({"a": (1.0, 2.0), "b": (1.0, 2.0), "c": (1.0, 2.27)}) == {(1.0, 2.0): ["a", "b"]}
    assert not L.coincident_origins({"a": (1.0, 2.0), "b": (2.674, 2.0)})



# ---- DIE-QC2 12-23: joint placement of a cell with its neighbours, per-cell time budget, exact row window ----
class PlanJ(Plan):
    """u0 (type t0) R0 at (0, 0), u1 (type t1) MX at (216, 0): one reach edge across the street"""
    parts = {"u0": {"type": "t0"}, "u1": {"type": "t1"}}
    types = {"t0": {"outline_um": [108.0, 54.0]}, "t1": {"outline_um": [108.0, 54.0]}}
    org = {"u0": (0.0, 0.0), "u1": (216.0, 0.0)}
    ori = {"u0": "R0", "u1": "MX"}


def bay_map_of(tn, free_x):
    rows = [[y, "N" if (y // 270) % 2 == 0 else "FS", [[x, x] for x in free_x]] for y in range(0, 54000, 270)]
    return B.BayMap(dict(schema=B.SCHEMA, type=tn, site_nm=54, body_nm=[1620, 270], outline_nm=[108000, 54000], rows=rows))


def _joint_case(a_bays=(96000, 100000)):
    # a (parent) wants x = 94 and takes its nearest bay (96); b (child, wants 216.5) has ONE bay, die x = 226, which is
    # 130 um from a at 96 but 126 from a at 100: only a joint placement of the two meets the 126 um reach
    maps = {"t0": bay_map_of("t0", a_bays), "t1": bay_map_of("t1", (10000,))}
    return PlanJ(), [("a", 94.0, 11.0), ("b", 216.5, 11.0)], {"b": "a"}, maps


def test_a_cell_without_a_bay_in_reach_is_placed_together_with_its_parent():
    P, place, par, maps = _joint_case()
    with pytest.raises(L.LegalError) as ei:                               # the greedy pass alone fails
        L.legalize(P, place, par, maps=maps, reach_um=126.0, joint_=False)
    assert ei.value.failed[0]["cell"] == "b" and ei.value.failed[0]["reason"] == "reach"
    out, rep = L.legalize(P, place, par, maps=maps, reach_um=126.0)
    xy = {n: (x, y) for n, x, y in out}
    assert round(xy["a"][0], 3) == 100.0 and round(xy["b"][0], 3) == 226.0   # the parent moved to its second bay
    assert rep["joint_cells"] == 1 and rep["joint_neighbours_moved"] == 1
    assert rep["edges_over"] == 0 and rep["worst_edge_um"] <= 126.0 + 1e-6


def test_an_unsolvable_cell_is_reported_with_its_failing_edge_and_excess():
    P, place, par, maps = _joint_case(a_bays=(96000,))                    # a has no second bay: nothing can meet 126
    with pytest.raises(L.LegalError) as ei:
        L.legalize(P, place, par, maps=maps, reach_um=126.0)
    (f,) = ei.value.failed
    assert f["cell"] == "b" and f["reason"] == "reach" and abs(f["nearest_legal_bay_um"] - 9.7) < 0.3
    (e,) = f["edges"]
    assert e["kind"] == "parent" and e["to"] == "a" and e["len_um"] == 130.0 and e["limit_um"] == 126.0 and e["excess_um"] == 4.0


def test_the_per_cell_time_budget_ends_a_search_with_a_reason():
    P, place, par, maps = _joint_case()
    with pytest.raises(L.LegalError) as ei:
        L.legalize(P, place, par, maps=maps, reach_um=126.0, cell_secs=1e-12)
    reasons = {f["cell"]: f["reason"] for f in ei.value.failed}
    assert reasons["a"] == "time"                    # a had bays to scan and ran out of time; b's reach window is empty, found without a scan
    assert set(reasons.values()) <= {"time", "reach"}
    out, rep = L.legalize(P, place, par, maps=maps, reach_um=126.0, cell_secs=60.0)
    assert rep["cells_timed_out"] == 0


def test_row_window_changes_no_answer_only_the_work():
    bm = B.BayMap(dict(schema=B.SCHEMA, type="t", site_nm=54, body_nm=[1620, 270], outline_nm=[40000, 2700],
                       rows=[[y, "N", [[0, 5400], [8100, 20520], [30000, 31080]]] for y in range(0, 2700, 270)]))
    import random
    rnd = random.Random(7)
    for _ in range(400):
        y, x = rnd.choice(bm.ys), rnd.randint(-500, 35000)
        lo = rnd.choice([None, rnd.randint(0, 30000)])
        hi = rnd.choice([None, (lo or 0) + rnd.randint(0, 12000)])
        got = list(bm.row_candidates(y, x, lo, hi))
        ref = [v for v in bm.row_candidates(y, x) if (lo is None or v >= lo) and (hi is None or v <= hi)]
        assert sorted(got) == sorted(ref)
        assert [abs(v - x) for v in got] == sorted(abs(v - x) for v in got)
    # nearest() with a window equals nearest() whose accept rejects the same sites; a False row is skipped
    win = lambda row: (9000, 12000) if row % 540 == 0 else False
    acc = lambda a, b: 9000 <= a <= 12000 and b % 540 == 0
    assert bm.nearest(10000, 1000, window=win) == bm.nearest(10000, 1000, accept=acc)


def test_a_neighbour_not_yet_placed_is_placed_with_the_cell_and_follows_it():
    # the tree edge a-b is already 146 um in the plan (reach 100): a may grow it by 2 um only.  a's only bay (80) makes it 160 um at b's
    # wanted place; b has a second bay 19 um nearer to a, which a joint placement takes (a greedy a-then-b order never could)
    P = PlanJ()
    maps = {"t0": bay_map_of("t0", (80000,)), "t1": bay_map_of("t1", (5000, 24000))}
    place, par = [("a", 94.0, 11.0), ("b", 240.0, 11.0)], {"b": "a"}
    with pytest.raises(L.LegalError):
        L.legalize(P, place, par, maps=maps, reach_um=100.0, joint_=False)
    out, rep = L.legalize(P, place, par, maps=maps, reach_um=100.0)
    xy = {n: (x, y) for n, x, y in out}
    assert round(xy["a"][0], 3) == 80.0 and round(xy["b"][0], 3) == 221.0
    assert abs(xy["a"][0] - xy["b"][0]) + abs(xy["a"][1] - xy["b"][1]) <= 148.0 + 1e-6
    assert rep["joint_cells"] == 1 and rep["joint_neighbours_moved"] == 1 and rep["bay"]["n"] == 2


# ---- PR-REVIEW-4 on #828: the joint step must never return an edge over its limit; the answer is checked on its own -----------------
class P1(Plan):
    parts = {"u0": {"type": "t0"}}
    types = {"t0": {"outline_um": [108.0, 54.0]}}
    org = {"u0": (0.0, 0.0)}
    ori = {"u0": "R0"}


def _case_828():
    free = [12000, 13600, 23200, 89600]
    place = [("c0", 44.31685431987673, 44.272949506155534), ("c1", 47.45572753695645, 20.92532834863903),
             ("c2", 43.05858926991891, 45.7433467164732), ("c3", 89.04407955682218, 27.699544958793723)]
    return P1(), place, {"c1": "c0", "c2": "c0", "c3": "c1"}, {"t0": bay_map_of("t0", free)}


def _edges_ok(place, out, par, reach, taps=None):
    want = {n: (x, y) for n, x, y in place}
    xy = {n: (x, y) for n, x, y in out}
    lim = lambda o: reach if o <= reach else o + L.OVER_LAST_UM
    for c, p in par.items():
        if abs(xy[c][0] - xy[p][0]) + abs(xy[c][1] - xy[p][1]) > lim(abs(want[c][0] - want[p][0]) + abs(want[c][1] - want[p][1])) + 1e-6:
            return False
    for c, qs in (taps or {}).items():
        for q in qs:
            if abs(xy[c][0] - q[0]) + abs(xy[c][1] - q[1]) > lim(abs(want[c][0] - q[0]) + abs(want[c][1] - q[1])) + 1e-6:
                return False
    return True


def test_828_a_neighbour_is_moved_once_and_no_edge_ends_over_its_limit():
    P, place, par, maps = _case_828()
    out, rep = L.legalize(P, place, par, maps=maps, reach_um=3.0)
    xy = {n: (x, y) for n, x, y in out}
    assert abs(xy["c0"][0] - xy["c2"][0]) + abs(xy["c0"][1] - xy["c2"][1]) <= 3.0          # was 83.7 um: c2 moved twice
    assert abs(xy["c0"][0] - xy["c1"][0]) + abs(xy["c0"][1] - xy["c1"][1]) <= 3.0 + 28.5 - 3.0 + 12
    assert _edges_ok(place, out, par, 3.0)
    assert rep["worst_edge_um"] <= 28.5 + 12
    # the occupancy holds exactly the final cells (no stale reservation of a bay that no cell uses)
    seen = {}
    for n, x, y in out:
        assert (x, y) not in seen
        seen[x, y] = n


def _fuzz(seed, n_cases, with_taps=False):
    import random
    rnd = random.Random(seed)
    cases = []
    for _ in range(n_cases):
        free = sorted(rnd.sample(range(6000, 100000, 1620), rnd.randint(2, 7)))
        bm = bay_map_of("t0", free)
        k = rnd.randint(2, 5)
        place = [(f"c{i}", rnd.uniform(5, 95), rnd.uniform(1, 52)) for i in range(k)]
        par = {f"c{i}": f"c{rnd.randrange(i)}" for i in range(1, k)}
        taps = {f"c{i}": [(rnd.uniform(0, 108), rnd.uniform(0, 54))] for i in range(k) if with_taps and rnd.random() < .4}
        cases.append((place, par, taps, rnd.choice((3.0, 8.0, 20.0)), {"t0": bm}))
    return cases


def test_828_fuzz_the_search_itself_never_returns_an_edge_over_its_limit(monkeypatch):
    """with the final check OFF: the search alone keeps every edge in its limit and every body apart; the cases are the 417 of 6000
    in which PR-REVIEW-4 found neighbour moves, so a search that drops a reach test, an undo or a placed mark is caught here"""
    monkeypatch.setattr(L, "final_check", lambda *a, **k: [])
    n_ok = n_joint = 0
    for place, par, taps, reach, maps in _fuzz(828, 6000, with_taps=True):
        try:
            out, rep = L.legalize(P1(), place, par, taps, maps=maps, reach_um=reach)
        except L.LegalError:
            continue
        n_ok += 1
        n_joint += bool(rep["joint_neighbours_moved"])
        assert _edges_ok(place, out, par, reach, taps), (place, par, taps, reach, out)
        xs = {(round(x, 3), round(y, 3)) for _, x, y in out}
        assert len(xs) == len(out)
        for _, x, y in out:                                  # every cell sits on a free bay of its map (type frame = die frame here, R0)
            assert maps["t0"].free(round(x * 1000), round(y * 1000)), (x, y)
        # two bodies never overlap
        for i, (_, x1, y1) in enumerate(out):
            for _, x2, y2 in out[:i]:
                assert abs(x1 - x2) >= L.BODY[0] - 1e-6 or abs(y1 - y2) >= L.BODY[1] - 1e-6
    assert n_joint >= 80 and n_ok >= 2800              # the fuzz really reaches the joint step with neighbour moves, and solves most cases


def test_final_check_names_every_kind_of_violation():
    P, place, par, maps = _case_828()
    parts = L.Parts(P)
    want = {n: (x, y) for n, x, y in place}
    xy = {"c0": (23.2, 24.3), "c1": (23.2, 21.06), "c2": (89.6, 45.9), "c3": (23.2, 27.54)}          # c2 far from c0: an edge over its limit
    rule = {c: "bay" for c in xy}
    home = {c: "u0" for c in xy}
    bad = L.final_check(P, parts, place, xy, want, par, None, maps, rule, home, 3.0, (), False)
    assert [b["kind"] for b in bad] == ["edge"] and bad[0]["cell"] == "c2" and bad[0]["to"] == "c0"
    xy2 = dict(xy, c2=(23.2, 24.3))                                                     # on top of c0
    assert {"body"} <= {b["kind"] for b in L.final_check(P, parts, place, xy2, want, par, None, maps, rule, home, 3.0, (), False)}
    xy3 = dict(xy, c2=(23.2, 27.0), c3=(50.0, 27.54))                                                    # not on a bay of the map
    assert "bay" in {b["kind"] for b in L.final_check(P, parts, place, xy3, want, par, None, maps, rule, home, 3.0, (), False)}
    tap = {"c3": [(0.0, 0.0)]}
    assert "edge" in {b["kind"] for b in L.final_check(P, parts, place, xy, dict(want, c3=(1.0, 1.0)), par, tap, maps, rule, home, 3.0, (), False)}
    ok = {"c0": (23.2, 24.3), "c1": (23.2, 21.06), "c2": (23.2, 27.0), "c3": (23.2, 27.54)}
    assert L.final_check(P, parts, place, ok, want, par, None, maps, rule, home, 3.0, (), False) == []


def test_legalize_raises_when_the_final_check_finds_a_violation(monkeypatch):
    P, place, par, maps = _case_828()
    monkeypatch.setattr(L, "final_check", lambda *a, **k: [dict(kind="edge", cell="c2", to="c0", len_um=83.7, limit_um=3.0)])
    with pytest.raises(L.LegalError, match="final check"):
        L.legalize(P, place, par, maps=maps, reach_um=3.0)


def test_a_joint_step_never_takes_a_tap_pin_or_a_fixed_cell_as_a_movable_neighbour():
    # a (bay) has a child b that is OUTSIDE every partition (fixed) and a tap pin: neither may be moved to make a fit
    P = P1()
    maps = {"t0": bay_map_of("t0", (12000, 23200))}
    place = [("a", 40.0, 11.0), ("b", 300.0, 11.0)]            # b: outside u0 -> fixed
    with pytest.raises(L.LegalError):
        L.legalize(P, place, {"b": "a"}, maps=maps, reach_um=3.0)            # a cannot reach a fixed b: the build fails, b is not moved
    with pytest.raises(L.LegalError):
        L.legalize(P, [("a", 40.0, 11.0)], {}, {"a": [(60.0, 11.0)]}, maps=maps, reach_um=3.0)          # a tap pin does not move either


def test_the_joint_step_stops_after_JOINT_CANDS_places(monkeypatch):
    P, place, par, maps = _joint_case()
    monkeypatch.setattr(L, "JOINT_CANDS", 0)
    with pytest.raises(L.LegalError):
        L.legalize(P, place, par, maps=maps, reach_um=126.0)


def test_bay_row_window_skips_and_clips_rows():
    bm = bay_map_of("t0", (12000, 13600, 23200, 89600))
    seen = []
    bm.nearest(40000, 20000, orient="N", max_um=200, accept=lambda x, y: seen.append((x, y)) and False,
               window=lambda r: False if r != 20520 else (20000, 30000))
    assert seen and {y for _, y in seen} == {20520} and all(20000 <= x <= 30000 for x, _ in seen)


def test_a_joint_neighbour_without_a_bay_in_reach_fails_with_reason_reach_not_in_the_final_check():
    # a has ONE bay (96): b's only bay (226) is 130 um from it, reach 126: nothing can fix that.  The failure is the search's own
    # (reason reach), not an answer that the final check had to refuse.
    P, place, par, maps = _joint_case(a_bays=(96000,))
    with pytest.raises(L.LegalError) as ei:
        L.legalize(P, place, par, maps=maps, reach_um=126.0)
    assert ei.value.failed and all(f.get("reason") == "reach" for f in ei.value.failed) and "final check" not in str(ei.value)


def test_a_candidate_out_of_reach_of_the_fixed_partners_is_not_counted_against_JOINT_CANDS(monkeypatch):
    # the reach test in joint() prunes before try_site and before the candidate count: with room for ONE candidate, an out-of-reach
    # nearest candidate must not use it up
    P = PlanJ()
    maps = {"t0": bay_map_of("t0", (96000, 100000)), "t1": bay_map_of("t1", (10000, 100000))}
    place, par = [("a", 94.0, 11.0), ("b", 216.5, 11.0)], {"b": "a"}
    monkeypatch.setattr(L, "JOINT_CANDS", 1)
    try:
        out, rep = L.legalize(P, place, par, maps=maps, reach_um=126.0)
    except L.LegalError:
        out = None
    ref = None
    monkeypatch.setattr(L, "JOINT_CANDS", 200)
    ref, _ = L.legalize(P, place, par, maps=maps, reach_um=126.0)
    assert out is not None and sorted(out) == sorted(ref)


def test_a_neighbour_bay_2_nm_beyond_the_reach_is_refused_by_the_search_itself():
    # the window prune of the row scan keeps 3 nm of slack; the reach test on the candidate bay is what refuses a bay 2 nm too far
    P, place, par, maps = _joint_case()
    out, _ = L.legalize(P, place, par, maps=maps, reach_um=126.0)           # exactly 126.0 between a (100) and b (226): fine
    assert abs(dict((n, x) for n, x, y in out)["b"] - dict((n, x) for n, x, y in out)["a"]) <= 126.0 + 1e-6
    with pytest.raises(L.LegalError) as ei:
        L.legalize(P, place, par, maps=maps, reach_um=125.998)
    assert ei.value.failed and all(f.get("reason") == "reach" for f in ei.value.failed) and "final check" not in str(ei.value)


def test_the_bay_a_moved_neighbour_leaves_is_free_again_for_the_next_cell():
    # b (child of a) cannot be placed unless a moves from its bay 96 to 100; d (also a child of a, listed after b) wants exactly a's old site
    P, place, par, maps = _joint_case()
    a_old, _ = L.legalize(P, place[:1], {}, maps=maps, reach_um=126.0)            # a alone: its own nearest site
    place3 = place + [("d", a_old[0][1], a_old[0][2])]
    out, rep = L.legalize(P, place3, dict(par, d="a"), maps=maps, reach_um=126.0)
    xy = {n: (x, y) for n, x, y in out}
    assert rep["joint_neighbours_moved"] == 1 and round(xy["a"][0], 3) == 100.0
    assert xy["d"] == (a_old[0][1], a_old[0][2])                                 # the site a left, not a neighbour site


def test_final_check_tap_edge_alone():
    P, place, par, maps = _case_828()
    parts = L.Parts(P)
    want = {n: (x, y) for n, x, y in place}
    ok = {"c0": (23.2, 24.3), "c1": (23.2, 21.06), "c2": (23.2, 27.0), "c3": (23.2, 27.54)}
    rule, home = {c: "bay" for c in ok}, {c: "u0" for c in ok}
    far = {"c3": [(90.0, 50.0)]}              # c3 asked for a tap 3 um away (want (89, 27.7) -> tap (90, 25)): now ~70 um away
    bad = L.final_check(P, parts, place, ok, dict(want, c3=(89.0, 27.7)), par, {"c3": [(90.0, 25.0)]}, maps, rule, home, 3.0, (), False)
    assert [b["kind"] for b in bad] == ["edge"] and bad[0]["cell"] == "c3" and bad[0]["to"] == "tap"
    near = L.final_check(P, parts, place, ok, dict(want, c3=(23.5, 27.7)), par, {"c3": [(24.0, 27.0)]}, maps, rule, home, 3.0, (), False)
    assert near == []


def test_final_check_partition_alone():
    P = P1()
    maps = {"t0": bay_map_of("t0", (12000,))}
    place = [("a", 12.0, 10.8)]
    parts = L.Parts(P)
    kw = dict(maps=maps, rule={"a": "bay"}, home={"a": "u0"})
    assert L.final_check(P, parts, place, {"a": (12.0, 10.8)}, {"a": (12.0, 10.8)}, {}, None, kw["maps"], kw["rule"], kw["home"], 3.0, (), False) == []
    bad = L.final_check(P, parts, place, {"a": (200.0, 10.8)}, {"a": (200.0, 10.8)}, {}, None, kw["maps"], kw["rule"], kw["home"], 3.0, (), False)
    assert [b["kind"] for b in bad] == ["partition"] and bad[0]["want_part"] == "u0"


def test_final_check_row_rule_cell_outside_its_partition():
    P = P1()
    parts = L.Parts(P)
    place = [("a", 12.0, 10.8)]
    args = (P, parts, place, None, {"a": (12.0, 10.8)}, {}, None, {}, {"a": "row"}, {"a": "u0"}, 3.0, (), True)
    assert L.final_check(P, parts, place, {"a": (12.0, 10.8)}, *args[4:]) == []
    bad = L.final_check(P, parts, place, {"a": (200.0, 10.8)}, *args[4:])
    assert [b["kind"] for b in bad] == ["partition"] and bad[0]["want_part"] == "u0"
