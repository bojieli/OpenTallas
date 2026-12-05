#!/usr/bin/env python3
"""solve.py arcs.json [solved_lags.json]: integer lag per hard core from the forward arcs; arcs classed
RESET / STATUS / FLOWCTL / RETURN / FORWARD.  FORWARD must be a perfect retiming (zero violations)."""
import json, sys, collections, re
j = json.load(open(sys.argv[1])); s = lambda x: x.replace('u_bound.u_u_', '')
arcs = [(s(k[0]), k[1], s(k[2]), k[3], int(d), n) for k, v, _ in j['arcs'] for d, n in v.items()]
def cls(a):
    src, sp, dst, dp, d, n = a
    if dp in ('rs', 'rst_n', 'rsi', 'rse') or dp.startswith('rst_o'): return 'RESET'
    if sp in ('st', 'so', 'd_st', 'fo', 'fault', 'busy') or dp in ('e_st', 'si', 'fi'): return 'STATUS'
    if sp in ('sh_free', 'bank_free'): return 'FLOWCTL'
    if re.fullmatch(r'n2\d|lpl_\d+_w', dst) or dp in ('e_r0', 'e_r1') or dst == 'TOP': return 'RETURN'
    return 'FORWARD'
by = collections.defaultdict(list)
for a in arcs: by[cls(a)].append(a)
r = {'TOP': 0}
fw = by['FORWARD']
# integer difference constraints r(dst) - r(src) = d: propagate over the forward arcs (either direction) from TOP,
# majority of bits first, then check every arc
pend = sorted(fw, key=lambda a: -a[5])
while True:
    for src, sp, dst, dp, d, n in pend:
        if (src in r) != (dst in r):
            if src in r: r[dst] = r[src] + d
            else: r[src] = r[dst] - d
            break
    else: break
rest = [a for a in by['RETURN'] if a[2] != 'TOP']
fwnodes = {a[0] for a in fw} | {a[2] for a in fw}
for _ in range(50):
    for dst in {a[2] for a in rest} - fwnodes:
        l = [a for a in rest if a[2] == dst and a[0] in r]
        if l: r[dst] = max(r[a[0]] + a[4] for a in l)
print('lags:', {k: v for k, v in sorted(r.items())})
print('forward nodes unsolved:', sorted(fwnodes - set(r)))
for c in ('FORWARD', 'FLOWCTL', 'RETURN', 'STATUS', 'RESET'):
    ok = 0; viol = []
    for src, sp, dst, dp, d, n in by[c]:
        if dst == 'TOP' or src not in r or dst not in r: continue
        if r[dst] - r[src] == d: ok += n
        else: viol.append((src, sp, dst, dp, d, r[dst] - r[src], n))
    print('%-8s arcs %d  consistent bits %d  violating arcs %d bits %d' % (c, len(by[c]), ok, len(viol), sum(v[-1] for v in viol)))
    if c != 'RESET':
        for v in sorted(viol): print('    %s.%s -> %s.%s has +%d needs +%d (%d bits)' % v)
if len(sys.argv) > 2: json.dump(r, open(sys.argv[2], 'w'))
