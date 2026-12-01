"""PART-SPREAD gate (HEAD-TILE-R4 11-29, review-1 B1): per-part clock tap arrival spread of a die_trial tree.json.

The model arrival of a tap is the DME stage model the tree was balanced with: per leg its physical_leg.delay_ps (else
the stage model) + kf per extra fanout of the driving node, + the tap wire t1*d + t2*d^2 from the leaf to the tap pin
(review-2 W2: the leg delays alone read 56-96 ps on a tree whose model spread is 4-9 ps).  `routed_spread` reads routed
arrivals (OT_EDGES v1 T rows) instead.  actual_reach and TRUNK-PIN both
passed on HEAD clk_tile9 while the 264 hd_tile parts spread 289-761 ps (base 16-64 ps): nothing measured the arrival
spread inside a part.  The gate compares each part with the same part of the ECO base tree: a part fails when its spread
grows by more than tol_ps over the base.  Without a base tree the spreads are reported only."""
import json
import sys
from collections import defaultdict


DEFAULT_CAL = dict(leg=[8.8, 0.24, 0.0, 10.0], tap=[0.1466, 0.000484])     # tree_eco.DEFAULT_CAL


def _leg(cal, L, rep):
    import math
    d0, k1, k2, _ = (float(x) for x in cal["leg"])
    n = max(1, int(math.ceil(L / rep - 1e-9)))
    return n * d0 + k1 * L + k2 * L * L / n


def part_spread(tree, cal=None, rep_um=150.0):
    """tree dict -> {part: (spread_ps, n_taps)} on the DME stage model (cal = ot_clk_stage_cal.json {leg, tap})"""
    cal = cal or DEFAULT_CAL
    kf = float(cal["leg"][3])
    t1, t2 = (float(x) for x in cal["tap"])
    nodes = {int(k): v for k, v in tree["nodes"].items()}
    arr = {}

    def leg(j):
        v = nodes[j]
        p = nodes[v["parent"]]
        pl = v.get("physical_leg") or {}
        d = float(pl["delay_ps"]) if pl.get("delay_ps") is not None else \
            _leg(cal, abs(p["x"] - v["x"]) + abs(p["y"] - v["y"]), rep_um)
        return d + kf * max(0, len(p.get("kids") or []) - 1)

    def a(i):
        path = []
        while i not in arr:
            v = nodes[i]
            if v.get("parent") is None:
                arr[i] = 0.0
                break
            path.append(i)
            i = v["parent"]
        base = arr[i]
        for j in reversed(path):
            base += leg(j)
            arr[j] = base
        return arr[path[0]] if path else arr[i]

    by = defaultdict(list)
    for t in tree["taps"]:
        v = nodes[int(t["node"])]
        dt = abs(v["x"] - t["xy"][0]) + abs(v["y"] - t["xy"][1]) if t.get("xy") and "x" in v else 0.0
        by[t["part"]].append(a(int(t["node"])) + t1 * dt + t2 * dt * dt)
    return {p: (round(max(v) - min(v), 1), len(v)) for p, v in by.items()}


def routed_spread(arr_text):
    """OT_EDGES v1 arrival file text -> {part: (spread_ps, n_taps)} on the routed late arrival of each tap port
    (T rows: port late early slew; port t_<part>__<tap>)"""
    by = defaultdict(list)
    for ln in arr_text.splitlines():
        x = ln.split()
        if len(x) >= 3 and x[0] == "T" and x[1].startswith("t_") and "__" in x[1]:
            by[x[1][2:].rsplit("__", 1)[0]].append(float(x[2]))
    return {p: (round(max(v) - min(v), 1), len(v)) for p, v in by.items()}


def gate(tree, base=None, tol_ps=40.0, cal=None):
    """-> dict(verdict PASS|FAIL|REPORT, fails [(part, spread, base_spread)], worst, n)"""
    cur = part_spread(tree, cal)
    ref = part_spread(base, cal) if base is not None else None
    fails = []
    if ref is not None:
        for p, (sp, _) in cur.items():
            b = ref.get(p, (None,))[0]
            if b is not None and sp > b + tol_ps:
                fails.append((p, sp, b))
    fails.sort(key=lambda f: -(f[1] - f[2]))
    worst = max(cur.items(), key=lambda kv: kv[1][0]) if cur else None
    return dict(verdict="REPORT" if ref is None else "FAIL" if fails else "PASS", tol_ps=tol_ps, parts=len(cur),
                compared=0 if ref is None else sum(1 for p in cur if p in ref), fails=len(fails), worst_fails=fails[:20],
                worst=None if worst is None else [worst[0], worst[1][0]])


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tree", help="tree.json, or with --routed an OT_EDGES v1 arrival file")
    ap.add_argument("base", nargs="?", help="eco base tree.json (gate); omitted or - = report only")
    ap.add_argument("--tol-ps", type=float, default=40.0)
    ap.add_argument("--stage-cal", help="ot_clk_stage_cal.json {leg, tap}")
    ap.add_argument("--routed", action="store_true", help="per-part spread of routed arrivals (report only)")
    a = ap.parse_args()
    if a.routed:
        sp = routed_spread(open(a.tree).read())
        v = sorted(x[0] for x in sp.values())
        print("PART-SPREAD routed", json.dumps(dict(parts=len(sp), min=v[0], p50=v[len(v) // 2], max=v[-1],
                                                     worst=max(sp, key=lambda p: sp[p][0]))))
        sys.exit(0)
    cal = json.load(open(a.stage_cal)) if a.stage_cal else None
    t = json.load(open(a.tree))
    b = json.load(open(a.base)) if a.base and a.base != "-" else None
    r = gate(t, b, a.tol_ps, cal)
    print("PART-SPREAD", json.dumps(r))
    sys.exit(1 if r["verdict"] == "FAIL" else 0)
