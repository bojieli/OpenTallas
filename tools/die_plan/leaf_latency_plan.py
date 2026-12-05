#!/usr/bin/env python3
"""leaf_latency_plan.py -- clk_rebal.py leaf plan -> capskew_eco_run.py --eco-list rows (SERDES-REP 12-05).

  leaf_latency_plan.py PLAN.json OUT.tsv [--min-ps 8] [--max-cells 14]

PLAN.json = clk_rebal.py solve --level leaf output (add_ps = FF-corner latency to add in front of the leaf clock driver).  Each leaf gets a
chain of HB4xp67 (FF 33 ps) + BUFx4 (FF 12 ps) cells between the clock net and the leaf buffer input A; row = CK <leaf inst> A <cells>.
The post-route clock-branch rebalance (RCK-REBALANCE insert step): same insert / guides / incremental route / sign-off as the capskew ECO.
"""
import json, sys
H_FF, B_FF = 33.0, 12.0

def chain(add_ps, max_cells):
    nh = int(add_ps // H_FF)
    rem = add_ps - nh * H_FF
    nb = int(round(rem / B_FF))
    if nb * B_FF > rem + 6 and nb:
        nb -= 1
    cells = ["HB4xp67_ASAP7_75t_R"] * nh + ["BUFx4_ASAP7_75t_R"] * nb
    return cells[:max_cells]

def main(argv):
    min_ps, max_cells = 8.0, 14
    a = [x for x in argv[1:]]
    for k, v in (("--min-ps", 0), ("--max-cells", 1)):
        if k in a:
            i = a.index(k); val = float(a[i + 1]); del a[i:i + 2]
            if v == 0: min_ps = val
            else: max_cells = int(val)
    plan = json.load(open(a[0]))
    rows, tot, ncell = [], 0.0, 0
    for leaf, add in sorted(plan["add_ps"].items(), key=lambda kv: -kv[1]):
        if add < min_ps:
            continue
        c = chain(add, max_cells)
        if not c:
            continue
        rows.append("CK\t%s\tA\t%s" % (leaf, ",".join(c))); ncell += len(c); tot += add
    open(a[1], "w").write("\n".join(rows) + ("\n" if rows else ""))
    print("leaf_latency_plan: %d leaves, %d cells, max add %.1f ps FF, predicted margin %s (before %s)" % (
        len(rows), ncell, max(plan["add_ps"].values()) if plan["add_ps"] else 0, plan.get("margin_after_predicted"), plan.get("margin_before")))

if __name__ == "__main__":
    main(sys.argv)
