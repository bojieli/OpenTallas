#!/usr/bin/env python3
"""DIE-TIMING 11-30: die-level quantities of a die's widest data seams, measurable before the endpoint blocks are signed.

    seam_census.py PLAN KIT_TREE_JSON ARR_TT ARR_FF SEAMS.json [--real-views real_views.json] [--near-um 250] --out OUT.json

SEAMS.json: the die's row of academic_plan_inventory ("widest_internal_data_rows": id, width_bits, source/sink).
Per seam (every row of the widest width): face-to-face gap and window from the plan ports, the die clock tap ports of
each side within --near-um of the seam segment, and the routed-RC arrival spread between launch and capture taps
(no CPPR credit, no block internal delay: this is the die clock's share only), with each endpoint's view status.
--sta die_sta_related.json adds the die STA's count-aligned row of each seam (a count-aligned crossing is judged by those
margins, not by the synchronous arrival spread).  This is not a composed STA: that needs both endpoints routed (die_sta.py)."""
import argparse
import json
import sys
from pathlib import Path


def arrivals(path):
    """{tap port: (late, early)} from the die-trial arr_<C>.txt T lines (source rise)."""
    out = {}
    for ln in Path(path).read_text().splitlines():
        t = ln.split()
        if len(t) >= 4 and t[0] == "T":
            out[t[1]] = (float(t[2]), float(t[3]))
    return out


def seg_dist(xy, face, at, lo, hi):
    """Manhattan distance of a point to the seam segment (face E/W: x = at, y in [lo, hi]; N/S: y = at, x in range)."""
    a, b = (xy[0], xy[1]) if face in "EW" else (xy[1], xy[0])
    return abs(a - at) + max(lo - b, 0.0, b - hi)


def rect(P, part):
    p = P["partitions"][part] if isinstance(P["partitions"], dict) else next(x for x in P["partitions"] if x["name"] == part)
    w, h = P["partition_types"][p["type"]]["outline_um"]
    if p.get("orient") in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    x, y = p["origin_um"]
    return p["type"], (x, y, x + w, y + h)


def face_pair(s, d, lo, hi):
    """(axis, source face coordinate, sink face coordinate, gap): the seam runs along the axis whose window lies inside
    both rectangles' span; the faces are the nearest opposing edges on the other axis."""
    def inside(r, ax):
        return r[ax] - 1.0 <= lo and hi <= r[ax + 2] + 1.0
    opts = []
    for along, across, face in ((1, 0, "E"), (0, 1, "N")):
        if inside(s, along) and inside(d, along):
            pairs = [(abs(a - b), a, b) for a in (s[across], s[across + 2]) for b in (d[across], d[across + 2])]
            g, a, b = min(pairs)
            opts.append((g, face, a, b))
    if not opts:
        return None
    g, face, a, b = min(opts)
    return face, a, b, g


CA_KEYS = ("tag", "source", "L_lo_ps", "L_hi_ps", "margin_lo_ps", "margin_hi_ps", "slot_read_ok", "guard_ok", "lag_ok")


def ca_rows(sta):
    """{corner: {port: count-aligned row}} of a die_sta_related.json."""
    return {c: {x["port"]: {k: x[k] for k in CA_KEYS if k in x} for x in v.get("rows") or []}
            for c, v in ((sta or {}).get("count_aligned") or {}).items()}


def overlap_window(s, d):
    """a plan port without window_um: the span the two outlines share on the axis where they overlap most."""
    ov = [(min(s[ax + 2], d[ax + 2]) - max(s[ax], d[ax]), ax) for ax in (0, 1)]
    n, ax = max(ov)
    return (max(s[ax], d[ax]), min(s[ax + 2], d[ax + 2])) if n > 0 else (None, None)


def census(P, taps, arr, rows, views=None, near=250.0, sta=None):
    ports = P["ports"] if isinstance(P["ports"], dict) else {q["id"]: q for q in P["ports"]}
    by_part = {}
    for t in taps:
        by_part.setdefault(t["part"], []).append(t)
    width = max(r["width_bits"] for r in rows)
    out = []
    for r in (r for r in rows if r["width_bits"] == width):
        q = ports.get(r["id"])
        src, dst = r["source"]["part"], r["sink"]["part"]
        (st, sr), (dt, dr) = rect(P, src), rect(P, dst)
        e = dict(id=r["id"], bits=width, source=[src, st], sink=[dst, dt])
        if views:
            e["views"] = {t: (views.get("types", {}).get(t) or {}).get("status", "?") for t in (st, dt)}
        lo, hi = (q or {}).get("window_um") or overlap_window(sr, dr)
        fp = face_pair(sr, dr, lo, hi) if lo is not None else None
        if fp is None:
            e["status"] = "NO_FACE (no seam segment on both outlines)"
            ca = {c: m[r["id"]] for c, m in ca_rows(sta).items() if r["id"] in m}
            if ca:
                e["count_aligned"] = ca
            out.append(e)
            continue
        face, a, b, gap = fp
        e.update(window_um=[lo, hi], window_source="plan port" if (q or {}).get("window_um") else "outline overlap", gap_um=round(gap, 3))
        side = {}
        for k, part, at in (("src", src, a), ("dst", dst, b)):
            ds = sorted((seg_dist(t["xy"], face, at, lo, hi), t["port"]) for t in by_part.get(part, []))
            sel = [p for d, p in ds if d <= near] or [p for _, p in ds[:4]]
            side[k] = sel
            e[f"{k}_taps"] = dict(n=len(sel), nearest_um=round(ds[0][0], 1) if ds else None)
        for c, A in arr.items():
            L = [A[p] for p in side["src"] if p in A]
            C = [A[p] for p in side["dst"] if p in A]
            if not (L and C):
                e[c] = None
                continue
            e[c] = dict(setup_damage_ps=round(max(x[0] for x in L) - min(x[1] for x in C), 2),
                        hold_damage_ps=round(max(x[0] for x in C) - min(x[1] for x in L), 2),
                        launch_mean_ps=round(sum(x[0] for x in L) / len(L), 1),
                        capture_mean_ps=round(sum(x[0] for x in C) / len(C), 1))
        ca = {c: m[r["id"]] for c, m in ca_rows(sta).items() if r["id"] in m}
        if ca:
            e["count_aligned"] = ca
        out.append(e)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"), ap.add_argument("tree"), ap.add_argument("arr_tt"), ap.add_argument("arr_ff"), ap.add_argument("seams")
    ap.add_argument("--real-views"), ap.add_argument("--sta")
    ap.add_argument("--near-um", type=float, default=250.0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    P = json.loads(Path(a.plan).read_text())
    tree = json.loads(Path(a.tree).read_text())
    rows = json.loads(Path(a.seams).read_text())
    views = json.loads(Path(a.real_views).read_text()) if a.real_views else None
    res = census(P, tree["taps"], dict(TT=arrivals(a.arr_tt), FF=arrivals(a.arr_ff)), rows, views, a.near_um,
                 json.loads(Path(a.sta).read_text()) if a.sta else None)
    Path(a.out).write_text(json.dumps(dict(schema="seam_census.v1", plan=a.plan, tree=a.tree, near_um=a.near_um, seams=res), indent=1) + "\n")
    ok = [e for e in res if e.get("TT")]
    for c in ("TT", "FF"):
        v = [e[c] for e in res if e.get(c)]
        if v:
            print(f"SEAM {c} rows {len(v)}/{len(res)} bits {res[0]['bits']} die-clock setup damage worst "
                  f"{max(x['setup_damage_ps'] for x in v)} ps, hold damage worst {max(x['hold_damage_ps'] for x in v)} ps")
    for c in ("TT", "FF"):
        v = [e["count_aligned"][c] for e in res if c in e.get("count_aligned", {})]
        if v:
            print(f"SEAM {c} count-aligned rows {len(v)}/{len(res)} worst margin lo {min(x['margin_lo_ps'] for x in v)} hi "
                  f"{min(x['margin_hi_ps'] for x in v)} ps, slot_read/guard/lag fails "
                  f"{sum(not x.get('slot_read_ok', True) for x in v)}/{sum(not x.get('guard_ok', True) for x in v)}/"
                  f"{sum(not x.get('lag_ok', True) for x in v)}")
    print(f"SEAM gap um max {max((e.get('gap_um', 0) for e in res), default=None)}; unplaced rows {len(res) - len(ok)}")
    return 0 if ok or any(e.get("count_aligned") for e in res) else 1


if __name__ == "__main__":
    sys.exit(main())
