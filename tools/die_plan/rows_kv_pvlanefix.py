#!/usr/bin/env python3
"""rows_kv_pvlanefix.py PLAN_IN PLAN_OUT [--tools DIR] -- after rows_kv_pvside: (1) soft landing bands the re-arrangement put under a
hard core move off it (G0 landing_band_core); (2) lanes whose feed-through hop is a few ten um over
reach through a pv slot get their pv slot registers (with their bit-site row) re-spread by coordinate descent, off every hard core
(track offset included), in whole site / row steps.  No register added; only types kv3_pv* are touched.  Run gen.py latency and G0
after it, like after any row that moves stations."""
import argparse
import json
import os
import sys
from pathlib import Path

import rows_kv_pvside as R

STEPS = (43.2, 17.28, 8.64, 4.32, 1.08, 0.54)
SOFT = 40.0


def _onto(q, dx, dy, boxes):
    """the moved point would NEWLY stand on a core or inside its clearance (a point that already stands beside / under a core's
    edge, e.g. within the track offset, may still move along that side or off it)"""
    x, y = q[0] + dx, q[1] + dy
    for b in boxes:
        def near(u, v):
            return b[0] - 1.6 < u < b[2] + 0.2 and b[1] - 0.6 < v < b[3] + 0.2

        def on(u, v):
            return b[0] - 1.404 < u < b[2] and b[1] - 0.27 < v < b[3]
        def inside(u, v):
            return b[0] < u < b[2] and b[1] < v < b[3]
        if (inside(x, y) and not inside(q[0], q[1])) or (on(x, y) and not on(q[0], q[1])) or (near(x, y) and not near(q[0], q[1])):
            return True
    return False


def descend(slots, hops, reach=405.0, steps=STEPS, rounds=60):
    """slots: [(type dict, ft slot dict)] the lane crosses; hops(): the lane's hop lengths now.  Moves one register (and its bit
    sites) at a time while that lowers the sum of squared lengths above reach - SOFT (this levels neighbouring hops, so an excess
    can be passed on along the chain) and stops as soon as nothing is over reach.  -> (excess before, excess after)"""
    def measure():
        h = hops()
        return sum(max(v - reach, 0.0) for v in h), sum(max(v - (reach - SOFT), 0.0) ** 2 for v in h)

    e0, score = measure()
    e = e0
    for step in steps:
        for _round in range(rounds):
            if e <= 0.001:
                return e0, e
            improved = False
            for t, f in slots:
                boxes = R.physical_boxes(t)
                W, H = t["outline_um"]
                regs = f.get("regs_um") or []
                sites = f.get("bit_sites_um") or []
                off = len(regs) - len(sites)
                for k in range(len(regs)):
                    row = sites[k - off] if sites and 0 <= k - off < len(sites) else []
                    pts = [regs[k]] + [q for q in row if isinstance(q, list)]
                    for dx, dy in ((step, 0), (-step, 0), (0, step), (0, -step)):
                        dx, dy = round(dx / R.SITE_X) * R.SITE_X, round(dy / R.ROW_Y) * R.ROW_Y
                        if any(not (0 <= q[0] + dx <= W and 0 <= q[1] + dy <= H) or _onto(q, dx, dy, boxes) for q in pts):
                            continue
                        old = [(q[0], q[1]) for q in pts]
                        for q in pts:
                            q[0], q[1] = round(q[0] + dx, 4), round(q[1] + dy, 4)
                        n, sc = measure()
                        if sc < score - 1e-3:
                            e, score, improved = n, sc, True
                            break
                        for q, o in zip(pts, old):
                            q[0], q[1] = o
            if not improved:
                break
    return e0, e


def _ov(a, b):
    return a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6


def _soft_rects(t):
    """[(holder, key)] of every soft landing rect of a type (a band realised by a hard core keeps its rect)"""
    lc = (((t.get("clock") or {}).get("landing_contract")) or {})
    out = []
    hard = {str(h.get("inst", ""))[3:] for h in t.get("hard_cores") or [] if str(h.get("inst", "")).startswith("cl_")}
    for bus, b in sorted((lc.get("bands") or {}).items()):
        if not isinstance(b, dict) or bus in hard or b.get("hard_core"):
            continue
        if b.get("rects_um"):
            out += [(b["rects_um"], i) for i in range(len(b["rects_um"]))]
        elif b.get("rect_um"):
            out.append((b, "rect_um"))
    for g in ((lc.get("native_stage_groups") or {}).get("groups") or []):
        if g.get("rect_um"):
            out.append((g, "rect_um"))
    gr = lc.get("group_rects_um") or {}
    out += [(gr, k) for k in sorted(gr)]
    return out


def clear_bands(t, boxes=None, step=4.32):
    """G0 landing_band_core: a soft landing band never lies under a hard core / macro.  Every such band moves, same size, to the
    nearest position that is off every box (and off the other bands where there is room).  boxes: placement boxes of the type
    (default: the hard cores).  -> (moved, left over a core)"""
    boxes = list(boxes) if boxes is not None else R.physical_boxes(t)
    W, H = t["outline_um"]
    rects = _soft_rects(t)
    moved = left = 0
    for holder, key in rects:
        r = holder[key]
        if not any(_ov(r, b) for b in boxes):
            continue
        w, h = r[2] - r[0], r[3] - r[1]
        others = [o[k] for o, k in rects if o[k] is not r]
        best = None
        near = [b for b in boxes]
        cands = [(r[0], r[1])]
        for b in near:                                   # flush against each side of each box, sliding along it
            for y in (r[1], b[1], b[3] - h, b[3] + 0.54, b[1] - h - 0.54):
                cands += [(b[0] - w - 0.54, y), (b[2] + 0.54, y)]
            for x in (r[0], b[0], b[2] - w):
                cands += [(x, b[1] - h - 0.54), (x, b[3] + 0.54)]
        n = int(600 / (4 * step))
        cands += [(r[0] + i * 4 * step, r[1] + j * 4 * step) for i in range(-n, n + 1) for j in range(-n, n + 1)]
        for strict in (True, False):
            for x, y in cands:
                q = (x, y, x + w, y + h)
                if x < 0 or y < 0 or q[2] > W or q[3] > H or any(_ov(q, b) for b in boxes):
                    continue
                if strict and any(_ov(q, o) for o in others):
                    continue
                d = abs(x - r[0]) + abs(y - r[1])
                if best is None or d < best[0]:
                    best = (d, q)
            if best:
                break
        if best:
            holder[key] = [round(v, 4) for v in best[1]]
            moved += 1
        else:
            left += 1
    return moved, left


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    ap.add_argument("--repo", default=os.environ.get("OT_REPO_ROOT", "."), help="tree holding lefs and sink bins")
    ap.add_argument("--plan-dir", help="directory of the files referenced beside the plan; default: PLAN_IN's")
    a = ap.parse_args(argv)
    if a.plan_dir and not Path(a.plan_dir).is_dir():
        raise SystemExit(f"PVLANEFIX: --plan-dir {a.plan_dir} is not a directory")
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    import schema as SC
    import check as C
    from die_hop_scan import first_internal_hops, pin_table
    src = Path(a.plan_in)
    raw = json.loads(src.read_text())
    here = Path(a.plan_dir).resolve() / src.name if a.plan_dir else src     # only its directory is used to resolve references
    R.require_inputs(here, raw, [t for t in raw["partition_types"] if t.startswith("kv3_pv")], a.repo)
    P = SC.Plan(raw, here)
    reach = float(P.reach)
    tables = {}

    def pv(x):
        return P.parts[x["part"]]["type"].startswith("kv3_pv")

    def slot_of(x):
        tn = P.parts[x["part"]]["type"]
        return tn, next(s for s in P.types[tn]["ft_slots"] if s["name"] == x["slot"])

    def lane_hops(lid):
        _pts, regs, xs = C.lane_geometry(P, lid)
        first = []
        for x in xs:
            if pv(x):
                tn, slot = slot_of(x)
                if tn not in tables:
                    tables[tn] = pin_table(P, tn)
                first += [d for _b, d in first_internal_hops(P, tn, slot, pins=tables[tn])[:1]]
        return list(C.lane_pin_hops(P, lid, regs)) + first, xs

    from placement_obstacles import placement_boxes
    bands = {}
    for n, t in raw["partition_types"].items():
        if n.startswith("kv3_pv") and t.get("hard_cores"):
            boxes = [[float(v) for v in b] for b in placement_boxes(t).values()]
            m, left = clear_bands(t, boxes)
            if m or left:
                bands[n] = (m, left)
    print("PVBANDS moved / left under a core per type:", bands)
    P = SC.Plan(raw, here)
    log = []
    for lid in list(P.lanes):
        try:
            h, xs = lane_hops(lid)
            e = sum(max(v - reach, 0.0) for v in h)
        except Exception:  # noqa: BLE001  (a lane without feed-through geometry is not this row's business)
            continue
        if e <= 0.001 or not any(pv(x) for x in xs):
            continue
        slots = [(P.types[slot_of(x)[0]], slot_of(x)[1]) for x in xs if pv(x)]
        before, after = descend(slots, lambda: lane_hops(lid)[0], reach)
        log.append(dict(lane=lid, excess_before_um=round(before, 2), excess_after_um=round(after, 2)))
    Path(a.plan_out).write_text(json.dumps(raw) + "\n")
    print("PVLANEFIX", len(log), "lanes over reach:", log)
    return 0


if __name__ == "__main__":
    sys.exit(main())
