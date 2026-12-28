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

_INST = re.compile(r"\s*(?:\\\S+|[A-Za-z_][\w$]*)\s+(\\\S+|[A-Za-z_]\S*)\s*\(")


def instances(lines):
    """instance names of a gate or hierarchical netlist (`CELL name (`), escape backslash removed"""
    return {m.group(1).lstrip("\\") for m in map(_INST.match, lines) if m}


def counts(regions, names):
    """-> [(region name, matched instances)] in plan order"""
    return [(r["name"], sum(1 for x in names if rx.search(x))) for r in regions for rx in [re.compile(r["inst_re"])]]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("--type", required=True)
    ap.add_argument("--netlist", required=True, action="append")
    a = ap.parse_args(argv)
    with open(a.plan) as f:
        t = json.load(f)["partition_types"].get(a.type)
    regions = (t or {}).get("place_regions") or []
    names = set()
    for p in a.netlist:
        with open(p) as f:
            names |= instances(f)
    if not regions or not names:
        print(f"ERROR {a.type}: {len(regions)} region(s), {len(names)} instance(s)")
        return 2
    res = counts(regions, names)
    empty = [n for n, c in res if not c]
    for n in empty:
        print(f"NOMATCH {n}")
    print(f"{a.type}: regions {len(res)} nomatch {len(empty)} instances {len(names)}")
    return 4 if empty else 0


if __name__ == "__main__":
    sys.exit(main())
