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


def three_parts():
    def s(i, reg, parent, x, root=False):
        return dict(id=i, region=reg, parent=parent, rect_um=[x, 0, x + 4.32, 0.27], root=root)
    return dict(stages=[s('b0', 'st:h', None, 100, True), s('b1', 'st:ha', 'st:h', 300)],
                die_outputs=[dict(stage='b1', dst_part=q) for q in ('r', 'p', 'q')])


def test_one_part_start_pin_per_stage():
    """HEADSTART3: a stage feeding several parts gets a sibling final stage per extra part (same parent: same origin)"""
    pins = {'p': (2500.0, 0.0), 'q': (900.0, 0.0), 'r': (950.0, 0.0)}
    tree = R.Tree(three_parts(), pins, [('p', f'rst{i}', (i * 100.0, 5.0), 3) for i in range(41)])
    sep = tree.separate_part_outputs()
    assert [(a, q) for a, q, _ in sep] == [('b1', 'q'), ('b1', 'r')]
    assert all(len(n.parts) <= 1 for n in tree.N.values())
    assert sorted(q for n in tree.N.values() for q in n.parts) == ['p', 'q', 'r']
    first = tree.N['st:ha']
    assert first.parts == ['p'] and len(tree.N['st:h'].kids) == 3
    for _, q, nid in sep:
        n = next(x for x in tree.N.values() if x.id == nid)
        assert n.parent == 'st:h' and n.parts == [q] and n.pos == first.pos
    assert tree.separate_part_outputs() == []          # idempotent


def test_root_with_several_parts_splits_under_itself():
    st = dict(stages=[dict(id='b0', region='st:h', parent=None, rect_um=[100, 0, 104.32, 0.27], root=True)],
              die_outputs=[dict(stage='b0', dst_part='p'), dict(stage='b0', dst_part='q')])
    tree = R.Tree(st, {'p': (150.0, 0.0), 'q': (160.0, 0.0)}, [])
    sep = tree.separate_part_outputs()
    assert len(sep) == 1 and all(len(n.parts) <= 1 for n in tree.N.values())
    assert tree.N['st:h'].kids and tree.N[tree.N['st:h'].kids[0]].parts == ['q']


def bay_map(free):
    import clock_free_bays as CFB
    runs = [[x * 1080, x * 1080] for x in free]
    row = lambda y: [y, 0, runs, [[0, [[0, 100000]]]]]
    return CFB.BayMap(dict(schema=CFB.SCHEMA, type='t', site_nm=1080, body_nm=[1080, 270], outline_nm=[100000, 100000],
                           criterion=dict(columns=3, column_nm=[20, 20], raster_nm=[20, 20]), rows=[row(0), row(270)]), 'm')


def seat_placer(blocked=(), cols=None, free=(0, 1, 2, 3, 5, 6, 9, 10)):
    ident = lambda n, xy: xy
    return R.Placer([('t0', 't', (0, 0, 100, 100))], None, {'t': bay_map(free)}, ident, ident, blocked, cols)


def test_flops_seat_on_free_bays_clear_of_blocked_cells_and_each_other():
    # free bays at x = 0..3, 5, 6, 9, 10 (um = 1.08 * k) in two rows; clock cells block x 1.08-3.24 on row 0
    pl = seat_placer(blocked=[(1.08, 0.0, 3.24, 0.27)])
    got = pl.place((2.0, 0.1), 4)
    assert got is not None
    rect, flops, ty = got
    assert ty == 't' and len(flops) == 4
    ks = {(round(f[0] / 1.08), round(f[1] / 0.27)) for f in flops}
    assert len(ks) == 4 and all(k[0] in (0, 1, 2, 3, 5, 6, 9, 10) for k in ks)
    assert not any(k[1] == 0 and k[0] in (1, 2) for k in ks)             # blocked bays untouched
    for f in flops:
        pl.take(f)
    again = pl.place((2.0, 0.1), 4)                                       # the taken bays are not reused
    assert again is None or not {(round(f[0] / 1.08), round(f[1] / 0.27)) for f in again[1]} & ks


def test_columns_requirement_skips_bays_without_three_clear_columns():
    pl = seat_placer(cols={'t': lambda x, y: [1, 2, 3] if x not in (0, 1080) else [1, 2]}, free=(0, 1, 2, 3))
    rect, flops, _ = pl.place((0.5, 0.1), 2)
    assert all(round(f[0] / 1.08) in (2, 3) for f in flops)


def test_seating_check_counts_off_bay_overlap_blocked_and_unmapped():
    pl = seat_placer(free=(0, 1, 2, 3))
    doc = dict(stages=[dict(id='s', flop_rects_um=[[0.0, 0.0, 1.08, 0.27], [1.08, 0.0, 2.16, 0.27]]),
                       dict(id='u', flop_rects_um=[[500.0, 0.0, 501.08, 0.27]])])
    ok = R.seating(doc, pl)
    assert ok['errors'] == {} and ok['on_bay'] == 2 and ok['no_bay_map'] == 1 and ok['per_type']['(die channel)']['flops'] == 1
    bad = dict(stages=[dict(id='s', flop_rects_um=[[0.5, 0.0, 1.58, 0.27], [0.0, 0.0, 1.08, 0.27], [0.0, 0.0, 1.08, 0.27]])])
    r = R.seating(bad, pl, blocked=[(0.0, 0.0, 1.08, 0.27)])
    assert r['errors']['off_bay'] == 1 and r['errors']['overlap'] >= 2


def test_plain_row_stays_inside_its_part():
    """a stage in a type without a bay map (or a channel) never reaches into a neighbouring bay-mapped block"""
    ident = lambda n, xy: xy
    rects = [('chan_side', 'u', (0, 0, 10, 100)), ('mapped', 't', (10, 0, 100, 100))]
    pl = R.Placer(rects, None, {'t': bay_map((0, 1, 2, 3))}, ident, ident)
    assert pl.place((9.0, 5.0), 8) is None              # an 8-flop row (8.64 um) centred 1 um before the boundary crosses it
    got = pl.place((4.0, 5.0), 8)
    assert got is not None and got[2] is None and got[0][2] <= 10.0
