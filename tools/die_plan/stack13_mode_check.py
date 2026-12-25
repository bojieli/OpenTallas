#!/usr/bin/env python3
"""stack13_mode_check: does the plan's die power mode agree with how each unit was built? (DIE-S81 12-23, COORD stack13 question)

A kit patched by stack13.py has the die M8/M9 reservation removed (strip_die_reservation); the stack13 die (die_layers M12/M13,
die_pg_stack13.py) draws no M8/M9 straps, only pad stacks.  A plan WITHOUT die.layer_budget.die_layers M12/M13 (the schema default is
M8/M9) still draws die.pg.grid straps on M8/M9.  Such a plan over a unit that carries signal metal on M8/M9 and kept no reservation
is a collision the other checks never see.

  stack13_mode_check.py PLAN.json TYPES.tsv     TYPES.tsv: type <TAB> reserved(0/1) <TAB> signal_m89(0/1)
     reserved   = the unit's kit still reserves the die M8/M9 straps (no stack13_kit.json die_reservation_removed)
     signal_m89 = the counted database carries SIGNAL metal on M8 or M9
exit 1 on any FAIL (incl. a plan whose layer_budget and pg.grid disagree), 2 on an input error.  Pure function `check()` is the tested contract."""
import json
import sys

STACK13_LAYERS = ("M12", "M13")
LOWER = ("M8", "M9")


def grid_layers(plan):
    """layers of the plan's die power grid rows: die.pg.grid and every die.pg.domains[].grid"""
    pg = (plan.get("die") or {}).get("pg") or {}
    rows = list(pg.get("grid") or [])
    for dom in pg.get("domains") or []:
        rows += list(dom.get("grid") or [])
    return {r.get("layer") for r in rows if r.get("layer")}


def plan_mode(plan):
    """-> (stack13_die, plan_draws_m89, disagreement or None).  The schema key is die.layer_budget (default die_layers [M8, M9]);
    die.pg.grid names the strap layers the plan draws.  A stack13 plan whose pg.grid still names M8/M9 (or an M8/M9 plan whose
    pg.grid names M12/M13) contradicts itself: reported, never silently resolved."""
    lb = (plan.get("die") or {}).get("layer_budget") or {}
    die_layers = lb.get("die_layers") or ["M8", "M9"]
    stack13 = any(L in STACK13_LAYERS for L in die_layers)
    draws = not stack13 and any(L in LOWER for L in die_layers)
    grid = grid_layers(plan)
    bad = None
    if stack13 and grid & set(LOWER):
        bad = f"die.layer_budget.die_layers {die_layers} is stack13 but die.pg.grid still names {sorted(grid & set(LOWER))}"
    elif not stack13 and grid & set(STACK13_LAYERS):
        bad = f"die.layer_budget.die_layers {die_layers} is not stack13 but die.pg.grid names {sorted(grid & set(STACK13_LAYERS))}"
    return stack13, draws, bad


def check(plan, types):
    """types: {name: {"reserved": bool, "signal_m89": bool}} -> (fails, warns): lists of (type, text)"""
    stack13, draws, bad = plan_mode(plan)
    fails, warns = [], []
    if bad:
        fails.append(("<plan>", bad))
    for t, r in sorted(types.items()):
        if draws and r["signal_m89"] and not r["reserved"]:
            fails.append((t, "plan draws die M8/M9 straps (die.layer_budget is not stack13) over a unit with signal metal on M8/M9 and no reservation"))
        if stack13 and r["reserved"]:
            warns.append((t, "stack13 die draws no M8/M9 straps but the unit still reserves them (area given away)"))
    return fails, warns


ERR_INPUT = 2            # unreadable plan / malformed TSV: NOT a FAIL verdict


def read_types(path):
    types = {}
    for n, line in enumerate(open(path), 1):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.rstrip("\n").split("\t")
        if len(cols) < 3 or cols[1] not in ("0", "1") or cols[2] not in ("0", "1"):
            raise ValueError(f"{path}:{n}: want type<TAB>reserved(0/1)<TAB>signal_m89(0/1), got {line.rstrip()!r}")
        types[cols[0]] = {"reserved": cols[1] == "1", "signal_m89": cols[2] == "1"}
    return types


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return ERR_INPUT
    try:
        plan = json.load(open(argv[1]))
        types = read_types(argv[2])
    except (OSError, ValueError) as e:
        print(f"stack13_mode_check: INPUT ERROR: {e}")
        return ERR_INPUT
    fails, warns = check(plan, types)
    for t, m in fails:
        print(f"FAIL {t}: {m}")
    for t, m in warns:
        print(f"WARN {t}: {m}")
    print(f"stack13_mode_check: {len(types)} types, {len(fails)} FAIL, {len(warns)} WARN, plan stack13_die={plan_mode(plan)[0]}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
