"""S81-START-PROVIDER (12-22): strap-form START solve.  --origins ring (origins from the crossing identities, one boot
offset per ring component), --seed (a bind that never had an emitted provider), --reset-source wavefront (stage reset =
one more load on an existing net of the die reset wavefront), --root-settle."""
import copy
import json

import pytest

import landing_route as LR
import start_provider_plan as SP
import start_stage_emit as SE
import start_tree_resolve as R


def side():
    """two ring components {a, b, c(+relay cr)} and {d, e}, one part f in no crossing; the bound tree steps do NOT
    reproduce the identities (the S81 sidecar: 805 of 993 fail the HEAD W-frame formula)."""
    reg = {'st:h': dict(parent=None, tree_port=None, edge_fall=False, pad=0),
           'st:h0': dict(parent='st:h', tree_port='s0', edge_fall=False, pad=0),
           'st:h1': dict(parent='st:h', tree_port='s1', edge_fall=False, pad=0)}
    for q, par, fall in (('a', 'st:h0', False), ('b', 'st:h0', True), ('c', 'st:h0', False), ('d', 'st:h1', True),
                         ('e', 'st:h1', False), ('f', 'st:h1', False)):
        reg[q] = dict(parent=par, tree_port='start:' + q, edge_fall=fall, pad=0)
    ports = {'ab': dict(K=1, depth=4, sched_lat=5),      # N_b - N_a = 3
             'bc': dict(K=5, depth=8, sched_lat=4),      # N_c - N_b = -2
             'ca': dict(K=0, depth=4, sched_lat=0),      # N_a - N_c = -1  (loop closes: 3 - 2 - 1 = 0)
             'de': dict(K=-1, depth=4, sched_lat=7),     # N_e - N_d = 7
             'cra': dict(K=3, depth=4, sched_lat=1)}     # N_a - N_cr = -3 = -(1 + relay 2)
    rows = [dict(port='ab', src='a', dst='b'), dict(port='bc', src='b', dst='c'), dict(port='ca', src='c', dst='a'),
            dict(port='de', src='d', dst='e'), dict(port='cra', src='cr', dst='a')]
    return dict(count_aligned=dict(regions=reg, ports=ports, root_settle_cycles=1245,
                                   parts={'cr': dict(region='c', role='relay', src='c', stages=2)}), ports=rows)


def test_hd_formula_refuses_this_bind_and_ring_accepts_it():
    assert R.bound_origins(side())[1]['identity_failures'] > 0          # why HEAD's resolve cannot take the S81 sidecar
    A, rep = R.ring_origins(side())
    assert rep['components'] == 3 and rep['identity_failures'] == 0 and rep['relay_steps'] == 1
    assert A['b'] - A['a'] == 3 and A['c'] - A['b'] == -2 and A['e'] - A['d'] == 7 and A['cr'] - A['c'] == 2
    assert A.comp['a'] == A.comp['b'] == A.comp['c'] == A.comp['cr'] != A.comp['d'] == A.comp['e'] != A.comp['f']


def test_contradicting_loop_is_refused():
    bad = side()
    bad['count_aligned']['ports']['ca']['K'] += 1                        # the loop a -> b -> c -> a no longer closes
    with pytest.raises(R.ResolveError, match='contradict'):
        R.ring_origins(bad)
    bad = side()
    bad['count_aligned']['parts']['cr']['stages'] = 3                    # the relay step is part of the identities
    with pytest.raises(R.ResolveError, match='contradict'):
        R.ring_origins(bad)


def test_rebase_gives_each_component_its_own_offset():
    A, _ = R.ring_origins(side())
    n0 = {'a': 10, 'b': 10, 'c': 10, 'd': 40, 'e': 40, 'f': 2}
    A.rebase(n0)
    D = max(n0[q] - A[q] for q in n0)
    need = {q: D - (n0[q] - A[q]) for q in n0}
    assert min(need.values()) == 0 and need['f'] == 0                   # a lone part needs no pad
    assert min(need[q] for q in 'abc') == 0 and min(need[q] for q in 'de') == 0
    got = {q: n0[q] + need[q] for q in n0}
    assert R.ring_verify(side(), got) == []
    got['b'] += 1                                                       # mutation: one part one cycle late
    assert set(R.ring_verify(side(), got)) == {'ab', 'bc'}
    got['b'] -= 1
    del got['c']                                                        # an unsolved part is a failure, never a pass
    assert set(R.ring_verify(side(), got)) >= {'bc', 'ca', 'relay:cr'}


PINS = {'a': (300.0, 0.0), 'b': (700.0, 0.0), 'c': (1100.0, 0.0), 'd': (2600.0, 0.0), 'e': (3000.0, 0.0),
        'f': (3400.0, 0.0)}


def test_seed_is_the_bound_tree_at_the_pin_centres():
    doc = R.seed_stages(side(), PINS)
    by = {s['region']: s for s in doc['stages']}
    assert set(by) == {'st:h', 'st:h0', 'st:h1'} and by['st:h']['root'] and not by['st:h0']['root']
    assert R.centre(by['st:h0']['rect_um'])[0] == pytest.approx(700.0)
    assert R.centre(by['st:h1']['rect_um'])[0] == pytest.approx(3000.0)
    assert {o['dst_part']: o['stage'] for o in doc['die_outputs']} == {
        'a': by['st:h0']['id'], 'b': by['st:h0']['id'], 'c': by['st:h0']['id'], 'd': by['st:h1']['id'],
        'e': by['st:h1']['id'], 'f': by['st:h1']['id']}
    assert {o['net'] for o in doc['die_outputs']} == {'pst_' + q for q in PINS}
    two = side()
    two['count_aligned']['regions']['st:x'] = dict(parent=None, tree_port=None, edge_fall=False, pad=0)
    with pytest.raises(R.ResolveError, match='one virtual START root'):
        R.seed_stages(two, PINS)
    real = side()
    real['count_aligned']['regions']['b']['parent'] = 'a'               # a real launch parent needs an emitted manifest
    with pytest.raises(R.ResolveError, match='not a virtual stage'):
        R.seed_stages(real, PINS)


def arrivals(slope=0.05):
    taps = []
    for i in range(0, 4001, 50):
        t = 100 + slope * i
        taps.append(dict(part='grid', xy_um=[i, 0], late_ps=t, fall_late_ps=t, port=f'g{i}'))
    for n, p in PINS.items():
        t = 100 + slope * p[0]
        taps.append(dict(part=n, xy_um=list(p), late_ps=t, fall_late_ps=t, port=f't_{n}'))
    return R.Arrivals(dict(taps=taps))


def solved(monkeypatch=None, settle=1245):
    s = side()
    A, _ = R.ring_origins(s)
    ex = [('a', f'rst_o_{i}', (i * 100.0, 5.0), 3 + i) for i in range(41)]
    tree = R.Tree(R.seed_stages(s, PINS), PINS, ex)
    tree.reset_nets = {(p, q): f'rstw_{p}_{q}' for p, q, _, _ in ex}
    cyc = R.Cycles(dict(TT=arrivals()), {q: bool(s['count_aligned']['regions'][q]['edge_fall']) for q in PINS}, PINS)
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    if monkeypatch is not None:
        monkeypatch.setattr(R, 'SETTLE', settle)
    D, n0, edges = R.solve(tree, lambda: R.Placer(prects), cyc, A, [])
    R.reset_feed(tree, R.Placer(prects))
    return s, A, tree, cyc, D


def test_ring_solve_meets_every_identity_and_reach(monkeypatch):
    s, A, tree, cyc, D = solved(monkeypatch)
    ver, n, got = R.verify(tree, cyc, A, D)
    assert ver['origin_errors'] == 0 and ver['max_start_hop_um'] <= 405 and ver['part_edges_not_clean'] == 0
    assert R.ring_verify(s, got) == []
    assert got['b'] - got['a'] == 3 and got['c'] - got['b'] == -2 and got['e'] - got['d'] == 7
    assert len(tree.N) > 3                                              # relays for the 3 mm span
    doc = R.manifest(tree, None, D, cyc, settle=1245)
    assert doc['reset_form'] == 'die_wavefront' and doc['root_settle'] == 1245
    root = next(x for x in doc['stages'] if x['root'])
    assert root['flops'] == 12 and len(root['flop_rects_um']) == 12     # 11 count bits + start, not HEAD's SETTLE 88
    assert all(x['reset_source']['wavefront'] and x['reset_source']['net'].startswith('rstw_a_rst_o_')
               for x in doc['stages'])
    sv = SE.manifest_sv(doc)
    assert 'ot_dp_landing_root #(.SETTLE(1245))' in sv
    assert all(f'assign pst_{q} = ' in sv for q in PINS)
    ns = R.new_sidecar(s, tree, D)
    assert all(ns['count_aligned']['regions'][q]['pad'] == 0 for q in PINS)                  # no strap of a part moves
    assert {q: ns['count_aligned']['regions'][q]['edge_fall'] for q in PINS} == \
        {q: s['count_aligned']['regions'][q]['edge_fall'] for q in PINS}


def test_tree_formula_origins_would_break_the_ring(monkeypatch):
    """the guard is live: solving the same tree for the HEAD W-frame origins breaks the identities"""
    s = side()
    A, _ = R.bound_origins(s)
    ex = [('a', f'rst_o_{i}', (i * 100.0, 5.0), 3) for i in range(41)]
    tree = R.Tree(R.seed_stages(s, PINS), PINS, ex)
    cyc = R.Cycles(dict(TT=arrivals()), {q: bool(s['count_aligned']['regions'][q]['edge_fall']) for q in PINS}, PINS)
    prects = [('grid', 'g', (0, -50, 5000, 50))]
    D, _, _ = R.solve(tree, lambda: R.Placer(prects), cyc, A, [])
    ver, n, got = R.verify(tree, cyc, A, D)
    assert ver['origin_errors'] == 0 and R.ring_verify(s, got) != []


class FakePlan:
    """the two plan calls the wavefront form makes: landing pins and the declared START uses"""
    def __init__(self, uses):
        self.clock = dict(landing_network=dict(start_tree=dict(uses=uses)))
        self.parts = {q: dict(type='t_' + q) for q in PINS}

    def ptype(self, part):
        return dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in', xy_um=list(PINS[part]))])))

    def to_die(self, part, xy):
        return tuple(xy)


def provider(monkeypatch):
    s, A, tree, cyc, D = solved(monkeypatch)
    doc = R.manifest(tree, None, D, cyc, settle=1245)
    uses = [dict(part=q, pin='cland_tstart_in', net='pst_' + q) for q in sorted(PINS)]
    P = FakePlan(uses)
    monkeypatch.setattr(SP.S, 'Plan', lambda raw, path=None: P)
    xy = {(p, q): list(c) for p, q, c, _ in tree.exports}
    monkeypatch.setattr(SP, 'wavefront_pin_rect', lambda P_, part, pin: xy[part, pin] + xy[part, pin])
    monkeypatch.setattr(SP, 'wavefront_nets', lambda P_: dict(tree.reset_nets))
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(uses=uses, open=[]))))
    return P, SP.materialize(raw, doc)['clock']['landing_network']['start_tree']['provider'], doc


def test_materialize_and_check_wavefront_feeds(monkeypatch):
    P, pv, doc = provider(monkeypatch)
    rst = [e for e in pv['edges'] if e.get('signal') == 'reset' and 'part' in e]
    assert rst and all(e['wavefront'] and e['existing'] and e['net'].startswith('rstw_') for e in rst)
    assert SP.check(P, pv)['errors'] == []                              # the declared START uses did not change
    assert SP.check(P, pv)['max_hop_um'] <= 405
    bad = copy.deepcopy(pv)
    next(e for e in bad['edges'] if e.get('wavefront'))['net'] = 'rstw_somewhere_else'
    assert any('differs from the die reset network' in x for x in SP.check(P, bad)['errors'])
    dry = copy.deepcopy(pv)
    victim = next(e for e in dry['edges'] if e.get('signal') == 'reset' and 'part' in e)
    dry['edges'].remove(victim)                                         # a stage with no reset feed never passes
    assert any('without a reset feed' in x for x in SP.check(P, dry)['errors'])
    fake = copy.deepcopy(pv)
    next(e for e in fake['edges'] if e.get('wavefront'))['existing'] = False
    assert any('existing die reset net' in x for x in SP.check(P, fake)['errors'])


def test_route_binds_stage_reset_to_the_reset_wire(monkeypatch):
    P, pv, doc = provider(monkeypatch)
    pins = {(q, 'cland_tstart_in'): {'dir': 'in'} for q in PINS}
    joined = []
    edges, anchors = LR._start_provider(P, pv, pins, lambda a, b: joined.append((a, b)))
    stage = {n['id'] for n in pv['nodes']}
    assert len(anchors) == len(stage)
    wires = {inst: a['reset_wires']['rst_i'] for inst, a in anchors.items() if 'reset_wires' in a}
    fed = {e['dst_stage'] for e in pv['edges'] if e.get('wavefront')}
    assert set(wires) == {'u_st_' + i for i in fed} and all(w.startswith('rstw_') for w in wires.values())
    assert not any('rst_o_' in str(a) + str(b) for a, b in joined)      # never a second net on a wavefront output pin
    driven = {b for a, b in joined if b[1] == 'cland_tstart_in'}
    assert driven == {(q, 'cland_tstart_in') for q in PINS}             # every START input has its stage driver


def test_cli_modes_are_opt_in():
    assert R.SETTLE == 88                                               # HEAD default untouched
    with pytest.raises(SystemExit):
        R.main(['resolve', '--plan', 'x', '--sidecar', 'y', '--arr', 'TT=z', '--out', 'o', '--origins', 'nope'])


def one_stage(exports):
    st = dict(stages=[dict(id='s0', region='st:h', parent=None, root=True, rect_um=[1997.84, 0.0, 2002.16, 0.27])],
              die_outputs=[dict(stage='s0', dst_part='a')])
    tree = R.Tree(st, {'a': (2000.0, 0.0)}, exports)
    n = tree.N['st:h']
    n.rect, n.sites = [1997.84, 0.0, 2002.16, 0.27], dict(flops=[], bay_type=None)
    return tree, n


def test_reset_feed_goes_round_a_blocked_field():
    """S81 solve1 12-22: 'no reset relay site' when the straight line from the nearest wavefront output to the stage
    crosses a hard-core field.  The next output around the stage is taken instead; nothing is reported as fed when no
    chain is legal."""
    A, B = ('p', 'A', (1200.0, 0.0), 5), ('p', 'B', (2000.0, 1000.0), 9)
    field = lambda p: not (1350.0 < p[0] < 1850.0)                      # 500 um wide: no relay site near x = 1600
    prects = [('grid', 'g', (0, -2000, 5000, 2000))]
    tree, n = one_stage([A, B])
    assert R.reset_chain(n, A, R.Placer(prects, legal=field), 405.0, 240.0) is None
    pl = R.Placer(prects, legal=field)
    rows = R.reset_feed(tree, pl)
    assert n.reset == ('p', 'B', 9) and len(n.rrel) == 2 and rows[0]['relays'] == 2
    assert all(pl.hit(r['rect_um']) for r in n.rrel)                    # the relay sites are taken
    hops = [R.hop([2000.0, 1000.0] * 2, n.rrel[0]['rect_um']), R.hop(n.rrel[0]['rect_um'], n.rrel[1]['rect_um']),
            R.hop(n.rrel[1]['rect_um'], n.rect)]
    assert max(hops) <= 405.0
    tree, n = one_stage([A, B])                                          # open field: the nearest output, as before
    R.reset_feed(tree, R.Placer(prects))
    assert n.reset == ('p', 'A', 5) and len(n.rrel) == 2             # 798 um at 397 um per hop
    tree, n = one_stage([A])
    with pytest.raises(R.ResolveError, match='no reset relay site'):
        R.reset_feed(tree, R.Placer(prects, legal=field))


def test_clock_leaves_bound_the_sites():
    """S81 kit 2 (12-22) failed in die_owned.attach_late after 50 min: a stage 472 um from the nearest clock leaf.  The
    resolver takes the kit's tree and treats a point beyond the limit as no site; a manifest that still has one is named."""
    tree = dict(nodes={'0': dict(x=0.0, y=0.0, kids=[1, 2]), '1': dict(x=100.0, y=0.0, kids=[]),
                       '2': dict(x=3000.0, y=0.0, kids=[]), '3': dict(x=9000.0, y=0.0, kids=[])},
                taps=[dict(node=1, part='a', tap='clk', xy=[100, 0]), dict(node=2, part='b', tap='clk', xy=[3000, 0]),
                      dict(node=0, part='c', tap='clk', xy=[0, 0])])
    L = R.ClockLeaves(tree, 350.0)
    assert L.count == 2                               # node 0 has kids, node 3 drives no tap: neither is a leaf
    assert L.near((440.0, 5.0)) and not L.near((460.0, 5.0)) and not L.near((9000.0, 0.0))
    assert L.dist((3100.0, 50.0)) == 150.0
    doc = dict(stages=[dict(id='s0', clock_pin_xy_um=[300.0, 0.0], reset_relays=[dict(id='s0_rr1', rect_um=[1500.0, 0.0, 1501.08, 0.27])]),
                       dict(id='s1', clock_pin_xy_um=[2000.0, 0.0])])
    assert L.far(doc) == [('s0_rr1', float('inf')), ('s1', float('inf'))]
    doc['stages'][1]['clock_pin_xy_um'] = [2700.0, 0.0]
    doc['stages'][0]['reset_relays'][0]['rect_um'][0] = 480.0
    assert L.far(doc) == [('s0_rr1', 380.0)]
    with pytest.raises(R.ResolveError, match='no leaf node'):
        R.ClockLeaves(dict(nodes={'0': dict(x=0, y=0, kids=[])}, taps=[]), 350.0)
    # the placer with the leaf bound refuses a site an unbound placer takes
    prects = [('grid', 'g', (0, -2000, 5000, 2000))]
    assert R.Placer(prects).place((1500.0, 0.0), 1) is not None
    assert R.Placer(prects, legal=L.near).place((1500.0, 0.0), 1) is None
