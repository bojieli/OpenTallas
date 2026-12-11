#!/usr/bin/env python3
"""egress_remap: collector egress nodes follow relay renumbering (STACK-TOOLS 12-11, from DIE-S81-KV egress_near.py, chain q t36/t38/t39/t40).

landing_contract.collector_egress_um entries of the form {"xy_um": [x, y], "node": <collector-tree relay q>} name the local relay that resets a
status station.  A stretch or reset_post that renumbers relays / taps leaves the saved name stale: in t36 the nodes were rst_rl_228, 277, 858, 902
where the plan of record has rst_rl_378, 348, 531, 567, and the bind failed "collector egress 1258 um exceeds R4 300um".

remap(raw, types=None, reach_um=300.0) -> (n_changed, report): for every selected type with a collector tree and a list-form collector_egress_um,
an entry whose node is NOT a relay `q` of the tree, or whose Manhattan leg node -> xy_um exceeds reach_um, takes the NEAREST relay q of the tree
(Manhattan, ties by name).  Entries already valid are never touched (byte-identical output for a plan with no stale node).  Entries with
no relay within reach are reported (unresolved) and left as they were.  The same Manhattan leg landing_collector.collector_egress measures."""
import copy
import json
import sys
from pathlib import Path


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _relays(tree):
    return {r["q"]: r["xy"] for r in (tree or {}).get("relays") or [] if isinstance(r, dict) and r.get("q") and r.get("xy")}


def remap_type(contract, reach_um=300.0):
    """-> (changed [(k, old, new, leg_um)], unresolved [(k, old, nearest, leg_um)]); contract is edited in place"""
    eg = contract.get("collector_egress_um")
    rel = _relays(contract.get("collector_tree"))
    changed, unresolved = [], []
    if not isinstance(eg, list) or not rel:
        return changed, unresolved
    for k, e in enumerate(eg):
        if not isinstance(e, dict) or not isinstance(e.get("xy_um"), list) or "node" not in e:
            continue
        old = e["node"]
        if old in rel and man(rel[old], e["xy_um"]) <= reach_um:
            continue
        near = min(rel, key=lambda q: (man(rel[q], e["xy_um"]), q))
        leg = man(rel[near], e["xy_um"])
        if leg <= reach_um and near != old:
            e["node"] = near
            changed.append((k, old, near, round(leg, 3)))
        elif leg > reach_um:
            unresolved.append((k, old, near, round(leg, 3)))
    return changed, unresolved


def remap(raw, types=None, reach_um=300.0):
    n, rep = 0, {}
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        if types is not None and tn not in types:
            continue
        c = ((t.get("clock") or {}).get("landing_contract"))
        if not isinstance(c, dict):
            continue
        ch, un = remap_type(c, reach_um)
        if ch or un:
            rep[tn] = dict(changed=ch, unresolved=un)
            n += len(ch)
    return n, rep


def main(argv):
    if len(argv) < 2:
        raise SystemExit("usage: egress_remap.py PLAN_IN PLAN_OUT [TYPE ...]   (rc 1 when an entry stays unresolved)")
    raw = json.loads(Path(argv[0]).read_text())
    n, rep = remap(raw, set(argv[2:]) or None)
    Path(argv[1]).write_text(json.dumps(raw, separators=(",", ":")))
    for tn, v in rep.items():
        for k, old, new, leg in v["changed"]:
            print("EGRESS-REMAP %s egress %d %s -> %s (%.1f um)" % (tn, k, old, new, leg))
        for k, old, near, leg in v["unresolved"]:
            print("EGRESS-UNRESOLVED %s egress %d %s: nearest %s %.1f um" % (tn, k, old, near, leg))
    print("EGRESS-REMAP changed %d" % n)
    return 1 if any(v["unresolved"] for v in rep.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
