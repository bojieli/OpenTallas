#!/usr/bin/env python3
"""lagtrace.py REF.json NEW.json [--out R.json]
Retiming check of two flattened bound netlists (yosys write_json, every hard core a black box).  For every core input bit
and top output bit: the set of (source core output / top input bit, flop count) reached backwards through the glue.
Latches count 0, async resets and clocks are not data.  NEW is a retiming of REF iff the same sources feed every sink bit
and there are integer lags r (r(TOP)=0) with  w_new = w_ref + r(sink) - r(source)  on every arc."""
import json, sys, collections
def load(p):
    j = json.load(open(p))
    top = [m for m in j['modules'].values() if int(str(m.get('attributes', {}).get('top', '0')), 2)]
    assert len(top) == 1
    m = top[0]; drv = {}; cores = {}; gates = {}
    for pn, pt in m['ports'].items():
        if pt['direction'] == 'input':
            for i, b in enumerate(pt['bits']): drv[b] = ('top', pn, i)
    for cn, c in m['cells'].items():
        t = c['type']
        if t == '$scopeinfo': continue
        if t.startswith('$_'):
            q = c['connections'].get('Q') or c['connections'].get('Y'); drv[q[0]] = ('gate', cn); gates[cn] = c
        else:
            assert 'port_directions' in c, (cn, t)
            cores[cn] = c
            for pn, d in c['port_directions'].items():
                if d == 'output':
                    for i, b in enumerate(c['connections'][pn]): drv[b] = ('core', cn, pn, i)
    return m, drv, cores, gates
def fanin(c):
    t = c['type']; k = c['connections']
    if t.startswith('$_DLATCH'): return [(k['D'][0], 0)]
    if t.startswith(('$_DFF', '$_SDFF', '$_ALDFF', '$_FF')):
        s = [(k['D'][0], 1)]
        if 'E' in k: s.append((k['E'][0], 1))
        if t.startswith('$_SDFF') and 'R' in k: s.append((k['R'][0], 1))
        return s
    return [(v[0], 0) for p, v in k.items() if p != 'Y']
class T:
    def __init__(s, path):
        s.m, s.drv, s.cores, s.gates = load(path); s.memo = {}; s.loops = 0
    def src(s, bit):
        if not isinstance(bit, int): return frozenset()
        if bit in s.memo: return s.memo[bit]
        stack = [bit]; on = set()
        while stack:
            b = stack[-1]
            if b in s.memo: stack.pop(); continue
            d = s.drv.get(b)
            if d is None: s.memo[b] = frozenset([(('undriven',), 0)]); stack.pop(); continue
            if d[0] != 'gate': s.memo[b] = frozenset([(d, 0)]); stack.pop(); continue
            fi = [(x, w) for x, w in fanin(s.gates[d[1]]) if isinstance(x, int)]
            if b not in on:
                on.add(b)
                pend = [x for x, _ in fi if x not in s.memo and x not in on]
                if pend: stack.extend(pend); continue
            out = set()
            for x, w in fi:
                if x in s.memo: out |= {(k, n + w) for k, n in s.memo[x]}
                elif x != b: s.loops += 1; out.add((('loop', s.gates[d[1]]['type']), 0))
                # direct self hold (D = mux(Q, ..)) adds no source
            s.memo[b] = frozenset(out); on.discard(b); stack.pop()
        return s.memo[bit]
    def sinks(s):
        for cn, c in s.cores.items():
            for pn, d in c['port_directions'].items():
                if d != 'output':
                    for i, b in enumerate(c['connections'][pn]): yield (cn, pn, i), b
        for pn, p in s.m['ports'].items():
            if p['direction'] == 'output':
                for i, b in enumerate(p['bits']): yield ('TOP', pn, i), b
def isclk(x): return x[0][0] == 'top' and x[0][1].startswith('clk')
def main():
    a, b = T(sys.argv[1]), T(sys.argv[2])
    ca, cb = set(a.cores), set(b.cores)
    print('cores ref %d new %d  only-ref %s  only-new %s' % (len(ca), len(cb), sorted(ca - cb)[:20], sorted(cb - ca)[:20]))
    print('core type differences', [(c, a.cores[c]['type'], b.cores[c]['type']) for c in ca & cb if a.cores[c]['type'] != b.cores[c]['type']][:10])
    sa, sb = dict(a.sinks()), dict(b.sinks())
    print('sink bits ref %d new %d' % (len(sa), len(sb)), 'only-ref', len(set(sa) - set(sb)), 'only-new', len(set(sb) - set(sa)))
    arcs = collections.defaultdict(collections.Counter); bad = []; ex = {}
    def node(k): return 'TOP' if k[0] == 'top' else (k[1] if k[0] == 'core' else k[0])
    for k in sorted(set(sa) & set(sb)):
        x = {t for t in a.src(sa[k]) if not isclk(t)}; y = {t for t in b.src(sb[k]) if not isclk(t)}
        kx = collections.defaultdict(list); ky = collections.defaultdict(list)
        for s_, w in x: kx[s_].append(w)
        for s_, w in y: ky[s_].append(w)
        if set(kx) != set(ky): bad.append((k, 'sources', sorted(set(kx) - set(ky))[:3], sorted(set(ky) - set(kx))[:3])); continue
        for s_ in kx:
            u, v = sorted(kx[s_]), sorted(ky[s_])
            ds = {q - p for p, q in zip(u, v)} if len(u) == len(v) else None
            if ds is None or len(ds) != 1: bad.append((k, 'depthset', s_, u, v)); continue
            d = ds.pop()
            if s_[0] in ('loop', 'undriven'): 
                if d: bad.append((k, 'loopdepth', s_, u, v))
                continue
            key = (node(s_), s_[2] if s_[0] == 'core' else s_[1], k[0], k[1]); arcs[key][d] += 1
            ex.setdefault(key + (d,), (k, s_, u, v))
    print('loops ref %d new %d' % (a.loops, b.loops))
    print('sink bits with a different source set / depth multiset:', len(bad))
    g = collections.Counter((k[0][0], k[0][1], k[1]) for k in bad)
    for kk, n in g.most_common(60): print('  BAD', kk, n, next(z for z in bad if (z[0][0], z[0][1], z[1]) == kk)[2:])
    mixed = {k: dict(v) for k, v in arcs.items() if len(v) > 1}
    print('arcs', len(arcs), 'arcs with mixed bit deltas', len(mixed))
    for k, v in list(mixed.items())[:40]: print('  MIXED', k, v)
    json.dump({'arcs': [[list(k), dict(v), {str(d): [ex[k + (d,)][2], ex[k + (d,)][3]] for d in v}] for k, v in arcs.items()],
               'bad': [[list(z[0]), z[1], repr(z[2:])] for z in bad]}, open(sys.argv[3], 'w'))
    nz = collections.Counter()
    for k, v in arcs.items():
        for d, n in v.items():
            if d: nz[(k[0], k[2], k[3], d)] += n
    print('arcs with nonzero delta (src, dst, dstpin, delta): bits')
    for k, n in sorted(nz.items()): print('  ', k, n)
main()
