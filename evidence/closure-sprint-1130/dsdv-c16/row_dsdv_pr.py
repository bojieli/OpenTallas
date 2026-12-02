#!/usr/bin/env python3
"""S81-DSDVDENS row: drop the stale place region lp_xf_driver of dsdv_slice_lepe_nh_mus_C__t1.  Its inst_re 'u_lp_u_xf[._]' names the soft u_lp.u_xf
cells that no longer exist in this type (xf is the hard u_c.u_xf cores), so global_place.tcl stops with 'matches no movable standard cell'
(c085 and FormG2c probes, 11-30 and 12-01).  The other region (xg_ring_router) stays.  Usage: row.py IN OUT REPORT"""
import json, sys
src, dst, rep = sys.argv[1:4]
d = json.load(open(src))
t = d["partition_types"]["dsdv_slice_lepe_nh_mus_C__t1"]
regs = t.get("place_regions") or []
keep = [r for r in regs if r.get("name") != "lp_xf_driver"]
if len(regs) - len(keep) not in (0, 1):
    raise SystemExit("guard: several lp_xf_driver regions")
t["place_regions"] = keep
json.dump(d, open(dst, "w"), indent=1, ensure_ascii=False)
json.dump({"removed": len(regs) - len(keep), "left": [r.get("name") for r in keep],
           "intended_drops": ["partition_types.dsdv_slice_lepe_nh_mus_C__t1.place_regions[name=lp_xf_driver]"] if len(regs) != len(keep) else []}, open(rep, "w"))
print("removed", len(regs) - len(keep), "left", [r.get("name") for r in keep])
