#!/usr/bin/env python3
"""CLK-REBAL: automatic clock rebalancer, steps 1-2 (census + useful-skew solver).  stdlib only.  Report-only: never writes a database.

  clk_rebal.py census OUTDIR [OUTDIR ...] [--levels inst,leaf,parent] [--amax 150] [--gs -42] [--gh 0]   -> one TSV row per OUTDIR (+ JSON next to it)
  clk_rebal.py solve  OUTDIR [--level leaf] [--amax 150] [--gs -42] [--gh 0] [--pair-skew 80] -> OUTDIR/rebal_plan_<level>.json

Input = what clk_rebal_dump.tcl wrote in OUTDIR: pairs_TT_max.tsv (setup, TT), pairs_FF_min.tsv (hold, FF), sinks_TT.tsv / sinks_FF.tsv.

Model (all ps).  A launch node u and a capture node v get added clock latencies a_u, a_v >= 0 (a_ref = 0 for ports / virtual clocks).  For the
related pair (u,v) with measured TT setup slack S and FF hold slack H (one pair-skew d = a_v - a_u):
    setup' = S + d      hold' = H - d          (capture later: setup gains, hold loses)
Gates (owner academic profile): setup >= gs (-42), hold >= gh (0).  Margin M = min over pairs of min(S' - gs, H' - gh).
  * a pair with S + H < gs + gh can not be fixed by ANY d (census: PROVEN-UNFIXABLE); a pair with both sides inside one node (same leaf) has d = 0.
  * maximising M is a max-min over a system of DIFFERENCE constraints (d_uv in [gs + M - S, H - gh - M], 0 <= a <= amax, pair-skew bound):
        feasible(M)  <=>  the constraint graph has no negative cycle  (Bellman-Ford/SPFA);   M* = bisection on M (monotone: raising M only tightens).
    This is an exact LP (dual of the max cycle-mean / parametric shortest path), solved by bisection + SPFA instead of an LP library: stdlib only,
    no solver dependency, exact to the bisection step (0.25 ps), and the infeasible side returns the limiting negative cycle (the diagnosis).
  * minimal-latency solution at M*: a_v = -dist(v -> ref) on the same graph (pointwise smallest feasible vector, so the fewest / smallest delays).
Pair-skew gate (<= 80 ps related-pair skew; CPPR credited from chain_<corner>.tsv, else none = pessimistic) is a per-pair bound on d from the sink arrivals."""
import argparse, collections, json, os, sys

REF = '<ref>'

def rd(path):
    if not os.path.exists(path): return []
    with open(path) as f: return [l.rstrip('\n').split('\t') for l in f if l.strip()]

def inst_of(pin):
    return pin.rsplit('/', 1)[0] if '/' in pin else None          # None = port / virtual clock = reference node

ASYNC_PINS = ('RESETN', 'SETN', 'RESET', 'SET', 'CLEARN', 'PRESETN')   # async pins: pair_skew.tcl excludes them from the related-pair gate
ASYNC_PAIRS = set()

def load(d):
    S, H = {}, {}
    asy, dat = set(), set()
    cnt = {'S': collections.Counter(), 'H': collections.Counter()}
    top = {'S': {}, 'H': {}}
    for kind, fn, dst in (('S', 'pairs_TT_max.tsv', S), ('H', 'pairs_FF_min.tsv', H)):
        for r in rd(os.path.join(d, fn)):
            if len(r) < 3: continue
            u, v = inst_of(r[0]), inst_of(r[1]); sl = float(r[2])
            k = (u, v)
            (asy if r[1].rsplit('/', 1)[-1] in ASYNC_PINS else dat).add(k)
            if k not in dst or sl < dst[k]: dst[k] = sl
            cnt[kind][v] += 1
            top[kind][v] = max(top[kind].get(v, -1e9), sl)
    ASYNC_PAIRS.clear(); ASYNC_PAIRS.update(asy - dat)      # a pair is exempt only when EVERY listed path of it ends at an async pin
    sinks = {}
    for corner in ('TT', 'FF'):
        for r in rd(os.path.join(d, 'sinks_%s.tsv' % corner)):
            if len(r) == 5: pin, leaf, par, amax, amin = r
            elif len(r) == 4: pin, leaf, amax, amin = r; par = '?'
            else: continue
            i = inst_of(pin)
            try: a1, a2 = float(amax), float(amin)
            except ValueError: a1 = a2 = None
            e = sinks.setdefault(i, {'leaf': leaf, 'parent': par, 'macro': pin.rsplit('/', 1)[-1] not in ('CLK', 'CLKN')})
            e[corner] = (a1, a2)
    CHAIN.clear(); _ANC.clear()
    for corner in ('TT', 'FF'):
        m = {}
        for r in rd(os.path.join(d, 'chain_%s.tsv' % corner)):
            if len(r) != 4: continue
            try: cr = float(r[2]) - float(r[3])
            except ValueError: cr = None
            m[r[0]] = (r[1], cr)
        if m: CHAIN[corner] = m
    return S, H, sinks, cnt, top

CHAIN = {}          # corner -> {clock cell: (parent clock cell, out arrival max - min or None)}  (clk_rebal_dump.tcl chain_<corner>.tsv)
_ANC = {}

def _ancestors(corner, cell):
    k = (corner, cell)
    if k not in _ANC:
        out, seen, m = [], set(), CHAIN[corner]
        while cell in m and cell not in seen:
            seen.add(cell); out.append(cell); cell = m[cell][0]
        _ANC[k] = out
    return _ANC[k]

def crpr(corner, leaf_u, leaf_v):
    """CPPR credit (ps) of a pair = arrival max - min at the deepest common clock cell of the two sink drivers; 0 without a chain dump.
    A common cell without a measured arrival falls through to its parent (shallower common point = smaller credit)."""
    if corner not in CHAIN: return 0.0
    av = set(_ancestors(corner, leaf_v))
    for c in _ancestors(corner, leaf_u):
        if c in av and CHAIN[corner][c][1] is not None: return max(0.0, CHAIN[corner][c][1])
    return 0.0

def smax_of(d, default=300.0):
    # the dump's slack cut (ps): an unlisted side of a pair is >= this (or the endpoint's last listed slack when its path list is full)
    try:
        t = open(os.path.join(d, 'dump_TT_max.log')).read()
    except OSError: return default
    return default

def build_pairs(S, H, cnt, top, K, smax_s, smax_h):
    """pairs {(u,v): (S, H, s_known, h_known)} ; unknown side = lower bound"""
    out = {}
    for k in set(S) | set(H):
        v = k[1]
        if k in S: s, sk = S[k], True
        else: s, sk = (top['S'][v] if cnt['S'][v] >= K and v in top['S'] else smax_s), False
        if k in H: h, hk = H[k], True
        else: h, hk = (top['H'][v] if cnt['H'][v] >= K and v in top['H'] else smax_h), False
        out[k] = (s, h, sk, hk)
    return out

HOLD_EXTRA = float(os.environ.get("CR_HOLD_EXTRA", "0"))   # extra FF hold margin (ps) demanded on pairs ending at a hard-macro clock pin (reset endpoints): covers run-to-run route noise
PIN_RE = os.environ.get("CR_PIN", "")                       # regex of instances whose latency is pinned at 0 (own handling, e.g. a boundary pad)

def node_of(inst, sinks, level):
    if inst is None: return REF
    e = sinks.get(inst)
    if e is None or level == 'inst': return inst
    return e.get(level, inst) if e.get(level, '?') not in ('?', 'PORT') else inst

def pair_skew_bounds(u, v, sinks, ps):
    """bounds on d = a_v - a_u from the related-pair skew gate (CPPR credit from the common-point dump when present): setup damage Lmax - Cmin - crpr <= ps, hold damage Cmax - Lmin - crpr <= ps"""
    lo, hi = -1e9, 1e9
    if u is None or v is None or u not in sinks or v not in sinks: return lo, hi
    if sinks[u].get('macro') or sinks[v].get('macro'): return lo, hi     # hard macro / ETM clock pin: the pin arrival excludes its internal insertion (CORE-CLK-COMP), so the pin-level skew is not the gate quantity
    for c in ('TT', 'FF'):
        a, b = sinks[u].get(c), sinks[v].get(c)
        if not a or not b or None in a or None in b: continue
        lmax, lmin = a; cmax, cmin = b
        cr = crpr(c, sinks[u].get('leaf'), sinks[v].get('leaf'))
        lo = max(lo, -ps - (cmin - lmax) - cr)                 # -(Cmin + crpr - Lmax + d) <= ps  =>  d >= -ps - (Cmin - Lmax) - crpr
        hi = min(hi, ps - (cmax - lmin) + cr)                  #  (Cmax - crpr - Lmin + d) <= ps  =>  d <= ps - (Cmax - Lmin) + crpr
    return min(lo, 0.0), max(hi, 0.0)       # a pair already outside the gate may only move toward it, never further (d = 0 stays feasible)

class Graph:
    """difference constraints  x_b - x_a <= w  as edge a->b weight w"""
    def __init__(s): s.e = []; s.nodes = {REF: 0}
    def nid(s, n):
        if n not in s.nodes: s.nodes[n] = len(s.nodes)
        return s.nodes[n]
    def add(s, a, b, w): s.e.append((s.nid(a), s.nid(b), w))

def spfa_to_ref(n, edges, ref=0, cap=None):
    """shortest distance FROM every node TO ref (= from ref on the reversed graph); returns (dist, None) or (None, negative-cycle node list).
    A negative cycle shows up as a cycle of the predecessor graph; it is looked for every n relaxations (LEAF-GATE 12-05: waiting for a node
    to be relaxed n times took minutes per infeasible M on 100k-pair kits)."""
    adj = [[] for _ in range(n)]
    for a, b, w in edges: adj[b].append((a, w))                 # reversed
    dist = [0.0] * n                                            # virtual super source (all 0): detects any negative cycle, ref not special
    q = collections.deque(range(n)); inq = [True] * n; pred = [-1] * n; relax = 0
    while q:
        x = q.popleft(); inq[x] = False
        dx = dist[x]
        for y, w in adj[x]:
            nd = dx + w
            if nd < dist[y] - 1e-9:
                dist[y] = nd; pred[y] = x; relax += 1
                if not inq[y]: inq[y] = True; q.append(y)
                if relax >= n:
                    relax = 0; col = [0] * n
                    for s0 in range(n):
                        z = s0; path = []
                        while z != -1 and col[z] == 0: col[z] = 1; path.append(z); z = pred[z]
                        if z != -1 and col[z] == 1: return None, path[path.index(z):][::-1]
                        for m in path: col[m] = 2
    return dist, None

def build(pairs, sinks, level, M, amax, gs, gh, ps, ports=True, r=1.0):
    g = Graph(); g.nid(REF); same_cap = 1e9; used = []
    for (u, v), (s, h, sk, hk) in pairs.items():
        Mp = M
        if (u is None or v is None):
            if not ports: continue
            # port / virtual-clock pair: the reference is fixed, so skew can only hurt or help it by the group's own shift.  It must not get WORSE
            # than it is now (or than the target): its margin floor is min(M, current margin); data-path levers (pads) own the rest.
            Mp = min(M, s - gs, h - gh)
        a, b = node_of(u, sinks, level), node_of(v, sinks, level)
        if a == b:
            if a != REF: same_cap = min(same_cap, s - gs, h - gh)
            continue
        # prune (below) pairs that no allowed skew can bind at this M (slack gates AND pair-skew bound, for every |d| <= amax)
        hx = HOLD_EXTRA if (v is not None and sinks.get(v, {}).get("macro")) else 0.0
        lo, hi = (gs + Mp - s) / r, h - gh - Mp - hx      # d (FF latency difference) in [lo, hi]; setup sees r*d (TT delay cells are slower)
        plo, phi = pair_skew_bounds(u, v, sinks, ps) if (ps and (u, v) not in ASYNC_PAIRS) else (-1e9, 1e9)
        far = s - gs - Mp >= amax and h - gh - Mp >= amax
        if far and plo <= -amax and phi >= amax: continue     # neither the slack gates nor the pair-skew gate can bind (LEAF-GATE 12-05: pruning on slack alone dropped binding pair-skew bounds)
        lo, hi = max(lo, plo), min(hi, phi)
        g.add(a, b, hi); g.add(b, a, -lo); used.append((u, v, a, b))
    import re as _re
    pin = _re.compile(PIN_RE) if PIN_RE else None
    for n in list(g.nodes):
        if n != REF: g.add(REF, n, 0.0 if (pin and isinstance(n, str) and pin.search(n)) else amax); g.add(n, REF, 0.0)
    return g, same_cap, used

def feasible(pairs, sinks, level, M, amax, gs, gh, ps, ports=True, r=1.0):
    g, same_cap, used = build(pairs, sinks, level, M, amax, gs, gh, ps, ports, r)
    if M > same_cap + 1e-9: return False, None, None, g, 'same-node pair (skew-immune) caps M at %.1f' % same_cap
    dist, cyc = spfa_to_ref(len(g.nodes), g.e)
    if dist is None:
        inv = {i: n for n, i in g.nodes.items()}
        return False, None, [inv[c] for c in cyc], g, 'negative cycle'
    ref = dist[0]
    return True, {n: -(dist[i] - ref) for n, i in g.nodes.items() if n != REF}, None, g, ''

def solve_level(pairs, sinks, level, amax, gs, gh, ps, lo=-5000.0, hi=60.0, ports=True, r=1.0):
    ok, x, cyc, g, why = feasible(pairs, sinks, level, lo, amax, gs, gh, ps, ports, r)
    if not ok: return {'M': None, 'why': 'infeasible even at M=%.0f: %s' % (lo, why), 'cycle': cyc, 'x': {}}
    best = (lo, x)
    while hi - lo > 0.25:
        mid = (lo + hi) / 2
        ok, x, cyc, g, why = feasible(pairs, sinks, level, mid, amax, gs, gh, ps, ports, r)
        if ok: lo = mid; best = (mid, x)
        else: hi = mid
    M, x = best
    ok, _, cyc, g, why = feasible(pairs, sinks, level, M + 0.5, amax, gs, gh, ps, ports, r)
    lim = None if ok else {'why': why, 'cycle': cyc}
    return {'M': M, 'x': {n: v for n, v in x.items() if v > 1e-6}, 'limit': lim}

def baseline(pairs, gs, gh):
    m0 = 1e9; fail = 0; unf = 0; unf_known = 0
    for (u, v), (s, h, sk, hk) in pairs.items():
        mg = min(s - gs, h - gh)
        if mg < m0: m0 = mg
        if mg < 0:
            fail += 1
            if s + h < gs + gh:
                unf += 1
                if sk and hk: unf_known += 1
    return m0, fail, unf, unf_known

def census_one(d, levels, amax, gs, gh, ps, K=8, smax=300.0):
    S, H, sinks, cnt, top = load(d)
    pairs = build_pairs(S, H, cnt, top, K, smax, smax)
    m0, fail, unf, unf_known = baseline(pairs, gs, gh)
    fails = [(k, v) for k, v in pairs.items() if min(v[0] - gs, v[1] - gh) < 0]
    ep_fail = {k[1] for k, v in fails}
    ep_unf = {k[1] for k, v in fails if v[0] + v[1] < gs + gh and v[2] and v[3]}
    kinds = collections.Counter()
    for (u, v), (s, h, sk, hk) in fails:
        kinds[('port' if (u is None or v is None) else 'reg') + ('-setup' if s < gs else '') + ('-hold' if h < gh else '')] += 1
    row = {'dir': d, 'pairs': len(pairs), 'M0': round(m0, 2), 'fail_pairs': fail, 'unfixable_pairs_proven': unf_known, 'unfixable_pairs_lb_only': unf - unf_known,
           'fail_endpoints': len(ep_fail), 'unfixable_endpoints_proven': len(ep_unf), 'fail_pair_kinds': dict(kinds), 'solves': {}}
    def go(tag, lv, am, p, ports):
        # baseline (a = 0) is feasible by construction (pair-skew bounds always contain d = 0), so M* >= M0: bisect on [M0, 60]
        r = solve_level(pairs, sinks, lv, am, gs, gh, p, lo=min(m0, 59.0) - 0.5, hi=60.0, ports=ports)
        row['solves'][tag] = {'M': r['M'], 'shifted': len(r['x']), 'max_added_ps': round(max(r['x'].values()), 1) if r['x'] else 0,
                              'limit': (r.get('limit') or {}).get('why') if r.get('limit') else r.get('why'), 'cycle': (r.get('limit') or {}).get('cycle', r.get('cycle'))}
    # gated = owner gates as built (amax, 80 ps related-pair skew); theory = unbounded latency, no pair-skew gate (is skew EVER enough?)
    for lv in levels:
        if lv == 'inst': continue            # per-sink gated solve only in `solve` (census keeps the realisable group level + the theory bound)
        go('gated_%s' % lv, lv, amax, ps, True); go('gated_%s_noport' % lv, lv, amax, ps, False)
    go('theory_inst', 'inst', 2000.0, 0, True); go('theory_inst_noport', 'inst', 2000.0, 0, False)
    sv = row['solves']
    port_fail = any(k.startswith('port') for k in kinds)      # failing port / virtual-clock pairs: skew can not repair them (fixed reference)
    def ok(tag): return sv[tag]['M'] is not None and sv[tag]['M'] >= 0
    gl = [lv for lv in levels if lv != 'inst']
    row['verdict'] = ('PASS-ALREADY' if m0 >= 0 else
                      'SKEW-FIXABLE' if (not port_fail and any(ok('gated_%s' % lv) for lv in gl)) else
                      'SKEW-FIXABLE-EXCEPT-PORT-PAIRS' if any(ok('gated_%s_noport' % lv) for lv in gl) else
                      'GATE-LIMITED' if ok('theory_inst') or ok('theory_inst_noport') else 'NOT-FIXABLE-BY-SKEW')
    return row

def worst(d):
    S, H, sinks, cnt, top = load(d)
    return (min(S.values()) if S else None), (min(H.values()) if H else None)

def accept(base, new, gs, gh, eps=0.5):
    """keep-only-if-better: KEEP when the worst gate margin improves by > eps and no gate that passed before fails now; else RESTORE (caller keeps the old DB)"""
    bs, bh = worst(base); ns, nh = worst(new)
    if None in (bs, bh, ns, nh): return {'decision': 'RESTORE', 'why': 'missing dump'}
    mb, mn = min(bs - gs, bh - gh), min(ns - gs, nh - gh)
    reg = [g for g, b, n in (('setup', bs - gs, ns - gs), ('hold', bh - gh, nh - gh)) if b >= 0 and n < 0]
    keep = (mn > mb + eps) and not reg
    return {'decision': 'KEEP' if keep else 'RESTORE', 'margin_before': round(mb, 2), 'margin_after': round(mn, 2), 'setup_ws_before': bs, 'setup_ws_after': ns,
            'hold_ws_before': bh, 'hold_ws_after': nh, 'regressed_gates': reg}

def groups_from_plan(plan, sinks, level_inst_plan, quant=0.0, min_ps=8.0, corner='ff'):
    """per-sink plan {inst: add_ps_FF} -> TOOL-SINKLAT declaration list: sinks with (quantised) equal delay share one group (regex on instance names)"""
    import re
    bins = collections.defaultdict(list)
    for inst, a in level_inst_plan.items():
        if a >= min_ps: bins[(round(a / 10.0) * 10 if not quant else round(a / quant) * quant, bool(sinks.get(inst, {}).get('macro')))].append(inst)   # mode sinks skips hard macros
    out = []
    for (dly, mac), mem in sorted(bins.items()):
        out.append({'name': ('mc%d' if mac else 'rb%d') % dly, 'mode': 'macro' if mac else 'sinks', 'sinks': '^(' + '|'.join(re.escape(m) for m in sorted(mem)) + ')$', 'delay_ps': float(max(dly, min_ps)), 'tol_ps': 6.0, 'corner': corner})
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    pa = sp.add_parser('accept'); pa.add_argument('base'); pa.add_argument('new'); pa.add_argument('--gs', type=float, default=-42.0); pa.add_argument('--gh', type=float, default=0.0)
    pg = sp.add_parser('groups'); pg.add_argument('dir'); pg.add_argument('--out', required=True); pg.add_argument('--target', type=float, default=10.0); pg.add_argument('--amax', type=float, default=150.0)
    pg.add_argument('--pair-skew', type=float, default=80.0); pg.add_argument('--ratio', type=float, default=0.0)
    for n in ('census', 'solve'):
        p = sp.add_parser(n); p.add_argument('dirs', nargs='+'); p.add_argument('--amax', type=float, default=150.0)
        p.add_argument('--gs', type=float, default=-42.0); p.add_argument('--gh', type=float, default=0.0)
        p.add_argument('--pair-skew', type=float, default=80.0); p.add_argument('--levels', default='inst,leaf'); p.add_argument('--level', default='leaf'); p.add_argument('--ratio', type=float, default=0.0, help='TT/FF delay ratio of the delay cells (default: median sink arrival ratio)'); p.add_argument('--target', type=float, default=10.0, help='plan: stop at this margin over the gates (ps), smallest latencies'); p.add_argument('--internal-only', action='store_true', help='solve: ignore port / virtual-clock pairs (fixed reference)')
    a = ap.parse_args()
    if a.cmd == 'accept':
        r = accept(a.base, a.new, a.gs, a.gh); print(json.dumps(r)); sys.exit(0 if r['decision'] == 'KEEP' else 3)
    if a.cmd == 'groups':
        import statistics
        S, H, sinks, cnt, top = load(a.dir); pairs = build_pairs(S, H, cnt, top, 8, 300.0, 300.0)
        rat = [v['TT'][0] / v['FF'][0] for v in sinks.values() if v.get('TT') and v.get('FF') and v['TT'][0] and v['FF'][0]]
        ratio = a.ratio or (statistics.median(rat) if rat else 1.3)
        g, x = -42.0, 0.0
        NOP = not os.environ.get('CR_NO_PORTS')   # ports fixed by boundary pads: skew need not protect them
        r = solve_level(pairs, sinks, 'inst', a.amax, g, x, a.pair_skew, ports=NOP, r=ratio)
        if r['M'] is not None and r['M'] > a.target:
            ok, xx, cyc, gr, why = feasible(pairs, sinks, 'inst', a.target, a.amax, g, x, a.pair_skew, NOP, ratio)
            if ok: r = {'M': a.target, 'x': {n: v for n, v in xx.items() if v > 1e-6}}
        grp = groups_from_plan(None, sinks, r['x'])
        json.dump(grp, open(a.out, 'w'), indent=1)
        print('predicted margin %s (before %.2f); %d sinks in %d groups' % (r['M'], baseline(pairs, g, x)[0], len(r['x']), len(grp))); return
    if a.cmd == 'census':
        lv = a.levels.split(',')
        for d in a.dirs:
            r = census_one(d, lv, a.amax, a.gs, a.gh, a.pair_skew)
            json.dump(r, open(os.path.join(d, 'census.json'), 'w'), indent=1)
            sv = r['solves']
            print('%s\t%s\tM0=%s\tfail_ep=%d\tfail_pairs=%d\tunfix_proven=%d\t%s' % (os.path.basename(d.rstrip('/')), r['verdict'], r['M0'], r['fail_endpoints'], r['fail_pairs'], r['unfixable_pairs_proven'],
                  ' '.join('%s=%s' % (k, None if v['M'] is None else round(v['M'], 1)) for k, v in sv.items())))
    else:
        d = a.dirs[0]; S, H, sinks, cnt, top = load(d); pairs = build_pairs(S, H, cnt, top, 8, 300.0, 300.0)
        import statistics
        rat = [v['TT'][0] / v['FF'][0] for v in sinks.values() if v.get('TT') and v.get('FF') and v['TT'][0] and v['FF'][0]]
        ratio = a.ratio or (statistics.median(rat) if rat else 1.3)
        r = solve_level(pairs, sinks, a.level, a.amax, a.gs, a.gh, a.pair_skew, ports=not a.internal_only, r=ratio)
        if r['M'] is not None and a.target is not None and r['M'] > a.target:
            ok, x, cyc, g, why = feasible(pairs, sinks, a.level, a.target, a.amax, a.gs, a.gh, a.pair_skew, not a.internal_only, ratio)
            if ok: r = {'M': a.target, 'x': {n: v for n, v in x.items() if v > 1e-6}, 'limit': None}
        m0 = baseline(pairs, a.gs, a.gh)[0]
        out = {'schema': 'clk_rebal.plan.v1', 'ratio_tt_over_ff': ratio, 'units': 'add_ps = added FF-corner latency of the clock-net driver (leaf) / register; TT adds ratio x', 'level': a.level, 'gate_setup': a.gs, 'gate_hold': a.gh, 'amax': a.amax, 'pair_skew': a.pair_skew,
               'margin_before': m0, 'margin_after_predicted': r['M'], 'limit': r.get('limit'), 'add_ps': r['x']}
        json.dump(out, open(os.path.join(d, 'rebal_plan_%s.json' % a.level), 'w'), indent=1)
        print('M before %.2f -> predicted %s ; %d groups shifted, max +%.1f ps' % (m0, r['M'], len(r['x']), max(r['x'].values()) if r['x'] else 0))

if __name__ == '__main__': main()
