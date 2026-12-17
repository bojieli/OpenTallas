#!/usr/bin/env python3
"""placed_scan_mechanism.py -- which station MECHANISM owns each over-reach group of a placed_scan.json (S81-LEAF-OVF 12-16).

placed_scan.py reports zero-logic bus hops over the plan reach (REACH, > 405 um) and over one cycle (NEED-STATION, > 580 um).
It does not say which part of the flow places the registers on that hop, so a lane reading "NEED-STATION" tends to reach for
an internal_stations row.  On S81 leaf t8 that was wrong for 47 % of the over-cycle bits: the 1,104-bit ft1 group sits on a
slot whose 8 PLAN stations are 199.8-308.4 um apart (max 308 < 405); the bits were never seated (no bit_sites_um), so each
stage spread over ~600 um of x and the per-bit hop reached 656 um.  That is a seating fix with 0 cycles, not a station.

Mechanisms, by the group's endpoint names (src / end):
  FT-SLOT    both ends are feedthrough stage registers u_ft_ft<N>_<i|o>_<k>.  Owner: ft_slots (regs_um, stations,
             bit_sites_um).  Seating writers: station_rule.py apply --sites (slots whose per-bit line is 'line'),
             ft_channel_route.py (slots in an over-capacity channel).  A 'needs_route' slot in a channel that is NOT
             over capacity falls between the two and neither seats it.
  LANDING    either end is a landing pad register (lpad_).  Owner: the landing contract stages.
  RESET      reset distribution (rst_n, u_rr, crr, rrl_, rst_in).  Owner: the bound reset relay RTL, not plan rows.
  CORE       hard core <-> hard core or leaf station (u_u_lf<N>_u_{vq,vs,vsw,vn,ve,rx,vp}, ist_leaf).  Owner:
             internal_stations rows through kit_istations.core_stations, applied ONLY when core_class() maps the row
             (a None class goes to the kit receipt's core_unmapped and is reported, not applied).
  OTHER      none of the above.

READ THIS BEFORE USING THE 'row' FIELD.  placed_scan's row is the result of joining a group to the plan's
internal_stations rows.  row=none means NOT JOINED -- not "the plan has no station".  ft_slots stations are never joined
(t8 ft1 has 8 plan stations and reads row=none), and on t72 all 307 non-bus internal_stations rows map through core_class
while the core groups still read none.  So row=none is never evidence that a station row is missing.

This is a design aid: classification is by NAME PATTERN, not by netlist or plan lookup.  It never writes a plan.

    placed_scan_mechanism.py PLACED_SCAN.json [--cls NEED-STATION|REACH|ALL] [--json OUT]
"""
import argparse
import collections
import json
import re
import sys

FT = re.compile(r"u_ft_ft\d+_[io]_\d+")
RESET = re.compile(r"rst_n|u_rr[._]|u_rr$|crr|rrl_|rst_in")
CORE = re.compile(r"u_u_lf\d_u_(vq|vs|vsw|vn|ve|rx|vp)")
ORDER = ("FT-SLOT", "LANDING", "RESET", "CORE", "OTHER")


def mechanism(src, end):
    """endpoint names of one placed_scan group -> its owning mechanism (first match in FT, LANDING, RESET, CORE order)."""
    both = src + " " + end
    if FT.search(src) and FT.search(end):
        return "FT-SLOT"
    if "lpad_" in both:
        return "LANDING"
    if RESET.search(both):
        return "RESET"
    if CORE.search(both) or "ist_leaf" in both:
        return "CORE"
    return "OTHER"


def classify(scan, cls="NEED-STATION"):
    """placed_scan.json dict -> {mechanism: {groups, bits, max_um, rows: {row value: n}}} for the groups of class cls."""
    out = {m: dict(groups=0, bits=0, max_um=0, rows=collections.Counter()) for m in ORDER}
    for g in scan.get("groups", []):
        if cls != "ALL" and g.get("cls") != cls:
            continue
        m = out[mechanism(str(g.get("src", "")), str(g.get("end", "")))]
        m["groups"] += 1
        m["bits"] += int(g.get("bits") or 0)
        m["max_um"] = max(m["max_um"], g.get("max_um") or 0)
        m["rows"][str(g.get("row"))] += 1
    return {k: dict(v, rows=dict(v["rows"])) for k, v in out.items() if v["groups"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scan")
    ap.add_argument("--cls", default="NEED-STATION")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    res = classify(json.load(open(a.scan)), a.cls)
    tot = sum(v["bits"] for v in res.values()) or 1
    for m in ORDER:
        if m in res:
            v = res[m]
            print("%-8s groups %3d  bits %6d (%5.1f %%)  max %4d um  row %s"
                  % (m, v["groups"], v["bits"], 100.0 * v["bits"] / tot, v["max_um"], v["rows"]))
    print("note: row=none means placed_scan did not JOIN the group to a plan row, not that the plan lacks a station")
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
