#!/usr/bin/env python3
"""grt_cal.py -- GRT-estimate vs EXTRACTED timing calibration (lane GRT-CAL 12-06, class GRT-OPTIMISTIC-VS-EXTRACTED).

Measured basis: on long M4/M5 buses the post-GRT STA (estimate_parasitics -global_routing on the kit layer table) is optimistic against detail route +
OpenRCX (KV-EA d10C: 2 endpoints < -42 at GRT, 890 extracted).  grt_cal_probe.tcl times ONE 5_1_grt.odb twice (G = GRT estimate, X = read_spef of
6_final.spef) and dumps tt_path_dump E/N/S rows; this tool fits a per-wire-C-bucket derate table on them and applies it to a G dump.

  grt_cal.py fit   --pair G.tsv X.tsv [--pair ...] --out TABLE.json [--name NAME]
  grt_cal.py apply --table TABLE.json --g G.tsv [--out CAL.tsv] [--gate -42]   calibrated slack per endpoint + GRT-CAL line
  grt_cal.py eval  --table TABLE.json --pair G.tsv X.tsv [--pair ...]           residual vs extracted (measured)
  grt_cal.py tag   --kind grt|cal|extracted [--table T.json]                    the report tag text
Model (GRT-visible features only): for every stage of a dumped worst path with GRT wire cap w (fF) in bucket b,
   slack_cal = slack_G - sum_s ( a_b * wire_delay_s + c_b * driver_cell_delay_s ),   a_b, c_b >= 0 fitted by NNLS on (slack_G - slack_X).
It is a per-die-class table (RC differs by bus density: see rc_wire_cal-style die entries); it is ADVISORY, never a sign-off number.
"""
import argparse, json, math, statistics, sys
from pathlib import Path

SCHEMA = "opentallas.grt_cal.v1"
EDGES = [5.0, 10.0, 20.0]          # wire-C bucket edges, fF (4 buckets)
GATE_PS = -42.0
TAG_GRT = "GRT-ESTIMATE (optimistic, NOT extracted)"
TAG_CAL = "GRT-CALIBRATED (estimate x grt_cal table, NOT extracted)"
TAG_X = "EXTRACTED (detail route + OpenRCX)"


def tag(kind, table=None):
    if kind == "grt":
        return TAG_GRT
    if kind == "cal":
        return TAG_CAL + (f" table={table.get('name')} v{table.get('version')}" if table else "")
    return TAG_X


def bucket(w, edges=EDGES):
    return sum(w >= e for e in edges)


def load(path):
    E, S = {}, {}
    for ln in Path(path).read_text().splitlines():
        f = ln.split("\t")
        if f[0] == "E" and len(f) >= 12:
            E[f[1]] = float(f[2])
        elif f[0] == "S" and len(f) >= 9:
            S.setdefault(f[1], []).append((float(f[4]), float(f[7]), float(f[8])))
    return E, S


def design_row(S, e, edges):
    nb = len(edges) + 1
    v = [0.0] * (2 * nb)
    for w, wd, cd in S.get(e, ()):
        b = bucket(w, edges)
        v[b] += wd
        v[nb + b] += cd
    return v


def nnls(A, y, iters=400):
    """projected coordinate descent on the normal equations (no numpy/scipy on the hosts)"""
    n = len(A[0])
    M = [[0.0] * n for _ in range(n)]
    r = [0.0] * n
    for row, t in zip(A, y):
        for i in range(n):
            if row[i]:
                r[i] += row[i] * t
                for j in range(n):
                    M[i][j] += row[i] * row[j]
    x = [0.0] * n
    for _ in range(iters):
        for i in range(n):
            if M[i][i] <= 0:
                continue
            s = r[i] - sum(M[i][j] * x[j] for j in range(n) if j != i)
            x[i] = max(0.0, s / M[i][i])
    return x


def fit(pairs, name="", edges=EDGES):
    A, y = [], []
    for g, x in pairs:
        (GE, GS), (XE, _) = load(g), load(x)
        for e, gs in GE.items():
            if e in XE and e in GS:
                A.append(design_row(GS, e, edges))
                y.append(gs - XE[e])            # delay added by extraction (ps)
    if not A:
        raise SystemExit("grt_cal fit: no common endpoints")
    c = nnls(A, y)
    nb = len(edges) + 1
    return {"schema": SCHEMA, "name": name, "version": 1, "edges_ff": edges, "wire_k": [round(v, 4) for v in c[:nb]],
            "cell_k": [round(v, 4) for v in c[nb:]], "n_endpoints": len(A), "train": [str(p[0]) for p in pairs],
            "note": "slack_cal = slack_G - sum_s(wire_k[b]*wire_delay + cell_k[b]*driver_cell_delay); b = bucket of the stage GRT wire cap (fF)"}


def calibrate(table, GE, GS):
    edges, nb = table["edges_ff"], len(table["edges_ff"]) + 1
    k = table["wire_k"] + table["cell_k"]
    return {e: s - sum(a * b for a, b in zip(design_row(GS, e, edges), k)) for e, s in GE.items()}


def evaluate(table, pairs, gate=GATE_PS):
    out = []
    for g, x in pairs:
        (GE, GS), (XE, _) = load(g), load(x)
        P = calibrate(table, GE, GS)
        com = [e for e in GE if e in XE]
        err = [P[e] - XE[e] for e in com]
        neg = [P[e] - XE[e] for e in com if XE[e] < 0]
        pct = lambda v, q: sorted(v)[int((len(v) - 1) * q)] if v else None
        out.append({"pair": str(g), "n": len(com), "wns_grt": min(GE[e] for e in com), "wns_cal": min(P[e] for e in com),
                    "wns_extracted": min(XE[e] for e in com),
                    "below_gate_grt": sum(GE[e] < gate for e in com), "below_gate_cal": sum(P[e] < gate for e in com),
                    "below_gate_extracted": sum(XE[e] < gate for e in com),
                    "raw_gap_median": round(statistics.median(XE[e] - GE[e] for e in com), 1),
                    "resid_median": round(statistics.median(err), 1), "resid_p10": round(pct(err, .1), 1), "resid_p90": round(pct(err, .9), 1),
                    "resid_rms": round(math.sqrt(sum(v * v for v in err) / len(err)), 1),
                    "resid_rms_failing": round(math.sqrt(sum(v * v for v in neg) / len(neg)), 1) if neg else None})
    return out


def apply(table, gpath, gate=GATE_PS):
    GE, GS = load(gpath)
    P = calibrate(table, GE, GS)
    return P, {"tag": tag("cal", table), "wns_grt": min(GE.values()), "wns_cal": min(P.values()),
               "below_gate_grt": sum(v < gate for v in GE.values()), "below_gate_cal": sum(v < gate for v in P.values())}


TABLE_MAP = (("hgcol_ea", "kv_hgcol_ea.json"), ("hgcol_ec", "kv_hgcol_ec.json"), ("kv3_sys_c", "kv_sysc.json"))


def pick_table(design, tdir):
    """table file for a design name (substring match), or None: no table = the estimate stays uncalibrated"""
    for key, fn in TABLE_MAP:
        if key in str(design) and (Path(tdir) / fn).is_file():
            return Path(tdir) / fn
    return None


def warn_line(design, gpath, tdir, gate=GATE_PS):
    """ONE advisory line for the post-GRT triage log; never a pass/fail (WARNING-level 'calibrated estimate')"""
    GE, _ = load(gpath)
    if not GE:
        return f"OT_GRT_CAL WARNING no endpoints in {gpath}: nothing calibrated; {TAG_GRT}"
    tf = pick_table(design, tdir)
    g_wns, g_n = min(GE.values()), sum(v < gate for v in GE.values())
    if tf is None:
        return (f"OT_GRT_CAL WARNING design {design}: no grt_cal table, estimate stays UNCALIBRATED ({TAG_GRT}) wns {g_wns:.1f} below{gate:g} {g_n}; "
                "measured on long M4/M5 buses the extracted result is worse (KV-EA d10C: GRT 2 endpoints below -42, extracted 890)")
    tb = json.loads(tf.read_text())
    _, s = apply(tb, gpath, gate)
    return (f"OT_GRT_CAL WARNING calibrated estimate (table {tb.get('name')}, advisory, NOT a pass/fail, NOT extracted): {TAG_GRT} wns {g_wns:.1f} below{gate:g} {g_n} "
            f"-> {TAG_CAL} wns {s['wns_cal']:.1f} below{gate:g} {s['below_gate_cal']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fit"); f.add_argument("--pair", nargs=2, action="append", required=True); f.add_argument("--out", required=True); f.add_argument("--name", default="")
    a_ = sub.add_parser("apply"); a_.add_argument("--table", required=True); a_.add_argument("--g", required=True); a_.add_argument("--out"); a_.add_argument("--gate", type=float, default=GATE_PS)
    e = sub.add_parser("eval"); e.add_argument("--table", required=True); e.add_argument("--pair", nargs=2, action="append", required=True)
    w = sub.add_parser("warn"); w.add_argument("--g", required=True); w.add_argument("--design", required=True); w.add_argument("--tables", default=str(Path(__file__).resolve().parent / "grt_cal_tables"))
    t = sub.add_parser("tag"); t.add_argument("--kind", required=True, choices=["grt", "cal", "extracted"]); t.add_argument("--table")
    a = ap.parse_args(argv)
    if a.cmd == "fit":
        t_ = fit(a.pair, a.name)
        Path(a.out).write_text(json.dumps(t_, indent=1) + "\n")
        print("GRT_CAL_FIT", a.name, "wire_k", t_["wire_k"], "cell_k", t_["cell_k"], "n", t_["n_endpoints"])
    elif a.cmd == "apply":
        tb = json.loads(Path(a.table).read_text())
        P, s = apply(tb, a.g, a.gate)
        if a.out:
            Path(a.out).write_text("".join(f"{v:.3f}\t{k}\n" for k, v in sorted(P.items(), key=lambda kv: kv[1])))
        print(f"GRT_CAL {s['tag']} wns_grt {s['wns_grt']:.1f} ({TAG_GRT}) wns_cal {s['wns_cal']:.1f} below{a.gate:g}: grt {s['below_gate_grt']} cal {s['below_gate_cal']}")
    elif a.cmd == "warn":
        print(warn_line(a.design, a.g, a.tables))
    elif a.cmd == "eval":
        tb = json.loads(Path(a.table).read_text())
        for r in evaluate(tb, a.pair):
            print("GRT_CAL_EVAL", json.dumps(r, sort_keys=True))
    else:
        print(tag(a.kind, json.loads(Path(a.table).read_text()) if a.table else None))
    return 0


if __name__ == "__main__":
    sys.exit(main())
