#!/usr/bin/env python3
"""type_window_swap.py PLAN_IN PLAN_OUT TYPE BUS_A BUS_B [--peer PEERTYPE PEERBUS_A PEERBUS_B]
Generic plan event: exchange the face positions of two buses of one partition type (same face required).  The two windows are re-packed inside the
span they jointly occupied: the bus that was first now takes the second slot, every window keeps its length, the gap between them is kept; every
landing_contract pin / collector xy of that type that belongs to a moved bus (name contains the bus name) moves by the same along-face delta.
--peer applies the identical exchange to the neighbouring type on the shared edge (its buses are named separately), so the die-frame windows still match.
Refuses when a window would leave the face or overlap a third bus.  Prints the delta per bus.  No RTL, no core edits."""
import json, sys, argparse
def swap(T, a, b):
    B = {x['name']: x for x in T['buses']}
    A, Bb = B[a], B[b]
    if A['face'] != Bb['face']: raise ValueError('%s on face %s, %s on face %s' % (a, A['face'], b, Bb['face']))
    first, second = sorted((A, Bb), key=lambda x: x['window_um'][0])
    lo = first['window_um'][0]; hi = second['window_um'][1]
    l1 = first['window_um'][1] - first['window_um'][0]; l2 = second['window_um'][1] - second['window_um'][0]
    gap = second['window_um'][0] - first['window_um'][1]
    new = {id(second): [lo, lo + l2], id(first): [lo + l2 + gap, lo + l2 + gap + l1]}
    for x in T['buses']:
        if x is A or x is Bb or x['face'] != A['face']: continue
        w = x['window_um']
        if w[0] < hi and w[1] > lo: raise ValueError('bus %s lies inside the swap span' % x['name'])
    delta = {}
    for x in (first, second):
        nw = new[id(x)]; delta[x['name']] = round(nw[0] - x['window_um'][0], 6); x['window_um'] = [round(v, 6) for v in nw]
    L = T.get('clock', {}).get('landing_contract', {})
    axis = 1 if A['face'] in ('E', 'W') else 0
    def mv(rec, key):
        for n, d in delta.items():
            if n in str(rec.get('name', rec.get('bus', ''))):
                xy = rec[key]; xy[axis] = round(xy[axis] + d, 6); return
    for pn in L.get('pins', []): mv(pn, 'xy_um')
    for c in L.get('collector_children', []): mv(c, 'xy_um')
    for c in L.get('collector_local_sources', []): mv(c, 'xy_um')
    return delta
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('plan_in'); ap.add_argument('plan_out'); ap.add_argument('type'); ap.add_argument('a'); ap.add_argument('b')
    ap.add_argument('--peer', nargs=3, metavar=('TYPE', 'A', 'B')); r = ap.parse_args()
    p = json.load(open(r.plan_in)); PT = p['partition_types']
    print(r.type, swap(PT[r.type], r.a, r.b))
    if r.peer: print(r.peer[0], swap(PT[r.peer[0]], r.peer[1], r.peer[2]))
    json.dump(p, open(r.plan_out, 'w'), indent=1)
