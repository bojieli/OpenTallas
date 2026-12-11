#!/usr/bin/env python3
"""band_wire_combine.py -- wire-level combine of QC band databases into one die database (QC-WIRE-COMBINE 12-11).

Problem (QC-CL622B combine_report.py 12-11, REPORT only): the QC die is routed as independent tile dbs, stitched
band by band ("tiles.py merge", ad hoc lane tool, tools/die_region_drt convention, not in this repo).  Per net, a
band's own merge replays the wire of every DONE tile of *that band* plus the pre-planned seam crossing between two
DONE tiles of the SAME band (one track/layer per tile-seam, assigned once for the whole die by the seam plan
seams.json).  A seam whose two tiles are each done but fall in TWO DIFFERENT bands is written by neither band's own
merge, because each band's `done` set only ever held its own tiles.  On the 7 finished bands this left 401 open
nets (389 ck_n) and 6 band edges with no wire across them (1|2, 3|4, 5|6, 7|8, 9|10, 11|12).

This tool closes that gap WITHOUT re-running the tile-level merge (23-28 min / 13-25 GB peak per band, already
paid for once):
  1. PLAN (pure, no odb; unit tested): read every input band's own tiles.json (die-wide grid xs/ys/dbu/ckpt +
     that band's tile list) and the die-wide seam plan (seams.json); classify every seam crossing as
     'internal' (both tiles in the SAME input band -- that band's own merge already wrote it), 'bridge' (both
     tiles DONE but in DIFFERENT input bands -- this tool must add the connector) or 'skip' (a tile not in any
     input band).  Also detects instance-move conflicts between bands (duplicate_instances) before touching odb.
  2. COMBINE (needs `odb` + the DIE-QC region_drt.py tile-merge library; both imported only inside combine_odb(),
     same convention as pin_wire_scan.py, so #1 never needs them): for every net, gather the wire that each
     contributing band already wrote (decode -> replay, tiles.py.wire_ops/encode verbatim) plus one new wire
     segment per 'bridge' seam (tiles.py.seam_wire verbatim, purely geometric -- it only needs the seam plan's
     (axis, s, layer, t), not a re-route); replay everything onto ONE fresh die checkpoint and re-apply every
     band's cell moves (tiles.py.apply_moves verbatim: a cell two bands both claim to move is refused, not
     silently picked). Then re-run the die-wide opens check and a same-layer short/spacing scan over the UNION of
     every input band's tiles, so a net that used to read "open" only because it crossed a band edge is checked
     against its real, now-bridged geometry.

Usage:
    band_wire_combine.py plan    --bands D1 D2 ... [--seams seams.json]      (host, pure-Python; prints/returns the
                                                                               bridge + conflict table)
    band_wire_combine.py combine --bands D1 D2 ... --out OUT [--region-drt PATH]
                                                                              (openroad -python; writes
                                                                               OUT/combined.odb, OUT/combined.def,
                                                                               OUT/combined_connectivity.json)

region_drt.py (DIE-QC's existing checkpoint/wire-shape library) is NOT vendored into this repo: `combine` expects
it to be importable (beside this script, or --region-drt PATH, same "beside the script" convention tiles.py
itself relies on) only when actually replaying wires on a host with OpenROAD's odb.  Nothing else here needs it.
"""
import argparse
import bisect
import collections
import json
import os
import sys


# --------------------------------------------------------------------------------------------- pure: classification
def net_class(n):
    """ck_n / ck_other / landing / signal -- same buckets as QC-CL622B combine_report.py, so the two reports compare"""
    if n.startswith("ck_n"):
        return "ck_n"
    if n.startswith("ck") or n.startswith("clk"):
        return "ck_other"
    if n.startswith("landing"):
        return "landing"
    return "signal"


def load_band_manifest(band_dir):
    """one band's tiles.json: die-wide grid (xs, ys, dbu, ckpt, clock_ndr) + that band's own tile list"""
    with open(os.path.join(band_dir, "tiles.json")) as f:
        return json.load(f)


def find_seams(band_dir):
    """seams.json beside the band (band.sh layout) or in the bands' parent dir (staged layout)"""
    for d in (band_dir, os.path.dirname(os.path.abspath(band_dir.rstrip('/')))):
        p = os.path.join(d, 'seams.json')
        if os.path.exists(p):
            return p
    raise SystemExit('DRD_FAIL: seams.json not found beside %s or in its parent' % band_dir)


def load_seams(path):
    """seams.json: [[net, axis, s, layer, t], ...] -- die-wide, identical file copied into every band dir"""
    with open(path) as f:
        return json.load(f)


def tile_band_map(bands):
    """bands: {band_name: manifest}. -> (owner {tile: band}, dups {tile: [band, band, ...]}) a tile claimed by
    more than one input band's own tile list is a real error (bands are supposed to be disjoint); every such tile
    is reported, not silently assigned to the first band seen"""
    owner, claims = {}, collections.defaultdict(list)
    for name, man in bands.items():
        for t in man["tiles"]:
            claims[t].append(name)
    for t, names in claims.items():
        owner[t] = names[0]
    dups = {t: names for t, names in claims.items() if len(names) > 1}
    return owner, dups


def seam_tile_pair(axis, s, t, xs, ys):
    """the (tile_a, tile_b) either side of one seam entry -- identical bisect to tiles.py merge()"""
    k = bisect.bisect_left((xs, ys)[axis], s)
    j = min(bisect.bisect_right((ys, xs)[axis], t) - 1, len((ys, xs)[axis]) - 2)
    a, b = ((k - 1, j), (k, j)) if axis == 0 else ((j, k - 1), (j, k))
    return "t%d_%d" % a, "t%d_%d" % b


def seam_plan(seams, xs, ys, tile_band):
    """classify every die-wide seam crossing against the tiles this run actually has (tile_band: {tile: band}):
       'bridge'   both tiles done, in two DIFFERENT input bands -- this tool must add the connector wire
       'internal' both tiles done, SAME band -- that band's own merge already wrote this crossing
       'skip'     one or both tiles not done by any input band -- out of scope for this run
    """
    out = []
    for nm, axis, s, layer, t in seams:
        a, b = seam_tile_pair(axis, s, t, xs, ys)
        ba, bb = tile_band.get(a), tile_band.get(b)
        if ba is None or bb is None:
            kind = "skip"
        elif ba == bb:
            kind = "internal"
        else:
            kind = "bridge"
        out.append(dict(net=nm, axis=axis, s=s, layer=layer, t=t, tile_a=a, tile_b=b, band_a=ba, band_b=bb, kind=kind))
    return out


def bridge_edges(classified):
    """{(band_a, band_b) sorted: count of bridge seams} -- the edges this run actually closes, and by how much"""
    c = collections.Counter()
    for r in classified:
        if r["kind"] == "bridge":
            c[tuple(sorted((r["band_a"], r["band_b"])))] += 1
    return dict(c)


def plan_summary(classified):
    return dict(collections.Counter(r["kind"] for r in classified))


# --------------------------------------------------------------------------------------- pure: instance-move safety
def duplicate_instances(band_moves):
    """band_moves: {band: [(inst, x, y, orient), ...]} (one band's moves.tsv, tiles.py.tile_moves convention).
    -> (conflicts, harmless)
       conflicts = {inst: {band: (x, y, orient)}} -- two bands disagree on where an instance ends up: tiling is
                   not actually disjoint, or a cell was double-counted; MUST stop the combine, never "pick one".
       harmless  = [inst, ...] moved identically (same x, y, orient) by more than one band: informational only."""
    seen = collections.defaultdict(dict)
    for band, moves in band_moves.items():
        for inst, x, y, orient in moves:
            seen[inst][band] = (x, y, orient)
    conflicts, harmless = {}, []
    for inst, by_band in seen.items():
        if len(by_band) <= 1:
            continue
        if len({v for v in by_band.values()}) > 1:
            conflicts[inst] = by_band
        else:
            harmless.append(inst)
    return conflicts, harmless


# --------------------------------------------------------------------------------------------- pure: net/open bookkeeping
def reconcile_net_counts(band_nets_written, combined_nets_written, open_before, open_after):
    """band_nets_written: {band: nets_written from that band's own connectivity.json}.  A net legitimately counts
    as 'written' in more than one band when its tiles span >1 band, so sum(band_nets_written) >= combined is
    expected and NOT itself an error; the real pass/fail signal is open_after, not this sum.  Returned so a human
    can sanity-check the scale (e.g. combined far below every band alone would mean nets were dropped)."""
    return dict(sum_band_nets_written=sum(band_nets_written.values()),
                combined_nets_written=combined_nets_written,
                open_nets_before=open_before, open_nets_after=open_after,
                open_nets_closed=None if open_before is None else max(0, open_before - open_after))


# --------------------------------------------------------------------------------------------- pure: geometry (odb-free)
def box_gap(a, b):
    """edge-to-edge distance of two boxes (x0, y0, x1, y1); 0 when they touch or overlap (region_drt.py verbatim)"""
    dx = max(a[0] - b[2], b[0] - a[2], 0)
    dy = max(a[1] - b[3], b[1] - a[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def components(shapes, terminals, cell=2000):
    """connected components of one net: shapes = [(layer, box, group)] (shapes of one via share a group),
    terminals = [[(layer, box)]] (one entry per pin). Returns the number of distinct components holding a
    terminal (1 = connected). tiles.py verbatim."""
    items = [(lay, box, g) for lay, box, g in shapes]
    for ti, pins in enumerate(terminals):
        items += [(lay, box, ('T', ti)) for lay, box in pins]
    par = list(range(len(items)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    groups, grid = {}, collections.defaultdict(list)
    for i, (lay, b, g) in enumerate(items):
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
    return len({find(i) for i, (_, _, g) in enumerate(items) if isinstance(g, tuple) and g[0] == 'T'})


def spacing_pairs(shapes, need, cell=2000):
    """different-net shapes closer than the rule: shapes = [(layer, box, net)], need(layer, net_a, net_b) =
    required gap. -> [(layer, gap, net_a, net_b, box_a, box_b)] (gap 0 = touching/overlapping). tiles.py verbatim."""
    grid, out = collections.defaultdict(list), []
    for i, (lay, b, n) in enumerate(shapes):
        reach = need(lay, n, None)
        seen = set()
        for x in range((b[0] - 2 * cell) // cell, (b[2] + 2 * cell) // cell + 1):
            for y in range((b[1] - 2 * cell) // cell, (b[3] + 2 * cell) // cell + 1):
                for j in grid.get((lay, x, y), ()):
                    if j in seen:
                        continue
                    seen.add(j)
                    _, q, m = shapes[j]
                    if m == n:
                        continue
                    gap = box_gap(b, q)
                    if gap < max(reach, need(lay, m, None)) - 0.5:
                        out.append((lay, gap, n, m, b, q))
        for x in range(b[0] // cell, b[2] // cell + 1):
            for y in range(b[1] // cell, b[3] // cell + 1):
                grid[lay, x, y].append(i)
    return out


def short_pairs(shapes):
    """different-net shapes that actually touch or overlap on the same layer (gap <= 0): spacing_pairs's own
    "- 0.5" margin means a 0 threshold would never admit a gap-0 candidate, so probe with a 1.0 reach (admits
    anything within 0.5) and then keep only the true touch/overlap rows -- the short scan the task asks for,
    independent of any layer's real spacing rule."""
    return [row for row in spacing_pairs(shapes, lambda *_: 1.0) if row[1] <= 0]


def tile_of(x, y, xs, ys):
    return (min(max(bisect.bisect_right(xs, x) - 1, 0), len(xs) - 2),
            min(max(bisect.bisect_right(ys, y) - 1, 0), len(ys) - 2))


def near_seams(box, xs, ys, band):
    """True when box comes within `band` of an inner seam of xs / ys (tiles.py verbatim)"""
    return any(box[0] - band <= v <= box[2] + band for v in xs) or any(box[1] - band <= v <= box[3] + band for v in ys)


def routable(net):
    return not net.isSpecial() and net.getSigType() not in ('POWER', 'GROUND') and \
        len(net.getITerms()) + len(net.getBTerms()) >= 2 and not net.isConnectedByAbutment()


# --------------------------------------------------------------------------------------- odb-touching (odb by parameter)
def wire_ops(odb, net):
    """the wire of a net as a list of replayable operations (tiles.py verbatim; odb module passed in, not imported
    here, so this function alone does not require odb to be installed to be imported/read)."""
    wire = net.getWire()
    if wire is None:
        return []
    D = odb.dbWireDecoder
    d = D()
    d.begin(wire)
    ops, patches = [], None
    while True:
        op = d.next()
        if op == D.END_DECODE:
            return ops
        if op in (D.PATH, D.SHORT, D.VWIRE, D.JUNCTION):
            kind = {D.PATH: 'path', D.SHORT: 'short', D.VWIRE: 'vwire', D.JUNCTION: 'junction'}[op]
            ops.append((kind, d.getLayer().getName(), str(d.getWireType()),
                        d.getJunctionValue() if op != D.PATH else None))
        elif op == D.RULE:
            ops.append(('rule',))
        elif op == D.POINT:
            ops.append(('pt', *d.getPoint()[:2], d.getJunctionId()))
        elif op == D.POINT_EXT:
            ops.append(('ptx', *d.getPoint_ext()[:3], d.getJunctionId()))
        elif op in (D.VIA, D.TECH_VIA):
            v = d.getTechVia() if op == D.TECH_VIA else d.getVia()
            ops.append(('via', v.getName(), op == D.TECH_VIA, d.getJunctionId()))
        elif op == D.RECT:
            import region_drt as R
            if patches is None:
                patches = iter(R.patch_rects([(wire.getOpcode(i), wire.getData(i)) for i in range(wire.length())]))
            ops.append(('rect', *next(patches)))


def encode(odb, block, tech, net, pieces):
    """write the operation lists of every contributing piece (band wires + bridge seam wires) as the one wire of
    the die net. tiles.py verbatim."""
    wire = net.getWire() or odb.dbWire.create(net)
    enc = odb.dbWireEncoder()
    enc.begin(wire)
    ndr = net.getNonDefaultRule()
    for ops in pieces:
        jmap = {}
        k = 0
        while k < len(ops):
            o = ops[k]
            if o[0] in ('path', 'short', 'vwire', 'junction'):
                _, ln, wtype, jv = o
                lay = tech.findLayer(ln)
                ruled = k + 1 < len(ops) and ops[k + 1][0] == 'rule'
                rule = ndr.getLayerRule(lay) if ruled and ndr is not None else None
                if o[0] == 'path':
                    enc.newPath(*((lay, wtype, rule) if rule is not None else (lay, wtype)))
                else:
                    enc.newPath(*((jmap[jv], wtype, rule) if rule is not None else (jmap[jv], wtype)))
                k += 2 if ruled else 1
                continue
            if o[0] == 'pt':
                jmap[o[3]] = enc.addPoint(o[1], o[2])
            elif o[0] == 'ptx':
                jmap[o[4]] = enc.addPoint(o[1], o[2], o[3])
            elif o[0] == 'via':
                if o[2]:
                    jmap[o[3]] = enc.addTechVia(tech.findVia(o[1]))
                else:
                    jmap[o[3]] = enc.addVia(block.findVia(o[1]))
            elif o[0] == 'rect':
                enc.addRect(*o[1:])
            k += 1
    enc.end()


def terminal_length(width, dbu):
    """length of a boundary terminal into its tile (tiles.py verbatim)"""
    return max(4 * width, int(round(0.2 * dbu)))


def seam_wire(layer, horizontal, seam, track, half):
    """the operations of the wire that bridges two boundary terminals of a seam crossing (tiles.py verbatim) --
    purely geometric: needs only the seam plan's (layer, axis, position, track), no re-route."""
    a, b = ((seam - half, track), (seam + half, track)) if horizontal else ((track, seam - half), (track, seam + half))
    return [('path', layer, 'ROUTED', None), ('rule',), ('pt', *a, -1), ('pt', *b, -2)]


def tile_moves(band_dir, done):
    """[(name, x, y, orient)] of the cells a band's own tiles moved (tiles.py verbatim, read from band_dir/<tile>/moves.tsv)"""
    from pathlib import Path
    out = Path(band_dir)
    moves = {}
    for name in sorted(done):
        p = out / name / 'moves.tsv'
        if not p.exists():
            continue
        for line in p.read_text().splitlines()[1:]:
            inst, _ox, _oy, x, y, orient = line.split('\t')
            moves[inst] = (inst, int(x), int(y), orient)
    return list(moves.values())


def apply_moves(block, moves):
    """move the cells in the die database to where their tile routed them; every name must exist (tiles.py verbatim)"""
    for name, x, y, orient in moves:
        inst = block.findInst(name)
        if inst is None:
            raise SystemExit(f'DRD_FAIL: moved cell {name} is not in the die database')
        status = inst.getPlacementStatus()
        inst.setPlacementStatus('PLACED')
        inst.setOrient(orient)
        inst.setLocation(x, y)
        inst.setPlacementStatus(status)
    return len(moves)


def pin_boxes(it):
    """die-coordinate pin boxes [(layer, box)] of an iterm (region_drt.py / tiles.py verbatim)"""
    i, m = it.getInst(), it.getInst().getMaster()
    b, w, h, o = i.getBBox(), m.getWidth(), m.getHeight(), str(i.getOrient())

    def f(x, y):
        return {'R0': (x, y), 'MY': (w - x, y), 'MX': (x, h - y), 'R180': (w - x, h - y), 'R90': (h - y, x),
                'R270': (y, w - x), 'MXR90': (y, x), 'MYR90': (h - y, w - x)}[o]
    out = []
    for mp in it.getMTerm().getMPins():
        for q in mp.getGeometry():
            if q.getTechLayer() is None:
                continue
            (ax, ay), (cx, cy) = f(q.xMin(), q.yMin()), f(q.xMax(), q.yMax())
            out.append((q.getTechLayer().getName(), (b.xMin() + min(ax, cx), b.yMin() + min(ay, cy),
                                                     b.xMin() + max(ax, cx), b.yMin() + max(ay, cy))))
    return out


def bterm_boxes(bt):
    return [(q.getTechLayer().getName(), (q.xMin(), q.yMin(), q.xMax(), q.yMax()))
            for bp in bt.getBPins() for q in bp.getBoxes() if q.getTechLayer() is not None]


# ----------------------------------------------------------------------------------------------- pure: report / partials
REPORT = 'combined_connectivity.json'


def json_safe(o):
    """tuple/set/non-str dict keys -> JSON-able (the last-step crash class: tuple keys)"""
    if isinstance(o, dict):
        return {('|'.join(map(str, k)) if isinstance(k, tuple) else str(k)): json_safe(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, set)):
        return [json_safe(v) for v in (sorted(o) if isinstance(o, set) else o)]
    return o


def write_full(out_dir, name, rows):
    """a full (untruncated) list next to the report; read back once so a bad row fails here, not later"""
    p = os.path.join(out_dir, name)
    with open(p, 'w') as f:
        json.dump(json_safe(rows), f)
    with open(p) as f:
        return len(json.load(f))


def bridge_net_counts(classified):
    """{net: number of bridge seams of that net}"""
    c = collections.Counter(r['net'] for r in classified if r['kind'] == 'bridge')
    return dict(c)


def write_partial(out_dir, stage, data):
    """merge one stage's counts into the report file (atomic replace) and read it back, so a later crash loses nothing"""
    p = os.path.join(out_dir, REPORT)
    cur = {}
    if os.path.exists(p):
        try:
            with open(p) as f:
                cur = json.load(f)
        except ValueError:
            cur = {}
    cur.update(json_safe(data))
    cur.setdefault('stages_done', [])
    if stage not in cur['stages_done']:
        cur['stages_done'].append(stage)
    tmp = p + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(cur, f, indent=1)
    os.replace(tmp, p)
    with open(p) as f:
        return json.load(f)


def finalize_report(out_dir, opens, viol, shorts, dbu, open_before=401):
    """final summary from the stage results; writes the report, reads it back, prints the one-line summary"""
    cur = write_partial(out_dir, 'checks', {})
    nc = reconcile_net_counts(cur.get('band_nets_written', {}), cur.get('nets_written'), open_before, len(opens))
    res = write_partial(out_dir, 'final', dict(
        net_counts=nc, open_nets=len(opens), open_classes=dict(collections.Counter(o['cls'] for o in opens)),
        seam_spacing_violations=len(viol), shorts=len(shorts),
        shorts_detail=[dict(layer=s[0], gap_um=s[1] / dbu, a=s[2], b=s[3]) for s in shorts[:200]]))
    print('BAND_WIRE_COMBINE_DONE', json.dumps({k: v for k, v in res.items() if not k.endswith('_detail')}))
    return res


# ------------------------------------------------------------------------------------------------------- replay (odb)
def combine_odb(band_dirs, out_dir, region_drt_path=None):
    """the real wire-level combine. Only this function (and main()'s 'combine' branch) imports odb / region_drt."""
    import odb
    if region_drt_path:
        sys.path.insert(0, os.path.dirname(os.path.abspath(region_drt_path)))
    else:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import region_drt as R

    bands = {os.path.basename(d.rstrip('/')): load_band_manifest(d) for d in band_dirs}
    any_man = next(iter(bands.values()))
    xs, ys, dbu = any_man['xs'], any_man['ys'], any_man['dbu']
    seams = load_seams(find_seams(band_dirs[0]))

    owner, dup_tiles = tile_band_map(bands)
    if dup_tiles:
        raise SystemExit(f'DRD_FAIL: tiles claimed by more than one input band: {dup_tiles}')
    classified = seam_plan(seams, xs, ys, owner)
    edges = bridge_edges(classified)

    band_moves = {}
    for name, d in zip(bands, band_dirs):
        band_moves[name] = tile_moves(d, bands[name]['tiles'])
    conflicts, _harmless = duplicate_instances(band_moves)
    if conflicts:
        raise SystemExit(f'DRD_FAIL: {len(conflicts)} instances moved to conflicting positions by different bands: '
                          f'{dict(list(conflicts.items())[:5])} ...')

    pieces = collections.defaultdict(list)
    band_nets_written = {}
    for name, d in zip(bands, band_dirs):
        bdb = odb.dbDatabase.create()
        odb.read_db(bdb, os.path.join(d, 'merged.odb'))
        bb = bdb.getChip().getBlock()
        n_written = 0
        for net in bb.getNets():
            if net.isSpecial():
                continue
            ops = wire_ops(odb, net)
            if ops:
                pieces[net.getName()].append(ops)
                n_written += 1
        band_nets_written[name] = n_written
        odb.dbDatabase.destroy(bdb)

    db = R.load_checkpoint(odb, any_man['ckpt'], any_man.get('clock_ndr', 'footprint'))
    block, tech = db.getChip().getBlock(), db.getTech()
    all_moves = [m for ms in band_moves.values() for m in ms]
    n_moved = apply_moves(block, all_moves)

    bridge_count = 0
    for r in classified:
        if r['kind'] != 'bridge':
            continue
        lay = tech.findLayer(r['layer'])
        net = block.findNet(r['net'])
        if net is None:
            continue
        w = R.terminal_rule({r['layer']: lay}, net, r['layer'])[0]
        pieces[r['net']].append(seam_wire(r['layer'], r['axis'] == 0, r['s'], r['t'], terminal_length(w, dbu)))
        bridge_count += 1

    for net in block.getNets():
        for g in list(net.getGuides()):
            odb.dbGuide_destroy(g)
    nets_written = 0
    for nm, pcs in pieces.items():
        net = block.findNet(nm)
        if net is None:
            continue
        encode(odb, block, tech, net, pcs)
        nets_written += 1

    os.makedirs(out_dir, exist_ok=True)
    write_partial(out_dir, 'combine', dict(
        bands=list(bands), cells_moved=n_moved, bridges_added=bridge_count,
        edges_closed={'|'.join(k): v for k, v in edges.items()},
        band_nets_written=band_nets_written, nets_written=nets_written))
    odb.write_db(db, os.path.join(out_dir, 'combined.odb'))
    odb.write_def(block, os.path.join(out_dir, 'combined.def'))
    write_partial(out_dir, 'db_written', dict(combined_odb=os.path.join(out_dir, 'combined.odb')))
    return run_checks(odb, R, db, set(owner), xs, ys, dbu, out_dir, bridge_net_counts(classified))


def run_checks(odb, R, db, done, xs, ys, dbu, out_dir, bridge_nets=None):
    """opens, seam spacing and short scan on a combined database; each stage writes its count to the partial file
    BEFORE the next, heavier stage, then the final report is written and read back"""
    block, tech = db.getChip().getBlock(), db.getTech()
    layers = {l.getName() for l in tech.getLayers() if l.getType() == 'ROUTING'}
    alll = tuple(f'M{i}' for i in range(1, int(R.top_layer(layers)[1:]) + 1))
    opens = []
    for net in block.getNets():
        if not routable(net):
            continue
        tp = [pin_boxes(it) for it in net.getITerms()] + [bterm_boxes(bt) for bt in net.getBTerms()]
        tp = [p for p in tp if p]
        tilenames = {'t%d_%d' % tile_of((p[0][1][0] + p[0][1][2]) // 2, (p[0][1][1] + p[0][1][3]) // 2, xs, ys) for p in tp}
        if not tilenames <= done:
            continue
        shapes, grp, prev = [], 0, None
        for lay, box, kind, _ in R.wire_shapes(odb, net, alll):
            g = None
            if kind == 'via':
                c = ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
                if c != prev:
                    grp, prev = grp + 1, c
                g = ('V', grp)
            shapes.append((lay, box, g))
        n = components(shapes, tp)
        if n > 1:
            opens.append(dict(net=net.getName(), cls=net_class(net.getName()), parts=n, tiles=sorted(tilenames)))
    bn = bridge_nets or {}
    for o in opens:
        o['bridge_seams'] = bn.get(o['net'], 0)
    write_full(out_dir, 'opens_full.json', opens)
    write_partial(out_dir, 'opens', dict(open_nets=len(opens), open_classes=dict(collections.Counter(o['cls'] for o in opens)),
                                         open_with_bridge=sum(1 for o in opens if o['bridge_seams']),
                                         opens_detail=opens[:200]))
    sx = [xs[i] for i in range(1, len(xs) - 1)]
    sy = [ys[j] for j in range(1, len(ys) - 1)]
    shapes, rule = [], {}
    for net in block.getNets():
        if net.isSpecial():
            continue
        for lay, box, _, _ in R.wire_shapes(odb, net, alll):
            if near_seams(box, sx, sy, dbu):
                shapes.append((lay, box, net.getName()))
                if net.getName() not in rule:
                    rule[net.getName()] = net.getNonDefaultRule()
    cache = {}

    def need(layer, net, _):
        k = (layer, net)
        if k not in cache:
            lay = tech.findLayer(layer)
            lr = rule[net].getLayerRule(lay) if rule[net] is not None else None
            cache[k] = max(lay.getSpacing(), lr.getSpacing() if lr is not None else 0)
        return cache[k]
    viol = spacing_pairs(shapes, need)
    write_full(out_dir, 'seam_spacing_full.json', [dict(
        layer=v[0], gap_um=v[1] / dbu, need_um=max(need(v[0], v[2], None), need(v[0], v[3], None)) / dbu,
        layer_default_um=tech.findLayer(v[0]).getSpacing() / dbu,
        rule_a_um=(rule[v[2]].getLayerRule(tech.findLayer(v[0])).getSpacing() / dbu if rule[v[2]] is not None and rule[v[2]].getLayerRule(tech.findLayer(v[0])) is not None else None),
        rule_b_um=(rule[v[3]].getLayerRule(tech.findLayer(v[0])).getSpacing() / dbu if rule[v[3]] is not None and rule[v[3]].getLayerRule(tech.findLayer(v[0])) is not None else None),
        a=v[2], b=v[3], box_a_um=[c / dbu for c in v[4]], box_b_um=[c / dbu for c in v[5]]) for v in viol])
    write_partial(out_dir, 'seam_spacing', dict(seam_spacing_violations=len(viol),
                                                 seam_spacing_detail=[dict(layer=v[0], gap_um=v[1] / dbu, a=v[2], b=v[3]) for v in viol[:200]]))
    shorts = short_pairs(shapes)
    return finalize_report(out_dir, opens, viol, shorts, dbu)


def checks_only(db_path, band_dirs, out_dir, region_drt_path=None):
    """re-run only the checks + report on an already written combined database (no wire replay)"""
    import odb
    sys.path.insert(0, os.path.dirname(os.path.abspath(region_drt_path or __file__)))
    import region_drt as R
    bands = {os.path.basename(d.rstrip('/')): load_band_manifest(d) for d in band_dirs}
    man = next(iter(bands.values()))
    owner, _ = tile_band_map(bands)
    db = odb.dbDatabase.create()
    odb.read_db(db, db_path)
    os.makedirs(out_dir, exist_ok=True)
    cl = seam_plan(load_seams(find_seams(band_dirs[0])), man['xs'], man['ys'], owner)
    return run_checks(odb, R, db, set(owner), man['xs'], man['ys'], man['dbu'], out_dir, bridge_net_counts(cl))


# ------------------------------------------------------------------------------------------------------------- CLI
def cmd_plan(a):
    bands = {os.path.basename(d.rstrip('/')): load_band_manifest(d) for d in a.bands}
    any_man = next(iter(bands.values()))
    seams = load_seams(a.seams or find_seams(a.bands[0]))
    owner, dup_tiles = tile_band_map(bands)
    classified = seam_plan(seams, any_man['xs'], any_man['ys'], owner)
    print('tiles', sum(len(m['tiles']) for m in bands.values()), 'duplicate tile claims', len(dup_tiles))
    print('seam classes', plan_summary(classified))
    print('bridge edges (band_a|band_b: seams to add)', bridge_edges(classified))
    if dup_tiles:
        print('DUPLICATE TILES', dup_tiles)
    return dict(bands=list(bands), tiles=sum(len(m['tiles']) for m in bands.values()), dup_tiles=dup_tiles,
                seam_summary=plan_summary(classified), bridge_edges=bridge_edges(classified))


def cmd_combine(a):
    if a.checks_only:
        return checks_only(a.checks_only, a.bands, a.out, a.region_drt)
    return combine_odb(a.bands, a.out, a.region_drt)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--bands', nargs='+', required=True)
    p.add_argument('--seams')
    c = sub.add_parser('combine')
    c.add_argument('--bands', nargs='+', required=True)
    c.add_argument('--out', required=True)
    c.add_argument('--region-drt')
    c.add_argument('--checks-only', metavar='COMBINED_ODB', help='skip the replay: run opens/spacing/short checks + report on this saved database')
    a = ap.parse_args(argv)
    {'plan': cmd_plan, 'combine': cmd_combine}[a.cmd](a)


if __name__ == '__main__':
    main()
