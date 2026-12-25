#!/usr/bin/env python3
"""MDRC-ABSTRACT: abstract-fidelity gap of a hard-core LEF view against the REAL metal of the core's routed ODB.

A parent router sees a core only through its abstract LEF (PIN + OBS).  Real core metal that is in neither PIN nor OBS
is invisible to the router, so a wire can land on/next to it and the merged-layout DRC reports SHORT / spacing markers
that no router DRC ever shows.  This tool measures that gap exactly.

  python3 -I abstract_gap.py census --lef view.lef --exact exact_b0.lef [--layers M3,M4,M5] [--json out.json]
      exact_b0.lef = `write_abstract_lef -bloat_factor 0` of the core's signed ODB (abstract_exact.py tcl).
      -> per layer: exact metal um2, metal NOT covered by view OBS+PIN (um2, pct, rect count), worst examples
  python3 -I abstract_gap.py check --lef view.lef --exact exact_b0.lef [--layers ...] [--max-um2 0]
      exit 0 iff no layer has uncovered real metal above --max-um2 (the acceptance test of a generator)
  python3 -I abstract_gap.py markers --lef view.lef --exact exact_b0.lef --points x,y,x,y [--radius-um 0.1]
      for marker points in core-local um: is the real metal there covered by the view?

Die-agnostic: any single-MACRO abstract and its exact export.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402
import kvpc_exact_m45 as K  # noqa: E402

DEFAULT_LAYERS = ("M3", "M4", "M5", "M6", "M7")


def gap(lef, exact, layers=DEFAULT_LAYERS, examples=5):
    """-> {layer: {metal_um2, uncovered_um2, uncovered_pct, uncovered_rects, examples_nm}} (exact metal minus view OBS+PIN)"""
    _, _, bo, bp = AE.layer_rects(lef)
    _, _, xo, xp = AE.layer_rects(exact)
    out = {}
    for L in layers:
        metal = xo.get(L, []) + xp.get(L, [])
        if not metal:
            continue
        miss = K.union_minus(metal, bo.get(L, []) + bp.get(L, []))
        a_m = K._area(K.union_minus(metal, []))
        a_u = K._area(miss)
        miss.sort(key=lambda r: -((r[2] - r[0]) * (r[3] - r[1])))
        out[L] = dict(metal_um2=round(a_m, 6), uncovered_um2=round(a_u, 6),
                      uncovered_pct=round(100.0 * a_u / a_m, 4) if a_m else 0.0,
                      uncovered_rects=len(miss), examples_nm=[list(r) for r in miss[:examples]])
    return out


def points(lef, exact, pts, layers, radius_um):
    _, _, bo, bp = AE.layer_rects(lef)
    _, _, xo, xp = AE.layer_rects(exact)
    r = int(round(radius_um * 1000))
    res = []
    for x, y in zip(pts[0::2], pts[1::2]):
        cx, cy = int(round(x * 1000)), int(round(y * 1000))
        win = (cx - r, cy - r, cx + r, cy + r)
        row = {"x": x, "y": y}
        for L in layers:
            metal = [m for m in xo.get(L, []) + xp.get(L, []) if m[0] < win[2] and m[2] > win[0] and m[1] < win[3] and m[3] > win[1]]
            if metal:
                miss = K.union_minus(metal, bo.get(L, []) + bp.get(L, []))
                row[L] = dict(real_rects=len(metal), uncovered_um2=round(K._area(miss), 6))
        res.append(row)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("census", "check", "markers"))
    ap.add_argument("--lef", required=True)
    ap.add_argument("--exact", required=True)
    ap.add_argument("--layers", default=",".join(DEFAULT_LAYERS))
    ap.add_argument("--max-um2", type=float, default=0.0)
    ap.add_argument("--json")
    ap.add_argument("--points")
    ap.add_argument("--radius-um", type=float, default=0.1)
    a = ap.parse_args(argv)
    layers = tuple(x for x in a.layers.split(",") if x)
    if a.cmd == "markers":
        pts = [float(v) for v in a.points.split(",")]
        print(json.dumps(points(a.lef, a.exact, pts, layers, a.radius_um), indent=1))
        return 0
    g = gap(a.lef, a.exact, layers)
    if a.json:
        Path(a.json).write_text(json.dumps(g, indent=1))
    if a.cmd == "census":
        print(json.dumps(g, indent=1))
        return 0
    bad = {L: v for L, v in g.items() if v["uncovered_um2"] > a.max_um2}
    print(json.dumps(dict(verdict="GAP" if bad else "OK", layers=bad), indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
