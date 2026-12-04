#!/usr/bin/env python3
"""reseat.py -- AUTOLOOP/ACT-RESEAT: re-place the seats of one input pad chain of a partition type (netlist unchanged, 0 cycles).

Generator input used: plan partition_types.<T>.relay_sites {"u_lpad_<bus>.r[k][bit]" / ".q[bit]": [x_um, y_um]} (FIRM
seats, kit_istations).  For each bit the chain is  port landing (or u_bin_<bus> seat) -> r[0] .. r[n-1] -> q.  A bit
whose longest planned leg, measured as the shortest rectilinear route that does not cross a hard core, exceeds the reach
(405 um) gets r[0..n-1] spaced equally along the core-avoiding route from the start to q.  The start and q stay.  Bits
within reach keep their seats, so a plan with nothing out of reach is returned unchanged.  No DEF is edited.

    reseat.py PLAN --type T --bus B [--out PLAN_OUT] [--ps-per-um X]      report on stdout (nothing written without --out)
"""
import argparse
import heapq
import json
import re
import sys

REACH_UM = 405.0
HALO_UM = 6.0
MARGIN_UM = 1.0
COL_UM, ROW_UM = 2.16, 0.27          # relay_spread.py station lattice
SNAP_UM = 40.0                       # widest search for a free lattice cell around the wanted point
MIN_GAIN_UM = 20.0


class ReseatError(ValueError):
    pass


# ------------------------------------------------------------------------------------------------ geometry
def cores(t):
    out = []
    for c in t.get('hard_cores') or []:
        o, s = c.get('origin_um'), c.get('outline_um')
        if o and s:
            out.append((o[0], o[1], o[0] + s[0], o[1] + s[1]))
    return out


def inside(p, r, grow=0.0):
    return r[0] - grow < p[0] < r[2] + grow and r[1] - grow < p[1] < r[3] + grow


def route(a, b, rects, outline, halo=HALO_UM):
    """shortest rectilinear path a -> b inside the outline that does not cross a core (grown by halo; a core whose halo
    holds an end point is not grown).  -> (length, [points]) ; Hanan grid + Dijkstra"""
    rs = []
    for r in rects:
        g = halo
        if inside(a, r, halo) or inside(b, r, halo):
            g = 0.0
        rs.append((r[0] - g, r[1] - g, r[2] + g, r[3] + g))
    w, h = outline
    xs = sorted({a[0], b[0]} | {v for r in rs for v in (r[0], r[2]) if 0 <= v <= w})
    ys = sorted({a[1], b[1]} | {v for r in rs for v in (r[1], r[3]) if 0 <= v <= h})
    ix = {v: i for i, v in enumerate(xs)}
    iy = {v: i for i, v in enumerate(ys)}

    def blocked(p, q):
        mx, my = (p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0
        return any(r[0] + 1e-9 < mx < r[2] - 1e-9 and r[1] + 1e-9 < my < r[3] - 1e-9 for r in rs)
    start, goal = (ix[a[0]], iy[a[1]]), (ix[b[0]], iy[b[1]])
    best, prev = {start: 0.0}, {}
    heap = [(0.0, start)]
    while heap:
        d, n = heapq.heappop(heap)
        if n == goal:
            break
        if d > best[n]:
            continue
        p = (xs[n[0]], ys[n[1]])
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            m = (n[0] + dx, n[1] + dy)
            if not (0 <= m[0] < len(xs) and 0 <= m[1] < len(ys)):
                continue
            q = (xs[m[0]], ys[m[1]])
            if blocked(p, q):
                continue
            nd = d + abs(p[0] - q[0]) + abs(p[1] - q[1])
            if nd < best.get(m, 1e18) - 1e-9:
                best[m], prev[m] = nd, n
                heapq.heappush(heap, (nd, m))
    if goal not in best:
        raise ReseatError('no core-avoiding route %s -> %s' % (a, b))
    path, n = [goal], goal
    while n != start:
        n = prev[n]
        path.append(n)
    return best[goal], [(xs[i], ys[j]) for i, j in reversed(path)]


def along(path, dist):
    for p, q in zip(path, path[1:]):
        d = abs(p[0] - q[0]) + abs(p[1] - q[1])
        if dist <= d and d > 0:
            f = dist / d
            return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
        dist -= d
    return path[-1]


def legal(p, rects, outline, halo=HALO_UM):
    return (MARGIN_UM <= p[0] <= outline[0] - MARGIN_UM and MARGIN_UM <= p[1] <= outline[1] - MARGIN_UM
            and not any(inside(p, r, halo) for r in rects))


def cell(p):
    return (int(round(p[0] / COL_UM)), int(round(p[1] / ROW_UM)))


def snap(p, rects, outline, used):
    """nearest free legal lattice cell (L1) around p"""
    cx, cy = cell(p)
    nx, ny = int(SNAP_UM / COL_UM), int(SNAP_UM / ROW_UM)
    cand = sorted(((abs(i * COL_UM) + abs(j * ROW_UM), i, j) for i in range(-nx, nx + 1) for j in range(-ny, ny + 1)
                   if abs(i * COL_UM) + abs(j * ROW_UM) <= SNAP_UM))
    for _, i, j in cand:
        c = (cx + i, cy + j)
        if c in used:
            continue
        q = [round(c[0] * COL_UM, 3), round(c[1] * ROW_UM, 3)]
        if legal(q, rects, outline):
            used.add(c)
            return q
    raise ReseatError('no free legal seat within %.0f um of (%.1f, %.1f)' % (SNAP_UM, p[0], p[1]))


# ------------------------------------------------------------------------------------------------ chains
def port_point(t, bus):
    b = next((b for b in t.get('buses', []) if b['name'] == bus and b.get('dir') == 'in'), None)
    if not b or not b.get('window_um') or b.get('face') not in ('N', 'S', 'E', 'W'):
        raise ReseatError('input bus %s has no face window: no landing point' % bus)
    w, h = t['outline_um']
    m = (b['window_um'][0] + b['window_um'][1]) / 2.0
    return {'N': (m, h), 'S': (m, 0.0), 'E': (w, m), 'W': (0.0, m)}[b['face']]


def chains(t, bus):
    """-> {bit: {'start': (x, y), 'keys': [r0..], 'end': (x, y)}} of the seated pad chain of one input bus"""
    rs = t.get('relay_sites') or {}
    rk = re.compile(r'^u_lpad_%s\.r\[(\d+)\]\[(\d+)\]$' % re.escape(bus))
    qk = re.compile(r'^u_lpad_%s\.q\[(\d+)\]$' % re.escape(bus))
    bk = re.compile(r'^u_bin_%s[./]q\[(\d+)\]$' % re.escape(bus))
    ranks, ends, bins = {}, {}, {}
    for k, v in rs.items():
        m = rk.match(k)
        if m:
            ranks.setdefault(int(m.group(2)), {})[int(m.group(1))] = k
        m = qk.match(k)
        if m:
            ends[int(m.group(1))] = tuple(v)
        m = bk.match(k)
        if m:
            bins[int(m.group(1))] = tuple(v)
    out = {}
    port = None
    for bit, r in sorted(ranks.items()):
        if bit not in ends or sorted(r) != list(range(len(r))):
            continue                                # an unseated rank or end: the placer owns that bit
        if bit in bins:
            start = bins[bit]
        else:
            port = port or port_point(t, bus)
            start = port
        out[bit] = {'start': start, 'keys': [r[i] for i in range(len(r))], 'end': ends[bit]}
    return out


def legs(pts, rects, outline):
    return [route(a, b, rects, outline)[0] for a, b in zip(pts, pts[1:])]


def solve(t, bus, reach=REACH_UM):
    """-> {'sites': {key: [x, y]} changed seats only, 'bits': n, 'moved_bits': n, 'old_max_leg_um', 'new_max_leg_um',
    'over_reach_before', 'over_reach_after', 'gain_um' (worst planned leg), 'unfixed': [bit,...]}"""
    rects, outline = cores(t), t['outline_um']
    ch = chains(t, bus)
    if not ch:
        raise ReseatError('no seated pad chain u_lpad_%s (relay_sites r[k][bit] + q[bit])' % bus)
    rs = t['relay_sites']
    old, over = {}, []
    for bit, c in ch.items():
        pts = [c['start']] + [tuple(rs[k]) for k in c['keys']] + [c['end']]
        old[bit] = max(legs(pts, rects, outline))
        if old[bit] > reach:
            over.append(bit)
    moving = {k for b in over for k in ch[b]['keys']}
    used = {cell(v) for k, v in rs.items() if k not in moving}
    sites, new, unfixed = {}, dict(old), []
    for bit in over:
        c = ch[bit]
        n = len(c['keys'])
        total, path = route(c['start'], c['end'], rects, outline)
        pts = [snap(along(path, total * (i + 1) / (n + 1)), rects, outline, used) for i in range(n)]
        m = max(legs([c['start']] + [tuple(p) for p in pts] + [c['end']], rects, outline))
        if m > old[bit] - MIN_GAIN_UM:              # no real gain: keep the old seats of this bit
            unfixed.append(bit)
            used |= {cell(rs[k]) for k in c['keys']}
            continue
        new[bit] = m
        if m > reach:
            unfixed.append(bit)
        for k, p in zip(c['keys'], pts):
            if rs[k] != p:
                sites[k] = p
    moved = sum(1 for b in over if new[b] != old[b])
    return {'bus': bus, 'sites': sites, 'bits': len(ch), 'moved_bits': moved,
            'old_max_leg_um': round(max(old.values()), 1), 'new_max_leg_um': round(max(new.values()), 1),
            'over_reach_before': len(over), 'over_reach_after': sum(v > reach for v in new.values()),
            'gain_um': round(max(old.values()) - max(new.values()), 1), 'unfixed': sorted(unfixed)}


def apply_sites(raw, tn, bus):
    """edit raw in place (seats of one chain); -> solve() report"""
    t = raw['partition_types'].get(tn)
    if t is None:
        raise ReseatError('plan has no type %s' % tn)
    rep = solve(t, bus)
    t['relay_sites'].update(rep['sites'])
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan'); ap.add_argument('--type', required=True); ap.add_argument('--bus', required=True)
    ap.add_argument('--out'); ap.add_argument('--ps-per-um', type=float)
    a = ap.parse_args(argv)
    raw = json.load(open(a.plan))
    rep = apply_sites(raw, a.type, a.bus)
    if a.out:
        with open(a.out, 'w') as f:
            f.write(json.dumps(raw, indent=1, ensure_ascii=False) + '\n')
    rep = dict(rep, sites=len(rep['sites']), unfixed=len(rep['unfixed']))
    if a.ps_per_um:
        rep['predicted_gain_ps'] = round(rep['gain_um'] * a.ps_per_um, 1)
    print(json.dumps(rep, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
