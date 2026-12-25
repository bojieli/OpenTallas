#!/usr/bin/env python3
"""classify.py GEO.json [min_gap_nm=24]: judge each standalone drt::check_drc marker on the MERGED same-net geometry dumped by geo.py.
ARTIFACT-A  single-net marker lying entirely inside that net's own solid metal (gap between two via pads bridged by the net's wire)
ARTIFACT-B  two-net Metal Spacing whose marker run is one via pad (<=43 nm) while the merged shapes run parallel >43 nm at >= min gap
ARTIFACT-C  net-only Corner Spacing where a marker corner is NOT a convex corner of that net's merged metal (the checker took a via pad
            without the wire / pin under it), and the merged shapes of the two nets keep the plain minimum spacing
ARTIFACT-D  single-net Min Width / Min Step on a patch rectangle that abuts the net's own metal over its full long side (merged width legal)
            B also covers the diagonal form (pad corner against a neighbour whose merged shape runs alongside): no pair of merged
            maximal rectangles of the two nets is closer than the table allows (PRL table: 25 nm for run <= 43 nm on M4/M5)
ARTIFACT-E  M2/M3 two-net Lef58EolKeepOut drawn from the side of a class-D patch (not an end of line once merged), other net >= 13 nm
            to the side (LEF side extension 12.5 nm).  M4 and above are NEVER class E: there the same picture is a real tip-to-tip
REAL-CANDIDATE  everything else (shorts, pin/obstruction sources, uncovered gaps): must be judged, never waved through"""
import json, sys, collections
def area_cov(box, rects):
    x0, y0, x1, y1 = box
    if x1 == x0 or y1 == y0:      # zero-width marker = a line: covered if every point of it lies in (or on the edge of) own metal
        horiz = y1 == y0; lo, hi = (x0, x1) if horiz else (y0, y1); c = y0 if horiz else x0
        iv = sorted(((r[0], r[2]) if horiz else (r[1], r[3])) for r in rects if ((r[1] <= c <= r[3]) if horiz else (r[0] <= c <= r[2])))
        p = lo
        for a, b in iv:
            if a <= p: p = max(p, b)
        return 1.0 if p >= hi else 0.0
    xs = sorted({x0, x1} | {min(max(r[i], x0), x1) for r in rects for i in (0, 2)}); ys = sorted({y0, y1} | {min(max(r[i], y0), y1) for r in rects for i in (1, 3)})
    cov = tot = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            a = (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]); tot += a; cx = (xs[i] + xs[i + 1]) / 2; cy = (ys[j] + ys[j + 1]) / 2
            if any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rects): cov += a
    return cov / tot if tot else 0
def merged_run(seed, rects, horiz):
    lo, hi = (seed[0], seed[2]) if horiz else (seed[1], seed[3]); c = (seed[1], seed[3]) if horiz else (seed[0], seed[2]); ch = True
    while ch:
        ch = False
        for r in rects:
            rc = (r[1], r[3]) if horiz else (r[0], r[2]); a, b = (r[0], r[2]) if horiz else (r[1], r[3])
            if rc[0] <= c[0] and rc[1] >= c[1] and a <= hi and b >= lo and (a < lo or b > hi): lo = min(lo, a); hi = max(hi, b); ch = True
    return lo, hi
MINW = dict(M1=18, M2=18, M3=18, M4=24, M5=24, M6=32, M7=32, M8=40, M9=40)      # ASAP7 min width = min spacing per layer (nm)
def quads(pt, rects):
    """how many of the 4 quadrants around pt are metal: 1 = convex corner, 2 = on an edge, 3 = concave corner, 4 = inside, 0 = not touching"""
    return sum(1 for sx in (-.5, .5) for sy in (-.5, .5) if any(r[0] <= pt[0] + sx <= r[2] and r[1] <= pt[1] + sy <= r[3] for r in rects))
def plain_ok(A, B, need):
    """no overlap and no facing pair (positive projection overlap) closer than need between rect sets A and B"""
    for a in A:
        for b in B:
            dx = max(0, a[0] - b[2], b[0] - a[2]); dy = max(0, a[1] - b[3], b[1] - a[3])
            if dx == 0 and dy == 0:
                if min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1]): return False
                continue
            if (dx == 0) != (dy == 0) and max(dx, dy) < need:
                ov = (min(a[2], b[2]) - max(a[0], b[0])) if dx == 0 else (min(a[3], b[3]) - max(a[1], b[1]))
                if ov > 0: return False
    return True
def corner_judge(b, ra, rb, need):
    """-> (artifact?, why).  ra / rb = merged-metal rects of the two sides (the same list for a single-net marker)"""
    pts = [(b[0], b[1]), (b[2], b[3]), (b[0], b[3]), (b[2], b[1])]
    for p, q in ((pts[0], pts[1]), (pts[1], pts[0]), (pts[2], pts[3]), (pts[3], pts[2])):
        qa, qb = quads(p, ra), quads(q, rb)
        if qa and qb:
            if qa == 1 and qb == 1: return False, "true corner to corner dx %d dy %d" % (b[2] - b[0], b[3] - b[1])
            if not plain_ok(ra, rb, need) and ra is not rb: return False, "not a corner but plain spacing under %d" % need
            return True, "marker corner is not a corner of the merged metal (quadrants %d/%d)" % (qa, qb)
    return False, "marker corners do not touch the nets' metal"
def patch_judge(b, own, minw):
    """Min Width / Min Step marker box b = the narrow patch; artifact when own metal abuts a full long side and makes the width legal"""
    w, h = b[2] - b[0], b[3] - b[1]
    for r in own:
        if r == b: continue
        if h <= w and r[0] <= b[0] and r[2] >= b[2] and (r[3] >= b[1] >= r[1] or r[1] <= b[3] <= r[3]):       # joined along a horizontal side
            if max(r[3], b[3]) - min(r[1], b[1]) >= minw: return True, "patch %dx%d joins own metal, merged height %d" % (w, h, max(r[3], b[3]) - min(r[1], b[1]))
        if w <= h and r[1] <= b[1] and r[3] >= b[3] and (r[2] >= b[0] >= r[0] or r[0] <= b[2] <= r[2]):       # joined along a vertical side
            if max(r[2], b[2]) - min(r[0], b[0]) >= minw: return True, "patch %dx%d joins own metal, merged width %d" % (w, h, max(r[2], b[2]) - min(r[0], b[0]))
    return False, "no own metal joins the narrow shape"
def maximal(rects):
    out = set()
    for r in rects:
        lo, hi = merged_run(r, rects, True); out.add((lo, r[1], hi, r[3]))
        lo, hi = merged_run(r, rects, False); out.add((r[0], lo, r[2], hi))
    return {r for r in out if not any(o != r and o[0] <= r[0] and o[1] <= r[1] and o[2] >= r[2] and o[3] >= r[3] for o in out)}
def table_ok(A, B, layer, need):
    """merged maximal rectangles of two nets against the spacing table (PRL form on M4/M5)"""
    prl_layer = layer in ("M4", "M5")
    for a in maximal(A):
        for b in maximal(B):
            dx = max(0, a[0] - b[2], b[0] - a[2]); dy = max(0, a[1] - b[3], b[1] - a[3])
            if dx == 0 and dy == 0: return False
            if dx and dy:
                if dx * dx + dy * dy < (25 if prl_layer else need) ** 2: return False
            else:
                gap = dx or dy; prl = (min(a[3], b[3]) - max(a[1], b[1])) if dx else (min(a[2], b[2]) - max(a[0], b[0]))
                if gap < need or (prl_layer and gap < 25 and prl <= 43): return False
    return True
need = int(sys.argv[2]) if len(sys.argv) > 2 else 24
out = collections.Counter(); rows = []
for m in json.load(open(sys.argv[1])):
    nets = [s[4:] for s in m["srcs"] if s.startswith("net:")]; other = [s for s in m["srcs"] if not s.startswith("net:")]
    by = collections.defaultdict(list)
    for n in m["near"]:
        o = n["owner"]; o = o.split(" net=")[1] if " net=" in o else o
        by[o].append(n["box"])
    b = m["box"]; v = "REAL-CANDIDATE"; why = ""
    if m["rule"] == "Short" or other: why = "short or non-net source"
    elif m["rule"] == "Corner Spacing" and len(nets) in (1, 2):
        ra = by.get(nets[0], []); rb = by.get(nets[-1], []) if len(nets) == 2 else ra
        ok, why = corner_judge(b, ra, rb, MINW.get(m["layer"], 10 ** 6))
        if ok: v = "ARTIFACT-C"
    elif m["rule"] in ("Min Width", "Min Step") and len(nets) == 1:
        ok, why = patch_judge(b, by.get(nets[0], []), MINW.get(m["layer"], 10 ** 6))
        if ok: v = "ARTIFACT-D"
    elif len(nets) == 1:
        c = area_cov(b, by.get(nets[0], []))
        if c >= 0.999: v = "ARTIFACT-A"; why = "inside own solid metal"
        else: why = "own-metal cover %.2f" % c
    elif len(nets) == 2 and m["rule"] == "Metal Spacing":
        horiz = (b[2] - b[0]) >= (b[3] - b[1]); gap = (b[3] - b[1]) if horiz else (b[2] - b[0]); runs = []
        for n in nets:
            if horiz: cand = [r for r in by.get(n, []) if (r[3] == b[1] or r[1] == b[3]) and r[0] <= b[2] and r[2] >= b[0]]
            else: cand = [r for r in by.get(n, []) if (r[2] == b[0] or r[0] == b[2]) and r[1] <= b[3] and r[3] >= b[1]]
            if cand: runs.append((min(merged_run(r, by[n], horiz)[0] for r in cand), max(merged_run(r, by[n], horiz)[1] for r in cand)))
        if len(runs) == 2:
            prl = min(runs[0][1], runs[1][1]) - max(runs[0][0], runs[1][0]); mprl = (b[2] - b[0]) if horiz else (b[3] - b[1])
            if prl > 43 and gap >= need and mprl <= 43: v = "ARTIFACT-B"; why = "gap %d nm, merged parallel run %d nm, marker run %d nm = via pad" % (gap, prl, mprl)
            else: why = "gap %d merged run %d" % (gap, prl)
        else: why = "bounding shapes not found"
        if v != "ARTIFACT-B" and by.get(nets[0]) and by.get(nets[1]) and table_ok(by[nets[0]], by[nets[1]], m["layer"], max(need, MINW.get(m["layer"], 10 ** 6))):
            v = "ARTIFACT-B"; why = "merged maximal rectangles of the two nets meet the spacing table (marker measured on a via pad alone)"
    else: why = "two-net non-spacing"
    out[(m["rule"], m["layer"], v)] += 1; rows.append((v, m["rule"], m["layer"], b, nets, why))
dbox = collections.defaultdict(list)
for r in rows:
    if r[0] == "ARTIFACT-D": dbox[(r[2], r[4][0])].append(r[3])
for i, r in enumerate(rows):
    v, rule, layer, b, nets, why = r
    if v == "REAL-CANDIDATE" and rule == "Lef58EolKeepOut" and len(nets) == 2 and layer in ("M2", "M3") and why == "two-net non-spacing":
        L = max(b[2] - b[0], b[3] - b[1])
        hit = [d for n in nets for d in dbox.get((layer, n), []) if d[0] - 1 <= b[2] and b[0] <= d[2] + 1 and d[1] - 1 <= b[3] and b[1] <= d[3] + 1]
        if hit and min(b[2] - b[0], b[3] - b[1]) == 0 and L >= 13:
            out[(rule, layer, v)] -= 1; out[(rule, layer, "ARTIFACT-E")] += 1
            rows[i] = ("ARTIFACT-E", rule, layer, b, nets, "drawn from the side of class-D patch %s, other net %d nm to the side" % (hit[0], L))
    if v == "REAL-CANDIDATE" and rule == "Min Step" and len(nets) == 1 and min(b[2] - b[0], b[3] - b[1]) == 0:
        hit = [d for d in dbox.get((layer, nets[0]), []) if d[0] <= b[0] and b[2] <= d[2] and d[1] <= b[1] and b[3] <= d[3] and (b[1] in (d[1], d[3]) or b[0] in (d[0], d[2]))]
        if hit:
            out[(rule, layer, v)] -= 1; out[(rule, layer, "ARTIFACT-D")] += 1
            rows[i] = ("ARTIFACT-D", rule, layer, b, nets, "edge of class-D patch %s" % (hit[0],))
out = +out
for r in rows: print(*r)
print()
for k, n in sorted(out.items()): print(k, n)
print("TOTAL", sum(out.values()), "REAL-CANDIDATE", sum(n for k, n in out.items() if k[2] == "REAL-CANDIDATE"))
