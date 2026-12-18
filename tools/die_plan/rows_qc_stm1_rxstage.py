#!/usr/bin/env python3
"""STM1-RXSTG row (SIGN-QC-HEAD-R2, COORD R82 12-18): one extra registered rx stage on the rolestrap start landing of
slw_stm_v1__cle34a73c3 (sl_W2_stm), the form slw_fw_v1 got in FWV1-RXSTG 11-25.  Idempotent; +1 flop
(u_cland_rstart_rx_p0), +1 cycle on the cland start path of that one type; nothing else changes.

  rows_qc_stm1_rxstage.py PLAN_IN PLAN_OUT [--sidecar-in SIDECAR --sidecar-out SIDECAR_OUT]

(1) plan: partition_types[slw_stm_v1__cle34a73c3].landing_relay_rx_stages = 1, .landing_relay_rx_pin_plain = true.
(2) sidecar (the as-built clock-landing table the bind reads, qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json):
    count_aligned.parts.sl_W2_stm.stages 5 -> 6, so the count-aligned table counts the new stage.
Both halves are needed, and neither file alone carries the fix:
  * the bind reads the count-aligned table from the sidecar, not from the plan: the plan keys alone are a SILENT no-op
    (the 12-18 bind on a plan-only overlay built the old 5-stage relay without a word);
  * the sidecar is a file of the die TREE: a regen or a new tree made from the plan alone (or from a tree that never had
    this row applied) drops the extra stage again.  Applying the row = plan artefact AND the tree's sidecar.
Each edit sets only the keys above (a deep copy, then those keys); the tests check that the outputs differ from the inputs in
exactly those paths.  Refuses (exit 1, nothing written) a plan or sidecar that already carries a different value for a key,
a plan without the type, or a sidecar whose sl_W2_stm row is not the known 5-stage relay."""
import argparse
import copy
import json
import sys

TYPE = "slw_stm_v1__cle34a73c3"
PLAN_KEYS = {"landing_relay_rx_stages": 1, "landing_relay_rx_pin_plain": True}
REGION = "sl_W2_stm"
SIDECAR_BASE = {"region": REGION, "role": "relay", "src": "sl_W2_fw", "stages": 5}
SIDECAR_STAGES = 6


def diff_paths(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                yield f"{path}/{k}"
            else:
                yield from diff_paths(a[k], b[k], f"{path}/{k}")
    elif a != b:
        yield path


def edit_plan(plan):
    """-> (new plan, changed).  ValueError on a conflicting value or a missing type."""
    out = copy.deepcopy(plan)
    try:
        t = out["partition_types"][TYPE]
    except (KeyError, TypeError):
        raise ValueError(f"plan has no partition_types[{TYPE}]")
    for k, v in PLAN_KEYS.items():
        if k in t and t[k] != v:
            raise ValueError(f"partition_types[{TYPE}].{k} is already {t[k]!r}, not {v!r}")
    t.update(PLAN_KEYS)
    return out, out != plan


def edit_sidecar(side):
    """-> (new sidecar, changed).  ValueError unless the sl_W2_stm row is the known 5-stage relay (or already 6)."""
    out = copy.deepcopy(side)
    try:
        r = out["count_aligned"]["parts"][REGION]
    except (KeyError, TypeError):
        raise ValueError(f"sidecar has no count_aligned.parts.{REGION}")
    if r == dict(SIDECAR_BASE, stages=SIDECAR_STAGES):
        return out, False
    if r != SIDECAR_BASE:
        raise ValueError(f"count_aligned.parts.{REGION} is {r}, expected {SIDECAR_BASE}")
    r["stages"] = SIDECAR_STAGES
    return out, True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--sidecar-in")
    ap.add_argument("--sidecar-out")
    a = ap.parse_args(argv)
    if bool(a.sidecar_in) != bool(a.sidecar_out):
        ap.error("--sidecar-in and --sidecar-out go together")
    try:
        with open(a.plan_in) as f:
            plan, pchg = edit_plan(json.load(f))
        side = schg = None
        if a.sidecar_in:
            with open(a.sidecar_in) as f:
                side, schg = edit_sidecar(json.load(f))
    except ValueError as e:
        print(f"STM1-RXSTG REFUSED: {e}", file=sys.stderr)
        return 1
    with open(a.plan_out, "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    msg = f"STM1-RXSTG plan {'changed' if pchg else 'already carries the row'}"
    if side is not None:
        with open(a.sidecar_out, "w") as f:
            json.dump(side, f, indent=1)
            f.write("\n")
        msg += f"; sidecar {'5 -> 6' if schg else 'already 6'}"
    print(msg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
