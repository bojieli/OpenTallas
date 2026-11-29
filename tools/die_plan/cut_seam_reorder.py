#!/usr/bin/env python3
"""cut_seam_reorder.py (KV-LANDREACH 11-29, class C-PVCUT-SEAM-ORDER): post-split seam reorder of cut-route windows.

type_split's spec knob cut_window_pref centres a cut route's window on the cut face, but only AT split time; a plan that is
already split (core8n: no unsplit parent, no recorded spec) cannot be re-split.  This tool applies the same preference to a
split plan.  A cut route "<frm>><to>:<stem>" of split type S is the plan port pair of lane note "cut route ... piece f -> t":
one port per partition, src o_<stem>_p on piece f, dst i_<stem>_p on piece t, window_um in die coordinates along the shared
E/W edge.  Both pieces read the SAME port, so moving it moves the o_ and i_ windows as a pair by construction.

  for each (S, route, along_um) of PREF.cut_window_pref, for every partition of the piece-f type (S for f=0, else S+'e'):
    centre = along_um in the piece-f type frame -> die y (partition origin / orient MX MY R180 R0);
    length = the current window length (pin density stays what the split validated; never resized);
    placed inside the shared span of the two partitions minus --margin (default 8.64) and off every other port window
    on that die edge (moved first by width, widest first; slides to the nearest free gap, refuses when none fits);
  rows   internal_stations rows of a moved bus written by KV-LANDREACH (note prefix) are dropped and their stations taken
         off the lane fixed_cycles (they priced the OLD window); re-price with cutroute_stage (fwd, --cell-launch,
         --rcv-legs) + wire_pipe solve/check on the output;
  latency.lanes of the touched lanes recomputed (schema lane_latency); every other lane must be unchanged.
Outputs OUT.json (+ OUT.json.drop_list copied from PLAN.drop_list when present) and OUT.rep.json; nothing else is written.
usage: cut_seam_reorder.py PLAN PREF.json OUT.json --rt RT [--margin 8.64] [--only REGEX_ON_S] [--min-move 4.32]"""
import argparse
import copy
import json
import re
import shutil
import sys
from pathlib import Path

FLIP = {"R0": (0, 0), "MX": (0, 1), "MY": (1, 0), "R180": (1, 1)}
NOTE = "KV-LANDREACH"


class Refuse(ValueError):
    pass


def to_die_y(part, H, y):
    fy = FLIP[part.get("orient", "R0")][1]
    return part["origin_um"][1] + (H - y if fy else y)


def edge_of(part, W, face):
    """die x of a partition's E/W face (face given in die terms)"""
    x0 = part["origin_um"][0]
    return x0 + W if face == "E" else x0


def ivals(p):
    """occupied intervals of a port on its edge: its segments when it has them, else its window"""
    segs = p.get("segments") or []
    return [tuple(g["window_um"]) for g in segs] if segs else [tuple(p["window_um"])]


def place(want, shapes, lo, hi, busy):
    """shift d (span centre -> want + residual) for a rigid set of intervals `shapes` inside [lo, hi], overlapping no busy
    interval; the d nearest to want - current centre wins (None when nothing fits)"""
    a0, b0 = min(a for a, _ in shapes), max(b for _, b in shapes)
    c0 = 0.5 * (a0 + b0)
    d_lo, d_hi = lo - a0, hi - b0
    if d_lo > d_hi + 1e-9:
        return None
    dw = want - c0
    cands = [min(max(dw, d_lo), d_hi)]
    for a, b in busy:
        for sa, sb in shapes:
            cands += [a - sb - 1e-6, b - sa + 1e-6]
    best = None
    for d in cands:
        if not (d_lo - 1e-9 <= d <= d_hi + 1e-9):
            continue
        if any(sa + d < b and a < sb + d for sa, sb in shapes for a, b in busy):
            continue
        if best is None or abs(d - dw) < abs(best - dw):
            best = d
    return best


def reorder(raw, pref, margin=8.64, only=None, min_move=4.32):
    new = copy.deepcopy(raw)
    TT = new["partition_types"]
    parts = {r["name"]: r for r in new["partitions"]}
    ports = {p["id"]: p for p in new["ports"]}
    lanes = {l["id"]: l for l in new["lanes"]}
    by_port_lane = {pid: l["id"] for l in new["lanes"] for pid in l["ports"]}
    rx = re.compile(only) if only else None
    jobs = []
    for S, ents in sorted((pref.get("cut_window_pref") or {}).items()):
        if rx and not rx.search(S):
            continue
        for key, along in ents:
            m = re.fullmatch(r"(\d+)>(\d+):(.+)", re.sub(r"\\(.)", r"\1", key))
            if not m:
                raise Refuse(f"{S}: route key {key!r} is not <frm>><to>:<stem>")
            f, t, stem = m.groups()
            ta = S if f == "0" else S + "e"
            tb = S if t == "0" else S + "e"
            if ta not in TT or tb not in TT:
                raise Refuse(f"{S}: piece types {ta}/{tb} not in the plan")
            ob, ib = f"o_{stem}_p", f"i_{stem}_p"
            hits = [p for p in new["ports"] if p["src"]["bus"] == ob and p["dst"]["bus"] == ib
                    and parts.get(p["src"]["part"], {}).get("type") == ta and parts.get(p["dst"]["part"], {}).get("type") == tb
                    and f"piece {f} -> {t}" in str(lanes.get(by_port_lane.get(p["id"]), {}).get("note", "")) + str(p.get("note", ""))]
            if not hits:
                raise Refuse(f"{S} {key}: no cut-route port {ta}.{ob} -> {tb}.{ib}")
            for p in hits:
                if p.get("face") not in ("E", "W"):
                    raise Refuse(f"{S} {key} {p['id']}: only E/W seam ports are moved (face {p.get('face')})")
                jobs.append(dict(S=S, key=f"{f}>{t}:{stem}", along=float(along), port=p["id"], ta=ta, tb=tb,
                                 width=int(p["width"]), lane=by_port_lane.get(p["id"])))
    moved_ids = {j["port"] for j in jobs}
    # every E/W port window, keyed by die edge x
    edges = {}
    for p in new["ports"]:
        if p.get("face") not in ("E", "W") or "window_um" not in p or p["src"]["part"] not in parts:
            continue
        sp = parts[p["src"]["part"]]
        x = round(edge_of(sp, TT[sp["type"]]["outline_um"][0], p["face"]), 3)
        edges.setdefault(x, []).append(p["id"])
    rep, busy_moved = [], {}
    for j in sorted(jobs, key=lambda j: (-j["width"], j["port"])):
        p = ports[j["port"]]
        pa, pb = parts[p["src"]["part"]], parts[p["dst"]["part"]]
        Wa, Ha = TT[pa["type"]]["outline_um"]
        Wb, Hb = TT[pb["type"]]["outline_um"]
        x = round(edge_of(pa, Wa, p["face"]), 3)
        xb = round(pb["origin_um"][0] + (0.0 if p["face"] == "E" else Wb), 3)
        if abs(x - xb) > 1e-3:
            raise Refuse(f"{j['port']}: {pa['name']} / {pb['name']} do not abut on the {p['face']} seam ({x} vs {xb})")
        lo = max(pa["origin_um"][1], pb["origin_um"][1]) + margin
        hi = min(pa["origin_um"][1] + Ha, pb["origin_um"][1] + Hb) - margin
        a0, b0 = p["window_um"]
        shapes = ivals(p)
        want = to_die_y(pa, Ha, j["along"])
        busy = [iv for q in edges.get(x, []) if q not in moved_ids for iv in ivals(ports[q])]
        busy += busy_moved.get(x, [])
        span = b0 - a0
        busy = [(a, b) for a, b in busy if b > lo - span and a < hi + span]
        d = place(want, shapes, lo, hi, busy)
        if d is None:
            raise Refuse(f"{j['port']} {j['S']} {j['key']}: no free place for {len(shapes)} segment(s) spanning {span:.2f} um on edge "
                         f"x={x} in [{lo:.2f}, {hi:.2f}] (want {want:.2f}; {len(busy)} windows there)")
        if abs(d) < min_move and not any(sa < b and a < sb for sa, sb in shapes for a, b in busy):
            d = 0.0                                   # a sub-min_move shift is not worth a re-pin when the old place is free
        p["window_um"] = [round(a0 + d, 3), round(b0 + d, 3)]
        for g in p.get("segments") or []:
            g["window_um"] = [round(g["window_um"][0] + d, 3), round(g["window_um"][1] + d, 3)]
        busy_moved.setdefault(x, []).extend(ivals(p))
        c = 0.5 * (a0 + b0) + d
        L = sum(b - a for a, b in shapes)
        rep.append(dict(j, old=[a0, b0], new=p["window_um"], segments=len(p.get("segments") or []), want_die=round(want, 3),
                        displaced_um=round(abs(c - want), 2), density_pins_per_um=round(j["width"] / L, 2) if L > 0 else None))
    # drop LANDREACH station rows on moved buses (they priced the old windows)
    touched = {}
    dropped = []
    moved_buses = {}
    for j in jobs:
        p = ports[j["port"]]
        moved_buses.setdefault(j["ta"], set()).add(p["src"]["bus"])
        moved_buses.setdefault(j["tb"], set()).add(p["dst"]["bus"])
        if j["lane"]:
            touched.setdefault(j["lane"], 0)
    lane_of_bus = {}
    for j in jobs:
        p = ports[j["port"]]
        lane_of_bus.setdefault((j["ta"], p["src"]["bus"]), set()).add(j["lane"])
        lane_of_bus.setdefault((j["tb"], p["dst"]["bus"]), set()).add(j["lane"])
    for tn, buses in moved_buses.items():
        T = TT[tn]
        keep = []
        for e in T.get("internal_stations") or []:
            b = str(e.get("conn", ""))[4:]
            if b in buses and str(e.get("note", "")).startswith(NOTE):
                n = len(e.get("regs_um") or [])
                for lid in lane_of_bus.get((tn, b), ()):
                    touched[lid] = touched.get(lid, 0) + n
                dropped.append(dict(type=tn, conn=e["conn"], stations=n))
                continue
            keep.append(e)
        if "internal_stations" in T:
            T["internal_stations"] = keep
    for lid, n in touched.items():
        if n:
            l = lanes[lid]
            if int(l.get("fixed_cycles", 0)) < n:
                raise Refuse(f"{lid}: fixed_cycles {l.get('fixed_cycles', 0)} < dropped LANDREACH stations {n}")
            l["fixed_cycles"] = int(l["fixed_cycles"]) - n
    return new, dict(moves=rep, dropped_rows=dropped, lanes_repriced=sorted(touched),
                     moved=sum(1 for r in rep if r["new"] != r["old"]), routes=len(jobs))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan"); ap.add_argument("pref"); ap.add_argument("out")
    ap.add_argument("--rt", required=True)
    ap.add_argument("--margin", type=float, default=8.64)
    ap.add_argument("--min-move", type=float, default=4.32)
    ap.add_argument("--only")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import schema as S    # noqa: E402
    raw = json.loads(Path(a.plan).read_text())
    P0 = S.Plan(copy.deepcopy(raw))

    try:
        new, rep = reorder(raw, json.loads(Path(a.pref).read_text()), a.margin, a.only, a.min_move)
    except Refuse as e:
        print("CUT_SEAM_REORDER REFUSE", e)
        return 2
    P1 = S.Plan(copy.deepcopy(new))
    lat = new.setdefault("latency", {}).setdefault("lanes", {})
    for lid in rep["lanes_repriced"]:          # same row form as cutroute_stage
        d1 = P1.lane_latency(lid)
        lat[lid] = dict(lat.get(lid) or {}, **{k: d1[k] for k in ("cycles", "natural", "fixed", "stations", "boundary", "faces", "pad") if k in d1})
    moved = [lid for lid in P0.lanes if lid not in rep["lanes_repriced"] and P0.lane_latency(lid) != P1.lane_latency(lid)]
    if moved:
        print("CUT_SEAM_REORDER REFUSE untouched lanes change latency:", moved[:8])
        return 2
    rep["lane_cycles"] = {lid: dict(before=P0.lane_latency(lid)["cycles"], after=P1.lane_latency(lid)["cycles"]) for lid in rep["lanes_repriced"]}
    out = Path(a.out)
    out.write_text(json.dumps(new, indent=1) + "\n")
    dl = Path(a.plan + ".drop_list")
    if dl.is_file():
        shutil.copyfile(dl, str(out) + ".drop_list")
    Path(str(out.with_suffix("")) + ".rep.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(f"cut_seam_reorder: {rep['routes']} cut ports, {rep['moved']} moved, {len(rep['dropped_rows'])} LANDREACH rows dropped "
          f"(re-price with cutroute_stage), {len(rep['lanes_repriced'])} lanes repriced, worst displacement "
          f"{max([r['displaced_um'] for r in rep['moves']] or [0])} um -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
