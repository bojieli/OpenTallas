#!/usr/bin/env python3
"""pin_gap_repair.py: smallest trim of ONE block pin box (BPin) so that two different-net pins on one metal layer meet the deck gap.

Class repair (PIN-GAP 12-22): changes only a BPin rectangle in the block database; no route, no cell, no netlist.  The pair arises
when the plan/loader places two pins of different nets tip-to-tip or side by side closer than the deck minimum; the router DRC does
not compare pin shapes, merged_gds_drc_pya.pins_to_drawing() copies them to drawing metal where the deck flags the pair.

This file = the pure planner (nm integers, no odb) + report helpers.  The database part is pin_gap_odb.py (runs under openroad -python
inside the orfs image, imports this file).  Planner rules (every one is a test):
  * candidate = one edge of one of the two pins moved inward by t grid steps (smallest t that works per edge), never grows;
  * clean pair = the x separation >= x minimum OR the y separation >= y minimum (projection test, stricter than euclid, so a
    corner pair cannot slip through) with the minimums of pin_gap_rules (M7 32 x / 40 y);
  * the trimmed pin has a width of the tech LEF table (pin_width.py; M5: 24, 120, 216 ... nm).  A 48 nm pin trimmed by 12 nm would be
    36 nm wide, which is a new violation (M5.W.3), so the trim goes on to 24 nm or is refused.  A trim
    of the length leaves the width as it is and is not judged here;
  * remaining pin width and height >= layer min width; area of the pin merged with the same-net metal it touches >= layer min area;
  * CONTACTS (PR-REVIEW-3): every same-net via pad or wire shape that touches the ORIGINAL pin keeps exactly its contact: the
    intersection of the trimmed pin with that shape equals the intersection of the original pin with it (a pad covered completely stays
    covered completely, a partly covered pad keeps its overlap, a pad-only connection is kept; a trim never cuts into a contact);
  * choose the candidate with the smallest pin-centre shift, then the smallest trim; optional --max-centre-shift-nm;
  * no candidate -> RefuseError with the reason counts per rule (CLI exit 3).
"""
import argparse
import json
import sys

import pin_gap_rules as PR
import pin_width as PW


class RefuseError(Exception):
    pass


def sep(a, b):
    """(dx, dy): signed separation of two rects (x0,y0,x1,y1); negative = overlap in that axis"""
    return max(b[0] - a[2], a[0] - b[2]), max(b[1] - a[3], a[1] - b[3])


def gap_clean(a, b, layer, table=None):
    if table is None:      # technology rules in full: wide-wire 72 nm side spacing and corner spacing (pin_gap_rules.pair_gap_nm)
        g, _, m = PR.pair_gap_nm(a, b, layer)
        return g >= m
    rx, ry = PR.min_gap_nm(layer, "x", table), PR.min_gap_nm(layer, "y", table)
    dx, dy = sep(a, b)
    return dx >= rx or dy >= ry


def touches(a, b):
    """rects share area or an edge segment/corner point"""
    dx, dy = sep(a, b)
    return dx <= 0 and dy <= 0


def inter(a, b):
    """intersection rect of two touching rects (may be a line or a point), None when they do not touch"""
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    return (x0, y0, x1, y1) if x0 <= x1 and y0 <= y1 else None


def covers(outer, inner):
    return outer[0] <= inner[0] and outer[1] <= inner[1] and outer[2] >= inner[2] and outer[3] >= inner[3]


def union_area(rects):
    xs = sorted({r[0] for r in rects} | {r[2] for r in rects})
    tot = 0
    for i in range(len(xs) - 1):
        x0, x1 = xs[i], xs[i + 1]
        iv = sorted((r[1], r[3]) for r in rects if r[0] <= x0 and r[2] >= x1)
        cur, end = 0, None
        for y0, y1 in iv:
            if end is None or y0 > end:
                cur += y1 - y0
                end = y1
            elif y1 > end:
                cur += y1 - end
                end = y1
        tot += cur * (x1 - x0)
    return tot


def component(seed, metal):
    """seed rect plus every metal rect connected to it by touching (transitively)"""
    comp, rest, grew = [seed], list(metal), True
    while grew:
        grew = False
        for r in list(rest):
            if any(touches(r, c) for c in comp):
                comp.append(r)
                rest.remove(r)
                grew = True
    return comp


def candidates(rect, grid, minw):
    """(edge, t, newrect) for every edge and every trim t >= grid that keeps width and height >= minw"""
    x0, y0, x1, y1 = rect
    for edge in "LRBT":
        t = grid
        while t <= max(x1 - x0, y1 - y0):
            n = {"L": (x0 + t, y0, x1, y1), "R": (x0, y0, x1 - t, y1), "B": (x0, y0 + t, x1, y1), "T": (x0, y0, x1, y1 - t)}[edge]
            if n[2] - n[0] < minw or n[3] - n[1] < minw:
                break
            yield edge, t, n
            t += grid


def plan_trim(pa, pb, layer, ctx, table=None, grid=1, max_shift=None):
    """pa, pb = {"net":str, "rect":[x0,y0,x1,y1]} nm.  ctx = {"min_width":nm, "min_area":nm2, "metal":{net:[rects]}, "pads":{net:[rects]}}.
    Returns {"net","old","new","edge","trim_nm","centre_shift_nm","gap_before","gap_after","reason"}; raises RefuseError."""
    if gap_clean(pa["rect"], pb["rect"], layer, table):
        raise RefuseError(f"pair {pa['net']} / {pb['net']} is already clean on {layer}: nothing to repair")
    minw, mina = ctx["min_width"], ctx["min_area"]
    fails = {"gap": 0, "width": 0, "legal_width": 0, "area": 0, "contact": 0, "shift": 0}
    best = None
    for vic, fix in ((pa, pb), (pb, pa)):
        old = tuple(vic["rect"])
        metal = [tuple(r) for r in ctx.get("metal", {}).get(vic["net"], [])]
        pads = [tuple(r) for r in ctx.get("pads", {}).get(vic["net"], [])]
        contacts = [(m, inter(old, m)) for m in metal + pads if touches(old, m)]
        for edge, t, n in candidates(old, grid, minw):
            if not gap_clean(n, fix["rect"], layer, table):
                fails["gap"] += 1
                continue
            if (edge in "LR") == (layer in PW.VERTICAL) and not PW.legal(layer, (n[2] - n[0]) / 1000, (n[3] - n[1]) / 1000):
                fails["legal_width"] += 1
                continue
            if any(inter(n, m) != i0 for m, i0 in contacts):
                fails["contact"] += 1
                continue
            comp = component(n, metal + pads)
            if union_area(comp) < mina:
                fails["area"] += 1
                continue
            shift = abs((n[0] + n[2]) - (old[0] + old[2])) // 2 + abs((n[1] + n[3]) - (old[1] + old[3])) // 2
            if max_shift is not None and shift > max_shift:
                fails["shift"] += 1
                continue
            key = (shift, t, vic["net"], edge)
            if best is None or key < best[0]:
                best = (key, vic, old, n, edge, t, shift, fix)
            break      # smallest t of this edge found: larger t only shrinks more
    if best is None:
        raise RefuseError(f"no single-edge trim of {pa['net']} or {pb['net']} on {layer} satisfies gap, width>={minw}, area>={mina}, "
                          f"contacts and min area; candidates rejected by rule: {fails}")
    _, vic, old, n, edge, t, shift, fix = best
    d0, d1 = sep(old, fix["rect"]), sep(n, fix["rect"])
    return {"net": vic["net"], "other_net": fix["net"], "layer": layer, "old": list(old), "new": list(n), "edge": edge, "trim_nm": t,
            "centre_shift_nm": shift, "sep_before_dx_dy": list(d0), "sep_after_dx_dy": list(d1),
            "rule_x_y": [PR.min_gap_nm(layer, "x", table), PR.min_gap_nm(layer, "y", table)]}


def pin_diff(before, after):
    """before/after = [(layer, net, x0, y0, x1, y1)] -> (removed, added); the repair must give exactly one of each"""
    b, a = sorted(map(tuple, before)), sorted(map(tuple, after))
    cb, ca = {}, {}
    for r in b:
        cb[r] = cb.get(r, 0) + 1
    for r in a:
        ca[r] = ca.get(r, 0) + 1
    rem = [r for r in cb for _ in range(cb[r] - ca.get(r, 0))]
    add = [r for r in ca for _ in range(ca[r] - cb.get(r, 0))]
    return rem, add


def main(argv=None):
    ap = argparse.ArgumentParser(description="plan a pin trim from a collected context JSON (the database run is pin_gap_odb.py)")
    ap.add_argument("ctx_json")
    ap.add_argument("--grid", type=int, default=1)
    ap.add_argument("--max-centre-shift-nm", type=int)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    c = json.load(open(a.ctx_json))
    try:
        r = plan_trim(c["pins"][0], c["pins"][1], c["layer"], c, grid=a.grid, max_shift=a.max_centre_shift_nm)
    except RefuseError as e:
        print("pin_gap_repair: REFUSE:", e, file=sys.stderr)
        return 3
    if a.out:
        json.dump(r, open(a.out, "w"), indent=1)
    print(json.dumps(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
