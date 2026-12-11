#!/usr/bin/env python3
"""grt_usage: parse the OpenROAD GRT-0096 "Final congestion report" table without trusting its Total row.

OpenROAD prints the Total row of "Layer Resource Demand Usage (%) Max H / Max V / Total Congestion" from 32-bit sums:
on a large die the Total Resource wraps negative (htree_pinsep combo.log "Total -1702099001 4167941 -0.24%", S81-WIDEN s316m9
"Total -951704627").  The per-layer rows are fine (each fits), so the total is recomputed here from the layer rows in Python integers.
The overflow columns (Max H / Max V / Total congestion) are recomputed the same way (max of maxes, sum of totals).
A row whose own columns are negative or whose Total disagrees with the recomputed sum is flagged (total_wrapped True).
"""
import re
import sys

ROW = re.compile(r"^\s*(M\d+|V\d+|Total)\s+(-?\d+)\s+(-?\d+)\s+(-?[\d.]+)%\s+(-?\d+)\s*/\s*(-?\d+)\s*/\s*(-?\d+)\s*$", re.M)


def parse_final_report(text):
    """-> dict for the LAST Final congestion report in text, or None.  Keys: layers {name: dict(resource, demand, max_h, max_v, total)},
    resource, demand, usage_pct (recomputed), max_h, max_v, total_overflow, reported (the printed Total row dict or None), total_wrapped"""
    i = text.rfind("Final congestion report")
    if i < 0:
        return None
    blk = text[i:]
    layers, reported = {}, None
    for m in ROW.finditer(blk):
        name = m.group(1)
        vals = dict(resource=int(m.group(2)), demand=int(m.group(3)), usage_pct=float(m.group(4)),
                    max_h=int(m.group(5)), max_v=int(m.group(6)), total=int(m.group(7)))
        if name == "Total":
            reported = vals
            break
        layers[name] = vals
    if not layers and reported is None:
        return None
    res = sum(v["resource"] for v in layers.values())
    dem = sum(v["demand"] for v in layers.values())
    out = dict(layers=layers, resource=res, demand=dem, usage_pct=round(100.0 * dem / res, 2) if res > 0 else 0.0,
               max_h=max([v["max_h"] for v in layers.values()] or [0]), max_v=max([v["max_v"] for v in layers.values()] or [0]),
               total_overflow=sum(v["total"] for v in layers.values()), reported=reported)
    out["total_wrapped"] = bool(reported and (reported["resource"] != res or reported["demand"] != dem or reported["total"] != out["total_overflow"]))
    return out


def total_row(text):
    """-> dict(resource, demand, usage_pct, max_h, max_v, overflow, wrapped, printed) of the LAST Final congestion report with the Total row recomputed
    from the layer rows in Python integers (the printed Total is int32-wrapped on a big die: S81 die grt.log "Total -34515646 3753249 -10.87%" for
    layer rows summing to 4260451650), or None when there is no report.  `printed` is the printed Total row dict (or None)."""
    r = parse_final_report(text)
    if r is None or not r["layers"]:
        return None
    return dict(resource=r["resource"], demand=r["demand"], usage_pct=r["usage_pct"], max_h=r["max_h"], max_v=r["max_v"],
                overflow=r["total_overflow"], wrapped=r["total_wrapped"], printed=r["reported"])


MIN_LAYERS = 8          # the stack's signal layers M2-M9 at the least
NETS = re.compile(r"\b(\d+)\s+nets\b|\bnets?\s*[:=]\s*(\d+)\b", re.I)


def inspect_report(text, min_layers=MIN_LAYERS, expected_layers=None):
    """-> dict(verdict, reason, layers_parsed, layers_expected, nets).  FAIL VACUOUS when there is no report or no per-layer row
    (a Total row alone proves nothing); FAIL COUNT-MISMATCH when fewer per-layer rows than expected_layers (the layers named in the
    report header / stack) or than min_layers.  The usage numbers of a FAIL are not a result."""
    r = parse_final_report(text)
    m = NETS.search(text)
    nets = int(m.group(1) or m.group(2)) if m else None
    n = len(r["layers"]) if r else 0
    need = max(min_layers, expected_layers or 0)
    if n == 0:
        verdict, reason = "FAIL", "VACUOUS"
    elif n < need:
        verdict, reason = "FAIL", "COUNT-MISMATCH"
    else:
        verdict, reason = "PASS", ""
    wrapped = bool(r and r["total_wrapped"])
    note = ("GRT-TOTAL-WRAPPED: printed total overflowed int32 (%d), recomputed %.2f%% usage" % (r["reported"]["resource"] if r["reported"] else 0, r["usage_pct"])) if wrapped else ""
    return dict(verdict=verdict, reason=reason, layers_parsed=n, layers_expected=need, nets=nets, report=r, total_wrapped=wrapped, note=note)


if __name__ == "__main__":
    rc = 0
    for f in sys.argv[1:]:
        text = open(f, errors="replace").read()
        g = inspect_report(text)
        print(f, "GRT_USAGE", g["verdict"] + (" " + g["reason"] if g["reason"] else ""), "layers expected %d / inspected %d" % (g["layers_expected"], g["layers_parsed"]),
              "nets", g["nets"], ("| " + g["note"]) if g["note"] else "")
        if g["note"]:
            print(f, g["note"])
        rc |= g["verdict"] != "PASS"
        r = g["report"]
        print(f, "NONE" if r is None else "resource %d demand %d usage %.2f%% maxH %d maxV %d total_overflow %d wrapped %s" % (
            r["resource"], r["demand"], r["usage_pct"], r["max_h"], r["max_v"], r["total_overflow"], r["total_wrapped"]))
    sys.exit(rc)
