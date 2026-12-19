import json, sys, collections
p = json.load(open(sys.argv[1]))
typ = p['partition_types']; parts = p['partitions']
ME = sys.argv[2]
T = {q['name']: q['type'] for q in parts}
def box(x):
    o = typ[x['type']]['outline_um']; ox, oy = x['origin_um']
    return [ox, oy, ox + o[0], oy + o[1]]
B = {q['name']: box(q) for q in parts}
def closure(h, tol=0.01):
    pushed = {ME: h}
    order = sorted(B, key=lambda n: B[n][1]); ch = True
    while ch:
        ch = False
        for n in order:
            if n == ME: continue
            b = B[n]
            for m, sh in list(pushed.items()):
                c = B[m]
                if b[1] >= c[3] - tol and min(b[2], c[2]) - max(b[0], c[0]) > tol:
                    need = sh - (b[1] - c[3])
                    if need > tol and need > pushed.get(n, 0) + tol:
                        pushed[n] = need; ch = True
    return pushed
ps = closure(float(sys.argv[3]))
print('PUSHED', len(ps))
for n in sorted(ps, key=lambda n: (B[n][1], B[n][0])):
    print('  ', n, T[n], [round(v, 1) for v in B[n]], 'shift', round(ps[n], 2))
# lateral neighbours (vertical shared edge within 30 um and y overlap) that are NOT pushed, or pushed by a different amount
ports = collections.Counter()
for q in p['ports']:
    a = (q.get('src') or {}).get('part'); b = (q.get('dst') or {}).get('part')
    if a and b: ports[frozenset((a, b))] += int(q.get('width', 1))
print('LATERAL seams broken (pushed vs not pushed or different shift) with port bits:')
tot = 0
seen = set()
for n in ps:
    for m in B:
        if m == n or (n, m) in seen or (m, n) in seen: continue
        sn, sm = ps.get(n, 0), ps.get(m, 0)
        if abs(sn - sm) < 0.01: continue
        a, b = B[n], B[m]
        dx = max(a[0] - b[2], b[0] - a[2], 0)
        yo = min(a[3] + sn, b[3] + sm) - max(a[1] + sn, b[1] + sm)
        yo0 = min(a[3], b[3]) - max(a[1], b[1])
        if dx < 30 and yo0 > 0.01:
            w = ports.get(frozenset((n, m)), 0); tot += w
            print('  ', n, T[n], '<->', m, T[m], 'gap_x', round(dx, 2), 'y-overlap before', round(yo0, 1), 'after', round(max(yo, 0), 1), 'port bits', w)
        seen.add((n, m))
print('total port bits across broken lateral seams', tot)
# ports of ME
print('ME ports by peer:')
c = collections.Counter()
for q in p['ports']:
    a = (q.get('src') or {}).get('part'); b = (q.get('dst') or {}).get('part')
    if ME in (a, b):
        peer = b if a == ME else a
        c[(peer, q.get('face'))] += int(q.get('width', 1))
for k, v in c.most_common(): print('  ', k, v)
# ME hard_cores / macros row structure (y of hard_core origins)
t = typ[T[ME]]
ys = sorted(set(round(h['origin_um'][1], 2) for h in t['hard_cores']))
print('hard_cores', len(t['hard_cores']), 'distinct y origins', len(ys), ys[:40])
print('ft_slots', t.get('ft_slots'), 'face_layers', t.get('face_layers'))
print('die size um', p['die'].get('size_um'), [k for k in p['die'].keys()])
