#!/usr/bin/env python3
"""plan_diff.py A.json B.json [--max N] : structural diff of two plans (KV-REFLOW).  Prints, per top-level section and per partition type, how many leaf values
changed / were added / removed and the first rows; lists moved taps (added_taps xy) with distance.  Used to prove that a tap step changed only what it says."""
import json, sys, collections
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 6
chg = collections.defaultdict(list)


def walk(x, y, path, key):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            if k not in x:
                chg[key].append(("add", path + "/" + str(k)))
            elif k not in y:
                chg[key].append(("del", path + "/" + str(k)))
            else:
                walk(x[k], y[k], path + "/" + str(k), key)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            chg[key].append(("len %d->%d" % (len(x), len(y)), path))
            return
        for i, (p, q) in enumerate(zip(x, y)):
            walk(p, q, path + "[%d]" % i, key)
    elif x != y:
        chg[key].append(("val", path, x, y))


for k in set(a) | set(b):
    if k == "partition_types":
        for tn in set(a[k]) | set(b[k]):
            if tn not in a[k] or tn not in b[k]:
                chg["type:" + tn].append(("add/del type", tn)); continue
            walk(a[k][tn], b[k][tn], "", "type:" + tn)
    elif k not in a or k not in b:
        chg["top:" + k].append(("add/del", k))
    else:
        walk(a[k], b[k], "", "top:" + k)
print("sections changed: %d" % len(chg))
for k in sorted(chg):
    v = chg[k]
    print("%-34s %6d changes; first: %s" % (k, len(v), "; ".join(str(r)[:140] for r in v[:2])))
print("--- added taps moved")
for tn in sorted(a["partition_types"]):
    ta = {p["name"]: p["xy"] for p in (a["partition_types"][tn].get("clock") or {}).get("added_taps") or []}
    tb = {p["name"]: p["xy"] for p in (b["partition_types"].get(tn, {}).get("clock") or {}).get("added_taps") or []}
    if ta == tb:
        continue
    ra = sorted(ta.items(), key=lambda kv: int(kv[0][5:])); rb = sorted(tb.items(), key=lambda kv: int(kv[0][5:]))
    for (n1, p1), (n2, p2) in zip(ra, rb):
        d = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        if n1 != n2 or d > 1e-6:
            print("  %s %s -> %s  %s -> %s  moved %.3f um" % (tn, n1, n2, p1, p2, d))
