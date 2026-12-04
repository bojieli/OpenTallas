#!/usr/bin/env python3
"""backtest_table.py -- back-test table. cwd holds meta/*.json and res/*.json (backtest.py). FIT15 = the kits the db parameters were first read on."""
import json, os, glob, math
FIT15 = "t27 t24a t31 t62 t12 kvt5 kvt3 t69 t10 t74 t66 t4 t32 t6 t56 t44".split()
MODES = ("db", "c25", "c50", "c100", "own", "seat")
R = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob("meta/*.json")}
E = {}
for t in R:
    E[t] = {}
    for m in MODES:
        f = "res/%s_%s.json" % (t, m)
        if os.path.exists(f):
            try:
                E[t][m] = json.load(open(f))
            except ValueError:
                pass


def sp(a, b):
    def rk(v):
        o = sorted(range(len(v)), key=v.__getitem__)
        r = [0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    x, y = rk(a), rk(b)
    mx, my = sum(x) / len(x), sum(y) / len(y)
    d = math.sqrt(sum((q - mx) ** 2 for q in x) * sum((q - my) ** 2 for q in y))
    return sum((p - mx) * (q - my) for p, q in zip(x, y)) / d if d else 0.0


def med(v):
    v = sorted(v)
    return v[len(v) // 2] if v else None


def split(pr, me, th):
    tp = sum(p >= th and v >= 1000 for p, v in zip(pr, me))
    fn = sum(p < th and v >= 1000 for p, v in zip(pr, me))
    fp = sum(p >= th and v < 1000 for p, v in zip(pr, me))
    tn = sum(p < th and v < 1000 for p, v in zip(pr, me))
    return (tp, fn, fp, tn)


def best(pr, me):
    out = None
    for th in sorted(set(pr)) + [max(pr) + 1]:
        tp, fn, fp, tn = split(pr, me, th)
        b = (tp / max(1, tp + fn) + tn / max(1, tn + fp)) / 2
        if out is None or b > out[0]:
            out = (b, th, (tp, fn, fp, tn))
    return out


leaf = sorted((t for t in R if R[t].get("group") not in ("arm", "head")), key=lambda t: R[t]["total_ovf"])
arms = sorted(t for t in R if R[t].get("group") == "arm")
head = sorted(t for t in R if R[t].get("group") == "head")
CEIL = ("0.5", "0.6", "0.7", "0.8", "0.9", "1.0", "1.1")
print("PER KIT: tag meas | per mode: wl/meas_wl, rebal@1.0, rebal@best-own, spread@0.8")
for t in leaf + arms + head:
    s = [t, R[t]["total_ovf"]]
    for m in MODES:
        if m in E[t]:
            q = E[t][m]
            s += ["|", m, round(q["wirelength_um"] / R[t]["wl"], 2) if R[t].get("wl") else "-", q["rebal"]["sweep"]["1.0"], q["rebal"]["sweep"]["0.7"], q["spread"]["overflow"]]
    print(*s)
for m in MODES:
    sub = [t for t in leaf if m in E[t]]
    if len(sub) < 3:
        continue
    me = [R[t]["total_ovf"] for t in sub]
    print("== LEAF mode %s: n %d (fail>=1000: %d, clean: %d)" % (m, len(sub), sum(v >= 1000 for v in me), sum(v < 1000 for v in me)))
    rows = []
    for k in ("spread", "rebal"):
        for c in CEIL:
            pr = [E[t][m][k]["sweep"][c] for t in sub]
            nz = [(p, v) for p, v in zip(pr, me) if v >= 1000]
            rows.append((sp(pr, me), best(pr, me)[0], k, c, pr, nz))
    show = sorted(rows, key=lambda r: (-(r[0] + r[1])))[:3]
    if m not in ("own", "seat"):
        show += [r for r in rows if r[2] == "rebal" and r[3] in ("1.0", "1.1")]
    for s_, b_, k, c, pr, nz in show:
        w = sum(1 for p, v in nz if p > 0 and max(p / v, v / p) <= 1.5)
        b = best(pr, me)
        print("  %s@%s spearman %.2f | best clean/fail split TP/FN/FP/TN %s th %d bal %.2f | total within 1.5x %d/%d median pred/meas %.2f"
              % (k, c, s_, b[2], b[1], b[0], w, len(nz), med([p / v for p, v in nz]) or 0))
        fit = [i for i, t in enumerate(sub) if t in FIT15]
        hold = [i for i, t in enumerate(sub) if t not in FIT15]
        if m not in ("own", "seat") and fit and hold:
            th = best([pr[i] for i in fit], [me[i] for i in fit])[1]
            print("      threshold %d from the first %d kits; HOLDOUT %d kits: TP/FN/FP/TN %s spearman %.2f" % (
                th, len(fit), len(hold), split([pr[i] for i in hold], [me[i] for i in hold], th), sp([pr[i] for i in hold], [me[i] for i in hold])))
    for k, c in (("rebal", "1.0"), ("spread", "0.8")):
        L = [E[t][m][k].get("vs_measured") for t in sub]
        L = [q for q in L if q and q.get("measured_listed")]
        if L:
            print("  location (%s map, n=%d) median: meas ovf inside top1%% tiles %.2f (area %.3f), top3%% %.2f (area %.3f), meas top20 hit %.2f, pred top20 hit %.2f; mean top1%% %.2f"
                  % (k, len(L), med([q["ovf_within_top1%"] for q in L]), med([q["area_top1%"] for q in L]), med([q["ovf_within_top3%"] for q in L]),
                     med([q["area_top3%"] for q in L]), med([q["meas_top20_tiles_hit"] for q in L]), med([q["pred_top20_tiles_hit"] for q in L]),
                     sum(q["ovf_within_top1%"] for q in L) / len(L)))
print("== FIXED SETTING rebal@1.0, threshold chosen on FIT15 db results (1424), all leaf kits")
for m in MODES:
    sub = [t for t in leaf if m in E[t]]
    pr = [E[t][m]["rebal"]["sweep"]["1.0"] for t in sub]
    me = [R[t]["total_ovf"] for t in sub]
    nz = [p / v for p, v in zip(pr, me) if v >= 1000]
    print("  %-5s n %d spearman %.2f TP/FN/FP/TN %s within1.5x %d/%d median pred/meas %.2f" % (
        m, len(sub), sp(pr, me), split(pr, me, 1424), sum(1 for q in nz if q and max(q, 1 / q) <= 1.5), len(nz), med(nz) or 0))
com = [t for t in leaf if all(m in E[t] for m in MODES)]
print("== SAME %d KITS in every mode (rebal map): spearman at ceiling 0.7/1.0 ; best clean/fail balance@0.7 ; location ovf in top1%% (median)" % len(com))
for m in MODES:
    me = [R[t]["total_ovf"] for t in com]
    L = sorted(E[t][m]["rebal"]["vs_measured"]["ovf_within_top1%"] for t in com if E[t][m]["rebal"].get("vs_measured", {}).get("measured_listed"))
    pr7 = [E[t][m]["rebal"]["sweep"]["0.7"] for t in com]
    pr10 = [E[t][m]["rebal"]["sweep"]["1.0"] for t in com]
    sp8 = [E[t][m]["spread"]["sweep"]["0.8"] for t in com]
    print("  %-5s %.2f %.2f ; %.2f ; %.2f ; spread@0.8 spearman %.2f" % (m, sp(pr7, me), sp(pr10, me), best(pr7, me)[0], med(L) or 0, sp(sp8, me)))
print("== PAID CONTROL ARMS and HEAD: measured | mode: rebal@1.0 rebal@0.8 rebal@0.7 spread@0.8 | top region | ovf in top1%")
for t in arms + head:
    for m, q in E[t].items():
        r = q["rebal"]
        reg = (q["spread"]["regions"] or [{}])[0]
        v = q["spread"].get("vs_measured") or {}
        print(" ", t, R[t]["total_ovf"], m, r["sweep"]["1.0"], r["sweep"]["0.8"], r["sweep"]["0.7"], q["spread"]["overflow"],
              reg.get("bbox_um"), v.get("ovf_within_top1%"), v.get("meas_hottest_um"), v.get("pred_hottest_um"))
