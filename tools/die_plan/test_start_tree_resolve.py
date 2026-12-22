import json
import math

import pytest

import start_stage_emit as SE
import start_tree_resolve as R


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
    keep = (R.SITE_REACH_GUARD, R.SITE_RELAYS)
    yield
    R.SITE_REACH_GUARD, R.SITE_RELAYS = keep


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
    assert (seen[0].site_reach_guard, seen[0].site_relays) == (False, False)
    assert (seen[1].site_reach_guard, seen[1].site_relays) == (True, True)
