#!/usr/bin/env python3
"""Validate chan_cap predictions against a GRT congestion.rpt (measured overflow tiles).

  chan_validate.py <dump_dir> <congestion.rpt> [--cfg JSON] [--bin 50] [--pad 4]

Reports (1) tile capacity calibration (open vs over-macro) from the report, (2) per-channel predicted
utilisation / over-capacity versus measured overflow inside the channel strip (Spearman, rank AUC),
(3) per-bin (default 50 um) predicted versus measured overflow, (4) the hot-bin check: are the top measured
bins inside a predicted over-utilised channel.
"""
import json
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chan_cap  # noqa: E402

REC = re.compile(r"violation type: (Horizontal|Vertical) congestion\s*\n\s*srcs:.*\n\s*comment: capacity:(\d+) usage:(\d+) congestion:(\d+)\s*\n\s*bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)", re.M)


def parse_rpt(path):
    """Array rows: dir(0=H,1=V), cap, use, over, cx, cy."""
    txt = open(path).read()
    rows = []
    for m in REC.finditer(txt):
        rows.append((0 if m.group(1) == "Horizontal" else 1, int(m.group(2)), int(m.group(3)), int(m.group(4)),
                     (float(m.group(5)) + float(m.group(7))) / 2, (float(m.group(6)) + float(m.group(8))) / 2))
    return np.array(rows, dtype=np.float64).reshape(-1, 6)


def rank(a):
    o = np.argsort(a, kind="mergesort")
    r = np.empty(len(a))
    r[o] = np.arange(len(a))
    # average ties
    s = np.asarray(a)[o]
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(rank(a), rank(b))[0, 1])


def auc2(score, label):
    score, label = np.asarray(score, float), np.asarray(label, bool)
    p, n = score[label], score[~label]
    if len(p) == 0 or len(n) == 0:
        return float("nan")
    gt = (p[:, None] > n[None, :]).sum() + 0.5 * (p[:, None] == n[None, :]).sum()
    return float(gt / (len(p) * len(n)))


def boxmean(a, w):
    if w <= 1:
        return a.astype(np.float64)
    c = np.cumsum(np.cumsum(np.pad(a.astype(np.float64), ((1, 0), (1, 0))), axis=0), axis=1)
    ny, nx = a.shape
    y0 = np.clip(np.arange(ny) - w // 2, 0, ny); y1 = np.clip(np.arange(ny) + (w + 1) // 2, 0, ny)
    x0 = np.clip(np.arange(nx) - w // 2, 0, nx); x1 = np.clip(np.arange(nx) + (w + 1) // 2, 0, nx)
    s = c[np.ix_(y1, x1)] - c[np.ix_(y0, x1)] - c[np.ix_(y1, x0)] + c[np.ix_(y0, x0)]
    area = (y1 - y0)[:, None] * (x1 - x0)[None, :]
    return s / area


def in_rect(rows, x0, y0, x1, y1):
    return (rows[:, 4] >= x0) & (rows[:, 4] <= x1) & (rows[:, 5] >= y0) & (rows[:, 5] <= y1)


def validate(dump_dir, rpt, cfg=None, binum=50.0, pad=4.0, ext=30.0, kit=None, ft_only=False):
    extra = chan_cap.ft_edges_from_kit(kit) if kit else None
    r = chan_cap.analyse(dump_dir, cfg, extra, nets=not ft_only)
    rows = parse_rpt(rpt)
    d = r["dump"]
    out = {"tiles": int(len(rows)), "overflow_total": float(rows[:, 3].sum()) if len(rows) else 0.0}
    # --- tile capacity calibration
    macro_mask = np.zeros(len(rows), bool)
    for m in d["macros"]:
        macro_mask |= in_rect(rows, m["x0"], m["y0"], m["x1"], m["y1"])
    cal = {}
    for k, nm in ((0, "H"), (1, "V")):
        sel = rows[:, 0] == k
        for tag, mk in (("open", ~macro_mask), ("macro", macro_mask)):
            c = rows[sel & mk, 1]
            cal["%s_%s" % (nm, tag)] = dict(n=int(len(c)), max=float(c.max()) if len(c) else None,
                                            p50=float(np.median(c)) if len(c) else None)
    out["tile_cap"] = cal
    # --- where does the overflow sit: over a macro, in a corridor, near a macro, in open area
    if len(rows):
        dm = np.full(len(rows), 1e9)
        for m in d["macros"]:
            dx = np.maximum(np.maximum(m["x0"] - rows[:, 4], rows[:, 4] - m["x1"]), 0)
            dy = np.maximum(np.maximum(m["y0"] - rows[:, 5], rows[:, 5] - m["y1"]), 0)
            dm = np.minimum(dm, np.hypot(dx, dy))
        ov = rows[:, 3]
        tot = max(ov.sum(), 1.0)
        out["where"] = dict(over_macro=float(ov[dm == 0].sum() / tot), within_10um=float(ov[(dm > 0) & (dm <= 10)].sum() / tot),
                            within_10_30um=float(ov[(dm > 10) & (dm <= 30)].sum() / tot), beyond_30um=float(ov[dm > 30].sum() / tot))
    # --- per channel
    chans = r["channels"]
    pred_u, meas, pred_over = [], [], []
    for c in chans:
        ex = ext if c["axis"] == "H" else 0.0
        ey = ext if c["axis"] == "V" else 0.0
        x0, x1, y0, y1 = c["x0"] - pad - ex, c["x1"] + pad + ex, c["y0"] - pad - ey, c["y1"] + pad + ey
        sel = in_rect(rows, x0, y0, x1, y1)
        dirsel = rows[:, 0] == (1 if c["axis"] == "V" else 0)
        c["meas_along"] = float(rows[sel & dirsel, 3].sum())
        c["meas_cross"] = float(rows[sel & ~dirsel, 3].sum())
        c["meas_any"] = c["meas_along"] + c["meas_cross"]
        c["pred_over"] = max(0.0, c["demand_along"] - c["cap_along"])
        pred_u.append(c["util_along"]); meas.append(c["meas_along"]); pred_over.append(c["pred_over"])
    meas = np.array(meas); pred_u = np.array(pred_u)
    out["channels"] = dict(n=len(chans), with_meas_over=int((meas > 0).sum()),
                           spearman_util_vs_meas=spearman(pred_u, meas),
                           auc_util_hot10=auc2(pred_u, meas >= 10) if (meas >= 10).any() else None,
                           n_hot10=int((meas >= 10).sum()),
                           n_pred_violating=int(sum(c["violates"] for c in chans)),
                           n_pred_overcap=int((np.array(pred_over) > 0).sum()))
    hot = meas >= 10
    pv = np.array([c["violates"] for c in chans])
    out["channels"]["hot10_total"] = int(hot.sum())
    out["channels"]["hot10_flagged"] = int((hot & pv).sum())
    out["channels"]["flagged_no_meas"] = int((pv & (meas == 0)).sum())
    out["channels"]["flagged_total"] = int(pv.sum())
    out["channels"]["meas_over_in_channels"] = float(meas.sum())
    out["channels"]["meas_over_in_flagged"] = float(meas[pv].sum())
    out["channels"]["top_meas"] = [
        dict(a=chans[i]["a"][-14:], b=chans[i]["b"][-14:], gap=round(chans[i]["gap"], 1), meas=float(meas[i]),
             util=round(float(pred_u[i]), 2), rank_by_util=int((pred_u > pred_u[i]).sum()) + 1)
        for i in np.argsort(-meas)[:4] if meas[i] > 0]
    # --- per-bin
    g = r["grid"]
    th, tv = r["th"], r["tv"]
    ch_, cv_ = g.capacity(th, tv, r["cfg"])
    # box-smooth demand and capacity (smooth_um) before differencing: GRT spreads wires over neighbouring
    # tracks, a 1-um L-route stack is not a track assignment
    sw = max(1, int(round(r["cfg"]["smooth_um"] / g.g)))
    ovh = np.maximum(boxmean(g.dem_h, sw) - boxmean(ch_, sw), 0)
    ovv = np.maximum(boxmean(g.dem_v, sw) - boxmean(cv_, sw), 0)
    B = int(round(binum / g.g))
    ny, nx = ovh.shape
    by, bx = (ny + B - 1) // B, (nx + B - 1) // B
    def binsum(a):
        pad_ = np.zeros((by * B, bx * B), np.float64)
        pad_[:ny, :nx] = a
        return pad_.reshape(by, B, bx, B).sum(axis=(1, 3))
    pred_bin = binsum(ovh + ovv)
    mb = np.zeros((by, bx))
    for row in rows:
        iy = min(by - 1, int((row[5] - d["die"][1]) / binum)); ix = min(bx - 1, int((row[4] - d["die"][0]) / binum))
        mb[iy, ix] += row[3]
    pb, mm = pred_bin.ravel(), mb.ravel()
    both = (pb > 0) | (mm > 0)
    out["bins"] = dict(bin_um=binum, n=int(len(mm)), meas_bins=int((mm > 0).sum()), pred_bins=int((pb > 0).sum()),
                       spearman_all=spearman(pb, mm), spearman_union=spearman(pb[both], mm[both]),
                       auc_meas_ge10=auc2(pb, mm >= 10) if (mm >= 10).any() else None,
                       pred_over_total=float(pb.sum()), meas_over_total=float(mm.sum()))
    # --- hot bins: top-5 measured bins and the channel (if any) containing them
    top = np.argsort(-mm)[:5]
    hot = []
    for t in top:
        if mm[t] <= 0:
            continue
        iy, ix = divmod(int(t), bx)
        cx, cy = d["die"][0] + (ix + .5) * binum, d["die"][1] + (iy + .5) * binum
        inside = [c for c in chans if c["x0"] - binum / 2 <= cx <= c["x1"] + binum / 2 and c["y0"] - binum / 2 <= cy <= c["y1"] + binum / 2]
        hot.append(dict(bin=(cx, cy), meas=float(mm[t]), pred=float(pb[t]),
                        channels=[(c["a"][-12:], c["b"][-12:], round(c["gap"], 1), round(c["util_along"], 2), c["violates"]) for c in inside[:4]]))
    out["hot_bins"] = hot
    return r, out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("dump_dir")
    ap.add_argument("rpt")
    ap.add_argument("--cfg")
    ap.add_argument("--bin", type=float, default=50.0)
    ap.add_argument("--pad", type=float, default=4.0)
    ap.add_argument("--out")
    ap.add_argument("--kit")
    ap.add_argument("--ft-only", action="store_true")
    a = ap.parse_args(argv)
    r, out = validate(a.dump_dir, a.rpt, json.loads(a.cfg) if a.cfg else None, a.bin, a.pad, kit=a.kit, ft_only=a.ft_only)
    print(json.dumps(out, indent=1, default=float))
    if a.out:
        json.dump({"validation": out, "channels": [{k: v for k, v in c.items()} for c in r["channels"]]},
                  open(a.out, "w"), indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1:])
