#!/usr/bin/env python3
"""rows_kv_pvlanefix.py PLAN_IN PLAN_OUT [--tools DIR] -- after rows_kv_pvside: lanes whose feed-through hop is a few ten um over
reach through a pv slot get their pv slot registers (with their bit-site row) re-spread by coordinate descent, off every hard core
(track offset included), in whole site / row steps.  No register added; only types kv3_pv* are touched.  Run gen.py latency and G0
after it, like after any row that moves stations."""
import argparse
import json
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    import schema as SC
    import check as C
    from die_hop_scan import first_internal_hops, pin_table
    src = Path(a.plan_in)
    raw = json.loads(src.read_text())
    P = SC.Plan(raw, src)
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
