#!/usr/bin/env python3
"""Read the Engram answer wait built into a finished engine core (dsdv_eng_rr_e) from its netlist.

    eng_core_wait.py DIR [counter value offset, default 63]

DIR holds gate.aig + gate.map (yosys write_aiger -map of the core's netlist, as the equivalence flow writes them).  The lookup
closes its window at RETURN_AGE + 63: for every counter value 0..65535 and every state of the few other signals involved, the next
state of `active` is computed from the gates.  Prints RETURN_AGE; rc 1 if the netlist does not close at exactly one value."""
import sys, itertools, numpy as np, hashlib
D = sys.argv[1]; raw = open(D + '/gate.aig', 'rb').read(); nl = raw.index(b'\n'); h = raw[:nl].split(); M, I, L, O, A = map(int, h[1:6]); p = nl + 1; nxt = []
for _ in range(L + O):
    q = raw.index(b'\n', p); nxt.append(int(raw[p:q].split()[0])); p = q + 1
a0 = np.zeros(A, np.int64); a1 = np.zeros(A, np.int64)
def dec():
    global p; x = s = 0
    while True:
        b = raw[p]; p += 1; x |= (b & 127) << s
        if b < 128: return x
        s += 7
for i in range(A):
    l = 2 * (I + L + 1 + i); a0[i] = l - dec(); a1[i] = a0[i] - dec()
name = {}; N = {}
for l in open(D + '/gate.map'):
    k, i, b, n = l.rstrip('\n').split(' ', 3)
    if k in ('input', 'latch'): v = int(i) + 1 + (I if k == 'latch' else 0); name.setdefault(v, n); N[n] = v
Q = lambda r: next(v for n, v in N.items() if n.startswith('u_dut.u_lkp.u_e.' + r + '$_') and n.endswith('.QN'))
age = [Q(f'age[{i}]') for i in range(16)]; act = Q('active'); bad = Q('protocol_bad')
D_ = lambda v: nxt[v - 1 - I]
def cone(roots):
    s = set(); st = [r >> 1 for r in roots]
    while st:
        v = st.pop()
        if v in s: continue
        s.add(v)
        if v > I + L: st += [int(a0[v - I - L - 1]) >> 1, int(a1[v - I - L - 1]) >> 1]
    return s
X = np.arange(65536)
def ev(roots, val):
    c = sorted(cone(roots)); V = {0: np.zeros(65536, bool)}
    for v in c:
        if v == 0: continue
        if v <= I + L: V[v] = val[v]
        else:
            x, y = int(a0[v - I - L - 1]), int(a1[v - I - L - 1]); V[v] = (V[x >> 1] ^ bool(x & 1)) & (V[y >> 1] ^ bool(y & 1))
    return [V[r >> 1] ^ bool(r & 1) for r in roots]
print('netlist aig', hashlib.sha256(raw).hexdigest()[:12], 'inputs', I, 'flops', L, 'gates', A)
r = D_(act); sup = [v for v in cone([r]) if 0 < v <= I + L]; oth = [v for v in sup if v not in age and v != act]
print('next(active) depends on', len(sup), 'signals:', [name.get(v, f'var{v}') for v in sup if v in age].__len__(), 'counter bits, active', act in sup, 'others', [name.get(v, f'var{v}') for v in oth])
assert len(oth) <= 12 and act in sup and set(age) <= set(sup)
end = set()
for combo in itertools.product((0, 1), repeat=len(oth)):
    val = {v: ~((X >> i) & 1).astype(bool) for i, v in enumerate(age)}; val[act] = np.zeros(65536, bool)      # QN = 0: active = 1
    val.update({v: np.full(65536, bool(c)) for v, c in zip(oth, combo)})
    n = ~ev([r], val)[0]; off = X[~n]
    if len(off) < 65536: end.add(tuple(off.tolist()))
    print('active=1, others', combo, ': active stays 1 except at counter values', off[:6].tolist() if len(off) < 65536 else 'ALL', '(%d values)' % len(off))
rs = [D_(v) for v in age]; sup = [v for v in cone(rs) if 0 < v <= I + L]; oth = [v for v in sup if v not in age and v != act]; print('next(age) others', [name.get(v, f'var{v}') for v in oth])
for combo in itertools.product((0, 1), repeat=len(oth)):
    val = {v: ~((X >> i) & 1).astype(bool) for i, v in enumerate(age)}; val[act] = np.zeros(65536, bool); val.update({v: np.full(65536, bool(c)) for v, c in zip(oth, combo)})
    o = ev(rs, val); y = sum((~b).astype(np.int64) << i for i, b in enumerate(o)); print('active=1, others', combo, ': next age = age + 1 for', int((y == (X + 1) % 65536).sum()), 'of 65536, = 0 for', int((y == 0).sum()))
ok = len(end) == 1 and len(next(iter(end))) == 1
print('RETURN_AGE', next(iter(end))[0] - (int(sys.argv[2]) if len(sys.argv) > 2 else 63) if ok else f'UNKNOWN: window ends at {end}'); sys.exit(not ok)
