#!/usr/bin/env python3
"""rows_s81_col_bftgeneric.py PLAN_IN PLAN_OUT [--types REGEX] [--select pin|reach] [--no-m6] [--no-clock-pin] [--clock-pin-only]
(BFT-GENERIC 2026-12-05, opt-in plan rows; default plans are untouched)

Turns on, for every matched column type that binds the BFTILE hard cores, the three generic forms of the instance fixes that signed the
S81 BFTILE (merged DRC PASS, CODEX2-BFT build5):
  core_cut_keepout   real V4/V5/V6 cuts of every hard-core GDS as cut OBS of the staged abstract        (core_cut_keepout.py)
  core_m6_clear      POST_PDN: parent M6 PG stripes end >= 48 nm from real core M6 metal (col3_c)        (core_m6_clear.py)
  clock_pin_reconcile cfg7_seq_bfp: drop the extra advertised clk[0] port the signed child lacks         (clock_pin_access.py)
--clock-pin-only (S81-COL-LANE 12-13): set ONLY clock_pin_reconcile, on types that bind a PINS master; core_cut_keepout and core_m6_clear are left
alone, so plans that do not want the cut keepout / M6 clear keep their plan hash and need no re-bind.
A type is matched when it has a hard_core of one of the masters; each key is only set where its master is present (m6: col3_c;
clock pin: cfg7_seq_bfp).  Report: per key, types and cores."""
import argparse
import json
import re
import sys

CUT_MASTERS = {"ot_v41_bf_col3_c", "ot_s81_cfg7_seq_bfp", "ot_s81_sstn_base566", "ot_s81_sstn_payload536", "ot_v41_bf16_half",
               "dsfd_bf_front_roots"}
M6_MASTERS = {"ot_v41_bf_col3_c"}
PINS = {"ot_s81_cfg7_seq_bfp": "physical/die_plan/s81/clock_pin_access/ot_s81_cfg7_seq_bfp.pins.json"}


def apply(plan, types_re=r"^col_", select="pin", m6=True, clock_pin=True, clock_pin_only=False):
    """edit the plan in place; -> report"""
    rx = re.compile(types_re)
    rep = dict(types_matched=0, core_cut_keepout=0, core_m6_clear=0, clock_pin_reconcile=0, select=select)
    for tn, t in (plan.get("partition_types") or {}).items():
        if not rx.search(tn):
            continue
        mods = {c.get("module") for c in t.get("hard_cores") or []}
        if clock_pin_only:
            if not mods & set(PINS):
                continue
            rep["types_matched"] += 1
            t["clock_pin_reconcile"] = {m: PINS[m] for m in sorted(mods & set(PINS))}
            rep["clock_pin_reconcile"] += 1
            continue
        if not mods & CUT_MASTERS:
            continue
        rep["types_matched"] += 1
        t["core_cut_keepout"] = True if select == "pin" else select
        rep["core_cut_keepout"] += 1
        if m6 and mods & M6_MASTERS:
            t["core_m6_clear"] = True
            rep["core_m6_clear"] += 1
        if clock_pin and mods & set(PINS):
            t["clock_pin_reconcile"] = {m: PINS[m] for m in sorted(mods & set(PINS))}
            rep["clock_pin_reconcile"] += 1
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--types", default=r"^col_")
    ap.add_argument("--select", choices=("pin", "reach"), default="pin")
    ap.add_argument("--no-m6", action="store_true")
    ap.add_argument("--no-clock-pin", action="store_true")
    ap.add_argument("--clock-pin-only", action="store_true")
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    rep = apply(plan, a.types, a.select, not a.no_m6, not a.no_clock_pin, a.clock_pin_only)
    if not rep["types_matched"]:
        sys.exit("no type with a BFTILE hard core matched")
    with open(a.out, "x") as f:
        json.dump(plan, f, separators=(",", ":"))
        f.write("\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
