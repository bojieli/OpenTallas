#!/usr/bin/env python3
"""gatesim.py REF.json NEW.json lags.json trace.json [--cycles N] [--seed S]
Cycle lock-step of the two flattened AS-BUILT bound netlists, gate by gate (flops, async reset, lock-up latches as
wires), 64 independent random column-word streams bit-parallel.  Compute cores (ROM elements, cfg7 sequencers, BF
front, BF columns, return nodes, ROMs) are replaced by identical time-invariant one-register stubs whose every output
bit is a hash of the core's input bits; stations, q-banks and plan seams are their real RTL.  Every input pin of every
element / sequencer / BF core on a forward arc must equal the reference exactly lags[core] edges later."""
import json, sys, random, collections, argparse
ap = argparse.ArgumentParser(); ap.add_argument('ref'); ap.add_argument('new'); ap.add_argument('lags'); ap.add_argument('arcs')
ap.add_argument('--cycles', type=int, default=700); ap.add_argument('--seed', type=int, default=1); a = ap.parse_args()
W = 64; M = (1 << W) - 1; T0 = 80
lags = json.load(open(a.lags))
short = lambda x: x.replace('u_bound.u_u_', '')
def load(p):
    j = json.load(open(p))
    m = [m for m in j['modules'].values() if int(str(m.get('attributes', {}).get('top', '0')), 2)][0]
    return m
class Sim:
    def __init__(s, path, rsi_ones):
        m = s.m = load(path); s.rsi = rsi_ones
        s.val = collections.defaultdict(int); s.val['1'] = M; s.val['0'] = 0; s.val['x'] = 0; s.val['z'] = 0
        s.flops = []; s.cores = {}; comb = []; drv = {}
        s.topin = {pn: p['bits'] for pn, p in m['ports'].items() if p['direction'] == 'input'}
        for cn, c in m['cells'].items():
            t = c['type']; k = c['connections']
            if t == '$scopeinfo': continue
            if t == '$_DFF_P_': s.flops.append((k['Q'][0], k['D'][0], None))
            elif t == '$_DFF_PN0_': s.flops.append((k['Q'][0], k['D'][0], k['R'][0])); comb.append((('&', k['Q'][0], k['R'][0]), k['Q'][0]))
            elif t.startswith('$_DLATCH_'): assert set(k) == {'E', 'D', 'Q'}; comb.append((('b', k['D'][0]), k['Q'][0]))
            elif t in ('$_NOT_', '$_AND_', '$_OR_', '$_XOR_', '$_MUX_', '$_NAND_', '$_NOR_', '$_XNOR_', '$_ANDNOT_', '$_ORNOT_'):
                comb.append(((t,) + tuple(k[p][0] for p in ('A', 'B', 'S') if p in k), k['Y'][0]))
            else:
                assert not t.startswith('$'), t
                ins = [(p, i, b) for p, d in sorted(c['port_directions'].items()) if d != 'output' for i, b in enumerate(c['connections'][p])]
                outs = [(p, i, b) for p, d in sorted(c['port_directions'].items()) if d == 'output' for i, b in enumerate(c['connections'][p])]
                s.cores[cn] = (t, ins, outs)
        # stubs: each output bit = registered xor of three data input bits (+ their rotations), chosen by core / bit name
        s.stubs = []
        for cn, (t, ins, outs) in s.cores.items():
            data = [(p, i, b) for p, i, b in ins if p not in ('clk', 'ck', 'io_clk', 'io_n', 'io_w', 'io_e', 'rs', 'rst_n', 'rst')]
            rng = random.Random('stub ' + cn); order = list(range(len(data))); rng.shuffle(order)
            for j, (p, i, b) in enumerate(outs):
                if not data: continue
                if p in ('st', 'fo', 'fault', 'busy'): continue        # status outputs: quiet (not part of the stage)
                pick = [data[order[(3 * j + q) % len(data)]][2] for q in range(3)]
                s.stubs.append((b, pick, rng.randrange(1, W)))
        # topological order of the combinational part; flop outputs of DFF_PN0 = state & R
        s.state = {q: 0 for q, _, _ in s.flops}; s.sstate = {x[0]: 0 for x in s.stubs}
        cdrv = {y: op for op, y in comb}; order = []; mark = {}
        for y in cdrv:
            st = [y]
            while st:
                n = st[-1]
                if mark.get(n) == 2: st.pop(); continue
                op = cdrv[n]; deps = op[2:] if op[0] == '&' else op[1:]
                if mark.get(n) != 1:
                    mark[n] = 1
                    p = [d for d in deps if d in cdrv and mark.get(d) != 2]
                    assert not any(mark.get(d) == 1 for d in p), 'comb loop'
                    if p: st.extend(p); continue
                mark[n] = 2; order.append(n); st.pop()
        s.order = [(cdrv[y], y) for y in order]
        s.plain = [(q, d, r) for q, d, r in s.flops]
    def step(s, inputs):
        v = s.val
        for pn, bits in s.topin.items():
            for i, b in enumerate(bits): v[b] = inputs[pn][i]
        for q, _, r in s.flops:
            if r is None: v[q] = s.state[q]
        for b in s.sstate: v[b] = s.sstate[b]
        for op, y in s.order:
            o = op[0]
            if o == 'b': v[y] = v[op[1]]
            elif o == '&': v[y] = s.state[op[1]] & v[op[2]]
            elif o == '$_NOT_': v[y] = ~v[op[1]] & M
            elif o == '$_AND_': v[y] = v[op[1]] & v[op[2]]
            elif o == '$_OR_': v[y] = v[op[1]] | v[op[2]]
            elif o == '$_XOR_': v[y] = v[op[1]] ^ v[op[2]]
            elif o == '$_MUX_': v[y] = (v[op[2]] & v[op[3]]) | (v[op[1]] & ~v[op[3]] & M)
            elif o == '$_NAND_': v[y] = ~(v[op[1]] & v[op[2]]) & M
            elif o == '$_NOR_': v[y] = ~(v[op[1]] | v[op[2]]) & M
            elif o == '$_XNOR_': v[y] = ~(v[op[1]] ^ v[op[2]]) & M
            elif o == '$_ANDNOT_': v[y] = v[op[1]] & ~v[op[2]] & M
            elif o == '$_ORNOT_': v[y] = (v[op[1]] | ~v[op[2]]) & M
    def clock(s):
        v = s.val
        s.state = {q: (v[d] if r is None else v[d] & v[r]) for q, d, r in s.flops}
        ns = {}
        for b, pick, rot in s.stubs:
            x = v[pick[0]]; y = v[pick[1]]; z = v[pick[2]]
            ns[b] = x ^ (((y << rot) | (y >> (W - rot))) & M) ^ (((z << 7) | (z >> (W - 7))) & M)
        s.sstate = ns
arcs = json.load(open(a.arcs))['arcs']
# plan-seam reader flags (forwarded reset-sync bits inside frame_int_i0) are held at 1 after reset: the arcs into
# pl_seam rsi pins name them in the core-level trace
rsi_bits = json.load(open(a.arcs.replace('.json', '.rsi.json')))
A, B = Sim(a.ref, rsi_bits), Sim(a.new, rsi_bits)
# forward pins to compare
sinks = []
for cn, (t, ins, outs) in B.cores.items():
    n = short(cn)
    if n.startswith('n2') or n not in lags: continue
    assert cn in A.cores
    ai = {(p, i): b for p, i, b in A.cores[cn][1]}
    for p, i, b in ins:
        if p in ('clk', 'ck', 'io_clk', 'io_n', 'io_w', 'io_e', 'rs', 'rst_n', 'rst', 'e_st', 'si', 'fi', 'e0', 'e1', 'nf', 'c0', 'c1') and not n.startswith('e13w') and not n.startswith('e13e'): continue
        sinks.append((n, p, i, ai[(p, i)], b, lags[n]))
D = max(s_[5] for s_ in sinks) + 1
rng = random.Random(a.seed)
hist = []; mism = collections.Counter(); first = {}; tog = collections.Counter(); samples = 0
for t in range(a.cycles):
    inp = {}
    for pn, bits in A.topin.items():
        if pn.startswith('clk'): inp[pn] = [0] * len(bits)
        elif pn == 'arst_n': inp[pn] = [M if t >= 5 else 0] * len(bits)
        else:
            quiet = t < 40 or t > a.cycles - 40
            inp[pn] = [0 if quiet else rng.getrandbits(W) for i in range(len(bits))]
            for q, i in rsi_bits:
                if q == pn: inp[pn][i] = M if t >= 8 else 0
    A.step(inp); B.step(inp)
    hist.append([A.val[s_[3]] for s_ in sinks])
    if t >= T0:
        for k, (n, p, i, ab, bb, lg) in enumerate(sinks):
            x = B.val[bb]; w = hist[t - lg][k]; samples += 1
            if x != w:
                mism[(n, p)] += 1; first.setdefault((n, p), t)
            if w != hist[t - lg - 1][k]: tog[(n, p)] += 1
    if len(hist) > D + 2: hist[t - D - 2] = None
    A.clock(); B.clock()
pins = sorted({(s_[0], s_[1]) for s_ in sinks})
quiet = [q for q in pins if not tog[q]]
print('lock-step cycles=%d lanes=%d seed=%d forward pins=%d pin bits=%d compared bit-samples=%d' % (a.cycles, W, a.seed, len(pins), len(sinks), samples * W))
for q in pins:
    if q[0] == 'e13': print('  PIN e13.%-8s lag %d toggling bit-edges %d mismatching bit-edges %d' % (q[1], lags['e13'], tog[q], mism[q]))
for q, n in sorted(mism.items()): print('  MISMATCH %s.%s bit-edges %d first edge %d' % (q[0], q[1], n, first[q]))
print('never toggling pins:', len(quiet), quiet[:30])
print('ASBUILT_LOCKSTEP', 'PASS' if not mism else 'FAIL', 'mismatching pins=%d' % len(mism))
