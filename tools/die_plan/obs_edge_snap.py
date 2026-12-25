#!/usr/bin/env python3
"""obs_edge_snap: grow die-tile obstruction edges outward onto the router track grid (never shrink, never delete).

Why: tile prep (expfix margin trim, m8_open bloat, bay_box_open cuts) writes obstruction edges at arbitrary nm.  TritonRoute lays a wire
(and its via enclosure) on the track next to such an edge; with the edge 1-11 nm off the track-plus-clearance position the wire touches or
overlaps the obstruction by a few nm (Short / Metal Spacing slivers on ck_* and landing_* nets).  Snapping each edge, perpendicular to
the layer's routing direction, to  track +/- reach  (reach = max(width/2, via enclosure) + spacing) makes every track either clear
by >= spacing or fully blocked.  An edge only moves INTO the hole, by less than one track pitch plus reach.

Pure functions (nm integers, sorted track centers) + an odb driver:  IN=region.odb OUT=snapped.odb [LAYERS=M1,...,M8] [ENC_NM=M8:20,...]
[WINDOW=skip edges on the die boundary is automatic] openroad -python obs_edge_snap.py"""
import bisect


def snap_low(e, tracks, reach):
    """Obstruction occupies >= e (hole below).  Lower e to track + reach for the highest track with track + reach <= e."""
    i = bisect.bisect_right(tracks, e - reach) - 1
    return e if i < 0 else tracks[i] + reach


def snap_high(e, tracks, reach):
    """Obstruction occupies <= e (hole above).  Raise e to track - reach for the lowest track with track - reach >= e."""
    i = bisect.bisect_left(tracks, e + reach)
    return e if i >= len(tracks) else tracks[i] - reach


def reach_nm(width, spacing, enclosure=0):
    return max(width // 2, enclosure) + spacing


def snap_rect(r, axis, tracks, reach, lo_bound=None, hi_bound=None):
    """r = (x0, y0, x1, y1); axis 'y' snaps y0/y1 (horizontal layer), 'x' snaps x0/x1 (vertical layer). Edges on a bound stay."""
    if not tracks:
        raise ValueError("obs_edge_snap: empty track list")
    x0, y0, x1, y1 = r
    a, b = (y0, y1) if axis == "y" else (x0, x1)
    na = a if (lo_bound is not None and a <= lo_bound) else snap_low(a, tracks, reach)
    nb = b if (hi_bound is not None and b >= hi_bound) else snap_high(b, tracks, reach)
    if lo_bound is not None:
        na = max(na, lo_bound)
    if hi_bound is not None:
        nb = min(nb, hi_bound)
    assert na <= a and nb >= b
    return (x0, na, x1, nb) if axis == "y" else (na, y0, nb, y1)


def _main():
    import os
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["IN"])
    tech, blk = db.getTech(), db.getChip().getBlock()
    area = blk.getDieArea()
    layers = os.environ.get("LAYERS", "M1,M2,M3,M4,M5,M6,M7,M8").split(",")
    enc = {k: int(v) for k, v in (p.split(":") for p in os.environ.get("ENC_NM", "").split(",") if p)}
    stat, kill, add = {}, [], []
    for L in layers:
        lay = tech.findLayer(L)
        g = blk.findTrackGrid(lay)
        horiz = lay.getDirection() == "HORIZONTAL"
        tracks = sorted(set(g.getGridY() if horiz else g.getGridX()))
        reach = reach_nm(lay.getWidth(), lay.getSpacing(), enc.get(L, 0))
        axis = "y" if horiz else "x"
        lo, hi = (area.yMin(), area.yMax()) if horiz else (area.xMin(), area.xMax())
        n = grown = 0
        for o in blk.getObstructions():
            b = o.getBBox()
            if b.getTechLayer().getName() != L:
                continue
            n += 1
            r = (b.xMin(), b.yMin(), b.xMax(), b.yMax())
            s = snap_rect(r, axis, tracks, reach, lo, hi)
            if s != r:
                kill.append(o)
                add.append((lay, s))
                grown += 1
        stat[L] = (n, grown, reach)
    for o in kill:
        odb.dbObstruction.destroy(o)
    for lay, s in sorted(set((l.getName(), s) for l, s in add)):
        odb.dbObstruction.create(blk, tech.findLayer(lay), *s)
    print("OBSSNAP", {k: dict(obs=v[0], grown=v[1], reach_nm=v[2]) for k, v in stat.items()}, flush=True)
    odb.write_db(db, os.environ["OUT"])
    os._exit(0)


if __name__ == "__main__":
    _main()
