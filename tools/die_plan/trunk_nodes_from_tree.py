#!/usr/bin/env python3
"""trunk_nodes_from_tree.py : opentallas.qc_trunk_nodes.v1 of a die clock built from tools/die_plan/clock_tree (tree.json + ctree.v), for reach_relay_plan --trunks.

    trunk_nodes_from_tree.py --tree kit/clock/tree.json --ctree kit/clock/ctree.v --plan PLAN_OR_SOLVE_PLAN.json --out trunk_nodes.json [--region die]

reach_relay_plan seats START relays on the BUILT legs of the source stage's clock region (QC-REGION-1 wrote that file for QC; no producer existed for the
S81 H-tree).  This is that producer for a die clock that is ONE tree (S81): one region for every leg and every stage.
  legs    consecutive cells (buffer / repeater) along every tap's path in tree.json; xy = tree.json 'sites' (cell position); net = the net the upstream cell drives
          (ctree.v: CELL name (.A(x), .Y(y)) -> y).  A leg is kept whole: reach_relay_plan itself skips legs that are not straight.  detour_um is 0 (the kit's
          detoured legs are not marked per leg in tree.json; meta.site_legal.detoured_legs is carried as 'detoured_legs_total' so the gap is visible).
  stages  every provider node (START stage / relay) of the plan: its clock_node (a tap port of the die clock, ctree.v 'assign <tap> = <net>') with the tap xy
          and net.  A node whose tap is not in ctree.v is an error (never a silent skip: reach_relay_plan.rewrite_provider needs every node).
Refuses: no legs, a path cell without a site or a net, a provider node without its tap.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SCHEMA = "opentallas.qc_trunk_nodes.v1"
CELL = re.compile(r"^\s*(\w+)\s+(\w+)\s*\(\s*\.A\(\s*(\w+)\s*\)\s*,\s*\.Y\(\s*(\w+)\s*\)\s*\)\s*;", re.M)
ASSIGN = re.compile(r"^\s*assign\s+(\w+)\s*=\s*(\w+)\s*;", re.M)


class TrunkError(ValueError):
    pass


def ctree_nets(text):
    """-> (out_net {cell: output net}, tap_net {tap port: net})"""
    out = {m.group(2): m.group(4) for m in CELL.finditer(text)}
    taps = {m.group(1): m.group(2) for m in ASSIGN.finditer(text)}
    return out, taps


def build(tree, ctree_text, plan, region="die"):
    out_net, tap_net = ctree_nets(ctree_text)
    sites = tree["sites"]
    seen = set()
    legs = []
    for t in tree["taps"]:
        path = t["path"]
        for a, b in zip(path, path[1:]):
            if (a, b) in seen:
                continue
            seen.add((a, b))
            if a not in sites or b not in sites:
                raise TrunkError(f"leg {a} -> {b}: no site in tree.json")
            if a not in out_net:
                raise TrunkError(f"leg {a} -> {b}: cell {a} drives no net in ctree.v")
            legs.append(dict(a=a, a_xy_um=list(sites[a]), b=b, b_xy_um=list(sites[b]), net=out_net[a], region=region, region_kind="die"))
    if not legs:
        raise TrunkError("no legs")
    pv = plan["clock"]["landing_network"]["start_tree"]["provider"]
    tap_xy = {t["port"]: t["xy"] for t in tree["taps"]}
    stages, missing = {}, []
    for n in pv["nodes"]:
        if n.get("kind") == "relay":
            continue
        tap = n["clock_node"]
        if tap not in tap_net:
            missing.append(tap)
            continue
        stages[n["id"]] = dict(clock_node=tap, clock_net=tap_net[tap], clock_node_xy_um=list(n.get("clock_node_xy_um") or tap_xy.get(tap) or (0, 0)),
                               region=region, region_kind="die", old_clock_node=tap)
    if missing:
        raise TrunkError(f"{len(missing)} provider nodes name a tap that is not in ctree.v: {sorted(set(missing))[:5]}")
    meta = tree.get("meta") or {}
    return dict(schema=SCHEMA, clock_build="trunk_nodes_from_tree", plan_sha256="", legs=legs, stages=stages,
                detoured_legs_total=(meta.get("site_legal") or {}).get("detoured_legs"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tree", required=True)
    ap.add_argument("--ctree", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--region", default="die")
    a = ap.parse_args(argv)
    try:
        doc = build(json.loads(Path(a.tree).read_text()), Path(a.ctree).read_text(), json.loads(Path(a.plan).read_text()), a.region)
    except TrunkError as e:
        print(f"trunk_nodes_from_tree: REFUSED: {e}", file=sys.stderr)
        return 2
    Path(a.out).write_text(json.dumps(doc))
    print(f"TRUNK_NODES legs {len(doc['legs'])} stages {len(doc['stages'])} detoured_legs_total {doc['detoured_legs_total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
