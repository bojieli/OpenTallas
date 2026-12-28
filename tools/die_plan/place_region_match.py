#!/usr/bin/env python3
"""Every place_regions entry of a plan type must match at least one instance of the type's synthesis netlist.

A region whose inst_re matches nothing stops global placement ("OT_PLACE_REGION <name> ... matches no movable standard
cell"), hours after the release.  Run this before a release that carries place_regions.

    python3 tools/die_plan/place_region_match.py PLAN.json --type T --netlist 1_2_yosys.v [--netlist ...]

Exit 0 every region matches, 4 some region matches nothing, 2 input error (no type, no region, no instance).
"""
import argparse
import json
import re
import sys

_INST = re.compile(r"\s*(\\\S+|[A-Za-z_][\w$]*)\s+(\\\S+|[A-Za-z_]\S*)\s*\(")


def instances(lines):
    """{instance name: cell or module name} of a gate or hierarchical netlist (`CELL name (`), escape backslash removed"""
    return {m.group(2).lstrip("\\"): m.group(1).lstrip("\\") for m in map(_INST.match, lines) if m}


def judge(type_row, netlists):
    """-> (regions, instances, empty region names, names of regions whose every match is a hard-core macro)"""
    regions = (type_row or {}).get("place_regions") or []
    names = {}
    for p in netlists:
        with open(p) as f:
            names.update(instances(f))
    macros = {c.get("module") for c in (type_row or {}).get("hard_cores") or []}
    empty, macro_only = [], []
    for r in regions:
        rx = re.compile(r["inst_re"])
        cells = [cell for name, cell in names.items() if rx.search(name)]
        if not cells:
            empty.append(r["name"])
        elif all(c in macros for c in cells):
            macro_only.append(r["name"])
    return len(regions), len(names), empty, macro_only


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("--type", required=True)
    ap.add_argument("--netlist", required=True, action="append")
    a = ap.parse_args(argv)
    with open(a.plan) as f:
        t = json.load(f)["partition_types"].get(a.type)
    n_regions, n_names, empty, macro_only = judge(t, a.netlist)
    if not n_regions or not n_names:
        print(f"ERROR {a.type}: {n_regions} region(s), {n_names} instance(s)")
        return 2
    for n in empty:
        print(f"NOMATCH {n}")
    for n in macro_only:
        print(f"MACROONLY {n}")
    print(f"{a.type}: regions {n_regions} nomatch {len(empty)} macro-only {len(macro_only)} instances {n_names}")
    return 4 if empty or macro_only else 0


if __name__ == "__main__":
    sys.exit(main())
