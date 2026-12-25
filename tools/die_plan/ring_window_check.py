#!/usr/bin/env python3
"""ring_window_check: per-crossing in / out / unknown verdict for count-aligned landing rings (ot_dp_clk_landing_cas).

Window (RTL-derived: repo bench rtl/test/meso/ca at 1 ps, half-cycle-chain sim with odd N, rising and falling writer):
    L = (K + A) * T + d      K = the strap as the RTL realises it (see below), A = a_dst - a_src (whole count origins),
                             d = arrival(receiver clk at the ring) - arrival(writer edge of word 0 at the ring), ps
    PASS iff (GUARD_LO + 0.5) T < L < (GUARD_HI - 0.5) T, minus the aperture ap on both sides.
    RTL parameter rules (ot_dp_clk_landing_ca $fatal): DEPTH a power of two >= 4, 0 <= GUARD_LO, GUARD_LO + 2 <= GUARD_HI <= DEPTH;
    defaults GUARD_LO 0, GUARD_HI DEPTH -> D4 0.5..3.5 T, D8 0.5..7.5 T.  Optional TSV columns guard_lo / guard_hi per instance; optional `wreg` (0/1): effective K = tie - wreg (see run()).
    K: the ring takes KM = K mod 2^(log2 DEPTH + 4) (D4 64, D8 128); the tie holds K in [-KNT/2, KNT/2).  A K outside that range is
    REFUSED (UNKNOWN), never reduced silently (K 64 with A -64 would read at K 0, true lag -64 T).
    Outside the window the ring raises its sticky fault (or ready never comes), never silent wrong data -- except the 2*DEPTH*... alias
    that the extended lap tag removes; the aperture ap (default T/8) keeps the lag away from the guard edges.
Cure for an OUT crossing: a whole shift s of K (a K change moves the interval only in whole T) with ceil((lo+ap-L_lo)/T) <= s <=
floor((hi-ap-L_hi)/T) and K+s inside the strap range puts it IN at the same depth ("K"); else the same test at depth 8 ("DEPTH8", a
block change); else "NONE".  Every reported cure is re-classified before it is reported.

Input: crossings TSV (port, ring_depth, ring_k [, guard_lo, guard_hi]); --lag JSON {"unit": "ps", "ports": {port: {"A", "d_lo",
"d_hi"}}} (A integer, d finite, d_lo <= d_hi, |d| <= (depth + 4) T); --expect-count N (the die's crossing count).
Exit 0 only if the count matches N, there is at least one crossing, no port of --lag is unused, and every crossing is IN.  1 if any
OUT.  2 otherwise (UNKNOWN, refused input, count mismatch, unused lag ports, missing column).
Usage: ring_window_check.py crossings.tsv --period-ps T --lag lag.json --expect-count N [--aperture-ps ap] [--csv out.csv]"""
import argparse, csv, json, math, re, sys

INT = re.compile(r"^-?\d+$")


def is_int_num(x):
    if isinstance(x, bool):
        return False
    if isinstance(x, int):
        return True
    return isinstance(x, float) and math.isfinite(x) and x == int(x)


def ring_ok(depth, glo, ghi):
    return depth >= 4 and depth & (depth - 1) == 0 and 0 <= glo and glo + 2 <= ghi <= depth


def strap_range(depth):
    knt = 1 << (depth.bit_length() - 1 + 4)       # 2^(log2 DEPTH + 4)
    return -knt // 2, knt // 2 - 1


def window(depth, glo, ghi, T, ap):
    return (glo + 0.5) * T + ap, (ghi - 0.5) * T - ap


def shift_for(l_lo, l_hi, lo_e, hi_e, T):
    """whole-count shift s that puts [l_lo, l_hi] inside [lo_e, hi_e]; None if none"""
    s_min = math.ceil((lo_e - l_lo) / T)
    s_max = math.floor((hi_e - l_hi) / T)
    return (s_min, s_max) if s_min <= s_max else None


def classify(depth, k, lag, T, ap, glo=0, ghi=None):
    """-> dict(status IN|OUT_LOW|OUT_HIGH|UNKNOWN, L_lo, L_hi, window, cure K|DEPTH8|NONE|-, k_cure, why)"""
    ghi = depth if ghi is None else ghi
    r = dict(window=None, cure="-", k_cure=None, L_lo=None, L_hi=None, why="")

    def unknown(why):
        r.update(status="UNKNOWN", why=why)
        return r
    if not (isinstance(T, (int, float)) and math.isfinite(T) and T > 0):
        return unknown("period must be > 0")
    if not (isinstance(ap, (int, float)) and math.isfinite(ap) and 0 <= ap < T / 4):
        return unknown("aperture must be in [0, T/4)")
    if not (is_int_num(depth) and is_int_num(k) and is_int_num(glo) and is_int_num(ghi)):
        return unknown("depth / K / guards must be integers")
    if not ring_ok(depth, glo, ghi):
        return unknown(f"illegal ring: DEPTH {depth} GUARD {glo}..{ghi} (power of two >= 4, 0 <= LO, LO+2 <= HI <= DEPTH)")
    k_min, k_max = strap_range(depth)
    if not k_min <= k <= k_max:
        return unknown(f"K {k} outside the strap range {k_min}..{k_max} (K mod 2^(log2 DEPTH+4) in the ring)")
    lo_e, hi_e = window(depth, glo, ghi, T, ap)
    r["window"] = [lo_e, hi_e]
    if not isinstance(lag, dict) or any(lag.get(x) is None for x in ("A", "d_lo", "d_hi")):
        return unknown("A / d_lo / d_hi missing")
    a, dlo, dhi = lag["A"], lag["d_lo"], lag["d_hi"]
    if not is_int_num(a):
        return unknown(f"A {a!r} is not an integer")
    for nm, v in (("d_lo", dlo), ("d_hi", dhi)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            return unknown(f"{nm} {v!r} is not a finite number")
        if abs(v) > (depth + 4) * T:
            return unknown(f"{nm} {v} ps implausible (> {(depth + 4)} T): unit?")
    if dlo > dhi:
        return unknown("d_lo > d_hi (swapped bounds)")
    a = int(a)
    l_lo, l_hi = (k + a) * T + dlo, (k + a) * T + dhi
    r.update(L_lo=l_lo, L_hi=l_hi)
    if lo_e <= l_lo and l_hi <= hi_e:
        r["status"] = "IN"
        return r
    r["status"] = "OUT_LOW" if l_lo < lo_e else "OUT_HIGH"
    # cure at the same depth: exact whole-shift test, K stays in the strap, then re-classified
    sh = shift_for(l_lo, l_hi, lo_e, hi_e, T)
    if sh:
        cand = [s for s in range(sh[0], sh[1] + 1) if k_min <= k + s <= k_max]
        if cand:
            s = min(cand, key=lambda s: (abs(s), s))
            if classify(depth, k + s, lag, T, ap, glo, ghi)["status"] == "IN":
                r.update(cure="K", k_cure=k + s)
                return r
    if depth == 4:
        # try the 8-deep window with the best whole shift inside the depth-8 strap
        lo8, hi8 = window(8, 0, 8, T, ap)
        sh8 = shift_for(l_lo, l_hi, lo8, hi8, T)
        if sh8:
            k8_min, k8_max = strap_range(8)
            cand = [s for s in range(sh8[0], sh8[1] + 1) if k8_min <= k + s <= k8_max]
            if cand:
                s = min(cand, key=lambda s: (abs(s), s))
                if classify(8, k + s, lag, T, ap, 0, 8)["status"] == "IN":
                    r.update(cure="DEPTH8", k_cure=k + s)
                    return r
    r["cure"] = "NONE"
    return r


# ---------------------------------------------------------------------------------------------------------------------
# --mode qfd: ot_qfd_land (QC / KV / HBM landing tiles qfd_landh*, qkd_landsh*, hbfd_land*), D = 4, 3-bit tie K.
# Measured by RTL simulation (iverilog, real ot_qfd_lane_st chain + ot_qfd_land, N frames 4, 5, 6, receiver phase swept 0..16 ns, G, R0, K
# varied): with L = t_rx(R0) + K_abs*T - t_wr(0)   [t_rx(R0): receiver root edge at which rs rises; t_wr(0): lane write edge at which the
# write counter leaves 0; K_abs: the intended absolute K = E + G - R0, NOT reduced]  the ring passes iff  -T < L < (D-1)*T  (width D*T,
# independent of N, K, G, R0).  The tie holds K_abs mod 2D only, and the epoch compare is mod 2D: an L inside the window shifted by any
# multiple of 2D*T reads the wrong word set with NO fault (silent, constant age -8 edges); other out-of-window L raise the sticky fault
# only after warm-up and only if the read slot was written.  So for this cell the static check is the ONLY protection:
# every OUT is a failure, `fault_visible` merely says whether the chip would have noticed.
# ---------------------------------------------------------------------------------------------------------------------
QFD_D = 4


def classify_qfd(k_tie, lag, T, ap, depth=QFD_D):
    r = dict(window=None, cure="-", k_cure=None, L_lo=None, L_hi=None, why="", fault_visible=None)

    def unknown(why):
        r.update(status="UNKNOWN", why=why)
        return r
    if not (isinstance(T, (int, float)) and math.isfinite(T) and T > 0):
        return unknown("period must be > 0")
    if not (isinstance(ap, (int, float)) and math.isfinite(ap) and 0 <= ap < T / 4):
        return unknown("aperture must be in [0, T/4)")
    if depth != QFD_D:
        return unknown(f"qfd mode is simulated for D {QFD_D} only (got {depth})")
    if not (is_int_num(k_tie) and 0 <= k_tie <= 2 * depth - 1):
        return unknown(f"tie K {k_tie!r} is not a 3-bit value")
    if not isinstance(lag, dict) or any(lag.get(x) is None for x in ("k_abs", "x_lo", "x_hi")):
        return unknown("k_abs / x_lo / x_hi missing")
    ka, xlo, xhi = lag["k_abs"], lag["x_lo"], lag["x_hi"]
    if not is_int_num(ka):
        return unknown(f"k_abs {ka!r} is not an integer")
    ka = int(ka)
    if (ka - int(k_tie)) % (2 * depth) != 0:
        return unknown(f"tie K {k_tie} != k_abs {ka} mod {2 * depth}")
    for nm, v in (("x_lo", xlo), ("x_hi", xhi)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            return unknown(f"{nm} {v!r} is not a finite number")
        if abs(v) > (abs(ka) + 4 * depth) * T:
            return unknown(f"{nm} {v} ps implausible: unit?")
    if xlo > xhi:
        return unknown("x_lo > x_hi (swapped bounds)")
    lo_e, hi_e = -T + ap, (depth - 1) * T - ap
    r["window"] = [lo_e, hi_e]
    l_lo, l_hi = ka * T + xlo, ka * T + xhi
    r.update(L_lo=l_lo, L_hi=l_hi)
    if lo_e <= l_lo and l_hi <= hi_e:
        r["status"] = "IN"
        return r
    r["status"] = "OUT_LOW" if l_lo < lo_e else "OUT_HIGH"
    per = 2 * depth * T                                   # alias period: epoch compare is mod 2D
    r["fault_visible"] = not any(lo_e + m * per - ap <= l_hi and l_lo <= hi_e + m * per + ap for m in range(-8, 9) if m != 0)
    sh = shift_for(l_lo, l_hi, lo_e, hi_e, T)
    if sh:
        s = min(range(sh[0], sh[1] + 1), key=lambda s: (abs(s), s))
        r.update(cure="K", k_cure=ka + s)                 # absolute K; tie = k_cure mod 2D
    else:
        r["cure"] = "NONE"
    return r


def load_rows(path):
    with open(path, newline="") as f:
        rd = csv.DictReader(f, delimiter="\t")
        need = {"port", "ring_depth", "ring_k"}
        if not rd.fieldnames or not need <= set(rd.fieldnames):
            raise ValueError(f"crossings TSV needs columns {sorted(need)}, has {rd.fieldnames}")
        return list(rd)


def num(s):
    return int(s) if isinstance(s, str) and INT.match(s.strip()) else None


def run(rows, lag, T, ap, mode="ring"):
    out = []
    for r in rows:
        if mode == "qfd":
            depth, kt = num(r["ring_depth"]), num(r["ring_k"])
            if r.get("wreg") not in (None, ""):          # ot_qfd_land has no WREG: a wreg column would be ignored silently
                out.append(dict(status="UNKNOWN", L_lo=None, L_hi=None, window=None, cure="-", k_cure=None, port=r["port"],
                                depth=depth, k=kt, why="wreg column given in --mode qfd (ot_qfd_land has no WREG): refused"))
                continue
            c = classify_qfd(kt, lag.get(r["port"]), T, ap, depth) if depth is not None and kt is not None else dict(
                status="UNKNOWN", L_lo=None, L_hi=None, window=None, cure="-", k_cure=None, why="depth / tie K not integers")
            c.update(port=r["port"], depth=depth, k=kt)
            out.append(c)
            continue
        depth, k = num(r["ring_depth"]), num(r["ring_k"])
        glo = num(r["guard_lo"]) if r.get("guard_lo") not in (None, "") else 0
        ghi = num(r["guard_hi"]) if r.get("guard_hi") not in (None, "") else depth
        if depth is None or k is None or glo is None or ghi is None:
            c = dict(status="UNKNOWN", L_lo=None, L_hi=None, window=None, cure="-", k_cure=None,
                     why="depth / K / guards are not integers in the TSV")
        else:
            wr = num(r["wreg"]) if r.get("wreg") not in (None, "") else 0
            if wr not in (0, 1):
                c = dict(status="UNKNOWN", L_lo=None, L_hi=None, window=None, cure="-", k_cure=None, why="wreg must be 0 or 1")
            else:
                # WREG=1 starts the writer one fclk edge late (== the WREG=0 ring fed through one flop, results/dh58_turnb_1103/wreg_equiv):
                # the tie is K_plan + 1, so with A counted from the undelayed start origins the effective K is tie - wreg.
                kk = k - wr
                if wr and not strap_range(depth)[0] <= k <= strap_range(depth)[1]:
                    c = dict(status="UNKNOWN", L_lo=None, L_hi=None, window=None, cure="-", k_cure=None, why="tie outside strap range")
                else:
                    c = classify(depth, kk, lag.get(r["port"]), T, ap, glo, ghi)
        c.update(port=r["port"], depth=depth, k=k)
        out.append(c)
    return out


def main(argv=None):
    ap_ = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap_.add_argument("crossings")
    ap_.add_argument("--period-ps", type=float, required=True)
    ap_.add_argument("--lag", required=True)
    ap_.add_argument("--expect-count", type=int, required=True, help="the die's crossing count")
    ap_.add_argument("--aperture-ps", type=float, default=None, help="default T/8 (plan)")
    ap_.add_argument("--mode", choices=("ring", "qfd"), default="ring",
                     help="ring = ot_dp_clk_landing_cas; qfd = ot_qfd_land (lag json per port: k_abs, x_lo, x_hi)")
    ap_.add_argument("--csv")
    a = ap_.parse_args(argv)
    try:
        rows = load_rows(a.crossings)
        lagdoc = json.load(open(a.lag))
    except (ValueError, OSError) as e:
        print("ring_window_check: REFUSED:", e)
        return 2
    if not isinstance(lagdoc, dict) or lagdoc.get("unit") != "ps" or not isinstance(lagdoc.get("ports"), dict):
        print('ring_window_check: REFUSED: lag json must be {"unit": "ps", "ports": {...}}')
        return 2
    lag = lagdoc["ports"]
    T = a.period_ps
    ap = a.aperture_ps if a.aperture_ps is not None else T / 8
    res = run(rows, lag, T, ap, a.mode)
    cnt = {}
    for x in res:
        cnt[x["status"]] = cnt.get(x["status"], 0) + 1
    cure = {}
    for x in res:
        if x["status"].startswith("OUT"):
            cure[x["cure"]] = cure.get(x["cure"], 0) + 1
    ports = [x["port"] for x in res]
    dup = sorted({p for p in ports if ports.count(p) > 1})
    unused = sorted(set(lag) - set(ports))
    print("ring_window_check:", len(res), "crossings", cnt, "cure of OUT:", cure)
    problems = []
    if not res:
        problems.append("zero crossings")
    if len(res) != a.expect_count:
        problems.append(f"crossing count {len(res)} != expected {a.expect_count}")
    if dup:
        problems.append(f"duplicate ports {dup[:5]}")
    if unused:
        problems.append(f"{len(unused)} lag ports not in the crossings file: {unused[:5]}")
    why = {}
    for x in res:
        if x["status"] == "UNKNOWN":
            why[x["why"]] = why.get(x["why"], 0) + 1
    for w, n in sorted(why.items(), key=lambda kv: -kv[1])[:5]:
        print(f"UNKNOWN x{n}: {w}")
    for p in problems:
        print("PROBLEM:", p)
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["port", "depth", "K", "status", "L_lo", "L_hi", "cure", "K_cure", "why"])
            for x in res:
                w.writerow([x["port"], x["depth"], x["k"], x["status"], x["L_lo"], x["L_hi"], x["cure"], x["k_cure"], x["why"]])
    if any(x["status"].startswith("OUT") for x in res):
        return 1
    return 2 if (problems or cnt.get("UNKNOWN")) else 0


if __name__ == "__main__":
    sys.exit(main())
