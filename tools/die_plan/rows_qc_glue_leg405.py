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
  C. --move-core INST X Y (QC-R3-GLUE-R2 11-29): new origin of one hard core of the type.  The guides pull a module to its pins; a macro of that
     module left at its old place keeps a macro<->logic zero-cycle leg (g50 probe: u_sys_face.u_ot_pr_core.u_rom 780 um, 17 bits over one cycle).
     Refused when the moved macro leaves the outline, overlaps another hard core (halo grown) or covers a guide box; relay sites that fall in it
     are moved to the nearest side of the halo-grown macro (reported as sites_pushed).
Run with OT_BIND_YOSYS unset (qualified native Yosys on every host); a lane-private Yosys pin broke gate g2e (path deleted, elab rc 1).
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
ap.add_argument("--move-core", nargs=3, action="append", default=[], metavar=("INST", "X", "Y"))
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
HALO = 6.0
w, h = (float(v) for v in t["outline_um"]) if A.move_core else (0.0, 0.0)


def grown(c, g):
    o, s = c["origin_um"], c["outline_um"]
    return [o[0] - g, o[1] - g, o[0] + s[0] + g, o[1] + s[1] + g]


def hit(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


for inst, x, y in A.move_core:
    cores = [c for c in t.get("hard_cores") or [] if c["inst"] == inst]
    if len(cores) != 1:
        sys.exit(f"REFUSED --move-core {inst}: {len(cores)} hard cores of that name")
    c = cores[0]
    old = list(c["origin_um"])
    c["origin_um"] = [float(x), float(y)]
    r = grown(c, HALO)
    if r[0] < 0 or r[1] < 0 or r[2] > w or r[3] > h:
        sys.exit(f"REFUSED --move-core {inst}: leaves the outline {w}x{h}")
    for o in t["hard_cores"]:
        if o is not c and hit(r, grown(o, HALO)):
            sys.exit(f"REFUSED --move-core {inst}: overlaps {o['inst']}")
    for g in t.get("placement_guides") or []:
        if hit(r, g["bbox_um"]):
            sys.exit(f"REFUSED --move-core {inst}: covers guide {g.get('inst') or g.get('insts')}")
    pushed = 0
    for k, v in (t.get("relay_sites") or {}).items():
        if r[0] < v[0] < r[2] and r[1] < v[1] < r[3]:
            d, nv = min((v[0] - r[0], [r[0], v[1]]), (r[2] - v[0], [r[2], v[1]]), (v[1] - r[1], [v[0], r[1]]), (r[3] - v[1], [v[0], r[3]]))
            t["relay_sites"][k] = [round(float(nv[0]), 3), round(float(nv[1]), 3)]
            pushed += 1
    rep.setdefault("moved_cores", []).append(dict(inst=inst, old=old, new=c["origin_um"], sites_pushed=pushed))
Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
print(json.dumps(rep))
