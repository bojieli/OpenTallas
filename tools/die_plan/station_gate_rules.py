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
A plan file listed by sha256 in station_gate_released.txt (rows released before the gate existed) is WARN only: the gate stops
new plan rows, never queued or running work of a released row.
A type listed in station_gate_routed.txt (next to this file; routed with 0 violations) passes with verdict WARN."""
import hashlib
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


def routed_types(path=None):
    p = Path(path or Path(__file__).resolve().parent / "station_gate_routed.txt")
    return {l.split()[0] for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")} if p.is_file() else set()


WARN_DIES = {"qwen_kvsys"}      # COORD 27 Dec: KV rows report only until the KV-wide station replan lands


def released(plan_path, listing=None, die=None):
    """True (= report only) for a die of WARN_DIES, or when the plan file is a released row (station_gate_released.txt)"""
    if die in WARN_DIES:
        return True
    f = Path(listing or Path(__file__).resolve().parent / "station_gate_released.txt")
    if not (plan_path and Path(plan_path).is_file() and f.is_file()):
        return False
    have = hashlib.sha256(Path(plan_path).read_bytes()).hexdigest()
    return any(len(w) >= 12 and have.startswith(w) for w in (l.split()[0] for l in f.read_text().splitlines() if l.strip() and l[0] != "#"))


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


def decide(rows, dem, ff, occ, type_name=""):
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
    verdict = "PASS" if not fails else ("WARN" if type_name in routed_types() else "FAIL")
    return dict(type=type_name, verdict=verdict, fails=fails, occupied_bins=occ, hot_h=hh, hot_v=hv, ff_bins=nff, ff_max=max(ff.values(), default=0),
                wide_ranks=len(piles), worst_bits_per_um=round(piles[0][0], 1) if piles else 0, limits=lim)


def report(r):
    print(f"STATION_DB_GATE {r['verdict']} type={r['type'] or '?'} hot_h={r['hot_h']} hot_v={r['hot_v']} occupied={r['occupied_bins']} "
          f"ff_bins={r['ff_bins']} ff_max={r['ff_max']} wide_ranks={r['wide_ranks']} worst_bits_per_um={r['worst_bits_per_um']}")
    for f in r["fails"]:
        print(f"  {f['rule']} x{f['n']}: " + "; ".join(f["worst"][:3]))


def db_hook(tn, warn=False):
    """pre_cts.tcl: blocking placed-db station gate on 3_place.odb (station_gate_db.py); fails closed; OT_STATION_GATE=warn goes on"""
    note = "set ::env(OT_STATION_GATE) warn ;# released plan row: report only\n" if warn else ""
    return ("\n# STATION-GATE: placed-db station gate (blocking; before CTS)\n" + note +
            "if {[file exists /work/station_gate_db.py]} {\n"
            "  set ot_sg_or [expr {[info exists ::env(OPENROAD_EXE)] ? $::env(OPENROAD_EXE) : [info nameofexecutable]}]\n"
            "  set ::env(OT_SG_DB) $::env(RESULTS_DIR)/3_place.odb\n"
            "  set ::env(OT_SG_OUT) $::env(REPORTS_DIR)/station_gate\n"
            f"  set ::env(OT_SG_TYPE) {{{tn}}}\n"
            "  if {[catch {exec $ot_sg_or -no_init -python -exit /work/station_gate_db.py >@ stdout 2>@ stdout} ot_sg_err]} {\n"
            "    if {[info exists ::env(OT_STATION_GATE)] && $::env(OT_STATION_GATE) eq \"warn\"} { puts \"STATION_DB_GATE ignored (OT_STATION_GATE=warn): $ot_sg_err\" "
            "} else { error \"STATION_DB_GATE stops the chain before CTS: $ot_sg_err\" }\n"
            "  }\n"
            "} else { error \"STATION_DB_GATE: station_gate_db.py is not in the kit\" }\n")
