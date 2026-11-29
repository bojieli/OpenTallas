#!/usr/bin/env python3
"""ASAP7 wire-RC calibration to routed OpenRCX (lane FLOW, 2026-10-25).

Subcommands
  emit   --scales JSON --out FILE      write a setRC.tcl (stock ASAP7 values x per-layer R/C scales, via R scales)
  fit    --wire W.tsv --spef S.spef [...] per-layer unit C / unit R least squares: SPEF net totals vs routed length per layer
  nets   --wire W.tsv --n N --out F     longest routed signal nets (setup sanity list)
  cmp    --ref RCX.tsv --est EST.tsv    est-minus-RCX clock-arrival / net-delay statistics (ps)

Pipeline (diagnostic, docker --memory on a fleet host, run dirs mounted read-only):
  rc_calib_run.sh <signoff_dir> <out> <M2-M5> <mem_gb> wd                 -> <out>/wire.tsv (rc_calib_wire_dump.py, 6_final.odb)
  rc_calib.py nets --wire <out>/wire.tsv --n 150 --out <out>/nets.txt
  rc_calib_run.sh <signoff_dir> <out> <M2-M5> <mem_gb> "rcx_tt rcx_ff est_tt est_ff"
      rcx = 6_final.odb + 6_final.spef; est = 5_1_grt.odb + its stored GRT routes + each <out>/rc/*.tcl
      (rc_calib_probe.tcl; source latency 0, propagated clocks, same libs/SDC as the signoff session)
  rc_calib.py fit --wire <out>/wire.tsv --spef 6_final.spef [--sigtype CLOCK|SIGNAL]
  rc_calib.py cmp --ref <out>/tt_rcx_rcx.tsv --est <out>/tt_est_<rc>.tsv

Per-layer calibration from signed routed DBs (TOOL-PROTO 2026-11-29, FABLE-INFRA-GAPS G6):
  fitkit  --kit K --out DIR [--image IMG] [--mem GB]   one routed kit (6_final.odb + 6_final.spef, read-only): wire dump, per-layer
          unit R / C fit for SIGNAL and CLOCK nets (M2..M9 as routed), and the routed layer mix per length bin -> DIR/rcfit.json.
          Run it through ot-run on the host that has K.
  merge   --fits F.json ... --out TABLE.json [--tcl-dir D]   per die: net-weighted per-layer signal unit R / C, the length-binned
          layer-assignment-aware effective wire R / C (what the router actually did per length bin), and the routed-mix
          set_wire_rc -signal; with --tcl-dir one setRC_proto_<die>.tcl per die (signal per-layer C into the GRT table, the
          routed-mix placement value, stock vias).  TOOL-STAGEBAL and PILOT-TOOLPLACE read TABLE.json ("estimate" below).
  estimate --table TABLE.json --die D --len UM [--rdrv OHM] [--cload FF]   layer-aware r / c and Elmore delay of an unbuffered
          wire of that routed length (driver R and load C optional), and the ps/um the long-net bin implies.
"""
import argparse, json, math, re, sys


def library_prefix(session, receipt):
    """Keep the selected signoff library setup, including exact-library loaders.

    New signoff sessions load libraries through a procedure; selecting only
    top-level read_liberty lines silently produces an empty timing library.
    Stop before reading the implementation so the RC probe can select its DB.
    """
    lines = session.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if re.match(r'^read_db\s', line):
            return ''.join(lines[:i]).replace('/out/libraries.json', receipt)
    raise ValueError('signoff session lacks an implementation read_db boundary')

STOCK_LAYER = {  # ORFS platforms/asap7/setRC.tcl: R kOhm/um, C fF/um
    "M1": (7.04175e-02, 1e-10), "M2": (2.97127e-02, 1.74942e-01), "M3": (3.12870e-02, 1.55554e-01),
    "M4": (1.80365e-02, 1.78475e-01), "M5": (1.89935e-02, 1.64264e-01), "M6": (1.18796e-02, 1.87426e-01),
    "M7": (1.25096e-02, 1.62979e-01), "M8": (8.44765e-03, 1.03962e-01), "M9": (8.89556e-03, 9.28446e-02)}
STOCK_VIA = {"V1": 1.72e-02, "V2": 1.72e-02, "V3": 1.72e-02, "V4": 1.18e-02, "V5": 1.18e-02,
             "V6": 8.20e-03, "V7": 8.20e-03, "V8": 6.30e-03, "V9": 6.30e-03}  # kOhm per cut
STOCK_WIRE = {"signal": (2.65684e-02, 1.65790e-01), "clock": (2.14161e-02, 1.45426e-01)}
LAYERS = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]


def layer_values(params):
    """params: {"layer": {"M2": {"r": x, "c": y} | absolute {"R":..,"C":..}}, "via": {"V1": s}, "default": {"r":,"c":}}
    Returns (layer {L: (R, C)}, via {V: R}) in setRC units."""
    d = params.get("default", {})
    lay = {}
    for L in LAYERS:
        r0, c0 = STOCK_LAYER[L]
        p = params.get("layer", {}).get(L, {})
        R = p["R"] if "R" in p else r0 * p.get("r", d.get("r", 1.0))
        C = p["C"] if "C" in p else c0 * p.get("c", d.get("c", 1.0))
        lay[L] = (R, C)
    via = {}
    for V, r0 in STOCK_VIA.items():
        p = params.get("via", {}).get(V)
        if isinstance(p, dict) and "R" in p:
            via[V] = p["R"]
        else:
            via[V] = r0 * (p if p is not None else params.get("via_default", d.get("r", 1.0)))
    return lay, via


def emit_tcl(params, header=""):
    lay, via = layer_values(params)
    out = [("# " + h).rstrip() for h in header.splitlines()] if header else []
    for L in LAYERS:
        R, C = lay[L]
        out.append("set_layer_rc -layer %s -resistance %.5E -capacitance %.5E" % (L, R, C))
    # set_wire_rc (placement-stage, layer-agnostic): stock ratio to the M2-M5 mean, applied to the calibrated M2-M5 mean
    def mean(ix, src):
        return sum(src[L][ix] for L in ("M2", "M3", "M4", "M5")) / 4.0
    for kind in ("signal", "clock"):
        r0, c0 = STOCK_WIRE[kind]
        R = r0 / mean(0, STOCK_LAYER) * mean(0, lay)
        C = c0 / mean(1, STOCK_LAYER) * mean(1, lay)
        out.append("set_wire_rc -%s -resistance %.5E -capacitance %.5E" % (kind, R, C))
    for V in sorted(via):
        out.append("set_layer_rc -via %s -resistance %.5E" % (V, via[V]))
    return "\n".join(out) + "\n"


def parse_wire(path):
    """wire_dump.py TSV -> {net: (sigtype, {layer_or_V@layer: value})}"""
    res = {}
    with open(path) as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 3:
                continue
            acc = {}
            for kv in p[2].split():
                k, v = kv.split("=")
                acc[k] = float(v)
            res[p[0]] = (p[1], acc)
    return res


def _unesc(n):
    return n.replace("\\", "")


def parse_spef(path, want=None):
    """-> {net: (C_fF, R_ohm_sum)}; SPEF C_UNIT/R_UNIT honoured (PF/FF, OHM/KOHM)."""
    cu, ru = 1.0, 1.0
    names = {}
    res = {}
    cur = None; sec = None; rs = 0.0; ctot = 0.0
    with open(path) as f:
        for line in f:
            if not line or line[0] == "\n":
                continue
            if line.startswith("*C_UNIT"):
                v, u = line.split()[1:3]; cu = float(v) * {"PF": 1e3, "FF": 1.0}[u.upper()]
            elif line.startswith("*R_UNIT"):
                v, u = line.split()[1:3]; ru = float(v) * {"OHM": 1.0, "KOHM": 1e3}[u.upper()]
            elif line.startswith("*D_NET"):
                _, n, c = line.split()[:3]
                n = names.get(n, n)
                cur = _unesc(n); ctot = float(c) * cu; rs = 0.0; sec = None
            elif line.startswith("*RES"):
                sec = "R"
            elif line.startswith("*CAP") or line.startswith("*CONN"):
                sec = "C"
            elif line.startswith("*END"):
                if cur is not None and (want is None or cur in want):
                    res[cur] = (ctot, rs)
                cur = None; sec = None
            elif line.startswith("*") and cur is None and line[1].isdigit():
                k, v = line.split()[:2]
                names[k] = v
            elif sec == "R" and cur is not None:
                p = line.split()
                if len(p) >= 4:
                    rs += float(p[3]) * ru
    return res


def lstsq(rows, ys, ridge=0.0, prior=None):
    """Plain normal-equation least squares (no numpy): minimize |Ax-y|^2 + ridge*|x-prior|^2."""
    k = len(rows[0])
    A = [[0.0] * k for _ in range(k)]
    b = [0.0] * k
    for r, y in zip(rows, ys):
        for i in range(k):
            if r[i] == 0:
                continue
            b[i] += r[i] * y
            for j in range(k):
                A[i][j] += r[i] * r[j]
    if ridge:
        for i in range(k):
            A[i][i] += ridge
            b[i] += ridge * (prior[i] if prior else 0.0)
    # Gauss-Jordan
    M = [A[i] + [b[i]] for i in range(k)]
    for c in range(k):
        piv = max(range(c, k), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-30:
            continue
        M[c], M[piv] = M[piv], M[c]
        for r in range(k):
            if r != c and M[r][c]:
                fct = M[r][c] / M[c][c]
                M[r] = [a - fct * bb for a, bb in zip(M[r], M[c])]
    return [M[i][k] / M[i][i] if M[i][i] else 0.0 for i in range(k)]


def fit_layers(wire, spef, layers, min_len=5.0, sigtype=None):
    """Per-layer unit C (fF/um, no intercept: SPEF PIN_CAP NONE) and unit R (Ohm/um) + per-via-level R (Ohm/cut).
    Only nets with total routed length >= min_len um. Returns dict + residual stats."""
    vias = ["V@" + L for L in ["M1"] + layers[:-1]]
    rc, yc, rr, yr = [], [], [], []
    for n, (st, acc) in wire.items():
        if n not in spef or (sigtype and st != sigtype):
            continue
        tot = sum(acc.get(L, 0.0) for L in layers)
        if tot < min_len:
            continue
        C, R = spef[n]
        xl = [acc.get(L, 0.0) for L in layers]
        # M1 pin-access stubs: tiny, folded into the M2 column
        xl[0] += acc.get("M1", 0.0)
        rc.append(xl); yc.append(C)
        rr.append(xl + [acc.get(v, 0.0) for v in vias]); yr.append(R)
    if not rc:
        return None
    c = lstsq(rc, yc)
    r = lstsq(rr, yr)

    def stats(rows, ys, x):
        e = [sum(a * b for a, b in zip(row, x)) / y - 1 for row, y in zip(rows, ys) if y > 0]
        e.sort()
        return {"n": len(e), "mean_rel": sum(e) / len(e), "p05": e[int(.05 * len(e))], "p95": e[int(.95 * len(e)) - 1]}
    return {"layers": layers, "C_fF_per_um": dict(zip(layers, c)), "R_ohm_per_um": dict(zip(layers, r[:len(layers)])),
            "via_R_ohm": dict(zip(vias, r[len(layers):])), "C_fit": stats(rc, yc, c), "R_fit": stats(rr, yr, r)}


def read_probe(path):
    ck, net, meta = {}, {}, {}
    with open(path) as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p[0] == "CK" and len(p) > 2 and p[2] not in ("", "nan"):
                ck[p[1]] = float(p[2])
            elif p[0] == "NET" and len(p) > 3:
                net[(p[1], p[2])] = float(p[3])
            elif p[0] in ("HOLD", "SETUP"):
                meta[p[0]] = (float(p[1]), int(p[2]))
    return ck, net, meta


def err_stats(d):
    if not d:
        return None
    a = sorted(abs(x) for x in d)
    n = len(d)
    return {"n": n, "mean": round(sum(d) / n, 2), "mean_abs": round(sum(a) / n, 2),
            "p95_abs": round(a[min(n - 1, int(0.95 * n))], 2), "max_abs": round(a[-1], 2),
            "std": round(math.sqrt(sum((x - sum(d) / n) ** 2 for x in d) / n), 2)}


def compare(ref, est):
    rck, rnet, rmeta = read_probe(ref)
    eck, enet, emeta = read_probe(est)
    dck = [eck[k] - rck[k] for k in eck if k in rck]
    dnet = [enet[k] - rnet[k] for k in enet if k in rnet]
    rel = [(enet[k] - rnet[k]) / rnet[k] for k in enet if k in rnet and rnet[k] > 5.0]
    out = {"clock_arrival": err_stats(dck), "net_delay": err_stats(dnet),
           "net_delay_rel_mean": round(sum(rel) / len(rel), 3) if rel else None,
           "hold_wns_est": emeta.get("HOLD"), "hold_wns_rcx": rmeta.get("HOLD"),
           "setup_wns_est": emeta.get("SETUP"), "setup_wns_rcx": rmeta.get("SETUP")}
    return out


LEN_BINS = (0.0, 20.0, 50.0, 100.0, 200.0, 400.0, 800.0, 1600.0, 1e12)
ROUTE_LAYERS = ["M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]


def bin_name(lo, hi):
    return "%d-%s" % (lo, "inf" if hi > 1e11 else "%d" % hi)


def layer_mix(wire, sigtype="SIGNAL", bins=LEN_BINS):
    """routed layer mix per routed-length bin: {bin: {"nets", "um", "frac": {L: f}, "via_per_um"}} (M1 stubs folded into M2)"""
    acc = {}
    for _, (st, a) in wire.items():
        if sigtype and st != sigtype:
            continue
        ln = {L: a.get(L, 0.0) for L in ROUTE_LAYERS}
        ln["M2"] += a.get("M1", 0.0)
        tot = sum(ln.values())
        if tot <= 0:
            continue
        nv = sum(v for k, v in a.items() if k.startswith("V@"))
        for lo, hi in zip(bins, bins[1:]):
            if lo <= tot < hi:
                b = acc.setdefault(bin_name(lo, hi), {"nets": 0, "um": 0.0, "layer_um": dict.fromkeys(ROUTE_LAYERS, 0.0), "vias": 0.0})
                b["nets"] += 1
                b["um"] += tot
                b["vias"] += nv
                for L in ROUTE_LAYERS:
                    b["layer_um"][L] += ln[L]
                break
    out = {}
    for k, b in acc.items():
        out[k] = {"nets": b["nets"], "um": round(b["um"], 1),
                  "frac": {L: round(v / b["um"], 4) for L, v in b["layer_um"].items() if v > 0},
                  "via_per_um": round(b["vias"] / b["um"], 4)}
    return out


def effective_rc(mix, unit_r, unit_c, via_r=None):
    """per bin: length-weighted r (Ohm/um, incl. via R per um when via_r given) and c (fF/um) over the routed layer mix"""
    out = {}
    for k, b in mix.items():
        r = sum(f * unit_r.get(L, 0.0) for L, f in b["frac"].items())
        c = sum(f * unit_c.get(L, 0.0) for L, f in b["frac"].items())
        if via_r:
            r += b.get("via_per_um", 0.0) * via_r
        out[k] = {"r_ohm_um": round(r, 3), "c_ff_um": round(c, 5), "nets": b["nets"]}
    return out


def _clean_fit(f, layers):
    """least-squares unit values -> keep physically sane per-layer numbers, else the stock value (sparse layers)"""
    R, C = {}, {}
    for L in layers:
        r = (f or {}).get("R_ohm_per_um", {}).get(L)
        c = (f or {}).get("C_fF_per_um", {}).get(L)
        r0, c0 = STOCK_LAYER[L][0] * 1e3, STOCK_LAYER[L][1]
        R[L] = r if (r is not None and 0.3 * r0 <= r <= 3 * r0) else r0
        C[L] = c if (c is not None and 0.3 * c0 <= c <= 3 * c0) else c0
    return R, C


def fitkit(kit, out, image="openroad/orfs:asap7lock", mem=32):
    """run in the host that has the kit: wire dump of 6_final.odb in docker (read-only mounts), then the fits, -> out/rcfit.json"""
    import glob, os, subprocess
    bases = glob.glob(os.path.join(kit, "run", "results", "asap7", "*", "base"))
    if len(bases) != 1:
        raise SystemExit("fitkit: %s: want one run/results/asap7/*/base" % kit)
    base = bases[0]
    odb, spef = os.path.join(base, "6_final.odb"), os.path.join(base, "6_final.spef")
    for f in (odb, spef):
        if not os.path.isfile(f):
            raise SystemExit("fitkit: missing %s" % f)
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    wtsv = os.path.join(out, "wire.tsv")
    if not os.path.isfile(wtsv):
        cmd = ["docker", "run", "--rm", "--memory=%dg" % mem, "-v", "%s:/base:ro" % base, "-v", "%s:/t:ro" % here, "-v", "%s:/w" % out,
               image, "bash", "-c", "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /t/rc_calib_wire_dump.py /base/6_final.odb /w/wire.tsv; chown %d:%d /w/wire.tsv" % (os.getuid(), os.getgid())]
        subprocess.run(cmd, check=True)
    wire = parse_wire(wtsv)
    sp = parse_spef(spef, set(wire))
    used = [L for L in ROUTE_LAYERS if any(a.get(L, 0) > 0 for _, a in list(wire.values())[:200000])]
    used = used or ["M2", "M3", "M4", "M5"]
    res = {"schema": "opentallas.rcfit.v1", "kit": kit, "base": base, "layers": used, "nets_dumped": len(wire), "nets_spef": len(sp)}
    for st in ("SIGNAL", "CLOCK"):
        f = fit_layers(wire, sp, used, 5.0, st)
        res["fit_" + st.lower()] = f
        if f:
            R, C = _clean_fit(f, used)
            vr = f.get("via_R_ohm") or {}
            vmean = sum(vr.values()) / len(vr) if vr else 17.2
            mix = layer_mix(wire, st)
            res["mix_" + st.lower()] = mix
            res["eff_" + st.lower()] = effective_rc(mix, R, C, vmean if 0 < vmean < 200 else 17.2)
            res["unit_" + st.lower()] = {"R_ohm_um": R, "C_ff_um": C}
    with open(os.path.join(out, "rcfit.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    return res


def merge_fits(fits):
    """[(die, rcfit dict)] -> table {die: {"unit_signal": {R,C}, "eff_signal": {bin: {r,c}}, "wire_rc_signal": (R kOhm/um, C fF/um), "n_kits"}}"""
    by = {}
    for die, f in fits:
        by.setdefault(die, []).append(f)
    out = {}
    for die, fs in by.items():
        wsum = {}
        R, C = {}, {}
        for f in fs:
            u = f.get("unit_signal")
            n = ((f.get("fit_signal") or {}).get("C_fit") or {}).get("n", 0)
            if not u or not n:
                continue
            for L in u["R_ohm_um"]:
                wsum[L] = wsum.get(L, 0) + n
                R[L] = R.get(L, 0) + n * u["R_ohm_um"][L]
                C[L] = C.get(L, 0) + n * u["C_ff_um"][L]
        R = {L: round(R[L] / wsum[L], 3) for L in R}
        C = {L: round(C[L] / wsum[L], 5) for L in C}
        eff = {}
        for f in fs:
            for b, v in (f.get("eff_signal") or {}).items():
                e = eff.setdefault(b, {"r": 0.0, "c": 0.0, "nets": 0})
                e["r"] += v["r_ohm_um"] * v["nets"]; e["c"] += v["c_ff_um"] * v["nets"]; e["nets"] += v["nets"]
        eff = {b: {"r_ohm_um": round(e["r"] / e["nets"], 3), "c_ff_um": round(e["c"] / e["nets"], 5), "nets": e["nets"]}
               for b, e in eff.items() if e["nets"]}
        # routed-mix placement value: length-weighted over every signal net (long nets dominate the length)
        um = {}
        for f in fs:
            for b, m in (f.get("mix_signal") or {}).items():
                for L, fr in m["frac"].items():
                    um[L] = um.get(L, 0.0) + fr * m["um"]
        tot = sum(um.values()) or 1.0
        frac = {L: v / tot for L, v in um.items()}
        wr = sum(frac[L] * R.get(L, STOCK_LAYER[L][0] * 1e3) for L in frac)
        wc = sum(frac[L] * C.get(L, STOCK_LAYER[L][1]) for L in frac)
        out[die] = {"n_kits": len(fs), "kits": [f.get("kit") for f in fs], "unit_signal": {"R_ohm_um": R, "C_ff_um": C},
                    "eff_signal": dict(sorted(eff.items(), key=lambda kv: float(kv[0].split("-")[0]))),
                    "routed_frac": {L: round(v, 4) for L, v in sorted(frac.items())},
                    "wire_rc_signal": {"R_ohm_um": round(wr, 3), "C_ff_um": round(wc, 5)}}
    return out


def emit_proto_tcl(die, t, header=""):
    """setRC_proto_<die>.tcl: signal-net per-layer unit C / R from the routed fits in the GRT table (vias stock), the routed-mix set_wire_rc -signal"""
    lines = ["# setRC_proto_%s.tcl (rc_calib.py merge, TOOL-PROTO): per-layer signal unit R/C fitted on %d signed routed kits of %s" % (die, t["n_kits"], die)]
    lines += ["# " + h for h in header.splitlines() if h]
    for L in LAYERS:
        if L in t["unit_signal"]["R_ohm_um"]:
            lines.append("set_layer_rc -layer %s -resistance %.5E -capacitance %.5E" % (L, t["unit_signal"]["R_ohm_um"][L] / 1e3, t["unit_signal"]["C_ff_um"][L]))
    w = t["wire_rc_signal"]
    lines.append("set_wire_rc -signal -resistance %.5E -capacitance %.5E" % (w["R_ohm_um"] / 1e3, w["C_ff_um"]))
    return "\n".join(lines) + "\n"


def estimate(table, die, length, rdrv=0.0, cload=0.0):
    t = table[die]
    eff = t["eff_signal"]
    pick = None
    for b, v in eff.items():
        lo, hi = b.split("-")
        if float(lo) <= length < (1e12 if hi == "inf" else float(hi)):
            pick = (b, v)
    if pick is None:
        pick = list(eff.items())[-1]
    r, c = pick[1]["r_ohm_um"], pick[1]["c_ff_um"]
    # Elmore (ohm * fF = 1e-3 ps): 0.5 r c L^2 + Rd (c L + Cl) + r L Cl
    d = 1e-3 * (0.5 * r * c * length * length + rdrv * (c * length + cload) + r * length * cload)
    return {"die": die, "len_um": length, "bin": pick[0], "r_ohm_um": r, "c_ff_um": c, "elmore_ps": round(d, 2),
            "ps_per_um_unbuffered": round(d / length, 4) if length else None,
            "wire_rc_signal": t["wire_rc_signal"], "stock_m2m5_signal_ohm_um": 28.8}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("emit"); e.add_argument("--scales", required=True); e.add_argument("--out", required=True)
    e.add_argument("--header", default="")
    f = sp.add_parser("fit"); f.add_argument("--wire", nargs="+", required=True); f.add_argument("--spef", nargs="+", required=True)
    f.add_argument("--layers", default="M2,M3,M4,M5"); f.add_argument("--out"); f.add_argument("--sigtype")
    f.add_argument("--min-len", type=float, default=5.0)
    n = sp.add_parser("nets"); n.add_argument("--wire", required=True); n.add_argument("--n", type=int, default=200)
    n.add_argument("--out", required=True)
    c = sp.add_parser("cmp"); c.add_argument("--ref", required=True); c.add_argument("--est", required=True)
    l = sp.add_parser('libs'); l.add_argument('--session', required=True); l.add_argument('--out', required=True)
    l.add_argument('--receipt', required=True)
    fk = sp.add_parser("fitkit"); fk.add_argument("--kit", required=True); fk.add_argument("--out", required=True)
    fk.add_argument("--image", default="openroad/orfs:asap7lock"); fk.add_argument("--mem", type=int, default=32)
    mg = sp.add_parser("merge"); mg.add_argument("--fits", nargs="+", required=True, help="DIE=path/rcfit.json or path (die from the kit path)")
    mg.add_argument("--out", required=True); mg.add_argument("--tcl-dir")
    es = sp.add_parser("estimate"); es.add_argument("--table", required=True); es.add_argument("--die", required=True)
    es.add_argument("--len", type=float, required=True); es.add_argument("--rdrv", type=float, default=0.0); es.add_argument("--cload", type=float, default=0.0)
    a = ap.parse_args(argv)
    if a.cmd == "fitkit":
        r = fitkit(a.kit, a.out, a.image, a.mem)
        print(json.dumps({k: r.get(k) for k in ("kit", "layers", "nets_dumped", "nets_spef", "unit_signal", "unit_clock")}))
        return
    if a.cmd == "merge":
        import re as _re
        fits = []
        for x in a.fits:
            die, _, path = x.rpartition("=") if "=" in x else (None, None, x)
            f = json.load(open(path))
            if not die:
                m = _re.search(r"/runs/([a-z0-9_]+)/kit-wave/", f.get("kit", "")) or _re.search(r"/closed/([a-z0-9_]+)/", f.get("kit", ""))
                die = m.group(1) if m else "unknown"
            fits.append((die, f))
        t = merge_fits(fits)
        doc = {"schema": "opentallas.rc_layer_table.v1", "dies": t,
               "note": "per-die signal unit R/C (Ohm/um, fF/um) fitted on signed routed kits (rc_calib.py fitkit); eff_signal = routed-length-binned layer-assignment-aware wire r/c"}
        open(a.out, "w").write(json.dumps(doc, indent=1))
        if a.tcl_dir:
            import os as _os
            _os.makedirs(a.tcl_dir, exist_ok=True)
            for die, td in t.items():
                open(_os.path.join(a.tcl_dir, "setRC_proto_%s.tcl" % die), "w").write(emit_proto_tcl(die, td))
        print(json.dumps({d: {"n_kits": v["n_kits"], "wire_rc_signal": v["wire_rc_signal"], "routed_frac": v["routed_frac"]} for d, v in t.items()}, indent=1))
        return
    if a.cmd == "estimate":
        print(json.dumps(estimate(json.load(open(a.table))["dies"], a.die, a.len, a.rdrv, a.cload)))
        return
    if a.cmd == 'libs':
        with open(a.session) as source, open(a.out, 'w') as dest:
            dest.write(library_prefix(source.read(), a.receipt))
    elif a.cmd == "emit":
        params = json.loads(open(a.scales).read()) if not a.scales.lstrip().startswith("{") else json.loads(a.scales)
        open(a.out, "w").write(emit_tcl(params, a.header))
    elif a.cmd == "fit":
        wire, spef = {}, {}
        for w, s in zip(a.wire, a.spef):
            wd = parse_wire(w)
            sd = parse_spef(s, set(wd))
            tag = w + ":"
            wire.update({tag + k: v for k, v in wd.items()})
            spef.update({tag + k: v for k, v in sd.items()})
        r = fit_layers(wire, spef, a.layers.split(","), a.min_len, a.sigtype)
        s = json.dumps(r, indent=1)
        if a.out:
            open(a.out, "w").write(s)
        print(s)
    elif a.cmd == "nets":
        w = parse_wire(a.wire)
        tot = sorted(((sum(v for k, v in acc.items() if not k.startswith("V@")), nm)
                      for nm, (st, acc) in w.items() if st == "SIGNAL"), reverse=True)
        open(a.out, "w").write("\n".join(nm for _, nm in tot[:a.n]) + "\n")
    elif a.cmd == "cmp":
        print(json.dumps(compare(a.ref, a.est)))


if __name__ == "__main__":
    main()
