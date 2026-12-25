#!/usr/bin/env python3
"""leaf_grow_legal_step: smallest west (or east) leaf_grow step whose grown row passes taps.grid_explicit_sites.

A west leaf_grow shifts the cores by dx while the pitch-grid taps stay on the grid; for some dx a shifted core covers a grid
tap (grid taps never move) or an added tap lands inside a core halo, and G0 stops on "added tap clk_tN violates
outline/halo/tap spacing" (S81 row138 t29 clk_t35, t36 clk_t88).  This wrapper searches the raster-legal steps
(multiples of --lattice, W+dx not leaf_grow.raster_bad) in [--min, --max] and keeps the smallest dx whose grown, retapped
row passes grid_explicit_sites.  A type with no passing step is reported NONE (grow it east, or leave the in-outline arm).

usage: leaf_grow_legal_step.py PLAN --types t5,t7,... [--side west|east] [--min 138.24] [--max 200] [--lattice 8.64]
                               [--json OUT]
exit 0 when every type has a step, 1 otherwise."""
import argparse
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leaf_grow as L  # noqa: E402


def candidate_steps(W, lo=138.24, hi=200.0, lattice=8.64):
    """ascending dx multiples of lattice in [lo, hi] whose grown width W+dx is not raster-truncating"""
    out, k = [], int(-(-lo // lattice))
    while k * lattice <= hi + 1e-9:
        dx = round(k * lattice, 4)
        if dx >= lo - 1e-9 and not L.raster_bad(round(W + dx, 4)):
            out.append(dx)
        k += 1
    return out


def grown_row(t, dx, side="west"):
    xcut = None
    if side == "east":
        xcut = round(max(h["origin_um"][0] + h["outline_um"][0] for h in t["hard_cores"]) + 1.0, 2)
    L.FT_MODE[0] = True
    L.FT_XCUT[0] = 0.0
    return L.grow_row(t, dx, 0.0, None, xcut)


def tap_error(raw, path, tn, g):
    """None when the grown row g of type tn passes taps.grid_explicit_sites (after the retap rename), else the message"""
    import schema as S
    import taps
    raw2 = dict(raw)
    pt = dict(raw["partition_types"])
    pt[tn] = copy.deepcopy(g)
    raw2["partition_types"] = pt
    L.retap_plan(raw2, path, [tn])
    try:
        taps.grid_explicit_sites(S.Plan(raw2, path), tn)
    except Exception as e:  # noqa: BLE001 - every refusal is a failing step
        return "%s: %s" % (type(e).__name__, e)
    return None


def search(raw, path, tn, side="west", lo=138.24, hi=200.0, lattice=8.64, stop_first=True):
    t = raw["partition_types"][tn]
    rows = []
    for dx in candidate_steps(t["outline_um"][0], lo, hi, lattice):
        g = grown_row(t, dx, side)
        bad = L.check_rows(t, g, tn)
        err = "; ".join(bad) if bad else tap_error(raw, path, tn, g)
        rows.append(dict(dx=dx, width=g["outline_um"][0], error=err))
        if err is None and stop_first:
            break
    ok = next((r for r in rows if r["error"] is None), None)
    return dict(type=tn, side=side, base_width=t["outline_um"][0], step=ok["dx"] if ok else None,
                width=ok["width"] if ok else None, tried=rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--types", required=True, help="comma list, leaf type names with or without the ot_s81sl_leaf__ prefix")
    ap.add_argument("--side", default="west", choices=("west", "east"))
    ap.add_argument("--min", type=float, default=138.24, dest="lo")
    ap.add_argument("--max", type=float, default=200.0, dest="hi")
    ap.add_argument("--lattice", type=float, default=8.64)
    ap.add_argument("--all", action="store_true", help="try every step, not only up to the first pass")
    ap.add_argument("--json")
    a = ap.parse_args()
    os.environ.setdefault("OT_REPO_ROOT", os.environ.get("OT_REPO_ROOT", ""))
    raw = json.loads(Path(a.plan).read_text())
    res = []
    for nm in a.types.split(","):
        tn = nm if nm in raw["partition_types"] else "ot_s81sl_leaf__" + nm
        r = search(raw, a.plan, tn, a.side, a.lo, a.hi, a.lattice, not a.all)
        res.append(r)
        print("%s %s base %.2f step %s width %s tried %s" % (tn, a.side, r["base_width"], r["step"], r["width"],
              ",".join("%.2f%s" % (x["dx"], "" if x["error"] is None else "x") for x in r["tried"])), flush=True)
        for x in r["tried"]:
            if x["error"]:
                print("   +%.2f FAIL %s" % (x["dx"], x["error"][:200]))
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1))
    return 0 if all(r["step"] is not None for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
