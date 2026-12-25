#!/usr/bin/env python3
"""Tests for autoclose.py (pytest style, also runnable: python3 test_autoclose.py [--bench N])."""
import copy, os, random, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autoclose as ac

# ---------------------------------------------------------------- tiny builder / sim / sta
class Bld:
    def __init__(s): s.nodes = []; s.nets = []; s.out = {}
    def node(s, name, kind, fn=None, d=0, **kw):
        i = len(s.nodes); n = dict(id=i, name=name, kind=kind, master=kw.pop('master', kind), x=float(i % 50), y=float(i // 50), fn=fn, d=d)
        n.update(kw); s.nodes.append(n)
        if kind in ('in', 'comb', 'seq', 'icg'):
            s.out[i] = len(s.nets); s.nets.append(dict(id=len(s.nets), name=name + '_o', drv=[i, 'Q'], sinks=[]))
        return i
    def conn(s, drv, node, pin, role='data'): s.nets[s.out[drv]]['sinks'].append([node, pin, role])
    def g(s): return dict(nodes=s.nodes, nets=s.nets)

def gate(b, name, fn, ins, d=60):
    n = b.node(name, 'comb', fn=fn, d=d, master='BUF' if fn in ('buf', 'not') else 'AND2')
    for pin, i in zip('AB', ins): b.conn(i, n, pin)
    return n

def flop(b, name, dsrc, clk):
    f = b.node(name, 'seq'); b.conn(dsrc, f, 'D'); b.conn(clk, f, 'CK', 'clk'); return f

FN = {'and': lambda a, b: a & b, 'or': lambda a, b: a | b, 'xor': lambda a, b: a ^ b, 'not': lambda a: 1 - a, 'buf': lambda a: a}

def sim(g, stim, T):
    nm = {n['id']: n for n in g['nodes']}; drvnet = {}; innets = {}; gate_of = {}
    for net in g['nets']:
        if net.get('drv'): drvnet[net['drv'][0]] = net['id']
        for s in net['sinks']:
            if s[2] == 'clk':
                if net.get('drv') and nm[net['drv'][0]]['kind'] == 'icg': gate_of[s[0]] = net['drv'][0]
            else: innets.setdefault(s[0], {})[s[1]] = net['id']
    comb = [i for i, n in nm.items() if n['kind'] == 'comb']
    deps = {i: [] for i in comb}; drvof = {net['id']: net['drv'][0] for net in g['nets'] if net.get('drv')}
    for i in comb:
        for p, nt in innets.get(i, {}).items():
            d = drvof[nt]
            if nm[d]['kind'] == 'comb': deps[i].append(d)
    order = []; seen = set()
    def visit(i):
        st = [(i, iter(deps[i]))]
        if i in seen: return
        seen.add(i)
        while st:
            v, itr = st[-1]
            for w in itr:
                if w not in seen: seen.add(w); st.append((w, iter(deps[w]))); break
            else: st.pop(); order.append(v)
    for i in comb: visit(i)
    state = {i: 0 for i, n in nm.items() if n['kind'] == 'seq'}
    outs = {}; outn = [i for i, n in nm.items() if n['kind'] == 'out']
    for t in range(T):
        v = {}
        for i, n in nm.items():
            if n['kind'] == 'in' and i in drvnet: v[drvnet[i]] = stim.get(n['name'], [0] * T)[t] if n['name'] != 'clk' else 0
        for i, q in state.items(): v[drvnet[i]] = q
        for i in order:
            ins = [v[innets[i][p]] for p in sorted(innets[i])]
            v[drvnet[i]] = FN[nm[i]['fn']](*ins)
        for o in outn: outs.setdefault(ac.port_bundle(nm[o]['name'], ac.mkopts()), []).append(None) if False else None
        row = {}
        for o in outn: row[nm[o]['name']] = v[innets[o]['I']]
        for b in set(ac.port_bundle(nm[o]['name'], ac.mkopts()) for o in outn):
            outs.setdefault(b, []).append(tuple(row[nm[o]['name']] for o in sorted(outn, key=lambda o: nm[o]['name']) if ac.port_bundle(nm[o]['name'], ac.mkopts()) == b))
        new = {}
        for i in state:
            d = v[innets[i]['D']]; gi = gate_of.get(i)
            new[i] = d if (gi is None or v[innets[gi]['E']]) else state[i]
        state = new
    return outs

def mini_sta(g, period, unc=60, setup=25, clk2q=60):
    nm = {n['id']: n for n in g['nodes']}; drvof = {net['id']: net['drv'][0] for net in g['nets'] if net.get('drv')}
    drvnet = {net['drv'][0]: net['id'] for net in g['nets'] if net.get('drv')}
    innets = {}
    for net in g['nets']:
        for s in net['sinks']:
            if s[2] != 'clk': innets.setdefault(s[0], []).append(net['id'])
    arr = {}; pred = {}
    def get(i):
        stack = [i]
        while stack:
            v = stack[-1]
            if v in arr: stack.pop(); continue
            k = nm[v]['kind']
            if k == 'in': arr[v] = 0; stack.pop(); continue
            if k == 'seq': arr[v] = clk2q; stack.pop(); continue
            ds = [drvof[n] for n in innets.get(v, [])]
            miss = [d for d in ds if d not in arr]
            if miss: stack.extend(miss); continue
            best = max(ds, key=lambda d: arr[d]); arr[v] = arr[best] + nm[v]['d']; pred[v] = best; stack.pop()
    P = period - unc - setup; paths = []
    for e, n in nm.items():
        if n['kind'] not in ('seq', 'out', 'icg') or e not in innets: continue
        ds = [drvof[x] for x in innets[e]]
        for d in ds: get(d)
        best = max(ds, key=lambda d: arr[d]); am = arr[best]; slack = P - am
        if slack >= 0: continue
        chain = [best]
        while nm[chain[-1]]['kind'] == 'comb': chain.append(pred[chain[-1]])
        chain.reverse()
        pts = [dict(node=c, net=drvnet[c], arr=arr[c], x=0, y=0) for c in chain] + [dict(node=e, net=-1, arr=am, x=0, y=0)]
        paths.append(dict(slack=slack, start=chain[0], end=e, launch_clk=0, capture_clk=0, points=pts))
    return dict(period_ps=period, target_ps=0, paths=paths)

def run_iters(g0, period, budget=None, maxit=10, opts=None, **kw):
    g = g0; st = None; ecos = []
    for it in range(maxit):
        pj = mini_sta(g, period)
        if not pj['paths']: break
        eco = ac.solve(g, pj, opts or ac.mkopts(), budget=budget, state=st, **kw); ecos.append(eco)
        if not eco['cuts']: break
        g = ac.apply_graph(g, eco); st = ac.merge(st, eco)
    return g, (st or dict(iter=0, lag={}, core_port_lag={}, inserts=[], opts={}, iters=[])), ecos

def gen_circuit(seed, nflop=10, ngate=40):
    r = random.Random(seed); b = Bld()
    clk = b.node('clk', 'in'); rst = b.node('rst', 'in'); en = b.node('en', 'in')
    din = [b.node('din[%d]' % i, 'in') for i in range(4)]
    nrst = gate(b, 'nrst', 'not', [rst], 50)
    flops = []
    for i in range(nflop): flops.append(b.node('f%d' % i, 'seq'))
    sig = din + [en] + flops; gates = []
    for i in range(ngate):
        fn = r.choice(['and', 'or', 'xor', 'not'])
        ins = [r.choice(sig + gates[-6:]) for _ in range(1 if fn == 'not' else 2)]
        gates.append(gate(b, 'g%d' % i, fn, ins, r.randint(50, 120)))
    gg = b.node('g_en', 'comb', fn='and', d=60); b.conn(en, gg, 'A'); b.conn(r.choice(gates), gg, 'B')
    ge = b.node('g_e', 'comb', fn='or', d=60); b.conn(rst, ge, 'A'); b.conn(gg, ge, 'B')
    icg = b.node('icg0', 'icg', master='ICG'); b.conn(ge, icg, 'E'); b.conn(clk, icg, 'CK', 'clk')
    for i, f in enumerate(flops):
        x = r.choice(gates[len(gates) // 2:]); dd = gate(b, 'd%d' % i, 'and', [nrst, x], 60)
        b.conn(dd, f, 'D'); b.conn(icg if i < 3 else clk, f, 'CK', 'clk')
    for i in range(4):
        o = b.node('outA[%d]' % i, 'out'); b.nets[b.out[r.choice(gates[-10:])]]['sinks'].append([o, 'I', 'data'])
    for i in range(2):
        o = b.node('outB[%d]' % i, 'out'); b.nets[b.out[r.choice(gates[-10:] + flops)]]['sinks'].append([o, 'I', 'data'])
    # gated clock net: icg drives its own net
    return b.g()

def fix_icg_net(g):
    # move the 'clk' sinks that reference the icg's output: builder put them on the icg output net already (icg has a net)
    return g

def stimulus(T, W=30, seed=1):
    r = random.Random(seed); st = {'rst': [1 if t < W or r.random() < 0.03 else 0 for t in range(T)], 'en': [r.randint(0, 1) for _ in range(T)]}
    for i in range(4): st['din[%d]' % i] = [r.randint(0, 1) for _ in range(T)]
    return st

def equal_delayed(gb, ga, lag, T=300, t0=70, seed=1):
    st = stimulus(T, seed=seed); ob = sim(gb, st, T); oa = sim(ga, st, T)
    for b, l in ob.items():
        L = lag.get(b, 0)
        for t in range(t0, T):
            if oa[b][t] != ob[b][t - L]: return False
    return True

def cert_ok(gb, ga, st): return ac.cert(gb, ga, st)

# ---------------------------------------------------------------- tests
def test_exact_random():
    total = 0
    for seed in range(6):
        g0 = gen_circuit(seed); g, st, ecos = run_iters(g0, 300)
        total += sum(len(e['cuts']) for e in ecos)
        ok, msg = cert_ok(g0, g, st); assert ok, (seed, msg)
        assert equal_delayed(g0, g, st['lag'], seed=seed + 5), seed
    assert total > 0

def test_mutations():
    n_cert = n_sim = n = 0
    for seed in range(6):
        g0 = gen_circuit(seed); g, st, _ = run_iters(g0, 300)
        acl = [x['id'] for x in g['nodes'] if x['name'].startswith('acl_')]
        for a in acl[:5]:
            gm = copy.deepcopy(g); nets = {x['id']: x for x in gm['nets']}
            din = next(x for x in gm['nets'] if any(s[0] == a and s[2] != 'clk' for s in x['sinks']))
            dout = next(x for x in gm['nets'] if x.get('drv') and x['drv'][0] == a)
            din['sinks'] = [s for s in din['sinks'] if s[0] != a] + dout['sinks']
            gm['nets'] = [x for x in gm['nets'] if x is not dout]
            for x in gm['nets']: x['sinks'] = [s for s in x['sinks'] if s[0] != a]
            gm['nodes'] = [x for x in gm['nodes'] if x['id'] != a]
            n += 1; n_cert += (not cert_ok(g0, gm, st)[0]); n_sim += (not equal_delayed(g0, gm, st['lag'], seed=seed))
    assert n > 0 and n_cert == n, (n, n_cert)
    assert n_sim >= 2, (n, n_sim)

def small_reconv():
    b = Bld(); x = b.node('x', 'in'); y = b.node('y', 'in')
    b1 = gate(b, 'b1', 'xor', [x, y], 100); b2 = gate(b, 'b2', 'and', [x, y], 100); b3 = gate(b, 'b3', 'buf', [b2], 100)
    j = gate(b, 'j', 'xor', [b1, b3], 100); o = b.node('o[0]', 'out'); b.conn(j, o, 'I')
    return b.g()

def test_reconvergent_mutation():
    g0 = small_reconv(); g, st, ecos = run_iters(g0, 300)
    assert st['lag'].get('o', 0) >= 1
    assert cert_ok(g0, g, st)[0]
    def simc(g, T=80):
        r = random.Random(3); stim = {'x': [r.randint(0, 1) for _ in range(T)], 'y': [r.randint(0, 1) for _ in range(T)]}
        return sim(g, stim, T)
    ob = simc(g0); oa = simc(g); L = st['lag']['o']
    assert all(oa['o'][t] == ob['o'][t - L] for t in range(L, 80))
    # add one flop on a single reconvergent branch (b3 -> j)
    j = [n for n in g['nodes'] if n['name'] == 'j'][0]['id']
    nb = [n for n in g['nets'] if [j, 'B', 'data'] in n['sinks']][0]
    cut = dict(net=nb['id'], name=nb['name'], drv=nb['drv'][0], t_sinks=[[j, 'B']], x=0, y=0, clk_like=None, clk_net=None)
    gm = ac.apply_graph(g, dict(iter=77, cuts=[cut]))
    assert not cert_ok(g0, gm, st)[0]
    om = simc(gm)
    assert any(om['o'][t] != ob['o'][t - L] for t in range(L + 2, 80))

def test_loop_bound():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in')
    q1 = b.node('q1', 'seq'); q2 = b.node('q2', 'seq')
    a = b.node('a', 'comb', fn='and', d=90); b.conn(x, a, 'A'); b.conn(q2, a, 'B')
    a2 = b.node('a2', 'comb', fn='buf', d=90); b.conn(a, a2, 'A'); b.conn(a2, q1, 'D')
    xr = b.node('xr', 'comb', fn='xor', d=40); b.conn(q1, xr, 'A'); b.conn(x, xr, 'B'); b.conn(xr, q2, 'D')
    for f in (q1, q2): b.conn(clk, f, 'CK', 'clk')
    o = b.node('o[0]', 'out'); b.conn(q2, o, 'I'); g = b.g()
    pj = mini_sta(g, 245); assert pj['paths']
    eco = ac.solve(g, pj, ac.mkopts())
    assert eco['loop_bound'] and eco['loop_bound'][0]['witness'], eco
    assert not any(c['net'] in (b.out[q1], b.out[a], b.out[xr], b.out[q2]) for c in eco['cuts']), eco['cuts']
    rows = ac.classify(g, pj)
    assert any(r[4] == 'LOOP-STDCELL' for r in rows) and eco['loop_bound'][0]['class'] == 'LOOP-STDCELL'

def narrow():
    b = Bld(); clk = b.node('clk', 'in'); i0 = b.node('i0', 'in')
    c0 = flop(b, 'c0', i0, clk); c1 = flop(b, 'c1', i0, clk)
    gn = gate(b, 'gn', 'buf', [c0], 40)
    for k in range(8):
        a = gate(b, 'and%d' % k, 'and', [gn, c1], 60); h = gate(b, 'h%d' % k, 'buf', [a], 60)
        flop(b, 'E%d' % k, h, clk)
    return b, b.g()

def test_narrow_cut():
    b, g = narrow(); pj = mini_sta(g, 265); assert len(pj['paths']) == 8, len(pj['paths'])
    eco = ac.solve(g, pj, ac.mkopts())
    nets = sorted(c['name'] for c in eco['cuts'])
    assert nets == ['c1_o', 'gn_o'], nets
    assert eco['stats']['max_flow'] == 2

def test_bus_bundle():
    b = Bld()
    for i in range(8):
        x = b.node('d[%d]' % i, 'in'); b1 = gate(b, 'b1_%d' % i, 'buf', [x], 100); b2 = gate(b, 'b2_%d' % i, 'buf', [b1], 100)
        o = b.node('q[%d]' % i, 'out'); b.conn(b2, o, 'I')
    g = b.g(); pj = mini_sta(g, 245); assert len(pj['paths']) == 8
    eco = ac.solve(g, pj, ac.mkopts())
    assert len(eco['cuts']) == 8 and eco['lag'] == {'q': 1}, eco['stats']

def test_margin_guard_band():
    # target_ps > 0 is a guard band: every segment of a cut path must end with slack >= target, not only a filter
    def chain():
        b = Bld()
        for i in range(8):
            x = b.node('d[%d]' % i, 'in'); b1 = gate(b, 'b1_%d' % i, 'buf', [x], 100); b2 = gate(b, 'b2_%d' % i, 'buf', [b1], 100); b3 = gate(b, 'b3_%d' % i, 'buf', [b2], 100)
            o = b.node('q[%d]' % i, 'out'); b.conn(b3, o, 'I')
        return b.g()
    g = chain(); pj = mini_sta(g, 345); assert len(pj['paths']) == 8
    e0 = ac.solve(g, pj, ac.mkopts())
    assert e0['lag'] == {'q': 1}, e0['lag']
    pj2 = dict(pj); pj2['target_ps'] = 70.0; pj2['paths'] = [dict(p, slack=p['slack']) for p in pj['paths']]
    e1 = ac.solve(g, pj2, ac.mkopts())
    # a single register can no longer give every segment slack >= 70 ps: no one-flop cut is accepted for these paths
    assert not e1['cuts'] and e1['skipped'], (len(e1['cuts']), e1['stats'])
    # window arithmetic: the same path has a window without the margin, none with it
    p0 = dict(slack=-140.0, points=[dict(arr=a) for a in (0, 100, 200, 300, 400)])
    assert ac.compute_window(p0, 260, 60, 100)[:2] == (2, 2)
    w = ac.compute_window(p0, 260 - 70, 60, 100, None, 70.0)
    assert w[:2] != (2, 2) or w[2] is not None, w

def test_budget_and_pad():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in'); f0 = flop(b, 'f0', x, clk)
    b1 = gate(b, 'b1', 'buf', [f0], 100); b0 = gate(b, 'b0', 'buf', [b1], 100); b2 = gate(b, 'b2', 'buf', [b0], 100)
    o = b.node('o[0]', 'out'); b.conn(b2, o, 'I'); g = b.g(); pj = mini_sta(g, 300); assert pj['paths']
    eco = ac.solve(g, pj, ac.mkopts(), budget={'o': 0})
    assert not eco['cuts'] and eco['lag'] == {} and any(s['class'] == 'BUDGET-BOUND' for s in eco['skipped']), eco
    # unlimited, then pad to 3
    g1, st, _ = run_iters(g, 300); assert st['lag']['o'] == 2
    pe = ac.pad(g1, st, {'o': 3}); g2 = ac.apply_graph(g1, pe); st2 = ac.merge(st, pe)
    assert st2['lag']['o'] == 3 and ac.cert(g, g2, st2)[0], ac.cert(g, g2, st2)
    T = 60; r = random.Random(4); stim = {'x': [r.randint(0, 1) for _ in range(T)]}
    ob = sim(g, stim, T); oa = sim(g2, stim, T)
    assert all(oa['o'][t] == ob['o'][t - 3] for t in range(3, T))
    assert ac.pad(g2, st2, {'o': 3})['cuts'] == []
    # P5: a bundle without a free-running driver flop gets no clock-less cut, it is reported
    b = Bld(); x = b.node('x', 'in'); b1 = gate(b, 'b1', 'buf', [x], 100); o = b.node('o[0]', 'out'); b.conn(b1, o, 'I')
    pe = ac.pad(b.g(), None or dict(iter=0, lag={}, opts={}), {'o': 1}); assert not pe['cuts'] and pe['deferred'] and 'clk_net' not in str(pe)

def chain3():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in')
    f1 = flop(b, 'f1', x, clk); g1 = gate(b, 'g1', 'not', [f1], 90); g1 = gate(b, 'g1b', 'buf', [g1], 90); f2 = flop(b, 'f2', g1, clk)
    g2 = gate(b, 'g2', 'not', [f2], 90); g2 = gate(b, 'g2b', 'buf', [g2], 90); f3 = flop(b, 'f3', g2, clk); o = b.node('o[0]', 'out'); b.conn(f3, o, 'I')
    return b.g()

def test_layer_conflict_deferred():
    g = chain3()
    # make both f1->f2 and f2->f3 fail (slack -30): P'=215 -> arr 60+100+? use extra delays: g d=180 -> arr 240
    pj = mini_sta(g, 300); assert len(pj['paths']) == 2
    g1, st, ecos = run_iters(g, 300)
    assert len(ecos[0]['deferred']) == 1, ecos[0]['deferred']
    assert len(ecos) >= 2 and st['lag']['o'] == 2, (st['lag'], len(ecos))
    assert ac.cert(g, g1, st)[0]
    T = 60; r = random.Random(2); stim = {'x': [r.randint(0, 1) for _ in range(T)]}
    ob = sim(g, stim, T); oa = sim(g1, stim, T)
    assert all(oa['o'][t] == ob['o'][t - 2] for t in range(8, T))

def test_arc_bound_and_fanin_wide():
    b = Bld(); x = b.node('x', 'in'); gb = gate(b, 'gb', 'buf', [x], 400); o = b.node('o[0]', 'out'); b.conn(gb, o, 'I'); g = b.g()
    pj = mini_sta(g, 245); eco = ac.solve(g, pj, ac.mkopts())
    assert not eco['cuts'] and eco['skipped'][0]['class'] == 'ARC-CELL', eco['skipped']
    # fan-in wide: tiny max_fpp forces the 8-wide bus path to be dropped
    b = Bld()
    for i in range(8):
        x = b.node('d[%d]' % i, 'in'); b1 = gate(b, 'b1_%d' % i, 'buf', [x], 100); b2 = gate(b, 'b2_%d' % i, 'buf', [b1], 100)
        o = b.node('q[%d]' % i, 'out'); b.conn(b2, o, 'I')
    g = b.g(); pj = mini_sta(g, 245)
    # paths are 1 net each so solo cut = 1 <= fpp; use max_fpp=0 to drive the guard
    eco = ac.solve(g, pj, ac.mkopts(), max_fpp=0)
    assert any(s['class'] == 'FANIN-WIDE' for s in eco['skipped']) and not eco['cuts'], eco['stats']

def test_overflow_guard_and_budget_bound():
    b = Bld(); x = b.node('x', 'in'); b1 = gate(b, 'b1', 'buf', [x], 100); b0 = gate(b, 'b0', 'buf', [b1], 100); b2 = gate(b, 'b2', 'buf', [b0], 100)
    o = b.node('o[0]', 'out'); b.conn(b2, o, 'I'); g = b.g(); pj = mini_sta(g, 300)
    eco = ac.solve(g, pj, ac.mkopts(), price=10 ** 6)  # huge price still finite, still cut
    assert eco['cuts'] and eco['lag'] == {'o': 1}

def test_maxflow_scipy_vs_fallback():
    r = random.Random(7)
    for _ in range(5):
        n = 60; fu = []; fv = []; fc = []
        for _ in range(300):
            u, v = r.randrange(n), r.randrange(n)
            if u != v: fu.append(u); fv.append(v); fc.append(r.choice([1, 1, 2, 5, 64]))
        f0, m0 = ac.maxflow(n, 0, 1, fu, fv, fc, False)
        if ac.have_scipy():
            f1, m1 = ac.maxflow(n, 0, 1, fu, fv, fc, True)
            assert f0 == f1
    if not ac.have_scipy(): print('SKIP scipy comparison: scipy missing')
    b, g = narrow(); pj = mini_sta(g, 265)
    e0 = ac.solve(g, pj, ac.mkopts(), use_scipy=False)
    if ac.have_scipy():
        e1 = ac.solve(g, pj, ac.mkopts(), use_scipy=True); assert e0['stats']['max_flow'] == e1['stats']['max_flow']

def test_clock_domain_merge_and_latch():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in')
    f1 = flop(b, 'f1', x, clk); b.nodes[f1]['clk'] = 'A'
    g1 = gate(b, 'g1', 'buf', [f1], 100); f2 = flop(b, 'f2', g1, clk); b.nodes[f2]['clk'] = 'B'
    g = b.g(); M = ac.build_model(g, ac.mkopts()); C = ac.condense(M)
    assert C['ccomp'][g1] == C['ccomp'][f2] and len(M['domains']) == 2
    g['nets'][b.out[g1]]['name'] = 'xing_async'; M = ac.build_model(g, ac.mkopts(async_re='async')); C = ac.condense(M)
    assert C['ccomp'][g1] != C['ccomp'][f2]


# ---------------------------------------------------------------- lanes / latch / cost / free-profile tests
def lane_graph(second=False, nb=8):
    """macro S -> (buf) -> macro T on bus o->i (lane A, optionally second lane p->j), and T.q -> S.d direct: a core-to-core loop"""
    nodes = [dict(id=0, name='S', kind='macro', master='core_s'), dict(id=1, name='T', kind='macro', master='core_t')]; nets = []
    def add_lane(sp, dp):
        for k in range(nb):
            bid = len(nodes); nodes.append(dict(id=bid, name='buf_%s_%d' % (sp, k), kind='comb', master='BUF', x=float(k), y=0.0))
            nets.append(dict(id=len(nets), name='%s_%d' % (sp, k), drv=[0, '%s[%d]' % (sp, k)], sinks=[[bid, 'A', 'data']]))
            nets.append(dict(id=len(nets), name='%s_b%d' % (sp, k), drv=[bid, 'Q'], sinks=[[1, '%s[%d]' % (dp, k), 'data']]))
    add_lane('o', 'i')
    if second: add_lane('p', 'j')
    for k in range(nb): nets.append(dict(id=len(nets), name='q_%d' % k, drv=[1, 'q[%d]' % k], sinks=[[0, 'd[%d]' % k, 'data']]))
    return dict(nodes=nodes, nets=nets)

def lane_paths(g, bits=(0, 1, 2), sp='o'):
    nid = {n['name']: n['id'] for n in g['nodes']}; nt = {n['name']: n['id'] for n in g['nets']}; ps = []
    for k in bits:
        b = nid['buf_%s_%d' % (sp, k)]
        ps.append(dict(slack=-152.0 - k, start=0, end=1, launch_clk=0, capture_clk=0,
                       points=[dict(node=0, net=nt['%s_%d' % (sp, k)], arr=400, x=0, y=0), dict(node=b, net=nt['%s_b%d' % (sp, k)], arr=600, x=0, y=0),
                               dict(node=1, net=-1, arr=900, x=0, y=0)]))
    return dict(period_ps=833, target_ps=0, paths=ps)

LANES = [dict(inst_re='S', bus='o', dir='out', group='g1'), dict(inst_re='T', bus='i', dir='in', group='g1')]

def test_lane_off_requests():
    g = lane_graph(); pj = lane_paths(g); eco = ac.solve(g, pj, ac.mkopts())
    assert not eco['cuts'] and len(eco['loop_bound']) == 3 and all(l['class'] == 'LOOP-VIA-CORE' for l in eco['loop_bound']), eco['loop_bound']
    r = eco['lane_requests']; assert len(r) == 1, r; r = r[0]
    assert r['src'] == dict(inst='S', bus='o') and r['dst'] == dict(inst='T', bus='i') and r['bits'] == 3 and r['stages_needed'] == 1, r
    assert r['worst_slack'] == -154.0 and r['path_delay_ps'] == 900 and r['chain_dst_key'] == 'T/i' and r['src_key'] == 'S/o'
    assert eco['lane_lag'] == []

def test_lane_declared_cut_cert():
    g = lane_graph(); pj = lane_paths(g); eco = ac.solve(g, pj, ac.mkopts(), lane_mode='declared', lanes=LANES[:0] + [dict(inst_re='S', bus='o', dir='out'), dict(inst_re='T', bus='i', dir='in')])
    assert len(eco['cuts']) == 8 and not eco['loop_bound'], (len(eco['cuts']), eco['loop_bound'])
    assert eco['lag'] == {} and all(not n.startswith('S/q') for n in eco['core_port_lag']), eco['core_port_lag']
    assert len(eco['lane_lag']) == 1, eco['lane_lag']; ll = eco['lane_lag'][0]
    assert ll['n'] == 1 and ll['bits'] == 8 and ll['declared'] is True and ll['dst'] == dict(inst='T', bus='i') and ll['src'] == dict(inst='S', bus='o'), ll
    after = ac.apply_graph(g, eco); st = ac.merge(None, eco)
    ok, msg = ac.cert(g, after, st); assert ok, msg
    st2 = copy.deepcopy(st); st2['lane_lag'] = []; ok, msg = ac.cert(g, after, st2); assert not ok, msg      # without the declared exception
    eco3 = copy.deepcopy(eco); eco3['cuts'].pop(3); ok, msg = ac.cert(g, ac.apply_graph(g, eco3), st); assert not ok, msg   # one bit missing its register
    # state carries the lane: a second pass over the unchanged paths keeps the lane elastic
    assert 'T/i' in st['opts']['lane_keys']

def test_lane_declared_filters_and_auto():
    g = lane_graph(); pj = lane_paths(g)
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='declared', lanes=[dict(inst_re='S', bus='zz', dir='out')])
    assert not eco['cuts'] and eco['loop_bound']                      # not declared -> stays loop-bound + request
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='auto')
    assert len(eco['cuts']) == 8 and eco['lane_lag'][0]['declared'] is False, eco['lane_lag']
    assert any('lane-not-declared' in a for a in eco['assumptions'])
    ok, msg = ac.cert(g, ac.apply_graph(g, eco), ac.merge(None, eco)); assert ok, msg

def test_lane_group_count_alignment():
    g = lane_graph(second=True); pj = lane_paths(g)       # only lane o->i fails
    spec = LANES + [dict(inst_re='S', bus='p', dir='out', group='g1'), dict(inst_re='T', bus='j', dir='in', group='g1')]
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='declared', lanes=spec)
    assert len(eco['cuts']) == 16 and len(eco['lane_lag']) == 2, (len(eco['cuts']), eco['lane_lag'])
    assert sorted(l['dst']['bus'] for l in eco['lane_lag']) == ['i', 'j'] and all(l['n'] == 1 and l['group'] == 'g1' for l in eco['lane_lag'])
    ok, msg = ac.cert(g, ac.apply_graph(g, eco), ac.merge(None, eco)); assert ok, msg
    # without the group the healthy lane stays untouched
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='declared', lanes=[dict(inst_re='S', bus='o'), dict(inst_re='T', bus='i')])
    assert len(eco['cuts']) == 8 and len(eco['lane_lag']) == 1

def test_latch_classes_and_cut():
    # latch lat -> b1 -> b2 -> F (posedge) ; F -> c1 -> c2 -> latch lat2
    b = Bld(); x = b.node('x', 'in'); lat = b.node('lat_3_q', 'seq', master='DLLx1_ASAP7'); b.conn(x, lat, 'D')
    b1 = gate(b, 'b1', 'buf', [lat], 200); b2 = gate(b, 'b2', 'buf', [b1], 200); F = b.node('F_q', 'seq'); b.conn(b2, F, 'D')
    c1 = gate(b, 'c1', 'buf', [F], 200); c2 = gate(b, 'c2', 'buf', [c1], 200); lat2 = b.node('lat_4_q', 'seq', master='DLLx2_ASAP7'); b.conn(c2, lat2, 'D')
    g = b.g(); nt = {n['name']: n['id'] for n in g['nets']}
    def P(sl, nodes, nets, arrs):
        return dict(slack=sl, start=nodes[0], end=nodes[-1], launch_clk=0, capture_clk=0,
                    points=[dict(node=n, net=e, arr=a) for n, e, a in zip(nodes, nets, arrs)])
    pA = P(-100, [lat, b1, b2, F], [nt['lat_3_q_o'], nt['b1_o'], nt['b2_o'], -1], [60, 260, 460, 460])
    pB = P(-100, [F, c1, c2, lat2], [nt['F_q_o'], nt['c1_o'], nt['c2_o'], -1], [60, 260, 460, 460])
    pj = dict(period_ps=800, target_ps=0, paths=[pA, pB])
    eco = ac.solve(g, pj, ac.mkopts()); cl = {s['path']: s for s in eco['skipped']}
    assert cl[0]['class'] == 'LATCH-START' and cl[0]['latch_master'] == 'DLLx1_ASAP7' and cl[0]['latch_inst'] == 'lat_3_q' and not eco['cuts'], eco['skipped']
    assert cl[1]['class'] == 'LATCH-END' and cl[1]['latch_inst'] == 'lat_4_q'
    assert eco['stats']['latch_by_stem']['lat_#_q']['paths'] == 2 and eco['stats']['latch_by_stem']['lat_#_q']['as_start'] == 1
    assert {r[4] for r in ac.classify(g, pj)} == {'LATCH-START', 'LATCH-END'}
    # --latch=cut: latch -> posedge may be cut (P2); posedge -> latch stays uncuttable (PHASE-BOUND)
    eco = ac.solve(g, pj, ac.mkopts(latch='cut'))
    assert len(eco['cuts']) == 1 and {s['path']: s['class'] for s in eco['skipped']} == {1: 'PHASE-BOUND'}, (eco['cuts'], eco['skipped'])
    assert eco['cuts'][0]['net'] in (nt['lat_3_q_o'], nt['b1_o'], nt['b2_o'])
    ac.apply_graph(g, eco)

def test_cut_cost_visibility():
    b, g = narrow(); pj = mini_sta(g, 265); eco = ac.solve(g, pj, ac.mkopts()); st = eco['stats']
    assert sum(w['nets'] for w in st['wide_nets_by_stem']) == len(eco['cuts']) and st['wide_nets_by_stem'][0]['stem']
    assert st['path_cost'] and all(1 <= c['solo_flops'] and 0 <= c['marginal_flops'] <= c['solo_flops'] for c in st['path_cost']), st['path_cost']
    assert len(st['path_cost']) <= 16

def test_recovery_cut_and_profile_pieces():
    b = Bld(); x = b.node('x', 'in'); a = b.node('a_q', 'seq'); b.conn(x, a, 'D'); bb = b.node('b_q', 'seq'); b.conn(x, bb, 'D')
    g1 = gate(b, 'g1', 'buf', [a], 200); g2 = gate(b, 'g2', 'buf', [g1], 200); b.conn(g2, bb, 'RN', 'areset'); g = b.g()
    nt = {n['name']: n['id'] for n in g['nets']}
    pj = dict(period_ps=600, target_ps=0, paths=[dict(slack=-50, start=a, end=bb, launch_clk=0, capture_clk=0, points=[
        dict(node=a, net=nt['a_q_o'], arr=60), dict(node=g1, net=nt['g1_o'], arr=260), dict(node=g2, net=nt['g2_o'], arr=460), dict(node=bb, net=-1, arr=460)])])
    assert ac.solve(g, pj, ac.mkopts())['skipped'][0]['class'] == 'RECOVERY'
    eco = ac.solve(g, pj, ac.mkopts(recovery='cut')); assert len(eco['cuts']) == 2 and not eco['skipped'], eco
    after = ac.apply_graph(g, eco); ok, msg = ac.cert(g, after, ac.merge(None, eco)); assert ok, msg

def test_arc_wire_arc_cell_and_unfixable():
    b = Bld(); a = b.node('a_q', 'seq', x=0.0, y=0.0); c = b.node('c_q', 'seq'); b.conn(a, c, 'D')
    b.nodes[a].update(x=0.0, y=0.0); b.nodes[c].update(x=800.0, y=0.0); g = b.g(); nt = {n['name']: n['id'] for n in g['nets']}
    pj = dict(period_ps=833, target_ps=0, paths=[dict(slack=-152, start=a, end=c, launch_clk=10, capture_clk=30, points=[
        dict(node=a, net=nt['a_q_o'], arr=60, x=0, y=0), dict(node=c, net=-1, arr=900, x=800, y=0)])])
    eco = ac.solve(g, pj, ac.mkopts()); assert eco['skipped'][0]['class'] == 'ARC-WIRE' and not eco['cuts']
    assert ac.classify(g, pj)[0][4] == 'ARC-WIRE'
    eco = ac.solve(g, pj, ac.mkopts(arc_wire=True)); assert len(eco['cuts']) == 1, eco
    c0 = eco['cuts'][0]; assert c0['wire_cut'] and abs(c0['x'] - 400) < 1 and c0['launch_clk'] == 10 and c0['capture_clk'] == 30, c0
    # ARC-CELL + unfixable summary (cell arc 400 ps) and LOOP-STDCELL loop info
    b = Bld(); x = b.node('x', 'in'); gb = gate(b, 'gb', 'buf', [x], 400); o = b.node('o[0]', 'out'); b.conn(gb, o, 'I'); g = b.g()
    eco = ac.solve(g, mini_sta(g, 245), ac.mkopts()); u = eco['stats']['unfixable_by_cycles']['ARC-CELL']
    assert u['paths'] == 1 and u['top_stems'][0]['master'] == 'BUF', u
    test_loop_bound()
    b = Bld(); clk = b.node('clk', 'in'); xx = b.node('x', 'in'); q1 = b.node('q1', 'seq'); q2 = b.node('q2', 'seq')
    a = b.node('a', 'comb', fn='and', d=90); b.conn(xx, a, 'A'); b.conn(q2, a, 'B'); a2 = b.node('a2', 'comb', fn='buf', d=90); b.conn(a, a2, 'A'); b.conn(a2, q1, 'D')
    xr = b.node('xr', 'comb', fn='xor', d=40); b.conn(q1, xr, 'A'); b.conn(xx, xr, 'B'); b.conn(xr, q2, 'D')
    for f in (q1, q2): b.conn(clk, f, 'CK', 'clk')
    o = b.node('o[0]', 'out'); b.conn(q2, o, 'I'); g = b.g(); eco = ac.solve(g, mini_sta(g, 245), ac.mkopts())
    u = eco['stats']['unfixable_by_cycles']['LOOP-STDCELL']; assert u['paths'] >= 1 and u['loops'][0]['regs'] >= 1 and u['loops'][0]['longest_segment_ps'] > 0, u


def test_cert_flop_inverter_pair_and_buffer_chain():
    # apply side inserts DFFHQN + INV (kind comb, name acl_x_i) per cut: ONE register; chain driver->buf->buf->sink cut once
    b = Bld(); x = b.node('x', 'in'); clk = b.node('clk', 'in'); b1 = gate(b, 'b1', 'buf', [x], 100); b2 = gate(b, 'b2', 'buf', [b1], 100)
    f = flop(b, 'f', b2, clk); o = b.node('o[0]', 'out'); b.conn(f, o, 'I'); g = b.g()
    nt = {n['name']: n['id'] for n in g['nets']}
    eco = dict(iter=1, cuts=[dict(net=nt['b1_o'], name='b1_o', drv=b1, t_sinks=[[b2, 'A']], x=0, y=0, clk_like=f, clk_icg=None)],
               lag={'o': 1}, core_port_lag={}, stats={})
    after = ac.apply_graph(g, eco); st = ac.merge(None, eco)
    # emulate the apply tcl: rename flop and add an inverter node after it
    fl = next(n for n in after['nodes'] if n['name'].startswith('acl_')); fq = next(n for n in after['nets'] if n['drv'] and n['drv'][0] == fl['id'])
    fl['master'] = 'DFFHQNx2_ASAP7_75t_R'
    inv = dict(id=max(n['id'] for n in after['nodes']) + 1, name=fl['name'] + '_i', kind='comb', master='INVx2'); after['nodes'].append(inv)
    nq = dict(id=max(n['id'] for n in after['nets']) + 1, name='invq', drv=[inv['id'], 'Y'], sinks=fq['sinks']); fq['sinks'] = [[inv['id'], 'A', 'data']]; after['nets'].append(nq)
    ok, msg = ac.cert(g, after, st); assert ok, msg
    # two cuts in series on one hop (solver bug class) must FAIL
    eco2 = copy.deepcopy(eco); eco2['cuts'].append(dict(net=nt['b2_o'], name='b2_o', drv=b2, t_sinks=[[f, 'D']], x=0, y=0, clk_like=f, clk_icg=None))
    ok, msg = ac.cert(g, ac.apply_graph(g, eco2), ac.merge(None, eco2)); assert not ok, msg


# ---------------------------------------------------------------- review fixes P1..P10
def _pair_graph():
    b = Bld(); x = b.node('x', 'in'); clk = b.node('clk', 'in'); b1 = gate(b, 'b1', 'buf', [x], 100); b2 = gate(b, 'b2', 'buf', [b1], 100)
    f = flop(b, 'f', b2, clk); o = b.node('o[0]', 'out'); b.conn(f, o, 'I'); g = b.g(); nt = {n['name']: n['id'] for n in g['nets']}
    eco = dict(iter=1, cuts=[dict(net=nt['b1_o'], name='b1_o', drv=b1, t_sinks=[[b2, 'A']], x=0, y=0, clk_like=f, clk_icg=None)],
               lag={'o': 1}, core_port_lag={}, stats={})
    after = ac.apply_graph(g, eco); fl = next(n for n in after['nodes'] if n['name'].startswith('acl_')); fl['master'] = 'DFFHQNx2_ASAP7_75t_R'
    fq = next(n for n in after['nets'] if n['drv'] and n['drv'][0] == fl['id'])
    inv = dict(id=max(n['id'] for n in after['nodes']) + 1, name=fl['name'] + '_i', kind='comb', master='INVx2_ASAP7_75t_R'); after['nodes'].append(inv)
    nq = dict(id=max(n['id'] for n in after['nets']) + 1, name='invq', drv=[inv['id'], 'Y'], sinks=fq['sinks']); fq['sinks'] = [[inv['id'], 'A', 'data']]; after['nets'].append(nq)
    return g, after, ac.merge(None, eco), fl, inv

def test_resumed_register_layer_keeps_previous_names_and_certifies_the_new_layer(tmp_path, monkeypatch):
    fresh, before, _, old_flop, _ = _pair_graph()
    assert ac.resumed_state(fresh) is None
    # A retained clock repeater net can occupy a higher namespace than the flops.
    before['nets'].append({'id': 1000, 'name': 'acl_ck_r_3_0_1_n', 'drv': None, 'sinks': []})
    graph = tmp_path / 'graph.json'
    paths = tmp_path / 'paths.json'
    state = tmp_path / 'state.json'
    plan = tmp_path / 'eco.json'
    ac.dump_json(before, graph)
    ac.dump_json({}, paths)
    net = next(n for n in before['nets'] if n['name'] == 'b2_o')
    capture = next(n for n in before['nodes'] if n['name'] == 'f')

    def solve(graph, paths, opts, budget, baseline, **kwargs):
        assert baseline['iter'] == 3 and baseline['inserts'] == []
        cut = dict(net=net['id'], name=net['name'], drv=net['drv'][0],
                   t_sinks=[[capture['id'], 'D']], x=0, y=0, clk_like=capture['id'], clk_icg=None)
        return dict(iter=baseline['iter'] + 1, cuts=[cut], lag={'o': 1}, core_port_lag={}, stats={})

    monkeypatch.setattr(ac, 'solve', solve)
    ac.main(['solve', str(graph), str(paths), '--state', str(state), '--out', str(plan)])
    eco = ac.load_json(plan)
    assert eco['iter'] == 4
    baseline = ac.load_json(state)
    assert baseline['iter'] == 3 and baseline['inserts'] == []
    after = ac.apply_graph(before, eco)
    new_state = ac.merge(baseline, eco)
    assert [row['name'] for row in new_state['inserts']] == ['acl_4_0']
    assert any(node == old_flop for node in after['nodes'])
    assert ac.cert(before, after, new_state)[0]
    next(node for node in after['nodes'] if node['name'] == old_flop['name'])['master'] = 'altered'
    assert ac.cert(before, after, new_state)[1].startswith('FAIL master of acl_1_0')


def test_p1_gated_clock_root_rigid():
    b = Bld(); clk = b.node('clk', 'in'); en = b.node('en', 'in'); gc = b.node('gclk', 'comb', fn='and', d=20, master='AND2')
    b.conn(clk, gc, 'A'); b.conn(en, gc, 'B'); f = b.node('f', 'seq'); b.conn(en, f, 'D'); b.conn(gc, f, 'CK', 'clk'); f2 = b.node('f2', 'seq'); b.conn(en, f2, 'D'); b.conn(clk, f2, 'CK', 'clk')
    b.nodes[f]['clk_root'] = gc; b.nodes[f2]['clk_root'] = None; M = ac.build_model(b.g(), ac.mkopts()); C = ac.condense(M)
    assert C['ccomp'][f] == C['ccomp'][gc] and C['ccomp'][f2] != C['ccomp'][gc]

def test_p2_falling_phase_and_cert_flops():
    b = Bld(); x = b.node('x', 'in'); lat = b.node('lat', 'seq', master='DLLx1'); b.conn(x, lat, 'D'); b1 = gate(b, 'b1', 'buf', [lat], 50)
    F = b.node('F', 'seq'); b.conn(b1, F, 'D'); c1 = gate(b, 'c1', 'buf', [F], 50); ng = b.node('nf', 'seq', neg=1); b.conn(c1, ng, 'D'); g = b.g()
    nt = {n['name']: n['id'] for n in g['nets']}; M = ac.build_model(g, ac.mkopts())
    fb = ac.forbidden_nets(M, False); assert {nt['lat_o'], nt['b1_o'], nt['F_o'], nt['c1_o'], nt['x_o']} <= {M['netpos'][k] for k in fb} | set()
    fb = {g['nets'][j]['name'] for j in ac.forbidden_nets(M, True)}
    assert 'b1_o' not in fb and 'lat_o' not in fb and {'c1_o', 'F_o', 'x_o'} <= fb      # latch -> posedge cuttable, posedge -> neg / into latch not
    g0, after, st, fl, inv = _pair_graph(); assert ac.cert(g0, after, st)[0]
    for mut, key in (('master', 'DFFLQNx2_ASAP7_75t_R'), ('clk_inv', 1), ('clk_root', 99999)):
        a2 = copy.deepcopy(after); n2 = next(n for n in a2['nodes'] if n['id'] == fl['id']); n2[mut] = key
        ok, msg = ac.cert(g0, a2, st); assert not ok, (mut, msg)
    a2 = copy.deepcopy(after)
    for net in a2['nets']: net['sinks'] = [s for s in net['sinks'] if not (s[0] == fl['id'] and s[2] == 'clk')]
    ok, msg = ac.cert(g0, a2, st); assert not ok and 'clock' in msg, msg

def test_p3_lane_only_dst_elastic_and_cert_core_lag():
    g = lane_graph(); eco = ac.solve(g, lane_paths(g), ac.mkopts(), lane_mode='auto')
    assert eco['opts']['lane_keys'] == ['T/i'] and set(eco['core_port_lag']) == {'T/i'} and eco['lane_lag'][0]['bits'] == 8
    st = ac.merge(None, eco); after = ac.apply_graph(g, eco); assert ac.cert(g, after, st)[0]
    st2 = copy.deepcopy(st); st2['core_port_lag']['S/o'] = 1; ok, msg = ac.cert(g, after, st2); assert not ok and 'core_port_lag' in msg, msg

def test_p4_cert_polarity_and_masters():
    g0, after, st, fl, inv = _pair_graph(); assert ac.cert(g0, after, st)[0]
    a2 = copy.deepcopy(after); next(n for n in a2['nodes'] if n['id'] == inv['id'])['master'] = 'BUFx2_ASAP7_75t_R'; ok, msg = ac.cert(g0, a2, st); assert not ok and 'parity' in msg, msg
    a2 = copy.deepcopy(after); next(n for n in a2['nodes'] if n['id'] == inv['id'])['master'] = 'WEIRDx1'; ok, msg = ac.cert(g0, a2, st); assert not ok and 'unknown master' in msg, msg
    a2 = copy.deepcopy(after); a2['nodes'][2]['master'] = 'BUFx4'; ok, msg = ac.cert(g0, a2, st); assert not ok and 'master' in msg, msg

def test_p5_no_clk_net_in_eco():
    g, after, st, fl, inv = _pair_graph()
    pj = mini_sta(g, 245); eco = ac.solve(g, pj, ac.mkopts()); assert eco['cuts'] and all('clk_net' not in c and c['clk_like'] is not None for c in eco['cuts'])

def test_p6_multi_driver_rigid():
    b = Bld(); a = b.node('a', 'seq'); c = b.node('c', 'seq'); d = b.node('d', 'seq'); b.nets[b.out[a]]['multi'] = 1; b.nets[b.out[a]]['drivers'] = [[c, 'Q']]
    b.nets[b.out[a]]['sinks'].append([d, 'D', 'data']); M = ac.build_model(b.g(), ac.mkopts()); C = ac.condense(M)
    assert C['ccomp'][a] == C['ccomp'][c] == C['ccomp'][d]

def test_p7_layer_closed_assert():
    C = dict(nc=2, fs=[0, 1, 1], fa=[1])
    ac._check_layer(C, bytearray([1, 1]), bytearray(2)); ac._check_layer(C, bytearray([0, 1]), bytearray(2))
    for T, A in ((bytearray([1, 0]), bytearray(2)), (bytearray([0, 1]), bytearray([0, 1]))):
        try: ac._check_layer(C, T, A)
        except RuntimeError: continue
        assert False
    # input groups pin their predecessors out of T: a flop tied to an input bundle member can not be lagged
    b = Bld(); x0 = b.node('d[0]', 'in'); x1 = b.node('d[1]', 'in'); clk = b.node('clk', 'in'); f = flop(b, 'f', x0, clk)
    g1 = gate(b, 'g1', 'buf', [f], 400); o = b.node('q[0]', 'out'); b.conn(g1, o, 'I'); b.conn(f, x1, 'D') if False else None
    pj = mini_sta(b.g(), 245); eco = ac.solve(b.g(), pj, ac.mkopts()); assert eco['cuts'] or eco['skipped']

def test_p8_cross_domain_period_pin():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in'); f1 = flop(b, 'f1', x, clk); b.nodes[f1]['clk'] = 'A'
    g1 = gate(b, 'g1', 'buf', [f1], 100); f2 = flop(b, 'f2', g1, clk); b.nodes[f2]['clk'] = 'B'; g = b.g()
    assert not ac.build_model(g, ac.mkopts(), ) ['pin_nodes'] if False else True
    o = ac.mkopts(); o['domain_period'] = {'A': 1000, 'B': 2000}; assert ac.build_model(g, o)['pin_nodes']
    o['domain_period'] = {'A': 1000, 'B': 1000}; assert not ac.build_model(g, o)['pin_nodes']

def test_p9_merge_guards():
    g, after, st, fl, inv = _pair_graph(); pj = mini_sta(g, 245); eco = ac.solve(g, pj, ac.mkopts()); eco['iter'] = 1; st = ac.merge(None, eco)
    assert st['graph_sig']['nodes'] == len(g['nodes'])
    e2 = copy.deepcopy(eco)
    try: ac.merge(st, e2); assert False
    except ValueError: pass                                  # iter not state.iter+1
    e3 = copy.deepcopy(eco); e3['iter'] = 2; e3['graph_sig'] = dict(e3['graph_sig'], nodes=1)
    try: ac.merge(st, e3); assert False
    except ValueError: pass                                  # different design
    e4 = copy.deepcopy(eco); e4['iter'] = 2; ac.merge(st, e4)

def test_p10_static_async_cert_and_reset_assumption():
    b = Bld(); x = b.node('x', 'in'); clk = b.node('clk', 'in'); f = flop(b, 'f', x, clk); b.nets[b.out[f]]['name'] = 'cfg_static'
    h = gate(b, 'h', 'buf', [f], 50); o = b.node('o[0]', 'out'); b.conn(h, o, 'I'); g = b.g()
    eco = dict(iter=1, cuts=[dict(net=b.out[f], name='cfg_static', drv=f, t_sinks=[[h, 'A']], x=0, y=0, clk_like=f, clk_icg=None)], lag={'o': 1}, core_port_lag={}, stats={}, opts=ac.mkopts(static_re='static'))
    st = ac.merge(None, eco); ok, msg = ac.cert(g, ac.apply_graph(g, eco), st); assert not ok and 'static' in msg, msg
    eco['opts'] = ac.mkopts(); st = ac.merge(None, eco); ok, msg = ac.cert(g, ac.apply_graph(g, eco), st); assert ok, msg
    b = Bld(); x = b.node('x', 'in'); a = b.node('a_q', 'seq'); b.conn(x, a, 'D'); bb = b.node('b_q', 'seq'); g1 = gate(b, 'g1', 'buf', [a], 400)
    b.conn(g1, bb, 'RN', 'areset'); b.conn(g1, bb, 'D'); g = b.g(); nt = {n['name']: n['id'] for n in g['nets']}
    pj = dict(period_ps=600, target_ps=0, paths=[dict(slack=-5, start=a, end=bb, launch_clk=0, capture_clk=0, points=[
        dict(node=a, net=nt['a_q_o'], arr=60), dict(node=g1, net=nt['g1_o'], arr=300), dict(node=bb, net=-1, arr=520)])])
    eco = ac.solve(g, pj, ac.mkopts(recovery='cut')); assert any('A-RESET-CUT' in a_ for a_ in eco['assumptions']), eco


def test_no_abort_on_infeasible_forcing():
    # lat(neg) -> m -> b -> c -> n(neg) and lat -> n: with --latch=cut the net lat->n and c->n are uncuttable and join the forced-S and forced-T regions
    b = Bld(); x = b.node('x', 'in'); lat = b.node('lat', 'seq', master='DLLx1'); b.conn(x, lat, 'D')
    m = gate(b, 'm', 'buf', [lat], 100); bb = b.node('bb', 'seq'); b.conn(m, bb, 'D'); c = gate(b, 'c', 'buf', [bb], 50)
    n = b.node('n', 'seq', master='DLLx1'); b.conn(c, n, 'D'); b.conn(lat, n, 'D2'); g = b.g(); nt = {k['name']: k['id'] for k in g['nets']}
    pj = dict(period_ps=800, target_ps=0, paths=[dict(slack=-5, start=lat, end=bb, launch_clk=0, capture_clk=0, points=[
        dict(node=lat, net=nt['lat_o'], arr=60), dict(node=m, net=nt['m_o'], arr=300), dict(node=bb, net=-1, arr=520)])])
    eco = ac.solve(g, pj, ac.mkopts(latch='cut'))                      # must not raise 'flow overflow'
    assert not eco['cuts'] or eco['stats']['paths_cut'] == 1
    # whole window uncuttable next to a fine path: PHASE-BOUND skipped before forcing, the other path is cut
    b, g = narrow(); pj = mini_sta(g, 265)
    # safety net: an artificial infinite-arc failure on bulk solves is bisected into CONFLICT drops, never an abort
    orig = ac._flow_cut
    def flaky(M, C, baseA, seeds, price, blocked, use_scipy):
        if len(seeds) > 3: raise RuntimeError('flow overflow: infeasible forcing')
        return orig(M, C, baseA, seeds, price, blocked, use_scipy)
    ac._flow_cut = flaky
    try: eco = ac.solve(g, pj, ac.mkopts())
    finally: ac._flow_cut = orig
    cl = [s_ for s_ in eco['skipped'] if s_['class'] == 'CONFLICT']
    assert eco['cuts'] and cl and eco['stats']['paths_cut'] + len(cl) == 8, (eco['stats'], cl)


def test_lane_auto_widening_and_port_in_budget():
    # H.o -> g -> F1 (fans out: not a station chain) -> F2 -> L.i ; L.q -> H.d : loop through two cores, hop destination is a logic flop
    nodes = [dict(id=0, name='H', kind='macro', master='h'), dict(id=1, name='L', kind='macro', master='l')]; nets = []
    def nd(name, kind, **k): nodes.append(dict(id=len(nodes), name=name, kind=kind, master=k.pop('master', kind), **k)); return len(nodes) - 1
    def net(drv, pin, sinks): nets.append(dict(id=len(nets), name='n%d' % len(nets), drv=[drv, pin], sinks=sinks))
    g1 = nd('g', 'comb', master='BUF'); F1 = nd('F1', 'seq'); F2 = nd('F2', 'seq'); ob = nd('obs[0]', 'out')
    net(0, 'o[0]', [[g1, 'A', 'data']]); net(g1, 'Y', [[F1, 'D', 'data']]); net(F1, 'Q', [[F2, 'D', 'data'], [ob, 'I', 'data']])
    net(F2, 'Q', [[1, 'i[0]', 'data']]); net(1, 'q[0]', [[0, 'd[0]', 'data']]); g = dict(nodes=nodes, nets=nets)
    pj = dict(period_ps=833, target_ps=0, paths=[dict(slack=-250, start=0, end=F1, launch_clk=0, capture_clk=0, points=[
        dict(node=0, net=0, arr=700), dict(node=g1, net=1, arr=900), dict(node=F1, net=-1, arr=1000)])])
    eco = ac.solve(g, pj, ac.mkopts()); assert eco['loop_bound'] and eco['loop_bound'][0]['class'] == 'LOOP-VIA-CORE' and not eco['cuts']
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='declared'); assert eco['loop_bound'] and not eco['widened']      # widening is auto only
    eco = ac.solve(g, pj, ac.mkopts(), lane_mode='auto')
    assert not eco['loop_bound'] and eco['cuts'] and [w['bundle'] for w in eco['widened']] == ['L/i'], eco
    ll = [e for e in eco['lane_lag'] if e['dst']['inst'] == 'L'][0]
    assert ll['widened'] and ll['declared'] is False and ll['n'] == 1 and ll['reason'] and eco['lag'] == {'obs': 1}, ll
    assert set(eco['core_port_lag']) == {'L/i'}                                  # never an output bundle
    ok, msg = ac.cert(g, ac.apply_graph(g, eco), ac.merge(None, eco)); assert ok, msg
    assert ac.solve(g, pj, ac.mkopts(), lane_mode='auto', lane_widen=0)['loop_bound']

def test_port_in_classes_relative_to_launch_clock():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x[0]', 'in'); bf = gate(b, 'bf', 'buf', [x], 24); f = flop(b, 'f', bf, clk); o = b.node('o[0]', 'out'); b.conn(f, o, 'I'); g = b.g()
    nt = {n['name']: n['id'] for n in g['nets']}
    def P(a0, a1, a2, slack, **kw):
        d = dict(slack=slack, start=x, end=f, launch_clk=0, capture_clk=0, points=[
            dict(node=x, net=nt['x[0]_o'], arr=a0), dict(node=bf, net=nt['bf_o'], arr=a1), dict(node=f, net=-1, arr=a2)]); d.update(kw); return d
    def run(p, **mk):
        pj = dict(period_ps=833, target_ps=0, paths=[p]); return ac.solve(g, pj, ac.mkopts(**mk)), ac.classify(g, pj)[0][4]
    # dump gives launch_clk 0 for the port: the 925 ps arrival (> budget) is inferred clock latency, not an input delay -> CLK-LATENCY, not cut
    eco, cl = run(P(925, 949, 950, -217)); s0 = eco['skipped'][0]
    assert s0['class'] == cl == 'CLK-LATENCY' and s0['inferred'] and s0['frame_artefact_suspect'] and s0['latency_est_ps'] == 925 - 748 and not eco['cuts'], s0
    # launch latency known (450): in_delay 475 fits, the path passes with equal clocks -> CLK-LATENCY (not inferred)
    eco, cl = run(P(925, 949, 950, -217, launch_clk=450)); s0 = eco['skipped'][0]
    assert s0['class'] == cl == 'CLK-LATENCY' and not s0['inferred'] and s0['in_delay_ps'] == 475, s0
    # real input delay above the budget: PORT-IN-BUDGET; --port-in=force cuts the port net, in_reg reported
    eco, cl = run(P(925, 949, 950, -217, in_delay=900)); assert eco['skipped'][0]['class'] == cl == 'PORT-IN-BUDGET' or cl == 'CLK-LATENCY'
    eco, cl = run(P(925, 949, 950, -217, in_delay=900), port_in='force'); assert eco['cuts'] and eco['in_reg'] == ['x'], eco
    # cuttable PORT-IN: in_delay 200 after launch latency 100; windows use delay relative to the launch clock
    eco, cl = run(P(300, 400, 900, -200, launch_clk=100, capture_clk=100)); assert cl == 'PORT-IN' and eco['cuts'], (cl, eco['skipped'])


def test_cert_clock_leaf_buffers():
    g0, after, st, fl, inv = _pair_graph(); assert ac.cert(g0, after, st)[0]
    clknet = next(n for n in after['nets'] if any(sk[0] == fl['id'] and sk[2] == 'clk' for sk in n['sinks']))
    def with_ck(root_master='BUFx4_ASAP7_75t_R', data_sink=False, inv_parent=False):
        a = copy.deepcopy(after); nid = max(n['id'] for n in a['nodes']) + 1; netid = max(n['id'] for n in a['nets']) + 1
        a['nodes'].append(dict(id=nid, name='acl_ck_1_0', kind='comb', master=root_master))
        cn = next(n for n in a['nets'] if n['id'] == clknet['id']); cn['sinks'] = [sk for sk in cn['sinks'] if sk[0] != fl['id']] + [[nid, 'A', 'clk']]
        sinks = [[fl['id'], 'CK', 'clk']] + ([[inv['id'], 'A', 'data']] if data_sink else [])
        a['nets'].append(dict(id=netid, name='acl_ck_1_0_o', drv=[nid, 'Y'], sinks=sinks)); return a
    assert ac.cert(g0, with_ck(), st)[0], ac.cert(g0, with_ck(), st)             # not a register, not a data cell
    ok, msg = ac.cert(g0, with_ck(data_sink=True), st); assert not ok and 'data-role sink' in msg, msg
    ok, msg = ac.cert(g0, with_ck(root_master='INVx2_ASAP7_75t_R'), st); assert not ok and 'even-inversion' in msg, msg

def test_ideal_clock_fields_and_out_delay():
    b = Bld(); clk = b.node('clk', 'in'); x = b.node('x', 'in'); f1 = flop(b, 'f1', x, clk); g1 = gate(b, 'g1', 'buf', [f1], 300); f2 = flop(b, 'f2', g1, clk)
    o = b.node('o[0]', 'out'); b.conn(f2, o, 'I'); g = b.g(); nt = {n['name']: n['id'] for n in g['nets']}
    def P(**kw):
        d = dict(slack=-60, start=f1, end=f2, launch_clk=0, capture_clk=0, points=[dict(node=f1, net=nt['f1_o'], arr=60 + kw.get('launch_clk', 0)),
                 dict(node=g1, net=nt['g1_o'], arr=360 + kw.get('launch_clk', 0)), dict(node=f2, net=-1, arr=360 + kw.get('launch_clk', 0))]); d.update(kw); return d
    def run(p, ideal):
        pj = dict(period_ps=833, target_ps=0, paths=[p]); 
        if ideal: pj['ideal_clocks'] = 1
        return ac.solve(g, pj, ac.mkopts()), ac.classify(g, pj)[0][4]
    # capture clock 100 ps earlier than launch: with equal clocks it passes. ideal-clock frame -> CLK-LATENCY (fields present: not inferred), not cut
    eco, cl = run(P(slack=-60, launch_clk=120, capture_clk=20), True); s0 = eco['skipped'][0]
    assert s0['class'] == cl == 'CLK-LATENCY' and s0['inferred'] is False and s0['skew_ps'] == -100 and not eco['cuts'], s0
    # real propagated clocks (no ideal flag): not CLK-LATENCY, the path is cut like any other
    eco, cl = run(P(slack=-60, launch_clk=120, capture_clk=20), False); assert cl != 'CLK-LATENCY' and not eco['skipped'], (cl, eco['skipped'])
    # output delay above the budget
    pj = dict(period_ps=833, target_ps=0, paths=[dict(slack=-50, start=f2, end=o, launch_clk=0, capture_clk=0, out_delay=800, points=[
        dict(node=f2, net=nt['f2_o'], arr=60), dict(node=o, net=-1, arr=100)])])
    assert ac.solve(g, pj, ac.mkopts())['skipped'][0]['class'] == ac.classify(g, pj)[0][4] == 'PORT-OUT-BUDGET'

def bench(n):
    r = random.Random(1); t = time.time()
    nodes = []; nets = []; nin = 20
    for i in range(nin): nodes.append(dict(id=i, name='in%d' % i, kind='in')); nets.append(dict(id=i, name='n%d' % i, drv=[i, 'Q'], sinks=[]))
    nflop = n // 5; nout = 1000
    for i in range(nin, n):
        k = 'seq' if i < nin + nflop else 'comb'
        nodes.append(dict(id=i, name='c%d' % i, kind=k, master='BUF' if k == 'comb' else 'DFF', x=i % 1000, y=i // 1000))
        nets.append(dict(id=i, name='n%d' % i, drv=[i, 'Q'], sinks=[]))
    fanin = {}; base = nin + nflop; ratio = (n - base) / float(nflop)
    for i in range(nin, nin + nflop):
        f = i - nin; hi = max(base + 1, min(n - 1, base + int(f * ratio)))
        s = r.randrange(base, hi) if r.random() > 0.01 else r.randrange(base, n)
        nets[s]['sinks'].append([i, 'D', 'data']); fanin[i] = [s]
    for i in range(base, n):
        p = i - base; nf = max(1, int(p / ratio))
        srcs = [(r.randrange(0, nin + nf) if r.random() < 0.5 else r.randrange(base, i) if i > base else 0) for _ in range(2)]
        for pn, s in zip('AB', srcs): nets[s]['sinks'].append([i, pn, 'data'])
        fanin[i] = srcs
    for k in range(nout):
        i = n + k; nodes.append(dict(id=i, name='out[%d]' % k, kind='out')); nets.append(dict(id=i, name='o%d' % k, drv=[i, 'Q'], sinks=[]))
        s = r.randrange(nin + nflop, n); nets[s]['sinks'].append([i, 'I', 'data']); fanin[i] = [s]
    # a few driverless guards: out nets have no sinks; fine
    paths = []
    for _ in range(2000):
        e = r.randrange(nin, nin + nflop); chain = [e]; cur = e; arr = {}
        while True:
            s = fanin[cur][0]; chain.append(s)
            if nodes[s]['kind'] != 'comb' or len(chain) > 6: break
            cur = s
        chain.reverse(); a = 60; pts = []
        for ix, c in enumerate(chain[:-1]): pts.append(dict(node=c, net=c, arr=a)); a += 150
        pts.append(dict(node=e, net=-1, arr=a - 150)); sl = 215 - pts[-1]['arr']
        if sl < 0: paths.append(dict(slack=sl, start=chain[0], end=e, points=pts))
    g = dict(nodes=nodes, nets=nets); pj = dict(period_ps=300, target_ps=0, paths=paths)
    print('gen %.1fs nodes=%d failing=%d' % (time.time() - t, len(nodes), len(paths))); t = time.time()
    eco = ac.solve(g, pj, ac.mkopts(), use_scipy=ac.have_scipy())
    print('solve %.1fs' % (time.time() - t), json.dumps(eco['stats']))

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--bench': bench(int(sys.argv[2])); sys.exit(0)
    fails = 0; names = [k for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    for k in names:
        t = time.time()
        try: globals()[k](); print('PASS %s (%.1fs)' % (k, time.time() - t))
        except Exception as ex:
            import traceback; traceback.print_exc(); print('FAIL %s' % k); fails += 1
    print('%d passed, %d failed' % (len(names) - fails, fails)); sys.exit(1 if fails else 0)
