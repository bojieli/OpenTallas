#!/usr/bin/env python3
"""row_nkif.py PLAN_IN PLAN_OUT  (QC-R3-NKIF 11-30): nk core-input rows for types NOT in PATHCENSUS row C-NK-LOCKUP-HALF-CYCLE-1.

cbf_q01, cbn_q01__cld9ff4c40: added to clock.core_input_lockup.no_latch, their old latch_except_hb4 pads zeroed (as that row does).
cbn_q01__clab6e67f2: only the 65 setup-failing bits lose the latch (latch_except_by_type), pads zeroed; removing every latch
would fail FF hold on 1,318 core pins.  0 cycles.  Either order with the PATHCENSUS row.  Needs rt with 5c5d5c154c1 (564b2da530e0 has it)."""
import json
import sys

MOD = "qfd_tile_nk_rp2_romleaf_rr"
FULL = ["cbf_q01", "cbn_q01__cld9ff4c40"]
BITS = {"cbn_q01__clab6e67f2": ["n_a[100]", "n_a[102]", "n_a[109]", "n_a[113]", "n_a[116]", "n_a[120]", "n_a[121]", "n_a[131]", "n_a[154]", "n_a[157]", "n_a[161]", "n_a[16]", "n_a[183]", "n_a[189]", "n_a[207]", "n_a[276]", "n_a[278]", "n_a[312]", "n_a[31]", "n_a[329]", "n_a[353]", "n_a[389]", "n_a[418]", "n_a[430]", "n_a[470]", "n_a[482]", "n_b[0]", "n_b[112]", "n_b[120]", "n_b[220]", "n_b[222]", "n_b[231]", "n_b[235]", "n_b[242]", "n_b[243]", "n_b[249]", "n_b[270]", "n_b[281]", "n_b[295]", "n_b[300]", "n_b[301]", "n_b[319]", "n_b[327]", "n_b[352]", "n_b[361]", "n_b[377]", "n_b[381]", "n_b[386]", "n_b[389]", "n_b[392]", "n_b[395]", "n_b[402]", "n_b[409]", "n_b[416]", "n_b[431]", "n_b[445]", "n_b[452]", "n_b[475]", "n_b[500]", "n_b[502]", "rst_n", "n_b[350]", "n_b[421]", "n_b[309]", "n_b[423]"]}


def apply(plan):
    cfg = plan["clock"]["core_input_lockup"]
    common = cfg.get("latch_except_hb4") or {}
    pads = cfg.setdefault("latch_except_hb4_by_type", {})
    typed = cfg.setdefault("latch_except_by_type", {})
    if cfg.get("no_latch") is not True:
        cfg["no_latch"] = sorted(set(cfg.get("no_latch") or []) | set(FULL))
    for t, bits in BITS.items():
        rows = typed.setdefault(t, {}).setdefault(MOD, [])
        rows.extend(b for b in bits if b not in rows)
    for t in FULL + list(BITS):
        exact = pads.get(t) or {}
        zero = {}
        for m in sorted(set(common) | set(exact)):
            have = dict(common.get(m) or {}) | dict(exact.get(m) or {})
            if have:
                zero[m] = {b: 0 for b in sorted(have)}
        if zero:
            pads[t] = zero
    return plan


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    plan = apply(json.load(open(src)))
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    cfg = plan["clock"]["core_input_lockup"]
    print("no_latch", cfg["no_latch"])
    for t in BITS:
        print(t, "latch_except bits", len(cfg["latch_except_by_type"][t][MOD]), "pads", cfg["latch_except_hb4_by_type"].get(t))
