#!/usr/bin/env python3
"""tt_corr.py -- CTS-estimate vs GRT TT setup correlation (TOOL-RCCAL 11-29, class C-CTS-TT-OPTIMISTIC-VS-GRT).

Reads tt_path_dump.tcl dumps (one per timing session; E rows = one endpoint each, N rows = nets on the dumped paths).

  tt_corr.py corr A.tsv B.tsv [--top N] [--threshold PS] [--json OUT]
      A = the estimate (CTS stage, placement RC), B = the reference (GRT stage, GRT RC).  Matches endpoints by pin name over the
      N worst endpoints of B and splits the per-endpoint gap  g = slack_A - slack_B  (positive = B worse = A optimistic) into
        clock = (launch_lat_B - launch_lat_A) - (required_B - required_A)     (launch / capture clock latency, setup time, CRPR)
        wire  = wire_delay_B - wire_delay_A                                   (driver -> load wire steps of the worst path)
        cell  = cell_delay_B - cell_delay_A                                   (gate delays: load C, slew, resizing, new cells)
      Prints one OT_TT_CORR line; with --threshold the gate flags FLAG when the WNS gap or the median top-N gap exceeds it.
      Exit 0 = PASS / no threshold, 3 = FLAG, 2 = unusable input.
  tt_corr.py chain A.tsv B.tsv [C.tsv ...] [--top N] [--json OUT]
      the same split for each consecutive pair (e.g. cts_place -> grt_place -> grt_stock -> grt_gate), on the endpoints common to all
      dumps, so the steps of the gap add up: netlist / repair (same RC basis, two DBs) vs RC basis (same DB, two estimates).
  tt_corr.py nets P.tsv G.tsv [--json OUT]
      same-DB net comparison of a placement-RC dump P and a GRT-RC dump G: wire C and driver->load wire delay ratios per placement
      wire-C bucket (rc_wire_cal.py fit reads the same rows).
"""
import argparse
import json
import math
import statistics
import sys

SCHEMA = "opentallas.tt_corr.v1"
GRT_TAG = "GRT-ESTIMATE (optimistic, NOT extracted)"  # same text as grt_cal.TAG_GRT


def load(path):
    eps, nets = {}, {}
    with open(path) as fh:
        for ln in fh:
            if not ln.strip() or ln.startswith("#"):
                continue
            f = ln.rstrip("\n").split("\t")
            if f[0] == "E" and len(f) >= 12:
                try:
                    eps[f[1]] = {"slack": float(f[2]), "arr": float(f[3]), "req": float(f[4]), "lat": float(f[5]),
                                 "dd": float(f[6]), "wire": float(f[7]), "cell": float(f[8]), "stages": int(f[9]),
                                 "start": f[10], "role": f[11], "wcap": float(f[12]) if len(f) > 12 else None}
                except ValueError:
                    continue
            elif f[0] == "N" and len(f) >= 6:
                try:
                    nets[f[1]] = {"wcap": float(f[2]), "pcap": float(f[3]), "fo": int(f[4]), "wd": float(f[5])}
                except ValueError:
                    continue
    return eps, nets


def pct(xs, q):
    if not xs:
        return None
    s = sorted(xs)
    k = (len(s) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def r2(x):
    return None if x is None else round(x, 2)


def summ(xs):
    if not xs:
        return {"n": 0}
    return {"n": len(xs), "mean": r2(statistics.fmean(xs)), "median": r2(pct(xs, 0.5)), "p10": r2(pct(xs, 0.1)),
            "p90": r2(pct(xs, 0.9))}


def pearson(xs, ys):
    if len(xs) < 3:
        return None
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx == 0 or sy == 0:
        return None
    return round(sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy), 4)


def setup_only(eps):
    return {k: v for k, v in eps.items() if v["role"] in ("setup", "output_setup", "latch_setup", "")}


def split(a, b, keys):
    rows = []
    for k in keys:
        x, y = a[k], b[k]
        rows.append({"ep": k, "gap": x["slack"] - y["slack"], "clock": (y["lat"] - x["lat"]) - (y["req"] - x["req"]),
                     "wire": y["wire"] - x["wire"], "cell": y["cell"] - x["cell"], "slack_a": x["slack"], "slack_b": y["slack"],
                     "same_start": x["start"] == y["start"], "stages_a": x["stages"], "stages_b": y["stages"]})
    return rows


def describe(rows):
    out = {}
    for c in ("gap", "clock", "wire", "cell"):
        out[c] = summ([r[c] for r in rows])
    out["same_startpoint_frac"] = r2(sum(r["same_start"] for r in rows) / len(rows)) if rows else None
    out["stage_delta_mean"] = r2(statistics.fmean([r["stages_b"] - r["stages_a"] for r in rows])) if rows else None
    out["pearson"] = pearson([r["slack_a"] for r in rows], [r["slack_b"] for r in rows])
    return out


def worst(eps):
    return min((v["slack"] for v in eps.values()), default=None)


def corr(a_path, b_path, top, threshold):
    a, _ = load(a_path)
    b, _ = load(b_path)
    a, b = setup_only(a), setup_only(b)
    if not a or not b:
        return {"schema": SCHEMA, "verdict": "UNUSABLE", "why": "empty dump", "a": a_path, "b": b_path}, 2
    order = sorted(b, key=lambda k: b[k]["slack"])[:top]
    keys = [k for k in order if k in a]
    rows = split(a, b, keys)
    d = describe(rows)
    wa, wb = worst(a), worst(b)
    res = {"schema": SCHEMA, "a": a_path, "b": b_path, "top": top, "matched": len(keys), "unmatched": len(order) - len(keys),
           "wns_a": wa, "wns_b": wb, "wns_gap": r2(wa - wb), "split": d,
           "worst": sorted(rows, key=lambda r: r["slack_b"])[:10]}
    rc = 0
    if threshold is not None:
        med = d["gap"].get("median")
        bad = []
        if res["wns_gap"] is not None and res["wns_gap"] > threshold:
            bad.append(f"wns_gap {res['wns_gap']} > {threshold}")
        if med is not None and med > threshold:
            bad.append(f"median top-{top} gap {med} > {threshold}")
        if not keys:
            bad.append("no matched endpoint")
        res["threshold"] = threshold
        res["verdict"] = "FLAG" if bad else "PASS"
        res["why"] = "; ".join(bad)
        rc = 3 if bad else 0
    return res, rc


def chain(paths, top):
    dumps = [setup_only(load(p)[0]) for p in paths]
    last = dumps[-1]
    order = sorted(last, key=lambda k: last[k]["slack"])
    keys = [k for k in order if all(k in d for d in dumps)][:top]
    steps = []
    for i in range(len(dumps) - 1):
        rows = split(dumps[i], dumps[i + 1], keys)
        steps.append({"from": paths[i], "to": paths[i + 1], "wns_from": worst(dumps[i]), "wns_to": worst(dumps[i + 1]),
                      "split": describe(rows)})
    total = split(dumps[0], last, keys)
    return {"schema": SCHEMA, "mode": "chain", "top": top, "matched": len(keys), "steps": steps, "total": describe(total)}


BUCKETS = (0.0, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 1e9)   # placement wire C, fF (x 1/0.14 = um of Steiner wire at the stock unit C)


def nets(p_path, g_path):
    _, p = load(p_path)
    _, g = load(g_path)
    keys = [k for k in p if k in g and p[k]["wcap"] > 0]
    out = []
    for lo, hi in zip(BUCKETS, BUCKETS[1:]):
        ks = [k for k in keys if lo <= p[k]["wcap"] < hi]
        if not ks:
            continue
        cp = sum(p[k]["wcap"] for k in ks)
        cg = sum(g[k]["wcap"] for k in ks)
        dp = sum(p[k]["wd"] for k in ks)
        dg = sum(g[k]["wd"] for k in ks)
        out.append({"wcap_lo": lo, "wcap_hi": hi if hi < 1e8 else None, "n": len(ks), "c_ratio": r2(cg / cp) if cp else None,
                    "wd_place_ps": r2(dp / len(ks)), "wd_grt_ps": r2(dg / len(ks)), "wd_ratio": r2(dg / dp) if dp > 0 else None})
    cp = sum(p[k]["wcap"] for k in keys)
    cg = sum(g[k]["wcap"] for k in keys)
    return {"schema": SCHEMA, "mode": "nets", "n": len(keys), "c_ratio_all": r2(cg / cp) if cp else None, "buckets": out}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("corr")
    c.add_argument("a")
    c.add_argument("b")
    c.add_argument("--top", type=int, default=200)
    c.add_argument("--threshold", type=float)
    c.add_argument("--json")
    h = sub.add_parser("chain")
    h.add_argument("dumps", nargs="+")
    h.add_argument("--top", type=int, default=200)
    h.add_argument("--json")
    n = sub.add_parser("nets")
    n.add_argument("p")
    n.add_argument("g")
    n.add_argument("--json")
    a = ap.parse_args(argv)
    rc = 0
    if a.cmd == "corr":
        res, rc = corr(a.a, a.b, a.top, a.threshold)
        s = res.get("split", {}).get("gap", {})
        print(f"OT_TT_CORR {res.get('verdict', 'INFO')} wns_a {res.get('wns_a')} wns_b {res.get('wns_b')} wns_gap {res.get('wns_gap')} "
              f"top {a.top} matched {res.get('matched')} gap median {s.get('median')} p90 {s.get('p90')} "
              f"clock {res.get('split', {}).get('clock', {}).get('median')} wire {res.get('split', {}).get('wire', {}).get('median')} "
              f"cell {res.get('split', {}).get('cell', {}).get('median')} {res.get('why', '')}".rstrip())
        print("OT_TT_CORR_BASIS both dumps are RC ESTIMATES, never extracted: " + GRT_TAG)
    elif a.cmd == "chain":
        if len(a.dumps) < 2:
            ap.error("chain needs two or more dumps")
        res = chain(a.dumps, a.top)
        for st in res["steps"]:
            sp = st["split"]
            print(f"OT_TT_CORR_STEP {st['from']} -> {st['to']} wns {st['wns_from']} -> {st['wns_to']} gap median {sp['gap'].get('median')} "
                  f"clock {sp['clock'].get('median')} wire {sp['wire'].get('median')} cell {sp['cell'].get('median')}")
    else:
        res = nets(a.p, a.g)
        print(f"OT_TT_CORR_NETS n {res['n']} c_ratio_all {res['c_ratio_all']}")
        for bk in res["buckets"]:
            print(f"  wcap {bk['wcap_lo']}-{bk['wcap_hi']} fF n {bk['n']} c_ratio {bk['c_ratio']} wire delay {bk['wd_place_ps']} -> {bk['wd_grt_ps']} ps")
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(res, fh, indent=1)
    return rc


if __name__ == "__main__":
    sys.exit(main())
