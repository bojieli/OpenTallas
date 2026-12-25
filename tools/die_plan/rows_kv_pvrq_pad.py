#!/usr/bin/env python3
"""rows_kv_pvrq_pad.py IN OUT --table kv_pvrq_pad.json   (KVC1 12-08)
ROW: the boot compiler (kv_boot_v36.path_members, key pvrq_<stack>_<p>) needs the native vport to capture pr_t and pr_valid of one request on ONE
edge: landed stages + sink input pipe of the two members equal.  The stretch deepened one member's lane more than the other's on 8 of 16 vports.
Per table row the SHORTER member's sink relay_depth (inst vport_<E|W>, port pr_t|pr_valid) grows by `add` cycles (a new row when the type has none).
Nothing else moves (the sink-side pipe belongs to exactly that member's sink bits)."""
import json, sys
a = sys.argv
IN, OUT, TAB = a[1], a[2], a[a.index("--table") + 1]
plan = json.load(open(IN))
rows = json.load(open(TAB))
for r in rows:
    t = plan["partition_types"][r["type"]]
    rd = t.setdefault("relay_depth", [])
    hit = [x for x in rd if x.get("inst") == r["inst"] and x.get("port") == r["port"] and x.get("side") == "sink"]
    assert len(hit) <= 1, r
    if hit:
        hit[0]["D"] += r["add"]
        hit[0]["note"] = (hit[0].get("note") or "") + " | KVC1 pvrq pad +%d (%s)" % (r["add"], r["face"])
    else:
        rd.append({"inst": r["inst"], "port": r["port"], "side": "sink", "bits": r["bits"], "D": r["add"], "ingress_bus": r["ingress_bus"],
                   "note": "KVC1 pvrq pad +%d: %s pr_t / pr_valid arrive on one edge (lane %s)" % (r["add"], r["face"], r["lane"])})
json.dump(plan, open(OUT, "w"), separators=(",", ":"))
open(OUT, "a").write("\n")
print("pvrq pad rows applied:", len(rows))
