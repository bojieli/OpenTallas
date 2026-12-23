#!/usr/bin/env python3
"""stack13_mode_check: does the plan's die power mode agree with how each unit was built? (DIE-S81 12-23, COORD stack13 question)

A kit patched by stack13.py has the die M8/M9 reservation removed (strip_die_reservation); the stack13 die (die_layers M12/M13,
die_pg_stack13.py) draws no M8/M9 straps, only pad stacks.  A plan WITHOUT layer_budget.die_layers M12/M13 (the schema default is
M8/M9) still draws die.grid straps on M8/M9.  Such a plan over a unit that carries signal metal on M8/M9 and kept no reservation
is a collision the other checks never see.

  stack13_mode_check.py PLAN.json TYPES.tsv     TYPES.tsv: type <TAB> reserved(0/1) <TAB> signal_m89(0/1)
     reserved   = the unit's kit still reserves the die M8/M9 straps (no stack13_kit.json die_reservation_removed)
     signal_m89 = the counted database carries SIGNAL metal on M8 or M9
exit 1 on any FAIL.  Pure function `check()` is the tested contract."""
import json
import sys

STACK13_LAYERS = ("M12", "M13")
LOWER = ("M8", "M9")


def plan_mode(plan):
    """-> (stack13_die, plan_draws_m89): from raw plan json (layer_budget.die_layers, default [M8, M9]: the die then draws plan die.pg.grid straps on M8/M9)"""
    die_layers = (plan.get("layer_budget") or {}).get("die_layers") or ["M8", "M9"]
    stack13 = any(L in STACK13_LAYERS for L in die_layers)
    draws = not stack13 and any(L in LOWER for L in die_layers)
    return stack13, draws


def check(plan, types):
    """types: {name: {"reserved": bool, "signal_m89": bool}} -> (fails, warns): lists of (type, text)"""
    stack13, draws = plan_mode(plan)
    fails, warns = [], []
    for t, r in sorted(types.items()):
        if draws and r["signal_m89"] and not r["reserved"]:
            fails.append((t, "plan draws die M8/M9 straps (no stack13 layer_budget) over a unit with signal metal on M8/M9 and no reservation"))
        if stack13 and r["reserved"]:
            warns.append((t, "stack13 die draws no M8/M9 straps but the unit still reserves them (area given away)"))
    return fails, warns


def main(argv):
    plan = json.load(open(argv[1]))
    types = {}
    for line in open(argv[2]):
        if line.strip() and not line.startswith("#"):
            t, res, sig = line.rstrip("\n").split("\t")[:3]
            types[t] = {"reserved": res == "1", "signal_m89": sig == "1"}
    fails, warns = check(plan, types)
    for t, m in fails:
        print(f"FAIL {t}: {m}")
    for t, m in warns:
        print(f"WARN {t}: {m}")
    print(f"stack13_mode_check: {len(types)} types, {len(fails)} FAIL, {len(warns)} WARN, plan stack13_die={plan_mode(plan)[0]}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
