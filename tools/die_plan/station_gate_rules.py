#!/usr/bin/env python3
"""station_gate_rules.py -- RD-GATE 12-27: sizing and pass/fail rules shared by the plan gate and the placed-db gate.

Sizing from the proven hardened strip ot_regstrip_h512_p96 (512 bits in 7.02 x 49.68 um): 0.097 um of face per bit, 7.02 um deep.
A soft station is held to PILE_BPU bits per um of extent (the rank lines that relieved pile-ups run at 3..12 bits/um).

Placed-db rules (FAIL):
  PILE   a register vector of >= PILE_BITS bits whose 5..95 % extent holds more than PILE_BPU bits per um;
  WIRE   more than WIRE_FRAC of the occupied 5.7 um bins with all-net box demand above the tracks of ALL signal layers M2..M9
         in one direction (M2/M3, M6/M7, M8/M9 derated);
  FFAREA more than FF_FRAC of the occupied bins with >= FF_BIN flops.
WIRE / FFAREA limits sit above every routed block of the calibration set (12-27), so they catch gross cases only.
Verdict: see ratchet()."""
import json
import os
from pathlib import Path

BIN = 5.7
STRIP_UM_PER_BIT = 49.68 / 512
STRIP_DEPTH_UM = 7.02
CAP_H = 0.7 / 0.036 + 1.0 / 0.048 + 0.7 / 0.064 + 0.6 / 0.080
CAP_V = CAP_H


def env(n, d):
    return float(os.environ.get(n) or d)


def strip_size(bits):
    """(across um, deep um) of the strips a station of `bits` needs"""
    return ((bits + 511) // 512 * 49.68, STRIP_DEPTH_UM) if bits > 256 else (bits * STRIP_UM_PER_BIT, STRIP_DEPTH_UM)


# --- ratchet (COORD 27 Dec) --------------------------------------------------------------------------------------------------------
# A failing type STOPS the chain only when it is worse than its released baseline (station_gate_baseline.json) or passed there and
# fails now.  Any other failure (no worse, or no baseline for the type) is WARN: listed, not stopped.
EXACT = ("point", "fit", "fitline", "pile")          # any increase is worse
TOL = 0.10                                           # dense / flops_bin / wire / ffarea: more than 10 % (and more than 2) is worse


def metrics(res):
    """station result -> the numbers the ratchet compares; all 0 = passes"""
    m = {}
    for f in res.get("fails", []):
        if f["rule"].startswith(("BANK-", "TREE-")):
            continue
        k = {"POINT": "point", "FIT": "fit", "FIT-LINE": "fitline", "DENSE": "dense", "OVERLAP": "dense", "PILE": "pile",
             "WIRE": "wire", "FFAREA": "ffarea"}[f["rule"]]
        m[k] = m.get(k, 0) + f["n"]
    if "dense" in m:
        m["flops_bin"] = res.get("max_flops_bin", 0)
    return m


def worse(cur, base):
    """-> ["name base->cur"] of the metrics that got worse; base {} = passed, so every failure is worse"""
    if not base:
        return [f"{k} 0->{v}" for k, v in sorted(cur.items())]
    out = []
    for k, v in sorted(cur.items()):
        b = base.get(k, 0)
        if v > b and (k in EXACT or (v > b * (1 + TOL) and v - b > 2)):
            out.append(f"{k} {b}->{v}")
    return out


def load_baseline(path=None):
    p = Path(path or Path(__file__).resolve().parent / "station_gate_baseline.json")
    return json.loads(p.read_text()) if p.is_file() else {}


def ratchet(res, kind, die, tn, baseline=None):
    """set res["verdict"] from res["fails"]: PASS / WARN / FAIL (= regression).  kind = "plan" | "db" """
    if not res.get("fails"):
        res["verdict"] = "PASS"
        return res
    base = (load_baseline() if baseline is None else baseline).get(kind, {}).get(f"{die}/{tn}")
    reg = [] if base is None else worse(metrics(res), base)
    res["verdict"] = "FAIL" if reg else "WARN"
    res["ratchet"] = ("no baseline for this type" if base is None else "worse than released: " + ", ".join(reg) if reg
                      else "no worse than the released baseline")
    return res


def rank_rows(ranks):
    """{vector name: [(x, y) um]} -> [(name, bits, extent um)] for vectors of >= 64 bits"""
    out = []
    for name, pts in ranks.items():
        n = len(pts)
        if n < 64:
            continue
        ext = 0.0
        for axis in (0, 1):
            s = sorted(p[axis] for p in pts)
            ext = max(ext, s[int(0.95 * (n - 1))] - s[int(0.05 * (n - 1))])
        out.append((name, n, round(ext, 2)))
    return out


def decide(rows, dem, ff, occ, type_name="", die="", baseline=None):
    """rows from rank_rows; dem {bin: (h um, v um)}; ff {bin: flops}; occ = occupied bins"""
    lim = dict(pile_bits=env("OT_SG_PILE_BITS", 256), pile_bpu=env("OT_SG_PILE_BPU", 12), wire_frac=env("OT_SG_WIRE_FRAC", 0.08),
               ff_bin=env("OT_SG_FF_BIN", 48), ff_frac=env("OT_SG_FF_FRAC", 0.015))
    occ = max(occ, 1)
    piles = sorted(((n / max(ext, 1.0), n, ext, name) for name, n, ext in rows if n >= lim["pile_bits"]), reverse=True)
    bad = [p for p in piles if p[0] > lim["pile_bpu"]]
    hh = sum(1 for h, _ in dem.values() if h >= BIN * BIN * CAP_H)
    hv = sum(1 for _, v in dem.values() if v >= BIN * BIN * CAP_V)
    nff = sum(1 for v in ff.values() if v >= lim["ff_bin"])
    fails = []
    if bad:
        fails.append(dict(rule="PILE", n=len(bad), worst=[f"{nm} {n} bits in {e:.1f} um" for _, n, e, nm in bad[:5]]))
    if max(hh, hv) > max(lim["wire_frac"] * occ, 50):
        fails.append(dict(rule="WIRE", n=max(hh, hv), worst=[f"h {hh} v {hv} of {occ} occupied bins"]))
    if nff > max(lim["ff_frac"] * occ, 50):
        fails.append(dict(rule="FFAREA", n=nff, worst=[f"{nff} of {occ} bins hold >= {lim['ff_bin']:.0f} flops"]))
    return ratchet(dict(type=type_name, die=die, fails=fails, occupied_bins=occ, hot_h=hh, hot_v=hv, ff_bins=nff, ff_max=max(ff.values(), default=0),
                wide_ranks=len(piles), worst_bits_per_um=round(piles[0][0], 1) if piles else 0, limits=lim), "db", die, type_name, baseline)


def report(r):
    if r.get("ratchet"):
        print(f"STATION_DB_GATE ratchet: {r['ratchet']}")
    print(f"STATION_DB_GATE {r['verdict']} type={r['type'] or '?'} hot_h={r['hot_h']} hot_v={r['hot_v']} occupied={r['occupied_bins']} "
          f"ff_bins={r['ff_bins']} ff_max={r['ff_max']} wide_ranks={r['wide_ranks']} worst_bits_per_um={r['worst_bits_per_um']}")
    for f in r["fails"]:
        print(f"  {f['rule']} x{f['n']}: " + "; ".join(f["worst"][:3]))


def db_hook(tn, die=""):
    """pre_cts.tcl: blocking placed-db station gate on 3_place.odb (station_gate_db.py); fails closed; OT_STATION_GATE=warn goes on"""
    return ("\n# STATION-GATE: placed-db station gate (blocking; before CTS)\n"
            "if {[file exists /work/station_gate_db.py]} {\n"
            "  set ot_sg_or [expr {[info exists ::env(OPENROAD_EXE)] ? $::env(OPENROAD_EXE) : [info nameofexecutable]}]\n"
            "  set ::env(OT_SG_DB) $::env(RESULTS_DIR)/3_place.odb\n"
            "  set ::env(OT_SG_OUT) $::env(REPORTS_DIR)/station_gate\n"
            f"  set ::env(OT_SG_TYPE) {{{tn}}}\n"
            f"  set ::env(OT_SG_DIE) {{{die}}}\n"
            "  if {[catch {exec $ot_sg_or -no_init -python -exit /work/station_gate_db.py >@ stdout 2>@ stdout} ot_sg_err]} {\n"
            "    if {[info exists ::env(OT_STATION_GATE)] && $::env(OT_STATION_GATE) eq \"warn\"} { puts \"STATION_DB_GATE ignored (OT_STATION_GATE=warn): $ot_sg_err\" "
            "} else { error \"STATION_DB_GATE stops the chain before CTS: $ot_sg_err\" }\n"
            "  }\n"
            "} else { error \"STATION_DB_GATE: station_gate_db.py is not in the kit\" }\n")
