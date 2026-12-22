#!/usr/bin/env python3
"""ring_window_check: per-crossing in / out / unknown verdict for count-aligned landing rings (ot_dp_clk_landing_cas).

Window (RTL-derived, rtl/test/meso/ca bench at 1 ps, and a half-cycle-chain sim with odd N, see PR text):
    L = (K + A) * T + d        K = ring_k (strap), A = a_dst - a_src (count origins, whole cycles),
                               d = arrival(receiver clk at the ring) - arrival(writer edge of word 0 at the ring), ps
    PASS iff (GUARD_LO + 0.5) T < L < (GUARD_HI - 0.5) T           defaults GUARD_LO 0, GUARD_HI = DEPTH
    -> D4: 0.5 T .. 3.5 T (width 3 T), D8: 0.5 T .. 7.5 T (width 7 T).  d is taken to the edge that actually writes (rise or
    fall writer), then the window is the same.  Outside: sticky fault (fail closed), never silent wrong data.
A crossing needs its lag spread L_hi - L_lo (all corners / OCV) to fit (DEPTH - 1) T - 2 ap (ap = T/8): then K alone cures it
(strap = K mod 2^(log2 DEPTH + 4), a die-level tie); otherwise DEPTH 8 (a block change) is needed, or NONE.

Input: crossings TSV (port, ring_depth, ring_k, ...), --lag JSON {port: {"A": cycles, "d_lo": ps, "d_hi": ps}}.  A port missing in
--lag, or lacking a field, is UNKNOWN (never IN).  Exit 0 only if every crossing is IN; 1 if any OUT; 2 otherwise.
Usage: ring_window_check.py crossings.tsv --period-ps T --lag lag.json [--aperture-ps ap] [--csv out.csv]"""
import argparse, csv, json, math, sys


def classify(depth, k, lag, T, ap):
    """-> dict(status IN|OUT_LOW|OUT_HIGH|OUT_SPREAD|UNKNOWN, L_lo, L_hi, lo_edge, hi_edge, cure, k_cure)"""
    lo_e, hi_e = 0.5 * T, (depth - 0.5) * T
    r = dict(window=[lo_e, hi_e], cure="-", k_cure=None)
    if not lag or any(lag.get(x) is None for x in ("A", "d_lo", "d_hi")):
        r.update(status="UNKNOWN", L_lo=None, L_hi=None)
        return r
    a = int(lag["A"])
    l_lo = (k + a) * T + min(lag["d_lo"], lag["d_hi"])
    l_hi = (k + a) * T + max(lag["d_lo"], lag["d_hi"])
    r.update(L_lo=l_lo, L_hi=l_hi)
    if l_lo >= lo_e + ap and l_hi <= hi_e - ap:
        r["status"] = "IN"
        return r
    spread = l_hi - l_lo
    fits = spread <= (depth - 1) * T - 2 * ap
    if fits:
        # smallest |shift| (whole counts) that centres the interval inside the window
        mid = 0.5 * (l_lo + l_hi)
        s = round((0.5 * (lo_e + hi_e) - mid) / T)
        r.update(cure="K", k_cure=k + s)
    elif depth == 4 and spread <= 7 * T - 2 * ap:
        mid = 0.5 * (l_lo + l_hi)
        s = round((0.5 * (0.5 * T + 7.5 * T) - mid) / T)
        r.update(cure="DEPTH8", k_cure=k + s)
    else:
        r["cure"] = "NONE"
    r["status"] = "OUT_SPREAD" if not fits else ("OUT_LOW" if l_lo < lo_e + ap else "OUT_HIGH")
    return r


def run(rows, lag, T, ap):
    out = []
    for r in rows:
        c = classify(int(r["ring_depth"]), int(r["ring_k"]), lag.get(r["port"]), T, ap)
        c.update(port=r["port"], depth=int(r["ring_depth"]), k=int(r["ring_k"]))
        out.append(c)
    return out


def main(argv=None):
    ap_ = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap_.add_argument("crossings")
    ap_.add_argument("--period-ps", type=float, required=True)
    ap_.add_argument("--lag", required=True)
    ap_.add_argument("--aperture-ps", type=float, default=None, help="default T/8 (plan)")
    ap_.add_argument("--csv")
    a = ap_.parse_args(argv)
    rows = list(csv.DictReader(open(a.crossings), delimiter="\t"))
    ap = a.aperture_ps if a.aperture_ps is not None else a.period_ps / 8
    res = run(rows, json.load(open(a.lag)), a.period_ps, ap)
    cnt = {}
    for x in res:
        cnt[x["status"]] = cnt.get(x["status"], 0) + 1
    cure = {}
    for x in res:
        if x["status"].startswith("OUT"):
            cure[x["cure"]] = cure.get(x["cure"], 0) + 1
    print("ring_window_check:", len(res), "crossings", cnt, "cure of OUT:", cure)
    if len(res) != len(rows):
        print("COUNT MISMATCH")
        return 2
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["port", "depth", "K", "status", "L_lo", "L_hi", "cure", "K_cure"])
            for x in res:
                w.writerow([x["port"], x["depth"], x["k"], x["status"], x["L_lo"], x["L_hi"], x["cure"], x["k_cure"]])
    return 1 if any(x["status"].startswith("OUT") for x in res) else (2 if cnt.get("UNKNOWN") else 0)


if __name__ == "__main__":
    sys.exit(main())
