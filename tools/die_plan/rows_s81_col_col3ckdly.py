#!/usr/bin/env python3
"""rows_s81_col_col3ckdly.py PLAN_IN PLAN_OUT [--types REGEX] [--cell CELL]   (XTAP2 2026-12-05, opt-in plan row)

Adds hard_cores[].clk_pin_delay {pin clk, cell HB2xp67} to every ot_v41_bf_col3_c of the matched column types, so the
macro-to-macro seam col3_c -> ROM halves closes FF hold on the clock side (core_ck_delay.py).  Measured ONLY on the
abutted col_h9_r1 pv0bab1162 form; the gapped form needs its own post-CTS seam numbers before the event takes it."""
import argparse
import json
import re
import sys

COL3 = "ot_v41_bf_col3_c"
CELL = "HB2xp67_ASAP7_75t_R"


def apply(plan, types_re=r"^col_", cell=CELL):
    """edit the plan in place; -> report"""
    rx = re.compile(types_re)
    types, cores = 0, 0
    for tn, t in (plan.get("partition_types") or {}).items():
        if not rx.search(tn):
            continue
        hit = [c for c in t.get("hard_cores") or [] if c.get("module") == COL3]
        for c in hit:
            c["clk_pin_delay"] = {"pin": "clk", "cell": cell}
        types += bool(hit)
        cores += len(hit)
    return {"types": types, "col3_cores": cores, "cell": cell}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--types", default=r"^col_")
    ap.add_argument("--cell", default=CELL)
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    rep = apply(plan, a.types, a.cell)
    if not rep["col3_cores"]:
        sys.exit("no col3_c core matched")
    with open(a.out, "x") as f:
        json.dump(plan, f, separators=(",", ":"))
        f.write("\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
