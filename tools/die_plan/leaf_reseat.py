#!/usr/bin/env python3
"""leaf_reseat.py PLAN RTL_DIR TREE OUT_DIR TYPE[,TYPE...] -- spatial reseat of S81 leaf lanes with bits over the 405 um leg.

Same stage count, widths and cycles: only internal_stations regs_um move.  Coordinate descent over station sites under the
legality rules (inside the outline, clear of hard-core halos, no crowding of other station banks), judged bit-true by
leaf_leg_exact.  Generalises the dsdv t5 hand row (S81-DSDVDENS d2d282fcf71d) to every type with XR-driven escapes.
Writes OUT_DIR/reseat.ops.json (guarded replace ops for row_gate) and reseat.report.json.  Lanes without a station row
cannot be fixed by moving (they need a stage) and are reported with "skip".  A row gate (G0 / bind) still judges legality.
"""
import json, os, random, sys, warnings

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leaf_leg_exact as L

LIM, TGT = 405.0, 399.0


def main(argv):
    plan_path, rtl, tree, out, typelist = argv
    plan = json.load(open(plan_path))
    bud = plan.get("budgets") or {}
    ops, report = [], {}
    for tn in typelist.split(","):
        t = plan["partition_types"][tn]
        dc = L.default_core_of(t)
        pins = L.resolve_core_pins(t, plan_path, None, os.path.join(tree, "physical", "die_plan", "s81"), only=None if dc is None else {dc})
        if dc is not None and dc not in pins:
            raise SystemExit("leaf_reseat: no pin table for %s of %s under %s" % (dc, tn, tree))
        bm = L.bit_map_for_type(t, rtl, pins, ("leafdn", "leafup"))
        W, H = t["outline_um"]
        cores = [(h["origin_um"], h["outline_um"], max(4.32, h.get("halo_um") or 0)) for h in t["hard_cores"]]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = L.LegModel(t, bm, pins, limit=TGT, lanes=list(L.leaf_buses(t, ("leafdn", "leafup"))), relay_credit=True,
                           in_model="plan", type_name=tn, budgets=bud, relay_half=True)
        rows = t["internal_stations"]

        def legal(conn, idx, i, x, y, cand):
            if not (92.0 <= x <= W - 92.0 and 2.16 <= y <= H - 2.16):
                return False
            for (hx, hy), (w, h), mg in cores:
                if hx - mg < x + 90 and x - 90 < hx + w + mg and hy - mg < y < hy + h + mg:
                    return False
            for k, r in enumerate(rows):
                pts = cand if k == idx else r["regs_um"]
                for j, (rx, ry) in enumerate(pts):
                    if k == idx and j == i:
                        continue
                    if abs(ry - y) < 2.16 and abs(rx - x) < 182.16:
                        return False
            return True

        def score(conn, cand):
            r = m.row(conn, regs_um=cand, detail=False)
            over = r["over"]
            ex = sum(o["leg_um"] - TGT for o in over)
            n405 = sum(1 for o in over if o["leg_um"] > LIM)
            return (round(ex + max(0, r["worst_um"] - TGT) * 50, 3), r["n_over"]), r, n405

        for b in list(m.lanes):
            conn = "bus:" + b
            idxs = [k for k, r in enumerate(rows) if r["conn"] == conn]
            base = m.row(conn)
            nbase = sum(1 for o in base["over"] if o["leg_um"] > LIM)
            if not nbase:
                continue
            rec = {"base_worst_um": base["worst_um"], "base_over405": nbase, "n_over_listed": len(base["over"]), "n_over": base["n_over"],
                   "rows_for_conn": len(idxs), "stations": base["n_stations"]}
            report[tn + " " + conn] = rec
            if len(idxs) != 1:
                rec["skip"] = "no station row" if not idxs else "multiple station rows"
                continue
            idx = idxs[0]
            orig = [list(p) for p in rows[idx]["regs_um"]]
            n = len(orig)
            rng = random.Random(1)
            best, bestc, bn = None, None, None

            def descend(cand):
                s, _, n405 = score(conn, cand)
                for step in (160, 80, 40, 20, 10, 4.32, 2.16):
                    improved = True
                    it = 0
                    while improved and it < 60 and s[0] > 0:
                        improved, it = False, it + 1
                        for i in range(n):
                            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                                x = round(cand[i][0] + dx * step, 3); y = round(cand[i][1] + dy * step, 3)
                                if not legal(conn, idx, i, x, y, cand):
                                    continue
                                c2 = [list(p) for p in cand]; c2[i] = [x, y]
                                s2, _, n2 = score(conn, c2)
                                if s2 < s:
                                    cand, s, n405, improved = c2, s2, n2, True
                        # pairs of neighbours moving together
                        if not improved:
                            for i in range(n - 1):
                                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                                    c2 = [list(p) for p in cand]
                                    for j in (i, i + 1):
                                        c2[j] = [round(c2[j][0] + dx * step, 3), round(c2[j][1] + dy * step, 3)]
                                    if not (legal(conn, idx, i, *c2[i], c2) and legal(conn, idx, i + 1, *c2[i + 1], c2)):
                                        continue
                                    s2, _, n2 = score(conn, c2)
                                    if s2 < s:
                                        cand, s, n405, improved = c2, s2, n2, True
                return cand, s, n405

            for trial in range(14):
                if trial == 0:
                    start = orig
                else:
                    start = []
                    for i, (x, y) in enumerate(orig):
                        j = 60 + 25 * trial
                        for _ in range(300):
                            px = x + rng.uniform(-j, j); py = y + rng.uniform(-j, j)
                            px = round(min(max(px, 92), W - 92), 2); py = round(min(max(py, 2.16), H - 2.16), 2)
                            if legal(conn, idx, i, px, py, orig):
                                break
                        else:
                            px, py = x, y
                        start.append([px, py])
                c, s, n405 = descend([list(p) for p in start])
                moved_ok = all(c[i] == orig[i] or legal(conn, idx, i, *c[i], c) for i in range(n))
                if moved_ok and (best is None or (n405, s) < (bn, best)):
                    best, bestc, bn = s, c, n405
                if bn == 0:
                    break
            final = m.row(conn, regs_um=bestc)
            rec.update(new_worst_um=final["worst_um"], new_over405=bn, trials=trial + 1, regs_um=bestc, old=orig,
                       worst_hop=final["worst_hop"])
            print(tn, conn, "over405 %d -> %d worst %.1f -> %.1f (%s) trials %d" % (nbase, bn, base["worst_um"], final["worst_um"], final["worst_hop"], trial + 1), flush=True)
            if bn < nbase:
                ops.append({"op": "replace", "path": "/partition_types/%s/internal_stations/%d/regs_um" % (tn, idx), "old": orig, "value": bestc})
                rows[idx]["regs_um"] = bestc
    os.makedirs(out, exist_ok=True)
    json.dump({"ops": ops}, open(os.path.join(out, "reseat.ops.json"), "w"), indent=1)
    json.dump(report, open(os.path.join(out, "reseat.report.json"), "w"), indent=1)
    print("ops", len(ops))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
