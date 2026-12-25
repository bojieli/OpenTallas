# Post-route nudge of a net's wire that abuts a tile obstruction (the M8 edge class: a via enclosure / segment of a FIXED ck/landing wire overlaps the edge of a
# block-cover strip by a few nm, router and check_drc report a Short).  Per DRC marker on LAYER, every wire shape of the net on that layer that overlaps an
# obstruction of the same layer is moved away from it by (penetration + CLEAR_NM) along the axis of least penetration: all path points at the shape's point move,
# and the straight segments perpendicular to the move pull their other end along, so the wire stays Manhattan.  The net's dbWire is re-encoded; nothing else changes.
# The caller re-runs check_drc and the ODB short scan on OUT and keeps it only if no new marker appeared.
# Env: IN OUT RPT (report with markers) [LAYER=M8] [CLEAR_NM=1] [MAX_NM=40: skip moves larger than this]
import os, re, sys


def away_shift(shape, obs, clear):
    """(dx, dy) that moves `shape` (x0,y0,x1,y1) out of its overlap with `obs` by `clear`, along the axis of least penetration; (0, 0) when they do not overlap."""
    px = min(shape[2], obs[2]) - max(shape[0], obs[0]); py = min(shape[3], obs[3]) - max(shape[1], obs[1])
    if px <= 0 or py <= 0: return (0, 0)
    if py <= px:
        return (0, (py + clear) if (shape[1] + shape[3]) > (obs[1] + obs[3]) else -(py + clear))
    return ((px + clear) if (shape[0] + shape[2]) > (obs[0] + obs[2]) else -(px + clear), 0)


def moved_points(segments, start, d):
    """Set of points that move by d = (dx, dy) with `start`: closure over straight `segments` ((p, q) point pairs) perpendicular to the move (a horizontal run moves
    with a vertical shift), so the run stays straight; runs parallel to the move just stretch."""
    perp = (lambda p, q: p[1] == q[1]) if d[1] else (lambda p, q: p[0] == q[0])
    s = {start}; ch = True
    while ch:
        ch = False
        for p, q in segments:
            if perp(p, q) and (p in s) != (q in s): s.add(p); s.add(q); ch = True
    return s


def shift_ops(ops, moved, d):
    """ops: [(kind, data)] of a decoded wire, kind in PATH/POINT/POINT_EXT/TECH_VIA; every point in `moved` shifts by d."""
    out = []
    for k, v in ops:
        if k == "POINT" and (v[0], v[1]) in moved: v = (v[0] + d[0], v[1] + d[1])
        elif k == "POINT_EXT" and (v[0], v[1]) in moved: v = (v[0] + d[0], v[1] + d[1], v[2])
        out.append((k, v))
    return out


def straight_segments(ops):
    """Consecutive POINT pairs of one PATH that are horizontal or vertical."""
    segs, prev = [], None
    for k, v in ops:
        if k == "PATH": prev = None
        elif k in ("POINT", "POINT_EXT"):
            p = (v[0], v[1])
            if prev is not None and p != prev and (p[0] == prev[0] or p[1] == prev[1]): segs.append((prev, p))
            prev = p
    return segs


def markers(text, layer):
    out = []
    for rec in text.split("violation type")[1:]:
        m = re.search(r"bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\) on Layer (\w+)", rec)
        if m and m.group(5) == layer: out.append(tuple(int(round(float(v) * 1000)) for v in m.groups()[:4]))
    return out


def main():
    import odb
    db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); blk = db.getChip().getBlock(); k = 1000.0 / blk.getDbUnitsPerMicron()
    layer = os.environ.get("LAYER", "M8"); clear = int(os.environ.get("CLEAR_NM", "1")); mx = int(os.environ.get("MAX_NM", "40"))
    mk = [tuple(int(v / k) for v in m) for m in markers(open(os.environ["RPT"]).read(), layer)]
    obs = [(b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in (o.getBBox() for o in blk.getObstructions()) if b.getTechLayer().getName() == layer]
    names = {getattr(odb.dbWireDecoder, n): n for n in "PATH JUNCTION SHORT VWIRE POINT POINT_EXT VIA TECH_VIA ITERM BTERM RULE RECT END_DECODE".split()}
    path, ps, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr()
    done = skipped = unfixed = 0
    for net in blk.getNets():
        w = net.getWire()
        if w is None: continue
        todo = []
        itr.begin(w)
        while itr.getNextPath(path):
            while itr.getNextShape(ps):
                sh = ps.shape; b = sh.getBox(); box = (b.xMin(), b.yMin(), b.xMax(), b.yMax())
                ok = (layer in (sh.getTechVia().getBottomLayer().getName(), sh.getTechVia().getTopLayer().getName())) if sh.isVia() else sh.getTechLayer().getName() == layer
                if not ok or not any(box[0] < m[2] and box[2] > m[0] and box[1] < m[3] and box[3] > m[1] for m in mk): continue
                ds = [d for d in (away_shift(box, o, clear) for o in obs) if d != (0, 0)]
                if ds: todo.append(((ps.point.x(), ps.point.y()), max(ds, key=lambda d: abs(d[0]) + abs(d[1]))))
        if not todo: continue
        dec = odb.dbWireDecoder(); dec.begin(w); ops = []; bad = False
        while True:
            op = dec.next(); nm = names[op]
            if nm == "END_DECODE": break
            if nm == "PATH": ops.append(("PATH", (dec.getLayer(), dec.getWireType())))
            elif nm == "POINT": ops.append(("POINT", tuple(dec.getPoint())))
            elif nm == "POINT_EXT": ops.append(("POINT_EXT", tuple(dec.getPoint_ext())))
            elif nm == "TECH_VIA": ops.append(("TECH_VIA", dec.getTechVia()))
            else: bad = True; break
        if bad or any(max(abs(d[0]), abs(d[1])) > mx * (1.0 / k) for _, d in todo): skipped += 1; continue
        segs = straight_segments(ops)
        for pt, d in todo:
            ops = shift_ops(ops, moved_points(segs, pt, d), d)
            segs = straight_segments(ops)
        enc = odb.dbWireEncoder(); enc.begin(w)
        for kd, v in ops:
            if kd == "PATH": enc.newPath(v[0], v[1])
            elif kd == "POINT": enc.addPoint(v[0], v[1])
            elif kd == "POINT_EXT": enc.addPoint(v[0], v[1], v[2])
            else: enc.addTechVia(v)
        enc.end(); done += 1
    print("NUDGE markers", len(mk), "nets nudged", done, "skipped (unsupported ops or move > MAX_NM)", skipped, flush=True)
    odb.write_db(db, os.environ["OUT"]); sys.stdout.flush(); os._exit(0)


if __name__ == "__main__":
    main()
