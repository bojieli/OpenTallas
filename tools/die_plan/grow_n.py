#!/usr/bin/env python3
"""grow_n.py PLAN OUT TYPE... [--dy 25.92] [--cut 69.1]: grow the outline of die-plan partition types north.

Every point of the type above y = cut moves up by dy; points at or below it (south landing macros and their taps) stay.
Moved with it: relay_sites (top-level and nested), station / tap / site coordinates, bands, E/W bus and feedthrough
windows (in and out), the clock-entry conductor footprints of a core that moves (they are partition-frame, not
core-local), and the type's reset entry site.  Die origins, other types and the plan's latency are not touched.

QC-SIGNFIX 2026-12-08: the first version edited a temporary copy of the type's items, so top-level keys such as
relay_sites were never moved (cbx_q10 growth: every relay seat stayed 25.92 um below its core; 815 um hops)."""
import argparse
import json

PT = ('origin_um', 'from_um', 'to_um', 'xy_um', 'xy', 'tap_um', 'pin_xy_um', 'pin_um', 'root', 'start_in')
LIST = ('regs_um', 'bit_sites_um', 'sites_um', 'outs', 'leaf_um')
RECT = ('rect_um', 'resized_from_um', 'origin_rect_um')


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def grow_type(plan, tn, dy=25.92, cut=69.1):
    """grow partition type tn of plan in place; returns the number of coordinates moved"""
    n = [0]

    def f(y):
        if y > cut + 1e-3:
            n[0] += 1
            return round(y + dy, 6)
        return y

    def pts(v):
        if isinstance(v, list):
            if len(v) == 2 and _num(v[0]) and _num(v[1]):
                return [v[0], f(v[1])]
            return [pts(x) for x in v]
        if isinstance(v, dict):
            return {k: pts(x) for k, x in v.items()}
        return v

    def walk(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if k in PT and isinstance(v, list) and len(v) == 2 and _num(v[0]):
                    o[k] = [v[0], f(v[1])]
                elif k in LIST and isinstance(v, list):
                    o[k] = pts(v)
                elif k in RECT and isinstance(v, list) and len(v) == 4:
                    o[k] = [v[0], f(v[1]), v[2], f(v[3])]
                elif k in ('consumer_sites_um', 'view_taps'):
                    o[k] = [[e[0], e[1], f(e[2])] for e in v]
                elif k == 'relay_sites':
                    o[k] = pts(v)
                elif k == 'clock_entry_access':
                    pass          # moved with its owning core, below
                else:
                    walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)

    t = plan['partition_types'][tn]
    moving = [c for c in t.get('hard_cores', []) or [] if c['origin_um'][1] > cut + 1e-3]
    for b in t.get('buses', []):
        if b.get('face') in ('E', 'W') and b.get('window_um'):
            b['window_um'] = [f(b['window_um'][0]), f(b['window_um'][1])]
    for s in t.get('ft_slots', []) or []:
        for fk, wk in (('out_face', 'out_window_um'), ('in_face', 'in_window_um')):
            if s.get(fk) in ('E', 'W') and s.get(wk):
                s[wk] = [f(s[wk][0]), f(s[wk][1])]
    rest = {k: v for k, v in t.items() if k not in ('buses', 'outline_um')}
    walk(rest)
    t.update(rest)                # walk() assigns into the dict it is given: write the top-level keys back
    for c in moving:
        for rects in (c.get('clock_entry_access') or {}).get('footprints_um', {}).values():
            for r in rects:
                r[1], r[3] = round(r[1] + dy, 6), round(r[3] + dy, 6)
                n[0] += 1
    site = (plan.get('reset') or {}).get('in_sites', {}).get(tn)
    if site:
        plan['reset']['in_sites'][tn] = [site[0], f(site[1])]
    w, h = t['outline_um']
    t['outline_um'] = [w, round(h + dy, 6)]
    return n[0]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('plan')
    ap.add_argument('out')
    ap.add_argument('types', nargs='+')
    ap.add_argument('--dy', type=float, default=25.92)
    ap.add_argument('--cut', type=float, default=69.1)
    a = ap.parse_args(argv)
    with open(a.plan) as fh:
        plan = json.load(fh)
    for tn in a.types:
        h = plan['partition_types'][tn]['outline_um'][1]
        moved = grow_type(plan, tn, a.dy, a.cut)
        print('GROW', tn, 'height', h, '->', plan['partition_types'][tn]['outline_um'][1], 'coordinates moved', moved)
    with open(a.out, 'w') as fh:
        json.dump(plan, fh, indent=1)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
