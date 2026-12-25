#!/usr/bin/env python3
"""Die-region detailed route: the GRT-vs-DRT error bar of a die-level global route (any die; README.md).

A die is closed at the die level by a full-die GLOBAL route (GRT) plus STA on GRT parasitics; no flat full-die detailed
route is run (academic validation).  This tool measures how far that global route is from a real detailed route on
representative windows cut from the die's own GRT checkpoint:

  pick     (host)       windows from the die GRT itself: worst congestion, longest relay link, IO edge, dense column
  stage    (host)       one run dir per window: cut -> DRT on the clipped die guides -> RCX -> STA GRT / RCX
  cut      (container)  openroad -python: keep instances fully inside the window as FIXED real abstracts; an intruding
                        instance becomes its OBS obstructions plus its in-window pins as fixed terminals (no region
                        growth); every die net that leaves the window gets a terminal where ITS die guide crosses the
                        edge, on that guide's layer, on a free track; guides clipped and kept; PDN clipped
  spef     (host)       the die GRT SPEF filtered to the window's internal nets (STA on GRT parasitics of record)
  compare  (host)       DRC classes, wire length / vias / per-layer length GRT vs DRT, layer-contract audit,
                        relay-path STA slack GRT vs RCX -> compare.json

Layer contract (owner, hierarchy contract 2026-10-11): die nets route M4-M9; hard blocks are abstracts whose OBS own
M1-M7 (tile signals <= M6, tile PG M7), so over a block body only M8/M9 carry die nets.  Pin keepout is ABOVE ONLY:
the tool adds nothing on the layer below any block pin; it audits that the layer above every in-window face pin is
reachable (pin_access audit in cut.json).  Special nets of the die GRT checkpoint (PG) are not routed; the die clock
tree's own cells and nets (ck_*) are ordinary nets, routed under the die clock non-default rule (README).
"""
import json
import os
import re
import sys

from pathlib import Path

PITCH = {'M4': 0.048, 'M5': 0.048, 'M6': 0.064, 'M7': 0.064, 'M8': 0.080, 'M9': 0.080}
ADJ = {'M4': 0.30, 'M5': 0.30, 'M6': 0.05, 'M7': 0.05, 'M8': 0.05, 'M9': 0.05}   # die GRT layer adjustments
HDIR = {'M4': True, 'M5': False, 'M6': True, 'M7': False, 'M8': True, 'M9': False}  # ASAP7 preferred directions
# STACK14 (ASAP7 + 5 added layers, all ASSUMED): M10-M12 signal, M13-M14 thick (die PG / clock).  A database that has
# M14 is routed up to M14 and takes no M8/M9 clock rule (the die clock is on the thick layers).
HDIR.update({'M10': True, 'M11': False, 'M12': True, 'M13': False, 'M14': True})


def top_layer(layers):
    """highest routing layer of the die: M14 (retired 14-layer stack), M13 (stack13: M10-M11 signal, M12-M13 thick
    die PG / clock / reset, OWNER 12-08), else M9"""
    return 'M14' if 'M14' in layers else 'M13' if 'M13' in layers else 'M9'


def die_layer_names(layers):
    """die routing layers present, M4 upward"""
    return [f'M{i}' for i in range(4, int(top_layer(layers)[1:]) + 1)]


OBS_LAYERS = {}      # (library id, master id) -> layer names of the master's OBS (millions of boxes on a real abstract)


def obs_layers(master):
    """names of the layers a master's obstructions use, read once per master (filled before the tile cut forks)"""
    key = master.getLib().getId(), master.getId()
    got = OBS_LAYERS.get(key)
    if got is None:
        got = OBS_LAYERS[key] = frozenset(ob.getTechLayer().getName() for ob in master.getObstructions()
                                          if ob.getTechLayer() is not None)
    return got


SPECIAL_INDEX = {}      # net name -> [(wire type, arrays)] of its special wires; filled once before the tile cut forks


def build_special_index(block):
    """One pass over the special wires (a die power grid is tens of millions of boxes) into flat arrays, so that each
    forked tile selects its window instead of walking every box again."""
    import array
    SPECIAL_INDEX.clear()
    total = 0
    for n in block.getNets():
        if not n.isSpecial():
            continue
        wires = []
        for sw in n.getSWires():
            box, ref, kind = array.array('q'), array.array('i'), array.array('i')
            refs, kinds = {}, {}
            objs, names = [], []
            for sb in sw.getWires():
                shape = sb.getWireShapeType()
                if shape not in kinds:
                    kinds[shape] = len(names)
                    names.append(shape)
                if sb.isVia():
                    obj = sb.getTechVia() or sb.getBlockVia()
                    px, py = sb.getViaXY()
                else:
                    obj = sb.getTechLayer()
                    px = py = 0
                key = (sb.isVia(), obj.getName())
                if key not in refs:
                    refs[key] = len(objs)
                    objs.append((sb.isVia(), obj))
                box.extend((sb.xMin(), sb.yMin(), sb.xMax(), sb.yMax(), px, py))
                ref.append(refs[key])
                kind.append(kinds[shape])
            total += len(ref)
            wires.append((sw.getWireType(), box, ref, kind, objs, names))
        SPECIAL_INDEX[n.getName()] = wires
    return total


def window_select(box, window):
    """(inside, overlaps) boolean arrays of the flat (x0, y0, x1, y1, via x, via y) boxes against the window"""
    import numpy as np
    a = np.frombuffer(box, dtype=np.int64).reshape(-1, 6)
    x0, y0, x1, y1 = window
    inside_ = (a[:, 0] >= x0) & (a[:, 1] >= y0) & (a[:, 2] <= x1) & (a[:, 3] <= y1)
    over = (a[:, 0] < x1) & (a[:, 2] > x0) & (a[:, 1] < y1) & (a[:, 3] > y0)
    return a, inside_, over


def special_clip(odb, block, window):
    """keep / clip / drop every indexed special shape to the window and rewrite the wires with only what remains.
    Same rule as the per-box loop: inside kept; a via not fully inside, and anything outside, removed; wires clipped."""
    import numpy as np
    x0, y0, x1, y1 = window
    count = dict(kept=0, clipped=0, removed=0)
    for name, wires in SPECIAL_INDEX.items():
        net = block.findNet(name)
        old = list(net.getSWires())
        for sw, (wire_type, box, ref, kind, objs, names) in zip(old, wires):
            a, inside_, over = window_select(box, window)
            refs = np.frombuffer(ref, dtype=np.int32)
            kinds = np.frombuffer(kind, dtype=np.int32)
            is_via = np.array([v for v, _ in objs], dtype=bool)[refs] if len(refs) else np.zeros(0, bool)
            clip = ~inside_ & ~is_via & over
            count['kept'] += int(inside_.sum())
            count['clipped'] += int(clip.sum())
            count['removed'] += int(len(refs) - inside_.sum() - clip.sum())
            odb.dbSWire_destroy(sw)
            sel = np.flatnonzero(inside_ | clip)
            if not len(sel):
                continue
            new = odb.dbSWire_create(net, wire_type)
            for i in sel.tolist():
                via, obj = objs[refs[i]]
                bx0, by0, bx1, by1, px, py = a[i].tolist()
                if via:
                    odb.dbSBox_create(new, obj, px, py, names[kinds[i]])
                else:
                    odb.dbSBox_create(new, obj, max(bx0, x0), max(by0, y0), min(bx1, x1), min(by1, y1), names[kinds[i]])
    return count


OBS_ARRAYS = {}      # (library id, master id, orient) -> ({layer: (x0, y0, x1, y1) arrays, oriented master frame}, bbox)


def clipped_boxes(arrays, origin, clip):
    """(x0, y0, x1, y1) lists of the master-frame boxes placed at origin and clipped to clip; empty ones dropped"""
    import numpy as np
    ax, ay, bx, by = arrays
    ox0 = np.maximum(ax + origin[0], clip[0])
    oy0 = np.maximum(ay + origin[1], clip[1])
    ox1 = np.minimum(bx + origin[0], clip[2])
    oy1 = np.minimum(by + origin[1], clip[3])
    keep = (ox1 > ox0) & (oy1 > oy0)
    return zip(ox0[keep].tolist(), oy0[keep].tolist(), ox1[keep].tolist(), oy1[keep].tolist())


def stack_ndr(tech, ndr):
    """the M8/M9 die clock rule does not apply to a 14-layer database"""
    if tech.findLayer('M13') is not None and ndr == 'footprint':
        print('DRD added layers: die clock on the thick layers, no M8/M9 clock rule', flush=True)
        return 'none'
    return ndr
LV = {f'M{k}': k for k in range(1, 10)}


# ----------------------------------------------------------------------------------------------------------- host
def parse_lef(paths):
    ms = {}
    for p in paths:
        t = Path(p).read_text()
        for m in re.finditer(r'\nMACRO (\S+)(.*?)\nEND \1', t, re.S):
            b = m.group(2)
            w, h = (float(v) for v in re.search(r'SIZE (\S+) BY (\S+)', b).groups())
            obs = b.split('\n  OBS')[-1] if '\n  OBS' in b else ''
            ms[m.group(1)] = dict(w=w, h=h, obs=sorted({l for l in re.findall(r'LAYER (\S+)', obs) if l in LV},
                                                       key=LV.get))
    return ms


def parse_def_components(path):
    units, die, comps = 1000, None, []
    with open(path) as f:
        for ln in f:
            if ln.startswith('UNITS'):
                units = int(ln.split()[3])
            elif ln.startswith('DIEAREA'):
                v = [int(x) for x in re.findall(r'-?\d+', ln)]
                die = [v[0] / units, v[1] / units, v[2] / units, v[3] / units]
            elif ln.startswith('COMPONENTS'):
                break
        for ln in f:
            if ln.startswith('END COMPONENTS'):
                break
            m = re.match(r'\s*- (\S+) (\S+) .*?(?:FIXED|PLACED) \( (-?\d+) (-?\d+) \) (\S+)', ln)
            if m:
                comps.append((m.group(1), m.group(2), int(m.group(3)) / units, int(m.group(4)) / units, m.group(5)))
    return units, die, comps


def parse_guides(path, units):
    """yield (net, [(layer, x0, y0, x1, y1) um])"""
    net, boxes = None, []
    with open(path) as f:
        for ln in f:
            s = ln.split()
            if not s:
                continue
            if len(s) == 5:
                boxes.append((s[4], int(s[0]) / units, int(s[1]) / units, int(s[2]) / units, int(s[3]) / units))
            elif s[0] == '(':
                boxes = []
            elif s[0] == ')':
                yield net, boxes
            else:
                net = s[0]


def pick(a):
    import numpy as np
    ms = parse_lef(a.lef)
    units, die, comps = parse_def_components(a.def_)
    B = a.bin_um
    nx, ny = int((die[2] - die[0]) / B) + 1, int((die[3] - die[1]) / B) + 1
    lays = list(PITCH)
    dem = {l: np.zeros((nx, ny)) for l in lays}
    cap = {l: np.full((nx, ny), B / PITCH[l] * (1 - ADJ[l])) for l in lays}
    bodies = []
    for name, mst, x, y, o in comps:
        m = ms.get(mst)
        if m is None:
            continue
        w, h = (m['h'], m['w']) if o in ('E', 'W', 'FE', 'FW') else (m['w'], m['h'])
        bodies.append((name, mst, x, y, x + w, y + h))
        for l in m['obs']:
            if l in cap:
                i0, i1, j0, j1 = int(x / B), int((x + w) / B), int(y / B), int((y + h) / B)
                for i in range(i0, min(i1, nx - 1) + 1):
                    fx = (min(x + w, (i + 1) * B) - max(x, i * B)) / B
                    for j in range(j0, min(j1, ny - 1) + 1):
                        fy = (min(y + h, (j + 1) * B) - max(y, j * B)) / B
                        cap[l][i, j] *= max(0.0, 1 - fx * fy)
    gcell, relay, longest = None, [], []
    nn = 0
    for net, boxes in parse_guides(a.guide, units):
        nn += 1
        if not boxes:
            continue
        if gcell is None:
            gcell = min(min(b[3] - b[1], b[4] - b[2]) for b in boxes)
        bx = (min(b[1] for b in boxes), min(b[2] for b in boxes), max(b[3] for b in boxes), max(b[4] for b in boxes))
        hp = bx[2] - bx[0] + bx[3] - bx[1]
        (relay if '__r' in net else longest).append((hp, net, bx))
        if len(relay) > 4000:
            relay = sorted(relay, reverse=True)[:200]
        if len(longest) > 4000:
            longest = sorted(longest, reverse=True)[:200]
        for l, x0, y0, x1, y1 in boxes:
            if l not in dem:
                continue
            d = dem[l]
            for i in range(int(x0 / B), min(int(x1 / B), nx - 1) + 1):
                ox = min(x1, (i + 1) * B) - max(x0, i * B)
                if ox <= 0:
                    continue
                for j in range(int(y0 / B), min(int(y1 / B), ny - 1) + 1):
                    oy = min(y1, (j + 1) * B) - max(y0, j * B)
                    if oy > 0:
                        d[i, j] += ox * oy / (B * gcell)
    util = np.zeros((nx, ny))
    for l in lays:
        u = np.where(cap[l] >= 1.0, dem[l] / np.maximum(cap[l], 1.0), 0.0)
        util = np.maximum(util, u)
    tot = sum(dem[l] for l in lays)
    k = max(1, int(round(a.win_um / B)))

    def wsum(arr):
        S = np.zeros((nx + 1, ny + 1))
        S[1:, 1:] = arr.cumsum(0).cumsum(1)
        return S[k:, k:] - S[:-k, k:] - S[k:, :-k] + S[:-k, :-k]
    chosen = []

    def free(w):
        return all(w[2] <= c['win'][0] or w[0] >= c['win'][2] or w[3] <= c['win'][1] or w[1] >= c['win'][3]
                   for c in chosen)

    def best(score, why, extra=None):
        order = np.dstack(np.unravel_index(np.argsort(-score, axis=None), score.shape))[0]
        for i, j in order[:200000]:
            w = [die[0] + i * B, die[1] + j * B, min(die[2], die[0] + (i + k) * B), min(die[3], die[1] + (j + k) * B)]
            if free(w):
                chosen.append(dict(name=why, win=[round(v, 3) for v in w], score=float(score[i, j]), **(extra or {})))
                return
    ov = np.zeros((nx, ny))
    # r5 2026-10-14: global_route writes -congestion_report_file only when it leaves congestion; an absent report after a
    # GRT with total overflow 0 means no overflow gcells (c8p REGION_PICK_FAIL was this FileNotFoundError)
    if a.congestion_rpt and Path(a.congestion_rpt).exists():
        for m in re.finditer(r'bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\)',
                             Path(a.congestion_rpt).read_text()):
            cx, cy = (float(m.group(1)) + float(m.group(3))) / 2, (float(m.group(2)) + float(m.group(4))) / 2
            ov[min(nx - 1, int(cx / B)), min(ny - 1, int(cy / B))] += 1
    if ov.sum() > 0:
        # the die GRT's own overflow gcells decide; guide utilisation breaks ties
        best(wsum(ov) + 1e-3 * wsum(util) / (k * k), 'cong',
             dict(metric='GRT overflow gcells in the window (congestion report) + 1e-3 x mean guide utilisation',
                  grt_overflow_gcells_total=int(ov.sum())))
    else:
        best(wsum(util) / (k * k), 'cong', dict(metric='mean max-layer guide utilisation over the window'))
    if chosen and ov.sum() > 0:
        w = chosen[-1]['win']
        chosen[-1]['grt_overflow_gcells_in_window'] = int(ov[int(w[0] / B):int(w[0] / B) + k,
                                                            int(w[1] / B):int(w[1] / B) + k].sum())
    clk = re.compile(a.skip_net_re)
    rl = [r for r in sorted(relay or longest, reverse=True) if not clk.search(r[1]) and
          max(r[2][2] - r[2][0], r[2][3] - r[2][1]) <= a.max_win_um]
    for hp, net, bx in rl:
        cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
        half = max(a.win_um, bx[2] - bx[0] + 2 * a.margin_um, bx[3] - bx[1] + 2 * a.margin_um) / 2
        w = [max(die[0], cx - half), max(die[1], cy - half), min(die[2], cx + half), min(die[3], cy + half)]
        if free(w):
            chosen.append(dict(name='relay', win=[round(v, 3) for v in w], score=hp, net=net,
                               metric='longest relay-hop net by guide HPWL (um)'))
            break
    phys = [b for b in bodies if re.search(a.io_master_re, b[1], re.I)]
    cands = []
    for name, mst, x0, y0, x1, y1 in phys:
        dl, dr, db, dt = x0 - die[0], die[2] - x1, y0 - die[1], die[3] - y1
        side = min((dl, 'W'), (dr, 'E'), (db, 'S'), (dt, 'N'))[1]
        W = a.win_um
        if side in ('W', 'E'):
            depth = min(die[2] - die[0], (x1 - x0) + W / 2)
            cy = (y0 + y1) / 2
            w = [die[0], cy - W / 2, die[0] + depth, cy + W / 2] if side == 'W' else \
                [die[2] - depth, cy - W / 2, die[2], cy + W / 2]
        else:
            depth = min(die[3] - die[1], (y1 - y0) + W / 2)
            cx = (x0 + x1) / 2
            w = [cx - W / 2, die[1], cx + W / 2, die[1] + depth] if side == 'S' else \
                [cx - W / 2, die[3] - depth, cx + W / 2, die[3]]
        w = [max(die[0], w[0]), max(die[1], w[1]), min(die[2], w[2]), min(die[3], w[3])]
        i0, i1, j0, j1 = int(w[0] / B), int(w[2] / B), int(w[1] / B), int(w[3] / B)
        cands.append((float(tot[i0:i1 + 1, j0:j1 + 1].sum()), name, side, w))
    for sc, name, side, w in sorted(cands, reverse=True):
        if free(w):
            chosen.append(dict(name='ioedge', win=[round(v, 3) for v in w], score=sc, phy=name, side=side,
                               metric='guide demand (tracks x bins) of the PHY face window'))
            break
    col = tot.sum(1)
    cs = np.convolve(col, np.ones(k), 'valid')
    for i in np.argsort(-cs):
        sc = wsum(tot)[i]
        for j in np.argsort(-sc):
            w = [die[0] + i * B, die[1] + j * B, min(die[2], die[0] + (i + k) * B), min(die[3], die[1] + (j + k) * B)]
            if free(w):
                chosen.append(dict(name='column', win=[round(v, 3) for v in w], score=float(sc[j]),
                                   column_x_um=[w[0], w[2]], metric='densest full-height column, then its densest window'))
                break
        else:
            continue
        break
    out = dict(guide=str(a.guide), def_=str(a.def_), nets=nn, bin_um=B, win_um=a.win_um, gcell_um=gcell,
               die_um=die, util_max=float(util.max()), windows=chosen)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, indent=1))
    print(json.dumps(chosen, indent=1))


# ------------------------------------------------------------------------------------------------------ pin access
# The die GRT kit replaces the M1-M3 track grids with placeholders (die_trial.coarse_tracks: the router derives its
# 10.8 um gcell from the M3 pitch).  On those no standard-cell pin has an access point, so the die clock cells abort
# detailed route with DRT-0073.  Every detailed route therefore restores the platform's M1-M3 tracks first
# (gen_phys.M123_TRACKS = asap7 make_tracks; (x_offset, x_pitch, y_offset, y_pitch) um, die origin).
M123 = {'M1': [(0.009, 0.036, 0.009, 0.036)],
        'M2': [(0.009, 0.036, y, 0.270) for y in (0.045, 0.081, 0.117, 0.153, 0.189, 0.225, 0.270)],
        'M3': [(0.009, 0.036, 0.009, 0.036)]}


def restore_pin_tracks(odb, block, tech, dbu):
    """replace the M1-M3 track grids of the full die block by the platform's (before any region clip)"""
    die = block.getDieArea()
    for ln, pats in M123.items():
        lay = tech.findLayer(ln)
        old = block.findTrackGrid(lay)
        if old is not None:
            odb.dbTrackGrid.destroy(old)
        ng = odb.dbTrackGrid.create(block, lay)
        for xo, xp, yo, yp in pats:
            for o, s, lo, hi, add in ((xo, xp, die.xMin(), die.xMax(), ng.addGridPatternX),
                                      (yo, yp, die.yMin(), die.yMax(), ng.addGridPatternY)):
                o, s = lo + int(round(o * dbu)), int(round(s * dbu))
                add(o, (hi - o) // s + 1, s)


# ------------------------------------------------------------------------------------------------- router gcell
# DRT takes its gcell from the guide boxes and sizes every worker (7 x 7 gcells) by it.  The die GRT gcell is 10.8 um:
# with the platform pin tracks one worker then holds ~4500 x 4500 x 9 grid nodes (4-16 GB per thread: 387 GB for HEAD
# on 2026-11-30).  The guides are handed over as strips of DRT_GCELL (same area), so a worker is 1/16 the size.
DRT_GCELL = float(os.environ.get('DRD_GCELL_UM', '2.7'))


def guide_strips(box, horizontal, g):
    """(x0, y0, x1, y1) as strips g wide across its short side (a square: along the layer's preferred direction)"""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    along_x = w > h or (w == h and horizontal)
    lo, hi = (y0, y1) if along_x else (x0, x1)
    edges = sorted({lo, hi, *range((lo // g + 1) * g, hi, g)})
    return [(x0, a, x1, b) if along_x else (a, y0, b, y1) for a, b in zip(edges, edges[1:])]


def clock_reservations(rects, die_w, die_h):
    """indices of the die clock's track reservations among (layer, x0, y0, x1, y1) die obstructions: the M8/M9 pieces
    that are not die-spanning PG stripes (die_trial.reserve_rects, the clock wire's own NDR footprint)"""
    return [i for i, (l, x0, y0, x1, y1) in enumerate(rects)
            if l in ('M8', 'M9') and x1 - x0 < die_w / 2 and y1 - y0 < die_h / 2]


def drop_clock_reservations(odb, block):
    """The reservations stand for the clock's tracks.  They are not metal and no net may cross them, the clock net
    included (shorts / spacing against 'obstruction' at its taps and cells), so the routes remove them and give the clock
    nets the non-default rule that claims the same tracks (apply_clock_ndr)."""
    if not any(i.getName().startswith('ck_') for i in block.getInsts()):
        return 0
    obs = list(block.getObstructions())
    rects = []
    for o in obs:
        b = o.getBBox()
        rects.append((b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    die = block.getDieArea()
    drop = clock_reservations(rects, die.dx(), die.dy())
    for i in drop:
        odb.dbObstruction_destroy(obs[i])
    return len(drop)


# ------------------------------------------------------------------------------------------ die clock non-default rule
# die_trial's clock kit: "5 tracks per wire: 2W2S NDR + shields" (die_trial.NDR_TRACKS; model wire R / 2 = twice the
# minimum width).  The shields are not drawn by the die flow, so the router keeps signals out of the whole reserved
# footprint: width = 2 x LEF minimum, spacing = (NDR_TRACKS x pitch - width) / 2 = the distance from the wire edge to the
# edge of die_trial.reserve_rects (ASAP7 M8/M9: width 0.08, spacing 0.16 um).  "0.08" (2S alone) is for a die that draws
# its shields.  "none" routes the clock without a rule (the 2026-11-30 behaviour, for A/B only).
NDR_NAME = 'OT_DIECK_NDR3W'
NDR_OLD = ('OT_DIECK_NDR',)            # the 2W (80 nm) rule of checkpoints before 12-05: replaced
# HEAD-NDR 12-05: M8.W.4 (DRM Table 3.18.1) asks 120 nm on any M8 / M9 wire of length >= 1800 nm: 3 x LEF minimum.  The
# footprint stays 5 tracks, so the spacing becomes 140 nm (>= 120 nm, M8.S.6 for a 120 nm wire).
NDR_WIDTH_X = 3
NDR_TRACKS = 5
NDR_LAYERS = ('M8', 'M9')
NDR_VIAS = ('VIA78', 'VIA89')          # default vias that land on an NDR layer: widened copies go into the rule
NDR_LONG_METAL = ('VIA89', 'M8')       # the one via metal made long enough for min area (README: Min Step)


def ndr_rule(width_min, pitch, spec='footprint'):
    """(width, spacing) of the die clock rule in the units of the inputs; spec = 'footprint' or a spacing"""
    w = NDR_WIDTH_X * width_min
    return w, ((NDR_TRACKS * pitch - w) / 2 if spec == 'footprint' else float(spec))


def ndr_tcl(spec='footprint'):
    """GRT-side Tcl (before global_route): the rule on every die clock net and the clock reservations removed, so the
    global route sees the same database as detailed route (a net that already carries a rule keeps it).  HEAD 2026-12-01:
    zero overflow, and the guides are byte-identical with and without this (README), so a track charge for the rule in the
    global route is not shown."""
    s = '(%d * [$L getPitch] - %d * [$L getWidth]) / 2.0' % (NDR_TRACKS, NDR_WIDTH_X) if spec == 'footprint' else \
        '%g * [$ot_blk getDbUnitsPerMicron]' % float(spec)
    return r"""# die clock non-default rule (tools/die_region_drt)
set ot_blk [ord::get_db_block]
set ot_dbu [expr {double([$ot_blk getDbUnitsPerMicron])}]
set ot_ck {}
foreach i [$ot_blk getInsts] {
  if {![string match ck_* [$i getName]]} continue
  foreach it [$i getITerms] {
    set n [$it getNet]
    if {$n eq "NULL" || [$n isSpecial] || [$n getSigType] in {POWER GROUND}} continue
    dict set ot_ck [$n getName] $n
  }
}
if {[dict size $ot_ck]} {
  set ot_w {}; set ot_s {}
  foreach l {%LAYERS%} {
    set L [[ord::get_db_tech] findLayer $l]
    lappend ot_w $l [expr {%X% * [$L getWidth] / $ot_dbu}]
    lappend ot_s $l [expr {%SPACE% / $ot_dbu}]
  }
  create_ndr -name %NAME% -width $ot_w -spacing $ot_s
  set ot_ndr [$ot_blk findNonDefaultRule %NAME%]
  # vias as wide as the rule's wire on %LAYERS% (the default via metal is half that width: min-step at every junction)
  set ot_tech [ord::get_db_tech]
  foreach base {%VIAS%} {
    set bv [$ot_tech findVia $base]
    if {$bv eq "NULL"} continue
    set v [odb::dbTechVia_create $ot_tech %NAME%_$base]
    foreach q [$bv getBoxes] {
      set l [$q getTechLayer]
      set x0 [$q xMin]; set y0 [$q yMin]; set x1 [$q xMax]; set y1 [$q yMax]
      if {[$l getName] in {%LAYERS%}} {
        # half width h across; %LONG% also gets the length (along M8) at which that metal meets M8 min area on its own
        set h [expr {%X% * [$l getWidth] / 2}]; set ax $h; set ay $h
        if {"$base/[$l getName]" eq "%LONG%"} {
          # dbTechLayer getArea is in database units squared (ASAP7 M8: 7520), not um2
          set ax [expr {max(int(ceil([$l getArea] / (4.0 * $h) / 4.0)) * 4, $h)}]
          if {$ax > 8 * $h} { error "DRD_FAIL: min-area via metal half length $ax on [$l getName]" }
        }
        set x0 [expr {min($x0, -$ax)}]; set y0 [expr {min($y0, -$ay)}]; set x1 [expr {max($x1, $ax)}]; set y1 [expr {max($y1, $ay)}]
      }
      odb::dbBox_create $v $l $x0 $y0 $x1 $y1
    }
    $ot_ndr addUseVia $v
  }
  set ot_n 0; set ot_kept 0
  dict for {nm n} $ot_ck {
    if {[$n getNonDefaultRule] ne "NULL"} { incr ot_kept; continue }
    $n setNonDefaultRule $ot_ndr; incr ot_n
  }
  # die ports of the clock (tap stand-ins) on %LAYERS% take the rule's width: a wide via on a minimum-width pin pokes
  # out of it (min step, and a short where the pin lies under a PG obstruction)
  set ot_wide 0
  dict for {nm n} $ot_ck {
    foreach bt [$n getBTerms] {
      foreach bp [$bt getBPins] {
        set boxes {}; set grow 0
        foreach bx [$bp getBoxes] {
          set l [$bx getTechLayer]; set ln [$l getName]; set h [expr {%X% * [$l getWidth] / 2}]
          set x0 [$bx xMin]; set y0 [$bx yMin]; set x1 [$bx xMax]; set y1 [$bx yMax]
          if {$ln in {%LAYERS%}} {
            if {$x1 - $x0 < 2 * $h} { set c [expr {($x0 + $x1) / 2}]; set x0 [expr {$c - $h}]; set x1 [expr {$c + $h}]; set grow 1 }
            if {$y1 - $y0 < 2 * $h} { set c [expr {($y0 + $y1) / 2}]; set y0 [expr {$c - $h}]; set y1 [expr {$c + $h}]; set grow 1 }
          }
          lappend boxes [list $l $x0 $y0 $x1 $y1]
        }
        if {!$grow} continue
        set st [$bp getPlacementStatus]
        odb::dbBPin_destroy $bp
        set np [odb::dbBPin_create $bt]
        foreach b $boxes { odb::dbBox_create $np {*}$b }
        $np setPlacementStatus $st
        incr ot_wide
      }
    }
  }
  set ot_die [$ot_blk getDieArea]; set ot_drop 0
  foreach o [$ot_blk getObstructions] {
    set b [$o getBBox]
    if {[[$b getTechLayer] getName] in {%LAYERS%} && [$b xMax] - [$b xMin] < [$ot_die dx] / 2.0
        && [$b yMax] - [$b yMin] < [$ot_die dy] / 2.0} { odb::dbObstruction_destroy $o; incr ot_drop }
  }
  puts "OT_CLOCK_NDR %NAME% width=$ot_w spacing=$ot_s nets=$ot_n kept_own_rule=$ot_kept reservations_removed=$ot_drop ports_widened=$ot_wide"
}
""".replace('%LAYERS%', ' '.join(NDR_LAYERS)).replace('%SPACE%', s).replace('%NAME%', NDR_NAME) \
        .replace('%VIAS%', ' '.join(NDR_VIAS)) \
        .replace('%LONG%', '/'.join(NDR_LONG_METAL)).replace('%X%', str(NDR_WIDTH_X))


def wide_via_box(box, layer_width, min_area=0.0, horizontal=True):
    """a default via's metal box (x0, y0, x1, y1; database units) on an NDR layer, grown to the rule width (2 x
    layer_width) across and, along the preferred direction, to the length at which it meets min_area (dbu^2) on its own.
    Shorter metal makes TritonRoute add a min-area patch at the layer's DEFAULT width, a 0.5-width step against the wide
    wire (Min Step on both edges; HEAD window 15552,16200, 2026-12-01)."""
    h = NDR_WIDTH_X * layer_width // 2
    a = max(h, -(-min_area // (4 * h) // 4) * 4)
    if a > 8 * h:
        raise SystemExit(f'DRD_FAIL: min-area via metal half length {a} for width {2 * h} (area in the wrong unit?)')
    ax, ay = (a, h) if horizontal else (h, a)
    return int(min(box[0], -ax)), int(min(box[1], -ay)), int(max(box[2], ax)), int(max(box[3], ay))


def add_wide_vias(odb, tech, rule):
    for base in NDR_VIAS:
        bv = tech.findVia(base)
        if bv is None:
            continue
        name = f'{NDR_NAME}_{base}'
        v = tech.findVia(name)
        if v is None:
            v = odb.dbTechVia.create(tech, name)
            for q in bv.getBoxes():
                lay = q.getTechLayer()
                b = (q.xMin(), q.yMin(), q.xMax(), q.yMax())
                if lay.getName() in NDR_LAYERS:
                    area = lay.getArea() if (base, lay.getName()) == NDR_LONG_METAL else 0     # dbu^2
                    b = wide_via_box(b, lay.getWidth(), area, lay.getDirection() == 'HORIZONTAL')
                odb.dbBox.create(v, lay, *b)
        rule.addUseVia(v)


def widened_pin_box(box, layer_width):
    """a pin box (x0, y0, x1, y1) on an NDR layer made at least the rule width (NDR_WIDTH_X x layer_width) in both
    directions"""
    out, w = list(box), NDR_WIDTH_X * layer_width
    for a, b in ((0, 2), (1, 3)):
        if out[b] - out[a] < w:
            c = (out[a] + out[b]) // 2
            out[a], out[b] = c - w // 2, c - w // 2 + w
    return tuple(out)


def widen_ports(odb, net):
    n = 0
    for bt in net.getBTerms():
        for bp in list(bt.getBPins()):
            boxes, grow = [], False
            for bx in bp.getBoxes():
                lay = bx.getTechLayer()
                b = (bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax())
                if lay.getName() in NDR_LAYERS:
                    w = widened_pin_box(b, lay.getWidth())
                    grow |= w != b
                    b = w
                boxes.append((lay, b))
            if not grow:
                continue
            st = bp.getPlacementStatus()
            odb.dbBPin.destroy(bp)
            np_ = odb.dbBPin.create(bt)
            for lay, b in boxes:
                odb.dbBox.create(np_, lay, *b)
            np_.setPlacementStatus(st)
            n += 1
    return n


def die_clock_nets(block):
    """{name: net} of the die clock tree: every signal net with a terminal on a die clock cell (ck_*)"""
    out = {}
    for i in block.getInsts():
        if not i.getName().startswith('ck_'):
            continue
        for it in i.getITerms():
            n = it.getNet()
            if n is not None and not n.isSpecial() and n.getSigType() not in ('POWER', 'GROUND'):
                out[n.getName()] = n
    return out


def upper_metal_nets(block):
    """{name: net} of every signal net whose global-route guides use an NDR layer (reset, landing signals): the M8 / M9
    width rules hold for them as for the clock"""
    out = {}
    for n in block.getNets():
        if n.isSpecial() or n.getSigType() in ('POWER', 'GROUND'):
            continue
        if any(g.getLayer().getName() in NDR_LAYERS for g in n.getGuides()):
            out[n.getName()] = n
    return out


def apply_clock_ndr(odb, block, tech, spec='footprint'):
    """the same rule in the database (checkpoints written without ndr_tcl; a net that has a rule keeps it)"""
    nets = die_clock_nets(block)
    st = dict(rule=NDR_NAME if spec != 'none' else None, clock_nets=len(nets), upper_signal_nets=0, assigned=0,
              replaced_old=0, kept_own_rule=0, ports_widened=0)
    if spec == 'none':
        return st
    for k, n in upper_metal_nets(block).items():
        if k not in nets:
            nets[k] = n
            st['upper_signal_nets'] += 1
    if not nets:
        return st
    rule = block.findNonDefaultRule(NDR_NAME)
    for n in nets.values():
        own = n.getNonDefaultRule()
        if own is not None:
            if own.getName() not in NDR_OLD:
                st['kept_own_rule'] += 1
                continue
            st['replaced_old'] += 1
        if rule is None:
            rule = odb.dbTechNonDefaultRule.create(block, NDR_NAME)
            for lay in tech.getLayers():
                if lay.getType() != 'ROUTING':
                    continue
                lr = odb.dbTechLayerRule.create(rule, lay)
                if lay.getName() in NDR_LAYERS:
                    sp = spec if spec == 'footprint' else float(spec) * block.getDbUnitsPerMicron()
                    w, sp = ndr_rule(lay.getWidth(), lay.getPitch(), sp)
                    lr.setWidth(int(w))
                    lr.setSpacing(int(round(sp)))
                else:
                    lr.setWidth(lay.getWidth())
            add_wide_vias(odb, tech, rule)
        n.setNonDefaultRule(rule)
        st['assigned'] += 1
        st['ports_widened'] += widen_ports(odb, n)
    return st


def terminal_clearance(width, space, min_width, min_space, pitch):
    """a window terminal of a net under a rule: (extra clearance to blockers beyond the default one, number of tracks
    on each side no other terminal may use)"""
    extra = (width - min_width) // 2 + max(space - min_space, 0)
    need = width // 2 + space + min_width // 2                    # centre distance to a default wire
    return extra, max(-(-need // pitch) - 1, 0)


# ------------------------------------------------------------------------------------------ clock-to-signal spacing
def box_gap(a, b):
    """edge-to-edge distance of two boxes (x0, y0, x1, y1); 0 when they touch or overlap"""
    dx = max(a[0] - b[2], b[0] - a[2], 0)
    dy = max(a[1] - b[3], b[1] - a[3], 0)
    return (dx * dx + dy * dy) ** 0.5


class Spacing:
    """minimum spacing of other nets' shapes to the die clock's shapes, per layer.  Feed every clock shape with add(),
    then every other shape with probe(); shapes are (x0, y0, x1, y1) in database units."""

    def __init__(self, need, search, cell):
        self.need, self.search, self.cell = need, search, cell      # need = {layer: required spacing}
        self.grid, self.min, self.viol, self.near, self.ex = {}, {}, {}, {}, []

    def _keys(self, layer, b, grow=0):
        c = self.cell
        for i in range(int((b[0] - grow) // c), int((b[2] + grow) // c) + 1):
            for j in range(int((b[1] - grow) // c), int((b[3] + grow) // c) + 1):
                yield layer, i, j

    def add(self, layer, box, net):
        for k in self._keys(layer, box):
            self.grid.setdefault(k, []).append((box, net))

    def probe(self, layer, box, net):
        """one other shape: its gap to the nearest clock shape (counted once per shape when below the rule)"""
        best = None
        for k in self._keys(layer, box, self.search):
            for cb, cn in self.grid.get(k, ()):
                g = box_gap(box, cb)
                if g < self.search and (best is None or g < best[0]):
                    best = (g, cb, cn)
        if best is None:
            return
        g = best[0]
        self.near[layer] = self.near.get(layer, 0) + 1
        if layer not in self.min or g < self.min[layer][0]:
            self.min[layer] = (g, net, best[2], box)
        if g < self.need[layer] - 0.5:
            self.viol[layer] = self.viol.get(layer, 0) + 1
            if len(self.ex) < 20:
                self.ex.append(dict(layer=layer, gap=g, net=net, clock_net=best[2], box=list(box), clock_box=list(best[1])))


WOP_MASK, WOP_OPERAND, WOP_RECT = 31, 11, 14          # odb dbWireCodec opcodes (checked on 26Q3-1510)


def patch_rects(codes):
    """the RECT patches of a wire in order, from its (opcode, data) list: RECT dx1, then operands dy1, dx2, dy2
    (dbWireDecoder.getRect has C++ out parameters, unusable from python)"""
    out = []
    for i, (op, v) in enumerate(codes):
        if op & WOP_MASK == WOP_RECT:
            tail = codes[i + 1:i + 4]
            if len(tail) != 3 or any(o & WOP_MASK != WOP_OPERAND for o, _ in tail):
                raise SystemExit('DRD_FAIL: unexpected RECT encoding in a dbWire')
            out.append((v, *(d for _, d in tail)))
    return out


def wire_shapes(odb, net, layers):
    """(layer, (x0, y0, x1, y1), kind, ruled) of a net's routed dbWire on `layers` (dbWireShapeItr has no python
    binding): segments (width: the net's rule where the path carries RULE, else the layer default), via metal, patches"""
    wire = net.getWire()
    if wire is None:
        return
    D = odb.dbWireDecoder
    ndr = net.getNonDefaultRule()
    patches = None
    d = D()
    d.begin(wire)
    lay, prev, ruled = None, None, False
    while True:
        op = d.next()
        if op == D.END_DECODE:
            return
        if op in (D.PATH, D.JUNCTION, D.SHORT, D.VWIRE):
            lay, prev, ruled = d.getLayer(), None, False
        elif op == D.RULE:
            ruled = True
        elif op in (D.POINT, D.POINT_EXT):
            if op == D.POINT:
                x, y = d.getPoint()[:2]
                ext = None
            else:
                x, y, ext = d.getPoint_ext()[:3]
            if prev is not None and (x, y) != prev[:2] and lay.getName() in layers:
                lr = ndr.getLayerRule(lay) if ruled and ndr is not None else None
                w = lr.getWidth() if lr is not None else lay.getWidth()
                h = w // 2
                e0 = h if prev[2] is None else prev[2]
                e1 = h if ext is None else ext
                if y == prev[1]:
                    (a, ea), (b, eb) = sorted(((prev[0], e0), (x, e1)))
                    box = (a - ea, y - h, b + eb, y + h)
                else:
                    (a, ea), (b, eb) = sorted(((prev[1], e0), (y, e1)))
                    box = (x - h, a - ea, x + h, b + eb)
                yield lay.getName(), box, 'wire', lr is not None
            prev = (x, y, ext)
        elif op in (D.VIA, D.TECH_VIA):
            v = d.getTechVia() if op == D.TECH_VIA else d.getVia()
            if prev is not None:
                for q in v.getBoxes():
                    ln = q.getTechLayer().getName()
                    if ln in layers:
                        yield ln, (prev[0] + q.xMin(), prev[1] + q.yMin(), prev[0] + q.xMax(), prev[1] + q.yMax()), \
                            'via', ruled
            lo, hi = v.getBottomLayer(), v.getTopLayer()
            lay = hi if lay.getName() == lo.getName() else lo
        elif op == D.RECT:
            if patches is None:
                patches = iter(patch_rects([(wire.getOpcode(i), wire.getData(i)) for i in range(wire.length())]))
            dx0, dy0, dx1, dy1 = next(patches)
            if prev is not None and lay.getName() in layers:
                yield lay.getName(), (prev[0] + dx0, prev[1] + dy0, prev[0] + dx1, prev[1] + dy1), 'patch', ruled


def fill_min_edges(odb, block, layers=('M8', 'M9')):
    """patch every routed net whose M8 / M9 metal has an edge under the deck's minimum feature length (min_edge.py):
    stacked NDR vias on different tracks leave 8-24 nm steps the router accepts.  Geometry only grows, inside the net's
    own junction.  -> counts"""
    import min_edge
    tech = block.getDataBase().getTech()
    st = dict(nets=0, patched_nets=0, patches=0, edges_left=0)
    for net in block.getNets():
        if net.isSpecial() or net.getWire() is None or net.getNonDefaultRule() is None:
            continue
        st['nets'] += 1
        rects = {}
        for ln, box, _, _ in wire_shapes(odb, net, layers):
            rects.setdefault(ln, []).append(box)
        add = {}
        for ln, rs in rects.items():
            f, left = min_edge.fills(rs)
            st['edges_left'] += len(left)
            if f:
                add[ln] = f
        if not add:
            continue
        enc = odb.dbWireEncoder()
        enc.append(net.getWire())
        for ln, fs in add.items():
            lay = tech.findLayer(ln)
            for x0, y0, x1, y1 in fs:
                enc.newPath(lay, 'ROUTED')
                enc.addPoint(x0, y0)
                enc.addRect(0, 0, x1 - x0, y1 - y0)
                st['patches'] += 1
        enc.end()
        st['patched_nets'] += 1
    return st


def clock_ndr_measure():
    """routed odb -> clock_ndr.json (DRD_CLK=routed.odb DRD_CLK_OUT=clock_ndr.json [DRD_CLK_NDR=footprint|<um>|none]):
    the rule the clock nets carry, their wire widths on M8/M9, the M8/M9 spacing from every other net's wire / via metal
    to the clock's (required = the net rule's spacing), the same to the PG straps, and how much of the routed clock lies
    inside its own global-route guides"""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ['DRD_CLK'])
    block = db.getChip().getBlock()
    tech = db.getTech()
    dbu = block.getDbUnitsPerMicron()
    spec = os.environ.get('DRD_CLK_NDR') or 'footprint'
    nets = die_clock_nets(block)
    um = lambda v: round(v / dbu, 4)  # noqa: E731
    rules = {}
    for n in nets.values():
        r = n.getNonDefaultRule()
        k = r.getName() if r is not None else None
        rules[k] = rules.get(k, 0) + 1
    need, rule_out = {}, {}
    for ln in NDR_LAYERS:
        lay = tech.findLayer(ln)
        w, sp = ndr_rule(lay.getWidth(), lay.getPitch(),
                         'footprint' if spec in ('footprint', 'none') else float(spec) * dbu)
        req = []
        for name in rules:
            r = block.findNonDefaultRule(name) if name else None
            lr = r.getLayerRule(lay) if r is not None else None
            if lr is not None:
                req.append((lr.getSpacing(), lr.getWidth()))
        if req:
            sp, w = min(req)
        need[ln] = sp
        rule_out[ln] = dict(width_um=um(w), spacing_um=um(sp))
    S = Spacing(need, search=int(1.0 * dbu), cell=int(2.0 * dbu))
    length = {ln: dict(rule_width_um=0.0, default_width_um=0.0) for ln in NDR_LAYERS}
    inside = {ln: [0, 0] for ln in NDR_LAYERS}
    routed = 0
    for name, n in nets.items():
        routed += n.getWire() is not None
        guides = {}
        for g in n.getGuides():
            b = g.getBox()
            guides.setdefault(g.getLayer().getName(), []).append((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
        for ln, box, kind, ruled in wire_shapes(odb, n, NDR_LAYERS):
            S.add(ln, box, name)
            if kind == 'wire':
                ll = max(box[2] - box[0], box[3] - box[1])
                length[ln]['rule_width_um' if ruled else 'default_width_um'] += ll / dbu
                cx, cy = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
                inside[ln][1] += ll
                if any(q[0] <= cx <= q[2] and q[1] <= cy <= q[3] for q in guides.get(ln, ())):
                    inside[ln][0] += ll
    pg = Spacing(need, S.search, S.cell)
    pg.grid = S.grid
    for n in block.getNets():
        if n.getName() in nets:
            continue
        if n.getSigType() in ('POWER', 'GROUND'):
            for sw in n.getSWires():
                for b in sw.getWires():
                    if not b.isVia() and b.getTechLayer().getName() in need:
                        pg.probe(b.getTechLayer().getName(), (b.xMin(), b.yMin(), b.xMax(), b.yMax()), n.getName())
            continue
        for ln, box, _, _ in wire_shapes(odb, n, NDR_LAYERS):
            S.probe(ln, box, n.getName())
    none = f'>={um(S.search)}'
    out = dict(rule=dict(spec=spec, nets_by_rule={str(k): v for k, v in rules.items()}, layers=rule_out),
               nets=len(nets), nets_routed=routed,
               clock_wire_um={ln: {k: round(v, 1) for k, v in d.items()} for ln, d in length.items()},
               min_spacing_um={ln: um(S.min[ln][0]) if ln in S.min else none for ln in NDR_LAYERS},
               violations={ln: S.viol.get(ln, 0) for ln in NDR_LAYERS},
               signal_shapes_within_1um={ln: S.near.get(ln, 0) for ln in NDR_LAYERS},
               min_pair={ln: dict(net=v[1], clock_net=v[2], box_um=[um(c) for c in v[3]]) for ln, v in S.min.items()},
               examples=[dict(e, gap=um(e['gap']), box=[um(c) for c in e['box']],
                              clock_box=[um(c) for c in e['clock_box']]) for e in S.ex],
               pg_min_spacing_um={ln: um(pg.min[ln][0]) if ln in pg.min else none for ln in NDR_LAYERS},
               guide_coverage={ln: round(i / t, 4) if t else None for ln, (i, t) in inside.items()})
    Path(os.environ['DRD_CLK_OUT']).write_text(json.dumps(out, indent=1))
    print('DRD_CLK_DONE', json.dumps({k: out[k] for k in ('nets', 'min_spacing_um', 'violations', 'guide_coverage')}))


def touching_groups(shapes):
    """net groups joined by abutment: shapes = [(layer, x0, y0, x1, y1, net, direction)]; two shapes of different nets
    on one layer that overlap or share an edge are one wire on silicon.  Returns (groups of >= 2 nets, stats)."""
    par, st = {}, dict(touching_pairs=0, driver_pairs=0)

    def find(a):
        while par.get(a, a) != a:
            par[a] = par.get(par[a], par[a])
            a = par[a]
        return a
    H = 512                                  # spatial hash cell, database units (pins are far smaller)
    cells = {}
    for layer, x0, y0, x1, y1, n, d in shapes:
        keys = [(layer, i, j) for i in range(x0 // H, x1 // H + 1) for j in range(y0 // H, y1 // H + 1)]
        seen = set()
        for k in keys:
            for q in cells.get(k, ()):
                b0, c0, b1, c1, m, e = q
                if m != n and q not in seen and b0 <= x1 and x0 <= b1 and c0 <= y1 and y0 <= c1:
                    seen.add(q)
                    st['touching_pairs'] += 1
                    st['driver_pairs'] += d == 'OUTPUT' and e == 'OUTPUT'
                    a, b = find(n), find(m)
                    if a != b:
                        par[max(a, b)] = min(a, b)
        for k in keys:
            cells.setdefault(k, []).append((x0, y0, x1, y1, n, d))
    groups = {}
    for n in list(par):
        groups.setdefault(find(n), set()).add(n)
    return [sorted(g | {r}) for r, g in sorted(groups.items())], st


def check_abutted_nets(odb, block, merge=None):
    """pins of two blocks that touch on one layer are one wire on silicon, so they must be ONE net of the die route
    netlist (die_trial route form `abut`, which checks this when it writes the kit).  Touching pins on different nets
    are an ERROR here.  DRD_ABUT_MERGE=1 = only for kits of the old `ft_slots` form (every block feedthrough on its own
    net): join those nets (terminals and guides) as before; such a route is not the bound netlist."""
    if merge is None:
        merge = os.environ.get('DRD_ABUT_MERGE') == '1'
    shapes = []
    for n in block.getNets():
        if n.isSpecial() or n.getName().startswith('ck_') or n.getSigType() in ('POWER', 'GROUND'):
            continue
        for it in n.getITerms():
            i, m = it.getInst(), it.getInst().getMaster()
            b, w, h, o = i.getBBox(), m.getWidth(), m.getHeight(), str(i.getOrient())
            for mp in it.getMTerm().getMPins():
                for q in mp.getGeometry():
                    if q.getTechLayer() is None:
                        continue

                    def f(x, y):
                        return {'R0': (x, y), 'MY': (w - x, y), 'MX': (x, h - y), 'R180': (w - x, h - y),
                                'R90': (h - y, x), 'R270': (y, w - x), 'MXR90': (y, x), 'MYR90': (h - y, w - x)}[o]
                    (ax, ay), (cx, cy) = f(q.xMin(), q.yMin()), f(q.xMax(), q.yMax())
                    shapes.append((q.getTechLayer().getName(), b.xMin() + min(ax, cx), b.yMin() + min(ay, cy),
                                   b.xMin() + max(ax, cx), b.yMin() + max(ay, cy), n.getName(),
                                   str(it.getMTerm().getIoType())))
    groups, st = touching_groups(shapes)
    if groups and not merge:
        raise SystemExit(f"DRD_FAIL: touching pins on different nets: {st['touching_pairs']} pin pairs in {len(groups)} "
                         f"net groups ({st['driver_pairs']} output-output), e.g. {[g[:4] for g in groups[:5]]}: rebuild "
                         "the die kit with the `abut` route netlist (die_trial route-netlist); DRD_ABUT_MERGE=1 only "
                         "for a diagnostic route of an old ft_slots kit")
    gone = 0
    for names in groups:
        root = block.findNet(names[0])
        for nm in names[1:]:
            n = block.findNet(nm)
            for it in list(n.getITerms()):
                it.connect(root)
            for bt in list(n.getBTerms()):
                bt.connect(root)
            for g in list(n.getGuides()):
                odb.dbGuide_create(root, g.getLayer(), g.getViaLayer(), g.getBox(), g.isCongested())
                odb.dbGuide_destroy(g)
            odb.dbNet_destroy(n)
            gone += 1
    st.update(merged_groups=len(groups), nets_removed=gone, largest_group=max((len(g) for g in groups), default=0))
    return st


def centered_gcell_axis(lo, hi, pitch):
    """An algorithm grid whose two cropped edge cells share the remainder."""
    span = hi - lo
    if not 0 < span or pitch <= 0:
        raise ValueError("router grid needs a positive span and pitch")
    if span <= pitch:
        return dict(origin=lo, count=1, first=span, last=span)
    first = (pitch + span % pitch) // 2
    origin = lo + first - pitch
    # A grid line exactly on the right boundary is not an extra empty cell.
    count = (hi - origin + pitch - 1) // pitch
    last = hi - (origin + (count - 1) * pitch)
    return dict(origin=origin, count=count, first=first, last=last)


def set_gcell_grid(odb, block, g, *, thick_tracks=None):
    """Replace the GRT algorithm grid. The physical routing tracks are read only."""
    die = block.getDieArea()
    grid = block.getGCellGrid()
    if grid is None:
        grid = odb.dbGCellGrid_create(block)
    grid.resetGrid()                      # clears the patterns and the GRT congestion maps
    receipt = None
    if thick_tracks is not None:
        g = max(g, 3 * max(thick_tracks[0][0], thick_tracks[1][0]))
        receipt = dict(pitch=g)
    for i, (lo, hi, add) in enumerate(((die.xMin(), die.xMax(), grid.addGridPatternX),
                                       (die.yMin(), die.yMax(), grid.addGridPatternY))):
        if receipt is None:
            origin = (lo // g) * g
            add(origin, (hi - origin) // g + 1, g)
            continue
        phase = centered_gcell_axis(lo, hi, g)
        tracks = thick_tracks[i][1]
        if not (any(lo < t < lo + phase["first"] for t in tracks)
                and any(hi - phase["last"] < t < hi for t in tracks)):
            raise ValueError(f"cropped die region has no thick-layer track in an edge routing cell: axis {i}")
        add(phase["origin"], phase["count"], g)
        receipt["xy"[i]] = phase
    if grid.getNumGridPatternsX() != 1 or grid.getNumGridPatternsY() != 1:
        raise SystemExit('DRD_FAIL: the GRT gcell patterns survived the reset')
    return receipt


def thick_edge_tracks(block, layers):
    """On the current stack M13 is vertically tracked and M12 horizontally tracked."""
    if top_layer(layers) != "M13":
        return None
    vertical = block.findTrackGrid(layers["M13"])
    horizontal = block.findTrackGrid(layers["M12"])
    if vertical is None or horizontal is None:
        raise ValueError("current stack lacks a physical M12 or M13 track grid")
    return ((vertical.getGridPatternX(0)[2], vertical.getGridX()),
            (horizontal.getGridPatternY(0)[2], horizontal.getGridY()))


def prep():
    """full die: checkpoint -> pin tracks + router-gcell guides (DRD_PREP=in.odb DRD_OUT=out.odb)"""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ['DRD_PREP'])
    block = db.getChip().getBlock()
    dbu = block.getDbUnitsPerMicron()
    restore_pin_tracks(odb, block, db.getTech(), dbu)
    g = int(round(DRT_GCELL * dbu))
    print('DRD_PREP abutted nets', json.dumps(check_abutted_nets(odb, block)), flush=True)
    set_gcell_grid(odb, block, g)
    print('DRD_PREP clock reservation obstructions removed', drop_clock_reservations(odb, block), flush=True)
    tech = db.getTech()
    print('DRD_PREP clock rule', json.dumps(apply_clock_ndr(odb, block, tech, stack_ndr(
        tech, os.environ.get('DRD_CLK_NDR') or 'footprint'))), flush=True)
    m2, m3 = tech.findLayer('M2'), tech.findLayer('M3')
    n0 = n1 = nets = 0
    for net in block.getNets():
        old = list(net.getGuides())
        if not old:
            continue
        nets += 1
        new = []
        for q in old:
            r, lay, via = q.getBox(), q.getLayer(), q.getViaLayer()
            # GRT writes M1 pin-access guides, below DRT's bottom routing layer (DRT-0155).  M3 has M1's direction, so
            # its strips cross the M2 strips of the same gcell and the guide graph stays connected (lifted to M2 the
            # parallel strips fell apart: DRT-0218)
            if lay.getRoutingLevel() < m2.getRoutingLevel():
                lay = m3
            if via.getRoutingLevel() < m2.getRoutingLevel():
                via = m2
            hz = lay.getDirection() == 'HORIZONTAL'
            new += [(lay, via, s, q.isCongested()) for s in
                    guide_strips((r.xMin(), r.yMin(), r.xMax(), r.yMax()), hz, g)]
        for q in old:
            odb.dbGuide_destroy(q)
        for lay, via, s, c in new:
            odb.dbGuide_create(net, lay, via, odb.Rect(*s), c)
        n0 += len(old)
        n1 += len(new)
    odb.write_db(db, os.environ['DRD_OUT'])
    print(f'DRD_PREP_DONE gcell_um={DRT_GCELL} nets={nets} guides={n0}->{n1}', flush=True)


# ------------------------------------------------------------------------------------------------------ container
def load_checkpoint(odb, path, ndr='footprint'):
    """the die GRT checkpoint with the route preparation of a cut: platform pin tracks, clock rule for reservations,
    abutted netlist checked"""
    db = odb.dbDatabase.create()          # Design.readDb segfaults on multi-GB GRT checkpoints (OpenROAD 26Q3-1510)
    odb.read_db(db, path)
    block = db.getChip().getBlock()
    tech = db.getTech()
    restore_pin_tracks(odb, block, tech, block.getDbUnitsPerMicron())
    print('DRD clock reservation obstructions removed', drop_clock_reservations(odb, block), flush=True)
    print('DRD clock rule', json.dumps(apply_clock_ndr(odb, block, tech, stack_ndr(tech, ndr))), flush=True)
    print('DRD abutted nets', json.dumps(check_abutted_nets(odb, block)), flush=True)
    return db


def terminal_rule(layers, net, ln):
    """(width, extra clearance to a blocker, neighbour tracks to keep free) of a boundary terminal of `net` on ln"""
    lay = layers[ln]
    r = net.getNonDefaultRule()
    lr = r.getLayerRule(lay) if r is not None else None
    if lr is None or lr.getWidth() <= lay.getWidth() and lr.getSpacing() <= lay.getSpacing():
        return lay.getWidth(), 0, 0
    extra, guard = terminal_clearance(lr.getWidth(), lr.getSpacing(), lay.getWidth(), lay.getSpacing(), lay.getPitch())
    return lr.getWidth(), extra, guard


def terminal_box(edge, win, t, w, length):
    """the rectangle of a boundary terminal: `length` into the window from its edge, w wide round track t"""
    x0, y0, x1, y1 = win
    return {'W': (x0, t - w // 2, x0 + length, t + w // 2), 'E': (x1 - length, t - w // 2, x1, t + w // 2),
            'N': (t - w // 2, y1 - length, t + w // 2, y1), 'S': (t - w // 2, y0, t + w // 2, y0 + length)}[edge]


def _pin_apertures(pins, margin, size=4000):
    """Index local pin access windows. Preserve all other parts of each OBS."""
    table = {}
    for layer, q in pins:
        a, b, c, d = q.xMin() - margin, q.yMin() - margin, q.xMax() + margin, q.yMax() + margin
        for ix in range(a // size, (c - 1) // size + 1):
            for iy in range(b // size, (d - 1) // size + 1):
                table.setdefault((layer, ix, iy), []).append((a, b, c, d))
    return table


def _outside_pin_access(layer, box, apertures, size=4000):
    if not apertures:
        return [box]
    x0, y0, x1, y1 = box
    hits = set()
    for ix in range(x0 // size, (x1 - 1) // size + 1):
        for iy in range(y0 // size, (y1 - 1) // size + 1):
            hits.update(apertures.get((layer, ix, iy), ()))
    fragments = [box]
    for l, b, r, t in sorted(hits):
        remaining = []
        for x, y, u, v in fragments:
            left, right = max(x, l), min(u, r)
            if left >= right or b >= v or t <= y:
                remaining.append((x, y, u, v))
                continue
            if x < l:
                remaining.append((x, y, l, v))
            if r < u:
                remaining.append((r, y, u, v))
            if y < b:
                remaining.append((left, y, right, b))
            if t < v:
                remaining.append((left, t, right, v))
        fragments = remaining
    return fragments


def cut(db=None, reg=None):
    """cut a window (DRD_REGION_JSON) out of the die GRT checkpoint.  `reg['terms']` (tiles.py) = {net: [[edge, layer,
    track]]}: the boundary terminals are the ones the die-wide seam plan assigned, so neighbouring tiles meet"""
    import bisect
    import odb
    if reg is None:
        reg = json.loads(Path(os.environ['DRD_REGION_JSON']).read_text())
    terms = reg.get('terms')
    if db is None:
        db = load_checkpoint(odb, os.environ['DRD_IN'], reg.get('clock_ndr') or 'footprint')
    block = db.getChip().getBlock()
    dbu = block.getDbUnitsPerMicron()
    um = lambda v: int(round(v * dbu))  # noqa: E731
    x0, y0, x1, y1 = (um(v) for v in reg['win'])
    die = block.getDieArea()
    x0, y0, x1, y1 = max(x0, die.xMin()), max(y0, die.yMin()), min(x1, die.xMax()), min(y1, die.yMax())
    tech = db.getTech()
    layers = {l.getName(): l for l in tech.getLayers() if l.getType() == 'ROUTING'}
    hdir = {n: l.getDirection() == 'HORIZONTAL' for n, l in layers.items()}
    lvl = {n: l.getRoutingLevel() for n, l in layers.items()}
    MIN_LVL, MAX_LVL = lvl['M4'], lvl[top_layer(layers)]

    def inside(r):
        return r.xMin() >= x0 and r.xMax() <= x1 and r.yMin() >= y0 and r.yMax() <= y1

    def overlaps(r):
        return r.xMin() < x1 and r.xMax() > x0 and r.yMin() < y1 and r.yMax() > y0

    retained_ports = set(reg.get('retain_block_ports', ()))
    port_guides = {}
    for name in sorted(retained_ports):
        port = block.findBTerm(name)
        net = port.getNet() if port is not None else None
        if net is None or net.isSpecial() or net.getSigType() in ('POWER', 'GROUND'):
            raise ValueError(f'{name}: no connected signal block port in the source checkpoint')
        boxes = [(layer.getName(), shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax())
                 for pin in port.getBPins() for shape in pin.getBoxes()
                 if (layer := shape.getTechLayer()) is not None and layer.getName() in layers]
        if not boxes or not inside(port.getBBox()):
            raise ValueError(f'{name}: the source block port has no routing shapes wholly inside the window')
        port_guides.setdefault(net.getName(), []).extend(boxes)

    def place(inst, g):
        """master-local pin box -> die coordinates (dbTransform.apply(Rect) has no python overload in 26Q3)"""
        b = inst.getBBox()
        m = inst.getMaster()
        w, h = m.getWidth(), m.getHeight()
        o = str(inst.getOrient())

        def f(x, y):
            return {'R0': (x, y), 'MY': (w - x, y), 'MX': (x, h - y), 'R180': (w - x, h - y), 'R90': (h - y, x),
                    'R270': (y, w - x), 'MXR90': (y, x), 'MYR90': (h - y, w - x)}[o]
        ax, ay = f(g.xMin(), g.yMin())
        bx, by = f(g.xMax(), g.yMax())
        return odb.Rect(b.xMin() + min(ax, bx), b.yMin() + min(ay, by), b.xMin() + max(ax, bx), b.yMin() + max(ay, by))
    insts = list(block.getInsts())
    keep, intr, drop = set(), [], []
    for i in insts:
        b = i.getBBox()
        if inside(b):
            keep.add(i.getName())
        elif overlaps(b):
            intr.append(i)
        else:
            drop.append(i)
    # an intruder (a block crossing the window edge -- e.g. a 12 mm tall KV column) keeps its in-window pins as fixed
    # terminals and its in-window body as obstructions on its OBS layers (the qwen guided cut grew the region to the
    # whole instance, which for a die-height column is the whole die height)
    stats = dict(abutted_nets=0, guided=0, projected=0, nets=0, special_skipped=0, guides_kept=0, guides_clipped=0, guides_dropped=0,
                 no_track=0, track_blocked=0, guides_floating=0, nets_bbox_guide=0, guides_lifted=0,
                 intruder_pins=0, internal_nets=0, boundary_nets=0, unroutable_single_terminal=0,
                 unroutable_boundary=0)
    nobs, ipins = 0, {}       # ipins: net name -> [(layer, rect, inst, mterm)], every in-window pin shape
    pgpins = []               # (layer, rect) supply / unconnected pins of intruders in the window
    iin = set()               # (inst, mterm) of the intruder pins that became in-window terminals
    bodies = []
    for i in insts:
        if i.getName() not in keep and i not in intr:
            continue
        m = i.getMaster()
        obsl = sorted((n for n in obs_layers(m) if n in layers), key=lvl.get)
        b = i.getBBox()
        if any(lvl[l] >= MIN_LVL for l in obsl):
            bodies.append(dict(inst=i.getName(), master=m.getName(), kept=i.getName() in keep, obs=obsl,
                               bbox_um=[b.xMin() / dbu, b.yMin() / dbu, b.xMax() / dbu, b.yMax() / dbu]))
    # intruder body: the master's own OBS boxes (exact abstract, placed + clipped), not one full-bbox box per layer.
    # A die-level obstruction has no same-instance exemption, so on a pin layer the OBS is pulled back from every face
    # that carries in-window pins to just past the deepest pin (+0.1 um): DRT gives an instance's own pins that
    # exemption, the region cut must too (2026-10-12: full-bbox OBS over 7.8k face pins = ioedge's flat 17.6k DRC).
    intr_names = [i.getName() for i in intr]
    for i in intr:
        b = i.getBBox()
        myp = []
        for it in i.getITerms():
            net = it.getNet()
            if net is None or net.getSigType() in ('POWER', 'GROUND') or net.isSpecial():
                # a supply / unconnected pin of the intruder is fixed metal too (HEAD-DECKFIX2 12-06: 32 clock wires on M7 over sp0 / sp1 /
                # shim VDD-VSS strips); never a terminal, so only an obstruction, clipped to the window
                for mp in it.getMTerm().getMPins():
                    for g in mp.getGeometry():
                        if g.getTechLayer() is None or g.getTechLayer().getName() not in layers:
                            continue
                        r = place(i, g)
                        if overlaps(r):
                            pgpins.append((g.getTechLayer().getName(), odb.Rect(max(r.xMin(), x0), max(r.yMin(), y0),
                                                                                min(r.xMax(), x1), min(r.yMax(), y1))))
                continue
            shapes = [(g, place(i, g)) for mp in it.getMTerm().getMPins() for g in mp.getGeometry()
                      if g.getTechLayer() is not None]
            if terms is not None and shapes:
                # a tile owns the whole pin when the pin's centre lies in it (tiles.plan_seams): a shape reaching over
                # the seam is clipped, so no pin is left to neither side
                cx = (min(r.xMin() for _, r in shapes) + max(r.xMax() for _, r in shapes)) // 2
                cy = (min(r.yMin() for _, r in shapes) + max(r.yMax() for _, r in shapes)) // 2
                if x0 <= cx < x1 and y0 <= cy < y1:
                    shapes = [(g, odb.Rect(max(r.xMin(), x0), max(r.yMin(), y0), min(r.xMax(), x1),
                                           min(r.yMax(), y1))) for g, r in shapes if overlaps(r)]
                else:
                    shapes = []
            for g, r in shapes:
                    if inside(r):
                        myp.append((g.getTechLayer().getName(), r))
                        ipins.setdefault(net.getName(), []).append(
                            (g.getTechLayer().getName(), r, i.getName(), it.getMTerm().getName()))
                        iin.add((i.getName(), it.getMTerm().getName()))
        pull = {}
        mg = int(0.1 * dbu)
        for ln, r in myp:
            d = pull.setdefault(ln, [b.xMin(), b.yMin(), b.xMax(), b.yMax()])
            dx0, dy0, dx1, dy1 = r.xMin() - b.xMin(), r.yMin() - b.yMin(), b.xMax() - r.xMax(), b.yMax() - r.yMax()
            k = min((dx0, 0), (dy0, 1), (dx1, 2), (dy1, 3))[1]      # the face this pin sits on
            if k == 0: d[0] = max(d[0], r.xMax() + mg)
            if k == 1: d[1] = max(d[1], r.yMax() + mg)
            if k == 2: d[2] = min(d[2], r.xMin() - mg)
            if k == 3: d[3] = min(d[3], r.yMin() - mg)
        # An interior clock or reset pin must not open an entire macro face to die routes.
        local = ("M4", "M5", "M6", "M7") if reg.get("local_pin_obs") else ()
        local_pins = [(ln, r) for ln, r in myp if ln in local]
        for ln in local:
            pull.pop(ln, None)
        apertures = _pin_apertures(local_pins, round(0.096 * dbu)) if local_pins else {}
        cached = OBS_ARRAYS.get((i.getMaster().getLib().getId(), i.getMaster().getId(), str(i.getOrient())))
        if cached is not None:         # arrays read once before the cut forked: select the window, no per-box loop
            for ln, arrays in cached[0].items():
                lx0, ly0, lx1, ly1 = pull.get(ln, [b.xMin(), b.yMin(), b.xMax(), b.yMax()])
                boxes = clipped_boxes(arrays, (b.xMin(), b.yMin()),
                                      (max(x0, lx0), max(y0, ly0), min(x1, lx1), min(y1, ly1)))
                if apertures and ln in local:
                    boxes = (piece for box in boxes for piece in _outside_pin_access(ln, box, apertures))
                for piece in boxes:
                    odb.dbObstruction_create(block, layers[ln], *piece)
                    nobs += 1
        for ob in (() if cached is not None else i.getMaster().getObstructions()):
            L = ob.getTechLayer()
            if L is None or L.getType() != 'ROUTING' or L.getName() not in layers:
                continue
            ln = L.getName()
            r = place(i, ob)
            lx0, ly0, lx1, ly1 = pull.get(ln, [b.xMin(), b.yMin(), b.xMax(), b.yMax()])
            ox0, oy0 = max(r.xMin(), x0, lx0), max(r.yMin(), y0, ly0)
            ox1, oy1 = min(r.xMax(), x1, lx1), min(r.yMax(), y1, ly1)
            if ox1 > ox0 and oy1 > oy0:
                for piece in _outside_pin_access(ln, (ox0, oy0, ox1, oy1), apertures):
                    odb.dbObstruction_create(block, layers[ln], *piece)
                    nobs += 1
    print(f'DRD window dbu=[{x0} {y0} {x1} {y1}] keep={len(keep)} intruders={len(intr)} drop={len(drop)} obs={nobs}'
          f' intruder_pin_nets={len(ipins)}', flush=True)
    grids = {}
    for n in die_layer_names(layers):
        tg = block.findTrackGrid(layers[n])
        grids[n] = sorted(tg.getGridY() if hdir[n] else tg.getGridX())
    used = {}
    ACC = um(1.0)
    strips = {'W': (x0, y0, x0 + ACC, y1), 'E': (x1 - ACC, y0, x1, y1), 'S': (x0, y0, x1, y0 + ACC),
              'N': (x0, y1 - ACC, x1, y1)}
    blk = {}

    def add_blocker(ln, bx0, by0, bx1, by1):
        if ln not in grids:
            return
        for edge, (sx0, sy0, sx1, sy1) in strips.items():
            if hdir[ln] != (edge in ('W', 'E')) or bx0 >= sx1 or bx1 <= sx0 or by0 >= sy1 or by1 <= sy0:
                continue
            blk.setdefault((edge, ln), []).append((by0, by1) if edge in ('W', 'E') else (bx0, bx1))
    for i in insts:
        if i.getName() not in keep:
            continue
        m = i.getMaster()
        lays = set(obs_layers(m))
        for mt in m.getMTerms():
            for mp in mt.getMPins():
                lays |= {g.getTechLayer().getName() for g in mp.getGeometry() if g.getTechLayer() is not None}
        b = i.getBBox()
        for ln in lays:
            add_blocker(ln, b.xMin(), b.yMin(), b.xMax(), b.yMax())
    for ob in block.getObstructions():
        b = ob.getBBox()
        add_blocker(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax())
    for _, prs in ipins.items():
        for ln, r, _i, _m in prs:
            add_blocker(ln, r.xMin(), r.yMin(), r.xMax(), r.yMax())
    pdn = []
    if not SPECIAL_INDEX:
        build_special_index(block)
    for name, wires in SPECIAL_INDEX.items():
        if block.findNet(name).getSigType() not in ('POWER', 'GROUND'):
            continue
        for _type, box, ref, _kind, objs, _names in wires:
            a, _inside, over = window_select(box, (x0, y0, x1, y1))
            for i in over.nonzero()[0].tolist():
                via, obj = objs[ref[i]]
                if via:
                    continue
                bx0, by0, bx1, by1 = a[i, :4].tolist()
                add_blocker(obj.getName(), bx0, by0, bx1, by1)
                pdn.append((obj.getName(), bx0, by0, bx1, by1))
    blk_iv = {}
    for key, iv in blk.items():
        lay = layers[key[1]]
        g = lay.getWidth() // 2 + max(lay.getSpacing(), 0)
        merged = []
        for a_, b_ in sorted((a_ - g, b_ + g) for a_, b_ in iv):
            if merged and a_ <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], b_)
            else:
                merged.append([a_, b_])
        blk_iv[key] = ([a_ for a_, _ in merged], [b_ for _, b_ in merged])

    def blocked(edge, ln, t, extra=0):
        iv = blk_iv.get((edge, ln))
        if not iv:
            return False
        k = bisect.bisect_right(iv[0], t + extra) - 1
        return k >= 0 and t - extra <= iv[1][k]

    def net_rule(net, ln):
        return terminal_rule(layers, net, ln)

    def free_track(edge, ln, coord, lo, hi, extra=0, guard=0):
        g = grids[ln]
        s = used.setdefault((edge, ln), set())
        k = bisect.bisect_left(g, coord)
        for d in range(0, len(g)):
            hit = False
            for j in (k - d, k + d):
                if 0 <= j < len(g):
                    hit = True
                    if lo <= g[j] <= hi and not any(q in s for q in range(j - guard, j + guard + 1)):
                        if blocked(edge, ln, g[j], extra):
                            stats['track_blocked'] += 1
                            continue
                        s.update(range(j - guard, j + guard + 1))
                        return g[j]
            if not hit:
                break
        return None

    def make_pin(net, edge, ln, t, k):
        lay = layers[ln]
        w = net_rule(net, ln)[0]
        ln_len = max(4 * w, um(0.2))
        bt = odb.dbBTerm.create(net, f'{net.getName()}__drd{k}')
        bt.setIoType('INOUT')
        bp = odb.dbBPin.create(bt)
        r = terminal_box(edge, (x0, y0, x1, y1), t, w, ln_len)
        odb.dbBox.create(bp, lay, *r)
        bp.setPlacementStatus('FIRM')
        return (ln, *r)

    def low_same_dir(ln):
        return 'M4' if hdir[ln] == hdir['M4'] else 'M5'
    TOUCH = um(2.0)

    def connected_guides(net, boxes, pins):
        its = [it.getBBox() for it in net.getITerms() if it.getInst().getName() in keep]
        its = [('', r.xMin(), r.yMin(), r.xMax(), r.yMax()) for r in its]
        its += [('', r.xMin(), r.yMin(), r.xMax(), r.yMax()) for _, r, _i, _m in ipins.get(net.getName(), [])]

        def term_fallback():
            # DRD-SEAM-NOGUIDE (2026-12, T3-SEAM): a net can hold >=2 real terminals in this tile (a seam BTerm
            # the die-level seam plan made, plus its own in-window BTerm/ITerm) with no LIVE die-level GRT guide
            # reaching either of them here: the tile's only guide fragment(s) may be a stray clip from the net's
            # trunk on the far side of a neighbouring tile (touches neither real terminal, so the pruning below
            # discards it -- the actual ck_n15627/t7_1 case: one M-layer sliver clipped in, live on nothing), or
            # the net may carry no guide here at all (a short clock-leaf hop CTS routinely leaves unguided).
            # Either way the caller gets empty / a useless one-sided fragment, so no route.guide line reaches
            # the router: the net is silently left unrouted (an open net at merge, no DRC/DRT error; T3 die-tile
            # merge exercise: 28 open ck_* nets of 9,949 checked).  Build the same whole-tile bbox guide the
            # live-guide path below makes, straight from every real terminal box instead of the pruned guides.
            term_boxes = list(pins) + list(its) + [
                ('', bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax())
                for bt in net.getBTerms() for bp in bt.getBPins() for bx in bp.getBoxes()]
            if len(term_boxes) < 2:
                return None
            stats['nets_bbox_guide'] += 1
            allr = [p[1:] for p in term_boxes]
            bx0 = max(x0, min(r[0] for r in allr) - TOUCH)
            by0 = max(y0, min(r[1] for r in allr) - TOUCH)
            bx1 = min(x1, max(r[2] for r in allr) + TOUCH)
            by1 = min(y1, max(r[3] for r in allr) + TOUCH)
            return [(ln, bx0, by0, bx1, by1) for ln in sorted(layers, key=lambda v: lvl[v])
                    if MIN_LVL <= lvl[ln] <= MAX_LVL]
        if not boxes:
            return term_fallback() or boxes
        n = len(boxes)
        par = list(range(n))

        def find(a_):
            while par[a_] != a_:
                par[a_] = par[par[a_]]
                a_ = par[a_]
            return a_

        def touch(p, q, g=0):
            return p[1] <= q[3] + g and q[1] <= p[3] + g and p[2] <= q[4] + g and q[2] <= p[4] + g
        for a_ in range(n):
            for b_ in range(a_ + 1, n):
                p, q = boxes[a_], boxes[b_]
                if abs(lvl.get(p[0], 0) - lvl.get(q[0], 0)) <= 1 and touch(p, q):
                    par[find(a_)] = find(b_)
        live = set()
        for a_ in range(n):
            if any(pn[0] == boxes[a_][0] and touch(pn, boxes[a_]) for pn in pins) or \
                    any(touch(it, boxes[a_], TOUCH) for it in its):
                live.add(find(a_))
        stats['guides_floating'] += sum(1 for a_ in range(n) if find(a_) not in live)
        boxes = [boxes[a_] for a_ in range(n) if find(a_) in live]
        if len(live) <= 1:
            # DRD-SEAM-NOGUIDE: every surviving guide fragment belongs to one component (or none survived) --
            # if that component does not already reach both of the net's real terminals (nterm below requires
            # >=2), the net is still open; fall back to the terminal-spanning bbox guide rather than ship a
            # fragment, guide-less pin, or nothing at all (see term_fallback for the real-world case that hit
            # this exact branch: ck_n15627/t7_1, a stray far-tile trunk clip, live on neither terminal).
            return term_fallback() or boxes
        stats['nets_bbox_guide'] += 1
        allr = [b[1:] for b in boxes] + [p[1:] for p in pins] + [i[1:] for i in its]
        bx0 = max(x0, min(r[0] for r in allr) - TOUCH)
        by0 = max(y0, min(r[1] for r in allr) - TOUCH)
        bx1 = min(x1, max(r[2] for r in allr) + TOUCH)
        by1 = min(y1, max(r[3] for r in allr) + TOUCH)
        return [(ln, bx0, by0, bx1, by1) for ln in sorted(layers, key=lambda v: lvl[v]) if MIN_LVL <= lvl[ln] <= MAX_LVL]

    gwrite, internal, keep_bt, dead = [], [], set(), set()
    abut_nets = set()
    nets_seen = set()
    region_nets = [n for n in block.getNets() if n.getSigType() not in ('POWER', 'GROUND')]
    for net in region_nets:
        nm = net.getName()
        inn = [it for it in net.getITerms() if it.getInst().getName() in keep]
        if not inn and nm not in ipins and nm not in port_guides and not (terms and nm in terms):
            continue
        if net.isSpecial():
            stats['special_skipped'] += 1
            continue
        if net.isConnectedByAbutment():     # one wire by touching pins: nothing to route, no edge terminal
            stats['abutted_nets'] += 1
            abut_nets.add(nm)
            for g in list(net.getGuides()):
                odb.dbGuide_destroy(g)
            if len(inn) < 2:
                dead.add(nm)
            continue
        nets_seen.add(nm)
        stats['nets'] += 1
        # outside endpoints: ITerms of instances not kept, except the intruder pins lying in the window (those are
        # fixed terminals), and die IO BTerms outside the window (in-window ones are kept).  Per PIN, not per instance:
        # a feedthrough net joins two pins of one station, and with one of them outside the window it is a boundary net
        # (counting by instance left it with a single terminal -> DRT-0222, 2026-11-30).
        outside = [ot for ot in net.getITerms() if ot.getInst().getName() not in keep
                   and (ot.getInst().getName(), ot.getMTerm().getName()) not in iin]
        for bt in net.getBTerms():
            bb = bt.getBBox()
            if inside(bb) and bt.getBPins():
                keep_bt.add(bt.getName())
            else:
                outside.append(bt)
        if not outside:
            internal.append(nm)
            stats['internal_nets'] += 1
        else:
            stats['boundary_nets'] += 1
        kept_boxes, pins, k = [], [], 0
        bpins = {}
        for ln, r, iname, mname in ipins.get(nm, []):
            bp = bpins.get((iname, mname))
            if bp is None:
                k += 1
                bt = odb.dbBTerm.create(net, f'{nm}__drdp{k}')
                bt.setIoType('INOUT')
                bp = bpins[(iname, mname)] = odb.dbBPin.create(bt)
                bp.setPlacementStatus('FIRM')
                stats['intruder_pins'] += 1
            odb.dbBox.create(bp, layers[ln], r.xMin(), r.yMin(), r.xMax(), r.yMax())
            pins.append((ln, r.xMin(), r.yMin(), r.xMax(), r.yMax()))
        nguided = 0
        guides = list(net.getGuides())
        for g in guides:
            r = g.getBox()
            ln = g.getLayer().getName()
            if reg.get('like_full'):
                # the full-die guide rule (prep): M1 guides move to M3, M2 / M3 pin-access guides stay
                if lvl.get(ln, 99) < lvl['M2']:
                    ln = 'M3'
                    stats['guides_lifted'] += 1
                elif lvl.get(ln, 0) > MAX_LVL:
                    ln = 'M9'
                    stats['guides_lifted'] += 1
            elif lvl.get(ln, 99) < MIN_LVL:
                ln = low_same_dir(ln)
                stats['guides_lifted'] += 1
                if ln != 'M4' and overlaps(r):
                    kept_boxes.append(('M4', max(r.xMin(), x0), max(r.yMin(), y0), min(r.xMax(), x1), min(r.yMax(), y1)))
            elif lvl.get(ln, 0) > MAX_LVL:
                ln = 'M9'
                stats['guides_lifted'] += 1
            if inside(r):
                kept_boxes.append((ln, r.xMin(), r.yMin(), r.xMax(), r.yMax()))
                stats['guides_kept'] += 1
                continue
            if not overlaps(r):
                stats['guides_dropped'] += 1
                continue
            cr = (max(r.xMin(), x0), max(r.yMin(), y0), min(r.xMax(), x1), min(r.yMax(), y1))
            kept_boxes.append((ln, *cr))
            stats['guides_clipped'] += 1
            # M2 / M3 pin-access guides across the edge are kept (a net whose only guides they are had none, and no
            # route: tiles proof 2026-12-01); edge terminals exist on M4-M9 only
            if not outside or terms is not None or ln not in grids:
                continue
            for edge, crossed in (('W', r.xMin() < x0), ('E', r.xMax() > x1), ('S', r.yMin() < y0),
                                  ('N', r.yMax() > y1)):
                if not crossed or hdir[ln] != (edge in ('W', 'E')):
                    continue
                lo, hi = (cr[1], cr[3]) if edge in ('W', 'E') else (cr[0], cr[2])
                w = layers[ln].getWidth()
                t = free_track(edge, ln, (lo + hi) // 2, lo + w, hi - w, *net_rule(net, ln)[1:])
                if t is None:
                    stats['no_track'] += 1
                    continue
                k += 1
                pins.append(make_pin(net, edge, ln, t, k))
                stats['guided'] += 1
                nguided += 1
        for edge, ln, t in (terms or {}).get(nm, ()):
            k += 1
            pins.append(make_pin(net, edge, ln, t, k))
            nguided += 1
            stats['guided'] += 1
        if outside and nguided == 0 and terms is None:
            b = outside[0].getBBox()
            if b is not None:
                px, py = (b.xMin() + b.xMax()) // 2, (b.yMin() + b.yMax()) // 2
                dx = (x0 - px) if px < x0 else (px - x1) if px > x1 else 0
                dy = (y0 - py) if py < y0 else (py - y1) if py > y1 else 0
                edge = ('W' if px < x0 else 'E') if dx >= dy else ('S' if py < y0 else 'N')
                ln = 'M8' if edge in ('W', 'E') else 'M9'
                w = layers[ln].getWidth()
                c = min(max(py, y0 + 2 * w), y1 - 2 * w) if edge in ('W', 'E') else min(max(px, x0 + 2 * w), x1 - 2 * w)
                t = free_track(edge, ln, c, (y0 if edge in ('W', 'E') else x0) + 2 * w,
                               (y1 if edge in ('W', 'E') else x1) - 2 * w, *net_rule(net, ln)[1:])
                if t is not None:
                    pins.append(make_pin(net, edge, ln, t, k + 1))
                    stats['projected'] += 1
        for g in guides:
            odb.dbGuide_destroy(g)
        nterm = len(inn) + len(bpins) + sum(1 for bt in net.getBTerms()
                                            if '__drdp' not in bt.getName() and
                                            (bt.getName() in keep_bt or '__drd' in bt.getName()))
        if nterm < 2:
            stats['unroutable_single_terminal'] += 1
            if outside:
                stats['unroutable_boundary'] += 1
            for bt in list(net.getBTerms()):
                keep_bt.discard(bt.getName())
                odb.dbBTerm.destroy(bt)
            dead.add(nm)
            continue
        kept_boxes = connected_guides(net, kept_boxes, pins + port_guides.get(nm, []))
        for ln, a_, b_, c, d in kept_boxes:
            gwrite.append((nm, ln, a_, b_, c, d))
    unroutable_ports = retained_ports - keep_bt
    if unroutable_ports:
        raise ValueError(f'selected block ports have no routable terminals: {sorted(unroutable_ports)}')
    # an intruder pin of a net that gets no routed terminal (connected by abutment, or unroutable: no BTerm is made) is still a fixed
    # metal shape of the die: without an obstruction the tile router runs a wire of another net over it (HEAD-DECKFIX2 12-06: 10
    # landing_cland_* nets on M7 over the abutted data pins of sp0/sp1/ctl, 20 real shorts in the stitched die).
    stats['abutted_pin_obs'] = 0
    stats['pg_pin_obs'] = 0
    for ln, r in pgpins:
        if lvl[ln] >= MIN_LVL and r.xMax() > r.xMin() and r.yMax() > r.yMin():
            odb.dbObstruction_create(block, layers[ln], r.xMin(), r.yMin(), r.xMax(), r.yMax())
            stats['pg_pin_obs'] += 1
    for nm in sorted(abut_nets | dead):
        for ln, r, _i, _m in ipins.get(nm, ()):
            odb.dbObstruction_create(block, layers[ln], r.xMin(), r.yMin(), r.xMax(), r.yMax())
            stats['abutted_pin_obs'] += 1
    print('DRD pins/guides', json.dumps(stats), flush=True)
    # pin-access audit (ABOVE-ONLY keepout): every kept block's signal pin on layer L must have L+1 free of the
    # die's own shapes (PDN, intruder obstructions) over the pin; the tool itself never obstructs L-1.
    pa = dict(pins=0, above_blocked_pdn=0, above_blocked_obs=0, examples=[],
              intruder_pins=0, intruder_above_blocked_pdn=0, intruder_above_blocked_obs=0,
              intruder_examples=[])
    pdn_by = {}
    for ln, a_, b_, c, d in pdn:
        pdn_by.setdefault(ln, []).append((a_, b_, c, d))
    obs_by = {}
    for ob in block.getObstructions():
        bb = ob.getBBox()
        obs_by.setdefault(bb.getTechLayer().getName(), []).append((bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()))
    up = {f'M{k}': f'M{k + 1}' for k in range(1, 9)}
    for i in insts:
        if i.getName() not in keep:
            continue
        for it in i.getITerms():
            if it.getNet() is None or it.getNet().getSigType() in ('POWER', 'GROUND') or it.getNet().isSpecial():
                continue
            for mp in it.getMTerm().getMPins():
                for g in mp.getGeometry():
                    if g.getTechLayer() is None or g.getTechLayer().getName() not in up:
                        continue
                    r = place(i, g)
                    pa['pins'] += 1
                    L1 = up[g.getTechLayer().getName()]
                    for key, src in (('above_blocked_pdn', pdn_by), ('above_blocked_obs', obs_by)):
                        if any(q[0] <= r.xMin() and q[2] >= r.xMax() and q[1] <= r.yMin() and q[3] >= r.yMax()
                               for q in src.get(L1, [])):
                            pa[key] += 1
                            if len(pa['examples']) < 10:
                                pa['examples'].append([it.getInst().getName() + '/' + it.getMTerm().getName(), L1, key])
                    break
    # Intruder pins become BTerms below, so they cannot be audited as kept
    # instance ITerms. Include their original exact geometry explicitly.
    # This changes diagnostics only: never clear actual abstract OBS here.
    for nm, shapes in ipins.items():
        for ln, r, owner, _m in shapes:
            if ln not in up:
                continue
            pa['intruder_pins'] += 1
            L1 = up[ln]
            for key, src in (('intruder_above_blocked_pdn', pdn_by),
                             ('intruder_above_blocked_obs', obs_by)):
                if any(q[0] <= r.xMin() and q[2] >= r.xMax() and
                       q[1] <= r.yMin() and q[3] >= r.yMax()
                       for q in src.get(L1, [])):
                    pa[key] += 1
                    if len(pa['intruder_examples']) < 10:
                        pa['intruder_examples'].append([owner, nm, L1, key])
    internal = [n for n in internal if n not in dead]
    for i in drop + intr:
        odb.dbInst.destroy(i)
    for nm in dead:
        n = block.findNet(nm)
        if n is not None:
            odb.dbNet.destroy(n)
    for bt in list(block.getBTerms()):
        if '__drd' not in bt.getName() and bt.getName() not in keep_bt:
            odb.dbBTerm.destroy(bt)
    ndel = 0
    for n in list(block.getNets()):
        if n.getITermCount() == 0 and n.getBTermCount() == 0 and not n.isSpecial():
            odb.dbNet.destroy(n)
            ndel += 1
    for ob in list(block.getObstructions()):
        bb = ob.getBBox()
        r = odb.Rect(bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax())
        if inside(r):
            continue
        lay = bb.getTechLayer()
        odb.dbObstruction.destroy(ob)
        if overlaps(r):
            odb.dbObstruction_create(block, lay, max(r.xMin(), x0), max(r.yMin(), y0), min(r.xMax(), x1),
                                     min(r.yMax(), y1))
    # a die power grid is millions of special boxes: the index selects the window; each wire is rewritten whole
    psb = special_clip(odb, block, (x0, y0, x1, y1))
    rows = [(r.getName(), r.getSite(), r.getOrigin(), r.getOrient(), r.getDirection(), r.getSiteCount(), r.getSpacing())
            for r in block.getRows()]
    for r in list(block.getRows()):
        odb.dbRow.destroy(r)
    for name, site, (ox, oy), orient, direc, cnt, sp in rows:
        if oy < y0 or oy + site.getHeight() > y1:
            continue
        sx = ox + -(-(x0 - ox) // sp) * sp if x0 > ox else ox
        n = (min(x1, ox + cnt * sp) - sx) // sp
        if n > 0:
            odb.dbRow.create(block, name, site, sx, oy, orient, direc, n, sp)
    for tg in list(block.getTrackGrids()):
        lay = tg.getTechLayer()
        px = [tg.getGridPatternX(k) for k in range(tg.getNumGridPatternsX())]
        py = [tg.getGridPatternY(k) for k in range(tg.getNumGridPatternsY())]
        odb.dbTrackGrid.destroy(tg)
        ng = odb.dbTrackGrid.create(block, lay)
        for pats, lo, hi, add in ((px, x0, x1, ng.addGridPatternX), (py, y0, y1, ng.addGridPatternY)):
            for o, c, s in pats:
                no = o + -(-(lo - o) // s) * s if lo > o else o
                cnt = (hi - no) // s + 1
                if cnt > 0:
                    add(no, cnt, s)
    block.setDieArea(odb.Rect(x0, y0, x1, y1))
    block.setCoreArea(odb.Rect(x0, y0, x1, y1))
    out_dir = Path(os.environ['DRD_OUT']).parent
    with open(out_dir / 'route.guide', 'w') as f:
        cur = None
        for nn, ln, a_, b_, c, d in sorted(gwrite, key=lambda t: t[0]):
            if nn != cur:
                if cur is not None:
                    f.write(')\n')
                f.write(f'{nn}\n(\n')
                cur = nn
            f.write(f'{a_} {b_} {c} {d} {ln}\n')
        if cur is not None:
            f.write(')\n')
    ng, g = 0, um(DRT_GCELL)
    for nn, ln, a_, b_, c, d in gwrite:
        n = block.findNet(nn)
        if n is None:
            continue
        for s_ in guide_strips((a_, b_, c, d), hdir[ln], g):
            odb.dbGuide_create(n, layers[ln], layers[ln], odb.Rect(*s_), False)
            ng += 1
    grid = set_gcell_grid(odb, block, g, thick_tracks=thick_edge_tracks(block, layers))
    print('DRD guides in db', ng, flush=True)
    (out_dir / 'internal_nets.txt').write_text('\n'.join(sorted(internal)) + '\n')
    out = {'win_um': reg['win'], 'region_um': [x0 / dbu, y0 / dbu, x1 / dbu, y1 / dbu], 'dbu': dbu,
           'area_mm2': (x1 - x0) * (y1 - y0) / dbu / dbu / 1e6, 'kept_instances': len(keep),
           'intruders': intr_names[:200], 'n_intruders': len(intr), 'obstructions': nobs,
           'pins_guides': stats, 'pdn_clip': psb, 'nets_removed': ndel, 'region_nets': len(nets_seen),
           'pin_access_above_only': pa, 'hard_bodies': bodies, 'kept_masters': {}}
    if grid is not None:
        out['router_gcell_dbu'] = grid
    for i in block.getInsts():
        m = i.getMaster().getName()
        out['kept_masters'][m] = out['kept_masters'].get(m, 0) + 1
    # masters no kept instance uses (S81: 403 abstract masters = ~400 MB of every tile database; none is needed to route
    # a tile).  Their LEF is still in the kit, the die checkpoint is untouched.
    pruned = 0
    if os.environ.get('DRD_KEEP_MASTERS') != '1':
        used = set(out['kept_masters'])
        for lib in block.getDataBase().getLibs():
            for m in list(lib.getMasters()):
                if m.getName() not in used:
                    try:
                        odb.dbMaster.destroy(m)
                        pruned += 1
                    except Exception as e:      # a master the database still needs stays
                        print('DRD master kept', m.getName(), e, flush=True)
    out['masters_pruned'] = pruned
    Path(os.environ['DRD_OUT'] + '.json').write_text(json.dumps(out, indent=1))
    odb.write_db(block.getDataBase(), os.environ['DRD_OUT'])
    print('DRD_CUT_DONE', json.dumps({k: v for k, v in out.items() if k not in ('hard_bodies', 'intruders')}))


# -------------------------------------------------------------------------------------------------- tcl templates
HEAD = r"""proc mem {tag} { set f [open /proc/self/status]; set s [read $f]; close $f
  regexp {VmRSS:\s+(\d+)} $s -> r; regexp {VmHWM:\s+(\d+)} $s -> h
  puts "OTMEM $tag rss_mb=[expr {$r/1024}] hwm_mb=[expr {$h/1024}] t=[clock seconds]"; flush stdout }
proc step {name body} { set t0 [clock milliseconds]
  if {[catch {uplevel 1 $body} err]} { puts "OT_STEP_FAIL $name $err"; flush stdout }
  puts "OT_TIME step=$name s=[format %.1f [expr {([clock milliseconds]-$t0)/1000.0}]]"; mem $name }
"""
NLDM = '/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM'
CELL_LIBS = ['AO_RVT_{C}_nldm_211120.lib.gz', 'INVBUF_RVT_{C}_nldm_220122.lib.gz', 'OA_RVT_{C}_nldm_211120.lib.gz',
             'SEQ_RVT_{C}_nldm_220123.lib', 'SIMPLE_RVT_{C}_nldm_211120.lib.gz']


def drt_tcl(threads, iters):
    return HEAD + f"""set_thread_count {threads}
step load {{ read_db /work/region.odb }}
read_liberty {NLDM}/asap7sc7p5t_INVBUF_RVT_SS_nldm_220122.lib.gz
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
# layer contract: die nets follow their GRT guides on M4-M9 (block OBS own M1-M7 over every body, so only M8/M9 cross a
# block); M2/M3 are open for the pin access of the standard cells of the die clock tree only
set_routing_layers -signal M2-M9 -clock M2-M9
step drt {{ detailed_route -output_drc /work/drt_drc.rpt -verbose 1 -droute_end_iter {iters} -drc_report_iter_step 1 }}
step write_odb {{ write_db /work/routed.odb }}
step write_def {{ write_def /work/routed.def }}
step wl_drt {{ report_wire_length -net * -detailed_route -file /work/wl_drt.csv }}
step rcx {{ define_process_corner -ext_model_index 0 X
  extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules }}
step write_spef {{ write_spef /work/routed.spef }}
puts OT_FLOW_DONE
"""


def sta_tcl(corner, para):
    """TT setup / FF hold on the window's internal nets: GRT side = the die GRT SPEF of record filtered to them,
    RCX side = extraction of the detailed route.  Clocks: the die clock plan's per-sink latencies (clock_lat_<c>.tcl
    of the die STA), each sink pin a clock source with that latency (the die clock tree is not in the window)."""
    c, C = corner, corner.upper()
    chk = 'max' if c in ('ss', 'tt') else 'min'
    libs = '\n'.join(f'read_liberty {NLDM}/asap7sc7p5t_{f.format(C=C)}' for f in CELL_LIBS)
    load = 'step load { read_db /work/region.odb }\nstep spef { read_spef /work/grt_internal.spef }\n' if para == 'grt' \
        else 'step load { read_db /work/routed.odb }\nstep spef { read_spef /work/routed.spef }\n'
    return HEAD + f"""step libs {{
foreach f [lsort [glob -nocomplain /work/libs/*_{c}.lib]] {{ read_liberty $f }}
{libs}
}}
{load}source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
set lat {{}}
set fh [open /work/clock_lat_{c}.tcl]
while {{[gets $fh line] >= 0}} {{
  if {{[regexp {{get_pins -quiet \\{{([^\\}}]+)\\}}.*set_clock_latency ([-0-9.]+)}} $line -> pn v]}} {{ lappend lat $pn $v }}
  if {{[regexp {{^set_clock_latency ([-0-9.]+) \\[get_pins -quiet \\{{([^\\}}]+)\\}}}} $line -> v pn]}} {{ lappend lat $pn $v }}
}}
close $fh
set sp {{}}; set hp {{}}
foreach {{pn v}} $lat {{ set p [get_pins -quiet $pn]; if {{[llength $p]}} {{
  if {{[regexp {{/hclk$|pll_hbm}} $pn]}} {{ lappend hp $p }} else {{ lappend sp $p }} }} }}
# sinks the die clock plan does not list (kept relay macros, whose clock comes from the die tree that is not in the
# window): ideal stream clock, the same on the GRT and RCX side, so the RCX-GRT delta stays a wire-only delta
set have {{}}; foreach p [concat $sp $hp] {{ dict set have [get_full_name $p] 1 }}
set ip 0
foreach p [get_pins -quiet -hierarchical {{*/ck */ck\\[0\\] */clk */CLK */clk_i}}] {{
  if {{![dict exists $have [get_full_name $p]]}} {{ lappend sp $p; incr ip }} }}
puts "OT_CLOCK_SINKS stream=[llength $sp] hclk=[llength $hp] ideal_unplanned=$ip"
if {{[llength $sp]}} {{ create_clock -name stream -period 833.333 $sp }}
if {{[llength $hp]}} {{ create_clock -name hclk -period 1024 $hp; set_clock_groups -asynchronous -group stream -group hclk }}
foreach {{pn v}} $lat {{ set p [get_pins -quiet $pn]; if {{[llength $p]}} {{ set_clock_latency -source $v $p }} }}
set_clock_uncertainty -setup 60 [all_clocks]
set_clock_uncertainty -hold 25 [all_clocks]
step sta {{
  report_checks -path_delay {chk} -group_path_count 1000000 -endpoint_path_count 1 -unique_paths_to_endpoint -format end > /work/sta_{para}_{c}_ends.rpt
  report_checks -path_delay {chk} -group_path_count 3 -fields {{slew cap input_pins nets}} -digits 1 > /work/sta_{para}_{c}_paths.rpt
  report_worst_slack -{chk}; report_tns
}}
puts OT_STA_DONE
"""


def stage(a):
    a.out.mkdir(parents=True, exist_ok=True)
    win = [float(v) for v in a.win.split(',')]
    retained_ports = getattr(a, 'retain_block_port', [])
    (a.out / 'region.json').write_text(json.dumps({'win': win, 'name': a.out.name, 'ckpt': a.ckpt,
                                                   'spef': a.spef, 'libs': a.libs, 'clock_lat': a.clock_lat,
                                                   'clock_ndr': a.clock_ndr, 'like_full': a.like_full,
                                                   'gcell_um': a.gcell,
                                                   **({'retain_block_ports': retained_ports} if retained_ports else {})}))
    (a.out / 'region_drt.py').write_text(Path(__file__).read_text())
    (a.out / 'drt.tcl').write_text(drt_tcl(a.threads, a.drt_iters))
    corners = ('tt', 'ff')
    for c in corners:
        for p in ('grt', 'rcx'):
            (a.out / f'sta_{p}_{c}.tcl').write_text(sta_tcl(c, p))
    img = '${IMAGE:-openroad/orfs:asap7lock}'
    run = lambda tag, cmd, mem, cpus: (  # noqa: E731
        f'docker run --rm --name drd_${{N}}_{tag} --cpus={cpus} --memory={mem}g -v $(pwd):/work -w /work {img} '
        f'bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; /usr/bin/time -v {cmd} > /work/{tag}.log 2>&1;'
        f' rc=\\$?; chmod -R a+rwX /work; exit \\$rc"; echo $? > {tag}.exit; S {tag} rc=$(cat {tag}.exit)')
    # --clock-lat: a dir holding clock_lat_<c>.tcl, or a path pattern with {c} (e.g. kit/latency_{c}.tcl)
    lat = ' '.join(f'cp -f {a.clock_lat.format(c=c) if "{c}" in a.clock_lat else Path(a.clock_lat) / f"clock_lat_{c}.tcl"}'
                   f' clock_lat_{c}.tcl;' for c in corners) if a.clock_lat else ''
    # --libs: a dir of *_<c>.lib, or a lib-list pattern with {c} (one path per line; '/kit/' = the list's own dir)
    if '{c}' in a.libs:
        libcp = []
        for c in corners:
            lf = Path(a.libs.format(c=c))
            for ln in lf.read_text().split():
                src = str(lf.parent / ln[5:]) if ln.startswith('/kit/') else ln
                libcp.append(f'cp -f {src} libs/{Path(src).name.replace(".lib", "")}__{c}_{c}.lib;'
                             if not src.endswith(f'_{c}.lib') else f'cp -f {src} libs/;')
        libs_sh = ' '.join(libcp)
    else:
        libs_sh = f'cp -f {a.libs}/*_tt.lib {a.libs}/*_ff.lib libs/ 2>/dev/null;' if a.libs else ''
    (a.out / 'start_region.sh').write_text(f"""#!/bin/bash
# die-region DRT: cut from the die GRT checkpoint -> DRT on the clipped die guides -> RCX -> STA GRT / RCX -> compare
set -u
cd $(dirname $(readlink -f $0))
N=$(basename $(dirname $(pwd)))_$(basename $(pwd))
S() {{ echo "$(date '+%F %T %Z') $*" >> STATUS.log; }}
S start
mkdir -p libs; {libs_sh} {lat}
ln -f {a.ckpt} ckpt_grt.odb 2>/dev/null || cp -f {a.ckpt} ckpt_grt.odb
[ -s region.odb ] || {{ {run('cut', 'openroad -python -exit /work/region_drt.py', a.mem, 8).replace('docker run', f'docker run -e DRD_GCELL_UM={a.gcell} -e DRD_ABUT_MERGE=${{DRD_ABUT_MERGE:-0}} -e DRD_IN=/work/ckpt_grt.odb -e DRD_OUT=/work/region.odb -e DRD_REGION_JSON=/work/region.json')}; }}
rm -f ckpt_grt.odb
[ -s region.odb ] || {{ S cut FAILED; exit 1; }}
CLK() {{ {run('clk', 'openroad -python -exit /work/region_drt.py', a.mem, 8).replace('docker run', f'docker run -e DRD_CLK=/work/routed.odb -e DRD_CLK_OUT=/work/clock_ndr.json -e DRD_CLK_NDR={a.clock_ndr}')}; }}
{'python3 region_drt.py spef --spef ' + a.spef + ' --nets internal_nets.txt --out grt_internal.spef; S spef rc=$?' if a.spef else ''}
[ -s routed.odb ] || {{ {run('drt', f'openroad -threads {a.threads} -no_init -exit /work/drt.tcl', a.mem, a.threads)}; }}
[ -s routed.odb ] && CLK
for t in {' '.join(f'sta_grt_{c} sta_rcx_{c}' for c in corners) if a.libs else ''}; do
  {run('$t', 'openroad -threads 8 -no_init -exit /work/$t.tcl', 120, 8).replace('{tag}', '$t')}
done
python3 region_drt.py compare --dir . > compare.log 2>&1; S compare rc=$?
S done
""")
    os.chmod(a.out / 'start_region.sh', 0o755)
    print(a.out)


# ------------------------------------------------------------------------------------------------------ full die
CKPT_AT = 'write_guides /out/route_$::env(CORNER).guide'


ROUTING_RE = re.compile(r'(?m)^(set_routing_layers -signal )(M\d-M(\d))( .*)?$')


def grt_layers(combo):
    """(signal layer range, True when the global route accounts the die clock layers) of a die GRT script.  OpenROAD's
    global route applies NO non-default-rule cost, obstruction or layer adjustment above the top SIGNAL layer, even on the
    clock layers (26Q3-1510: HEAD at -signal M4-M7 reports 0 % M8 / M9 reduction and the same demand with a 2W / 0.96-um
    rule; at M4-M9 M9 capacity falls 363 M -> 91 M and the rule is charged)"""
    m = ROUTING_RE.search(combo)
    if not m:
        return None, None
    return m.group(2), int(m.group(3)) >= int(NDR_LAYERS[-1][1:])


def ckpt_tcl(combo, ndr='footprint', signal_layers=''):
    """the die GRT script (die_trial / mk_combo*: signal + die clock) cut after write_guides, writing the checkpoint;
    the die clock rule (ndr_tcl) goes in before its first global_route"""
    if combo.count(CKPT_AT) != 1:
        raise SystemExit(f'DRD_FAIL: the die GRT script needs exactly one "{CKPT_AT}"')
    if signal_layers:
        combo, n = ROUTING_RE.subn(lambda m: m.group(1) + signal_layers + (m.group(4) or ''), combo)
        if n != 1:
            raise SystemExit('DRD_FAIL: --grt-signal-layers needs exactly one "set_routing_layers -signal" line')
    if ndr != 'none':
        m = re.search(r'(?m)^[^#\n]*(?<![\w:])global_route\b', combo)
        if not m:
            raise SystemExit('DRD_FAIL: no global_route line in the die GRT script')
        combo = combo[:m.start()] + ndr_tcl(ndr) + combo[m.start():]
    return combo.replace(CKPT_AT, CKPT_AT + '\nwrite_db /out/ckpt_grt.odb\nputs OT_CKPT\nexit 0', 1)


def full_tcl(threads, iters, rcx, top='M9'):
    t = HEAD + f"""set_thread_count {threads}
step load {{ read_db /work/ck/ckpt_drt.odb }}
# signals keep to their M4-M7 / M8 guides and the die clock to M8-M9; M2/M3 serve standard-cell pin access (via from M1)
set_routing_layers -signal M2-{top} -clock M2-{top}
step drt {{ detailed_route -output_drc /work/drt_drc.rpt -verbose 1 -droute_end_iter {iters} -drc_report_iter_step 5 }}
if {{![file exists /work/drt_drc.rpt]}} {{ puts OT_NO_ROUTE; exit 1 }}
step write_odb {{ write_db /work/routed.odb }}
step write_def {{ write_def /work/routed.def }}
step census {{
  set n 0; set open 0; set ab 0; set fh [open /work/unrouted_nets.txt w]
  foreach net [[ord::get_db_block] getNets] {{
    if {{[$net isSpecial] || [llength [$net getITerms]] + [llength [$net getBTerms]] < 2}} continue
    if {{[$net getWire] eq "NULL" && [$net isConnectedByAbutment]}} {{ incr ab; continue }}
    incr n
    if {{[$net getWire] eq "NULL"}} {{ incr open; puts $fh [$net getName] }}
  }}
  close $fh; puts "OT_NETS routable=$n without_wire=$open abutted=$ab"
}}
suppress_message GRT 241
step wl_drt {{ report_wire_length -net * -detailed_route -file /work/wl_drt.csv }}
"""
    if rcx:
        t += """step rcx { define_process_corner -ext_model_index 0 X
  extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules }
step write_spef { write_spef /work/routed.spef }
"""
    return t + 'puts OT_FLOW_DONE\n'


def opened_kit(kit):
    """True when the kit's partition abstracts are already open over the die clock cells: abstract_cutout (*.precut) or
    die_trial --bay-openings (kit.json bay_openings; cutting such a kit again would re-open the blocks' real metal)"""
    if any((kit / 'abstracts').glob('*.precut')):
        return True
    f = kit / 'kit.json'
    return f.is_file() and bool(json.loads(f.read_text()).get('bay_openings'))


def cut_kit(plan, kit, dst):
    """a copy of the kit whose partition abstracts are opened over the die clock cells (tools/die_plan/abstract_cutout)"""
    import shutil
    for d in ('abstracts', 'grt'):
        shutil.copytree(kit / d, dst / d, dirs_exist_ok=True)
    (dst / 'clock').mkdir(parents=True, exist_ok=True)
    shutil.copy2(kit / 'clock' / 'tree.json', dst / 'clock' / 'tree.json')
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'die_plan'))
    import abstract_cutout
    rep = abstract_cutout.run(plan, dst, 0.25, max_boxes=16)
    print('DRD abstract cutout', json.dumps({k: v for k, v in rep.items() if k != 'per_type'}))
    return dst


def full(a):
    """full-die detailed route of a die GRT (grt dir holding combo.tcl + combo.v) on its kit; writes run.sh (run it
    through ot-run on the host that holds both)"""
    out = a.out.resolve()
    (out / 'ck').mkdir(parents=True, exist_ok=True)
    grt, kit = a.grt.resolve(), a.kit.resolve()
    if not opened_kit(kit):
        if not a.cut_plan:
            raise SystemExit('DRD_FAIL: the kit abstracts are not opened over the die clock cells (blocks own M1-M7 over '
                             'their whole body: a clock cell under a block shorts against it): give --cut-plan PLAN, or '
                             'build the kit with die_trial --cut-abstracts-under-clock')
        kit = cut_kit(a.cut_plan, kit, out / 'kit')
    (out / 'ck' / 'combo.tcl').write_text(ckpt_tcl((grt / 'combo.tcl').read_text(), a.clock_ndr,
                                                  a.grt_signal_layers))
    (out / 'ck' / 'combo.v').write_bytes((grt / 'combo.v').read_bytes())
    combo = (grt / 'combo.tcl').read_text()
    top = 'M14' if 'stack14' in combo else 'M13' if 'stack13' in combo else 'M9'
    (out / 'drt.tcl').write_text(full_tcl(a.threads, a.drt_iters, not a.no_rcx, top))
    (out / 'region_drt.py').write_text(Path(__file__).read_text())
    (out / 'run.json').write_text(json.dumps(dict(grt=str(grt), kit=str(kit), corner=a.corner, image=a.image,
                                                  threads=a.threads, mem_gb=a.mem, drt_iters=a.drt_iters,
                                                  clock_ndr=a.clock_ndr, grt_signal_layers=a.grt_signal_layers),
                                             indent=1))
    n = re.sub(r'[^A-Za-z0-9_.-]', '_', f'{out.parent.name}_{out.name}')
    (out / 'run.sh').write_text(f"""#!/bin/bash
# full-die detailed route: die GRT checkpoint -> platform pin tracks -> DRT (signal + die clock) -> census / RCX
set -u
cd $(dirname $(readlink -f $0))
S() {{ echo "$(date '+%F %T %Z') $*" >> STATUS.log; }}
# OT_DIE_MEM_UNCAPPED=1 (owner 12-01, DIEUNCAP_1201): no per-container limit here; the ot-heavy shim applies host RAM - 48 GB.
D() {{ local m="--memory={a.mem}g --memory-swap={a.mem}g"; [ "${{OT_DIE_MEM_UNCAPPED:-0}}" = 1 ] && m=; docker run --rm --name drdfull_{n}_$1 $m --cpus=$2 "${{@:3}}"; }}
S start
if [ ! -s ck/ckpt_grt.odb ]; then
  D ck 8 -e CORNER={a.corner} -e LIBDIR={NLDM} -v {kit}:/work:ro -v $(pwd)/ck:/out {a.image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -threads 8 -exit /out/combo.tcl > /out/combo.log 2>&1; rc=\\$?; chmod -R a+rwX /out; exit \\$rc"
  S ckpt rc=$?
fi
[ -s ck/ckpt_grt.odb ] && grep -qx OT_CKPT ck/combo.log || {{ S ckpt FAILED; tail -5 ck/combo.log; exit 2; }}
if [ ! -s ck/ckpt_drt.odb ]; then
  D prep 8 -e DRD_ABUT_MERGE=${{DRD_ABUT_MERGE:-0}} -e DRD_PREP=/work/ck/ckpt_grt.odb -e DRD_OUT=/work/ck/ckpt_drt.odb -e DRD_GCELL_UM={DRT_GCELL} -e DRD_CLK_NDR={a.clock_ndr} -v $(pwd):/work -w /work {a.image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /work/region_drt.py > /work/ck/prep.log 2>&1; rc=\\$?; chmod -R a+rwX /work; exit \\$rc"
  S prep rc=$?
fi
grep -q DRD_PREP_DONE ck/prep.log || {{ S prep FAILED; tail -20 ck/prep.log; exit 2; }}
D drt {a.threads} -v $(pwd):/work -w /work {a.image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; /usr/bin/time -v openroad -no_init -threads {a.threads} -exit /work/drt.tcl > /work/drt.log 2>&1; rc=\\$?; chmod -R a+rwX /work; exit \\$rc"
rc=$?; S drt rc=$rc
if [ -s routed.odb ]; then
  D clk 8 -e DRD_CLK=/work/routed.odb -e DRD_CLK_OUT=/work/clock_ndr.json -e DRD_CLK_NDR={a.clock_ndr} -v $(pwd):/work -w /work {a.image} bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /work/region_drt.py > /work/clock_ndr.log 2>&1; rc=\\$?; chmod -R a+rwX /work; exit \\$rc"
  S clock_ndr rc=$?
fi
python3 -I region_drt.py report --dir . > report.log 2>&1; S report rc=$?
cat report.log
S done
grep -qx OT_FLOW_DONE drt.log
""")
    os.chmod(out / 'run.sh', 0o755)
    print(out / 'run.sh')


def drc_classes(p):
    drc = {}
    if p.exists():
        for m in re.finditer(r'violation type: (.*?)\n.*?on Layer (\S+)', p.read_text(), re.S):
            k = f'{m.group(1).strip()}@{m.group(2)}'
            drc[k] = drc.get(k, 0) + 1
    return dict(sorted(drc.items(), key=lambda kv: -kv[1]))


def clock_ndr_result(d, routed=True):
    """the clock_ndr field of result.json / compare.json: the measurement of the routed database, plus the nets whose
    rule the global route dropped (GRT-0273) in the checkpoint / GRT log"""
    p = d / 'clock_ndr.json'
    out = json.loads(p.read_text()) if routed and p.exists() else dict(status='not measured')
    g = d / 'ck' / 'combo.log'
    if g.exists():
        t = g.read_text(errors='replace')
        out['grt_rule'] = re.findall(r'(?m)^OT_CLOCK_NDR (.*)$', t)
        n = len(re.findall(r'GRT-0273\] Disabled NDR', t))
        out['grt_rule_disabled_nets'] = n                       # a lower bound once the message limit is reached
        out['grt_rule_disabled_truncated'] = 'GRT-0273] message limit' in t
    s = d / 'ck' / 'combo.tcl'
    if s.exists():
        out['grt_signal_layers'], out['grt_accounts_clock_layers'] = grt_layers(s.read_text(errors='replace'))
    return out


def report(a):
    """result.json of a full-die route: finished or not, DRC by class, iteration trace, unrouted nets, errors"""
    d = Path(a.dir)
    log = (d / 'drt.log').read_text(errors='replace') if (d / 'drt.log').exists() else ''
    done = bool(re.search(r'(?m)^OT_FLOW_DONE$', log))
    routed = bool(re.search(r'(?m)^OT_TIME step=write_odb', log)) and (d / 'routed.odb').exists()
    nets = re.search(r'(?m)^OT_NETS routable=(\d+) without_wire=(\d+)', log)
    cls = drc_classes(d / 'drt_drc.rpt') if routed else {}
    errs = {}
    for code in re.findall(r'\[ERROR (\w+-\d+)\]', log):
        errs[code] = errs.get(code, 0) + 1
    out = dict(flow_done=done, routed=routed, drc_total=sum(cls.values()) if routed else None, drc_classes=cls,
               drt_iterations=[int(v) for v in re.findall(r'Number of violations = (\d+)', log)],
               routable_nets=int(nets.group(1)) if nets else None,
               nets_without_wire=int(nets.group(2)) if nets else None, errors=errs,
               step_failures=re.findall(r'(?m)^OT_STEP_FAIL (.*)$', log),
               peak_rss_kb=[int(v) for v in re.findall(r'Maximum resident set size \(kbytes\): (\d+)', log)],
               wirelength_um=[int(v) for v in re.findall(r'Total wire length = (\d+) um', log)][-1:],
               clock_ndr=clock_ndr_result(d, routed))
    (d / 'result.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


# ------------------------------------------------------------------------------------------------------ host post
def spef_filter(a):
    """keep the header, the name map and the *D_NET sections of the listed nets (names unescaped)"""
    keep = set(Path(a.nets).read_text().split())
    nm, buf, keepit, kept, tot = {}, None, False, 0, 0
    with open(a.spef) as f, open(a.out, 'w') as out:
        for ln in f:
            if ln.startswith('*D_NET'):
                if buf is not None and keepit:
                    out.writelines(buf)
                    kept += 1
                tot += 1
                tok = ln.split()[1]
                keepit = nm.get(tok, tok).replace('\\', '') in keep
                buf = [ln]
            elif buf is not None:
                buf.append(ln)
            else:
                s = ln.split(None, 1)
                if len(s) == 2 and s[0].startswith('*') and s[0][1:].isdigit():
                    nm[s[0]] = s[1].strip()
                out.write(ln)
        if buf is not None and keepit:
            out.writelines(buf)
            kept += 1
    print(f'DRD spef kept {kept} / {tot} nets (internal list {len(keep)})')


def parse_def_routes(path):
    """per net: {layer: length um}, vias; from a routed DEF NETS section"""
    units, nets, cur = 1000, {}, None
    lay = None
    last = None
    in_nets = False
    with open(path) as f:
        for ln in f:
            if ln.startswith('UNITS'):
                units = int(ln.split()[3])
            if ln.startswith('NETS'):
                in_nets = True
                continue
            if not in_nets:
                continue
            if ln.startswith('END NETS'):
                break
            s = ln.strip()
            if s.startswith('- '):
                cur = s.split()[1].replace('\\', '')
                nets[cur] = {'wl': {}, 'vias': 0, 'segs': []}
                continue
            if cur is None:
                continue
            m = re.search(r'(?:ROUTED|NEW)\s+(M\d+)\s+(.*)', s)
            if not m:
                continue
            lay, rest = m.group(1), m.group(2)
            pts = re.findall(r'\(\s*(-?\d+|\*)\s+(-?\d+|\*)(?:\s+-?\d+)?\s*\)', rest)
            last = None
            seq = []
            for px, py in pts:
                x = last[0] if px == '*' else int(px)
                y = last[1] if py == '*' else int(py)
                seq.append((x, y))
                last = (x, y)
            for p, q in zip(seq, seq[1:]):
                L = (abs(p[0] - q[0]) + abs(p[1] - q[1])) / units
                nets[cur]['wl'][lay] = nets[cur]['wl'].get(lay, 0) + L
                nets[cur]['segs'].append((lay, min(p[0], q[0]) / units, min(p[1], q[1]) / units,
                                          max(p[0], q[0]) / units, max(p[1], q[1]) / units))
            tail = rest.split(')')[-1].strip()
            if tail and not tail.startswith('RECT') and re.match(r'[A-Za-z]', tail):
                nets[cur]['vias'] += 1
    return nets


def compare(a):
    import statistics as st
    d = Path(a.dir)
    cutj = json.loads((d / 'region.odb.json').read_text())
    out = {'window': cutj['win_um'], 'kept_instances': cutj['kept_instances'], 'region_nets': cutj['region_nets'],
           'pins_guides': cutj['pins_guides'], 'pin_access_above_only': {k: v for k, v in
                                                                         cutj['pin_access_above_only'].items()}}
    # DRC
    drc = {}
    if (d / 'drt_drc.rpt').exists():
        t = (d / 'drt_drc.rpt').read_text()
        for m in re.finditer(r'violation type: (.*?)\n.*?on Layer (\S+)', t, re.S):
            k = f'{m.group(1).strip()}@{m.group(2)}'
            drc[k] = drc.get(k, 0) + 1
    out['drc_total'] = sum(drc.values())
    out['drc_classes'] = dict(sorted(drc.items(), key=lambda kv: -kv[1]))
    log = (d / 'drt.log').read_text(errors='replace') if (d / 'drt.log').exists() else ''
    out['drt_iterations'] = [int(v) for v in re.findall(r'Number of violations = (\d+)', log)]
    out['clock_ndr'] = clock_ndr_result(d)
    # GRT side from the clipped guides
    units = cutj.get('dbu', 1000)
    grt = {}
    for net, boxes in parse_guides(d / 'route.guide', units):
        wl, vias = {}, 0
        for l, x0, y0, x1, y1 in boxes:
            wl[l] = wl.get(l, 0) + (x1 - x0 if HDIR.get(l, True) else y1 - y0)
        for i, p in enumerate(boxes):
            for q in boxes[i + 1:]:
                if abs(LV.get(p[0], 0) - LV.get(q[0], 0)) == 1 and p[1] <= q[3] and q[1] <= p[3] and p[2] <= q[4] \
                        and q[2] <= p[4]:
                    vias += 1
        grt[net] = {'wl': wl, 'vias': vias}
    drt = parse_def_routes(d / 'routed.def') if (d / 'routed.def').exists() else {}
    # per-net totals from OpenROAD's own reports (report_wire_length) when present
    def rwl(p):
        r = {}
        if p.exists():
            for ln in p.read_text().splitlines()[1:]:
                s = ln.split()
                if len(s) >= 3:
                    try:
                        r[s[1]] = float(s[2])
                    except ValueError:
                        pass
        return r
    g_tot, d_tot = rwl(d / 'wl_grt.csv'), rwl(d / 'wl_drt.csv')
    common = [n for n in g_tot if n in d_tot and g_tot[n] > 0]
    rel = [(d_tot[n] - g_tot[n]) / g_tot[n] for n in common if g_tot[n] >= 20]
    out['wirelength'] = {
        'nets_compared': len(common), 'grt_um': round(sum(g_tot[n] for n in common), 1),
        'drt_um': round(sum(d_tot[n] for n in common), 1),
        'ratio_total': round(sum(d_tot[n] for n in common) / max(1e-9, sum(g_tot[n] for n in common)), 4),
        'per_net_rel_median': round(st.median(rel), 4) if rel else None,
        'per_net_rel_p95_abs': round(sorted(abs(v) for v in rel)[int(0.95 * (len(rel) - 1))], 4) if rel else None,
        'per_net_rel_max': round(max(rel), 4) if rel else None,
        'note': 'nets with GRT length >= 20 um for the per-net statistics; GRT = report_wire_length -global_route on '
                'the clipped die guides'}
    lay_g, lay_d = {}, {}
    for n in grt:
        for l, v in grt[n]['wl'].items():
            lay_g[l] = lay_g.get(l, 0) + v
    for n in drt:
        for l, v in drt[n]['wl'].items():
            lay_d[l] = lay_d.get(l, 0) + v
    out['per_layer_um'] = {l: {'grt_guides': round(lay_g.get(l, 0), 1), 'drt': round(lay_d.get(l, 0), 1)}
                           for l in sorted(set(lay_g) | set(lay_d), key=lambda v: LV.get(v, 0))}
    vg = sum(grt[n]['vias'] for n in grt if n in drt)
    vd = sum(drt[n]['vias'] for n in drt if n in grt)
    out['vias'] = {'grt_layer_changes': vg, 'drt_vias': vd, 'ratio': round(vd / vg, 3) if vg else None,
                   'note': 'GRT = touching adjacent-layer guide pairs (one per layer change); DRT = via instances in '
                           'the routed DEF (each via of a stack counted)'}
    # layer contract: die-net metal on M4-M7 inside a hard-block body that owns that layer
    viol, over = [], {}
    bodies = cutj.get('hard_bodies', [])
    for n, v in drt.items():
        for l, sx0, sy0, sx1, sy1 in v['segs']:
            for b in bodies:
                bx = b['bbox_um']
                if sx0 >= bx[0] and sx1 <= bx[2] and sy0 >= bx[1] and sy1 <= bx[3] and sx1 > sx0 - 1 and \
                        (sx1 - sx0 + sy1 - sy0) > 0:
                    if l in b['obs']:
                        viol.append([n, l, b['inst']])
                    over[l] = over.get(l, 0) + (sx1 - sx0 + sy1 - sy0)
                    break
    out['layer_contract'] = {'die_metal_inside_block_obs_layers': len(viol), 'examples': viol[:10],
                             'die_metal_over_blocks_um': {k: round(v, 1) for k, v in sorted(over.items())},
                             'rule': 'die nets M4-M9; over a hard block only layers above its OBS (M8/M9)'}
    # STA error bar
    def ends(p):
        r = {}
        if not p.exists():
            return r
        for ln in p.read_text().splitlines():
            s = ln.split()
            if len(s) >= 4 and '/' in s[0]:
                try:
                    r[s[0]] = float(s[-2])
                except ValueError:
                    pass
        return r
    relay_pat = re.compile(a.relay_re)
    sta = {}
    for c in ('tt', 'ff'):
        g, r = ends(d / f'sta_grt_{c}_ends.rpt'), ends(d / f'sta_rcx_{c}_ends.rpt')
        com = [e for e in g if e in r]
        rl = [e for e in com if relay_pat.search(e.split('/')[0])]
        dl = [r[e] - g[e] for e in com]
        dr = [r[e] - g[e] for e in rl]
        sta[c] = {'check': 'setup' if c == 'tt' else 'hold', 'endpoints_grt': len(g), 'endpoints_rcx': len(r),
                  'common': len(com), 'wns_grt': min(g.values()) if g else None,
                  'wns_rcx': min(r.values()) if r else None,
                  'delta_rcx_minus_grt_ps': {'mean': round(st.mean(dl), 2) if dl else None,
                                             'min': round(min(dl), 2) if dl else None,
                                             'max': round(max(dl), 2) if dl else None},
                  'relay_endpoints': len(rl),
                  'relay_delta_ps': {'mean': round(st.mean(dr), 2) if dr else None,
                                     'min': round(min(dr), 2) if dr else None,
                                     'max': round(max(dr), 2) if dr else None}}
    out['sta'] = sta
    # wire-only parasitic error bar (works when the window has no clocked sinks, e.g. clockless relay abstracts):
    # total net capacitance, die GRT SPEF of record vs RCX of the detailed route, internal nets
    def spef_caps(p):
        caps, nm = {}, {}
        if not p.exists():
            return caps
        sc = 1.0
        for ln in open(p, errors='replace'):
            if ln.startswith('*C_UNIT'):
                f = ln.split(); sc = float(f[1]) * {'PF': 1000.0, 'FF': 1.0}.get(f[2].upper(), 1.0)
            elif ln.startswith('*') and ln[1:2].isdigit():
                k, v = ln.split(None, 1); nm[k] = v.strip()
            elif ln.startswith('*D_NET'):
                f = ln.split(); caps[nm.get(f[1], f[1])] = float(f[2]) * sc
        return caps
    cg, cr = spef_caps(d / 'grt_internal.spef'), spef_caps(d / 'routed.spef')
    rel = sorted((cr[n] - cg[n]) / cg[n] for n in cg if n in cr and cg[n] > 0.5)
    out['net_cap'] = {'nets': len(rel), 'grt_total_ff': round(sum(cg[n] for n in cg if n in cr), 1),
                      'rcx_total_ff': round(sum(cr[n] for n in cg if n in cr), 1),
                      'rel_median': round(rel[len(rel) // 2], 4) if rel else None,
                      'rel_p05': round(rel[len(rel) // 20], 4) if rel else None,
                      'rel_p95': round(rel[(len(rel) * 19) // 20], 4) if rel else None,
                      'note': 'internal nets with GRT cap > 0.5 fF; (RCX - GRT) / GRT'}
    (d / 'compare.json').write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ('drc_total', 'drt_iterations', 'wirelength', 'vias', 'layer_contract', 'sta', 'net_cap')}, indent=1))


NDR_HELP = ('die clock non-default rule: footprint (3W, spacing to the edge of the 5-track reservation), a spacing in '
            'um (2W), or none')


def main():
    if os.environ.get('DRD_CLK'):
        clock_ndr_measure()
        return
    if os.environ.get('DRD_PREP'):
        prep()
        return
    if os.environ.get('DRD_IN'):
        cut()
        return
    import argparse
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('pick')
    p.add_argument('--guide', required=True)
    p.add_argument('--def', dest='def_', required=True, help='placed die DEF (COMPONENTS + DIEAREA)')
    p.add_argument('--lef', nargs='+', required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--win-um', type=float, default=600)
    p.add_argument('--bin-um', type=float, default=50)
    p.add_argument('--margin-um', type=float, default=30)
    p.add_argument('--max-win-um', type=float, default=1500, help='relay window: skip nets longer than this')
    p.add_argument('--skip-net-re', default=r'(^|_)(clk|ck|rst|refclk|reset)', help='nets never picked as links')
    p.add_argument('--congestion-rpt', default='', help='die GRT congestion report (overflow gcells)')
    p.add_argument('--io-master-re', default=r'phy|serdes|ucie', help='IO-edge masters')
    s = sub.add_parser('stage')
    s.add_argument('--ckpt', required=True, help='die GRT checkpoint on the host (ckpt_grt.odb)')
    s.add_argument('--spef', default='', help='die GRT SPEF of record (STA on GRT parasitics)')
    s.add_argument('--libs', default='', help='dir with the die STA element libs (*_tt.lib / *_ff.lib)')
    s.add_argument('--clock-lat', default='', help='dir with the die STA clock_lat_<c>.tcl')
    s.add_argument('--out', type=Path, required=True)
    s.add_argument('--win', required=True, help='x_lo,y_lo,x_hi,y_hi (um)')
    s.add_argument('--retain-block-port', action='append', default=[],
                   help='keep this source BTerm as a guide anchor even without an in-window instance pin (repeatable)')
    s.add_argument('--threads', type=int, default=24)
    s.add_argument('--mem', type=int, default=200)
    s.add_argument('--drt-iters', type=int, default=64)
    s.add_argument('--clock-ndr', default='footprint', help=NDR_HELP)
    s.add_argument('--gcell', type=float, default=DRT_GCELL, help='router gcell (um) of the clipped guides')
    s.add_argument('--like-full', action='store_true', help='guide rule of the full-die route (M1 -> M3, keep M2 / M3)')
    u = sub.add_parser('full', help='full-die detailed route from a die GRT directory')
    u.add_argument('--grt', type=Path, required=True, help='die GRT dir with combo.tcl and combo.v (signal + die clock)')
    u.add_argument('--kit', type=Path, required=True, help='die kit the GRT script reads as /work')
    u.add_argument('--out', type=Path, required=True)
    u.add_argument('--corner', default='TT')
    u.add_argument('--image', default='openroad/orfs:latest', help='the image that ran the die GRT')
    u.add_argument('--threads', type=int, default=64)
    u.add_argument('--mem', type=int, default=300)
    u.add_argument('--drt-iters', type=int, default=64)
    u.add_argument('--no-rcx', action='store_true')
    u.add_argument('--clock-ndr', default='footprint', help=NDR_HELP)
    u.add_argument('--grt-signal-layers', default='', metavar='Mx-My',
                   help='replace the signal layer range of the die GRT script (M4-M9: the global route then accounts the '
                        'M8 / M9 PG, adjustments and the clock rule; default: the script as given)')
    u.add_argument('--cut-plan', default='', help='die plan JSON: open the kit abstracts over the die clock cells first')
    r = sub.add_parser('report')
    r.add_argument('--dir', required=True)
    f = sub.add_parser('spef')
    f.add_argument('--spef', required=True)
    f.add_argument('--nets', required=True)
    f.add_argument('--out', required=True)
    c = sub.add_parser('compare')
    c.add_argument('--dir', required=True)
    c.add_argument('--relay-re', default=r'(^|_)rly|relay|__r\d')
    a = ap.parse_args()
    {'pick': pick, 'stage': stage, 'full': full, 'report': report, 'spef': spef_filter, 'compare': compare}[a.cmd](a)


if __name__ == '__main__':
    main()
