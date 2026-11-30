#!/usr/bin/env python3
"""QC-HCDEPTH 11-29 plan delta (class C-HC-XL-CORE-PATH): per-type opt-in defines on the UNSIGNED hc xl-tile types only.

  split    OT_QC_XH_SPLIT_FAULT (xhead3 SPLIT_STICKY_FAULT = 1, 366319e2e3; 0 added cycles; sequential-induction miter +
           head lockstep): the go_bad_bits -> flt cone (slw_hc0 cl1bc59e1c routed -100.43).
  rdbank   OT_QC_HC_RDBANK (ot_qfd_xs_leaf HC_RDBANK; 0 added cycles): the leaf's read register moves from the pins into
           the 128:1 tree.  slw_hc1 only (post-place stop -326 / -139 on g_flat -> q).  Needs the RTL of
           rtl/qwen_sys/dvm_20261014/ot_qfd_xslice.sv with HC_RDBANK in the die tree.  Column lockstep equal under the
           static taps' contract (no x data word after its go); a trailing word is NOT covered.

  both     split then rdbank as ONE row (use it instead of the two rows when both are taken: two script rows writing the
           same verilog_defines key are refused by row_gate KEYCLASH).

Signed hc names are never touched.  Only appends the define; refuses a missing type or one that already carries it.
    qc_hc_depth_row.py PLAN.json OUT.json REPORT.json split|rdbank|both
"""
import argparse
import hashlib
import json
from pathlib import Path

ROWS = {
    "split": ("OT_QC_XH_SPLIT_FAULT", ("sle_hc2__clcc5e3e61", "slw_hc0__cl1bc59e1c", "slw_hc1__cl3449ea95",
                                       "slw_hc1__cl68f9248e__cl144ee7b3", "slw_hc2__cl6bcaba89")),
    "rdbank": ("OT_QC_HC_RDBANK", ("slw_hc1__cl3449ea95", "slw_hc1__cl68f9248e__cl144ee7b3")),
}


def parts(row):
    return [ROWS["split"], ROWS["rdbank"]] if row == "both" else [ROWS[row]]


def apply(raw, row):
    pt = raw["partition_types"]
    for define, types in parts(row):
        missing = [t for t in types if t not in pt]
        if missing:
            raise SystemExit(f"HCDEPTH {row}: plan lacks types {missing}")
        have = [t for t in types if define in (pt[t].get("verilog_defines") or [])]
        if have:
            raise SystemExit(f"HCDEPTH {row}: {define} already present on {have}")
    for define, types in parts(row):
        for t in types:
            pt[t]["verilog_defines"] = list(pt[t].get("verilog_defines") or []) + [define]
    return raw


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("report")
    p.add_argument("row", choices=sorted([*ROWS, "both"]))
    a = p.parse_args(argv)
    src = Path(a.input).read_bytes()
    out = (json.dumps(apply(json.loads(src), a.row), indent=1, ensure_ascii=False) + "\n").encode()
    Path(a.output).write_bytes(out)
    rep = {"row": f"qc-hc-depth-{a.row}", "defines": {d: list(t) for d, t in parts(a.row)}, "added_cycles": 0,
           "sha256_in": hashlib.sha256(src).hexdigest(), "sha256_out": hashlib.sha256(out).hexdigest()}
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
