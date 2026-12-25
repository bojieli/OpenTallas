#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): KV-AREA-C1: delete the old die clock-mesh reservations (clock.die_islands_um and clock.reserved_sites_um rows of
kind die_clock_tree) in types that are rebuilt anyway.  Every other type and every other kind (channel_keepout) is
left byte-identical.  DIE-S81-KV 12-08: its die tree uses none of them; kits of these types need the die_bays lattice (OT_GEN_DIE_BAYS=1).
Usage: PLAN_IN PLAN_OUT REPORT [--types REGEX]"""
import argparse, json, re

REBUILT = r"^kv3_(hg($|_)|pv|hub_(C|Wo|Eo|Wi|Ei)$|sys_c$|io_ft)"


def drop(plan, rx=REBUILT):
    rep = {}
    for name, t in plan["partition_types"].items():
        c = t.get("clock") or {}
        if not re.match(rx, name):
            continue
        isl = c.pop("die_islands_um", None) or []
        rows = c.get("reserved_sites_um") or []
        keep = [r for r in rows if r.get("kind") != "die_clock_tree"]
        if len(keep) != len(rows):
            if keep:
                c["reserved_sites_um"] = keep
            else:
                del c["reserved_sites_um"]
        if isl or len(keep) != len(rows):
            rep[name] = {"die_islands": len(isl), "die_clock_tree_sites": len(rows) - len(keep), "kept": len(keep)}
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--types", default=REBUILT)
    a = ap.parse_args()
    p = json.load(open(a.plan_in))
    rep = drop(p, a.types)
    json.dump(p, open(a.plan_out, "w"), indent=1)
    drops = ["partition_types.%s.clock.%s*" % (t, k) for t in rep for k in ("die_islands_um", "reserved_sites_um")]
    json.dump(dict(types=rep, violations=[], tap_types=[], intended_drops=drops), open(a.report, "w"), indent=1)
    print("KV_DROPMESH types %d die_islands %d die_clock_tree_sites %d" % (len(rep), sum(v["die_islands"] for v in rep.values()), sum(v["die_clock_tree_sites"] for v in rep.values())))
