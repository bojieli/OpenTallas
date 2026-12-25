#!/usr/bin/env python3
"""s81_t40_extra_cycle.py SIDECAR_IN PLAN_IN SIDECAR_OUT PLAN_OUT [--type T]   (DIE-S81-KV 12-12)

One extra cycle on t40 (12-03 multicycle rule).  After the S81 die-frame stretch the plan collector root of
ot_s81sl_leaf__t40__clf8bbdae1 is rst_n_t44 at depth 15, while the asbuilt clock-landing sidecar keeps rst_n_t40 at depth 14: the
bind measures collector egress from the sidecar root (741 um > R4 300 um) and plan_keyed_root refuses a root of another depth.  This row
re-keys the sidecar row to the plan: collector_root_node = plan root (the accepted extra cycle) and every collector child (node, tap,
xy_um) and local source (node, tap) = those of the plan landing_contract.  The sidecar is written to a NEW file (the recorded one stays
read-only and unchanged); the plan gets a note on the type.  The changed-field count excludes the root."""
import argparse
import copy
import json
import sys

TYPE = "ot_s81sl_leaf__t40__clf8bbdae1"
LABEL = "one extra cycle on t40 (12-03 rule): sidecar collector root rst_n_t40 (depth 14) -> plan root (depth 15)"


def apply_row(sidecar, plan, tn=TYPE):
    sc = copy.deepcopy(sidecar)
    pl = copy.deepcopy(plan)
    row = sc["collector"]["types"][tn]
    lc = pl["partition_types"][tn]["clock"]["landing_contract"]
    changes = []
    old_root, new_root = row.get("collector_root_node"), lc["collector_root_node"]
    row["collector_root_node"] = new_root
    if len(row["children"]) != len(lc["collector_children"]):
        raise ValueError("children count %d != plan %d" % (len(row["children"]), len(lc["collector_children"])))
    for c, pc in zip(row["children"], lc["collector_children"]):
        if c["part"] != pc["part"] or c["index"] != pc["index"]:
            raise ValueError("child mismatch %s/%s" % (c["part"], pc["part"]))
        for k in ("node", "tap", "xy_um"):
            if c.get(k) != pc.get(k):
                changes.append(("child%d" % c["index"], k, c.get(k), pc.get(k)))
                c[k] = pc.get(k)
    ps = {s["name"]: s for s in lc["collector_local_sources"]}
    for c in row["local_sources"]:
        pc = ps[c["name"]]
        for k in ("node", "tap"):
            if c.get(k) != pc.get(k):
                changes.append(("source:" + c["name"], k, c.get(k), pc.get(k)))
                c[k] = pc.get(k)
    row["note_extra_cycle"] = LABEL
    t = pl["partition_types"][tn]
    t["note"] = (t.get("note", "") + " | " + LABEL).strip(" |")
    return sc, pl, changes, (old_root, new_root)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("sidecar_in")
    ap.add_argument("plan_in")
    ap.add_argument("sidecar_out")
    ap.add_argument("plan_out")
    ap.add_argument("--type", default=TYPE)
    a = ap.parse_args(argv)
    sc, pl, ch, roots = apply_row(json.load(open(a.sidecar_in)), json.load(open(a.plan_in)), a.type)
    json.dump(sc, open(a.sidecar_out, "w"), separators=(",", ":"))
    json.dump(pl, open(a.plan_out, "w"), separators=(",", ":"))
    for c in ch:
        print("CHANGE", *c)
    print("ROOT %s -> %s | changed fields (root excluded): %d" % (roots[0], roots[1], len(ch)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
