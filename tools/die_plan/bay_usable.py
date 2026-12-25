#!/usr/bin/env python3
"""bay_usable.py -- how many die-clock bays can take a legal landing once the real block metal and the layer-spacing halo count?

Cause (DIE-S81 12-22, a5c tiles): the bay map proves a clear 0.162 x 0.180 um column, but the router's landing pad needs the
layer's spacing around it.  With clock_bay_openings.SPACING_HALO_NM (M4-M9) and the type's block-metal map (block_metal.py), a bay is
USABLE when clock_bay_openings.Columns returns the columns the legaliser demands (die_trial bay_check: len == 2; "one" = at least one
column).  This tool only measures; it changes no kit.  Per mapped type: the die clock cells (kit/clock/tree.json sites) on bays,
how many are usable with and without the halo, and for the unusable ones the distance to the nearest usable bay (BayMap.nearest).

  bay_usable.py --plan PLAN.json --kit KITDIR --maps BAYMAPS --block-metal BMDIR [--region x0,y0,x1,y1] [--no-halo-too] [--json OUT]
  (OT_REPO_ROOT / OT_PLAN_ROOT as for die_trial: the plan's hard-core pin tables)

Types without a block-metal map are listed and not counted (nothing can be checked).  Exit 0 always: it is a measurement."""
import argparse
import collections
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clock_bay_openings as BO


def usable_stats(bm, metal, bays, need=2, halo=True, search_um=200.0):
    """bays [(x, y) nm] of one type on its bay map bm; metal {layer: [rect nm]} real block metal.
    -> dict(bays, usable, one_or_more, unusable_distance_um [..] (Manhattan to the nearest usable bay, None if none in search_um))"""
    BO.set_halo(halo)
    try:
        cols = BO.Columns(bm, metal)
        ok = lambda x, y: len(cols(x, y)) >= need           # the legaliser: len == 2
        bays = sorted(set(bays))                              # a bay counts once however often a die cell sits on it
        res = dict(bays=len(bays), usable=0, one_or_more=0, unusable_distance_um=[])
        for x, y in bays:
            n = len(cols(x, y))
            res["one_or_more"] += n >= 1
            if n >= need:
                res["usable"] += 1
                continue
            near = bm.nearest(x, y, accept=ok, max_um=search_um)
            res["unusable_distance_um"].append(None if near is None else round((abs(near[0] - x) + abs(near[1] - y)) / 1000, 3))
        return res
    finally:
        BO.set_halo(False)


def summarize(r):
    d = [v for v in r["unusable_distance_um"] if v is not None]
    r = dict(r)
    r["unusable"] = r["bays"] - r["usable"]
    r["no_usable_within_search"] = sum(1 for v in r["unusable_distance_um"] if v is None)
    r["distance_median_um"] = statistics.median(d) if d else None
    r["distance_max_um"] = max(d) if d else None
    del r["unusable_distance_um"]
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--maps", required=True)
    ap.add_argument("--block-metal", required=True)
    ap.add_argument("--region")
    ap.add_argument("--search-um", type=float, default=200.0)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    import schema
    import clock_bay_legal as BL
    import clock_free_bays as FB
    import block_metal as BM
    P = schema.Plan(json.load(open(a.plan)), a.plan)
    parts, maps = BL.Parts(P), FB.load_maps(a.maps)
    tree = json.load(open(os.path.join(a.kit, "clock", "tree.json")))
    reg = [float(v) for v in a.region.split(",")] if a.region else None
    used = collections.defaultdict(set)
    for cell, (x, y) in tree["sites"].items():
        if reg and not (reg[0] <= x <= reg[2] and reg[1] <= y <= reg[3]):
            continue
        n = parts.at(x, y)
        if n is None or P.parts[n]["type"] not in maps:
            continue
        u, v = parts.to_type_ll(n, x, y)
        used[P.parts[n]["type"]].add((round(u * 1000), round(v * 1000)))
    out, nomap = {}, []
    for tn, bays in sorted(used.items()):
        f = BM.find_map(a.block_metal, tn)
        if f is None:
            nomap.append(tn)
            continue
        d = BM.load_map(f)
        if d["odb_sha256"] != (maps[tn].d.get("source") or {}).get("sha256"):
            out[tn] = dict(error="bay map and block-metal map describe different databases")
            continue
        metal = {L: BM.layer_rects(d, L) for L in BM.LAYERS}
        out[tn] = dict(no_halo=summarize(usable_stats(maps[tn], metal, bays, halo=False, search_um=a.search_um)),
                       halo=summarize(usable_stats(maps[tn], metal, bays, halo=True, search_um=a.search_um)))
    print("bay_usable: %d types with a block-metal map, %d without (not counted): %s" % (len(out), len(nomap), nomap[:6]))
    for tn, r in out.items():
        if "error" in r:
            print("  ", tn, r["error"])
            continue
        h, n = r["halo"], r["no_halo"]
        print("  %s bays %d usable(2 cols) %d -> with halo %d; unusable %d, nearest usable median %s max %s um, none within search %d"
              % (tn, h["bays"], n["usable"], h["usable"], h["unusable"], h["distance_median_um"], h["distance_max_um"], h["no_usable_within_search"]))
    if a.json:
        json.dump(dict(types=out, no_block_metal_map=nomap, halo_nm=BO.SPACING_HALO_NM), open(a.json, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
