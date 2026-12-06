#!/usr/bin/env python3
"""KV-RESET 12-06 (COORD "tapped reset release tree", die-agnostic): plan rows for reset.lane_trees.

A reset delivered on a DATA LANE (kv3_pc `i_host_hbm_rst_n_q[0]`: a register Q that the reset ports hbm_rst_n / hrst_n of many
sub-instances read) is one net that spans the type.  Measured (G3 reserve_route 4_cts, kv3_pc_v1__cl23f6a148): source at
(1046,1307), 52 repeaters, 10 AND2 reset gates over x 108..1137 / y 506..1307, south group 24-25 repeaters deep and ~1200 um
away, recovery -189.6 ps (data 919 ps, skew 335 ps).  No plan knob reaches it.

  python3 -I lane_reset_tree.py PLAN BIND_RTL TYPE OUT_PLAN REPORT.json --net i_host_hbm_rst_n_q[0] --ports hbm_rst_n,hrst_n
          --positions POS.json --src-xy X,Y [--keep INST,...] [--hop 250] [--fan 4] [--name hbrst]   (--net repeatable with --name)

POS.json = {instance: [x_um, y_um]} (type frame) for every consumer instance (centroid of the instance's reset sinks; the
placed kit's `lane_reset_pos.tcl` writes it, or any estimate).  A consumer without a position fails closed.
Builder: consumers -> leaf relays (recursive median bisection until <= LEAF_SINKS sinks and every sink within --hop of its
leaf relay), leaves -> parents (<= --fan children) -> ... -> one root; an edge longer than --hop gets pad relays along its
straight line, the SAME number at every edge of a level, so every consumer sits at the same depth D (all release on the same
edge, D cycles after the lane net, assertion too: sync relays); the root is joined to the source by pads as well.
Output: partition_types[T].reset.lane_trees rows + relay_sites {u_lrt_<name>_<id>.q: [x, y]} (kit_istations seats them FIRM).
`verify()` re-derives fan-out / depth / hop from the ROWS and SITES alone; the report carries its numbers and the planner
refuses to write a plan whose verify() fails.  Consumers not named by the ports / --keep are left on the lane net (D = 0)
and listed.  No data cycle changes; consumers release D clocks later (owner: latency free, boot holds reset >= 64 clk).
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_consumers as RC  # noqa: E402
import reset_port_relays as PR  # noqa: E402

HOP_UM = 250.0
FAN = 4
LEAF_SINKS = 8


class LaneTreeError(ValueError):
    pass


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def lerp_l(a, b, f):
    """point at fraction f along the x-then-y L path a -> b"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = abs(dx) + abs(dy)
    if L == 0:
        return (a[0], a[1])
    d = f * L
    if d <= abs(dx):
        return (a[0] + math.copysign(d, dx) if dx else a[0], a[1])
    return (b[0], a[1] + math.copysign(d - abs(dx), dy) if dy else a[1])


def centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def bisect(items, ok, key=lambda i: i[0]):
    """recursive median bisection of [(xy, payload)] until ok(group)"""
    if ok(items) or len(items) <= 1:
        return [items]
    xs = [key(i)[0] for i in items]
    ys = [key(i)[1] for i in items]
    ax = 0 if (max(xs) - min(xs)) >= (max(ys) - min(ys)) else 1
    s = sorted(items, key=lambda i: (key(i)[ax], key(i)[1 - ax]))
    m = len(s) // 2
    return bisect(s[:m], ok, key) + bisect(s[m:], ok, key)


def build(name, src_xy, consumers, hop=HOP_UM, fan=FAN, leaf_sinks=LEAF_SINKS):
    """consumers [(inst, port, (x, y))] -> (row nodes, {id: (x, y)}, report); every sink at the same depth"""
    if not consumers:
        raise LaneTreeError(f"{name}: no consumer to move")
    nodes, site = [], {}
    cnt = [0]

    def new_id(tag):
        cnt[0] += 1
        return f"{tag}{cnt[0]}"

    # level 0: leaf relays
    def leaf_ok(g):
        c = centroid([i[0] for i in g])
        return len(g) <= leaf_sinks and max(man(c, i[0]) for i in g) <= hop
    groups = bisect([((x, y), (inst, port)) for inst, port, (x, y) in consumers], leaf_ok)
    level = []                                   # [(id, xy)] of the current level, built bottom-up as (id, xy, children)
    tree = {}                                    # id -> dict(parent, sinks, xy, children)
    for g in groups:
        c = centroid([i[0] for i in g])
        nid = new_id("l")
        tree[nid] = dict(parent=None, sinks=[list(i[1]) for i in g], xy=c, kids=[])
        level.append(nid)
    # upper levels: merge <= fan nodes per parent until one root; pads equalised per level
    lvl_hops = []
    while len(level) > 1:
        grp = bisect([(tree[i]["xy"], i) for i in level], lambda g: len(g) <= fan)
        hmax = 1
        for g in grp:
            c = centroid([i[0] for i in g])
            for xy, cid in g:
                hmax = max(hmax, math.ceil(man(c, xy) / hop - 1e-9))
        lvl_hops.append(hmax)
        parents = []
        for g in grp:
            c = centroid([i[0] for i in g])
            pid = new_id("t")
            tree[pid] = dict(parent=None, sinks=[], xy=c, kids=[])
            for xy, cid in g:
                prev = pid
                for k in range(hmax - 1):
                    pad = new_id("p")
                    tree[pad] = dict(parent=prev, sinks=[], xy=lerp_l(c, xy, (k + 1) / hmax), kids=[])
                    tree[prev]["kids"].append(pad)
                    prev = pad
                tree[prev]["kids"].append(cid)
                tree[cid]["parent"] = prev
            parents.append(pid)
        level = parents
    root = level[0]
    s_src = max(1, math.ceil(man(src_xy, tree[root]["xy"]) / hop - 1e-9))
    prev = None
    for k in range(s_src - 1):
        pad = new_id("s")
        tree[pad] = dict(parent=prev, sinks=[], xy=lerp_l(src_xy, tree[root]["xy"], (k + 1) / s_src), kids=[])
        if prev is not None:
            tree[prev]["kids"].append(pad)
        prev = pad
    tree[root]["parent"] = prev
    if prev is not None:
        tree[prev]["kids"].append(root)
    # emit parents first (topological from the node whose parent is None)
    order, seen = [], set()

    def visit(i):
        if i in seen:
            return
        seen.add(i)
        order.append(i)
        for k in tree[i]["kids"]:
            visit(k)
    top = [i for i, v in tree.items() if v["parent"] is None]
    assert len(top) == 1, top
    visit(top[0])
    # a pad chain between a parent and a child: parent pointers were set on the child side, children lists on the parent side
    rows = [dict(id=i, parent=tree[i]["parent"], sinks=tree[i]["sinks"]) for i in order]
    return rows, {i: tree[i]["xy"] for i in order}, dict(level_hops=lvl_hops, src_hops=s_src)


def verify(name, rows, sites, src_xy, pos, hop=HOP_UM, fan=FAN, leaf_sinks=LEAF_SINKS, hop_slack=1.0):
    """independent static proof from rows + sites + positions: -> dict(depth, max_hop_um, max_fanout, sinks, errors).  `pos`
    {inst: (x, y)}; `sites` {id: (x, y)}.  Errors name every violated property."""
    errs = []
    by = {r["id"]: r for r in rows}
    depth, kids = {}, {r["id"]: [] for r in rows}
    for r in rows:
        p = r["parent"]
        if p is None:
            depth[r["id"]] = 1
        elif p in depth:
            depth[r["id"]] = depth[p] + 1
            kids[p].append(r["id"])
        else:
            errs.append(f"{r['id']}: parent {p} not earlier")
    hops, nsink = [], 0
    sd = set()
    for r in rows:
        a = src_xy if r["parent"] is None else sites[r["parent"]]
        h = man(a, sites[r["id"]])
        hops.append(h)
        if h > hop + hop_slack:
            errs.append(f"hop {r['parent'] or 'src'}->{r['id']} {h:.0f} um > {hop}")
        fo = len(kids[r["id"]]) + len(r["sinks"])
        if fo > max(fan, leaf_sinks):
            errs.append(f"{r['id']}: fan-out {fo}")
        if len(kids[r["id"]]) > fan:
            errs.append(f"{r['id']}: {len(kids[r['id']])} child relays > {fan}")
        if len(r["sinks"]) > leaf_sinks:
            errs.append(f"{r['id']}: {len(r['sinks'])} sinks > {leaf_sinks}")
        for inst, port in r["sinks"]:
            nsink += 1
            sd.add(depth[r["id"]])
            d = man(sites[r["id"]], pos[inst]) if inst in pos else None
            if d is None:
                errs.append(f"sink {inst} has no position")
            else:
                hops.append(d)
                if d > hop + hop_slack:
                    errs.append(f"sink {inst}.{port} is {d:.0f} um from its relay > {hop}")
    if len(sd) != 1:
        errs.append(f"unequal sink depths {sorted(sd)}")
    return dict(name=name, depth=(sorted(sd)[0] if len(sd) == 1 else None), max_hop_um=round(max(hops or [0]), 1),
                max_fanout=max([len(kids[i]) + len(by[i]["sinks"]) for i in by] or [0]), sinks=nsink, relays=len(rows),
                errors=errs)


def consumers_of(sv, net, ports, keep=(), modules=()):
    """[(inst, port)] of every emitted instance whose listed port is exactly `net`, minus keep; ([...], [kept...]).  `modules`
    (names or prefixes): only instances of those modules are consumers (kv3_pc: ot_dp_rgate, the lane & wavefront reset gate,
    port d; the lane's data forwarders / pin registers also read the net and stay on it)"""
    calls = RC._calls(sv)
    got, kept = [], []
    for inst, c in calls.items():
        if modules and not any(c["module"].startswith(m) for m in modules):
            continue
        for p in ports:
            e = c["ports"].get(p)
            if e and e[0] == net:
                (kept if inst in keep else got).append((inst, p))
    return sorted(got), sorted(kept)


def plan_lane(tn, t, sv, spec, pos, hop=HOP_UM, fan=FAN):
    """spec {name, net, ports, src_xy, keep}; mutates t; -> report"""
    cons, kept = consumers_of(sv, spec["net"], spec["ports"], spec.get("keep") or (), spec.get("modules") or ())
    miss = sorted({i for i, _ in cons if i not in pos})
    if miss:
        raise LaneTreeError(f"{tn}: consumers without a position: {miss[:6]} ({len(miss)})")
    src = tuple(spec["src_xy"])
    rows, sites, brep = build(spec["name"], src, [(i, p, tuple(pos[i])) for i, p in cons], hop, fan)
    v = verify(spec["name"], rows, sites, src, {k: tuple(x) for k, x in pos.items()}, hop, fan)
    if v["errors"]:
        raise LaneTreeError(f"{tn}/{spec['name']}: static proof failed: {v['errors'][:5]}")
    rs = t.setdefault("reset", {})
    if any(r.get("name") == spec["name"] for r in rs.get("lane_trees") or []):
        raise LaneTreeError(f"{tn}: lane tree {spec['name']} already present")
    rs.setdefault("lane_trees", []).append(dict(name=spec["name"], net=spec["net"], nodes=rows))
    rsites = {f"u_lrt_{spec['name']}_{i}.q": [round(xy[0], 3), round(xy[1], 3)] for i, xy in sites.items()}
    t.setdefault("relay_sites", {}).update(rsites)
    # was: the longest consumer leg from the source
    was = max(man(src, tuple(pos[i])) for i, _ in cons)
    return dict(name=spec["name"], net=spec["net"], consumers=len(cons), kept_on_net=[list(k) for k in kept],
                added_reset_cycles=v["depth"], flops=v["relays"], proof=v, was_max_source_to_consumer_um=round(was, 1),
                build=brep)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("rtl"); ap.add_argument("type"); ap.add_argument("out_plan"); ap.add_argument("report")
    ap.add_argument("--net", action="append", required=True)
    ap.add_argument("--name", action="append", required=True)
    ap.add_argument("--ports", action="append", required=True, help="comma list per --net")
    ap.add_argument("--src-xy", action="append", required=True, help="X,Y per --net")
    ap.add_argument("--keep", action="append", default=[], help="comma list of instances left on the net, per --net (may be empty)")
    ap.add_argument("--modules", action="append", default=[], help="comma list per --net: only instances of these modules (prefix) are consumers")
    ap.add_argument("--positions", required=True)
    ap.add_argument("--hop", type=float, default=HOP_UM)
    ap.add_argument("--fan", type=int, default=FAN)
    a = ap.parse_args(argv)
    n = len(a.net)
    if not (len(a.name) == len(a.ports) == len(a.src_xy) == n):
        raise SystemExit("--net/--name/--ports/--src-xy must be given the same number of times")
    keep = a.keep + [""] * (n - len(a.keep))
    mods = a.modules + [""] * (n - len(a.modules))
    raw = json.loads(Path(a.plan).read_text())
    t = raw["partition_types"][a.type]
    sv = Path(a.rtl).read_text()
    pos = {k: tuple(v) for k, v in json.loads(Path(a.positions).read_text()).items()}
    reps = []
    for i in range(n):
        spec = dict(name=a.name[i], net=a.net[i], ports=a.ports[i].split(","), keep=[x for x in keep[i].split(",") if x], modules=[x for x in mods[i].split(",") if x],
                    src_xy=[float(x) for x in a.src_xy[i].split(",")])
        reps.append(plan_lane(a.type, t, sv, spec, pos, a.hop, a.fan))
    Path(a.out_plan).write_text(json.dumps(raw, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(dict(type=a.type, lanes=reps), indent=1) + "\n")
    for r in reps:
        p = r["proof"]
        print(f"LANE_TREE {a.type} {r['name']} consumers {r['consumers']} relays {p['relays']} depth {p['depth']} "
              f"max_hop_um {p['max_hop_um']} max_fanout {p['max_fanout']} was_um {r['was_max_source_to_consumer_um']}")


if __name__ == "__main__":
    main()
