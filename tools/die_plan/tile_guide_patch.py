"""tile_guide_patch: give the signal/clock nets of a tile region database that have two or more terminals but NO route
guide a guide, so the tile's detailed router routes them (cause of the combined-die clock opens: QC-CLOCK-GAPS2 12-12,
398 of 441 open nets are nets whose tile db holds the seam terminal and the die bterm but 0 guides and 0 wire).

usage (openroad -python):
  tile_guide_patch.py patch REGION.odb OUT.odb [--pad-gcells N]   writes OUT.odb (REGION.odb is read only)
  tile_guide_patch.py check TILE.odb OUT.json                      per-net terminals / guides / wire shapes / opens
Pure part (no odb): guide_rects(), count_components() via band_wire_combine / clock_open_gaps.  Guides: one box per
layer M8..top terminal layer covering the terminal bounding box padded by N gcells (default 2)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
GUIDE_LAYERS = ('M8', 'M9', 'M10')


def guide_rects(term_boxes, gcell, pad_gcells=2, die=None, layers=GUIDE_LAYERS):
    """term_boxes = [(layer, (x0, y0, x1, y1))] -> [(layer, (x0, y0, x1, y1))] guide boxes: the terminal bbox padded
    pad_gcells * gcell on every side, clipped to die, on every layer of `layers` and on the terminal layers above M10"""
    xs0 = min(b[0] for _, b in term_boxes)
    ys0 = min(b[1] for _, b in term_boxes)
    xs1 = max(b[2] for _, b in term_boxes)
    ys1 = max(b[3] for _, b in term_boxes)
    p = pad_gcells * gcell
    box = [xs0 - p, ys0 - p, xs1 + p, ys1 + p]
    if die is not None:
        box = [max(box[0], die[0]), max(box[1], die[1]), min(box[2], die[2]), min(box[3], die[3])]
    lays = list(layers)
    for ln, _ in term_boxes:
        if ln not in lays and int(ln[1:]) > int(layers[-1][1:]):
            lays.append(ln)
    return [(ln, tuple(box)) for ln in lays]


def _terms(net, C):
    tp, nm = [], []
    for it in net.getITerms():
        p = C.pin_boxes(it)
        if p:
            tp.append(p)
            nm.append(it.getInst().getName() + '/' + it.getMTerm().getName())
    for bt in net.getBTerms():
        p = C.bterm_boxes(bt)
        if p:
            tp.append(p)
            nm.append(bt.getName())
    return tp, nm


def cmd_patch(a):
    import odb
    import band_wire_combine as C
    pad = int(a[a.index('--pad-gcells') + 1]) if '--pad-gcells' in a else 2
    db = odb.dbDatabase.create()
    odb.read_db(db, a[0])
    blk, tech = db.getChip().getBlock(), db.getTech()
    die = blk.getDieArea()
    dieb = (die.xMin(), die.yMin(), die.xMax(), die.yMax())
    gcell = 2160
    done = []
    for net in blk.getNets():
        if net.getSigType() in ('POWER', 'GROUND') or net.isSpecial() or net.isConnectedByAbutment():
            continue
        if list(net.getGuides()):
            continue
        tp, nm = _terms(net, C)
        if len(tp) < 2:
            continue
        flat = [(ln, b) for p in tp for ln, b in p]
        for ln, b in guide_rects(flat, gcell, pad, dieb):
            lay = tech.findLayer(ln)
            r = odb.Rect(*b)
            try:
                odb.dbGuide.create(net, lay, lay, r, False)
            except Exception:
                odb.dbGuide.create(net, lay, lay, r)
        done.append(dict(net=net.getName(), terms=nm))
    odb.write_db(db, a[1])
    print('PATCH_DONE', len(done), json.dumps(done)[:2000])


def cmd_check(a):
    import odb
    import band_wire_combine as C
    import clock_open_gaps as G
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'die_region_drt'))
    sys.path.insert(0, '/w')
    import region_drt as R
    db = odb.dbDatabase.create()
    odb.read_db(db, a[0])
    blk = db.getChip().getBlock()
    layers = tuple('M%d' % i for i in range(1, 14))
    out, opens = [], 0
    for net in blk.getNets():
        if net.getSigType() in ('POWER', 'GROUND') or net.isSpecial() or net.isConnectedByAbutment():
            continue
        tp, nm = _terms(net, C)
        if len(tp) < 2:
            continue
        shapes, _, _ = G.net_geometry(odb, R, C, net, layers)
        n = len(G.build_components(shapes, tp))
        parts = len([c for c in G.build_components(shapes, tp) if c['terms']])
        if parts > 1 or not list(net.getGuides()):
            out.append(dict(net=net.getName(), parts=parts, shapes=len(shapes), guides=len(list(net.getGuides()))))
        opens += parts > 1
    json.dump(dict(open_nets=opens, rows=out), open(a[1], 'w'))
    print('CHECK_DONE open_nets', opens, 'listed', len(out))


def screen_net(guides, wire_len, n_terms):
    """a net the patch would repair: 2+ terminals, no guide, and no routed wire"""
    return n_terms >= 2 and guides == 0 and wire_len == 0


def cmd_screen(a):
    """screen A_DIR OUT.json TILE...  read-only: per tile the nets that need a guide (input = region.odb else routed.odb)"""
    import odb
    import band_wire_combine as C
    out = {}
    for t in a[2:]:
        p = os.path.join(a[0], t, 'region.odb')
        if not os.path.exists(p):
            p = os.path.join(a[0], t, 'routed.odb')
        db = odb.dbDatabase.create()
        odb.read_db(db, p)
        blk = db.getChip().getBlock()
        need = []
        for net in blk.getNets():
            if net.getSigType() in ('POWER', 'GROUND') or net.isSpecial() or net.isConnectedByAbutment():
                continue
            tp, _ = _terms(net, C)
            w = net.getWire()
            if screen_net(len(list(net.getGuides())), w.length() if w is not None else 0, len(tp)):
                need.append(net.getName())
        out[t] = need
        odb.dbDatabase.destroy(db)
        json.dump(out, open(a[1], 'w'))
        print('SCREEN', t, len(need), flush=True)
    print('SCREEN_DONE', len(out))


if __name__ == '__main__':
    {'patch': cmd_patch, 'check': cmd_check, 'screen': cmd_screen}[sys.argv[1]](sys.argv[2:])
