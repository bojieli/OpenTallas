#!/usr/bin/env python3
"""row_nk_no_latch.py PLAN_IN PLAN_OUT  (PATHCENSUS-QC-HEAD 11-29, row C-NK-LOCKUP-HALF-CYCLE-1)

Sets plan clock.core_input_lockup.no_latch to the nk cb types whose latch-less check was read before and after (lk_whatif.py,
lk_eco.py with ECO_PADS=1), and sets their latch_except_hb4 pad counts to 0 (the old hold pads of the few latch-less bits cost
setup; hold stays met without them).  0 cycles (the latch is cycle-neutral); pipe registers stay.
Needs bind.py / gen_phys.py with core_input_latch_dropped (main).  Types already listed are kept."""
import json
import sys

TYPES = [
    "cbn_q11__cl5cc92dfe",
    "cbn_q01__cldd6ea846",
    "cbx_q10__cl89936551",
    "cbf_q00__cl1b5a6458",
    "cbn_q00__cld7bf7197",
    "cbf_q11",
    "cbf_q00_s2",
    "cbn_q11__cl49ae4555",
]


def apply(plan, types=TYPES):
    cfg = plan["clock"]["core_input_lockup"]
    old = cfg.get("no_latch")
    if old is True:
        return plan
    cfg["no_latch"] = sorted(set(old or []) | set(types))
    common = cfg.get("latch_except_hb4") or {}
    by_type = cfg.setdefault("latch_except_hb4_by_type", {})
    for t in types:
        exact = by_type.get(t) or {}
        zero = {}
        for module in sorted(set(common) | set(exact)):
            bits = dict(common.get(module) or {}) | dict(exact.get(module) or {})
            if bits:
                zero[module] = {bit: 0 for bit in sorted(bits)}
        if zero:
            by_type[t] = zero
    return plan


def main():
    src, dst = sys.argv[1:3]
    types = sys.argv[3:] or TYPES
    plan = apply(json.load(open(src)), types)
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    cfg = plan["clock"]["core_input_lockup"]
    print("no_latch", cfg["no_latch"])
    print("pads", {t: cfg["latch_except_hb4_by_type"].get(t) for t in cfg["no_latch"]})


if __name__ == "__main__":
    main()
