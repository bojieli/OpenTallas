#!/usr/bin/env python3
"""QC die clock option B generator: relay inverter pairs on legal bays for the clock edges longer than the 405 um reach.

  qc_relay_gen.py --tree TREE.json --edges EDGES_RELAY.json --out TREE_RELAY.json [--report relays.tsv] [--reach 405] [--row-um 0.27] [--max-per-bay 3]

TREE.json   kit/clock/tree.json format (parent_of, sites{cell: [x, y]} lower-left die um, node_stages, taps[...driver, path, xy]).
EDGES_RELAY edges_relay.json of feas.py: {"rows": [{kind tree|tap, child, parent, a, b, relays: [[x, y] ...]}]}; a = the child's (tree) / driver's (tap) site,
            b = the parent's site (tree) / the tap pin (tap); relays[0] is nearest to a, hops go a -> relays[0] -> ... -> b.
Each relay point becomes one repeater cell rl_<child>_<k> (an inv2 pair, polarity kept) placed on the bay point; a tree leg is spliced between the child and its
parent (parent_of rewritten, stage +n for the child's whole subtree); a tap leg between the tap's driver cell and the tap pin (tap driver / path rewritten).
A bay holds 3 rows of 0.27 um (6 die cells = 3 inv2 pairs): a relay takes the first row of its bay that no existing cell and no earlier relay occupies (y + row * row_um); with no free row, a hop longer than the reach, a missing child
or a child/driver that no longer matches its row are reported as problems (exit 1), nothing is guessed.  Exit 0 = every relay chain checked, 2 = bad input."""
import argparse
import collections
import json
import sys


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def children_of(parent_of):
    kids = collections.defaultdict(list)
    for c, p in parent_of.items():
        if p:
            kids[p].append(c)
    return kids


def bump_subtree(root, n, kids, stages):
    todo = [root]
    while todo:
        c = todo.pop()
        if c in stages:
            stages[c] += n
        todo.extend(kids.get(c, ()))


def generate(tree, rows, reach=405.0, row_um=0.27, max_per_bay=3):
    """-> (tree', relay rows, problems); tree is modified in place and returned"""
    parent_of, sites, stages, taps = tree["parent_of"], tree["sites"], tree.setdefault("node_stages", {}), tree.get("taps", [])
    kids = children_of(parent_of)
    bay_w, bay_h = 3.24, row_um * max_per_bay
    rows_used = collections.defaultdict(set)          # (bay x, bay y) of a relay point -> row indexes taken
    allsites = sorted(sites.values())

    def taken(bx, by):
        got = set()
        for x, y in allsites:
            if bx - 0.01 <= x < bx + bay_w and by - 0.01 <= y < by + bay_h - 0.001:
                got.add(int(round((y - by) / row_um)))
        return got
    by_driver = collections.defaultdict(list)
    for t in taps:
        by_driver[t.get("driver")].append(t)
    out, prob = [], []
    for r in rows:
        rel = r.get("relays")
        if not rel:
            continue
        child, kind = r["child"], r["kind"]
        if child not in sites:
            prob.append(("NO-CHILD", child, "not in tree sites"))
            continue
        names = ["rl_%s_%d" % (child, k) for k in range(len(rel))]
        if names[0] in sites:
            prob.append(("ALREADY", child, "relay cells exist (generator already applied)"))
            continue
        pts = []
        for p in rel:
            key = (round(p[0], 2), round(p[1], 2))
            if key not in rows_used:
                rows_used[key] = taken(p[0], p[1])
            free = [k for k in range(max_per_bay) if k not in rows_used[key]]
            if not free:
                prob.append(("OVERFULL", child, "bay point %s has no free row of %d" % (key, max_per_bay)))
                free = [max_per_bay - 1]
            rows_used[key].add(free[0])
            pts.append([round(p[0], 3), round(p[1] + free[0] * row_um, 3)])
        chain_pts = [r["a"]] + pts + [r["b"]]                       # a -> relays -> b
        hops = [man(chain_pts[i], chain_pts[i + 1]) for i in range(len(chain_pts) - 1)]
        if max(hops) > reach + 1e-6:
            prob.append(("HOP", child, "hop %.1f um > reach %g" % (max(hops), reach)))
        for n, q in zip(names, pts):
            sites[n] = q
        if kind == "tree":
            par = r["parent"]
            if parent_of.get(child) != par:
                prob.append(("PARENT", child, "tree parent is %s, row says %s" % (parent_of.get(child), par)))
                for n in names:
                    sites.pop(n, None)
                continue
            seq = [par] + list(reversed(names)) + [child]            # parent side -> child side
            for i in range(1, len(seq)):
                parent_of[seq[i]] = seq[i - 1]
            for i, n in enumerate(reversed(names)):
                stages[n] = stages.get(par, 0) + i + 1
            bump_subtree(child, len(names), kids, stages)
        else:
            ts = [t for t in by_driver.get(child, []) if man(t.get("xy", [1e9, 1e9]), r["b"]) < 0.05]
            if len(ts) != 1:
                prob.append(("TAP", child, "%d taps of this driver at %s" % (len(ts), r["b"])))
                for n in names:
                    sites.pop(n, None)
                continue
            t = ts[0]
            seq = [child] + names                                     # driver side -> tap pin
            for i in range(1, len(seq)):
                parent_of[seq[i]] = seq[i - 1]
            t["driver"] = names[-1]
            t["path"] = list(t.get("path", [])) + names
            for i, n in enumerate(names):
                stages[n] = stages.get(child, 0) + i + 1
        for i, (n, q) in enumerate(zip(names, pts)):
            out.append(dict(cell=n, x=q[0], y=q[1], leg=child, kind=kind, k=i, hop_um=round(hops[i], 1), parent=parent_of.get(n)))
    meta = tree.setdefault("meta", {})
    meta["relay_gen"] = dict(schema="opentallas.qc_relay_gen/1", relays=len(out), legs=len({o["leg"] for o in out}), reach_um=reach, problems=len(prob))
    return tree, out, prob


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tree", required=True); ap.add_argument("--edges", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--report"); ap.add_argument("--reach", type=float, default=405.0)
    ap.add_argument("--row-um", type=float, default=0.27); ap.add_argument("--max-per-bay", type=int, default=3)
    a = ap.parse_args(argv)
    try:
        tree = json.load(open(a.tree))
        rows = json.load(open(a.edges))["rows"]
    except (OSError, ValueError, KeyError) as e:
        print("QC-RELAY-GEN ERROR %s: %s" % (type(e).__name__, e), flush=True)
        return 2
    tree, out, prob = generate(tree, rows, a.reach, a.row_um, a.max_per_bay)
    for p in prob:
        print("QC-RELAY-GEN PROBLEM %s %s: %s" % p, flush=True)
    json.dump(tree, open(a.out, "w"))
    if a.report:
        cols = ("cell", "x", "y", "leg", "kind", "k", "hop_um", "parent")
        open(a.report, "w").write("\t".join(cols) + "\n" + "".join("\t".join(str(o[c]) for c in cols) + "\n" for o in out))
    print("QC-RELAY-GEN %s relays %d legs %d problems %d (rows with relays %d of %d)" % (
        "OK" if not prob else "PROBLEMS", len(out), len({o["leg"] for o in out}), len(prob), sum(1 for r in rows if r.get("relays")), len(rows)), flush=True)
    return 0 if not prob else 1


if __name__ == "__main__":
    sys.exit(main())
