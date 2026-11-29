#!/usr/bin/env python3
"""street_model.py: per-cut street-average routing demand, both directions (TOOL-PROTO 2026-11-29, FABLE-QC-CONGEST-1129).

AUTO-GEOM channel_v / col_v report the worst DEMAND_WIN (10 um) window on a cut: that number cannot tell a full street from
one overloaded lane in an empty street (slw_su_l1: col_v 1.49, GRT overflow 0), and geom_rules has no horizontal column rule
(the sle_fw ist_st_eo piles at y 1450 were invisible).  This model, on the same geom.tsv and the same crossing spread as
geom_rules.demand_metrics (macro-aware capacity, TRACK_DERATE), reports per cut and direction:
  street_avg  crossings / total track capacity on the cut (the best case if the nets were spread evenly = real demand)
  free_avg    crossings / capacity outside macros
  peak        the worst DEMAND_WIN window on the cut (col_v for V; col_h, new, for H)
  narrow      share of crossing nets with a span < 20 um (bus bits running straight: the seat signature)
and classifies the design:
  DEMAND   worst street_avg > demand_above: the street is full, it needs area / layers / re-floor
  PILEUP-OVF worst peak > pileup_overflow_above (street not full): local overflow expected, a seat / rank pile-up (tooling)
  PILEUP   worst peak > pileup_peak_above but street_avg <= demand_above: seat / rank pile-up, a tooling fix (ranks across the hop)
  OK       neither
The class is advisory in ot_proto (the blocking routing check stays the measured quick-GRT overflow); its thresholds are
calibrated against quick-GRT overflow (street_thresholds in proto_thresholds.json).

  street_model.py GEOM_TSV [--geom-tools DIR] [--max-layer M5] [--min-layer M2] [--json OUT]
"""
import argparse
import json
import math
import os
import sys

NARROW_UM = 20.0


def _import_geom(tools_dir=None):
    for d in ([tools_dir] if tools_dir else []) + [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot")]:
        if d and os.path.isfile(os.path.join(d, "geom_rules.py")):
            sys.path.insert(0, os.path.abspath(d))
            import geom_rules
            return geom_rules
    raise ImportError("geom_rules.py not found")


def cut_profile(bx, macros, mobs, layers, die, d, G, cut_step=None, win_um=None):
    """one direction: [{cut, n, cap, street_avg, free_avg, peak, peak_at, narrow}] (pure numpy on net boxes bx)"""
    import numpy as np
    X0, Y0, X1, Y1 = die
    cut_step = cut_step or G.CUT_STEP
    win = max(1, int(round(win_um or G.DEMAND_WIN)))
    full = sum(G.TRACK_DERATE / p for _, p in layers)
    a0, a1 = (X0, X1) if d == "V" else (Y0, Y1)
    b0, b1 = (Y0, Y1) if d == "V" else (X0, X1)
    nb = max(1, int(math.ceil(a1 - a0)))
    lo_a, hi_a = (bx[:, 0], bx[:, 2]) if d == "V" else (bx[:, 1], bx[:, 3])
    lo_b, hi_b = (bx[:, 1], bx[:, 3]) if d == "V" else (bx[:, 0], bx[:, 2])
    ia0 = np.clip((lo_a - a0).astype(int), 0, nb - 1)
    ia1 = np.clip((hi_a - a0).astype(int), 0, nb - 1)
    out = []
    for c in np.arange(b0 + cut_step / 2, b1, cut_step):
        cap = np.full(nb, full)
        inm = np.zeros(nb, bool)
        for m in macros:
            mb0, mb1, ma0, ma1 = (m[3], m[5], m[2], m[4]) if d == "V" else (m[2], m[4], m[3], m[5])
            if not (mb0 < c < mb1):
                continue
            ob = mobs.get(m[1], set())
            keep = sum(G.TRACK_DERATE / p for n, p in layers if n not in ob) if ob else 0.0
            j0, j1 = int(max(0, ma0 - a0)), int(min(nb, math.ceil(ma1 - a0)))
            cap[j0:j1] = np.minimum(cap[j0:j1], keep)
            inm[j0:j1] = True
        sel = (lo_b < c) & (hi_b > c)
        n = int(sel.sum())
        if not n:
            continue
        cs = np.concatenate([[0.0], np.cumsum(cap)])
        s0, s1 = ia0[sel], ia1[sel]
        T = cs[s1 + 1] - cs[s0]
        w = np.where(T <= 1e-9, 0.0, 1.0 / np.maximum(T, 1e-9))
        diff = np.zeros(nb + 1)
        np.add.at(diff, s0, w)
        np.add.at(diff, s1 + 1, -w)
        u = np.cumsum(diff)[:nb] * cap
        cu = np.concatenate([[0.0], np.cumsum(u)])
        best, at = 0.0, None
        for j in range(0, nb, win):
            k = min(nb, j + win)
            cc = cs[k] - cs[j]
            if cc > 0 and (cu[k] - cu[j]) / cc > best:
                best, at = float((cu[k] - cu[j]) / cc), round(a0 + j, 1)
        tot, free = float(cap.sum()), float(cap[~inm].sum())
        out.append({"cut": round(float(c), 1), "n": n, "cap": round(tot, 1), "street_avg": round(n / max(tot, 1e-9), 3),
                    "free_avg": round(n / max(free, 1e-9), 3) if free > 0 else None, "peak": round(best, 3), "peak_at": at,
                    "narrow": round(float(((s1 - s0) < NARROW_UM).sum()) / n, 3)})
    return out


def street_metrics(D, G, max_layer="M5", min_layer="M2"):
    import numpy as np
    tech = D.extra.get("tech") or {}
    mobs = D.extra.get("mobs") or {}
    lo, hi = G._layer_idx(min_layer) or 2, G._layer_idx(max_layer) or 5
    lay = {d: [(n, p) for n, (dd, p) in tech.items() if dd.upper().startswith(d) and lo <= (G._layer_idx(n) or 0) <= hi]
           for d in ("V", "H")}
    if not lay["V"] or not lay["H"]:
        return {"note": "no tech layers in dump"}
    macros = [c for c in D.cells.values() if c[0] == "M"]
    boxes = G._net_boxes(D)
    if not boxes:
        return {"note": "no signal nets"}
    bx = np.array(boxes)
    res = {"layers": "%s-%s" % (min_layer, max_layer)}
    for d, k in (("V", "v"), ("H", "h")):
        prof = cut_profile(bx, macros, mobs, lay[d], D.die, d, G)
        if not prof:
            continue
        ws = max(prof, key=lambda r: r["street_avg"])
        wp = max(prof, key=lambda r: r["peak"])
        res["street_%s_max" % k] = ws["street_avg"]
        res["street_%s_at" % k] = ws["cut"]
        res["col_%s_max" % k] = wp["peak"]
        res["col_%s_at" % k] = [wp["peak_at"], wp["cut"]]
        res["col_%s_street_avg" % k] = wp["street_avg"]       # street average on the cut of the worst peak
        res["col_%s_narrow" % k] = wp["narrow"]
        res["pileup_%s" % k] = round(wp["peak"] / max(wp["street_avg"], 1e-3), 2)
        res["top_%s" % k] = sorted(prof, key=lambda r: -r["peak"])[:5]
    return res


def classify(m, th):
    """-> (class, reason) from street metrics and the calibrated street thresholds:
    DEMAND (street average over target), PILEUP-OVF (a pile-up peak past the level where quick GRT overflowed), PILEUP (a pile-up
    that quick GRT absorbed in the calibration set: a tooling / seat defect, not area), OK"""
    sv = max(m.get("street_v_max") or 0.0, m.get("street_h_max") or 0.0)
    d = "h" if (m.get("col_h_max") or 0) >= (m.get("col_v_max") or 0) else "v"
    pk = m.get("col_%s_max" % d) or 0.0
    where = "col_%s %.2f at %s on a street at %.2f" % (d, pk, m.get("col_%s_at" % d), m.get("col_%s_street_avg" % d) or 0.0)
    if sv > th["demand_above"]:
        return "DEMAND", "street average %.2f > %.2f (real over-demand: area, layers or re-floor)" % (sv, th["demand_above"])
    if pk > th["pileup_overflow_above"]:
        return "PILEUP-OVF", where + " > %.2f: local GRT overflow expected; seat / rank pile-up (tooling: ranks across the hop)" % th["pileup_overflow_above"]
    if pk > th["pileup_peak_above"]:
        return "PILEUP", where + ": seat / rank pile-up, absorbed by GRT in the calibration set (tooling, not area)"
    return "OK", "street %.2f peak %.2f" % (sv, pk)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("geom_tsv")
    ap.add_argument("--geom-tools")
    ap.add_argument("--max-layer", default="M5")
    ap.add_argument("--min-layer", default="M2")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    G = _import_geom(a.geom_tools)
    m = street_metrics(G.Design(a.geom_tsv), G, a.max_layer, a.min_layer)
    s = json.dumps(m, indent=1)
    if a.json:
        open(a.json, "w").write(s)
    print(json.dumps({k: v for k, v in m.items() if not k.startswith("top_")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
