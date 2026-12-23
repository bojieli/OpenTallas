import json
import math
from pathlib import Path

import pytest

import start_stage_emit as SE
import start_tree_resolve as R
import start_cell_geom as G


@pytest.fixture(autouse=True)
def legacy_cells():
    """these tests pin the flop-only 1.08 um geometry and the bay maps; the real-cell model has its own tests (test_start_cell_geom.py)"""
    old = G.model(); G.set_model("legacy"); yield; G.set_model(old)


def side(sched=5):
    regions = {
        'st:h': dict(parent=None, tree_port=None, edge_fall=False, pad=0),
        'st:ha': dict(parent='st:h', tree_port='x', edge_fall=True, pad=0),
        'p': dict(parent='st:ha', tree_port='y', edge_fall=False, pad=0),
        'q': dict(parent='st:ha', tree_port='z', edge_fall=True, pad=0)}
    # A_p = 3 + 2 = 5, A_q = 3 + 3 = 6; K + 1 + A_dst - A_src == sched_lat
    return dict(count_aligned=dict(regions=regions, ports={'l__0': dict(K=sched - 2, depth=4, sched_lat=sched)},
                                   parts={'pw': dict(region='p', role='relay', src='p', stages=2)}),
                ports=[dict(port='l__0', src='p', dst='q')], collector=dict(boot_budget=dict(part_start_max_cycle=10)))


def test_bound_origins_and_ring_identity():
    A, rep = R.bound_origins(side())
    assert A == {'p': 5, 'q': 6, 'pw': 7} and rep['identity_failures'] == 0
    bad = side()
    bad['count_aligned']['ports']['l__0']['K'] += 1
    assert R.bound_origins(bad)[1]['identity_failures'] == 1


def test_j_boundaries():
    assert R.J(10, 0) == 0 and R.J(-10, 0) == 1 and R.J(0 + 10, 416.5) == 1 and R.J(500, 416.5) == 0
    assert R.bdist(10, 0) == 10 and R.bdist(10, 416.5) == pytest.approx(406.5)


def arrivals(slope=0.05, parts=('p', 'q'), xy=None):
    taps = []
    for i in range(0, 4001, 50):
        t = 100 + slope * i
        taps.append(dict(part='grid', xy_um=[i, 0], late_ps=t, fall_late_ps=t, port=f'g{i}'))
    for n, p in zip(parts, xy):
        t = 100 + slope * p[0]
        taps.append(dict(part=n, xy_um=list(p), late_ps=t, fall_late_ps=t, port=f't_{n}'))
    return R.Arrivals(dict(taps=taps))


def stages():
    def s(i, reg, parent, x, root=False):
        return dict(id=i, region=reg, parent=parent, rect_um=[x, 0, x + 4.32, 0.27], root=root)
    return dict(stages=[s('b0', 'st:h', None, 100, True), s('b1', 'st:ha', 'st:h', 300)],
                die_outputs=[dict(stage='b1', dst_part='p'), dict(stage='b1', dst_part='q')])


def build(pins, exports=None):
    ex = exports or [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)]
    tree = R.Tree(stages(), pins, ex)
    corners = dict(TT=arrivals(xy=[pins['p'], pins['q']]))
    return tree, R.Cycles(corners, {'p': False, 'q': True}, pins)


def test_solve_keeps_relative_origins_and_reach():
    pins = {'p': (2500.0, 0.0), 'q': (900.0, 0.0)}
    tree, cyc = build(pins)
    A = {'p': 5, 'q': 6}
    log = []
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    D, n0, edges = R.solve(tree, lambda: R.Placer(prects), cyc, A, log)
    R.reset_feed(tree, R.Placer(prects))
    ver, n, got = R.verify(tree, cyc, A, D)
    assert ver['origin_errors'] == 0 and got['p'] - got['q'] == A['p'] - A['q']
    assert ver['max_start_hop_um'] <= 405 and ver['part_edges_not_clean'] == 0
    assert len(tree.N) > 2          # relays were needed for the 2.2 mm path
    doc = R.manifest(tree, stages(), D, cyc)
    sv = SE.manifest_sv(doc)
    assert sv.count('ot_dp_landing_origin #(') == len(tree.N) - 1 and 'ot_dp_landing_root #(.SETTLE(88))' in sv
    assert 'assign pst_p = ' in sv and 'assign pst_q = ' in sv
    # a rise-sampled part whose tap arrives with the launch is fed from a falling-edge output flop
    assert 'p' in {q for x in tree.N.values() for q in x.neg}
    assert 'always @(negedge t_st_' in sv
    ns = R.new_sidecar(side(), tree, D)
    ca = ns['count_aligned']
    assert ca['regions']['p']['pad'] == 0 and ca['regions']['p']['edge_fall'] is False
    assert ca['regions']['q']['edge_fall'] is True
    assert set(x for x in ca['regions'] if x.startswith('st:')) == set(tree.N)
    assert ns['collector']['boot_budget']['part_start_max_cycle'] == 10 + D
    # same sites, same arrivals: a keep-sites pass reproduces the tree
    ex = [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)]
    t2 = R.Tree(doc, pins, ex)
    D2, _, _ = R.retime(t2, doc, cyc, A, [])
    assert D2 == D and {x: (v.pad, v.fall, v.neg, v.rect) for x, v in t2.N.items()} == \
        {x: (v.pad, v.fall, v.neg, v.rect) for x, v in tree.N.items()}


def test_measured_stage_tap_wins():
    a = R.Arrivals(dict(taps=[dict(part='g', xy_um=[0, 0], late_ps=10, port='g0'),
                              dict(part=None, measured_port='t_st_b1__clk', port='__st__ha', xy_um=[0, 0], late_ps=99,
                                   fall_late_ps=98)]))
    c = R.Cycles(dict(TT=a), {}, {})
    assert a.add_stage_arr("T t_st_b3__clk 7 6\nF t_st_b3__clk 8 5\nT t_p__clk 1 1\n") == 1
    assert c.arr((0, 0), 't_st_b3__clk') == {'TT': (7.0, 8.0)}
    assert c.arr((0, 0), 't_st_b1__clk') == {'TT': (99.0, 98.0)} and c.arr((0, 0), 't_st_b2__clk') == {'TT': (10.0, 10.0)}


def test_reset_relay_and_emit():
    pins = {'p': (500.0, 0.0), 'q': (450.0, 0.0)}
    tree, cyc = build(pins, exports=[('p', 'rst', (1500.0, 0.0), 7)])
    for n in tree.N.values():
        n.sites = dict(flops=[], bay_type=None)
        n.rect = [n.pos[0], 0, n.pos[0] + 4.32, 0.27]
    rows = R.reset_feed(tree, R.Placer([('grid', 'g', (0, -50, 5000, 50))]))
    assert len(rows) == 2 and all(n.rrel for n in tree.N.values())
    doc = R.manifest(tree, stages(), 0, cyc)
    sv = SE.manifest_sv(doc)
    assert sv.count('ot_dp_rrelay u_rrly_') == sum(len(n.rrel) for n in tree.N.values())


def test_raw_span_over_settle_refused():
    pins = {'p': (500.0, 0.0), 'q': (450.0, 0.0)}
    tree, cyc = build(pins, exports=[('p', 'a', (100.0, 0.0), 0), ('p', 'b', (300.0, 0.0), 90)])
    for n in tree.N.values():
        n.sites = dict(flops=[], bay_type=None)
        n.rect = [n.pos[0], 0, n.pos[0] + 4.32, 0.27]
    R.reset_feed(tree, R.Placer([('grid', 'g', (0, -50, 5000, 50))]))
    with pytest.raises(R.ResolveError, match='raw reset span'):
        R.manifest(tree, stages(), 0, cyc)


def test_bench_parts_drops_stale_virtual_stage_parts():
    Rg = {"st:h": {}, "st:h@a": {}, "pa": {}}
    side = {"st:h": {"region": "st:h"}, "st:old": {"region": "st:old"}, "pa": {"region": "pa"},
            "rl": {"region": "pa", "role": "relay", "src": "pa"}}
    got = R.bench_parts(side, Rg)
    assert "st:old" not in got
    assert got["rl"] == {"region": "pa"} and got["pa"] == {"region": "pa"} and got["st:h@a"] == {"region": "st:h@a"}
    assert all(v["region"] is not None for v in got.values())


# --- opt-in site guards (default off) -------------------------------------------------------------------------------

def test_site_guards_default_off():
    assert R.SITE_REACH_GUARD is False and R.SITE_RELAYS is False


def test_place_allow_rect_refuses_out_of_reach_site_no_bay():
    pl = R.Placer([('grid', 'g', (0, -50, 5000, 50))])
    assert pl.place((100.0, 0.0), 1) is not None
    assert pl.place((100.0, 0.0), 1, allow_rect=lambda r: False) is None


class FakeBayMap:
    """two bays: x = 100 um then x = 120 um (nm); nearest() offers them in that order to accept()"""
    body = (1620, 270)

    def nearest(self, x, y, accept=None, max_um=60):
        for cx in (100000, 120000):
            if accept(cx, 0):
                return (cx, 0)
        return None


def test_place_allow_rect_skips_out_of_reach_bay_and_takes_next():
    pl = R.Placer([('grid', 'T', (0, -50, 5000, 50))], bays={'T': FakeBayMap()},
                  to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    r, flops, ty = pl.place((100.0, 0.0), 1)
    assert round(flops[0][0]) == 100                                        # unguarded: the nearest bay
    pl2 = R.Placer([('grid', 'T', (0, -50, 5000, 50))], bays={'T': FakeBayMap()},
                   to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    r, flops, ty = pl2.place((100.0, 0.0), 1, allow_rect=lambda rect: rect[0] >= 110)
    assert round(flops[0][0]) == 120                                        # guarded: the first bay is out of reach, the next is taken
    pl3 = R.Placer([('grid', 'T', (0, -50, 5000, 50))], bays={'T': FakeBayMap()},
                   to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    assert pl3.place((100.0, 0.0), 1, allow_rect=lambda rect: False) is None


# --- #650 fixture: legalise() and run() with the two opt-in flags ---------------------------------------------------

PINS650 = {'p': (2500.0, 0.0), 'q': (900.0, 0.0)}
PRECTS650 = [('grid', 'g', (0, -50, 5000, 50))]


@pytest.fixture
def flags():
    keep = (R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH)
    yield
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = keep


def solve650(factory, guard, relays):
    R.SITE_REACH_GUARD, R.SITE_RELAYS = guard, relays
    tree, cyc = build(dict(PINS650))
    log = []
    try:
        R.solve(tree, lambda: factory(PRECTS650), cyc, {'p': 5, 'q': 6}, log)
    except R.ResolveError as e:
        return None, log, len(tree.N), str(e)
    return {k: [round(v, 3) for v in n.rect] for k, n in tree.N.items()}, log, len(tree.N), ""


class WestFirstPlacer(R.Placer):
    """a bay search whose nearest site is 120 um west of the target (out of reach of the neighbour to the east) and whose next one is the
    target itself; place() honours allow_rect like the real bay search (a refused candidate is skipped inside the search)"""

    def place(self, xy, n, allow_rect=None):
        for dx in (-120.0, 0.0):
            got = super().place((xy[0] + dx, xy[1]), n)
            if got is not None and (allow_rect is None or allow_rect(got[0])):
                return got
        return None


def test_both_flags_off_give_the_same_sites_as_both_on_when_nothing_is_blocked(flags):
    off = solve650(R.Placer, False, False)
    assert off[0] is not None and off[2] == 9
    assert solve650(R.Placer, True, True)[:3] == off[:3]                    # an uncontested solve: the flags change no site, no stage, no log
    assert solve650(R.Placer, True, False)[:3] == off[:3] and solve650(R.Placer, False, True)[:3] == off[:3]


def test_the_reach_guard_changes_the_outcome_when_the_nearest_site_is_out_of_reach(flags):
    sites, log, n, err = solve650(WestFirstPlacer, False, False)
    assert sites is None and "did not converge" in err                        # unguarded: the out-of-reach site hides the reachable one
    sites, log, n, err = solve650(WestFirstPlacer, True, False)
    assert sites is not None and not err
    plain = solve650(R.Placer, False, False)[0]
    assert set(sites) == set(plain) and [k for k in sites if sites[k] != plain[k]]    # guarded: it converges, with at least one site that moved


def test_site_relays_add_a_relay_stage_only_when_a_stage_stays_unplaced(flags):
    class Band(R.Placer):                                                      # the sites of st:ha are refused for the first attempts only
        attempt = 0

        def place(self, xy, n, allow_rect=None):
            return None if Band.attempt < 3 and 1180 <= xy[0] <= 1400 else super().place(xy, n, allow_rect)

    def run_(relays):
        R.SITE_REACH_GUARD, R.SITE_RELAYS = False, relays
        tree, cyc = build(dict(PINS650))
        log = []

        def factory():
            Band.attempt = len(log)
            return Band(PRECTS650)
        R.solve(tree, factory, cyc, {'p': 5, 'q': 6}, log)
        return len(tree.N), [x.get("site_relays") for x in log]
    n_off, l_off = run_(False)
    n_on, l_on = run_(True)
    assert n_off == 9 and not any(l_off)
    assert n_on == n_off + 2 and 2 in l_on                                    # two relay stages, logged as site_relays
    R.SITE_RELAYS = True
    assert solve650(R.Placer, False, True)[2] == 9                            # nothing unplaced: no relay, even with the flag on


def test_run_sets_the_module_flags_from_its_arguments_and_resets_them(flags, tmp_path):
    import argparse
    for g, r in ((True, True), (True, False), (False, True), (False, False)):
        R.SITE_REACH_GUARD, R.SITE_RELAYS = not g, not r                       # stale values from an earlier run must not leak
        a = argparse.Namespace(plan=str(tmp_path / "no_such_plan.json"), site_reach_guard=g, site_relays=r)
        with pytest.raises(Exception):                                         # stops at the plan load, after the flags are set
            R.run(a)
        assert (R.SITE_REACH_GUARD, R.SITE_RELAYS) == (g, r)
    R.SITE_REACH_GUARD = R.SITE_RELAYS = True
    with pytest.raises(Exception):
        R.run(argparse.Namespace(plan=str(tmp_path / "no_such_plan.json")))    # flags absent from the namespace = off
    assert (R.SITE_REACH_GUARD, R.SITE_RELAYS) == (False, False)


def test_main_parses_the_two_flags_default_off(monkeypatch, flags):
    seen = []
    monkeypatch.setattr(R, "run", lambda a: seen.append(a) or 0)
    base = ["resolve", "--plan", "p", "--sidecar", "s", "--stages", "t", "--arr", "TT=a", "--out", "o"]
    R.main(base)
    R.main(base + ["--site-reach-guard", "--site-relays"])
    R.main(base + ["--site-region-search"])
    assert (seen[0].site_reach_guard, seen[0].site_relays, seen[0].site_region_search) == (False, False, False)
    assert (seen[1].site_reach_guard, seen[1].site_relays, seen[1].site_region_search) == (True, True, False)
    assert seen[2].site_region_search is True


# --- serials of new stages against a manifest that is itself a solve output (HEAD kit1dry 12-22: duplicate new stage b64_y1) ----------

def stages_resolved():
    """the manifest of an earlier solve: b1 already has the relay b1_y1 and the final stage b1_f2 (names this tool gave them)"""
    doc = stages()
    def s(i, reg, parent, x):
        return dict(id=i, region=reg, parent=parent, rect_um=[x, 0, x + 4.32, 0.27], root=False)
    doc['stages'] += [s('b1_y1', 'st:ha@y1_b1', 'st:ha', 500), s('b1_f2', 'st:ha@f2_b1', 'st:ha@y1_b1', 700)]
    doc['die_outputs'] = [dict(stage='b1_y1', dst_part='p'), dict(stage='b1_f2', dst_part='q')]
    return doc


def tree_resolved():
    pins = {'p': (600.0, 0.0), 'q': (800.0, 0.0)}
    return R.Tree(stages_resolved(), pins, [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)])


def test_a_new_stage_takes_a_serial_no_stage_of_the_input_manifest_has():
    tree = tree_resolved()
    tree.relay('st:ha', 'st:ha@y1_b1', None, 2)                                # used to raise: duplicate new stage b1_y1
    ids = [n.id for n in tree.N.values()]
    assert len(ids) == len(set(ids)) == 6 and len(tree.N) == 6
    assert tree.N['st:ha'].kids == ['st:ha@y2_b1'] and tree.N['st:ha@y2_b1'].id == 'b1_y2'     # y1 is taken, the relay is y2
    second = tree.N['st:ha@y2_b1'].kids[0]
    assert tree.N[second].kids == ['st:ha@y1_b1'] and tree.N['st:ha@y1_b1'].parent == second   # the chain ends at the old relay
    assert tree.order()[0] == 'st:h' and len(tree.order()) == 6                # still one spanning tree


def test_the_serial_skips_a_taken_name_of_either_tag_and_stays_unique_afterwards():
    tree = tree_resolved()
    tree.split_output('st:ha@y1_b1', 'p')                                      # serial of b1_y1 is its own: b1_y1_f1
    assert tree.N['st:ha@y1_b1'].kids[-1] == 'st:ha@y1_b1@f1_b1_y1'
    a = tree.new_node('st:ha', 'y', (0.0, 0.0))                                # y1 taken -> y2
    b = tree.new_node('st:ha', 'f', (0.0, 0.0))                                # shared counter: f3 (f2 is in the manifest too)
    c = tree.new_node('st:ha', 'y', (0.0, 0.0))
    assert (a.id, b.id, c.id) == ('b1_y2', 'b1_f3', 'b1_y4')
    assert (a.region, b.region) == ('st:ha@y2_b1', 'st:ha@f3_b1')
    ids = [n.id for n in tree.N.values()]
    assert len(ids) == len(set(ids))


def test_a_manifest_that_repeats_a_stage_id_is_refused():
    doc = stages_resolved()
    doc['stages'][3]['id'] = 'b1_y1'
    with pytest.raises(R.ResolveError, match="repeats a stage id"):
        R.Tree(doc, {'p': (600.0, 0.0), 'q': (800.0, 0.0)}, [('p', 'rst', (0.0, 5.0), 3)])


# --- --site-region-search: a stage whose free sites lie beyond the 90 um spiral but inside its reach region (HEAD kit1dry 12-22) ------

PINS_HOLE = {'p': (500.0, 0.0), 'q': (500.0, 10.0)}
HOLE_C, HOLE_R = (300.0, 0.0), 180.0


def hole_placer(radius):
    class Hole(R.Placer):
        """no site within `radius` um (Manhattan) of the point the stage b1 wants: a macro under the wanted point"""

        def place(self, xy, n, allow_rect=None):
            got = super().place(xy, n, allow_rect)
            if got is not None and R.md(R.centre(got[0]), HOLE_C) <= radius:
                return None
            return got
    return Hole


def solve_hole(radius, region, guard=False, relays=False):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = guard, relays, region
    tree, cyc = build(dict(PINS_HOLE))
    log = []
    P = hole_placer(radius)
    try:
        D, n0, edges = R.solve(tree, lambda: P([('grid', 'g', (0, -50, 5000, 50))]), cyc, {'p': 5, 'q': 6}, log)
    except R.ResolveError as e:
        return tree, cyc, log, None, str(e)
    return tree, cyc, log, D, ""


def test_region_search_is_off_by_default_and_the_spiral_alone_does_not_leave_the_hole(flags):
    assert R.SITE_REGION_SEARCH is False
    tree, cyc, log, D, err = solve_hole(HOLE_R, False)
    assert D is None and "did not converge" in err
    assert log[-1]["unplaced"] >= 1 and "b1" in log[-1]["unplaced_ids"]      # the failure names its stages
    assert solve_hole(0.0, False)[4] == ""                                    # the same tree without the hole converges


def test_region_search_seats_the_stage_on_a_site_of_its_reach_region(flags):
    tree, cyc, log, D, err = solve_hole(HOLE_R, True)
    assert not err and log[-1]["unplaced"] == 0 and log[-1]["region_seated"] >= 1
    ver, n, got = R.verify(tree, cyc, {'p': 5, 'q': 6}, D)
    assert ver["origin_errors"] == 0 and ver["max_start_hop_um"] <= R.REACH    # arrival alignment and the 405 um reach, the solver's own checks
    b1 = tree.N['st:ha']
    assert R.md(R.centre(b1.rect), HOLE_C) > HOLE_R                            # outside the macro, farther than the spiral reaches
    assert R.md(R.centre(b1.rect), HOLE_C) > 90.0
    rects = [f for x in tree.N.values() for f in x.sites["flops"]]
    for i, a in enumerate(rects):                                             # no two flops on one site
        assert not R.Placer.hit_local(a, rects[:i])
    same = solve_hole(0.0, True)                                              # nothing blocked: the flag changes no site
    off = solve_hole(0.0, False)
    assert {k: v.rect for k, v in same[0].N.items()} == {k: v.rect for k, v in off[0].N.items()} and "region_seated" not in same[2][-1]


def test_region_search_loosens_no_reach_a_region_without_a_site_stays_unplaced(flags):
    for guard in (False, True):
        tree, cyc, log, D, err = solve_hole(3000.0, True, guard=guard)        # every site within reach of the pins is under the macro
        assert D is None and "did not converge" in err and "b1" in log[-1]["unplaced_ids"]
        assert "region_seated" not in log[-1]


def test_region_points_cover_the_reach_region_nearest_first():
    fixed = [[0.0, 0.0, 0.0, 0.0], [600.0, 0.0, 600.0, 0.0]]
    pts = R.region_points((300.0, 0.0), fixed, 405.0)
    d = [R.md(q, (300.0, 0.0)) for q in pts]
    assert d == sorted(d) and len(pts) == len(set(pts))
    import random
    rnd = random.Random(7)
    for _ in range(300):                                                      # every point of the region is next to a lattice point
        x, y = rnd.uniform(195, 405), rnd.uniform(-205, 205)
        if all(R.md((x, y), R.centre(f)) <= 405.0 for f in fixed):
            assert min(R.md((x, y), q) for q in pts) <= R.REGION_STEP + 1e-9
    far = [q for q in pts if max(R.md(q, R.centre(f)) for f in fixed) > 405.0 + 2 * R.REGION_STEP]
    assert not far                                                             # and the lattice ends with the grown region
    assert R.region_points((0.0, 0.0), [[0.0, 0.0, 0.0, 0.0], [900.0, 0.0, 900.0, 0.0]], 405.0) == []     # no common region
    assert R.region_points((0.0, 0.0), [], 405.0) == []


def test_region_search_takes_no_site_of_the_grown_lattice_that_is_out_of_reach(flags):
    """the lattice is grown by one pitch, so it holds points beyond the reach: the hop test must still refuse them"""
    class Fringe(R.Placer):                                                    # the only sites are 410 um or more from both START pins
        def place(self, xy, n, allow_rect=None):
            got = super().place(xy, n, allow_rect)
            if got is not None and min(R.md(R.centre(got[0]), p) for p in PINS_HOLE.values()) < 410.0:
                return None
            return got
    for guard in (False, True):
        R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = guard, False, True
        tree, cyc = build(dict(PINS_HOLE))
        log = []
        with pytest.raises(R.ResolveError, match="did not converge"):
            R.solve(tree, lambda: Fringe([('grid', 'g', (0, -50, 5000, 50))]), cyc, {'p': 5, 'q': 6}, log)
        assert log[-1]["unplaced"] >= 1
        lattice = R.region_points((300.0, 0.0), [list(PINS_HOLE['p']) * 2], R.REACH)
        assert any(410.0 <= min(R.md(q, p) for p in PINS_HOLE.values()) for q in lattice)      # the fixture does offer such points


# --- bay maps of a directory, read when a type is first needed (QC: 126 maps) ------------------------------------------

def bay_dir(tmp_path, types, keep=0):
    for t in types:
        (tmp_path / f"{t}.json.gz").write_bytes(b"x")
    read = []

    def load(path):
        read.append(Path(path).name)
        return FakeBayMap()
    return R.BayDir(tmp_path, keep, load=load), read


def test_bay_dir_reads_a_map_only_when_its_type_is_asked_for(tmp_path):
    bays, read = bay_dir(tmp_path, ["T", "U", "V"])
    assert read == [] and len(bays) == 0
    m = bays.get("T")
    assert isinstance(m, FakeBayMap) and bays.get("T") is m and read == ["T.json.gz"]       # the second ask reads nothing
    assert bays.get("none_such") is None and bays.get(None) is None and bays.get("none_such") is None
    assert read == ["T.json.gz"] and bays.reads == 1 and sorted(bays) == ["T"] and bays.absent == {"none_such"}


def test_bay_dir_keep_drops_the_map_read_longest_ago_and_reads_it_again(tmp_path):
    bays, read = bay_dir(tmp_path, ["T", "U", "V"], keep=2)
    for t in ("T", "U", "V"):
        assert bays.get(t) is not None
    assert sorted(bays) == ["U", "V"] and bays.seen == {"T", "U", "V"}
    assert bays.get("T") is not None and read == ["T.json.gz", "U.json.gz", "V.json.gz", "T.json.gz"] and sorted(bays) == ["T", "V"]
    all_, read2 = bay_dir(tmp_path, [], keep=0)
    for t in ("T", "U", "V", "T"):
        all_.get(t)
    assert sorted(all_) == ["T", "U", "V"] and read2 == ["T.json.gz", "U.json.gz", "V.json.gz"]      # keep 0 = all stay


def test_placer_uses_a_bay_dir_that_has_loaded_nothing_yet(tmp_path):
    bays, read = bay_dir(tmp_path, ["T"])
    pl = R.Placer([('grid', 'T', (0, -50, 5000, 50))], bays=bays, to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    assert pl.bays is bays                                    # an empty mapping is still THE mapping (it fills on demand)
    r, flops, ty = pl.place((104.0, 0.0), 1)
    assert round(flops[0][0], 3) == 100.0 and ty == "T" and read == ["T.json.gz"]     # the bay at 100 um, not the free point 104 um
    assert R.Placer([('grid', 'T', (0, -50, 5000, 50))]).bays == {}


def test_main_parses_bay_maps_dir(monkeypatch):
    seen = []
    monkeypatch.setattr(R, "run", lambda a: seen.append(a) or 0)
    base = ["resolve", "--plan", "p", "--sidecar", "s", "--stages", "t", "--arr", "TT=a", "--out", "o"]
    R.main(base)
    R.main(base + ["--bay-maps", "/maps", "--bay-maps-keep", "12"])
    assert (seen[0].bay_maps, seen[0].bay_maps_keep) == (None, 0)
    assert (seen[1].bay_maps, seen[1].bay_maps_keep) == ("/maps", 12)


# --- --keep-sites with --free-part: a solve whose sites are kept, except the legs of one part (HEAD hd_lep0N taps, 12-22) ----

A_PF = {'p': 5, 'q': 6}
PRECTS_PF = [('grid', 'g', (0, -50, 5000, 50))]
PINS_PF = {'p': (2500.0, 0.0), 'q': (900.0, 0.0)}


class EastPlacer(R.Placer):
    """every stage it seats lands 5.4 um east of the asked point: a stage that is seated again is seen to move"""

    def place(self, xy, n, allow_rect=None):
        return super().place((xy[0] + 5.4, xy[1]), n, allow_rect)


def solved_manifest():
    tree, cyc = build(dict(PINS_PF))
    D, n0, edges = R.solve(tree, lambda: R.Placer(PRECTS_PF), cyc, A_PF, [])
    R.reset_feed(tree, R.Placer(PRECTS_PF))
    return json.loads(json.dumps(R.manifest(tree, stages(), D, cyc)))


def partial_run(doc, pins, free=('p',), part_rects=PRECTS_PF, placer=EastPlacer):
    ex = [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)]
    tree = R.Tree(doc, pins, ex)
    cyc = R.Cycles(dict(TT=arrivals(xy=[pins['p'], pins['q']])), {'p': False, 'q': True}, pins)
    log = []
    D, n0, edges, free_ids = R.partial(tree, doc, lambda: placer(part_rects), cyc, A_PF, log, set(free), part_rects)
    R.reset_feed(tree, R.Placer(part_rects))
    return tree, cyc, log, D, free_ids


def test_partial_keeps_every_site_outside_the_legs_of_the_free_part(flags):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    feeds_p = {o["stage"] for o in doc["die_outputs"] if o["dst_part"] == "p"}
    assert len(doc["stages"]) > 4 and len(feeds_p) == 1
    old = {s["id"]: s for s in doc["stages"]}
    pins = dict(PINS_PF, p=(2500.0 + 180.0, 0.0))             # the START pin of p moves 180 um: its final stage is out of reach
    assert R.hop(old[next(iter(feeds_p))]["rect_um"], list(pins['p']) * 2) > R.REACH
    tree, cyc, log, D, free_ids = partial_run(doc, pins)
    assert set(free_ids) == feeds_p and log[0]["partial"] and log[0]["frozen"] == len(doc["stages"]) - 1
    new = R.manifest(tree, doc, D, cyc)
    ch = R.site_changes(doc, new, set(free_ids))
    assert ch["site_changed_outside"] == 0 and ch["site_changed_inside"] == 1 and ch["site_changed_inside_ids"] == sorted(feeds_p)
    for s in new["stages"]:
        if s["id"] in old and s["id"] not in feeds_p:
            assert s["flop_rects_um"] == old[s["id"]]["flop_rects_um"][:len(s["flop_rects_um"])]
    ver, n, got = R.verify(tree, cyc, A_PF, D)
    assert ver["origin_errors"] == 0 and ver["max_start_hop_um"] <= R.REACH and got['p'] - got['q'] == A_PF['p'] - A_PF['q']
    rects = [f for x in tree.N.values() for f in x.sites["flops"]]
    assert all(not (a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6)
               for i, a in enumerate(rects) for b in rects[:i])                      # no site used twice


def test_partial_frees_a_stage_sited_inside_the_free_part_and_refuses_a_part_without_stages(flags):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    inside = [s["id"] for s in doc["stages"] if 1000 <= (s["rect_um"][0] + s["rect_um"][2]) / 2 < 1400]
    assert inside
    rects = PRECTS_PF + [('blk', 'b', (1000, -50, 1400, 50))]
    tree, cyc, log, D, free_ids = partial_run(doc, dict(PINS_PF), free=('blk',), part_rects=rects)
    assert sorted(free_ids) == sorted(inside)
    with pytest.raises(R.ResolveError, match="no stage feeds or sits"):
        partial_run(doc, dict(PINS_PF), free=('nowhere',), part_rects=rects + [('nowhere', 'n', (4500, 20, 4600, 40))])


def test_partial_thaws_a_frozen_stage_whose_sites_are_too_few(flags):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    feeds = {o["stage"] for o in doc["die_outputs"]}
    victim = next(s for s in doc["stages"] if not s["root"] and s["id"] not in feeds and len(s["flop_rects_um"]) >= 3)
    full = len(victim["flop_rects_um"])
    victim["flop_rects_um"] = victim["flop_rects_um"][:full - 1]                     # the kept manifest holds one site too few
    victim["flops"] = full - 1
    tree, cyc, log, D, free_ids = partial_run(doc, dict(PINS_PF))
    assert victim["id"] not in free_ids
    assert any(victim["id"] in e.get("thawed_ids", []) for e in log)                  # named, not silently kept short
    n = next(x for x in tree.N.values() if x.id == victim["id"])
    assert len(n.sites["flops"]) == R.flops_of(n) >= full
    new = R.manifest(tree, doc, D, cyc)
    ch = R.site_changes(doc, new, set(free_ids))
    assert victim["id"] in ch["site_changed_outside_ids"]                             # and counted as a change outside


def test_site_changes_tells_site_from_cell_and_inside_from_outside():
    def st(i, sites, pad=0, fall=False, parent='r'):
        return dict(id=i, flop_rects_um=sites, pad=pad, edge_fall=fall, flops=len(sites), parent=parent)
    s1, s2, s3 = [[0, 0, 1, 1]], [[5, 0, 6, 1]], [[9, 0, 10, 1]]
    old = dict(stages=[st('a', s1 + s2), st('b', s2), st('c', s3), st('d', s1), st('gone', s3)])
    new = dict(stages=[st('a', s1), st('b', s3), st('c', s3, pad=1), st('d', s1, parent='x'), st('fresh', s2)])
    ch = R.site_changes(old, new, {'b'})
    assert (ch["stages_before"], ch["stages_after"], ch["new_stages_ids"], ch["removed_stages"]) == (5, 5, ['fresh'], 1)
    assert ch["site_changed_inside_ids"] == ['b'] and ch["site_changed_outside"] == 0
    assert ch["cell_changed_outside_ids"] == ['a', 'c'] and ch["cell_changed_inside"] == 0      # a lost a surplus flop on its own site
    assert ch["parent_changed_outside_ids"] == ['d']


def test_main_parses_free_part(monkeypatch):
    seen = []
    monkeypatch.setattr(R, "run", lambda a: seen.append(a) or 0)
    base = ["resolve", "--plan", "p", "--sidecar", "s", "--stages", "t", "--arr", "TT=a", "--out", "o"]
    R.main(base)
    R.main(base + ["--keep-sites", "k", "--free-part", "lep0N", "--free-part", "x"])
    assert seen[0].free_part is None and seen[1].free_part == ["lep0N", "x"]


def test_partial_names_what_changes_outside_when_the_leg_needs_a_relay(flags):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    tree, cyc, log, D, free_ids = partial_run(doc, dict(PINS_PF, p=(2800.0, 0.0)))    # 300 um: no site reaches both the parent and the pin
    new = R.manifest(tree, doc, D, cyc)
    ch = R.site_changes(doc, new, set(free_ids))
    assert ch["new_stages"] == 1 and any(e.get("site_relays") for e in log)             # one relay stage on the leg
    ver, n, got = R.verify(tree, cyc, A_PF, D)
    assert ver["origin_errors"] == 0 and ver["max_start_hop_um"] <= R.REACH
    thawed = [i for e in log for i in e.get("thawed_ids", [])]
    assert sorted(ch["site_changed_outside_ids"]) == sorted(thawed)                     # every change outside is a named thaw, nothing else moved
    old = {s["id"]: s for s in doc["stages"]}
    kept = [s for s in new["stages"] if s["id"] in old and s["id"] not in thawed and s["id"] not in free_ids]
    assert len(kept) >= 6 and all(s["flop_rects_um"] == old[s["id"]]["flop_rects_um"][:len(s["flop_rects_um"])] for s in kept)
    for n in tree.N.values():                     # the geometry sweep after the failed attempt left no stage off its site
        assert R.md(n.pos, R.centre(n.rect)) < 1e-6, n.id


def test_partial_never_seats_a_stage_on_the_site_of_a_frozen_one(flags):
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    by = {s["id"]: s for s in doc["stages"]}
    free_c, frozen_c = R.centre(by["b1_f2"]["rect_um"]), R.centre(by["b1"]["rect_um"])
    assert R.md(free_c, frozen_c) < 60                         # b1 sits 24 um from b1_f2 and stays frozen
    rects = PRECTS_PF + [('blk', 'b', (free_c[0] - 2, -50, free_c[0] + 2, 50))]

    class Onto(R.Placer):
        """offers the site of the frozen neighbour first, then the asked point"""

        def place(self, xy, n, allow_rect=None):
            return super().place(frozen_c, n, allow_rect) or super().place(xy, n, allow_rect)
    tree, cyc, log, D, free_ids = partial_run(doc, dict(PINS_PF), free=('blk',), part_rects=rects, placer=Onto)
    assert free_ids == ["b1_f2"]
    sites = [f for x in tree.N.values() for f in x.sites["flops"]]
    assert all(not (a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6)
               for i, a in enumerate(sites) for b in sites[:i])


def test_start_part_regions_one_definition():
    import start_tree_resolve as R
    plan = {"clock": {"landing_network": {"start_tree": {"uses": [
        {"part": "lep0N", "pin": "cland_tstart_in"}, {"part": "lep0N", "pin": "rst_start_raw_0"},
        {"part": "lep0N_w", "pin": "rst_start_raw_3"}, {"part": "ctl", "pin": "cland_tstart_in"}]}}}}
    regions = {"st:h": {"origin_part": "st:h"}, "ctl": {"origin_part": "ctl"}, "lep0N": {"origin_part": "lep0N"},
               "lep0N_w": {"origin_part": "lep0N_w"}}
    assert R.start_part_regions(plan, regions) == ["ctl", "lep0N"]
    plan["clock"]["landing_network"]["start_tree"]["uses"].append({"part": "lep0N_w", "pin": "cland_tstart_in"})
    assert R.start_part_regions(plan, regions) == ["ctl", "lep0N", "lep0N_w"]


def test_strap_agree_gate_stops_or_records(tmp_path, monkeypatch):
    import count_align_bind as B
    plan = {"clock": {"landing_network": {"count_aligned_cycles": {"p": 3}}}}
    side = {"count_aligned": {"ports": {"p": {"sched_lat": 3}}}}
    top = tmp_path / "top.json"
    top.write_text(json.dumps({"count_straps": {"instances": {"a": {"values": {"k": 7}}}}}))
    monkeypatch.setattr(B, "strap_ties", lambda ca, pl: {"instances": {"a": {"values": {"k": 7}}}})
    assert R.strap_agree_gate(side, plan, str(top), None)["status"] == "PASS"
    monkeypatch.setattr(B, "strap_ties", lambda ca, pl: {"instances": {"a": {"values": {"k": 8}}}})
    with pytest.raises(R.ResolveError, match="STRAP-AGREE"):
        R.strap_agree_gate(side, plan, str(top), None)
    with pytest.raises(R.ResolveError, match="required"):
        R.strap_agree_gate(side, plan, None, None)
    assert R.strap_agree_gate(side, plan, None, "test")["reason"] == "test"


class FakeColumns:
    """halo-clear column test: only bays in `ok` have a column (what BayColumns.get returns for the type)"""
    def __init__(self, ok):
        self.ok = ok
        self.asked = []

    def get(self, ty, bay_map):
        return lambda x, y: (self.asked.append((x, y)) or [(x, y, x + 10, y + 10)] if (x, y) in self.ok else [])


def test_place_needs_a_halo_clear_column_at_the_bay():
    """guards: Placer.place accept() refuses a bay without a halo-clear column and takes the next one"""
    rect = [('grid', 'T', (0, -50, 5000, 50))]
    kw = dict(bays={'T': FakeBayMap()}, to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    assert round(R.Placer(rect, **kw).place((100.0, 0.0), 1)[1][0][0]) == 100                         # no column test: nearest bay
    cols = FakeColumns({(120000, 0)})
    r, flops, ty = R.Placer(rect, columns=cols, **kw).place((100.0, 0.0), 1)
    assert round(flops[0][0]) == 120                                                                    # first bay refused, second taken
    assert R.Placer(rect, columns=FakeColumns(set()), **kw).place((100.0, 0.0), 1) is None            # no bay with a column: no site


def test_bay_columns_is_the_kit_function_with_halo_on(monkeypatch):
    """guard: BayColumns builds clock_bay_openings.Columns with the landing halo ON and leaves it on (Columns reads the table when called)"""
    import clock_bay_openings as BO
    import block_metal as BM
    seen = {}

    class FakeCols:
        def __init__(self, bm, blocked=None, n=2):
            seen['halo'], seen['n'], seen['bm'] = BO.HALO_NM, n, bm

        def __call__(self, x, y):
            seen['call'] = BO.HALO_NM                    # the real Columns reads the halo table here, at call time
            return [(x, y, x + 1, y + 1)]
    monkeypatch.setattr(BO, 'Columns', FakeCols)
    monkeypatch.setattr(BM, 'find_map', lambda d, t: 'f' if t == 'T' else None)
    monkeypatch.setattr(BM, 'load_map', lambda f: {'odb_sha256': 'abc'})
    monkeypatch.setattr(BM, 'layer_rects', lambda d, L: [])
    monkeypatch.setattr(BM, 'map_layers', lambda d: [])

    class Bm:
        d = {'criterion': {'columns': 3}, 'source': {'sha256': 'abc'}}

    class BmOther:
        d = {'criterion': {'columns': 3}, 'source': {'sha256': 'zzz'}}
    monkeypatch.setattr(BO, 'HALO_NM', None)
    bc = R.BayColumns('/nonexistent')
    c = bc.get('T', Bm())
    assert c(1, 2) and seen['halo'] == BO.SPACING_HALO_NM and seen['n'] == 3 and seen['call'] == BO.SPACING_HALO_NM
    assert bc.get('U', Bm()) is None and bc.get(None, Bm()) is None and bc.seen == {'T'} and bc.absent == {'U'}
    with pytest.raises(R.ResolveError, match='different databases'):          # the kit's check: one database behind both maps
        R.BayColumns('/nonexistent').get('T', BmOther())


def test_partial_free_stage_seats_again_exactly_the_named_stage(flags):
    """guards: --free-stage ID adds that stage (only) to the stages partial() seats again; unknown ids are refused by run()"""
    R.SITE_REACH_GUARD, R.SITE_RELAYS, R.SITE_REGION_SEARCH = True, True, True
    doc = solved_manifest()
    sid = doc["stages"][-1]["id"]
    tree = R.Tree(doc, dict(PINS_PF), [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)])
    cyc = R.Cycles(dict(TT=arrivals(xy=[PINS_PF['p'], PINS_PF['q']])), {'p': False, 'q': True}, dict(PINS_PF))
    log = []
    D, n0, edges, free_ids = R.partial(tree, doc, lambda: R.Placer(PRECTS_PF), cyc, A_PF, log, set(), PRECTS_PF, {sid})
    assert free_ids == [sid] and log[0]["free"] == 1 and log[0]["frozen"] == len(doc["stages"]) - 1


def test_place_refuses_a_box_that_straddles_a_part_edge():
    """guards: Placer.place (free-form and bay branch) and straddles(): a stage box on the edge of a part is no site"""
    rect = [('P', 'T', (0, -50, 110, 50))]                       # part P ends at x = 110: the box at x 100..101.62 (bay 100 um) is inside
    kw = dict(to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    pl = R.Placer(rect, bays={'T': FakeBayMap()}, **kw)
    assert pl.straddles([100.0, 0.0, 101.0, 0.27]) is False and pl.straddles([109.5, 0.0, 111.0, 0.27]) is True
    r, flops, ty = R.Placer([('P', 'T', (0, -50, 110.5, 50))], bays={'T': FakeBayMap()}, **kw).place((100.0, 0.0), 1)
    assert round(flops[0][0]) == 100                              # FakeBayMap body 1.62 um: inside, taken
    r, flops, ty = R.Placer([('P', 'T', (0, -50, 100.8, 50))], bays={'T': FakeBayMap()}, **kw).place((100.0, 0.0), 1)
    assert round(flops[0][0]) == 120 or flops is None             # box 100..101.62 sticks out of the part by 0.82: refused, next bay
    free = R.Placer([('P', None, (0, -50, 100.2, 50))], **kw)     # no bay map: free-form box at the part edge
    assert free.place((100.0, 0.0), 1) is None


def test_site_ok_uses_the_column_test_of_the_bay_search():
    """guard: site_ok() asks the same column test as place(): a bay without a column is no geometry-only site either"""
    class OptAccept(FakeBayMap):
        def nearest(self, x, y, accept=None, max_um=60):
            return super().nearest(x, y, accept or (lambda *a: True), max_um)
    rect = [('grid', 'T', (0, -50, 5000, 50))]
    kw = dict(bays={'T': OptAccept()}, to_type=lambda name, xy: xy, to_die=lambda name, xy: xy)
    assert R.Placer(rect, **kw).site_ok((100.0, 0.0), 1) is True
    assert R.Placer(rect, columns=FakeColumns({(100000, 0)}), **kw).site_ok((100.0, 0.0), 1) is True
    assert R.Placer(rect, columns=FakeColumns(set()), **kw).site_ok((100.0, 0.0), 1) is False


# ---- --reach-regions: a lower reach where an edge end lies in a rectangle ------------------------------------------------------------
def _solve_regions(regions):
    pins = {'p': (2500.0, 0.0), 'q': (900.0, 0.0)}
    tree, cyc = build(pins)
    tree.reach_regions = regions
    A = {'p': 5, 'q': 6}
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    D, n0, edges = R.solve(tree, lambda: R.Placer(prects), cyc, A, [])
    R.reset_feed(tree, R.Placer(prects))
    ver, n, got = R.verify(tree, cyc, A, D)
    hops = []                           # (hop, lowest reach of the two ends) per START edge between stages
    for x in tree.order():
        for k in tree.N[x].kids:
            u, c = tree.N[x], tree.N[k]
            hops.append((R.hop(u.rect, c.rect), tree.reach_between(R.centre(u.rect), R.centre(c.rect)), u.pos, c.pos))
    return tree, ver, hops, sorted((n.id, tuple(n.pos)) for n in tree.N.values())


def test_regions_helper_takes_the_minimum_over_both_ends():
    tree, _ = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)})
    tree.reach_regions = [(0.0, -10.0, 100.0, 10.0, 250.0), (50.0, -10.0, 300.0, 10.0, 200.0)]
    assert tree.reach_at((10.0, 0.0)) == 250.0 and tree.reach_at((75.0, 0.0)) == 200.0 and tree.reach_at((1000.0, 0.0)) == tree.reach == 405.0
    assert tree.reach_between((10.0, 0.0), (1000.0, 0.0)) == 250.0 and tree.reach_between((1000.0, 0.0), (75.0, 0.0)) == 200.0
    assert tree.reach_between((1000.0, 0.0), (2000.0, 0.0)) == 405.0


def test_no_regions_or_a_region_at_the_full_reach_changes_nothing():
    base = _solve_regions([])
    same = _solve_regions([(900.0, -50.0, 1700.0, 50.0, 405.0)])         # a region at the base reach lowers nothing
    assert same[3] == base[3] and same[1] == base[1] | {'max_over_edge_reach_um': same[1]['max_over_edge_reach_um']} and 'max_over_edge_reach_um' not in base[1]
    assert same[1]['max_over_edge_reach_um'] <= 0


def _part_hops(tree):
    return {q: R.hop(tree.N[x].rect, list(tree.pins[q]) * 2) for x in tree.order() for q in tree.N[x].parts}


@pytest.mark.parametrize('guard', [False, True])
def test_an_edge_with_an_end_in_a_region_is_split_further_one_outside_is_not(monkeypatch, guard):
    monkeypatch.setattr(R, 'SITE_REACH_GUARD', guard)               # the opt-in guard tests the same per-edge reach
    base = _solve_regions([])
    low = _solve_regions([(850.0, -50.0, 950.0, 50.0, 150.0)])           # around the START pin of part q only
    hb, hl = _part_hops(base[0]), _part_hops(low[0])
    assert hb['q'] > 150.0 and hl['q'] <= 150.0                            # the edge that ends in the region got shorter (a stage was added)
    assert len(low[0].N) > len(base[0].N)
    assert hl['p'] == pytest.approx(hb['p']) and hl['p'] > 150.0           # the edge to p, ends outside the rectangle, is not touched
    assert low[1]['max_over_edge_reach_um'] <= 1e-6 and low[1]['origin_errors'] == 0


def test_regions_file_validation(tmp_path):
    def f(doc):
        p = tmp_path / 'r.json'
        p.write_text(json.dumps(doc))
        return str(p)
    ok = dict(schema='ot_start_reach_regions/1', regions=[dict(rect_um=[0, 0, 10, 10], reach_um=300)])
    assert R.load_reach_regions(f(ok), 405.0) == [(0.0, 0.0, 10.0, 10.0, 300.0)] and R.load_reach_regions(None, 405.0) == []
    for bad in (dict(ok, schema='x'), dict(schema=ok['schema'], regions=[dict(rect_um=[0, 0, 10, 10], reach_um=406)]),
                dict(schema=ok['schema'], regions=[dict(rect_um=[10, 0, 0, 10], reach_um=300)]), dict(schema=ok['schema'], regions=[dict(rect_um=[0, 0, 10], reach_um=300)]),
                dict(schema=ok['schema'], regions=[dict(rect_um=[0, 0, 10, 10], reach_um=0)]), dict(schema=ok['schema'])):
        with pytest.raises(R.ResolveError, match='reach-regions'):
            R.load_reach_regions(f(bad), 405.0)
    with pytest.raises(R.ResolveError, match='reach-regions'):
        R.load_reach_regions(f(ok), 250.0)                                  # a region above the run's reach would relax it


def test_unplaced_detail_names_position_part_blocker_and_the_nearest_placeable_site():
    tree, cyc = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)})
    pl = R.Placer([('grid', 'g', (0, -50, 5000, 50))])
    n = tree.N['st:ha']
    n.pos = (300.0, 0.0)
    pl.take([270.0, -2.0, 330.0, 2.0])                                       # the whole neighbourhood of the wish is taken
    fixed = [[100.0, 0.0, 100.0, 0.0]]
    d = R.unplaced_detail(tree, pl, n, fixed)
    assert d['want_um'] == [300.0, 0.0] and d['part'] == 'grid' and d['spiral_sites'].get('occupied', 0) > 0
    assert d['nearest_placeable'] is not None and d['nearest_placeable']['moved_um'] > 0 and d['neighbours'][0]['reach_um'] == 405.0
    assert pl.why_not((300.0, 0.0), 4) == 'occupied' and pl.why_not((1000.0, 0.0), 4) is None


def test_neighbour_budgets_and_the_verdict_follow_the_regions():
    tree, cyc = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)})
    n = tree.N['st:ha']
    n.pos = (300.0, 0.0)
    plain = {tuple(p): b for p, b in tree.neighbours(n, reset=False)}
    tree.reach_regions = [(850.0, -50.0, 950.0, 50.0, 150.0)]                 # around q's START pin
    low = {tuple(p): b for p, b in tree.neighbours(n, reset=False)}
    assert low[(900.0, 0.0)] == pytest.approx(plain[(900.0, 0.0)] - 255.0) and low[(2500.0, 0.0)] == plain[(2500.0, 0.0)]
    assert R.verification_failed(dict(origin_errors=0, max_start_hop_um=100.0, max_over_edge_reach_um=0.5), 405.0)
    assert R.verification_failed(dict(origin_errors=1, max_start_hop_um=100.0), 405.0) and R.verification_failed(dict(origin_errors=0, max_start_hop_um=300.1), 300.0)
    assert not R.verification_failed(dict(origin_errors=0, max_start_hop_um=300.0, max_over_edge_reach_um=-3.0), 300.0)


def test_split_output_stands_closer_to_the_pin_inside_a_region():
    def final_pos(regions):
        tree, _ = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)})
        tree.reach_regions = regions
        tree.N['st:ha'].pos = (300.0, 0.0)
        tree.split_output('st:ha', 'q')
        return [n.pos for n in tree.N.values() if n.parts == ['q'] and n.region != 'st:ha'][0]
    far, near = final_pos([]), final_pos([(850.0, -50.0, 950.0, 50.0, 150.0)])
    assert far[0] == pytest.approx(300.0 + (900.0 - 300.0) * (1 - 0.9 * 405.0 / 600.0))
    assert near[0] == pytest.approx(300.0 + (900.0 - 300.0) * (1 - 0.9 * 150.0 / 600.0)) and near[0] > far[0]


def test_verify_sees_a_placement_over_the_regional_reach():
    # PR-REVIEW-4 (#826): verify's own over-edge measure must follow the regions; lowered AFTER the placement
    pins = {'p': (2500.0, 0.0), 'q': (900.0, 0.0)}
    tree, cyc = build(pins); A = {'p': 5, 'q': 6}
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    D, n0, edges = R.solve(tree, lambda: R.Placer(prects), cyc, A, [])
    R.reset_feed(tree, R.Placer(prects))
    ver0, _, _ = R.verify(tree, cyc, A, D)
    assert not R.verification_failed(ver0, 405.0)
    tree.reach_regions = [(850.0, -50.0, 950.0, 50.0, 150.0)]
    ver, n, got = R.verify(tree, cyc, A, D)
    assert ver['max_over_edge_reach_um'] > 1e-6 and R.verification_failed(ver, 405.0)


def test_region_rectangle_edges_are_inclusive():
    tree, _ = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)})
    tree.reach_regions = [(850.0, -50.0, 950.0, 50.0, 150.0)]
    for pt in [(850.0, 0.0), (950.0, 0.0), (900.0, -50.0), (900.0, 50.0)]:
        assert tree.reach_at(pt) == 150.0
    assert tree.reach_at((950.1, 0.0)) == tree.reach


def test_verify_sees_a_stage_to_stage_edge_over_the_regional_reach():
    # PR-REVIEW-4 (#826): the stage-to-stage `over` line of verify, region around a child stage's centre
    tree, cyc = build({'p': (2500.0, 0.0), 'q': (900.0, 0.0)}); A = {'p': 5, 'q': 6}
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    D, n0, edges = R.solve(tree, lambda: R.Placer(prects), cyc, A, [])
    R.reset_feed(tree, R.Placer(prects))
    u, c = [(tree.N[x], tree.N[k]) for x in tree.order() for k in tree.N[x].kids][0]
    cx, cy = R.centre(c.rect)
    tree.reach_regions = [(cx - 1, cy - 1, cx + 1, cy + 1, R.hop(u.rect, c.rect) / 2)]
    ver, n, got = R.verify(tree, cyc, A, D)
    assert ver['max_over_edge_reach_um'] > 1e-6


def test_strap_agree_gate_stops_on_a_recorded_sidecar_of_another_sha(tmp_path, monkeypatch):
    import hashlib
    import count_align_bind as B
    plan = {"clock": {"landing_network": {"count_aligned_cycles": {"p": 3}}}}
    side = {"count_aligned": {"ports": {"p": {"sched_lat": 3}}}}
    sc = tmp_path / "side.json"; sc.write_text(json.dumps(side))
    sha = hashlib.sha256(sc.read_bytes()).hexdigest()
    top = tmp_path / "top.json"
    monkeypatch.setattr(B, "strap_ties", lambda ca, pl: {"instances": {"a": {"values": {"k": 7}}}})
    body = {"count_straps": {"instances": {"a": {"values": {"k": 7}}}}}
    top.write_text(json.dumps(dict(body, clock_landing_sidecar={"path": "side.json", "sha256": sha})))
    assert R.strap_agree_gate(side, plan, str(top), None, str(sc))["sidecar_record"] == "MATCH"
    top.write_text(json.dumps(dict(body, clock_landing_sidecar={"path": "side.json", "sha256": "0" * 64})))
    with pytest.raises(R.ResolveError, match="records sidecar"):
        R.strap_agree_gate(side, plan, str(top), None, str(sc))
    top.write_text(json.dumps(body))
    assert R.strap_agree_gate(side, plan, str(top), None, str(sc))["sidecar_record"] == "NOT_RECORDED"
