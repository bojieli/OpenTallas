#!/usr/bin/env python3
"""M6-WIDE-SPACING 12-24: measure one routed database for pg_wide_spacing.py.  Read-only.
  openroad -python -no_init -exit pg_wide_spacing_dump.py DB.odb OUT.json [LAYERS=M4,M5,M6,M7,M8,M9]
Writes {"audit_rows": [...], "written": {...}, "pins": {...}}:
  audit_rows  one row per (layer, strap width) of the PG SWire stripes: strap width / length / edges, the layer's track grid, half wire width, and the spacing
              the kit used until now (sp_used = the layer's MIN spacing, dbTechLayer.getSpacing()); pg_wide_spacing.audit judges it against the tech's wide spacing
  written     per layer: histogram {"below,above": count} of the obstruction offsets actually found around the stripes of the database (nm)
  pins        per layer: block pin shapes (BTerm and hard-macro ITerm shapes on that layer): total, with a free track under min spacing, with a free track under
              the wide spacing, LOST = free under min spacing and none under wide spacing (the pins the added strip would take their only access from), and
              the first 20 lost pins
"""
import bisect
import collections
import json
import sys

import odb


def main():
    db = odb.dbDatabase.create()
    odb.read_db(db, sys.argv[1])
    layers = (sys.argv[3] if len(sys.argv) > 3 else "M4,M5,M6,M7,M8,M9").split(",")
    blk, tech = db.getChip().getBlock(), db.getTech()
    out = {"audit_rows": [], "written": {}, "pins": {}}
    for ln in layers:
        L = tech.findLayer(ln)
        if L is None:
            continue
        horiz = L.getDirection() == "HORIZONTAL"
        tg = blk.findTrackGrid(L)
        grid = sorted(set(tg.getGridY() if horiz else tg.getGridX())) if tg else []
        hw = L.getWidth() // 2
        min_sp = L.getSpacing()
        stripes = []                                           # (lo, hi, a0, a1, width, length) across / along the preferred direction
        for n in blk.getNets():
            if n.getSigType() not in ("POWER", "GROUND"):
                continue
            for sw in n.getSWires():
                for b in sw.getWires():
                    if b.isVia() or b.getTechLayer() is None or b.getTechLayer().getName() != ln:
                        continue
                    x0, y0, x1, y1 = b.xMin(), b.yMin(), b.xMax(), b.yMax()
                    if horiz and x1 - x0 > y1 - y0:
                        stripes.append((y0, y1, x0, x1, y1 - y0, x1 - x0))
                    elif not horiz and y1 - y0 > x1 - x0:
                        stripes.append((x0, x1, y0, y1, x1 - x0, y1 - y0))
        if not stripes or not grid:
            continue
        by_w = {}
        for s in stripes:
            by_w.setdefault(s[4], s)
        pitch = grid[1] - grid[0] if len(grid) > 1 else L.getPitch()
        for w, s in sorted(by_w.items()):
            out["audit_rows"].append(dict(layer=ln, width=w, length=s[5], lo=s[0], hi=s[1], grid_offset=grid[0] % pitch, grid_pitch=pitch, hw=hw,
                                          sp_used=min_sp, count=sum(1 for t in stripes if t[4] == w)))
        obs = []
        for o in blk.getObstructions():
            bb = o.getBBox()
            if bb.getTechLayer().getName() == ln:
                obs.append((bb.yMin(), bb.yMax(), bb.xMin(), bb.xMax()) if horiz else (bb.xMin(), bb.xMax(), bb.yMin(), bb.yMax()))
        obs.sort()
        los = [o[0] for o in obs]
        hist = collections.Counter()
        for s in stripes[:20000]:
            for o in obs[bisect.bisect_left(los, s[0] - 400):bisect.bisect_right(los, s[0] + 400)]:
                if o[2] <= s[2] + 1 and o[3] >= s[3] - 1 and o[0] <= s[1] and o[1] >= s[0] and o[1] - o[0] < s[4] + 400:
                    hist["%d,%d" % (s[0] - o[0], o[1] - s[1])] += 1
        out["written"][ln] = dict(hist.most_common(8))
        # ---- pins: which pin shapes keep a free track under the min spacing and under the wide spacing
        def wide(s):
            return max(min_sp, L.getSpacing(s[4], s[5]))
        stripes.sort()
        slo = [s[0] for s in stripes]
        reach = max(wide(s) for s in stripes) + hw + max(s[4] for s in stripes)

        def free(t, a0, a1, wide_rule):
            for s in stripes[bisect.bisect_left(slo, t - reach):bisect.bisect_right(slo, t + reach)]:
                sp = wide(s) if wide_rule else min_sp
                if s[2] - hw - sp < a1 and a0 < s[3] + hw + sp and s[0] - hw - sp < t < s[1] + hw + sp:
                    return False
            return True
        shapes = []
        for bt in blk.getBTerms():
            if bt.getSigType() in ("POWER", "GROUND"):
                continue
            for bp in bt.getBPins():
                for b in bp.getBoxes():
                    if b.getTechLayer() and b.getTechLayer().getName() == ln:
                        shapes.append((bt.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
        for it in blk.getInsts():
            if not it.getMaster().isBlock():
                continue
            for t in it.getITerms():
                if t.getSigType() in ("POWER", "GROUND"):
                    continue
                for g in (t.getGeometries() or []):
                    if g.getTechLayer() and g.getTechLayer().getName() == ln:
                        shapes.append((it.getName() + "/" + t.getMTerm().getName(), g.xMin(), g.yMin(), g.xMax(), g.yMax()))
        tot = fo = fn = 0
        lost = []
        for name, x0, y0, x1, y1 in shapes:
            c0, c1, a0, a1 = (y0, y1, x0, x1) if horiz else (x0, x1, y0, y1)
            ts = grid[bisect.bisect_right(grid, c0 - hw):bisect.bisect_left(grid, c1 + hw)]
            ts = [t for t in ts if t + hw > c0 and t - hw < c1]
            tot += 1
            o_ = any(free(t, a0, a1, False) for t in ts)
            n_ = any(free(t, a0, a1, True) for t in ts)
            fo += o_
            fn += n_
            if o_ and not n_:
                lost.append(name)
        out["pins"][ln] = dict(total=tot, free_min_spacing=fo, free_wide_spacing=fn, lost=len(lost), lost_first=lost[:20])
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print("PG_WIDE_SPACING_DUMP", {k: v["lost"] for k, v in out["pins"].items()}, "rows", len(out["audit_rows"]))


main()
