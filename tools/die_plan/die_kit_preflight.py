#!/usr/bin/env python3
"""die_kit_preflight.py PLAN [--plan-root DIR ...] -- every check that is cheap and can stop a die kit AFTER its clock tree, run BEFORE it.
All failures are reported at once, never the first only.  Exit 1 when any check fails.

DIE-QC2 12-22: two QC kits died 50 minutes into the clock tree because core_tap_pins -> lef_clock_entry.validate_access found a declared
clock_entry_access footprint that no longer equals the emitted pin box (a core tap moved to its counted view pin).  Checks:
  ENTRY            core_tap_pins of every type whose hard cores carry clock_entry_access (~10 s per type)
  LANDING_CONTRACT landing_contract.check(P) errors
  RESET_TREE       reset_tree.for_type of every type (only a type flagged hard=true may lack a generated tree: not a failure; anything else is)"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def entry_types(P):
    return [tn for tn, t in P.types.items() if any(c.get("clock_entry_access") for c in t.get("hard_cores", []))]


def run(P, core_tap_pins=None, landing_check=None, reset_for_type=None, reset=True, landing=True):
    """-> [(check, type or '-', message)] over ALL checks and ALL types (the three callables are injectable for tests)"""
    if core_tap_pins is None:
        import gen_phys
        core_tap_pins = gen_phys.core_tap_pins
    if landing_check is None and landing:
        import landing_contract
        landing_check = landing_contract.check
    if reset_for_type is None and reset:
        import reset_tree
        reset_for_type = reset_tree.for_type
    out = []
    if not reset:
        reset_for_type = None
    if not landing:
        landing_check = None
    for tn in entry_types(P):
        try:
            core_tap_pins(P, tn)
        except Exception as e:                                  # every type is tried: the point is the complete list
            out.append(("ENTRY", tn, str(e)[:300]))
    try:
        if landing_check is not None:
            out += [("LANDING_CONTRACT", "-", str(m)[:300]) for m in landing_check(P)["errors"]]
    except Exception as e:
        out.append(("LANDING_CONTRACT", "-", str(e)[:300]))
    for tn in (P.types if reset_for_type is not None else ()):
        try:
            reset_for_type(P, tn)
        except Exception as e:
            if not (P.types[tn].get("hard") and "hard partitions carry no generated reset tree" in str(e)):
                out.append(("RESET_TREE", tn, str(e)[:300]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--plan-root", action="append", default=[])
    ap.add_argument("--resolve-as", help="path whose directory resolves plan-relative files (sink_bins, pins_file) when PLAN is a copy outside plan_of_record")
    a = ap.parse_args(argv)
    import plan_inputs
    import schema
    if a.plan_root:
        plan_inputs.set_roots(a.plan_root)
    P = schema.Plan(schema.load(a.plan), Path(a.resolve_as or a.plan))
    fails = run(P)
    n_entry = len(entry_types(P))
    for f in fails:
        print("PREFLIGHT_FAIL", *f)
    print(f"PREFLIGHT entry types {n_entry}, failures {len(fails)}: " + (", ".join(sorted({f[0] for f in fails})) or "none"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
