#!/usr/bin/env python3
"""trunk_nodes_from_tree.py : opentallas.qc_trunk_nodes.v1 of a die clock built from tools/die_plan/clock_tree (tree.json + ctree.v), for reach_relay_plan --trunks.

    trunk_nodes_from_tree.py --tree kit/clock/tree.json --ctree kit/clock/ctree.v --plan PLAN_OR_SOLVE_PLAN.json --out trunk_nodes.json [--region die]

reach_relay_plan seats START relays on the BUILT legs of the source stage's clock region (QC-REGION-1 wrote that file for QC; no producer existed for the
S81 H-tree).  This is that producer for a die clock that is ONE tree (S81): one region for every leg and every stage.
  Extra argument --leg-spans kit/clock/leg_spans.json: the kit's list of detoured legs (tree node id -> detour um).  Every cell whose leg id (the
  digits after b/r/p in its name, as die_trial counts spans) is detoured gives its legs detour_um, so reach_relay_plan skips them.  A tree.json that
  records detoured legs (meta.site_legal.detoured_legs > 0) WITHOUT --leg-spans is refused (it would have carried no mark), and so is a leg_spans
  entry that matches no leg or a count that differs from meta.
  leaf_cells / leaf_rules  the existing leaf clock cells (a tap's 'driver'): cell, xy, net, sinks (taps on it), bbox of its taps + cell, region.  Rules =
  today's maximum sinks over the leaves, the kit's leaf span (meta.leaf_um) and tap load (meta.tap_load_ff), max_load_ff = max sinks x tap load.  The caller
  may only lower them (reach_relay_plan --leaf-max-sinks / --leaf-max-load-ff).
  The file carries plan_sha256 (the sha256 of the --plan FILE bytes), tree_sha256, ctree_sha256 and leg_spans_sha256: reach_relay_plan --trunks refuses a file whose
  plan_sha256 is empty or differs from the plan it is run on (a stale or unbound trunk file).
  legs    consecutive cells (buffer / repeater) along every tap's path in tree.json; xy = tree.json 'sites' (cell position); net = the net the upstream cell drives
          (ctree.v: CELL name (.A(x), .Y(y)) -> y).  A leg is kept whole: reach_relay_plan itself skips legs that are not straight.  detour_um comes from --leg-spans
          (see below); 'detoured_legs_total' carries meta.site_legal.detoured_legs.
  stages  every provider node (START stage / relay) of the plan: its clock_node (a tap port of the die clock, ctree.v 'assign <tap> = <net>') with the tap xy
          and net.  A node whose tap is not in ctree.v is an error (never a silent skip: reach_relay_plan.rewrite_provider needs every node).
Refuses: no legs, a path cell without a site or a net, a provider node without its tap.
"""
import argparse
import hashlib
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


def leg_id(cell):
    """tree node id of the leg a cell belongs to (die_trial: int(inst[1:].split('_')[0])), None when the name has none"""
    try:
        return int(cell[1:].split("_")[0])
    except ValueError:
        return None


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build(tree, ctree_text, plan, region="die", leg_spans=None, shas=None):
    out_net, tap_net = ctree_nets(ctree_text)
    sites = tree["sites"]
    meta = tree.get("meta") or {}
    n_det = (meta.get("site_legal") or {}).get("detoured_legs") or 0
    det = {int(k): float(v) for k, v in ((leg_spans or {}).get("detoured_legs") or {}).items()}
    if n_det and leg_spans is None:
        raise TrunkError(f"tree.json records {n_det} detoured legs but no --leg-spans file was given: they would carry no detour mark")
    if leg_spans is not None and len(det) != n_det:
        raise TrunkError(f"leg_spans lists {len(det)} detoured legs, tree.json meta says {n_det}")
    seen, marked = set(), set()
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
            lg = dict(a=a, a_xy_um=list(sites[a]), b=b, b_xy_um=list(sites[b]), net=out_net[a], region=region, region_kind="die")
            if leg_id(b) in det:
                lg["detour_um"] = det[leg_id(b)]
                marked.add(leg_id(b))
            legs.append(lg)
    if not legs:
        raise TrunkError("no legs")
    if set(det) - marked:
        raise TrunkError(f"leg_spans detoured legs {sorted(set(det) - marked)[:5]} match no leg of the tap paths")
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
    by_drv = {}
    for t in tree["taps"]:
        if not t.get("driver"):
            raise TrunkError(f"tap {t.get('port')}: tree.json names no driver cell")
        by_drv.setdefault(t["driver"], []).append(t["xy"])
    leaf_cells = []
    for cell, pts in sorted(by_drv.items()):
        if cell not in sites or cell not in out_net:
            raise TrunkError(f"leaf cell {cell}: no site or no output net")
        xs, ys = [p[0] for p in pts] + [sites[cell][0]], [p[1] for p in pts] + [sites[cell][1]]
        leaf_cells.append(dict(cell=cell, xy_um=list(sites[cell]), net=out_net[cell], sinks=len(pts), region=region,
                               bbox_um=[min(xs), min(ys), max(xs), max(ys)]))
    for k in ("leaf_um", "tap_load_ff"):
        if not isinstance(meta.get(k), (int, float)):
            raise TrunkError(f"tree.json meta has no {k}: the leaf rules cannot be stated")
    mx = max(c["sinks"] for c in leaf_cells)
    shas = shas or {}
    return dict(schema=SCHEMA, clock_build="trunk_nodes_from_tree", plan_sha256=shas.get("plan", ""), tree_sha256=shas.get("tree", ""),
                ctree_sha256=shas.get("ctree", ""), leg_spans_sha256=shas.get("leg_spans", ""), legs=legs, stages=stages,
                detoured_legs_total=n_det, leaf_cells=leaf_cells,
                leaf_rules=dict(max_sinks=mx, span_um=meta["leaf_um"], tap_load_ff=meta["tap_load_ff"], max_load_ff=mx * meta["tap_load_ff"]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tree", required=True)
    ap.add_argument("--ctree", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--region", default="die")
    ap.add_argument("--leg-spans", help="kit/clock/leg_spans.json (detoured legs); required when tree.json records detoured legs")
    a = ap.parse_args(argv)
    try:
        doc = build(json.loads(Path(a.tree).read_text()), Path(a.ctree).read_text(), json.loads(Path(a.plan).read_text()), a.region,
                    json.loads(Path(a.leg_spans).read_text()) if a.leg_spans else None,
                    shas=dict(plan=sha256_file(a.plan), tree=sha256_file(a.tree), ctree=sha256_file(a.ctree),
                              leg_spans=sha256_file(a.leg_spans) if a.leg_spans else ""))
    except TrunkError as e:
        print(f"trunk_nodes_from_tree: REFUSED: {e}", file=sys.stderr)
        return 2
    Path(a.out).write_text(json.dumps(doc))
    print(f"TRUNK_NODES legs {len(doc['legs'])} stages {len(doc['stages'])} detoured_legs_total {doc['detoured_legs_total']} "
          f"marked {sum(1 for lg in doc['legs'] if lg.get('detour_um'))} leaf_cells {len(doc['leaf_cells'])} max_sinks {doc['leaf_rules']['max_sinks']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
