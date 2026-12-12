#!/usr/bin/env python3
"""obs_hole_widen: widen too-narrow holes between tile cover obstructions (odb in, odb out).

Tile prep (m8_open / bay_box_open) leaves holes in the block-abstract cover.  A hole exactly one wire wide (40 nm on M8) makes any wire that
lands in it sit flush (0 nm) against BOTH strips: DRC Short markers 1-2 nm tall (t46_12: nets landing_cland_clk/start__c_E4_bn_10__bc31__0).
A wire of width w needs  need = w + 2 * spacing  (M8: 120 nm).  For every pair of same-layer obstruction rects separated by a gap
0 < gap < need across the layer's routing-perpendicular axis, with a positive overlap window along the routing direction, each rect is trimmed
by half the shortfall inside that window only.  A trim above max_trim_nm (default 40 = the opener's BLOAT_NM: the strip is bloated real metal, so
40 nm lands on the real-metal edge) is refused and reported; nothing is ever grown, and rects only shrink inside the window.

Pure functions (nm ints): widen(rects, axis, need, max_trim) -> (rects, report).  axis 'y': horizontal layer, gap measured in y.
odb driver:  IN=a.odb OUT=b.odb [LAYERS=M1,..,M8] [MAX_TRIM_NM=40] openroad -python obs_hole_widen.py   (prints OBSHOLE {...} per layer)."""
import bisect


def _swap(r):
    return (r[1], r[0], r[3], r[2])


def widen(rects, axis, need, max_trim=40):
    """rects: list of (x0,y0,x1,y1). Returns (new_rects, report{widened, refused:[(a,b,gap)]})."""
    if need <= 0:
        raise ValueError("obs_hole_widen: need must be > 0")
    rs = [tuple(r) for r in rects]
    if axis == "x":
        rs = [_swap(r) for r in rs]                     # work as 'y' axis: swap coordinates, swap back at the end
    order = sorted(range(len(rs)), key=lambda i: rs[i][1])
    lows = [rs[i][1] for i in order]
    trims = {}                                         # i -> {'lo': [(xl,xh,amt)], 'hi': [...]}
    refused, widened = [], 0
    for ia in range(len(rs)):
        a = rs[ia]
        lo = bisect.bisect_right(lows, a[3])           # candidates b with b.y0 > a.y1
        hi = bisect.bisect_left(lows, a[3] + need)     # and b.y0 < a.y1 + need
        for k in range(lo, hi):
            ib = order[k]
            b = rs[ib]
            gap = b[1] - a[3]
            xl, xh = max(a[0], b[0]), min(a[2], b[2])
            if gap <= 0 or gap >= need or xl >= xh:
                continue
            short = need - gap
            ta = -(-short // 2)
            tb = short - ta
            if ta > max_trim or tb > max_trim:
                refused.append((a, b, gap))
                continue
            trims.setdefault(ia, {"lo": [], "hi": []})["hi"].append((xl, xh, ta))
            trims.setdefault(ib, {"lo": [], "hi": []})["lo"].append((xl, xh, tb))
            widened += 1
    out = []
    for i, r in enumerate(rs):
        t = trims.get(i)
        if not t:
            out.append(r)
            continue
        cuts = sorted({r[0], r[2]} | {x for side in t.values() for w in side for x in w[:2] if r[0] < x < r[2]})
        segs = []
        for xa, xb in zip(cuts, cuts[1:]):
            lo_t = max([w[2] for w in t["lo"] if w[0] <= xa and w[1] >= xb] or [0])
            hi_t = max([w[2] for w in t["hi"] if w[0] <= xa and w[1] >= xb] or [0])
            if segs and segs[-1][2:] == (lo_t, hi_t) and segs[-1][1] == xa:
                segs[-1] = (segs[-1][0], xb, lo_t, hi_t)
            else:
                segs.append((xa, xb, lo_t, hi_t))
        for xa, xb, lo_t, hi_t in segs:
            y0, y1 = r[1] + lo_t, r[3] - hi_t
            if y1 > y0:
                out.append((xa, y0, xb, y1))
    if axis == "x":
        out = [_swap(r) for r in out]
    return out, {"widened": widened, "refused": refused}


def _main():
    import os
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["IN"])
    tech, blk = db.getTech(), db.getChip().getBlock()
    mt = int(os.environ.get("MAX_TRIM_NM", "40"))
    stat = {}
    for L in os.environ.get("LAYERS", "M1,M2,M3,M4,M5,M6,M7,M8").split(","):
        lay = tech.findLayer(L)
        axis = "y" if lay.getDirection() == "HORIZONTAL" else "x"
        need = lay.getWidth() + 2 * lay.getSpacing()
        obs = [o for o in blk.getObstructions() if o.getBBox().getTechLayer().getName() == L]
        rects = [(o.getBBox().xMin(), o.getBBox().yMin(), o.getBBox().xMax(), o.getBBox().yMax()) for o in obs]
        new, rep = widen(rects, axis, need, mt)
        if rep["widened"]:
            for o in obs:
                odb.dbObstruction.destroy(o)
            for r in new:
                odb.dbObstruction.create(blk, lay, *r)
        stat[L] = dict(obs=len(rects), widened=rep["widened"], refused=len(rep["refused"]), need_nm=need)
    print("OBSHOLE", stat, flush=True)
    odb.write_db(db, os.environ["OUT"])
    os._exit(0)


if __name__ == "__main__":
    _main()
