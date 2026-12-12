"""tile_patch_fold: fold a router min-area / end-of-line PATCH rectangle of a net's wire into the wire's own end
extension, so the metal is one wire shape instead of a separate narrow rectangle (standalone check_drc reports a
Min Width marker on the patch on thick clock layers: t24_19 ck_rn20696_0 M12, DIE-QC 12-12).  Same metal, same net,
same connectivity: the patch box is exactly covered by the extended wire end.

usage (openroad -python):  tile_patch_fold.py DB_IN.odb DB_OUT.odb NET [NET ...]   (DB_IN is never written)
Pure part: fold_patches(ops, half_width) works on band_wire_combine.wire_ops lists."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def fold_patches(ops, half_width):
    """ops as band_wire_combine.wire_ops returns them ('path'/'pt'/'ptx'/'via'/'rect' ...); half_width(layer) = half the
    wire width on the layer.  A 'rect' (dx0, dy0, dx1, dy1 relative to the last point) that is the straight prolongation
    of the wire end at that point (same half width across, extends away from the segment) is dropped and the point gets
    that extension.  -> (new_ops, n_folded).  Anything else is left untouched."""
    ops = list(ops)
    out, folded = [], 0
    layer, last = None, None            # last = index in `out` of the last point of the current path
    pts = []                            # indices in `out` of the points of the current path
    for o in ops:
        k = o[0]
        if k in ('path', 'short', 'vwire', 'junction'):
            layer, last, pts = o[1], None, []
        if k == 'rect' and last is not None and len(pts) >= 1:
            dx0, dy0, dx1, dy1 = o[1:5]
            p = out[last]
            px, py = p[1], p[2]
            hw = half_width(layer)
            ref = pts.index(last)
            nb = None
            if ref == len(pts) - 1 and ref > 0:
                nb = out[pts[ref - 1]]
            elif ref == 0 and len(pts) > 1:
                nb = out[pts[1]]          # only valid while the path still has its later points: handled below
            ext = None
            if len(pts) == 1 and p[0] == 'pt':
                # single-point path (a via landing) with a patch: the patch becomes a short wire segment whose end caps
                # (half width) reproduce exactly the patch box, so the metal is one wire shape
                new_pt = None
                if dy0 == -hw and dy1 == hw and dx1 == 0 and -dx0 >= hw:
                    new_pt = (px + dx0 + hw, py)
                elif dy0 == -hw and dy1 == hw and dx0 == 0 and dx1 >= hw:
                    new_pt = (px + dx1 - hw, py)
                elif dx0 == -hw and dx1 == hw and dy1 == 0 and -dy0 >= hw:
                    new_pt = (px, py + dy0 + hw)
                elif dx0 == -hw and dx1 == hw and dy0 == 0 and dy1 >= hw:
                    new_pt = (px, py + dy1 - hw)
                if new_pt is not None:
                    jid = -(100000 + folded)
                    out.append(('pt', new_pt[0], new_pt[1], jid))
                    folded += 1
                    continue
            if nb is not None and p[0] == 'pt':
                if nb[2] == py and dy0 == -hw and dy1 == hw:                       # horizontal segment
                    if dx1 == 0 and dx0 < 0 and nb[1] > px:
                        ext = -dx0
                    elif dx0 == 0 and dx1 > 0 and nb[1] < px:
                        ext = dx1
                elif nb[1] == px and dx0 == -hw and dx1 == hw:                     # vertical segment
                    if dy1 == 0 and dy0 < 0 and nb[2] > py:
                        ext = -dy0
                    elif dy0 == 0 and dy1 > 0 and nb[2] < py:
                        ext = dy1
            if ext is not None:
                out[last] = ('ptx', px, py, ext, p[3])
                folded += 1
                continue
        out.append(o)
        if k in ('pt', 'ptx'):
            last = len(out) - 1
            pts.append(last)
    return out, folded


def cmd_fold(a):
    import odb
    import band_wire_combine as C
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'die_region_drt'))
    sys.path.insert(0, '/w')
    import region_drt as R
    db = odb.dbDatabase.create()
    odb.read_db(db, a[0])
    blk, tech = db.getChip().getBlock(), db.getTech()
    layers = tuple('M%d' % i for i in range(1, 14))
    rep = []
    names = a[2:]
    if names == ['@clock']:               # every clock net (ck_*) whose wire carries at least one patch rectangle
        names = [n.getName() for n in blk.getNets() if n.getName().startswith('ck_') and n.getWire() is not None
                 and any(o[0] == 'rect' for o in C.wire_ops(odb, n))]
    for nm in names:
        net = blk.findNet(nm)
        ops = C.wire_ops(odb, net)
        ndr = net.getNonDefaultRule()
        new, n = fold_patches(ops, lambda ln: (ndr.getLayerRule(tech.findLayer(ln)).getWidth() if ndr is not None and ndr.getLayerRule(tech.findLayer(ln)) is not None
                                              else tech.findLayer(ln).getWidth()) // 2)
        before = list(R.wire_shapes(odb, net, layers))
        if n:
            odb.dbWire.destroy(net.getWire())
            C.encode(odb, blk, tech, net, [new])
        after = list(R.wire_shapes(odb, net, layers))
        pb = [s for s in before if s[2] == 'patch']
        pa = [s for s in after if s[2] == 'patch']
        covered = all(any(s[0] == p[0] and s[1][0] <= p[1][0] and s[1][1] <= p[1][1] and s[1][2] >= p[1][2] and s[1][3] >= p[1][3]
                          for s in after if s[2] == 'wire') for p in pb if p not in pa)
        rep.append(dict(net=nm, folded=n, patches_before=len(pb), patches_after=len(pa), removed_patches_covered_by_wire=covered,
                        shapes_before=len(before), shapes_after=len(after)))
    odb.write_db(db, a[1])
    print('FOLD_DONE nets', len(rep), 'folded', sum(r['folded'] for r in rep), 'patches_before', sum(r['patches_before'] for r in rep),
          'patches_after', sum(r['patches_after'] for r in rep), 'uncovered', sum(1 for r in rep if not r['removed_patches_covered_by_wire']))
    print('FOLD_ROWS', json.dumps(rep))


if __name__ == '__main__':
    cmd_fold(sys.argv[1:])
