#!/usr/bin/env python3
"""rows_qc_glue_leg405.py (QC-R3-GLUE 11-29; classes C-RELAY-SEAT + C-LEG405 on the QC type glue) -- row_gate script row.

  rows_qc_glue_leg405.py IN_PLAN OUT_PLAN REPORT --sites-plan PLAN2 [--type glue] [--obs-stage] [--max-move-um 2000]

Two plan edits, both from tools (no hand seats), zero added cycles:
  A. RELAY RE-SITE.  PLAN2 is the OUT_PLAN of `type_relay_sites.py --pipes` run on the type's placed geometry dump
     (REVIEW-NOW-QC 77f2 place probe, AUTO-GEOM geom.tsv).  Every relay_sites key of PLAN2[type] replaces / is added to
     the input plan's relay_sites of the same type: one even-hop site per bit for the u_lpad_ / u_pd / u_ist_ / u_d<D>_
     chains that the probe left to free placement (relay_collapse 74).  Idempotent.
  B. --obs-stage: partition_types[type].verilog_defines += OT_EMBED_SEL_COPIES (QC-GLUE 11-25 OBS-STAGE, main 8f2588a878,
     miter-proven: 32 keep_hierarchy copies of the rope select, no cycle change).  Closes the embed_code_q setup class (TT -73..-82).
Nothing else changes.  The report lists the keys added / changed / unchanged and the largest move in um.
"""
import argparse
import json
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
for a in ("inp", "out", "report"):
    ap.add_argument(a)
ap.add_argument("--sites-plan")
ap.add_argument("--guides-plan", help="OUT_PLAN of guide_homes.py: its partition_types[type].placement_guides are copied (r1)")
ap.add_argument("--type", default="glue")
ap.add_argument("--obs-stage", action="store_true")
ap.add_argument("--max-move-um", type=float, default=2000.0, help="refuse a re-site that moves an existing key farther than this")
A = ap.parse_args()

raw = json.loads(Path(A.inp).read_bytes())
sites = json.loads(Path(A.sites_plan).read_bytes())["partition_types"][A.type]["relay_sites"] if A.sites_plan else {}
t = raw["partition_types"][A.type]
rs = t.setdefault("relay_sites", {})
rep = dict(guides=0, type=A.type, keys_in_sites=len(sites), added=0, changed=0, unchanged=0, max_move_um=0.0, obs_stage=False)
for k, v in sites.items():
    old = rs.get(k)
    if old is None:
        rep["added"] += 1
    elif [round(x, 3) for x in old] == [round(x, 3) for x in v]:
        rep["unchanged"] += 1
        continue
    else:
        mv = abs(old[0] - v[0]) + abs(old[1] - v[1])
        if mv > A.max_move_um:
            sys.exit(f"REFUSED {A.type} {k}: moves {mv:.0f} um (> {A.max_move_um:g})")
        rep["changed"] += 1
        rep["max_move_um"] = max(rep["max_move_um"], round(mv, 1))
    rs[k] = [round(float(v[0]), 3), round(float(v[1]), 3)]
if sites:
    t["relay_sites"] = dict(sorted(rs.items()))
if A.guides_plan:
    g = json.loads(Path(A.guides_plan).read_bytes())["partition_types"][A.type]["placement_guides"]
    t["placement_guides"] = g
    rep["guides"] = len(g)
if A.obs_stage:
    d = t.setdefault("verilog_defines", [])
    if "OT_EMBED_SEL_COPIES" not in d:
        d.append("OT_EMBED_SEL_COPIES")
    rep["obs_stage"] = True
Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
print(json.dumps(rep))
