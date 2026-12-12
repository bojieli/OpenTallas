"""clock_open_gaps: find WHY a die net is open (more than one terminal-holding component in its real routed wire)
and classify the closing gaps; the pure part (components, closing edges, classification) needs no odb.

usage (openroad -python):
  clock_open_gaps.py trace  DB.odb NETS.json TILES.json OUT.jsonl     read-only: per open net components + closing gaps
  clock_open_gaps.py repair DB.odb NETS.json TILES.json OUT_DB.odb REPORT.json [--limit N]
        repair on a COPY: OUT_DB.odb is written, DB.odb is never opened for writing; each repair is checked
        against the real shapes (spacing / short) of other nets before it is written.
Units: database units (dbu); gaps in the report also in um.  Layers M1..M13 (name index = order)."""
import bisect
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SEAM_TOL_UM = 2.0          # a gap whose middle lies within this of a seam line is a seam gap
REACH_TOL_UM = 1.0         # a component "reaches" a seam when one of its boxes lies within this of the line
MAX_PAIRS = 4_000_000      # item-pair cap of the pruned brute force


# ------------------------------------------------------------------------------------------------- pure: geometry
def box_gap(a, b):
    dx = max(a[0] - b[2], b[0] - a[2], 0)
    dy = max(a[1] - b[3], b[1] - a[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def lidx(name):
    return int(name[1:])


def build_components(shapes, terminals, cell=2000):
    """shapes = [(layer, box, group)] (a via's boxes share a group), terminals = [[(layer, box)]] one entry per pin.
    -> list of components {'items': [(layer, box, kind)], 'terms': set(pin index), 'wire': n shape items}; same
    connectivity rule as band_wire_combine.components (same-layer touch/overlap, via group, pin box)."""
    items = [(lay, box, g, 'wire') for lay, box, g in shapes]
    for ti, pins in enumerate(terminals):
        items += [(lay, box, ('T', ti), 'pin') for lay, box in pins]
    par = list(range(len(items)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    groups, grid = {}, collections.defaultdict(list)
    for i, (lay, b, g, _) in enumerate(items):
        if g is not None:
            if g in groups:
                par[find(i)] = find(groups[g])
            groups[g] = i
        seen = set()
        for x in range(b[0] // cell, b[2] // cell + 1):
            for y in range(b[1] // cell, b[3] // cell + 1):
                for j in grid[lay, x, y]:
                    if j not in seen:
                        seen.add(j)
                        q = items[j][1]
                        if q[0] <= b[2] and b[0] <= q[2] and q[1] <= b[3] and b[1] <= q[3]:
                            par[find(i)] = find(j)
                grid[lay, x, y].append(i)
    comps = {}
    for i, (lay, b, g, kind) in enumerate(items):
        c = comps.setdefault(find(i), {'items': [], 'terms': set(), 'wire': 0})
        c['items'].append((lay, b, kind))
        if kind == 'pin':
            c['terms'].add(g[1])
        else:
            c['wire'] += 1
    return list(comps.values())


def comp_pair_gap(a, b):
    """closest item pair of two components: (cost_dbu, gap_dbu, item_a, item_b); cost adds a small layer-change
    penalty so an overlap on adjacent layers (missing via) ranks before a far same-layer gap.  Pruned brute force:
    only items within the bbox gap + slack of the other component can be the closest pair (exact when the found
    gap <= bbox gap + slack)."""
    def bbox(c):
        its = c['items']
        return (min(i[1][0] for i in its), min(i[1][1] for i in its), max(i[1][2] for i in its), max(i[1][3] for i in its))
    ba, bb = bbox(a), bbox(b)
    d0 = box_gap(ba, bb)
    slack = max(20000.0, d0 * 0.25)
    while True:
        ia = [i for i in a['items'] if box_gap(i[1], bb) <= d0 + slack]
        ib = [i for i in b['items'] if box_gap(i[1], ba) <= d0 + slack]
        best = None
        if len(ia) * len(ib) <= MAX_PAIRS:
            for x in ia:
                for y in ib:
                    dl = abs(lidx(x[0]) - lidx(y[0]))
                    if dl > 1:
                        continue
                    g = box_gap(x[1], y[1])
                    cost = g + (0.0 if dl == 0 else 1.0)
                    if best is None or cost < best[0]:
                        best = (cost, g, x, y)
        if best is not None and best[1] <= d0 + slack:
            return best
        if len(ia) * len(ib) > MAX_PAIRS or slack > 1e9:
            if best is None:
                best = (d0 + 1e9, d0, a['items'][0], b['items'][0])
            return best
        slack *= 4


def closing_edges(comps):
    """edges (i, j, pair) of a minimum spanning forest over ALL components, pruned to what joins the terminal
    components: dangling non-terminal components are dropped.  -> list of dict(a, b, cost, gap, ia, ib)"""
    n = len(comps)
    cand = []
    for i in range(n):
        for j in range(i + 1, n):
            cost, gap, x, y = comp_pair_gap(comps[i], comps[j])
            cand.append((cost, i, j, gap, x, y))
    cand.sort(key=lambda t: t[0])
    par = list(range(n))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    mst = []
    for cost, i, j, gap, x, y in cand:
        if find(i) != find(j):
            par[find(i)] = find(j)
            mst.append(dict(a=i, b=j, cost=cost, gap=gap, ia=x, ib=y))
    # prune leaves that hold no terminal
    deg = collections.Counter()
    for e in mst:
        deg[e['a']] += 1
        deg[e['b']] += 1
    alive = list(mst)
    changed = True
    while changed:
        changed = False
        for e in list(alive):
            for s in ('a', 'b'):
                k = e[s]
                if deg[k] == 1 and not comps[k]['terms']:
                    alive.remove(e)
                    deg[e['a']] -= 1
                    deg[e['b']] -= 1
                    changed = True
                    break
    return alive


def seam_lines(xs, ys, band_rows=2):
    """inner seam lines: [(axis, value, kind)], axis 0 = vertical line x=value, 1 = horizontal line y=value;
    kind 'band' on every band_rows-th row line (the bridge seams), else 'tile'"""
    out = [(0, v, 'tile') for v in xs[1:-1]]
    out += [(1, v, 'band' if j % band_rows == 0 else 'tile') for j, v in enumerate(ys) if 0 < j < len(ys) - 1]
    return out


def near_seam(box, seams):
    """(distance, axis, value, kind) of the closest seam line to a box (0 when the box straddles it)"""
    best = None
    for axis, v, kind in seams:
        lo, hi = (box[0], box[2]) if axis == 0 else (box[1], box[3])
        d = 0 if lo <= v <= hi else min(abs(lo - v), abs(hi - v))
        if best is None or d < best[0]:
            best = (d, axis, v, kind)
    return best


def classify_edge(comps, e, seams, dbu):
    """one closing edge -> dict(kind, seam, ...).  kind: pin_unrouted (a side holds only pin boxes), via_missing
    (adjacent layers, xy overlap), layer_gap (same layer, collinear or offset), cross_layer (other), far."""
    ca, cb = comps[e['a']], comps[e['b']]
    la, ba, _ = e['ia']
    lb, bb, _ = e['ib']
    gap = e['gap']
    um = lambda v: round(v / dbu, 3)
    cx, cy = (max(ba[0], bb[0]) + min(ba[2], bb[2])) / 2, (max(ba[1], bb[1]) + min(ba[3], bb[3])) / 2
    if gap > 0:      # facing edges midpoint for a gap
        cx = (ba[2] + bb[0]) / 2 if ba[2] <= bb[0] else (ba[0] + bb[2]) / 2 if bb[2] <= ba[0] else cx
        cy = (ba[3] + bb[1]) / 2 if ba[3] <= bb[1] else (ba[1] + bb[3]) / 2 if bb[3] <= ba[1] else cy
    mid = (int(cx), int(cy))
    sd = near_seam((mid[0], mid[1], mid[0], mid[1]), seams)
    seam = dict(kind='interior')
    if sd is not None and sd[0] <= SEAM_TOL_UM * dbu:
        seam = dict(kind=sd[3], axis=sd[1], value=um(sd[2]), dist_um=um(sd[0]))
        reach = lambda c: any(near_seam(i[1], [(sd[1], sd[2], sd[3])])[0] <= REACH_TOL_UM * dbu for i in c['items'] if i[2] == 'wire')
        seam['a_reaches'], seam['b_reaches'] = reach(ca), reach(cb)
    dl = abs(lidx(la) - lidx(lb))
    if ca['wire'] == 0 or cb['wire'] == 0:
        kind = 'pin_unrouted'
    elif dl == 1 and gap == 0:
        kind = 'via_missing'
    elif dl == 0:
        kind = 'layer_gap'
    elif gap > 0 and gap < 1e8:
        kind = 'cross_layer'
    else:
        kind = 'far'
    if gap >= 1e8:
        kind = 'far'
    horizontal = (ba[2] - ba[0]) >= (ba[3] - ba[1])
    return dict(kind=kind, gap_um=um(gap), layer_a=la, layer_b=lb, box_a=[um(v) for v in ba], box_b=[um(v) for v in bb],
                mid_um=[um(mid[0]), um(mid[1])], seam=seam, a_wires=ca['wire'], b_wires=cb['wire'], horizontal_a=horizontal)


def net_class(edges):
    """the net's cause = the worst-ranked closing edge (one label per net, edges keep the detail)"""
    order = ['pin_unrouted', 'far', 'cross_layer', 'via_missing', 'layer_gap']
    kinds = [e['kind'] for e in edges]
    for k in order:
        if k in kinds:
            sk = [e['seam']['kind'] for e in edges if e['kind'] == k]
            tag = 'seam' if any(s != 'interior' for s in sk) else 'interior'
            return f'{k}/{tag}'
    return 'none'


def analyse_net(shapes, terminals, seams, dbu, pin_info=None):
    comps = build_components(shapes, terminals)
    tcomps = [c for c in comps if c['terms']]
    ce = closing_edges(comps) if len(tcomps) > 1 else []
    edges = [classify_edge(comps, e, seams, dbu) for e in ce]
    if pin_info is not None:
        for e, c in zip(edges, ce):
            for side in ('a', 'b'):
                co = comps[c[side]]
                e['pins_' + side] = [pin_info[t] for t in sorted(co['terms'])][:4]
    return dict(parts=len(tcomps), comps=len(comps), edges=edges, cls=net_class(edges) if edges else 'connected')


# ----------------------------------------------------------------------------------------------- odb driver (trace)
def net_geometry(odb, R, C, net, alll):
    """(shapes, terminals) of one die net exactly as band_wire_combine.run_checks builds them"""
    tp, info = [], []
    for it in net.getITerms():
        p = C.pin_boxes(it)
        if p:
            tp.append(p)
            info.append(dict(inst=it.getInst().getName(), master=it.getInst().getMaster().getName(), pin=it.getMTerm().getName(),
                             placed=str(it.getInst().getPlacementStatus())))
    for bt in net.getBTerms():
        p = C.bterm_boxes(bt)
        if p:
            tp.append(p)
            info.append(dict(bterm=bt.getName()))
    shapes, grp, prev = [], 0, None
    for lay, box, kind, _ in R.wire_shapes(odb, net, alll):
        g = None
        if kind == 'via':
            c = ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
            if c != prev:
                grp, prev = grp + 1, c
            g = ('V', grp)
        shapes.append((lay, box, g))
    return shapes, tp, info


def load_env(db_path):
    import odb
    import band_wire_combine as C
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'die_region_drt'))
    import region_drt as R
    db = odb.dbDatabase.create()
    odb.read_db(db, db_path)
    return odb, C, R, db


def cmd_trace(a):
    odb, C, R, db = load_env(a[0])
    names = json.load(open(a[1]))
    man = json.load(open(a[2]))
    dbu = man['dbu']
    seams = seam_lines(man['xs'], man['ys'])
    block = db.getChip().getBlock()
    layers = {l.getName() for l in db.getTech().getLayers() if l.getType() == 'ROUTING'}
    alll = tuple(f'M{i}' for i in range(1, int(R.top_layer(layers)[1:]) + 1))
    with open(a[3], 'w') as f:
        for nm in names:
            net = block.findNet(nm)
            if net is None:
                f.write(json.dumps(dict(net=nm, cls='absent')) + '\n')
                continue
            shapes, tp, info = net_geometry(odb, R, C, net, alll)
            r = analyse_net(shapes, tp, seams, dbu, info)
            r.update(net=nm, ndr=net.getNonDefaultRule().getName() if net.getNonDefaultRule() else None,
                     shapes=len(shapes), pins=len(tp))
            f.write(json.dumps(r) + '\n')
            f.flush()
    print('TRACE_DONE', len(names))


if __name__ == '__main__':
    cmd = sys.argv[1]
    {'trace': cmd_trace}[cmd](sys.argv[2:])
