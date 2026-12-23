#!/usr/bin/env python3
"""shannon_late.py IN.json TOP OUT.json --late=PORT[,PORT] [--min-depth=N]     (QC-PIPE-RTL 2026-12-23)

Fallback of the glue repair: used only if the kit misses its budget with the replica flops and depth_opt.py --late alone.
Same function, same flops, same cycles.  For every flop whose D (or enable E) input depends on a late input L through at least N gate levels, the cone
between L and D is built twice, once with L = 0 and once with L = 1 (constants folded), and D = MUX(S = L, A = cone0, B = cone1).  L is then
one mux from D whatever the cone looked like.  Cells outside the cone are shared; flops, ports and the other cones are untouched.
Run after depth_opt.py and before bound_record_graph.py; the result is proven by prove_rewrite.py and the yosys SAT like the rest."""
import importlib.util, json, os, sys
from collections import Counter

_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('depth_opt', os.path.join(_here, 'depth_opt.py'))
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)

# net ids are >= 2 in yosys JSON; the Python ints 0 and 1 are the constants inside this module ("0"/"1" strings outside)
FN = {'$_AND_': lambda a, b: a & b, '$_OR_': lambda a, b: a | b, '$_XOR_': lambda a, b: a ^ b, '$_XNOR_': lambda a, b: 1 ^ a ^ b,
      '$_NAND_': lambda a, b: 1 ^ (a & b), '$_NOR_': lambda a, b: 1 ^ (a | b), '$_ANDNOT_': lambda a, b: a & (1 ^ b),
      '$_ORNOT_': lambda a, b: a | (1 ^ b)}


def shannon(m, late_bits, min_depth=4):
    net = D.Net(m)
    cells = m['cells']
    top = max([b for c in cells.values() for bs in c['connections'].values() for b in bs if isinstance(b, int)] + [m_max(m)]) + 1
    st = {'n': top, 'u': 0}

    def out(x):
        return str(x) if x in (0, 1) else x

    def mk(typ, ins):
        y = st['n']; st['n'] += 1; st['u'] += 1
        pins = dict(zip('ABS', ins)) if typ == '$_MUX_' else dict(zip('AB', ins))
        cells[f'shannon_{st["u"]}'] = {'type': typ, 'parameters': {}, 'attributes': {},
                                       'connections': {**{k: [out(v)] for k, v in pins.items()}, 'Y': [y]},
                                       'port_directions': {**{k: 'input' for k in pins}, 'Y': 'output'}}
        return y

    dep = {}

    def depth(bit):
        if bit in dep:
            return dep[bit]
        if bit in late_bits:
            dep[bit] = 0
            return 0
        n = net.drv.get(bit); r = None
        if n is not None and not D.is_ff(net.cells[n]):
            c = net.cells[n]
            for p, bs in c['connections'].items():
                if c['port_directions'][p] == 'input' and isinstance(bs[0], int):
                    x = depth(bs[0])
                    if x is not None:
                        x += 0 if c['type'] == '$_NOT_' else 1
                        r = x if r is None else max(r, x)
        dep[bit] = r
        return r

    memo = {}

    def build(bit, lv):
        if not isinstance(bit, int):
            return int(bit)
        if bit in late_bits:
            return lv
        if depth(bit) is None:
            return bit
        k = (bit, lv)
        if k in memo:
            return memo[k]
        c = net.cells[net.drv[bit]]; t = c['type']
        ins = [build(c['connections'][p][0], lv) for p in 'ABS' if p in c['connections'] and c['port_directions'][p] == 'input']
        if t == '$_NOT_':
            r = 1 ^ ins[0] if ins[0] in (0, 1) else mk(t, ins)
        elif t == '$_MUX_':
            a, b, s = ins
            r = (b if s else a) if s in (0, 1) else (a if a == b else mk(t, ins))
        else:
            a, b = ins
            if a in (0, 1) and b in (0, 1):
                r = FN[t](a, b)
            elif a in (0, 1) or b in (0, 1):
                r = fold1(t, a, b, mk)
            else:
                r = mk(t, ins)
        memo[k] = r
        return r

    lb = min(late_bits); done = 0
    for n, c in list(cells.items()):
        if not D.is_ff(c):
            continue
        for pin in ('D', 'E'):                      # data and clock-enable of the flop
            if pin not in c['connections'] or not isinstance(c['connections'][pin][0], int):
                continue
            d = c['connections'][pin][0]; x = depth(d)
            if x is None or x < min_depth:
                continue
            d0, d1 = build(d, 0), build(d, 1)
            c['connections'][pin] = [out(d0 if d0 == d1 else mk('$_MUX_', [d0, d1, lb]))]
            done += 1
    return done


def m_max(m):
    return max([b for p in m['ports'].values() for b in p['bits'] if isinstance(b, int)] + [2])


def fold1(t, a, b, mk):
    """2-input gate with exactly one constant input -> net or constant"""
    if t == '$_ANDNOT_':                  # a & ~b
        return (mk_not(mk, b) if a else 0) if a in (0, 1) else (0 if b else a)
    if t == '$_ORNOT_':                   # a | ~b
        return (1 if a else mk_not(mk, b)) if a in (0, 1) else (a if b else 1)
    c, x = (a, b) if a in (0, 1) else (b, a)
    if t == '$_AND_':  return x if c else 0
    if t == '$_OR_':   return 1 if c else x
    if t == '$_XOR_':  return mk_not(mk, x) if c else x
    if t == '$_XNOR_': return x if c else mk_not(mk, x)
    if t == '$_NAND_': return mk_not(mk, x) if c else 1
    if t == '$_NOR_':  return 0 if c else mk_not(mk, x)
    raise ValueError(t)


def mk_not(mk, x):
    return mk('$_NOT_', [x])


def main(argv):
    src, top, dst = argv[1:4]
    late, mind = [], 4
    for a in argv[4:]:
        if a.startswith('--late='): late = a[7:].split(',')
        if a.startswith('--min-depth='): mind = int(a[12:])
    d = json.load(open(src)); m = d['modules'][top]
    bits = {b for nm in late for b in m['ports'][nm]['bits'] if isinstance(b, int)}
    before = max(D.ff_depths(D.Net(m), D.UNIT))
    n = shannon(m, bits, mind)
    after = max(D.ff_depths(D.Net(m), D.UNIT))
    json.dump(d, open(dst, 'w'))
    print(f'shannon_late: {n} flop cones split on {late}; register max unit levels {before:.0f} -> {after:.0f}; '
          f'cells {dict(Counter(c["type"] for c in m["cells"].values()))}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
