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


if __name__ == "__main__":
    for f in sys.argv[1:]:
        r = parse_final_report(open(f, errors="replace").read())
        print(f, "NONE" if r is None else "resource %d demand %d usage %.2f%% maxH %d maxV %d total_overflow %d wrapped %s" % (
            r["resource"], r["demand"], r["usage_pct"], r["max_h"], r["max_v"], r["total_overflow"], r["total_wrapped"]))
