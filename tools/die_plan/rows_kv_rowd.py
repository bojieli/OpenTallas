#!/usr/bin/env python3
"""rows_kv_rowd.py IN OUT REPORT [--stages N] [--hop UM]: KV Row D (CLAND-RSTART-REACH, KV-PCIN 11-29, KV-LANDREACH).

The leg cland_origin -> u_cland_rstart_tx of a pv relay-origin type is one cycle over 1.6 mm (62 buffers at CTS, the largest
pv setup item).  For every partition type with a landing pin `cland_rstart_out`: set landing_relay_tx_stages and seat
u_cland_rstart_tx_p0..p<N-1> along the macro-aware START corridor (kv_start_corridor_event._route, start_obstacle_path
.relay_sites).  N = --stages, else the fewest stages that keep every hop <= --hop.  Nothing is typed by hand.  The stages
shift the START count: regenerate the sidecar's count_aligned table with ca_relay_extra.py on the output plan."""
import argparse
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kv_start_corridor_event as K  # noqa: E402
from start_obstacle_path import length, relay_sites  # noqa: E402

PIN = "cland_rstart_out"


def apply(plan, stages=None, hop=405.0):
    """edits plan in place -> {type: dict(stages, corridor_um, sites, max_hop_um)}; refuses a type that already has stages"""
    rep = {}
    for name, t in sorted(plan["partition_types"].items()):
        ck = t.get("clock") or {}
        pins = {q["name"]: q["xy_um"] for q in (ck.get("landing_contract") or {}).get("pins", [])}
        if PIN not in pins:
            continue
        if t.get("landing_relay_tx_stages"):
            raise ValueError(f"{name}: landing_relay_tx_stages already {t['landing_relay_tx_stages']}")
        o = ck["landing_reader_start"]["origin_rect_um"]
        o = ((o[0] + o[2]) / 2, (o[1] + o[3]) / 2)
        route = K._route(o, pins[PIN], K.corridor_obstacles(t, 4.32, 10.8), *t["outline_um"])
        total = length(route)
        n = stages if stages is not None else max(0, math.ceil(total / hop - 1e-9) - 1)
        if not n:
            continue
        sites = [list(s) for s in relay_sites(route, n, max_hop_um=hop)]
        pts = [list(o)] + sites + [list(pins[PIN])]
        worst = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))
        t["landing_relay_tx_stages"] = n
        for i, s in enumerate(sites):
            t.setdefault("relay_sites", {})[f"u_cland_rstart_tx_p{i}/q"] = s
        rep[name] = dict(stages=n, corridor_um=round(total, 1), sites=sites, max_hop_um=round(worst, 1))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("report")
    ap.add_argument("--stages", type=int); ap.add_argument("--hop", type=float, default=405.0)
    a = ap.parse_args(argv)
    with open(a.plan) as f:
        plan = json.load(f)
    rep = apply(plan, a.stages, a.hop)
    with open(a.out + ".tmp", "w") as f:
        json.dump(plan, f, indent=1); f.write("\n")
    os.replace(a.out + ".tmp", a.out)
    with open(a.report, "w") as f:
        json.dump(rep, f, indent=1)
    print(f"rows_kv_rowd: {len(rep)} types, stages {sorted({v['stages'] for v in rep.values()})}, "
          f"worst hop {max([v['max_hop_um'] for v in rep.values()] or [0])} um")
    return 0 if rep else 3


if __name__ == "__main__":
    sys.exit(main())
