"""tile_minstep_neck: raise the end extension of M11 wire ends whose 'neck' above a wider via pad is shorter than the layer MINSTEP
(stack13.lef M11 MINSTEP 0.062 um; t26_17 ck_rn47816_0: pad top 10358.390, wire end 10358.433 = 43 nm neck; end extension 31 -> 51 nm
cleared the standalone Min Step marker, DIE-QC 12-12).  Only the end extension of the wire point changes (same net, same path, no new
shape); nothing else is touched.

usage (openroad -python): tile_minstep_neck.py DB_IN DB_OUT [NET ...|@clock]    (DB_IN is never written)
Pure part: fix_ends(points, ext_of, hw, pads, minstep, margin) -> {point index: new ext}."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MINSTEP = 62
MARGIN = 1


def fix_ends(pts, exts, hw, pads, minstep=MINSTEP, margin=MARGIN):
    """pts = [(x, y)] of one vertical M11 path (>= 2 points), exts = current end extensions per point (None = hw), pads =
    [(x0, y0, x1, y1)] M11 via boxes of the net wider than the wire.  An end whose wire box overshoots a pad edge by 0 < neck < minstep
    gets ext += minstep - neck + margin.  -> {index: new_ext}"""
    out = {}
    if len(pts) < 2 or any(p[0] != pts[0][0] for p in pts):
        return out
    ys = [p[1] for p in pts]
    for idx, direction in ((len(pts) - 1, 1 if ys[-1] >= ys[-2] else -1), (0, -1 if ys[1] >= ys[0] else 1)):
        x, y = pts[idx]
        e = exts[idx] if exts[idx] is not None else hw
        for x0, y0, x1, y1 in pads:
            if not (x0 <= x - hw and x + hw <= x1) or (x1 - x0) <= 2 * hw:
                continue
            if direction > 0:
                top = y + e
                neck = top - y1
                if y0 < y1 <= top and 0 < neck < minstep and y1 > min(ys) - hw:
                    out[idx] = max(out.get(idx, e), e + minstep - neck + margin)
            else:
                bot = y - e
                neck = y0 - bot
                if bot <= y0 < y1 and 0 < neck < minstep and y0 < max(ys) + hw:
                    out[idx] = max(out.get(idx, e), e + minstep - neck + margin)
    return out


def cmd_fix(a):
    import odb
    import band_wire_combine as C
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'die_region_drt'))
    sys.path.insert(0, '/w')
    import region_drt as R
    db = odb.dbDatabase.create()
    odb.read_db(db, a[0])
    blk, tech = db.getChip().getBlock(), db.getTech()
    lay = tech.findLayer('M11')
    hw = lay.getWidth() // 2
    names = a[2:]
    if names == ['@clock']:
        names = [n.getName() for n in blk.getNets() if n.getName().startswith('ck_') and n.getWire() is not None]
    changed = []
    for nm in names:
        net = blk.findNet(nm)
        pads = [box for ln, box, kind, _ in R.wire_shapes(odb, net, ('M11',)) if kind == 'via' and box[2] - box[0] > 2 * hw]
        if not pads:
            continue
        ops = C.wire_ops(odb, net)
        # split into M11 paths
        newops, k, did = list(ops), 0, 0
        i = 0
        while i < len(newops):
            o = newops[i]
            if o[0] in ('path', 'junction') and o[1] == 'M11':
                j = i + 1
                idxs = []
                while j < len(newops) and newops[j][0] in ('pt', 'ptx', 'rule'):
                    if newops[j][0] in ('pt', 'ptx'):
                        idxs.append(j)
                    j += 1
                pts = [(newops[q][1], newops[q][2]) for q in idxs]
                exts = [newops[q][3] if newops[q][0] == 'ptx' else None for q in idxs]
                for pi, ne in fix_ends(pts, exts, hw, pads).items():
                    q = idxs[pi]
                    p = newops[q]
                    jid = p[4] if p[0] == 'ptx' else p[3]
                    newops[q] = ('ptx', p[1], p[2], ne, jid)
                    changed.append(dict(net=nm, x=p[1], y=p[2], ext_before=exts[pi] if exts[pi] is not None else hw, ext_after=ne))
                    did += 1
                i = j
                continue
            i += 1
        if did:
            odb.dbWire.destroy(net.getWire())
            C.encode(odb, blk, tech, net, [newops])
    odb.write_db(db, a[1])
    print('NECK_DONE nets_scanned', len(names), 'ends_changed', len(changed))
    print('NECK_ROWS', json.dumps(changed))


if __name__ == '__main__':
    cmd_fix(sys.argv[1:])
