#!/usr/bin/env python3
"""cases for tb_qc_start_legs from the published reset table (wf_table.json): checks the table's own arithmetic
(release(child) = release(parent) + entry + K), then prints one line per case: DOM SA KA SB KB TAG."""
import json, re, sys, itertools
d = json.load(open(sys.argv[1])); P = d["parts"]; root = d["root"]
bad = []
for n, p in P.items():
    if p.get("parent") is None: continue
    if p["release"] != P[p.get("parent")]["release"] + p["entry_stages"] + p["depth_K"]:
        bad.append(n)
if bad:
    print("TABLE-ARITHMETIC-FAIL", len(bad), bad[:5], file=sys.stderr); sys.exit(2)
def cr(p): return list((p.get("core_release") or {}).values()) or [p["release"]]   # a partition without hard cores: its taps release at R
cores = sorted({v for p in P.values() for v in cr(p)})
S = [r - d["sync_stages"] for r in cores]        # stages after the root synchroniser
cases = []
def kind(n):
    """receiving leaf of a block, from the TYPE in the QC bind: su_lane hard cores sit in the *_su_l0/_su_l1 types (synchronous su_lane
    landing, 0), the coll_fold slices in coll_core (synchronous fold leaf, 1); every other type has neither: depth-only, leaf kind 0."""
    t = P[n]["type"]
    return 1 if t == "coll_core" else 0
# tp8 (async, kind 2) is not in the QC bound top (ot_coll_tp8 is not on the QC path): kept only in the single-leg bench and the domain cases
# every distinct depth at least once, each paired with the next one (talking pair = the pair differs by the published delta)
for a, b in zip(S, S[1:] + S[:1]):
    cases.append((2, a, 0, b, 1, "depth"))
# parent -> child partitions: the published release difference
for n, p in sorted(P.items()):
    if p.get("parent"):
        a = min(cr(P[p.get("parent")])) - 2; b = min(cr(p)) - 2
        cases.append((2, a, kind(p.get("parent")), b, kind(n), "parent-child:" + p.get("parent") + ">" + n))
# equal release, different chain split (K / entry differ): must rise on the same edge
by = {}
for n, p in P.items():
    by.setdefault(min(cr(p)), []).append(n)
for r, l in sorted(by.items()):
    ks = {(P[n].get("depth_K"), P[n]["entry_stages"]) for n in l}
    if len(ks) > 1: cases.append((2, r - 2, kind(l[0]), r - 2, kind(l[1]), "equal-release-%d:%s,%s" % (r, l[0], l[1])))
# all five domain offsets on the shortest, the median and the longest pair
for dom in range(5):
    for a, b in ((S[0], S[1]), (S[len(S)//2], S[len(S)//2 + 1]), (S[-2], S[-1])):
        cases.append((dom, a, 0, b, 1, "domain"))
for a, b in ((S[0], S[1]), (S[-2], S[-1])):
    cases.append((2, a, 2, b, 2, "tp8-reference"))
for c in cases: print(*c)
