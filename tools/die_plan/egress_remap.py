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


def reroot_candidates(contract, reach_um=300.0):
    """S81-EGRESS-BIND 12-11 (report only, never edits): relays of the contract's collector tree at the SAME depth as the current
    collector_root_node on which landing_collector.collector_egress passes R4 for the station list as it stands.  A root that is not
    within reach of the first egress station (nd3 plan, t36: rst_n_t63 348 um from s0) cannot be fixed by renaming station nodes
    (remap_type); the choices are another same-depth root (this list, sources must still be in reach: caller checks), a station
    moved, or one more station (+1 collector cycle).  -> [(worst_leg_um, relay q)] ascending; [] when no egress list or no tree"""
    import landing_collector as LC
    tree = contract.get("collector_tree") or {}
    rel = {r["q"]: r for r in tree.get("relays") or [] if isinstance(r, dict) and r.get("q")}
    cur = contract.get("collector_root_node")
    if not contract.get("collector_egress_um") or cur not in rel or rel[cur].get("depth") is None:
        return []
    out = []
    for q, r in rel.items():
        if q == cur or r.get("depth") != rel[cur]["depth"]:
            continue
        try:
            res = LC.collector_egress(tree, contract, q, reach_um)
        except ValueError:
            continue
        out.append((round(max(res["legs_um"].values()), 3), q))
    return sorted(out)


def root_source_reach(contract, root):
    """S81-EGRESS-BIND 12-11 (report only): what re-rooting the collector reduction at `root` does to the sources.  landing_collector.build_local
    walks every source node (collector_local_sources + collector_children, key node / rst_n_t<tap>) up the reset-tree parents toward the root;
    the walked edges are the reverse-collector hops (Manhattan), the longest walked edge is checked against reach (build_local default 405) and
    against 300.  -> dict(root, max_edge_um, depth, n_active, over300, over405, source_hop_um) or None (no tree / unknown root / unknown node)
    where depth = levels from the root to the deepest active node (collector cycles of the reduction)"""
    tree = contract.get("collector_tree") or {}
    rel = {r["q"]: r for r in tree.get("relays") or [] if isinstance(r, dict) and r.get("q")}
    xy = {"rst_root_n": tree.get("root"), **{q: r["xy"] for q, r in rel.items()}}
    if root not in xy or not tree.get("root"):
        return None
    adj = {}
    for q, r in rel.items():
        adj.setdefault(q, []).append(r["d"]); adj.setdefault(r["d"], []).append(q)
    parent, todo = {root: None}, [root]
    while todo:
        n = todo.pop()
        for o in adj.get(n, []):
            if o not in parent:
                parent[o] = n; todo.append(o)
    srcs = list(contract.get("collector_local_sources") or []) + list(contract.get("collector_children") or [])
    active, edges, hop = set(), {}, 0.0
    for s in srcs:
        n = s.get("node") or f"rst_n_t{s.get('tap', 0)}"
        if n not in xy or n not in parent:
            return None
        pts = s.get("status_pins_xy_um") or [s.get("xy_um", xy[n])]
        hop = max(hop, max(man(p, xy[n]) for p in pts))
        while True:
            active.add(n)
            if n == root:
                break
            edges[(n, parent[n])] = man(xy[n], xy[parent[n]]); n = parent[n]
    depth = {root: 0}; kids = {}
    for n in active - {root}:
        kids.setdefault(parent[n], []).append(n)
    todo = [root]
    while todo:
        n = todo.pop()
        for c in kids.get(n, []):
            depth[c] = depth[n] + 1; todo.append(c)
    me = max(edges.values(), default=0.0)
    return dict(root=root, max_edge_um=round(me, 3), depth=max(depth.values(), default=0), n_active=len(active),
                over300=sorted(k for k, v in edges.items() if v > 300.0 + 1e-6)[:5], over405=sorted(k for k, v in edges.items() if v > 405.0 + 1e-6)[:5],
                source_hop_um=round(hop, 3))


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
