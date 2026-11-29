"""PART-SPREAD gate (HEAD-TILE-R4 11-29, review-1 B1): per-part clock tap arrival spread of a die_trial tree.json.

The model arrival of a tap is the sum of physical_leg.delay_ps from the root to its leaf.  actual_reach and TRUNK-PIN both
passed on HEAD clk_tile9 while the 264 hd_tile parts spread 289-761 ps (base 16-64 ps): nothing measured the arrival
spread inside a part.  The gate compares each part with the same part of the ECO base tree: a part fails when its spread
grows by more than tol_ps over the base.  Without a base tree the spreads are reported only."""
import json
import sys
from collections import defaultdict


def part_spread(tree):
    """tree dict -> {part: (spread_ps, n_taps)}"""
    nodes = {int(k): v for k, v in tree["nodes"].items()}
    arr = {}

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
            base += float((nodes[j].get("physical_leg") or {}).get("delay_ps") or 0.0)
            arr[j] = base
        return arr[path[0]] if path else arr[i]

    by = defaultdict(list)
    for t in tree["taps"]:
        by[t["part"]].append(a(int(t["node"])))
    return {p: (round(max(v) - min(v), 1), len(v)) for p, v in by.items()}


def gate(tree, base=None, tol_ps=40.0):
    """-> dict(verdict PASS|FAIL|REPORT, fails [(part, spread, base_spread)], worst, n)"""
    cur = part_spread(tree)
    ref = part_spread(base) if base is not None else None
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
    t = json.load(open(sys.argv[1]))
    b = json.load(open(sys.argv[2])) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    r = gate(t, b, float(sys.argv[3]) if len(sys.argv) > 3 else 40.0)
    print("PART-SPREAD", json.dumps(r))
    sys.exit(1 if r["verdict"] == "FAIL" else 0)
