#!/usr/bin/env python3
"""apply_hard_core_move_override.py PLAN_IN OUT --type T --move INST=DX,DY [--move ...] [--min-gap-um G] [--halo-um H] [--note N] --why W

KV-PV-REBUILD 2026-12-15 (COORD-approved lever 2, arm a3): a narrow, private --plan override that moves named hard cores of ONE
partition type by an exact offset, in the same receipted style as apply_type_m9_grant_override.py.  Gen then derives macro_place.tcl,
the landing bands (landing_contract.json) and every other kit record from the moved plan consistently; nothing is hand-edited in a kit.

Writes a new plan identical to PLAN_IN except partition_types[T].hard_cores[i].origin_um of each named core.  Refuses (writes nothing):
  * OUT exists (never clobbers); INST missing or ambiguous in T.hard_cores; an offset not on the 0.054 x 0.27 site grid;
  * a moved footprint outside the type outline less --edge-um (default 4.32 = the kit core margin);
  * a moved footprint closer than --min-gap-um (default 10.8 = kit_contract.MIN_CHANNEL_UM) to any other hard core of T;
  * PLAN-LEVEL RIDER CHECK (macro_ride.py semantics at plan level): every [x, y] coordinate pair anywhere in the type record
    (clock taps, landing contract / reader records, relay_sites, internal_stations, relay_polylines, ft_slots regs, ...;
    hard_cores excluded) is classed.  ATTACHED = strictly inside a moved core's OLD footprint (its own taps / pins): it moves with
    the core by the same offset.  Every other point stays.  VERIFY on the final layout: no staying point inside a moved core's NEW
    footprint grown by --halo-um (default 0.5, as macro_ride.py), and no ridden point inside an unmoved hard core.  Staying points
    within the halo of an OLD footprint are listed (info), so their longer hop can be judged.
  * TAP-NAME CHECK: schema.tap_grid of the type before and after the move.  Density-mode taps are derived from free area and
    named by enumeration, so a move can re-derive them: any tap NAME that rebinds to another site (> --tap-tol-um, default 0.1)
    or vanishes refuses the move unless --tap-remap {old: new} covers every such name (rebinding pairs, added and removed taps
    are printed and recorded).  Without it, clock.tap_offset rows, forwarded-clock export sources and die clock landings keyed by
    tap name would silently point at other taps (found on kv3_pv_v4ne vports -97.2 um: clk_t113..t121 rebound, clk_t122 added).
Footprints: origin_um is the bounding-box lower-left in the type frame for every orient (matches place_macro -location); R90 / R270 /
MXR90 / MYR90 swap width and height.  Never touches PLAN_IN.  Writes OUT and OUT + ".receipt.json" (sha256 in / out, every move with
old / new rect, edge gaps, nearest-core clearance, rider census, --why, UTC).
This is not a publish / adopt step for the die plan of record and changes no other lane's kit."""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

SITE_X, SITE_Y = 0.054, 0.27
ROT = ("R90", "R270", "MXR90", "MYR90")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def on_grid(v, q):
    k = round(v / q)
    return abs(k * q - v) < 1e-6


def rect(h, origin=None):
    x, y = origin if origin is not None else h["origin_um"]
    w, ht = h["outline_um"]
    if h.get("orient", "R0") in ROT:
        w, ht = ht, w
    return (float(x), float(y), float(x) + float(w), float(y) + float(ht))


def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0.0)
    dy = max(b[1] - a[3], a[1] - b[3], 0.0)
    return (dx * dx + dy * dy) ** 0.5 if dx > 0 and dy > 0 else max(dx, dy)


def inside(p, r, halo=0.0):
    return r[0] - halo < p[0] < r[2] + halo and r[1] - halo < p[1] < r[3] + halo


# schema keys whose two-number lists are NOT (x, y) points: [lo, hi] windows / spans, [w, h] sizes, integer pairs and offsets.
# Their subtrees are skipped by the rider scan, so a range or a size is never shifted as if it were a point.
NOT_POINT = frozenset(("in_window_um", "out_window_um", "window_um", "span_um", "ivx", "ivy", "outline_um", "die_outline_um",
                       "old", "new", "bit_site_cell_um", "cell_wh_um", "bits", "counts", "buffer_corridor_stages",
                       "track_offset_um"))


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def pairs(o, path="", out=None):
    """every (x, y) point in a JSON tree -> [(path, (x, y), the list object itself, index of x in it)] (mutable in place).
    A point is a numeric [x, y] pair or a named [name, x, y] row (clock.view_taps); keys in NOT_POINT are skipped."""
    out = [] if out is None else out
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in NOT_POINT:
                pairs(v, f"{path}.{k}" if path else str(k), out)
    elif isinstance(o, list):
        if len(o) == 2 and all(_num(v) for v in o):
            out.append((path, (float(o[0]), float(o[1])), o, 0))
        elif len(o) == 3 and isinstance(o[0], str) and _num(o[1]) and _num(o[2]):
            out.append((path, (float(o[1]), float(o[2])), o, 1))
        else:
            for i, v in enumerate(o):
                pairs(v, f"{path}[{i}]", out)
    return out


def apply_moves(plan, tn, moves, min_gap, halo, edge):
    """-> (new plan dict, report dict).  ValueError on any refusal."""
    pt = plan.get("partition_types") or {}
    if tn not in pt:
        raise ValueError(f"--type {tn}: not in partition_types")
    t = pt[tn]
    W, H = (float(v) for v in t["outline_um"])
    cores = t.get("hard_cores") or []
    by = {}
    for i, h in enumerate(cores):
        by.setdefault(h["inst"], []).append(i)
    rep = {"type": tn, "outline_um": [W, H], "moves": [], "riders_left_behind": [], "refusals": []}
    new_origin = {}
    for inst, (dx, dy) in moves.items():
        idx = by.get(inst) or []
        if len(idx) != 1:
            raise ValueError(f"--move {inst}: {len(idx)} hard cores of {tn} carry that inst (need exactly 1)")
        if not (on_grid(dx, SITE_X) and on_grid(dy, SITE_Y)):
            raise ValueError(f"--move {inst}: offset ({dx}, {dy}) is not on the {SITE_X} x {SITE_Y} site grid")
        x, y = cores[idx[0]]["origin_um"]
        new_origin[inst] = (round(float(x) + dx, 6), round(float(y) + dy, 6))
    final = {h["inst"]: rect(h, new_origin.get(h["inst"])) for h in cores}
    for inst in moves:
        h = cores[by[inst][0]]
        old, new = rect(h), final[inst]
        if new[0] < edge - 1e-6 or new[1] < edge - 1e-6 or new[2] > W - edge + 1e-6 or new[3] > H - edge + 1e-6:
            rep["refusals"].append(f"{inst}: new footprint {new} leaves the outline less the {edge} um core margin")
        near = sorted((gap(new, r), o) for o, r in final.items() if o != inst)
        for g, o in near:
            if g < min_gap - 1e-6:
                rep["refusals"].append(f"{inst}: new footprint is {g:.3f} um from hard core {o} (< --min-gap-um {min_gap})")
        rep["moves"].append({"inst": inst, "offset_um": list(moves[inst]), "old_rect_um": list(old), "new_rect_um": list(new),
                             "old_gaps_um": {"N": round(H - old[3], 3), "S": round(old[1], 3), "W": round(old[0], 3), "E": round(W - old[2], 3)},
                             "new_gaps_um": {"N": round(H - new[3], 3), "S": round(new[1], 3), "W": round(new[0], 3), "E": round(W - new[2], 3)},
                             "nearest_core": {"inst": near[0][1], "gap_um": round(near[0][0], 3)} if near else None})
    # Work on a copy: ATTACHED points (strictly inside a moved core's OLD footprint: its own taps / pins) ride with it, as
    # macro_ride.py does in a kit; every other point stays.  VERIFY on the final layout: no non-attached point inside any moved
    # core's NEW footprint (+halo), and no ridden point inside any OTHER hard core.
    out = json.loads(json.dumps(plan))
    tt = out["partition_types"][tn]
    rec = {k: v for k, v in tt.items() if k != "hard_cores"}
    pts = pairs(rec)
    olds = {inst: rect(cores[by[inst][0]]) for inst in moves}
    rode = []
    for p, xy, ref, i0 in pts:
        own = [inst for inst in moves if inside(xy, olds[inst], 0.0)]
        if len(own) > 1:
            rep["refusals"].append(f"plan point {p} = {xy} lies inside the old footprints of several moved cores {own}")
            continue
        if own:
            dx, dy = moves[own[0]]
            ref[i0], ref[i0 + 1] = round(xy[0] + dx, 6), round(xy[1] + dy, 6)
            rode.append({"core": own[0], "path": p, "from": list(xy), "to": [ref[i0], ref[i0 + 1]]})
    rode_by = {r["path"]: r["core"] for r in rode}
    rode_paths = set(rode_by)
    for p, _xy, ref, i0 in pts:
        xy = (float(ref[i0]), float(ref[i0 + 1]))
        for inst in moves:
            if p in rode_paths:
                continue
            if inside(xy, final[inst], halo):
                rep["refusals"].append(f"{inst}: plan point {p} = {xy} lies inside the new footprint (+{halo} um halo)")
            elif inside(xy, olds[inst], halo):
                rep["riders_left_behind"].append({"core": inst, "path": p, "xy": list(xy)})
        if p in rode_paths:
            for o, r in final.items():
                if o == rode_by[p]:
                    continue
                if o not in moves and inside(xy, r, 0.0):
                    rep["refusals"].append(f"ridden point {p} = {xy} lands inside unmoved hard core {o}")
                elif o in moves and inside(xy, r, halo):
                    rep["refusals"].append(f"ridden point {p} = {xy} lands inside the new footprint of moved core {o} (+{halo} um halo)")
    rep["riders_moved"] = rode
    rep["points_scanned"] = len(pts)
    if rep["refusals"]:
        raise ValueError("REFUSED:\n  " + "\n  ".join(rep["refusals"][:40]))
    for h in tt["hard_cores"]:
        if h["inst"] in new_origin:
            h["origin_um"] = list(new_origin[h["inst"]])
    return out, rep


def tap_rebinds(before, after, tol=0.1):
    """TAP-NAME CHECK (KV-PV-REBUILD a3, COORD 12-15): density-mode taps are derived from free area and NAMED BY ENUMERATION, so
    a hard-core move can re-derive them and silently rebind every name-keyed record (clock.tap_offset rows, forwarded-clock export
    sources, die clock landings) to a different physical tap.  before / after: {tap name: (x, y)}.  -> dict(rebound=[(name, old_xy,
    new_xy, dist)], added=[names], removed=[names]); a name rebinds when it exists on both sides and moved more than tol um."""
    rebound = []
    for n in sorted(set(before) & set(after)):
        (x0, y0), (x1, y1) = before[n], after[n]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        if d > tol:
            rebound.append((n, (x0, y0), (x1, y1), round(d, 3)))
    return dict(rebound=rebound, added=sorted(set(after) - set(before)), removed=sorted(set(before) - set(after)))


HERE = Path(__file__).resolve().parent


def tap_positions(raw, plan_path, tn):
    """{tap name: (x, y)} of type tn via schema.tap_grid (the schema.py beside this file); plan_path anchors plan-relative
    references (the plan's directory must hold its plan_of_record siblings: pins/, cores/, ...)."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import schema as S
    P = S.Plan(raw, plan_path)
    return {n: (round(float(x), 3), round(float(y), 3)) for n, x, y in S.tap_grid(P, tn)}


def parse_move(s):
    inst, eq, d = s.partition("=")
    dx, comma, dy = d.partition(",")
    if not (inst and eq and comma):
        raise argparse.ArgumentTypeError(f"--move {s!r}: INST=DX,DY")
    return inst, (float(dx), float(dy))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("out")
    ap.add_argument("--type", required=True)
    ap.add_argument("--move", action="append", type=parse_move, required=True)
    ap.add_argument("--min-gap-um", type=float, default=10.8)
    ap.add_argument("--halo-um", type=float, default=0.5)
    ap.add_argument("--edge-um", type=float, default=4.32)
    ap.add_argument("--note", default="")
    ap.add_argument("--why", required=True)
    ap.add_argument("--tap-tol-um", type=float, default=0.1, help="TAP-NAME CHECK: a tap name rebinds when it moves more than this")
    ap.add_argument("--tap-remap", help="path of a JSON file {old tap name: new tap name} covering EVERY rebinding / removed name; without it a "
                                        "rebind refuses (the remap is recorded in the receipt; applying it to name-keyed records is "
                                        "the caller's job: tap_offset_cover stale removal, fwdclk_repoint)")
    ap.add_argument("--dry", action="store_true", help="check and print the report; write nothing")
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists() and not a.dry:
        print(f"REFUSED: {out} exists (never clobbers)", file=sys.stderr)
        return 2
    moves = dict(a.move)
    if len(moves) != len(a.move):
        print("REFUSED: an inst is named twice", file=sys.stderr)
        return 2
    plan = json.load(open(a.plan_in))
    try:
        new, rep = apply_moves(plan, a.type, moves, a.min_gap_um, a.halo_um, a.edge_um)
    except ValueError as e:
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE {e}", file=sys.stderr)
        return 2
    for m in rep["moves"]:
        print(f"MOVE {m['inst']}: {m['old_rect_um']} -> {m['new_rect_um']}  N-gap {m['old_gaps_um']['N']} -> {m['new_gaps_um']['N']}  "
              f"nearest {m['nearest_core']}")
    print(f"RIDER-CHECK points scanned {rep['points_scanned']}; inside new footprints: 0; attached riders moved: {len(rep['riders_moved'])}; "
          f"near the old footprint and left in place: {len(rep['riders_left_behind'])}")
    for r in rep["riders_moved"]:
        print(f"   rode: {r['core']} {r['path']} {r['from']} -> {r['to']}")
    for r in rep["riders_left_behind"][:12]:
        print(f"   left in place: {r['core']} {r['path']} {r['xy']}")
    # TAP-NAME CHECK: refuse a silent rebind of density-mode tap names
    try:
        tb = tap_positions(plan, a.plan_in, a.type)
        ta = tap_positions(new, a.plan_in, a.type)
    except ImportError as e:
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: TAP-NAME CHECK needs schema.py beside this tool: {e}", file=sys.stderr)
        return 2
    tr = tap_rebinds(tb, ta, a.tap_tol_um)
    rep["tap_check"] = {"before": len(tb), "after": len(ta), "tol_um": a.tap_tol_um, "rebound": [list(r) for r in tr["rebound"]],
                        "added": tr["added"], "removed": tr["removed"]}
    print(f"TAP-NAME CHECK {a.type}: taps {len(tb)} -> {len(ta)}; rebound {len(tr['rebound'])}; added {len(tr['added'])} "
          f"{tr['added'][:6]}; removed {len(tr['removed'])} {tr['removed'][:6]}")
    for n, o, w, d in tr["rebound"]:
        print(f"   REBIND {n}: {o} -> {w}  ({d} um)")
    if tr["rebound"] or tr["removed"]:
        remap = json.load(open(a.tap_remap)) if a.tap_remap else None
        need = [r[0] for r in tr["rebound"]] + tr["removed"]
        missing = [n for n in need if not remap or n not in remap]
        if missing:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: TAP-NAME CHECK: {len(need)} tap name(s) rebind or vanish "
                  f"({', '.join(need[:12])}); name-keyed records would point at other taps. Supply --tap-remap covering "
                  f"{', '.join(missing[:12])}", file=sys.stderr)
            return 2
        bad = sorted(n for n in need if remap[n] not in ta)
        if bad:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --tap-remap maps {', '.join(bad[:12])} to tap names that do not exist "
                  f"after the move", file=sys.stderr)
            return 2
        rep["tap_check"]["remap"] = remap
    if a.dry:
        print("DRY: nothing written")
        return 0
    # the plan schema has additionalProperties false on die (schema.py): no note goes into the plan; --note lives in the receipt
    out.write_text(json.dumps(new, indent=1) + "\n")
    receipt = {"schema": "opentallas.apply_hard_core_move_override.v1", "tool": "apply_hard_core_move_override.py",
               "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "plan_in": str(Path(a.plan_in).resolve()),
               "plan_in_sha256": sha256_file(a.plan_in), "out": str(out.resolve()), "out_sha256": sha256_file(out),
               "type": a.type, "min_gap_um": a.min_gap_um, "halo_um": a.halo_um, "edge_um": a.edge_um,
               "note": a.note, "why": a.why, "report": rep}
    Path(str(out) + ".receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    print(f"APPLY-HARD-CORE-MOVE-OVERRIDE OK type={a.type} moves={len(moves)} plan_in_sha256={receipt['plan_in_sha256'][:12]} "
          f"out={out} out_sha256={receipt['out_sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
