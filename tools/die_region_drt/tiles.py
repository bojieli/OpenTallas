#!/usr/bin/env python3
"""Full-die detailed route as independent tiles of the die GRT checkpoint (README "Tiles").

    tiles.py plan  --ckpt CKPT --out T [--tile-um 600] [--jobs 16]     openroad -python (one container)
    tiles.py route --dir T --jobs J [--threads N] [--mem GB] [--shard K/N]   host: one detailed route per tile
    tiles.py merge --dir T                                              openroad -python
    tiles.py report --dir T                                             host: report.json

Why the tiles can be stitched: every crossing of a tile seam is assigned ONCE, from the whole die (seam plan): per net a
tree of tiles along its global-route guides that reaches every tile holding one of its pins, and per tree edge one
track of one layer on the seam, free of die obstructions and block shapes on both sides.  Both tiles get that terminal,
so their wires meet.  Merge joins the two terminals with one wire across the seam, then checks every net for opens and
the metal along the seams for different-net spacing: stitching is not assumed clean because the tiles were.
"""
import argparse
import array
import bisect
import collections
import contextlib
import hashlib
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path


import region_drt as R

HORIZ = {'M2': False, 'M4': True, 'M5': False, 'M6': True, 'M7': False, 'M8': True, 'M9': False,
         'M10': True, 'M11': False, 'M12': True, 'M13': False, 'M14': True}


# ------------------------------------------------------------------------------------------------------- pure part
DATA_MAX_LAYER = 9                      # owner rule 12-10: signal on M2-M9; M10-M11 only as a listed exception, M12-M13 die PG/clock/reset
_NOT_DATA = re.compile(r'rst|reset|start', re.I)


def is_data_net(name, sig_type='SIGNAL'):
    """a DATA signal: not a die clock net (ck_*, CLOCK) and not a reset/start net"""
    return not name.startswith('ck_') and str(sig_type) != 'CLOCK' and not _NOT_DATA.search(name)


_CLOCK_RESET = re.compile(r'rst|reset', re.I)
THICK_SEAM = {0: 'M12', 1: 'M13'}       # thick layer of the crossing direction (HORIZ: M12 runs along x, M13 along y), owner rule 12-08: die PG / clock / reset only


def thick_seam_layer(name, sig_type, axis, layers):
    """the thick layer a crossing of this net may use when no signal-layer track is free: only a net the kit names as clock (ck_*, CLOCK) or
    reset (rst / reset), never a signal; None when the die has no such layer (M12-M13 exist only in the 13- and 14-layer stacks)"""
    if not (name.startswith('ck_') or str(sig_type) == 'CLOCK' or _CLOCK_RESET.search(name)):
        return None
    layer = THICK_SEAM[axis]
    return layer if layer in layers else None


def special_layer_boxes(block, layer):
    """[(x0, y0, x1, y1)] of the special-net (power stripe) wires of one layer"""
    out = []
    for net in block.getNets():
        if not net.isSpecial():
            continue
        for sw in net.getSWires():
            for sb in sw.getWires():
                lay = sb.getTechLayer()
                if lay is not None and lay.getName() == layer:
                    out.append((sb.xMin(), sb.yMin(), sb.xMax(), sb.yMax()))    # dbSBox is a dbBox: no getBox() (its dbBox.getBox takes a Rect argument and raises TypeError here)
    return out


def stripe_intervals(boxes, axis, seam, band):
    """the stretches along a seam line [(a, b)] that power stripe boxes within `band` of it take"""
    out = []
    for x0, y0, x1, y1 in boxes:
        lo, hi = (x0, x1) if axis == 0 else (y0, y1)
        if lo - band <= seam <= hi + band:
            out.append((y0, y1) if axis == 0 else (x0, x1))
    return out


def seam_candidates(name, sig_type, cands, fall):
    """seam-crossing layer candidates of one net: a data net keeps only those on M9 or below (the fallback is always kept)"""
    if not is_data_net(name, sig_type):
        return cands
    ok = [c for c in cands if int(c[0][1:]) <= DATA_MAX_LAYER]
    return ok if ok else [fall]


def boundaries(lo, hi, tile, offset):
    """seam coordinates of one axis, including both die edges: lo, lo + offset + k * tile ..., hi (no sliver: a last
    tile under a quarter tile joins its neighbour)"""
    out = [lo]
    c = lo + offset + tile
    while c < hi - tile // 4:
        out.append(c)
        c += tile
    return out + [hi]


def clear_seams(seams, blocked, reach):
    """move every inner seam to the nearest coordinate within `reach` that lies strictly inside none of the intervals
    `blocked` [(a, b)] (the die clock cells: a seam through a cell leaves its pins in neither tile).  -> (seams, number
    left blocked)"""
    iv = merge_intervals(blocked)
    starts = [a for a, _ in iv]
    out, stuck = list(seams), 0
    for k in range(1, len(seams) - 1):
        s = seams[k]
        i = bisect.bisect_left(starts, s) - 1
        if i < 0 or s >= iv[i][1]:
            continue
        near = [c for c in (iv[i][0], iv[i][1]) if abs(c - s) <= reach]
        if near:
            out[k] = min(near, key=lambda c: (abs(c - s), c))
        else:
            stuck += 1
    return out, stuck


def tile_of(x, y, xs, ys):
    return (min(max(bisect.bisect_right(xs, x) - 1, 0), len(xs) - 2),
            min(max(bisect.bisect_right(ys, y) - 1, 0), len(ys) - 2))


def crossing_depth(boxes, layer, axis, s, b0, b1):
    """how far the guide of `layer` reaches to each side of seam s over the span b0..b1 (chains of touching boxes
    count): min(west, east), 0 when nothing of that layer covers the span.  A pin stack that merely straddles the seam
    reaches one gcell fraction; a wire that crosses it reaches the next tile too"""
    iv = sorted((x0, x1) if axis == 0 else (y0, y1) for l, x0, y0, x1, y1 in boxes if l == layer and
                min((y1, b1) if axis == 0 else (x1, b1)) - max((y0, b0) if axis == 0 else (x0, b0)) > 0)
    lo = hi = None
    for a0, a1 in iv:
        if hi is None or a0 > hi:
            if hi is not None and lo <= s <= hi:
                break
            lo, hi = a0, a1
        else:
            hi = max(hi, a1)
    if hi is None or not lo <= s <= hi:
        return 0
    return min(s - lo, hi - s)


# a seam terminal on a thick layer has no pin access (M14 is the top layer; measured on the HEAD 14-layer die: DRT-0074,
# longer or wider M14 shapes too): the terminal sits one signal layer below in the same direction
TERM_LAYER = {'M12': 'M10', 'M13': 'M11', 'M14': 'M12'}


def seam_edges(boxes, xs, ys, min_depth=0, info=None):
    """{(tile a, tile b): [(layer, lo, hi)]} where the guide boxes (layer, x0, y0, x1, y1) cross a seam; a / b are the
    west / east (south / north) tile, lo..hi the span along the seam.  Crossings on a layer whose preferred direction
    crosses the seam come first; a box of the other direction counts as M8 / M9 (it only keeps the tiles connected).
    min_depth > 0: crossings whose guide reaches less than that to either side of the seam (a stack or a wire hugging the
    seam: its tile gets a terminal with a sliver of guide behind it) come last.  info, if given, receives
    {(a, b, layer, lo, hi): depth}"""
    out = collections.defaultdict(list)
    for layer, x0, y0, x1, y1 in boxes:
        for axis, seams, other in ((0, xs, ys), (1, ys, xs)):
            a0, a1, b0, b1 = (x0, x1, y0, y1) if axis == 0 else (y0, y1, x0, x1)
            for k in range(bisect.bisect_right(seams, a0), bisect.bisect_left(seams, a1)):
                if k <= 0 or k >= len(seams) - 1:
                    continue
                pref = HORIZ.get(layer) is (axis == 0)
                lay = layer if pref and layer not in ('M2', 'M3') else \
                    (('M4' if layer in ('M2', 'M3') else 'M8') if axis == 0 else ('M5' if layer in ('M2', 'M3') else 'M9'))
                lay = TERM_LAYER.get(lay, lay)
                for j in range(max(bisect.bisect_right(other, b0) - 1, 0), bisect.bisect_left(other, b1)):
                    if j >= len(other) - 1:
                        break
                    lo, hi = max(b0, other[j]), min(b1, other[j + 1])
                    a, b = ((k - 1, j), (k, j)) if axis == 0 else ((j, k - 1), (j, k))
                    dep = crossing_depth(boxes, layer, axis, seams[k], lo, hi) if (min_depth or info is not None) else 0
                    if info is not None:
                        info[a, b, lay, lo, hi] = max(dep, info.get((a, b, lay, lo, hi), 0))
                    out[a, b].append((1 if dep < min_depth else 0, 0 if pref else 1, lay, lo, hi))
    return {e: [c[2:] for c in sorted(v, key=lambda c: (c[0], c[1], -(c[4] - c[3]), c[2], c[3]))] for e, v in out.items()}


def tile_tree(pin_tiles, edges):
    """(tree edges, unreached pin tiles): a tree over the crossing edges that reaches the pin tiles, dead ends pruned"""
    adj = collections.defaultdict(list)
    for a, b in sorted(edges):
        adj[a].append(b)
        adj[b].append(a)
    root = min(pin_tiles)
    par, order = {root: None}, [root]
    for t in order:
        for u in adj[t]:
            if u not in par:
                par[u] = t
                order.append(u)
    keep = set()
    for t in pin_tiles:
        while t in par and t not in keep:
            keep.add(t)
            t = par[t]
    tree = sorted(tuple(sorted((t, par[t]))) for t in keep if par[t] is not None)
    return tree, sorted(set(pin_tiles) - set(par))


def l_path(a, b):
    """tile edges of an L from tile a to tile b (x first): the fall-back of a pin tile no guide crossing reaches"""
    out, (x, y) = [], a
    while x != b[0]:
        n = x + (1 if b[0] > x else -1)
        out.append(tuple(sorted(((x, y), (n, y)))))
        x = n
    while y != b[1]:
        n = y + (1 if b[1] > y else -1)
        out.append(tuple(sorted(((x, y), (x, n)))))
        y = n
    return out


def pick_track(tracks, used, blocked, want, lo, hi, extra=0, guard=0):
    """the free track index nearest `want` in [lo, hi]: no neighbour within `guard` tracks taken, no blocked interval
    [(a, b)] (sorted, merged) within `extra`; None if there is none"""
    k = bisect.bisect_left(tracks, want)
    starts = [a for a, _ in blocked]
    for d in range(len(tracks)):
        hit = False
        for j in (k - d, k + d):
            if 0 <= j < len(tracks) and lo <= tracks[j] <= hi:
                hit = True
                t = tracks[j]
                if any(q in used for q in range(j - guard, j + guard + 1)):
                    continue
                i = bisect.bisect_right(starts, t + extra) - 1
                if i >= 0 and t - extra <= blocked[i][1]:
                    continue
                return j
        if not hit and (k - d < 0 or tracks[max(k - d, 0)] < lo) and (k + d >= len(tracks) or tracks[min(k + d, len(tracks) - 1)] > hi):
            return None
    return None


def merge_intervals(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(v) for v in out]


def components(shapes, terminals, cell=2000):
    """connected components of one net: shapes = [(layer, box, group)] (shapes of one via share a group), terminals =
    [[(layer, box)]] (one entry per pin).  Returns the number of distinct components that hold a terminal (1 = connected;
    a terminal touching no shape is its own component)"""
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
    """different-net shapes closer than the rule: shapes = [(layer, box, net)], need(layer, net a, net b) = required
    gap; -> [(layer, gap, net a, net b, box a, box b)] (gap 0 = touching or overlapping)"""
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
                    gap = R.box_gap(b, q)
                    if gap < max(reach, need(lay, m, None)) - 0.5:
                        out.append((lay, gap, n, m, b, q))
        for x in range(b[0] // cell, b[2] // cell + 1):
            for y in range(b[1] // cell, b[3] // cell + 1):
                grid[lay, x, y].append(i)
    return out


def near_seams(box, xs, ys, band):
    """True when the box comes within `band` of an inner seam of xs / ys"""
    return any(box[0] - band <= v <= box[2] + band for v in xs) or any(box[1] - band <= v <= box[3] + band for v in ys)


# ------------------------------------------------------------------------------------------------------- container
def pin_boxes(it):
    """die-coordinate pin boxes [(layer, box)] of an iterm"""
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


def routable(net):
    return not net.isSpecial() and net.getSigType() not in ('POWER', 'GROUND') and \
        len(net.getITerms()) + len(net.getBTerms()) >= 2 and not net.isConnectedByAbutment()


THIN_UM = 3.0            # a seam crossing whose guide reaches less than this to either side is "thin" (two gcells)


def cache_master_obstructions(master, orient, layers):
    """Copy oriented local OBS coordinates once, outside SWIG's per-instance loop."""
    import numpy as np          # the container has it; the host side of this tool does not need it
    w, h = master.getWidth(), master.getHeight()
    transform = {
        'R0': lambda x, y: (x, y),
        'MY': lambda x, y: (w - x, y),
        'MX': lambda x, y: (x, h - y),
        'R180': lambda x, y: (w - x, h - y),
        'R90': lambda x, y: (h - y, x),
        'R270': lambda x, y: (y, w - x),
        'MXR90': lambda x, y: (y, x),
        'MYR90': lambda x, y: (h - y, w - x),
    }[orient]
    by_layer = {}
    for box in master.getObstructions():
        layer = box.getTechLayer()
        if layer is None:
            continue
        name = layer.getName()
        if name not in layers:
            continue
        got = by_layer.get(name)
        if got is None:
            got = by_layer[name] = array.array('q')
        got.extend((box.xMin(), box.yMin(), box.xMax(), box.yMax()))
    if not by_layer:
        return {}, ()
    rows = {}
    for name, flat in by_layer.items():
        a = np.frombuffer(flat, dtype=np.int64).reshape(-1, 4)
        ax, ay = transform(a[:, 0], a[:, 1])
        bx, by = transform(a[:, 2], a[:, 3])
        rows[name] = (np.minimum(ax, bx), np.minimum(ay, by), np.maximum(ax, bx), np.maximum(ay, by))
    bounds = (min(int(r[0].min()) for r in rows.values()), min(int(r[1].min()) for r in rows.values()),
              max(int(r[2].max()) for r in rows.values()), max(int(r[3].max()) for r in rows.values()))
    return rows, bounds


def merged_spans(lo, hi):
    """union of the intervals (lo[i], hi[i]) as a sorted list (touching intervals joined)"""
    import numpy as np          # the container has it; the host side of this tool does not need it
    order = np.argsort(lo, kind='stable')
    lo, hi = lo[order], hi[order]
    top = np.maximum.accumulate(hi)
    first = np.flatnonzero(np.concatenate(([True], lo[1:] > top[:-1])))
    return list(zip(lo[first].tolist(), np.maximum.reduceat(hi, first).tolist()))


_PRECACHE = []                  # (key, master, orient, layers) inherited by the forked readers below


def _read_one(i):
    key, master, orient, layers = _PRECACHE[i]
    return key, cache_master_obstructions(master, orient, layers)


def precache_obstructions(insts, xs, ys, layers, band, cache, workers=12, progress=print):
    """Read every needed (master, orientation) obstruction set once, in forked readers (the SWIG loop over millions of
    boxes is the cost; one process per master type runs them side by side)"""
    import multiprocessing
    _PRECACHE.clear()
    seen = set()
    for inst in insts:
        master = inst.getMaster()
        if not master.isBlock():
            continue
        orient = str(inst.getOrient())
        key = master.getLib().getId(), master.getId(), orient
        if key not in seen and key not in cache:
            seen.add(key)
            _PRECACHE.append((key, master, orient, layers))
    if not _PRECACHE:
        return
    with multiprocessing.get_context('fork').Pool(min(workers, len(_PRECACHE))) as pool:
        for done, (key, value) in enumerate(pool.imap_unordered(_read_one, range(len(_PRECACHE))), 1):
            cache[key] = value
            R.OBS_LAYERS[key[0], key[1]] = frozenset(value[0])      # the cut needs only the layer names
            progress(f'obstructions read {done}/{len(_PRECACHE)}')
    _PRECACHE.clear()


def add_master_seam_blocks(inst, xs, ys, layers, band, cache, blocked):
    """Union of the master's OBS within the seam band, per seam line and layer.  One master placed many times meets a
    seam at few distinct local offsets: each (master, axis, offset, layer) union is computed once (real exact
    abstracts carry millions of OBS boxes; the per-box Python loop did not finish on the HEAD die)."""
    import numpy as np          # the container has it; the host side of this tool does not need it
    bounds = inst.getBBox()
    origin_x, origin_y = bounds.xMin(), bounds.yMin()
    master = inst.getMaster()
    orient = str(inst.getOrient())
    key = master.getLib().getId(), master.getId(), orient
    if key not in cache:
        started = time.time()
        cache[key] = cache_master_obstructions(master, orient, layers)
        if time.time() - started > 5:
            print(f'DRD_PROGRESS obstruction cache master {key[1]} {orient} '
                  f'{sum(len(v[0]) for v in cache[key][0].values())} boxes {time.time() - started:.0f}s', flush=True)
    rows, extent = cache[key]
    if not rows:
        return
    memo = cache.setdefault('spans', {})
    x0, y0, x1, y1 = extent
    for axis, seams, origin, along, lo_e, hi_e in ((0, xs, origin_x, origin_y, x0, x1), (1, ys, origin_y, origin_x, y0, y1)):
        first = max(1, bisect.bisect_left(seams, origin + lo_e - band))
        last = min(len(seams) - 1, bisect.bisect_right(seams, origin + hi_e + band))
        for seam in seams[first:last]:
            local = seam - origin
            for layer, (ax, ay, bx, by) in rows.items():
                got = memo.get((key, axis, local, layer))
                if got is None:
                    p0, p1, q0, q1 = (ax, bx, ay, by) if axis == 0 else (ay, by, ax, bx)
                    hit = (p0 - band <= local) & (local <= p1 + band)
                    got = memo[key, axis, local, layer] = merged_spans(q0[hit], q1[hit]) if hit.any() else []
                if got:
                    blocked[axis, seam, layer].extend((a + along, b + along) for a, b in got)


def plan_seams(block, layers, xs, ys, thin_um=THIN_UM, deep_first=True):
    """(terms {tile: {net: [[edge, layer, track]]}}, seams [[net, axis, seam, layer, track]], stats, tiles with work,
    thin [[net, axis, seam, layer, track, depth_dbu]]): the terminals placed on a thin crossing (class THIN-SEAM-GUIDE:
    one side of the seam holds the terminal and a guide column too narrow for the net's rule behind it, DRT-0255).
    deep_first=False is the old order (counts the class a plan would have)"""
    st = collections.Counter()
    nets, work, thin = [], set(), []
    md = int(thin_um * block.getDbUnitsPerMicron())
    t_start = time.time()

    def progress(what):
        print(f'DRD_PROGRESS {what} +{time.time() - t_start:.0f}s', flush=True)
    for k_net, net in enumerate(block.getNets()):
        if k_net % 5000 == 0:
            progress(f'nets scanned {k_net}')
        if not routable(net):
            continue
        st['nets'] += 1
        pts = []
        for it in net.getITerms():
            p = pin_boxes(it)
            if p:
                pts.append(((min(q[1][0] for q in p) + max(q[1][2] for q in p)) // 2,
                            (min(q[1][1] for q in p) + max(q[1][3] for q in p)) // 2))
        for bt in net.getBTerms():
            for _, b in bterm_boxes(bt)[:1]:
                pts.append(((b[0] + b[2]) // 2, (b[1] + b[3]) // 2))
        at = {}
        for x, y in pts:
            at.setdefault(tile_of(x, y, xs, ys), (x, y))
        work |= set(at)
        if len(at) < 2:
            continue
        st['crossing_nets'] += 1
        boxes = [(g.getLayer().getName(), g.getBox().xMin(), g.getBox().yMin(), g.getBox().xMax(), g.getBox().yMax())
                 for g in net.getGuides()]
        info = {}                                            # per net: the keys are gcell-aligned and collide across nets
        ed = seam_edges(boxes, xs, ys, md if deep_first else 0, info)
        tree, lost = tile_tree(set(at), ed)
        for t in lost:
            st['pin_tiles_by_fallback_path'] += 1
            reach = {a for e in tree for a in e} or {min(set(at) - set(lost))}
            near = min(reach, key=lambda r: abs(r[0] - t[0]) + abs(r[1] - t[1]))
            for e in l_path(near, t):
                if e not in tree:
                    tree.append(e)
        nets.append((net, at, ed, tree, info))
    # blockers along every seam: die obstructions and block pins / OBS within 1 um of the seam line, both sides
    dbu = block.getDbUnitsPerMicron()
    band = dbu
    blk = collections.defaultdict(list)           # (axis, seam, layer) -> [(a, b)] along the seam

    def add(layer, b):
        if layer not in layers:
            return
        for axis, seams in ((0, xs), (1, ys)):
            lo, hi = (b[0], b[2]) if axis == 0 else (b[1], b[3])
            for k in range(max(bisect.bisect_left(seams, lo - band), 1), min(bisect.bisect_right(seams, hi + band), len(seams) - 1)):
                blk[axis, seams[k], layer].append((b[1], b[3]) if axis == 0 else (b[0], b[2]))
    for o in block.getObstructions():
        b = o.getBBox()
        add(b.getTechLayer().getName(), (b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    obstruction_cache = R.OBS_ARRAYS
    progress(f'nets done {st["nets"]}; seam blockers')
    precache_obstructions(block.getInsts(), xs, ys, layers, band, obstruction_cache, progress=progress)
    for k_inst, i in enumerate(block.getInsts()):
        if k_inst % 5000 == 0:
            progress(f'instances {k_inst}')
        b = i.getBBox()
        if all(not (b.xMin() - band <= s <= b.xMax() + band) for s in xs[1:-1]) and \
                all(not (b.yMin() - band <= s <= b.yMax() + band) for s in ys[1:-1]):
            continue
        add_master_seam_blocks(i, xs, ys, layers, band, obstruction_cache, blk)
        for it in i.getITerms():
            for layer, box in pin_boxes(it):
                add(layer, box)
    blocked, tracks, used = {}, {}, collections.defaultdict(set)
    for n in R.die_layer_names(layers):
        tg = block.findTrackGrid(layers[n])
        tracks[n] = sorted(tg.getGridY() if HORIZ[n] else tg.getGridX())
    stripes = {}
    terms, seams = collections.defaultdict(lambda: collections.defaultdict(list)), []
    progress(f'terminals for {len(nets)} crossing nets')
    for k_term, (net, at, ed, tree, info) in enumerate(sorted(nets, key=lambda z: z[0].getName())):
        if k_term % 5000 == 0:
            progress(f'terminal nets {k_term}')
        nm = net.getName()
        for a, b in tree:
            axis = 0 if a[0] != b[0] else 1
            s = (xs if axis == 0 else ys)[b[axis]]
            span = (ys[a[1]], ys[a[1] + 1]) if axis == 0 else (xs[a[0]], xs[a[0] + 1])
            p = at.get(a) or at.get(b)
            fall = ('M8' if axis == 0 else 'M9', span[0], span[1])
            cands = seam_candidates(nm, net.getSigType(), ed.get((a, b), []) + [fall], fall)
            done = False
            thick = thick_seam_layer(nm, net.getSigType(), axis, layers)      # a clock / reset net whose crossing found no free track retries on it
            for layer, lo, hi, retry in [c + (False,) for c in cands] + ([(thick, span[0], span[1], True)] if thick else []):
                w, extra, guard = R.terminal_rule(layers, net, layer)
                key = (axis, s, layer)
                bkey = key + ('stripes',) if retry else key
                if bkey not in blocked:
                    g = layers[layer].getWidth() // 2 + max(layers[layer].getSpacing(), 0)
                    held = list(blk.get(key, ()))
                    if retry:                                               # the die power stripes of the thick layer are special wires: blockers like every other layer's
                        if layer not in stripes:
                            stripes[layer] = special_layer_boxes(block, layer)
                        held += stripe_intervals(stripes[layer], axis, s, band)
                    blocked[bkey] = merge_intervals([(u - g, v + g) for u, v in held])
                want = (lo + hi) // 2 if (layer, lo, hi) != fall or p is None else p[1 - axis]
                for r0, r1 in ((lo + w, hi - w), (span[0] + 2 * w, span[1] - 2 * w)):
                    j = pick_track(tracks[layer], used[key], blocked[bkey], min(max(want, r0), r1), max(r0, span[0] + 2 * w),
                                   min(r1, span[1] - 2 * w), extra, guard)
                    if j is not None:
                        break
                if j is None:
                    continue
                used[key].update(range(j - guard, j + guard + 1))
                t = tracks[layer][j]
                e0, e1 = ('E', 'W') if axis == 0 else ('N', 'S')
                terms[a][nm].append([e0, layer, t])
                terms[b][nm].append([e1, layer, t])
                seams.append([nm, axis, s, layer, t])
                work |= {a, b}
                st['seam_terminals'] += 1
                if retry:
                    st['thick_seam_terminals'] += 1                          # no guide depth to judge: not counted as a thin crossing
                else:
                    dep = info.get((a, b, layer, lo, hi), 0)
                    if dep < md:
                        st['thin_terminals'] += 1
                        thin.append([nm, axis, s, layer, t, dep])
                done = True
                break
            if not done:
                st['seam_without_track'] += 1
    return terms, seams, dict(st), sorted(work), thin


TILE_TCL = """set_thread_count {threads}
read_db /work/region.odb
set_routing_layers -signal M2-{top} -clock M2-{top}
detailed_route -output_drc /work/drt_drc.rpt -verbose 1 -droute_end_iter {iters}
write_db /work/routed.odb
puts OT_FLOW_DONE
"""


def terms_from_seams(seams, xs, ys):
    """Recover the exact paired terminal map from a saved seam allocation."""
    terms = collections.defaultdict(lambda: collections.defaultdict(list))
    x_index = {coord: i for i, coord in enumerate(xs[1:-1], 1)}
    y_index = {coord: i for i, coord in enumerate(ys[1:-1], 1)}
    for net, axis, coord, layer, track in seams:
        if axis == 0:
            i, j = x_index[coord], bisect.bisect_right(ys, track) - 1
            if not 0 <= j < len(ys) - 1 or track in ys:
                raise ValueError(f"Invalid vertical seam track for {net}: {track}")
            terms[i - 1, j][net].append(["E", layer, track])
            terms[i, j][net].append(["W", layer, track])
        elif axis == 1:
            i, j = bisect.bisect_right(xs, track) - 1, y_index[coord]
            if not 0 <= i < len(xs) - 1 or track in xs:
                raise ValueError(f"Invalid horizontal seam track for {net}: {track}")
            terms[i, j - 1][net].append(["N", layer, track])
            terms[i, j][net].append(["S", layer, track])
        else:
            raise ValueError(f"Invalid seam axis for {net}: {axis}")
    return terms


def mem_status():
    """memory of THIS process in MiB: VmHWM (peak resident, includes the pages shared with the parent), private_dirty (pages this process copied or wrote: the real
    cost of a fork child), pss; the container's memory.peak / memory.current when the cgroup file is readable"""
    out = {}
    try:
        for ln in open('/proc/self/status'):
            if ln.startswith(('VmHWM', 'VmRSS')):
                k, v = ln.split(':'); out[k] = int(v.split()[0]) // 1024
        for ln in open('/proc/self/smaps_rollup'):
            if ln.startswith(('Pss:', 'Private_Dirty:', 'Shared_Clean:')):
                k, v = ln.split(':'); out[k] = int(v.split()[0]) // 1024
    except OSError:
        pass
    for f in ('memory.peak', 'memory.current'):
        try:
            out['cgroup_' + f] = int(open('/sys/fs/cgroup/' + f).read()) // 2 ** 20
        except (OSError, ValueError):
            pass
    return out


def cgroup_oom_kills():
    try:
        for ln in open('/sys/fs/cgroup/memory.events'):
            if ln.startswith('oom_kill '):
                return int(ln.split()[1])
    except (OSError, ValueError):
        pass
    return -1


def plan_pool_size(cfg):
    """forked tile cuts at the same time: --cut-jobs, else --jobs (--jobs alone also sets the container cpu limit)"""
    return cfg.get('cut_jobs') or cfg['jobs']


def select_tiles(pick, only):
    """--only-tiles: keep exactly the named tiles of the plan (selection only; a name that is not in the plan is an error, never silently dropped)"""
    if not only:
        return pick
    unknown = set(only) - {f't{i}_{j}' for i, j in pick}
    if unknown:
        raise ValueError(f'--only-tiles names tiles that are not in the plan: {sorted(unknown)}')
    return [t for t in pick if f't{t[0]}_{t[1]}' in set(only)]


def cut_pool(names, jobs, child, wanted=lambda name: True):
    """fork one child per tile name (`child(name)` runs in the forked process; any exception or death of the child is a failure), at most `jobs` at a time.
    The FIRST child that fails (an error, or a kill by the memory limit) stops the whole cut: the other children are ended and SystemExit names the tile.
    -> the list of failed tiles (always empty when it returns)"""
    running = {}

    def reap():
        pid, status = os.wait()
        name = running.pop(pid)
        print(f'DRD_PROGRESS cut {name} {"FAILED" if status else "done"} {time.strftime("%H:%M:%S")}', flush=True)
        if status:
            why = f'killed by signal {os.WTERMSIG(status)}' if os.WIFSIGNALED(status) else f'exit code {os.WEXITSTATUS(status)}'
            oom = cgroup_oom_kills()
            print(f'DRD_CUT_FATAL tile {name} {why}; container oom_kill count {oom} (above 0: the memory limit killed a child); '
                  f'stopping the cut, ending {len(running)} running children', flush=True)
            for other in list(running):
                try:
                    os.kill(other, 9)
                    os.waitpid(other, 0)
                except OSError:
                    pass
            running.clear()
            raise SystemExit(f'DRD_CUT_FATAL tile {name} {why} (container oom_kill {oom})')
    for name in names:
        if not wanted(name):
            continue
        while len(running) >= jobs:
            reap()
        pid = os.fork()
        if pid == 0:
            code = 1
            try:
                child(name)
                code = 0
            except BaseException as e:
                print('DRD_FAIL', repr(e), flush=True)
            finally:
                sys.stdout.flush()
                os._exit(code)
        running[pid] = name
    while running:
        reap()
    return []


def plan():
    """DRD_TILES=json: load the checkpoint once, plan the seams, cut every tile in a forked child"""
    import odb
    cfg = json.loads(Path(os.environ['DRD_TILES']).read_text())
    out = Path(cfg['out'])
    db = R.load_checkpoint(odb, cfg['ckpt'], cfg['clock_ndr'])
    block = db.getChip().getBlock()
    dbu = block.getDbUnitsPerMicron()
    layers = {l.getName(): l for l in db.getTech().getLayers() if l.getType() == 'ROUTING'}
    die = block.getDieArea()
    T = int(round(cfg['tile_um'] * dbu))
    if cfg.get('region'):
        rx0, ry0, rx1, ry1 = (int(round(v * dbu)) for v in cfg['region'])
    else:
        rx0, ry0, rx1, ry1 = die.xMin(), die.yMin(), die.xMax(), die.yMax()
    off = int(round(cfg['offset_um'] * dbu))
    xs, ys = boundaries(die.xMin(), die.xMax(), T, off), boundaries(die.yMin(), die.yMax(), T, off)
    cells = [i.getBBox() for i in block.getInsts() if i.getName().startswith('ck_')]
    pad = int(0.1 * dbu)
    xs, bx = clear_seams(xs, [(b.xMin() - pad, b.xMax() + pad) for b in cells], 10 * dbu)
    ys, by = clear_seams(ys, [(b.yMin() - pad, b.yMax() + pad) for b in cells], 10 * dbu)
    print('DRD_SEAM_LINES through a clock cell: x', bx, 'y', by, flush=True)
    if cfg.get('reuse_plan'):
        previous = Path(cfg['reuse_plan'])
        saved = json.loads((previous / 'tiles.json').read_text())
        if any(saved[k] != v for k, v in (('xs', xs), ('ys', ys), ('dbu', dbu),
                                          ('ckpt', cfg['ckpt']), ('clock_ndr', cfg['clock_ndr']),
                                          ('region', cfg.get('region')))):
            raise ValueError('Saved seam allocation does not match the selected checkpoint, grid, or region')
        seams = json.loads((previous / 'seams.json').read_text())
        thin = json.loads((previous / 'thin_crossings.json').read_text())
        terms = terms_from_seams(seams, xs, ys)
        st = saved['stats']
        pick = [tuple(map(int, name[1:].split('_'))) for name in saved['tiles']]
        tiles_with_work = saved['tiles_with_work']
        print('DRD_SEAM_REUSE', len(seams), 'terminals pairs', flush=True)
    else:
        terms, seams, st, work, thin = plan_seams(block, layers, xs, ys, cfg.get('thin_um', THIN_UM),
                                                  not cfg.get('legacy_seams'))
        st['thin_nets'] = len({t[0] for t in thin})
        pick = [t for t in work if xs[t[0]] < rx1 and xs[t[0] + 1] > rx0 and ys[t[1]] < ry1 and ys[t[1] + 1] > ry0]
        tiles_with_work = len(work)
    pick = select_tiles(pick, cfg.get('only_tiles'))
    (out / 'thin_crossings.json').write_text(json.dumps(thin))
    if cfg.get('check_only'):
        print('DRD_THIN', json.dumps(st), flush=True)
        return
    st['seam_lines_through_cells'] = bx + by
    man = dict(ckpt=cfg['ckpt'], clock_ndr=cfg['clock_ndr'], dbu=dbu, xs=xs, ys=ys, region=cfg.get('region'),
               local_pin_obs=cfg.get('local_pin_obs', False),
               stats=st, tiles=[f't{i}_{j}' for i, j in pick], tiles_with_work=tiles_with_work)
    (out / 'seams.json').write_text(json.dumps([s for s in seams]))
    (out / 'tiles.json').write_text(json.dumps(man, indent=1))
    print('DRD_SEAMS', json.dumps(st), 'tiles', len(pick), '/', tiles_with_work, flush=True)
    started = time.time()
    precache_obstructions(block.getInsts(), xs, ys, {n for n, l in layers.items()}, dbu, R.OBS_ARRAYS,
                          progress=lambda what: None)
    print(f'DRD_PROGRESS obstruction arrays {len(R.OBS_ARRAYS)} {time.time() - started:.0f}s', flush=True)
    started = time.time()
    for inst in block.getInsts():          # read each master's OBS layer set once, before the cut forks
        R.obs_layers(inst.getMaster())
    print(f'DRD_PROGRESS master obstruction layers {len(R.OBS_LAYERS)} {time.time() - started:.0f}s', flush=True)
    started = time.time()
    boxes = R.build_special_index(block)
    print(f'DRD_PROGRESS special shape index {boxes} boxes {time.time() - started:.0f}s', flush=True)
    import gc
    gc.collect()
    gc.freeze()                            # the forked children must not touch (copy) the parent's objects through the collector
    print('DRD_CUT_PARENT', json.dumps(mem_status()), flush=True)

    def prepare(name):
        d = out / name
        d.mkdir(exist_ok=True)
        (d / 'drt.tcl').write_text(TILE_TCL.format(threads=cfg['threads'], iters=cfg['drt_iters'], top=R.top_layer(layers)))
        return not ((d / 'region.odb').exists() and (d / 'region.odb.json').exists())

    def cut_one(name):
        i, j = map(int, name[1:].split('_'))
        d = out / name
        log = open(d / 'cut.log', 'w')
        os.dup2(log.fileno(), 1)
        os.dup2(log.fileno(), 2)
        os.environ['DRD_OUT'] = str(d / 'region.odb.tmp')
        try:
            R.cut(db, dict(win=[xs[i] / dbu, ys[j] / dbu, xs[i + 1] / dbu, ys[j + 1] / dbu], name=name,
                           clock_ndr=cfg['clock_ndr'], like_full=True, local_pin_obs=cfg.get('local_pin_obs', False),
                           terms=dict(terms.get((i, j), {}))))
            os.replace(d / 'region.odb.tmp.json', d / 'region.odb.json')
            os.replace(d / 'region.odb.tmp', d / 'region.odb')
        finally:
            print('DRD_CHILD_PEAK', name, json.dumps(mem_status()), flush=True)      # this child's own peak (see mem_status)

    failed = cut_pool([f't{i}_{j}' for i, j in pick], plan_pool_size(cfg), cut_one, prepare)
    man['cut_failed'] = failed
    (out / 'tiles.json').write_text(json.dumps(man, indent=1))
    print('DRD_PLAN_DONE tiles', len(pick), 'failed', len(failed), flush=True)


def wire_ops(odb, net):
    """the wire of a net as a list of replayable operations (names instead of database objects)"""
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
            if patches is None:
                patches = iter(R.patch_rects([(wire.getOpcode(i), wire.getData(i)) for i in range(wire.length())]))
            ops.append(('rect', *next(patches)))


def encode(odb, block, tech, net, pieces):
    """write the operation lists of every tile (and the seam wires) as the one wire of the die net"""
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
    """length of a boundary terminal into its tile (region_drt.cut make_pin)"""
    return max(4 * width, int(round(0.2 * dbu)))


def seam_wire(layer, horizontal, seam, track, half):
    """the operations of the wire that joins the two boundary terminals of a seam crossing: it covers both terminals
    whole (each router ends its wire anywhere on its terminal)"""
    a, b = ((seam - half, track), (seam + half, track)) if horizontal else ((track, seam - half), (track, seam + half))
    return [('path', layer, 'ROUTED', None), ('rule',), ('pt', *a, -1), ('pt', *b, -2)]


def tile_moves(out, done):
    """[(name, x, y, orient)] of the die cells the routed tiles moved (ck_move: <tile>/moves.tsv, die frame, dbu)"""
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
    """move the cells in the die database to where their tile routed them; every name must exist"""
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


RECEIPT = 'routed.odb.zst.json'
HOST_ZSTD = '/hz'           # host_merge mounts the host's zstd and its libraries here: the ORFS image has no zstd


def zstd_cmd():
    """argv prefix of zstd: $OT_ZSTD (a command line, set by host_merge inside the container) or `zstd`"""
    return shlex.split(os.environ.get('OT_ZSTD') or 'zstd')



def _sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 22), b''):
            h.update(blk)
    return h.hexdigest()


def _receipt(d):
    p = Path(d) / RECEIPT
    try:
        r = json.loads(p.read_text())
    except (OSError, ValueError):
        return None
    need = ('zst_bytes', 'zst_sha256', 'odb_bytes', 'odb_sha256')
    return r if isinstance(r, dict) and all(k in r for k in need) else None


def zst_verified(d):
    """<tile>/routed.odb.zst exists and its size and sha256 are the ones in the receipt written when it was made"""
    d = Path(d)
    z, r = d / 'routed.odb.zst', _receipt(d)
    return bool(r) and z.is_file() and z.stat().st_size == r['zst_bytes'] and _sha256(z) == r['zst_sha256']


def plain_verified(d):
    d = Path(d)
    p, r = d / 'routed.odb', _receipt(d)
    return bool(r) and p.is_file() and p.stat().st_size == r['odb_bytes'] and _sha256(p) == r['odb_sha256']


def compress_tile(d):
    """routed.odb -> routed.odb.zst (zstd -3) + receipt (sizes and sha256 of both); the plain file is removed only after the
    zst has been decompressed back and equals it.  Run once per tile, after the route finished (tile_done)."""
    d = Path(d)
    p, z = d / 'routed.odb', d / 'routed.odb.zst'
    if not p.is_file():
        raise SystemExit(f'compress_tile: {p} missing')
    if z.exists():
        raise SystemExit(f'compress_tile: {z} exists; remove it first')
    odb_sha = _sha256(p)
    r = subprocess.run(zstd_cmd() + ['-3', '-q', '-o', str(z), str(p)], capture_output=True, text=True)
    if r.returncode:
        z.unlink(missing_ok=True)
        raise SystemExit(f'compress_tile: zstd failed rc {r.returncode}: {r.stderr.strip()[:300]}')
    back = subprocess.run(zstd_cmd() + ['-d', '-q', '-c', str(z)], stdout=subprocess.PIPE)
    if back.returncode or hashlib.sha256(back.stdout).hexdigest() != odb_sha:
        z.unlink(missing_ok=True)
        raise SystemExit(f'compress_tile: {z} does not decompress to {p}')
    rec = dict(zst_bytes=z.stat().st_size, zst_sha256=_sha256(z), odb_bytes=p.stat().st_size, odb_sha256=odb_sha)
    (d / RECEIPT).write_text(json.dumps(rec, indent=1))
    p.unlink()
    return rec


def _sweep_stale_temps(d, now=None, age=86400):
    """remove this tile dir's own .routed.*.odb temps older than a day (a merge killed inside the read leaves one)"""
    now = time.time() if now is None else now
    n = 0
    for f in Path(d).glob('.routed.*.odb'):
        try:
            if now - f.stat().st_mtime > age:
                f.unlink()
                n += 1
        except OSError:
            pass
    return n


@contextlib.contextmanager
def routed_odb(out, name):
    """the path of a routed tile's database, or None when the tile has none.
    routed.odb alone: as it is.  routed.odb.zst alone: it must verify against the receipt (size, sha256), is decompressed to a
    private temp (mkstemp: host, pid, random) in the tile dir, checked against the receipt's odb sha256, and removed afterwards.
    Both present: the plain file when it matches the receipt, otherwise refused (a stale plain next to a valid zst is a half-finished replace; nobody reads the zst by guess)."""
    d = Path(out) / name
    plain, comp = d / 'routed.odb', d / 'routed.odb.zst'
    _sweep_stale_temps(d)
    if plain.exists() and not comp.exists():
        yield plain
        return
    if not comp.exists():
        yield None
        return
    if plain.exists():
        if plain_verified(d):
            yield plain
            return
        raise SystemExit(f'merge: tile {name}: both routed.odb and routed.odb.zst exist in {d} and routed.odb does not match {RECEIPT}; '
                         'remove the stale file by hand (the zst is not read silently)')
    if not zst_verified(d):
        raise SystemExit(f'merge: tile {name}: {comp} does not match {RECEIPT} (missing, wrong size or sha256)')
    fd, tmp = tempfile.mkstemp(prefix=f'.routed.{re.sub(r"[^A-Za-z0-9-]", "_", socket.gethostname())}.{os.getpid()}.', suffix='.odb', dir=d)
    os.close(fd)
    tmp = Path(tmp)
    try:
        r = subprocess.run(zstd_cmd() + ['-d', '-q', '-f', '-o', str(tmp), str(comp)], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f'merge: tile {name}: zstd -d {comp} failed rc {r.returncode}: {r.stderr.strip()[:300]}')
        if _sha256(tmp) != _receipt(d)['odb_sha256']:
            raise SystemExit(f'merge: tile {name}: {comp} decompresses to another sha256 than {RECEIPT} names')
        yield tmp
    finally:
        tmp.unlink(missing_ok=True)


def merge():
    """DRD_MERGE=T: the die checkpoint + every routed tile -> T/merged.odb; per-net connectivity -> T/connectivity.json"""
    import odb
    out = Path(os.environ['DRD_MERGE'])
    man = json.loads((out / 'tiles.json').read_text())
    pieces = collections.defaultdict(list)
    st = collections.Counter()
    done, missing = set(), []
    for name in man['tiles']:
        with routed_odb(out, name) as p:
            if p is None:
                missing.append(name)
                continue
            tdb = odb.dbDatabase.create()
            odb.read_db(tdb, str(p))
            tb = tdb.getChip().getBlock()
            for net in tb.getNets():
                if net.isSpecial():
                    continue
                ops = wire_ops(odb, net)
                if ops:
                    pieces[net.getName()].append(ops)
                    if any(o[0] == 'via' and not o[2] for o in ops):
                        st['block_via_nets'] += 1
            done.add(name)
            odb.dbDatabase.destroy(tdb)
    db = R.load_checkpoint(odb, man['ckpt'], man['clock_ndr'])
    block, tech = db.getChip().getBlock(), db.getTech()
    st['cells_moved'] = apply_moves(block, tile_moves(out, done))
    xs, ys = man['xs'], man['ys']
    dbu = man['dbu']
    for nm, axis, s, layer, t in json.loads((out / 'seams.json').read_text()):
        k = bisect.bisect_left((xs, ys)[axis], s)
        j = min(bisect.bisect_right((ys, xs)[axis], t) - 1, len((ys, xs)[axis]) - 2)
        a, b = ((k - 1, j), (k, j)) if axis == 0 else ((j, k - 1), (j, k))
        if f't{a[0]}_{a[1]}' in done and f't{b[0]}_{b[1]}' in done:
            lay = tech.findLayer(layer)
            net = block.findNet(nm)
            w = R.terminal_rule({layer: lay}, net, layer)[0]
            pieces[nm].append(seam_wire(layer, axis == 0, s, t, terminal_length(w, dbu)))
            st['seam_wires'] += 1
    for net in block.getNets():          # the checker refuses a net that has both global-route guides and wires
        for g in list(net.getGuides()):
            odb.dbGuide_destroy(g)
    for nm, pcs in pieces.items():
        net = block.findNet(nm)
        if net is None:
            st['tile_net_not_in_die'] += 1
            continue
        encode(odb, block, tech, net, pcs)
        st['nets_written'] += 1
    st.update({f'min_edge_{k}': v for k, v in R.fill_min_edges(odb, block).items()})   # min_edge.py
    # connectivity of every net whose pins all lie in routed tiles
    layers = {l.getName() for l in tech.getLayers() if l.getType() == 'ROUTING'}
    alll = tuple(f'M{i}' for i in range(1, int(R.top_layer(layers)[1:]) + 1))      # 14 layers on a stack14 die
    opens = []
    for net in block.getNets():
        if not routable(net):
            continue
        tp = [pin_boxes(it) for it in net.getITerms()] + [bterm_boxes(bt) for bt in net.getBTerms()]
        tp = [p for p in tp if p]
        tiles = {'t%d_%d' % tile_of((p[0][1][0] + p[0][1][2]) // 2, (p[0][1][1] + p[0][1][3]) // 2, xs, ys) for p in tp}
        if not tiles <= done:
            st['nets_outside_routed_tiles'] += 1
            continue
        st['nets_checked'] += 1
        shapes, grp = [], 0
        prev = None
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
            st['open_nets'] += 1
            if len(opens) < 200:
                opens.append(dict(net=net.getName(), parts=n, tiles=sorted(tiles)))
    # the seam check: different-net metal within 1 um of a seam between two merged tiles, widths as the database has
    # them (drt::check_drc reads ruled wires at the default width: 400-900 false Min Step per 0.36 mm2, README)
    sx = [xs[i] for i in range(1, len(xs) - 1) if any(f't{i - 1}_{j}' in done and f't{i}_{j}' in done for j in range(len(ys) - 1))]
    sy = [ys[j] for j in range(1, len(ys) - 1) if any(f't{i}_{j - 1}' in done and f't{i}_{j}' in done for i in range(len(xs) - 1))]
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
    st['seam_band_shapes'] = len(shapes)
    st['seam_spacing_violations'] = len(viol)
    (out / 'seam_check.json').write_text(json.dumps([dict(layer=v[0], gap_um=v[1] / dbu, a=v[2], b=v[3],
                                                          box_a_um=[c / dbu for c in v[4]]) for v in viol[:500]], indent=1))
    odb.write_db(db, str(out / 'merged.odb'))
    odb.write_def(block, str(out / 'merged.def'))
    (out / 'connectivity.json').write_text(json.dumps(dict(stats=dict(st), tiles_merged=len(done),
                                                           tiles_missing=missing, opens=opens), indent=1))
    print('DRD_MERGE_DONE', json.dumps(dict(st)), 'missing', len(missing), flush=True)


# ------------------------------------------------------------------------------------------------------------ host
STALL_RUNS, STALL_PCT = 3, 2.0


def drt_iteration_counts(log):
    """the violation count the router reports after each iteration, in order"""
    return [int(v) for v in re.findall(r'Number of violations = (\d+)', log)]


def stalled(counts, runs=STALL_RUNS, pct=STALL_PCT):
    """True when the last `runs` iterations in a row each improved the violation count by less than `pct` percent (no change or worse included);
    a count of 0 is finished, not stalled"""
    if len(counts) < runs + 1 or not counts[-1]:
        return False
    tail = counts[-(runs + 1):]
    return all(prev > 0 and (prev - cur) * 100.0 < pct * prev for prev, cur in zip(tail, tail[1:]))


def chunked_tcl(threads, top, iters, step, start, source):
    """drt.tcl that routes in chunks of `step` iterations and writes /work/ckpt.odb + ckpt.iter after each, so a tile that hits its time limit resumes from the last
    chunk (start > 0: `source` is the checkpoint).  UNMEASURED: whether detailed_route continues from the wires of a read checkpoint is not proven (switch --ckpt-iters, off by default)"""
    lines = [f'set_thread_count {threads}', f'read_db /work/{source}', f'set_routing_layers -signal M2-{top} -clock M2-{top}']
    end = start
    while end < iters:
        end = min(end + step, iters)
        lines.append(f'detailed_route -output_drc /work/drt_drc.rpt -verbose 1 -droute_end_iter {end}')
        if end < iters:
            lines += ['write_db /work/ckpt.odb.part', 'file rename -force /work/ckpt.odb.part /work/ckpt.odb',
                      f'set f [open /work/ckpt.iter w]; puts $f {end}; close $f']
    return '\n'.join(lines + ['write_db /work/routed.odb', 'puts OT_FLOW_DONE', ''])


IMAGE_PROBE = r"""source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
b=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
echo binary_sha256 $(sha256sum $b 2>/dev/null | cut -d' ' -f1)
echo env_sh_sha256 $(sha256sum /OpenROAD-flow-scripts/env.sh 2>/dev/null | cut -d' ' -f1)
p=/OpenROAD-flow-scripts/tools/install/OpenROAD/ot_patches
echo patch_set_sha256 $( [ -d "$p" ] && (cd $p && find . -type f | sort | xargs sha256sum | sha256sum | cut -d' ' -f1) )"""
# what a tile executes: from the IMAGE: the openroad binary, its patch set, env.sh; from the RUN DIRECTORY (not compared against the image): the tile's own drt.tcl
# and the tech / LEF it loads (they are inside region.odb, cut from the die checkpoint)
FROM_RUN_DIR = ('drt.tcl', 'region.odb (tech + LEF cut from the die checkpoint)')
CONTENT_KEYS = ('binary_sha256', 'patch_set_sha256', 'env_sh_sha256', 'label')


def image_id(image):
    """the id the local docker daemon gives this image name, '' when it has none (information only: hosts that build their top layers themselves differ)"""
    r = subprocess.run(['docker', 'image', 'inspect', '--format', '{{.Id}}', image], capture_output=True, text=True)
    return (getattr(r, 'stdout', '') or '').strip().replace('sha256:', '') if r.returncode == 0 else ''


def docker_probe(image):
    """{binary_sha256, patch_set_sha256, env_sh_sha256, label} read from the image on this host; a key is '' when it could not be read"""
    out = {k: '' for k in CONTENT_KEYS}
    r = subprocess.run(['docker', 'run', '--rm', image, 'bash', '-lc', IMAGE_PROBE], capture_output=True, text=True)
    for line in (getattr(r, 'stdout', '') or '').splitlines():
        k, _, v = line.partition(' ')
        if k in out:
            out[k] = v.strip()
    lab = subprocess.run(['docker', 'image', 'inspect', '--format', '{{index .Config.Labels "org.opentallas.openroad"}}', image], capture_output=True, text=True)
    out['label'] = (getattr(lab, 'stdout', '') or '').strip() if lab.returncode == 0 else ''
    return out


def image_content(image, probe=docker_probe, ident=image_id, cache_dir=None):
    """the content record of an image: the probe result plus the docker id (information only), read once per docker id on a host (cached in a file)"""
    iid = ident(image)
    cdir = Path(cache_dir or os.environ.get('OT_DRD_IMAGE_CACHE') or Path.home() / '.cache' / 'drd_image')
    cached = cdir / f'{iid}.json'
    if iid and cached.is_file():
        try:
            return json.loads(cached.read_text())
        except ValueError:
            pass
    rec = dict(probe(image), docker_id=iid)
    if iid and all(rec.get(k) for k in CONTENT_KEYS):
        cdir.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps(rec))
    return rec


def pin_image(a, planned, resolve=image_content):
    """every tile of one die route runs the same OpenROAD CONTENT: the planned binary / patch-set / env.sh hashes and label are compared with this host's image and a
    difference (or an unreadable value) refuses the host by name.  The docker id is not compared: one tag carries five ids on seven hosts (each built its top two
    layers), the bytes are the same.  A run planned without a content record keeps going unpinned"""
    if not planned or not any(planned.get(k) for k in CONTENT_KEYS):
        return a
    here = resolve(a.image)
    bad = [f'{k}: planned {planned.get(k)}, here {here.get(k) or "UNREADABLE"}' for k in CONTENT_KEYS
           if planned.get(k) and planned.get(k) != here.get(k)]
    if bad:
        raise ValueError(f'OpenROAD image content mismatch on image {a.image} (docker id {here.get("docker_id", "")[:12] or "absent"}): ' + '; '.join(bad)
                         + '; refusing to mix OpenROAD builds in one die route')
    return a


def docker(a, name, vols, cmd, mem, cpus, env=(), user=None):
    v = ' '.join(f'-v {x}' for x in vols)
    e = ' '.join(f'-e {x}' for x in env)
    u = f'--user {user} ' if user else ''
    return (f'docker run --rm --name {name} --cpus={cpus} --memory={mem}g {u}{e} {v} {a.image} bash -lc '
            f'"source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; {cmd}; rc=\\$?; chmod -R a+rwX /work; exit \\$rc"')


def tag(d):
    # grandparent (the run name) too: two runs on one host must not share a container name
    return re.sub(r'[^A-Za-z0-9_.-]', '_', f'tiles_{d.parent.parent.name}_{d.parent.name}_{d.name}')


def file_sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(8 * 1024**2), b''):
            digest.update(chunk)
    return digest.hexdigest()


def host_plan(a):
    out, ck = a.out.resolve(), a.ckpt.resolve()
    out.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    reuse = a.reuse_plan.resolve() if a.reuse_plan else None
    mounts = [f'{out}:/work', f'{ck.parent}:/ck:ro']
    ck_sha = file_sha256(ck)
    if reuse:
        if reuse == out:
            raise ValueError('Seam replay needs a fresh output directory')
        prior = json.loads((reuse / 'run.json').read_text())
        if (Path(prior['ckpt']).resolve() != ck or prior['gcell_um'] != a.gcell
                or prior.get('ckpt_sha256') != ck_sha):
            raise ValueError('Saved seam allocation has a different checkpoint or routing grid')
        saved_config = reuse / 'plan.json'
        if not saved_config.is_file():
            raise ValueError('Saved seam allocation requires the original plan.json allocator settings')
        saved_policy = json.loads(saved_config.read_text())
        for name in ('legacy_seams', 'thin_um'):
            if name not in saved_policy:
                raise ValueError(f'Saved seam allocation is missing allocator option {name}')
            if saved_policy[name] != getattr(a, name):
                raise ValueError(f'Saved seam allocation has a different allocator option {name}')
        mounts.append(f'{reuse}:/reuse:ro')
    for f in ('tiles.py', 'region_drt.py', 'drc_classify.py', 'min_edge.py'):
        (out / f).write_text((here / f).read_text())
    (out / 'plan.json').write_text(json.dumps(dict(
        ckpt='/ck/' + ck.name, out='/work', tile_um=a.tile_um, offset_um=a.offset_um, jobs=a.jobs, threads=a.threads,
        drt_iters=a.drt_iters, clock_ndr=a.clock_ndr, region=[float(v) for v in a.region.split(',')] if a.region else None,
        check_only=a.check_only, legacy_seams=a.legacy_seams, thin_um=a.thin_um,
        only_tiles=[t for t in getattr(a, 'only_tiles', '').split(',') if t] or None, cut_jobs=getattr(a, 'cut_jobs', 0),
        local_pin_obs=getattr(a, "local_pin_obs", False),
        reuse_plan='/reuse' if reuse else None)))
    content = image_content(a.image)
    if not all(content.get(k) for k in CONTENT_KEYS):
        print(f'DRD_WARN image {a.image}: could not read {[k for k in CONTENT_KEYS if not content.get(k)]}; this die route is only partly pinned', flush=True)
    (out / 'run.json').write_text(json.dumps(dict(ckpt=str(ck), ckpt_sha256=ck_sha, image=a.image, image_content=content, executed_from_run_dir=list(FROM_RUN_DIR), gcell_um=a.gcell)))
    cmd = docker(a, tag(out) + '_plan', mounts,
                 'cd /work && openroad -python -exit /work/tiles.py > /work/plan.log 2>&1', a.mem, a.jobs,
                 ('DRD_TILES=/work/plan.json', f'DRD_GCELL_UM={a.gcell}'),
                 user=f'{os.getuid()}:{os.getgid()}')
    sys.exit(subprocess.run(cmd, shell=True).returncode)


def run_watched(cmd, name, log, timeout_s, runs, pct, poll=20):
    """cmd with the old time limit; rc 'stalled' (container stopped) when drt.log shows `runs` iterations in a row under `pct` percent better.  -> (rc, counts)"""
    proc = subprocess.Popen(cmd, shell=True)
    t0 = time.time()
    while True:
        try:
            return proc.wait(timeout=poll), None
        except subprocess.TimeoutExpired:
            pass
        counts = drt_iteration_counts(log.read_text(errors='replace')) if log.exists() else []
        if stalled(counts, runs, pct):
            subprocess.run(f'docker stop {name} >/dev/null 2>&1', shell=True)
            proc.wait()
            return 'stalled', counts
        if time.time() - t0 > timeout_s:
            subprocess.run(f'docker stop {name} >/dev/null 2>&1', shell=True)
            proc.wait()
            return 'timeout', None


def route_tile(a, out, t):
    """one tile: up to 1 + retries attempts, each bounded; True when it finished.  Switches (all off by default, so a run without them is the old run):
    --stall-stop (a tile stops after --stall-iters iterations under --stall-pct percent better and is marked stalled.json with its remaining count, never clean),
    --ckpt-iters K (chunked route; a retry after a time limit resumes from the last checkpoint instead of region.odb)"""
    d = out / t
    ckpt_iters = getattr(a, 'ckpt_iters', 0) or 0
    if not ckpt_iters:
        (d / 'drt.tcl').write_text(re.sub(r'set_thread_count \d+', f'set_thread_count {a.threads}',
                                          (d / 'drt.tcl').read_text()))
    name = f'{tag(out)}_{t}'
    script = 'drt_run.tcl' if ckpt_iters else 'drt.tcl'
    cmd = docker(a, name, [f'{d}:/work'],
                 f'/usr/bin/time -v openroad -no_init -threads {a.threads} -exit /work/{script} > /work/drt.log 2>&1',
                 a.mem, a.threads)
    for attempt in range(a.retries + 1):
        if tile_done(d):
            break
        subprocess.run(f'docker rm -f {name} >/dev/null 2>&1', shell=True)     # a left-over of this very tile
        for f in ('routed.odb', 'routed.odb.zst', RECEIPT):        # a result that is not done is not kept, in either form
            (d / f).unlink(missing_ok=True)
        if ckpt_iters:
            done_it = int((d / 'ckpt.iter').read_text()) if (d / 'ckpt.iter').exists() and (d / 'ckpt.odb').exists() else 0
            top = re.search(r'-signal M2-(M\d+)', (d / 'drt.tcl').read_text()).group(1)
            iters = int(re.search(r'-droute_end_iter (\d+)', (d / 'drt.tcl').read_text()).group(1))
            (d / script).write_text(chunked_tcl(a.threads, top, iters, ckpt_iters, done_it, 'ckpt.odb' if done_it else 'region.odb'))
        stall = None
        if getattr(a, 'stall_stop', False):
            rc, stall = run_watched(cmd, name, d / 'drt.log', a.timeout_min * 60, a.stall_iters, a.stall_pct)
        else:
            try:
                rc = subprocess.run(cmd, shell=True, timeout=a.timeout_min * 60).returncode
            except subprocess.TimeoutExpired:
                subprocess.run(f'docker stop {name} >/dev/null 2>&1', shell=True)
                rc = 'timeout'
        print(time.strftime('%F %T'), t, 'attempt', attempt, 'rc', rc, 'done', tile_done(d), flush=True)
        if rc == 'stalled':
            (d / 'stalled.json').write_text(json.dumps(dict(remaining=stall[-1], counts=stall, runs=a.stall_iters, pct=a.stall_pct)))
            break
    return tile_done(d)


RESULTS = ('routed.odb', 'routed.odb.zst', RECEIPT, 'drt.log', 'drt_drc.rpt', 'stalled.json', 'ckpt.odb', 'ckpt.iter')


def host_work(a):
    """route tiles of one shared queue: any number of hosts, the tile directories on `--master` host at the same path.
    A tile is claimed by creating claims/<tile>.<attempt> there (atomic); finished results are pushed back and
    claims/<tile>.done made.  Restarting a worker is safe; claims of a killed worker are freed by `--reclaim`."""
    out = a.dir.resolve()
    here = socket.gethostname()

    def m(cmd, **kw):                                  # a command on the master
        if a.master:
            return subprocess.run(['ssh', '-n', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', a.master, cmd],
                                  capture_output=True, text=True, **kw)
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)

    def sync(src, dst):
        for _ in range(3):
            if subprocess.run(['rsync', '-a', '--timeout=300', '-e', 'ssh -o BatchMode=yes', src, dst]).returncode == 0:
                return True
            time.sleep(30)
        return False
    man = json.loads(m(f'cat {out}/tiles.json').stdout)
    run = m(f'cat {out}/run.json')
    pin_image(a, json.loads(run.stdout).get('image_content') if run.returncode == 0 and run.stdout.strip() else None)
    m(f'mkdir -p {out}/claims')
    if a.reclaim:
        r = m(f'cd {out}/claims && for f in *.[0-9]; do t=${{f%.*}}; [ -e $t.done ] || echo $f; done').stdout.split()
        for f in r:
            m(f'rmdir {out}/claims/{f}')
        print('reclaimed', len(r))
    eligible = set(man['tiles'])
    if a.only:
        requested = set(a.only.split(','))
        if not requested <= eligible:
            raise ValueError(f'Unknown planned tiles: {sorted(requested - eligible)}')
        eligible = requested
    order = m(f'cd {out} && ls -S t*/region.odb').stdout.split()
    order = [p.split('/')[0] for p in order if p.split('/')[0] in eligible]  # heaviest first
    stats = collections.Counter()

    def one(job):
        attempt, t = job
        if (out / 'STOP').exists():
            return
        if m(f'[ ! -e {out}/claims/{t}.done ] && mkdir {out}/claims/{t}.{attempt}').returncode:
            return
        m(f'echo {here} > {out}/claims/{t}.{attempt}/host')
        d = out / t
        if a.master:
            d.mkdir(parents=True, exist_ok=True)
            if not (sync(f'{a.master}:{d}/region.odb', f'{d}/') and sync(f'{a.master}:{d}/drt.tcl', f'{d}/')):
                m(f'rm -f {out}/claims/{t}.{attempt}/host && rmdir {out}/claims/{t}.{attempt}')
                stats['fetch_failed'] += 1
                return
        ok = route_tile(a, out, t)
        if a.master:
            files = [str(d / f) for f in RESULTS if (d / f).exists()]
            pushed = all(sync(f, f'{a.master}:{d}/') for f in files)
            if pushed:
                for f in ('region.odb', 'routed.odb'):         # this host's copies; the master holds them
                    if (d / f).exists():
                        (d / f).unlink()
            ok = ok and pushed
        if ok:
            m(f'touch {out}/claims/{t}.done')
        stats['done' if ok else 'failed'] += 1
        print(time.strftime('%F %T'), 'host', here, t, 'ok' if ok else 'FAILED', dict(stats), flush=True)
    from concurrent.futures import ThreadPoolExecutor
    for attempt in range(a.attempts):
        with ThreadPoolExecutor(a.jobs) as ex:
            list(ex.map(one, [(attempt, t) for t in order]))
    print('DRD_WORK_DONE', here, dict(stats))
    sys.exit(1 if stats['failed'] else 0)


def host_route(a):
    out = a.dir.resolve()
    man = json.loads((out / 'tiles.json').read_text())
    pin_image(a, json.loads((out / 'run.json').read_text()).get('image_content') if (out / 'run.json').exists() else None)
    todo = [t for t in shard_tiles(man['tiles'], a.shard) if not tile_done(out / t)]
    if a.only:
        todo = [t for t in a.only.split(',') if not tile_done(out / t)]
    from concurrent.futures import ThreadPoolExecutor

    def one(t):
        return 0 if route_tile(a, out, t) else 1
    with ThreadPoolExecutor(a.jobs) as ex:
        bad = sum(bool(r) for r in ex.map(one, todo))
    print('DRD_ROUTE_DONE tiles', len(todo), 'failed', bad)
    sys.exit(1 if bad else 0)


def host_merge(a):
    out = a.dir.resolve()
    run = json.loads((out / 'run.json').read_text())
    pin_image(a, run.get('image_content'))
    ck = Path(run['ckpt'])
    vols, env = [f'{out}:/work', f'{ck.parent}:/ck:ro'], ['DRD_MERGE=/work']
    zs = shutil.which('zstd')
    if any(out.glob('t*/routed.odb.zst')) and not zs:
        raise SystemExit(f'merge: {out} has routed.odb.zst tiles and zstd is not on this host; install zstd or merge on a host that has it')
    if zs and any(out.glob('t*/routed.odb.zst')):          # the image has no zstd: the host's binary runs on the host's loader and libraries
        vols += [f'{os.path.realpath(zs)}:{HOST_ZSTD}/zstd:ro', f'/lib/x86_64-linux-gnu:{HOST_ZSTD}/lib:ro']
        env.append(f"'OT_ZSTD={HOST_ZSTD}/lib/ld-linux-x86-64.so.2 --library-path {HOST_ZSTD}/lib {HOST_ZSTD}/zstd'")
    cmd = docker(a, tag(out) + '_merge', vols,
                 'cd /work && openroad -python -exit /work/tiles.py > /work/merge.log 2>&1', a.mem, a.threads, tuple(env))
    sys.exit(subprocess.run(cmd, shell=True).returncode)


def shard_tiles(tiles, spec):
    """tiles of 'K/N' or 'K1,K2,../N': every Nth tile from each K"""
    ks, n = spec.split('/')
    ks = {int(k) for k in ks.split(',')}
    return [t for i, t in enumerate(tiles) if i % int(n) in ks]


def tile_done(d):
    log = d / 'drt.log'
    return ((d / 'routed.odb').exists() or zst_verified(d)) and log.exists() and \
        bool(re.search(r'(?m)^OT_FLOW_DONE$', log.read_text(errors='replace')))


def tile_result(d):
    log = (d / 'drt.log').read_text(errors='replace') if (d / 'drt.log').exists() else ''
    el = re.search(r'Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)', log)
    rss = re.search(r'Maximum resident set size \(kbytes\): (\d+)', log)
    cpu = [float(v) for v in re.findall(r'(?:User|System) time \(seconds\): ([\d.]+)', log)]
    wl = re.findall(r'Total wire length = (\d+) um', log)
    stall = json.loads((d / 'stalled.json').read_text()) if (d / 'stalled.json').exists() and not tile_done(d) else None
    return dict(done=tile_done(d), stalled=stall and stall['remaining'], cpu_s=sum(cpu) if cpu else None, wl_um=int(wl[-1]) if wl else None,
                drc=sum(R.drc_classes(d / 'drt_drc.rpt').values()) if (d / 'drt_drc.rpt').exists() else None,
                wall=el.group(1) if el else None, rss_gb=round(int(rss.group(1)) / 1e6, 1) if rss else None)


def report(a):
    out = a.dir.resolve()
    man = json.loads((out / 'tiles.json').read_text())
    tiles = {t: tile_result(out / t) for t in man['tiles']}
    conn = json.loads((out / 'connectivity.json').read_text()) if (out / 'connectivity.json').exists() else None
    done = [r for r in tiles.values() if r['done']]
    rep = dict(seam_plan=man['stats'], tiles=len(tiles), cut_failed=man.get('cut_failed'), routed=len(done),
               tile_drc_total=sum(r['drc'] or 0 for r in done),
               tiles_with_drc={t: r['drc'] for t, r in tiles.items() if r['done'] and r['drc']},
               not_routed=[t for t, r in tiles.items() if not r['done']],
               stalled={t: r['stalled'] for t, r in tiles.items() if r.get('stalled') is not None},     # tile -> violations left when it was stopped; never clean
               peak_tile_rss_gb=max((r['rss_gb'] or 0 for r in done), default=None),
               tile_core_hours=round(sum(r['cpu_s'] or 0 for r in done) / 3600, 1),
               tile_wirelength_um=sum(r['wl_um'] or 0 for r in done),
               connectivity=conn and dict(conn['stats'], tiles_missing=len(conn['tiles_missing'])),
               checks='tile DRC = the router reports; stitching = per-net connectivity + seam spacing on merged metal; '
                      'no full-rule check of the merged die')
    rep['clean'] = bool(len(done) == len(tiles) and not rep['tile_drc_total'] and conn and not conn['tiles_missing']
                        and not conn['stats'].get('open_nets') and not man['stats'].get('seam_without_track')
                        and conn['stats'].get('seam_spacing_violations') == 0)
    (out / 'report.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))


def main(argv=None):
    if os.environ.get('DRD_TILES'):
        return plan()
    if os.environ.get('DRD_MERGE'):
        return merge()
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--ckpt', type=Path, required=True, help='die GRT checkpoint (ckpt_grt.odb)')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--tile-um', type=float, default=600)
    p.add_argument('--offset-um', type=float, default=5.4, help='seam shift off the die GRT gcell edges (half a gcell)')
    p.add_argument('--region', default='', help='x0,y0,x1,y1 (um): cut only the tiles touching it')
    p.add_argument('--cut-jobs', type=int, default=0, help='forked tile cuts at the same time (default: --jobs); --jobs also sets the container cpu limit that the obstruction read uses, so a slow cut-pool needs this flag, not a small --jobs')
    p.add_argument('--only-tiles', default='', help='comma list (t3_4,t5_6): cut exactly these tiles of the plan (a name not in the plan is an error)')
    p.add_argument('--local-pin-obs', action='store_true',
                   help='preserve M4-M7 obstructions outside 96 nm access windows around each clipped macro pin')
    p.add_argument('--jobs', type=int, default=16, help='tiles cut in parallel')
    p.add_argument('--threads', type=int, default=8, help='router threads written into drt.tcl')
    p.add_argument('--drt-iters', type=int, default=12)
    p.add_argument('--gcell', type=float, default=1.35, help='router gcell (um); README table')
    p.add_argument('--check-only', action='store_true', help='plan the seams only and write thin_crossings.json '
                   '(class THIN-SEAM-GUIDE: terminals whose guide reaches < --thin-um to a side of the seam); no tiles are cut')
    p.add_argument('--reuse-plan', type=Path, help='cut using an existing allocation from the exact checkpoint')
    p.add_argument('--legacy-seams', action='store_true', help='old crossing order (count the class a plan would have)')
    p.add_argument('--thin-um', type=float, default=THIN_UM)
    p.add_argument('--clock-ndr', default='footprint', help=R.NDR_HELP)
    r = sub.add_parser('route')
    r.add_argument('--dir', type=Path, required=True)
    r.add_argument('--jobs', type=int, default=4)
    r.add_argument('--shard', default='0/1', help='K/N or K1,K2/N: this host routes every Nth tile starting at K')
    r.add_argument('--only', default='', help='comma list of tiles (memory check)')
    r.add_argument('--retries', type=int, default=1, help='more attempts for a tile that does not finish')
    r.add_argument('--timeout-min', type=int, default=120, help='one attempt of one tile')
    w = sub.add_parser('work')
    w.add_argument('--dir', type=Path, required=True)
    w.add_argument('--master', default='', help='ssh host that holds the tile directories (empty: this host)')
    w.add_argument('--only', default='', help='comma-separated ready cohort in the shared claim queue')
    w.add_argument('--jobs', type=int, default=4)
    w.add_argument('--attempts', type=int, default=2, help='passes over the queue (a failed tile is claimed again)')
    w.add_argument('--retries', type=int, default=0)
    w.add_argument('--timeout-min', type=int, default=120)
    w.add_argument('--reclaim', action='store_true', help='first free the claims that never finished (no worker running)')
    m = sub.add_parser('merge')
    m.add_argument('--dir', type=Path, required=True)
    sub.add_parser('report').add_argument('--dir', type=Path, required=True)
    sub.add_parser('compress').add_argument('--dir', type=Path, required=True, help='ONE tile dir: routed.odb -> routed.odb.zst + receipt')
    for q in (r, w):
        q.add_argument('--stall-stop', action='store_true', help='stop a tile after --stall-iters iterations in a row under --stall-pct percent better; '
                       'it is marked stalled.json with its remaining count and never counts as clean (default off)')
        q.add_argument('--stall-iters', type=int, default=STALL_RUNS)
        q.add_argument('--stall-pct', type=float, default=STALL_PCT)
        q.add_argument('--ckpt-iters', type=int, default=0, help='route in chunks of K iterations with a checkpoint after each; a retry resumes from it (default 0: off; '
                       'UNMEASURED that detailed_route continues from a read checkpoint)')
    for q, mem, th in ((p, 128, None), (r, 24, 8), (w, 16, 4), (m, 128, 8)):
        q.add_argument('--mem', type=int, default=mem)
        q.add_argument('--image', default='openroad/orfs:latest')
        if th:
            q.add_argument('--threads', type=int, default=th)
    a = ap.parse_args(argv)
    {'plan': host_plan, 'route': host_route, 'work': host_work, 'merge': host_merge, 'report': report,
     'compress': lambda a: print(json.dumps(compress_tile(a.dir)))}[a.cmd](a)


if __name__ == '__main__':
    main()
