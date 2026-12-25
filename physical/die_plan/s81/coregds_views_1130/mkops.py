#!/usr/bin/env python3
"""Guarded pointer ops for the S81 hard-core views with core GDS (S81-COREGDS 11-30).
  mkops.py PLAN OUT.json {nnfd|crs4|col3} [--after OPS.json ...]   (--after: rows applied to PLAN first, ops then compose on them)"""
import json, sys, collections
C = "physical/die_plan/s81/coregds_views_1130/"
RT = "physical/ref_tile/"
N = "physical/die_plan/s81/pin_eol_fix_views_1129/dsfd_node_NNfd_1b30415d/dsfd_node_NNfd"
CR = RT + "s81coll_cfifo_crs4/views/dsfd_cfifo_crs4/dsfd_cfifo_crs4"
NF = RT + "s81net_node_nnfd/views/dsfd_node_NNfd/dsfd_node_NNfd"
MAP = {"nnfd": {NF + ".lef": N + ".lef", "physical/die_plan/s81/pin_eol_fix_views_1125d/dsfd_node_NNfd.lef": N + ".lef", NF + "_tt.lib": N + "_tt.lib", NF + "_ff.lib": N + "_ff.lib",
                "physical/die_plan/s81/pin_eol_fix_views_1125d/dsfd_node_NNfd_tt.lib": N + "_tt.lib"},
       "crs4": {CR + ".lef": C + "dsfd_cfifo_crs4/61a548a2c002/dsfd_cfifo_crs4.lef",
                "physical/die_plan/s81/pin_eol_fix_views_1125b/dsfd_cfifo_crs4_abc3a50d/dsfd_cfifo_crs4.lef": C + "dsfd_cfifo_crs4/61a548a2c002/dsfd_cfifo_crs4.lef",
                CR + "_tt.lib": C + "dsfd_cfifo_crs4/61a548a2c002/dsfd_cfifo_crs4_tt.lib", CR + "_ff.lib": C + "dsfd_cfifo_crs4/61a548a2c002/dsfd_cfifo_crs4_ff.lib"},
       "col3": {"physical/die_plan/s81/cores/views/col3_c_pw_1115/ot_v41_bf_col3_c/ot_v41_bf_col3_c.lef": C + "ot_v41_bf_col3_c/636e126ac57e/ot_v41_bf_col3_c.lef"}}
MASTER = {"nnfd": "dsfd_node_NNfd", "crs4": "dsfd_cfifo_crs4", "col3": "ot_v41_bf_col3_c"}
esc = lambda k: str(k).replace("~", "~0").replace("/", "~1")
plan, out, which = sys.argv[1:4]
raw = json.load(open(plan))
if "--after" in sys.argv:
    for f in sys.argv[sys.argv.index("--after") + 1:]:
        o = json.load(open(f)); o = o["ops"] if isinstance(o, dict) else o
        for x in o:
            p = [s.replace("~1", "/").replace("~0", "~") for s in x["path"].split("/")[1:]]
            t = raw
            for s in p[:-1]:
                t = t[int(s)] if isinstance(t, list) else t[s]
            k = int(p[-1]) if isinstance(t, list) else p[-1]
            if x["op"] == "replace" and t[k] == x.get("old"):
                t[k] = x["value"]
m = MAP[which]; ops = []; other = collections.Counter()
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, path + "/" + esc(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + "/%d" % i)
    elif isinstance(o, str):
        if o in m: ops.append(dict(op="replace", path=path, old=o, value=m[o]))
        elif o.split("/")[-1] in (MASTER[which] + ".lef", MASTER[which] + "_tt.lib", MASTER[which] + "_ff.lib"): other[o] += 1
walk(raw, "")
json.dump(dict(ops=ops), open(out, "w"))
print(which, "ops", len(ops), "types", len({x["path"].split("/")[2] for x in ops if x["path"].startswith("/partition_types/")}),
      "non-type paths", sum(not x["path"].startswith("/partition_types/") for x in ops), "other refs", dict(other))
