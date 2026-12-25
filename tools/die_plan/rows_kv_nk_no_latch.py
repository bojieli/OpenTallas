#!/usr/bin/env python3
"""rows_kv_nk_no_latch.py PLAN_IN PLAN_OUT [REPORT|TYPE...]  (KV-LOCKUP 11-30, row C-KV-LOCKUP-HALF-CYCLE-1)

Sets plan clock.core_input_lockup.no_latch to the KV hg / hgi types whose latch-less check was read on a saved database
(lk_core.py: latch removed in memory, TT setup and FF hold on every core pin): no core pin fails FF hold and none newly fails
TT setup.  0 cycles (the latch is cycle-neutral; KV declares no pipe).  Types already listed are kept.  hgi is NOT listed (14 pins
fail FF hold, -8.6); hgi_v3, hg_v1p4, hg_v1p3__r8c662a835, hgi_v1__cl141fc26e have no database with latches at CTS.  pv types are NOT listed
(their latches are kit_dly_lockup out latches and removing them fails FF hold).  Supersedes holdan (clock.core_input_lockup.anchor_latch).
Needs bind.py / gen_phys.py (451dbd7019a) and schema (5c5d5c154c1)."""
import json
import sys

TYPES = [
    "kv3_hg",
    "kv3_hg_v1__r889141819",
    "kv3_hg_v1__r88f4bfb40",
    "kv3_hg_v1__r8dffc461a",
    "kv3_hg_v1p2",
    "kv3_hg_v1p3__r81da466fe",
    "kv3_hg_v1p3__r838481cd7",
    "kv3_hg_v1p5",
    "kv3_hg_v1p6",
    "kv3_hg_v3",
    "kv3_hgi_v1__cl42bc8b12",
    "kv3_hgi_v2__cl2862d491",
    "kv3_hgi_v2__cle0015330",
    "kv3_hgi_v4",
    "kv3_hgi_v5",
    "kv3_hgi_v6",
    "kv3_hgi_v7",
    "kv3_hgi_v8",
]


def apply(plan, types=TYPES):
    cfg = plan["clock"]["core_input_lockup"]
    old = cfg.get("no_latch")
    if old is True:
        return plan
    unknown = sorted(set(types) - set(cfg.get("types") or []))
    if unknown and not cfg.get("all"):
        raise SystemExit(f"types without core_input_lockup: {unknown}")
    cfg["no_latch"] = sorted(set(old or []) | set(types))
    return plan


def main():
    src, dst = sys.argv[1:3]
    types = [a for a in sys.argv[3:] if a.startswith("kv3_")] or TYPES
    report = [a for a in sys.argv[3:] if not a.startswith("kv3_")]
    plan = apply(json.load(open(src)), types)
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    if report:
        with open(report[0], "w") as f:
            json.dump(dict(row="C-KV-LOCKUP-HALF-CYCLE-1", no_latch=plan["clock"]["core_input_lockup"]["no_latch"]), f)
            f.write("\n")
    print("no_latch", plan["clock"]["core_input_lockup"]["no_latch"])


if __name__ == "__main__":
    main()
