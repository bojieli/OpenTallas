#!/usr/bin/env python3
"""S81-SVC clock frame row (12-01): the svc_hi types that carry early hard-core taps budget their block flops at
clock.insertion_ps 450 but had no clock.insertion_target_override, so the core taps were priced against the die 250
(clk_c*: 250 - 364.38 = -114.38 ps) while the block flops launch at 450: every flop -> hcore path lost 200 ps of setup
(and hold read -497 ps).  Same rule as the col / leaf / svc_lo families and s81_taprows.py: the type's own 450 ps budget.
Pure plan edit; refuses a type that is not in that exact state.

usage: rows_svc_clockframe.py IN OUT REPORT"""
import json
import re
import sys
from pathlib import Path

BUDGET = 450
REASON = ("S81-SVC 2026-12-01: svc_hi block flops and early hcore taps share the type's 450 ps clock budget "
          "(as svc_lo / col / leaf); die common latency stays 250")


def apply(plan):
    done, skipped = [], []
    for tn, t in sorted(plan["partition_types"].items()):
        if not re.match(r"svc_hi_dsdv_svc_", tn):
            continue
        ck = t.get("clock") or {}
        core = [x for k in ("taps", "added_taps") for x in ck.get(k) or [] if x.get("kind") == "core"]
        if not core or "insertion_target_override" in ck:
            skipped.append(tn)
            continue
        if ck.get("insertion_ps") != BUDGET:
            raise SystemExit(f"{tn}: clock.insertion_ps {ck.get('insertion_ps')!r}, expected {BUDGET}")
        ck["insertion_target_override"] = {"reason": REASON}
        done.append(dict(type=tn, core_taps=len(core)))
    if not done:
        raise SystemExit("no svc_hi type with early core taps and no override: nothing to do")
    return dict(budget_ps=BUDGET, changed=done, unchanged=skipped)


if __name__ == "__main__":
    src, dst, report = sys.argv[1:4]
    plan = json.loads(Path(src).read_text())
    rep = apply(plan)
    Path(dst).write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
