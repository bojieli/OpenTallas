#!/usr/bin/env python3
"""die_row_shift.py PLAN_IN PLAN_OUT DX PART[,PART...]   -- generic die-plan event: translate whole partitions east/west by DX um.
Moves the partition origins and every die-level object that belongs to them (die.io rect_um/bumps by io.part, die.pg.domains rect_um/bumps by io name).
Refuses (rc 2) when the result leaves the die outline or overlaps any other partition; prints the abutment links it breaks (ports whose one end moved
and whose sides no longer share an edge), which the plan gate (G0/PRE/bind) must then re-solve.  No type is edited."""
import json, sys
def boxes(p):
    PT = p['partition_types']; out = {}
    for x in p['partitions']:
        o = x['origin_um']; w, h = PT[x['type']]['outline_um']; out[x['name']] = [o[0], o[1], o[0] + w, o[1] + h]
    return out
def touch(a, b, eps=0.01):
    xo = min(a[2], b[2]) - max(a[0], b[0]); yo = min(a[3], b[3]) - max(a[1], b[1])
    return (abs(a[2] - b[0]) < eps or abs(b[2] - a[0]) < eps) and yo > eps or (abs(a[3] - b[1]) < eps or abs(b[3] - a[1]) < eps) and xo > eps
def shift_rect(r, dx): return [r[0] + dx, r[1], r[2] + dx, r[3]]
def apply(p, dx, parts):
    parts = set(parts); P = {x['name']: x for x in p['partitions']}
    missing = parts - set(P)
    if missing: raise SystemExit('unknown partitions %s' % sorted(missing))
    before = boxes(p)
    for n in parts: P[n]['origin_um'][0] = round(P[n]['origin_um'][0] + dx, 6)
    ios = set()
    for io in p['die'].get('io', []):
        if io.get('part') in parts:
            ios.add(io['name'])
            io['rect_um'] = shift_rect(io['rect_um'], dx)
    for d in p['die'].get('pg', {}).get('domains', []):
        if set(d.get('io', [])) & ios:
            d['rect_um'] = shift_rect(d['rect_um'], dx)
            if 'bumps' in d and 'rect_um' in d['bumps']: d['bumps']['rect_um'] = shift_rect(d['bumps']['rect_um'], dx)
    after = boxes(p); W, H = p['die']['outline_um']
    bad = []
    for n in parts:
        b = after[n]
        if b[0] < 0 or b[2] > W: bad.append('%s leaves the die (x %.2f..%.2f of %.2f)' % (n, b[0], b[2], W))
        for m, c in after.items():
            if m in parts and m <= n: continue
            if m != n and min(b[2], c[2]) - max(b[0], c[0]) > 0.01 and min(b[3], c[3]) - max(b[1], c[1]) > 0.01: bad.append('%s overlaps %s' % (n, m))
    broken = {}
    for q in p['ports']:
        a, b = q['src']['part'], q['dst']['part']
        if (a in parts) != (b in parts) and touch(before[a], before[b]) and not touch(after[a], after[b]): broken[(a, b)] = broken.get((a, b), 0) + q['width']
    return bad, broken, sorted(ios)
if __name__ == '__main__':
    pin, pout, dx, parts = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4].split(',')
    p = json.load(open(pin)); bad, broken, ios = apply(p, dx, parts)
    print('moved', parts, 'dx', dx, 'io', ios)
    for b in bad: print('REFUSE', b)
    for k, v in sorted(broken.items(), key=lambda x: -x[1]): print('BREAKS abutment', k, v, 'bits')
    if bad: sys.exit(2)
    json.dump(p, open(pout, 'w'), indent=1)
