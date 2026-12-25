#!/usr/bin/env python3
"""NETPIPE unit tests (stdlib; pytest style, also python3 test_netpipe.py).  Fixtures reuse the autoclose test builder."""
import copy, filecmp, json, os, random, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'die_plan'))
import netpipe as np_
import autoclose as ac
from test_autoclose import Bld, gate, flop, mini_sta, sim

ENV = dict(NP_LANE_MODE='off', NP_WIN_PS='0')
def solve(g, period, layers=(), env=ENV, pj=None):
    pj = pj or mini_sta(g, period)
    return np_.solve_layer(g, pj, np_.ac_state(list(layers)), len(layers) + 1, env=env)

@np_.np_names
def apply_names(g, layer):
    """python twin of netpipe.tcl np_apply on the graph"""
    nm = {n['name']: n['id'] for n in g['nodes']}; nets = {n['name']: n for n in g['nets']}
    cuts = [dict(net=nets[c['net']]['id'], t_sinks=[[nm[s[0]], s[1]] for s in c['sinks']], clk_net=nets[c['clk_net']]['id'],
                 x=c['x'], y=c['y'], stages=c['stages']) for c in layer['cuts']]
    return ac.apply_graph(g, dict(iter=layer['layer'], cuts=cuts))

def word(clk_extra=False):
    """4-bit word, two reconvergent branches, flop -> logic -> flop"""
    b = Bld(); clk = b.node('clk', 'in')
    for i in range(4):
        x = b.node('d[%d]' % i, 'in'); a = flop(b, 'a%d' % i, x, clk)
        p = gate(b, 'p%d' % i, 'buf', [a], 100); p2 = gate(b, 'pp%d' % i, 'buf', [p], 100)
        s = gate(b, 's%d' % i, 'buf', [a], 40)
        j = gate(b, 'j%d' % i, 'xor', [p2, s], 100); z = flop(b, 'z%d' % i, j, clk)
        o = b.node('q[%d]' % i, 'out'); b.conn(z, o, 'I')
    if clk_extra: pass
    return b, b.g()

def test_word_cut_shifts_all_bits_and_reconvergence():
    _, g = word()
    layer, eco = solve(g, 385)
    assert layer['cuts'] and not layer['dropped']
    g1 = apply_names(g, layer)
    cert, lag, st = np_.lag_report(g, g1, [layer])
    assert cert['verdict'] == 'PASS', cert
    assert lag == {'q': 1}, lag                          # every bit of the word, both branches
    r = random.Random(1); T = 60; stim = {'d[%d]' % i: [r.randint(0, 1) for _ in range(T)] for i in range(4)}
    a = sim(g, stim, T); b = sim(g1, stim, T)
    assert all(b['q'][t] == a['q'][t - 1] for t in range(10, T))
    assert np_.check_clocks(g1) == []
    lj = np_.lag_json(g, lag, cert, [layer], 't', 'x')
    assert {p['port']: p['lag_cycles'] for p in lj['ports']} == {'clk': 0, 'd': 0, 'q': 1}
    assert lj['bundles'] and np_.pending_json([layer], lj, 't')['equivalence'] == 'PENDING'

def test_loop_refused():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in')
    q1 = b.node('q1', 'seq'); q2 = b.node('q2', 'seq')
    a = b.node('a', 'comb', fn='and', d=90); b.conn(x, a, 'A'); b.conn(q2, a, 'B')
    a2 = b.node('a2', 'comb', fn='buf', d=90); b.conn(a, a2, 'A'); b.conn(a2, q1, 'D')
    xr = b.node('xr', 'comb', fn='xor', d=40); b.conn(q1, xr, 'A'); b.conn(x, xr, 'B'); b.conn(xr, q2, 'D')
    for f in (q1, q2): b.conn(clk, f, 'CK', 'clk')
    o = b.node('o[0]', 'out'); b.conn(q2, o, 'I'); g = b.g()
    layer, eco = solve(g, 245)
    loop_nets = {'q1_o', 'q2_o', 'a_o', 'a2_o', 'xr_o'}
    assert not loop_nets & {c['net'] for c in layer['cuts']}
    assert layer['loop_bound']
    res = np_.residue(g, mini_sta(g, 245), 0, [layer])
    assert any(e['class'] == 'LOOP' for e in res['entries']), res

def test_clock_net_never_cut():
    b = Bld(); clk = b.node('clk', 'in'); cb = gate(b, 'cb', 'buf', [clk], 100)     # clock buffer
    x = b.node('x', 'in'); a = flop(b, 'a', x, cb)
    g1_ = gate(b, 'g1', 'buf', [cb], 150)                                            # the clock also used as data
    j = gate(b, 'j', 'xor', [a, g1_], 150); z = flop(b, 'z', j, cb)
    o = b.node('o[0]', 'out'); b.conn(z, o, 'I'); g = b.g()
    for s in [s for n in g['nets'] if n['name'] == 'clk_o' for s in n['sinks']]: s[2] = 'clk'
    names, clknets = np_.protected_nets(g)
    assert {'clk_o', 'cb_o'} <= names and {'clk_o', 'cb_o'} <= clknets, names
    nm = {n['name']: n['id'] for n in g['nodes']}; net = {n['name']: n['id'] for n in g['nets']}
    def path(chain, arr, slack):                                     # chain of instance names, last = capture
        pts = [dict(node=nm[c], net=net[c + '_o'], arr=t, x=0, y=0) for c, t in zip(chain[:-1], arr)]
        pts.append(dict(node=nm[chain[-1]], net=-1, arr=arr[-1], x=0, y=0))
        return dict(slack=slack, start=pts[0]['node'], end=pts[-1]['node'], launch_clk=0, capture_clk=0, points=pts)
    # failing paths whose cheapest cut would be on the clock net / clock buffer net, and a normal data path
    pj = dict(period_ps=330, target_ps=0, paths=[path(['cb', 'g1', 'j', 'z'], [100, 250, 400, 400], -85),
                                                 path(['a', 'j', 'z'], [60, 400, 400], -85)])
    layer, _ = solve(g, 330, pj=pj)
    assert layer['cuts'] and not clknets & {c['net'] for c in layer['cuts']}, layer
    assert all(not any(s[1] == 'CK' for s in c['sinks']) for c in layer['cuts'])

def test_reset_sync_internals_protected():
    b = Bld(); clk = b.node('clk', 'in'); r = b.node('rst', 'in')
    s1 = flop(b, 'u_x.reset_sync_a', r, clk); s2 = flop(b, 'u_x.reset_pipe_b', s1, clk)
    o = b.node('o[0]', 'out'); b.conn(s2, o, 'I')
    names = np_.protected_nets(b.g())[0]
    assert {'u_x.reset_sync_a_o', 'u_x.reset_pipe_b_o'} <= names

def test_bad_clock_detected():
    _, g = word()
    layer, _ = solve(g, 385); g1 = apply_names(g, layer)
    other = len(g1['nodes']); g1['nodes'].append(dict(id=other, name='clk2', kind='in', master='PORT', x=0, y=0))
    ck = next(n for n in g1['nets'] if n['name'] == 'clk_o')
    f = next(n['id'] for n in g1['nodes'] if n['name'].startswith('np_'))
    ck['sinks'] = [s for s in ck['sinks'] if s[0] != f]
    g1['nets'].append(dict(id=len(g1['nets']), name='clk2_o', drv=[other, 'Q'], sinks=[[f, 'CK', 'clk']]))
    assert np_.check_clocks(g1)

def test_flops_added_counts_flops_and_cert_without_cut():
    _, g = word()
    layer, eco = solve(g, 385)
    assert eco['stats']['flops_added'] == sum(c.get('stages', 1) for c in eco['cuts'])
    assert np_.lag_report(g, g, [])[0]['verdict'] == 'PASS-NOCHANGE'
    d = tempfile.mkdtemp(); p = os.path.join(d, 'g.json'); json.dump(g, open(p, 'w'))
    assert ac.main(['cert', p, p, os.path.join(d, 'absent_state.json')]) == 0

def test_cert_auto_lane_entries_are_informational():
    _, g = word()
    nm = {n['name']: n['id'] for n in g['nodes']}
    lane = dict(src=dict(inst='a0', bus='Q'), dst=dict(inst='z0', bus='D'), n=1, declared=False)
    st = dict(iter=2, lag={}, core_port_lag={}, opts=ac.mkopts(), lane_lag=[lane, dict(lane)], inserts=[], iters=[])
    ok, msg = ac.cert(g, g, st); assert ok, msg                       # auto entries never fail the certificate
    st['lane_lag'] = [dict(lane, declared=True)]
    ok, msg = ac.cert(g, g, st); assert not ok and '0 registers per bit, declared n=1' in msg, msg   # a declared lane still must match

def test_iter_measured_pairs_scaled_and_cut():
    _, g = word()
    pj = mini_sta(g, 600)
    assert not pj['paths']                              # passes in the placed frame
    meas = mini_sta(g, 385)                             # fails in the later frame
    pairs = np_.measured_pairs(g, meas, 0)
    assert len(pairs) == 4 and pairs[0]['start'][0].startswith('a')
    args, miss = np_.report_args(g, pairs)
    assert len(args) == 4 and not miss and '-through [get_pins {a' in args[0]
    cur = mini_sta(g, 385); cur = dict(cur, period_ps=600)
    for p in cur['paths']: p['slack'] += 215
    scaled = np_.scale_paths(g, cur, pairs, 0)
    assert scaled['matched'] == 4
    for p, q in zip(scaled['paths'], meas['paths']): assert abs(p['slack'] - q['slack']) < 1e-6
    layer, _ = solve(g, 600, pj=scaled)
    assert layer['cuts']

def test_report_arg_names_escaped_once():
    assert np_._esc('u.r\\[1\\]\\[443\\]$_DFF_P_') == 'u.r\\[1\\]\\[443\\]$_DFF_P_'
    assert np_._esc('bc_o01[3]') == 'bc_o01\\[3\\]'

def test_iter_forced_by_measurement_when_placed_frame_has_no_path():
    _, g = word()
    meas = mini_sta(g, 385); pairs = np_.measured_pairs(g, meas, 0)
    scaled = np_.scale_paths(g, dict(period_ps=833, paths=[]), pairs, 0)      # placed frame reports nothing
    assert scaled['synthesized'] == 4 and scaled['matched'] == 0
    assert all(p['slack'] < 0 for p in scaled['paths'])
    layer, _ = solve(g, 833, pj=scaled)
    assert layer['cuts'], layer
    assert np_.lag_report(g, apply_names(g, layer), [layer])[0]['verdict'] == 'PASS'

def test_iter_stacks_layers_and_state():
    _, g = word()
    l1, _ = solve(g, 385); g1 = apply_names(g, l1)
    l2, _ = solve(g1, 300, layers=[l1]); assert l2['cuts'] and l2['layer'] == 2
    assert all(c['name'].startswith('np_2_') for c in l2['cuts'])
    g2 = apply_names(g1, l2)
    cert, lag, st = np_.lag_report(g, g2, [l1, l2])
    assert cert['verdict'] == 'PASS' and lag['q'] == 2, (cert, lag)

def test_request_filter_and_response():
    _, g = word()
    req = dict(die='QC', type='t', requests=[dict(id='r1', bundle=dict(name='a', bits=1, **{'from': dict(inst='nomatch'), 'to': dict(inst='nomatch')}))])
    assert np_.filter_paths(g, mini_sta(g, 385), req)['paths'] == []
    req['requests'][0]['bundle'].update({'from': dict(inst='a0'), 'to': dict(inst='z0')})
    layer, _ = np_.solve_layer(g, mini_sta(g, 385), None, 1, env=ENV, request=req)
    assert layer['cuts']
    resp = np_.cut_response(req, [layer], dict(entries=[]))
    assert resp['schema'] == 'autoloop.cut_response.v1' and resp['results'][0]['status'] in ('APPLIED', 'WIDENED')

def test_pre_paths_long_macro_hop():
    nodes = [dict(id=0, name='m0', kind='macro', master='M', x=0, y=0), dict(id=1, name='m1', kind='macro', master='M', x=1000, y=0),
             dict(id=2, name='m2', kind='macro', master='M', x=100, y=0), dict(id=3, name='clk', kind='in', master='PORT', x=0, y=0)]
    nets = [dict(id=0, name='far', drv=[0, 'q'], sinks=[[1, 'd', 'data']]), dict(id=1, name='near', drv=[0, 'r'], sinks=[[2, 'd', 'data']]),
            dict(id=2, name='clk', drv=[3, 'Q'], sinks=[[0, 'clk', 'clk'], [1, 'clk', 'clk'], [2, 'clk', 'clk']])]
    g = dict(nodes=nodes, nets=nets)
    pj = np_.pre_paths(g)
    assert [p['need'] for p in pj['paths']] == [2], pj        # 1000 um: ceil(1000/405) - 1
    layer, _ = np_.solve_layer(g, pj, None, 1, env=dict(ENV, NP_MODE='pre'))
    assert [c['net'] for c in layer['cuts']] == ['far'] and layer['cuts'][0]['clk_net'] == 'clk'
    assert abs(layer['cuts'][0]['x'] - 1000 / 3) < 1
    # the inserted stages count towards the need and are never positions: need 2 -> 1 -> 0
    g1 = apply_names(g, layer); pj1 = np_.pre_paths(g1)
    assert [p['need'] for p in pj1['paths']] == [1]
    l2, _ = np_.solve_layer(g1, pj1, np_.ac_state([layer]), 2, env=dict(ENV, NP_MODE='pre'))
    assert l2['cuts'] and np_.pre_paths(apply_names(g1, l2))['paths'] == []
    # strap ports are static: not staged
    g['nodes'][0] = dict(id=0, name='strap_id[0]', kind='in', master='PORT', x=0, y=0)
    assert np_.pre_paths(dict(nodes=g['nodes'], nets=[g['nets'][0]]))['paths'] == []

def test_no_failing_path_leaves_db_byte_identical():
    d = tempfile.mkdtemp(); kit = os.path.join(d, 'kit'); out = os.path.join(d, 'out'); os.makedirs(out); os.makedirs(kit)
    db = os.path.join(d, '3_place.odb'); open(db, 'wb').write(os.urandom(4096))
    _, g = word()
    pj = mini_sta(g, 800); assert not pj['paths']
    layer, _ = solve(g, 800, pj=pj); assert not layer['cuts']
    json.dump(g, open(os.path.join(out, 'graph_0.json'), 'w')); json.dump(dict(pj, wns=10, tns=0), open(os.path.join(out, 'paths_0.json'), 'w'))
    rc = np_.finish(kit, 'post', out, 't', db, np_.sha_file(db), -42, 0, 'test', None, [], None, None)
    assert rc == 0 and filecmp.cmp(db, os.path.join(out, 'netpipe.odb'), shallow=False)
    rep = json.load(open(os.path.join(out, 'netpipe_report.json')))
    assert rep['changed'] is False and rep['flops_added'] == 0 and json.load(open(os.path.join(out, 'cert.json')))['verdict'] == 'PASS-NOCHANGE'

def test_accept_on_guarded_target():
    a = dict(paths=[dict(slack=-100), dict(slack=30)])
    assert np_.better(a, dict(paths=[dict(slack=-100), dict(slack=60)]), 58)      # worst unchanged, one path now meets the guard
    assert np_.better(a, dict(paths=[dict(slack=-100), dict(slack=40)]), 58)      # less deficit
    assert not np_.better(a, dict(paths=[dict(slack=-100), dict(slack=30)]), 58)

def test_hold_delay_nets_not_cut():
    _, g = word()
    for n in g['nodes']:
        if n['name'].startswith(('p0', 'p1', 'p2', 'p3', 'pp')): n['name'] = 'u_dly.' + n['name']
    assert {'p0_o', 'pp0_o'} <= np_.hold_nets(g)
    layer, _ = solve(g, 385)
    assert not {c['net'] for c in layer['cuts']} & np_.hold_nets(g)

def test_kit_pad_chain_never_split_upstream():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in'); a = flop(b, 'a', x, clk)
    d = gate(b, 'drv', 'buf', [a], 100)
    p1 = gate(b, 'u_r8b_strap_r8pad_u_t_1_n_a_in', 'buf', [d], 300); p2 = gate(b, 'u_r8b_strap_r8pad_u_t_1_n_a_in2', 'buf', [p1], 300)
    z = flop(b, 'z', p2, clk); o = b.node('q[0]', 'out'); b.conn(z, o, 'I'); g = b.g()
    assert {'drv_o', 'u_r8b_strap_r8pad_u_t_1_n_a_in_o'} <= np_.hold_nets(g)

def test_macro_clock_without_prects_latency_not_cut():
    nodes = [dict(id=0, name='core', kind='macro', master='M', x=0, y=0), dict(id=1, name='f', kind='seq', master='DFFHQNx2', x=900, y=0),
             dict(id=2, name='clk_c0', kind='in', master='PORT', x=0, y=0), dict(id=3, name='clk', kind='in', master='PORT', x=0, y=0)]
    nets = [dict(id=0, name='q', drv=[0, 'q'], sinks=[[1, 'D', 'data']]), dict(id=1, name='clk_c0', drv=[2, 'Q'], sinks=[[0, 'clk', 'clk']]),
            dict(id=2, name='clk', drv=[3, 'Q'], sinks=[[1, 'CLK', 'clk']])]
    g = dict(nodes=nodes, nets=nets)
    path = dict(slack=-200, start=0, end=1, launch_clk=0, capture_clk=250, points=[dict(node=0, net=0, arr=60, x=0, y=0), dict(node=1, net=-1, arr=900, x=900, y=0)])
    pj = dict(period_ps=833, target_ps=0, ideal_clocks=True, paths=[path])
    assert np_.frame_artefacts(g, pj) == ([0], ['clk_c0'])
    layer, _ = np_.solve_layer(g, pj, None, 1, env=dict(ENV, NP_MODE='post'))
    assert not layer['cuts'] and layer['frame_paths'] == 1
    res = np_.residue(g, pj, -42, [])
    assert res['entries'][0]['class'] == 'CLK-LATENCY-FRAME' and 'CTS' in res['entries'][0]['construct']

def reset_relay():
    """async reset of the capture flops comes through a relay chain whose names no regex matches"""
    b = Bld(); clk = b.node('clk', 'in'); pr = b.node('por_i', 'in')
    k0 = flop(b, 'kk0', pr, clk); i0 = gate(b, 'ki', 'not', [k0], 150); k1 = flop(b, 'kk1', i0, clk)
    w = gate(b, 'kw', 'buf', [k1], 150); w2 = gate(b, 'kw2', 'buf', [w], 150)
    for i in range(3):
        x = b.node('d[%d]' % i, 'in'); a = flop(b, 'a%d' % i, x, clk)
        p = gate(b, 'p%d' % i, 'buf', [a], 150); p2 = gate(b, 'pp%d' % i, 'buf', [p], 150); z = flop(b, 'z%d' % i, p2, clk)
        b.conn(w2, z, 'RESETN', 'areset')
        o = b.node('q[%d]' % i, 'out'); b.conn(z, o, 'I')
    return b.g()

def test_async_reset_relay_chain_never_cut():
    g = reset_relay()
    chain = {'por_i_o', 'kk0_o', 'ki_o', 'kk1_o', 'kw_o', 'kw2_o'}
    assert not any(re.search(np_.RESET_RE, n) for n in chain)
    cls = {}; names, _ = np_.protected_nets(g, classes=cls)
    assert chain <= names and cls['async_reset_cone'] == 6, (sorted(names), cls)
    assert not any(n.startswith(('a0', 'p0', 'pp0')) for n in names)
    nm = {n['name']: n['id'] for n in g['nodes']}; net = {n['name']: n['id'] for n in g['nets']}
    def path(chain_, arr):
        pts = [dict(node=nm[c], net=net[c + '_o'], arr=t, x=0, y=0) for c, t in zip(chain_[:-1], arr)]
        pts.append(dict(node=nm[chain_[-1]], net=-1, arr=arr[-1], x=0, y=0))
        return dict(slack=-100, start=pts[0]['node'], end=pts[-1]['node'], launch_clk=0, capture_clk=0, points=pts)
    pj = dict(period_ps=330, target_ps=0, paths=[path(['kk1', 'kw', 'kw2', 'z0'], [60, 200, 330, 330]),
                                                 path(['a0', 'p0', 'pp0', 'z0'], [60, 200, 330, 330])])
    layer, _ = solve(g, 330, pj=pj)
    cut = {c['net'] for c in layer['cuts']}
    assert cut and not cut & chain, layer
    assert np_.self_check(apply_names(g, layer)) == []
    # a register forced onto the relay net must be caught by the self-check
    bad = dict(layer=1, cuts=[dict(name='x', net='kw_o', drv=['kw', 'Q', 'comb'], sinks=[['kw2', 'A', False]], clk_net='clk_o', x=0, y=0, stages=1)])
    assert np_.self_check(apply_names(g, bad))

def test_reset_names_and_macro_lib_pins():
    rx = re.compile(np_.RESET_RE)
    for n in ('u_bound.cland_reset_rst_rl_215', 'u_bound.cland_f_rst_rl_44', 'u_bound.cland_reset_rst_n_t36', 'u_cland_collect_rst_root_n', 'rr_t28', 'rst_n', 'x.arstn'):
        assert rx.search(n), n
    for n in ('u_x.first', 'burst_len', 'u_wrstrb'):
        assert not rx.search(n), n
    d = tempfile.mkdtemp(); p = os.path.join(d, 'm_tt.lib')
    open(p, 'w').write('library(l) {\n cell ("M") {\n  pin("clr") {\n   timing() {\n    timing_type : recovery_rising;\n   }\n  }\n  pin("d") {\n  }\n }\n}\n')
    ap = np_.lib_async_pins([p]); assert ap == {'M': {'clr'}}
    nodes = [dict(id=0, name='s', kind='in', master='PORT'), dict(id=1, name='m', kind='macro', master='M')]
    g = dict(nodes=nodes, nets=[dict(id=0, name='zz', drv=[0, 'Q'], sinks=[[1, 'clr', 'data']])])
    assert np_.protected_nets(g, async_pins=ap)[0] == {'zz'}

if __name__ == '__main__':
    fails = 0
    for k, f in sorted(globals().items()):
        if k.startswith('test_'):
            try: f(); print('PASS', k)
            except Exception as e:
                import traceback; traceback.print_exc(); fails += 1; print('FAIL', k)
    sys.exit(1 if fails else 0)
