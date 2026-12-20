#!/usr/bin/env python3
"""SVC-GUTTER row (S81-SVC-OWNER, COORD 12-18): budgets.gutter_block_types grows from the 12 column types to those plus the
24 svc types (svc_hi 16, svc_lo 8, see SVC_TYPES), so the die plan keeps the gutter block around their placement.  Idempotent.

  rows_svc_gutter_block_types.py PLAN_IN PLAN_OUT

The output is the bound private plan of the 12-18 gutter binds byte for byte: compact JSON (separators , and :), no trailing
newline, key order kept (decompressed sha256 d952c824890ce3a40cfec54ab0d825d377cfe24686847adbdb158334519d81da when PLAN_IN is
plan_s81_formG2g_nonsvc_1203 33aebeb712b4).  Only budgets.gutter_block_types changes: the list becomes sorted(old + SVC_TYPES).
Refuses (exit 1, nothing written) a plan whose budgets.gutter_block_types is neither the known 12 column types nor already the
full 36, or a plan that lacks one of the svc partition types."""
import argparse
import copy
import json
import sys

COL_TYPES = ["col_h10_r0_p1", "col_h10_r0_p4", "col_h10_r1", "col_h10_r2", "col_h9_r0_p1", "col_h9_r0_p2", "col_h9_r0_p3",
             "col_h9_r0_p4", "col_h9_r0_p5", "col_h9_r0_p6", "col_h9_r1", "col_h9_r2"]
SVC_TYPES = [
    "svc_hi_dsdv_svc_pvso_entry__t1", "svc_hi_dsdv_svc_pvso_entry__t1_rs", "svc_hi_dsdv_svc_pvso_entry__t2",
    "svc_hi_dsdv_svc_pvso_entry__t2_rs", "svc_hi_dsdv_svc_rs__t1", "svc_hi_dsdv_svc_rs__t1_rs", "svc_hi_dsdv_svc_rs__t2",
    "svc_hi_dsdv_svc_rs__t2_att", "svc_hi_dsdv_svc_rs__t3", "svc_hi_dsdv_svc_rs__t3_rs", "svc_hi_dsdv_svc_rs__t4",
    "svc_hi_dsdv_svc_rs__t4_att", "svc_hi_dsdv_svc_rs__t5", "svc_hi_dsdv_svc_rs__t5_att", "svc_hi_dsdv_svc_rs__t6",
    "svc_hi_dsdv_svc_rs__t6_rs", "svc_lo_dsdv_svc_rs__t1", "svc_lo_dsdv_svc_rs__t2", "svc_lo_dsdv_svc_rs__t3",
    "svc_lo_dsdv_svc_rs__t4", "svc_lo_dsdv_svc_rs__t5", "svc_lo_dsdv_svc_rs__t6", "svc_lo_dsdv_svc_rs__t7",
    "svc_lo_dsdv_svc_rs_w__t1",
]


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
    """-> (new plan, changed).  ValueError on an unknown list or a missing svc type."""
    out = copy.deepcopy(plan)
    try:
        cur = out["budgets"]["gutter_block_types"]
        types = out["partition_types"]
    except (KeyError, TypeError):
        raise ValueError("plan has no budgets.gutter_block_types / partition_types")
    missing = [t for t in SVC_TYPES if t not in types]
    if missing:
        raise ValueError(f"plan has no partition_types for {missing}")
    full = sorted(COL_TYPES + SVC_TYPES)
    if cur == full:
        return out, False
    if cur != COL_TYPES:
        raise ValueError(f"budgets.gutter_block_types is {cur}, expected the 12 column types {COL_TYPES}")
    out["budgets"]["gutter_block_types"] = full
    return out, True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    a = ap.parse_args(argv)
    try:
        with open(a.plan_in) as f:
            plan, chg = edit_plan(json.load(f))
    except ValueError as e:
        print(f"SVC-GUTTER REFUSED: {e}", file=sys.stderr)
        return 1
    with open(a.plan_out, "w") as f:
        json.dump(plan, f, separators=(",", ":"))
    print(f"SVC-GUTTER plan {'changed' if chg else 'already carries the row'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
