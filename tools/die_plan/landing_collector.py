"""Registered ready-AND/fault-OR along the reverse of a local reset tree.

Only branches with actual ring/status sources are emitted. Each source names
its original reset tap; every reverse edge uses the existing legal reset relay
coordinates. The raw wavefront reset is used before START. No missing child is
tied to a value, and no die-top combinational reduction is generated.
"""
import re
import sys
from collections import defaultdict


def _reach_info(msg):
    """LIMIT-BIND-1 11-14 (OWNER: remove the conservative limits): a collector hop over the reach is reported, not raised;
    routed timing judges the wire."""
    print("COLLECTOR-REACH-INFO " + msg + " (info: not blocking)", file=sys.stderr)


def safe(n):
    return re.sub(r"\W", "_", n)


def effective_tree(ptype, table_tree):
    """The collector tree a type's RTL collectors, their verify and landing_place.tcl ALL walk: the plan
    landing_contract.collector_tree (the tree the reset relays and the placement groups use) when it is a soft relay
    tree, else the landing table's copy.  S81-OTHERFAIL-1 11-07: col_h10_r2__t1__cl99efd374 had a stale table tree
    (t28->60->59->58->50->35) while the plan, the relays and the placement used t28->57->56->55->45->35, so place
    stopped on 'OT_CLAND no mapped cells found under u_cland_collect_rst_rl_45'.  One tree, by construction."""
    ctree = (((ptype or {}).get("clock") or {}).get("landing_contract") or {}).get("collector_tree")
    if (isinstance(ctree, dict) and ctree.get("relays") and not ctree.get("hard") and isinstance(table_tree, dict)
            and not table_tree.get("hard")):
        return ctree
    return table_tree


def _node_of(s):
    return s.get("node") or f"rst_n_t{s.get('tap', 0)}"


def _source_hop(tree_xy, s, node):
    """max Manhattan hop from tree node to the status points of collector source / child s (the build_local rule);
    None when the node is no relay of the tree or s states no point"""
    if node not in tree_xy:
        return None
    pts = s.get("status_pins_xy_um") or ([s["xy_um"]] if s.get("xy_um") is not None else [])
    if not pts:
        return None
    x, y = tree_xy[node]
    return max(abs(p[0] - x) + abs(p[1] - y) for p in pts)


def _site_shift(a, b):
    """Manhattan distance between two records of one collector source (0 when either has no xy_um)"""
    p, q = a.get("xy_um"), b.get("xy_um")
    return abs(p[0] - q[0]) + abs(p[1] - q[1]) if p and q else 0.0


def plan_keyed_sources(ptype, row, reach_um=405):
    """C-COLLSRC-INDEX-DRIFT (QC-R3-SCCLK 11-29): one tree, one key.  The bind, its verify and kit gen walk the collector on
    effective_tree (the soft PLAN landing_contract.collector_tree wins over the sidecar copy, S81-OTHERFAIL-1) but took the
    source nodes from the sidecar row, keyed on the sidecar's own tree.  A plan row that re-solves the tree and reattaches
    the sources (collector_reattach.py) therefore could not land without a hand-edited sidecar, and a stale index stayed
    silently out of reach: QC slw_sc_v3 on 77f2, 11 sources 409-1318 um; the R6V4 slw_sc_v1 cl63e5a7a2 kit rst_n_t84 =
    added clk_t84, 1474 um, TT setup -246 ps.

    For a row of the sidecar collector.types whose effective tree IS the plan tree and whose sources / children match the
    plan's by name / index, a source takes the PLAN node (and tap) only when that node is within reach_um of its status
    points on the effective tree and the sidecar node is not (absent or over reach), and the plan node sits at the SAME
    depth on the plan tree as the sidecar node on the sidecar tree (no collector cycle is added or removed; reviews 11-29).
    Every other source keeps the sidecar node, so a plan and sidecar that agree, or a sidecar node already in reach, are
    byte-identical.
    -> (row or a patched deep copy, [[group, name, sidecar node, plan node, plan hop um]])"""
    import copy
    lc = (((ptype or {}).get("clock") or {}).get("landing_contract")) or {}
    if not isinstance(row, dict) or not isinstance(lc, dict):
        return row, []
    tree = effective_tree(ptype, row.get("tree"))
    if tree is row.get("tree") or not isinstance(tree, dict):
        return row, []                      # the sidecar tree is the tree of record: its keys stand
    psrc = {s.get("name"): s for s in lc.get("collector_local_sources") or [] if isinstance(s, dict)}
    srcs, kids = row.get("local_sources") or [], row.get("children") or []
    pkids = lc.get("collector_children") or []
    if sorted(psrc) != sorted(s.get("name") for s in srcs) or len(pkids) != len(kids):
        return row, []                      # a stale sidecar by name is SIDECAR_STALE / stage_sidecar_collector_sync's
    xy = {"rst_root_n": tree["root"], **{r["q"]: r["xy"] for r in tree.get("relays") or []}}
    dep = {"rst_root_n": 0, **{r["q"]: r.get("depth") for r in tree.get("relays") or []}}
    sdep = {"rst_root_n": 0, **{r["q"]: r.get("depth") for r in ((row.get("tree") or {}).get("relays") or [])
                                 if isinstance(r, dict) and "q" in r}}
    lim = reach_um + 1e-6
    picks = []
    for grp, pairs in (("local_sources", [(i, s, psrc[s.get("name")]) for i, s in enumerate(srcs)]),
                       ("children", [(i, s, q) for i, (s, q) in enumerate(zip(kids, pkids))])):
        for i, s, q in pairs:
            sn, qn = _node_of(s), _node_of(q)
            if sn == qn:
                continue
            # LANDING-PIN-SYNC (KV porch 12-03): a source the PLAN moved more than reach_um away (its landing's pins moved)
            # is judged where the plan puts it; judged on the sidecar's old site the old node looked in reach forever.
            moved = _site_shift(s, q) > reach_um
            at = q if moved else s
            hs, hq = _source_hop(xy, at, sn), _source_hop(xy, at, qn)
            if dep.get(qn) is None or (sn in sdep and sdep[sn] != dep.get(qn)):
                continue                    # unknown or different depth: the sidecar key stands (reach is reported as before)
            if hq is not None and hq <= lim and (hs is None or hs > lim):
                picks.append((grp, i, q, [grp, s.get("name", f"child{i}"), sn, qn, round(hq, 3)], moved))
    if not picks:
        return row, []
    out = copy.deepcopy(row)
    for grp, i, q, _, moved in picks:
        s = out[grp][i]
        if moved:
            for k in ("xy_um", "pin_xy_um", "status_pins_xy_um", "band"):
                if k in q:
                    s[k] = copy.deepcopy(q[k])
        s["node"] = _node_of(q)
        if "tap" in q:
            s["tap"] = q["tap"]
        else:
            s.pop("tap", None)
    return out, [p[3] for p in picks]


def plan_keyed_root(ptype, row, reach_um=300.0):
    """S81-EGRESS-BIND 12-11: the collector ROOT node is keyed like the sources (plan_keyed_sources).  collector_egress measures
    reset_and_status_root -> first station from the root node the bind reads off the SIDECAR row (collector_root_node, keyed on the
    sidecar's own tap index), on the effective (PLAN) tree.  When the plan tree re-solved and the tap count moved, that index is stale
    (q3 t36 rst_n_t63 vs plan rst_n_t67, t38 52/56, t39 55/59, t40 40/44: legs 737-1258 um against 243-283 um on the plan root),
    whatever egress nodes the plan names.  The row takes the PLAN root only when the sidecar root fails the R4 egress check on the
    effective tree, the plan root passes it, and the plan root sits at the SAME depth as the sidecar root on the sidecar tree.
    -> (row or a patched copy, [["root", "collector_root_node", sidecar root, plan root, worst leg um on the plan root]])"""
    import copy
    lc = (((ptype or {}).get("clock") or {}).get("landing_contract")) or {}
    if not isinstance(row, dict) or not isinstance(lc, dict) or lc.get("collector_egress_um") is None:
        return row, []
    tree = effective_tree(ptype, row.get("tree"))
    if tree is row.get("tree") or not isinstance(tree, dict):
        return row, []
    sroot, proot = row.get("collector_root_node"), lc.get("collector_root_node")
    if not sroot or not proot or sroot == proot:
        return row, []
    dep = {"rst_root_n": 0, **{r["q"]: r.get("depth") for r in tree.get("relays") or []}}
    sdep = {"rst_root_n": 0, **{r["q"]: r.get("depth") for r in ((row.get("tree") or {}).get("relays") or [])
                                 if isinstance(r, dict) and "q" in r}}
    if dep.get(proot) is None or sdep.get(sroot) != dep.get(proot):
        return row, []
    try:
        collector_egress(tree, lc, sroot, reach_um)
        return row, []                      # the sidecar root already passes
    except ValueError:
        pass
    try:
        got = collector_egress(tree, lc, proot, reach_um)
    except ValueError:
        return row, []
    out = copy.deepcopy(row)
    out["collector_root_node"] = proot
    return out, [["root", "collector_root_node", sroot, proot, round(max(got["legs_um"].values()), 3)]]


def plan_keyed_collector(plan, collector, reach_um=405):
    """plan_keyed_sources (and plan_keyed_root) on every collector.types row of a sidecar collector table (None passes through).
    -> (collector or a shallow copy with the patched rows, {type: changes}); one COLLECTOR-PLANKEY line per patched type"""
    if not isinstance(collector, dict) or not isinstance(collector.get("types"), dict):
        return collector, {}
    pts = (plan or {}).get("partition_types") or {}
    types, rep = None, {}
    for tn, row in collector["types"].items():
        if tn not in pts:
            continue
        new, ch = plan_keyed_sources(pts[tn], row, reach_um)
        new, rch = plan_keyed_root(pts[tn], new, 300.0)
        ch = ch + rch
        if ch:
            types = types or dict(collector["types"])
            types[tn] = new
            rep[tn] = ch
            print(f"COLLECTOR-PLANKEY {tn}: {len(ch)} source(s) take the plan node (sidecar node out of reach on the plan "
                  f"tree): " + "; ".join(f"{n} {a}->{b} {h:.1f}um" for _, n, a, b, h in ch[:6]), file=sys.stderr)
    if types is None:
        return collector, {}
    return dict(collector, types=types), rep


def raw(n):
    return re.sub(r"^rst_n_t(\d+)$", r"rr_t\1", n)


BODY_RELAY = re.compile(r"ot_dp_r(?:relay|gate)\w*\s+\w+\s*\([^;]*?\.q\((\w+)\)\);[ \t]*//[^\n]*?"
                        r"(?:\bdepth (\d+) )?@ \(([-\d.]+), ([-\d.]+)\)")
SITE_TOL_UM = 1.0     # the bound body states relay sites at 0.1 um (0.5 um in the older ':.0f' form)


def body_sites(body):
    """{net: (depth or None, (x, y))} of the bound reset relays whose site the body states ('// ... depth D @ (x, y)')"""
    return {m.group(1): (int(m.group(2)) if m.group(2) else None, (float(m.group(3)), float(m.group(4))))
            for m in BODY_RELAY.finditer(body)}


def same_relay(edge, site):
    """True when the bound relay at `site` (body_sites value) is the collector-tree relay `edge` itself: same site and
    depth.  No stated site -> True (nothing to compare; the name is the only identity, the old rule)."""
    if edge is None or site is None:
        return True
    depth, (x, y) = site
    if depth is not None and edge.get("depth") is not None and int(edge["depth"]) != depth:
        return False
    return abs(float(edge["xy"][0]) - x) + abs(float(edge["xy"][1]) - y) <= SITE_TOL_UM


def raw_reset(tree, node, body, sites=None):
    """Resolve a pre-START consumer using its exact existing reset-tree edge.

    QC-TYPES-10/CLAND 11-08 (class M, STALE COLLECTOR TREE): the collector tree (plan landing_contract / sidecar) and
    the reset tree the bind emits (RT.for_type) can be different trees whose relays share NAMES (slw_fe_v1 30-tap
    collector tree vs the 92-tap bound tree: u_cland_reset_rst_n_t29 at (332,1322) took .d(rst_rl_45), the bound
    tap-7 pad 946 um away, G2 TT -269.56).  A bound wire is reused only when its relay is this tree's relay (same
    site and depth, `same_relay`); otherwise the consumer gets the copy chain along the collector tree up to a
    relay the two trees share or the root: cycle-equal, every hop a legal collector-tree edge.  Trees that agree
    reuse exactly as before."""
    sites = body_sites(body) if sites is None else sites
    relays = {r["q"]: r for r in tree["relays"]}
    here = lambda net, n: same_relay(relays.get(n), sites.get(net))
    reset = raw(node)
    declared = lambda n: re.search(r"\bwire\b[^;]*\b"+re.escape(n)+r"\b", body)
    # DIE-KV-32 10-29 (face_guard 'shared' hub_Ei rst_o_0): a raw tap that is the registered reset OUT of the
    # wrapper (reset_tree `assign rst_o_k = rr_tN`) is that port's face flop; a pre-START consumer takes its own
    # copy at the same parent/depth below (cycle-equal), never the face flop's Q.
    face = re.search(r"\bassign\s+rst_o_\d+\s*=\s*" + re.escape(reset) + r"\s*;", body)
    if node == "rst_root_n" or (declared(reset) and not face and here(reset, node)):
        return reset, [], []
    boot = re.search(r"ot_dp_rrelay(?:_drive|_nl)?\s+\w+\s*\([^;]*\.q\("+re.escape(node)+r"\)\);", body)
    if boot and here(node, node):
        return node, [], []
    reset = "cland_reset_" + safe(node)
    if declared(reset):
        return reset, [], []
    if node not in relays:
        raise ValueError(f"collector {node}: reset-tree relay absent")
    edge = relays[node]
    parent = raw(edge["d"])
    up_lines, up_insts = [], []
    if edge["d"] != "rst_root_n" and not (declared(parent) and here(parent, edge["d"])):
        # DIE-S81-62 11-05 (S81 cem drop, iq_C/kv512_C rst_rl_197/rst_rl_41): the wrapper no longer emits a pure wire
        # relay whose other consumers left with u_em; copy it too at its own relay site (same depth, cycle-equal),
        # recursively up to a declared ancestor. A parent that is no reset-tree relay still fails closed.
        # CLAND 11-08: the same when the declared wire of that name is another tree's relay (another site/depth).
        if edge["d"] not in relays:
            raise ValueError(f"collector {node}: raw reset parent {parent} absent")
        parent, up_lines, up_insts = raw_reset(tree, edge["d"], body, sites)
    lines = up_lines + [f"    wire {reset};",
             f"    ot_dp_rrelay u_{reset} (.clk(clk), .d({parent}), .q({reset}));"]
    inst = dict(name="u_"+reset, module="ot_dp_rrelay", xy_um=edge["xy"],
                flops=1, role="raw pre-START reset copy")
    return reset, lines, up_insts + [inst]


def check_local_resets(tree, text, sites=None):
    """Fail closed (QC-TYPES-10/CLAND 11-08): every collector-tree reset in `text` -- copy u_cland_reset_<n> and
    collector u_cland_collect_<n> -- is driven by the collector tree's own relay: a copy's d is its tree parent (the
    parent's copy, or the parent's bound wire only where that bound relay is the tree's relay: same site and depth);
    a collector's rst_n is node n's copy, n's own same-site bound wire, or rst_root_n at the root.  A name that
    coincides with another tree's relay (another site) raises.  -> number of resets checked."""
    sites = body_sites(text) if sites is None else sites
    relays = {r["q"]: r for r in tree["relays"]}
    by_safe = {safe(q): q for q in relays}

    def owned(net, n):          # net carries node n's reset at n's collector-tree site
        if n == "rst_root_n":
            return net == "rst_root_n"
        if net == "cland_reset_" + safe(n):
            return True
        return net in (n, raw(n)) and same_relay(relays.get(n), sites.get(net))
    count = 0
    for m in re.finditer(r"ot_dp_rrelay\s+u_cland_reset_(\w+)\s*\(\.clk\(clk\),\s*\.d\(([^)]+)\),", text):
        n = by_safe.get(m.group(1))
        if n is None:
            continue                     # not a collector-tree copy (a landing ring / face copy)
        count += 1
        if not owned(m.group(2).strip(), relays[n]["d"]):
            raise ValueError(f"collector reset copy u_cland_reset_{m.group(1)}: d {m.group(2)} is not its collector-tree "
                             f"parent {relays[n]['d']} at {tuple(relays.get(relays[n]['d'], {}).get('xy', tree.get('root', ())))}")
    for m in re.finditer(r"ot_dp_landing_collect\b[^;]*?\bu_cland_collect_(\w+)\s*\([^;]*?\.rst_n\(([^)]+)\)", text):
        n = "rst_root_n" if m.group(1) == "rst_root_n" else by_safe.get(m.group(1))
        if n is None:
            continue
        count += 1
        if not owned(m.group(2).strip(), n):
            raise ValueError(f"collector u_cland_collect_{m.group(1)}: rst_n {m.group(2)} is not node {n}'s own reset at "
                             f"its collector-tree site")
    return count


COLLECTOR_EGRESS_INSTANCE = "u_cland_collect_egress"


def _finite_xy(v):
    import math
    return (isinstance(v, list) and len(v) == 2 and
            all(type(c) in (int, float) and math.isfinite(c) for c in v))


def egress_chain(xy, root_node):
    """collector_egress_um -> [(instance, [x, y], reset node)] in order root -> pins.

    One [x, y]: the single registered status pair (the face register), reset by the collector root (original form).
    STATUS-UP 11-25 (FABLE-RC-S81, leaf t36 c8s post-CTS: u_cland_collect_rst_n_t63 at (588,104) -> cland_up_ready on
    the E face, 20 x BUFx6f, -547.7 ps): a LIST of sites = stations u_cland_collect_egress_s<k> along the leg, then the
    face register u_cland_collect_egress last.  Each element is [x, y] (reset: the collector root) or
    {"xy_um": [x, y], "node": <collector-tree relay q>} (reset: that local relay, raw_reset form, so the station has
    no long reset-recovery leg back to the root -- the MONLEG class).  Each element is one status cycle."""
    if xy is None:
        return []
    pts = [xy] if _finite_xy(xy) else xy
    if not isinstance(pts, list) or not pts:
        raise ValueError("collector egress requires one finite xy_um site or a non-empty list of sites")
    out = []
    for k, e in enumerate(pts):
        p, node = (e, root_node) if not isinstance(e, dict) else (e.get("xy_um"), e.get("node", root_node))
        if not _finite_xy(p) or not isinstance(node, str):
            raise ValueError(f"collector egress site {k}: needs a finite [x, y] (and a relay node name)")
        name = COLLECTOR_EGRESS_INSTANCE if k == len(pts) - 1 else f"{COLLECTOR_EGRESS_INSTANCE}_s{k}"
        out.append((name, p, node))
    return out


def egress_instances(xy, root_node=None):
    """the instance names of collector_egress_um (empty when absent)"""
    return [n for n, _, _ in egress_chain(xy, root_node or "rst_root_n")]


def collector_egress(tree, contract, root_node, reach_um):
    """Validate the registered status chain (one face pair, or STATUS-UP stations + face pair) against the root
    and both fixed output pins."""
    xy = contract.get("collector_egress_um")
    if xy is None:
        return None
    chain = egress_chain(xy, root_node)
    if tree.get("hard"):
        raise ValueError("collector egress requires a soft partition reset tree")
    relays = {r["q"]: r["xy"] for r in tree["relays"]}
    sites = {"rst_root_n": tree["root"], **relays}
    if root_node not in sites:
        raise ValueError(f"collector egress root {root_node} is not a collector-tree node")
    if len(chain) == 1 and root_node != "rst_root_n":
        raise ValueError("a single collector egress register requires the soft partition native reset root; "
                         "a local-relay root takes a station list (STATUS-UP)")
    for name, _, node in chain:
        if node not in sites:
            raise ValueError(f"collector egress {name}: reset node {node} is not a collector-tree relay")
    pins = {p["name"]: p["xy_um"] for p in contract.get("pins", [])
            if p["name"] in ("cland_up_ready", "cland_up_fault") and p["dir"] == "out"}
    if len(pins) != 2:
        raise ValueError("collector egress requires the two declared status output pins")
    md = lambda a, b: sum(abs(u - v) for u, v in zip(a, b))
    legs, prev, prev_name = {}, sites[root_node], "reset_and_status_root"
    for name, p, node in chain:
        legs[prev_name if len(chain) == 1 else f"{prev_name}->{name}"] = md(prev, p)
        if node != root_node:
            legs[f"{name}:reset {node}"] = md(sites[node], p)
        prev, prev_name = p, name
    for pn, point in pins.items():
        legs[pn] = md(chain[-1][1], point)
    if max(legs.values()) > reach_um + 1e-6:
        raise ValueError(f"collector egress {max(legs.values()):.3f}um exceeds R4 {reach_um:g}um")
    return dict(xy_um=xy, chain=[dict(name=n, xy_um=p, node=r) for n, p, r in chain], legs_um=legs,
                added_collector_cycles=len(chain), added_data_cycles=0)


def build_local(tree, sources, body, *, reach_um=405, root_node="rst_root_n", egress=None):
    reset_root="rst_root_n";root=root_node
    relays = {r["q"]: r for r in tree["relays"]}
    xy = {reset_root: tree["root"], **{q: r["xy"] for q, r in relays.items()}}
    reset_parent = {q: r["d"] for q, r in relays.items()}
    if root not in xy:raise ValueError(f"collector root {root} is not a real reset relay site")
    adj=defaultdict(list)
    for q,d in reset_parent.items():adj[q].append(d);adj[d].append(q)
    parent={root:None};queue=[root]
    while queue:
        n=queue.pop()
        for other in adj[n]:
            if other in parent:continue
            parent[other]=n;queue.append(other)
    at, active = defaultdict(list), set()
    max_source_hop = 0
    for src in sources:
        node = src.get("node",f"rst_n_t{src.get('tap',0)}")
        if node not in xy:
            raise ValueError(f"collector source {src['name']}: reset tap {node} absent")
        point = src.get("xy_um", xy[node])
        hop = max(abs(p[0]-xy[node][0])+abs(p[1]-xy[node][1])
                  for p in src.get("status_pins_xy_um", [point]))
        max_source_hop = max(max_source_hop, hop)
        if hop > reach_um + 1e-6:
            _reach_info(f"collector source {src['name']} -> {node}: {hop:.3f}um exceeds {reach_um}")
        at[node].append(src)
        seen = set()
        while True:
            if node in seen:
                raise ValueError("collector reset graph contains a cycle")
            seen.add(node); active.add(node)
            if node == root:
                break
            if node not in parent:
                raise ValueError(f"collector reset graph has no parent for {node}")
            node = parent[node]
    if not active:
        return dict(rtl=[], instances=[], depth=0, active=False, max_hop_um=0)
    kids = defaultdict(list)
    for node in active - {root}:
        kids[parent[node]].append(node)
    depth = {root: 0}
    todo = [root]
    while todo:
        n = todo.pop()
        for c in kids[n]:
            depth[c] = depth[n] + 1
            todo.append(c)
    lines, insts, hops = [], [], []
    sites = body_sites(body)     # the bound relays' stated sites; the copies added below state none

    def nets(node):
        return ("cland_up_ready", "cland_up_fault") if node == root and not egress else \
            (f"cland_r_{safe(node)}", f"cland_f_{safe(node)}")

    for node in sorted(active, key=lambda n: (-depth[n], n)):
        ready = [s["ready"] for s in at[node]]
        fault = [s["fault"] for s in at[node]]
        for ch in sorted(kids[node]):
            r, f = nets(ch); ready.append(r); fault.append(f)
            distance = abs(xy[ch][0]-xy[node][0])+abs(xy[ch][1]-xy[node][1])
            if distance > reach_um + 1e-6:
                _reach_info(f"reverse collector {ch}->{node}: {distance:.3f}um exceeds {reach_um}")
            hops.append(dict(src=ch, dst=node, hop_um=distance))
        if not ready:
            raise ValueError(f"collector {node}: empty active branch")
        reset, added, copies = raw_reset(tree, node, body+"\n"+"\n".join(lines), sites)
        lines.extend(added)
        insts.extend(copies)
        rn, fn = nets(node)
        if node != root or egress:
            lines += [f"    wire {rn}, {fn};"]
        name = "u_cland_collect_" + safe(node)
        lines += [f"    ot_dp_landing_collect #(.N({len(ready)})) {name} (",
                  f"        .clk(clk), .rst_n({reset}), .ready_i({{{', '.join(ready)}}}),",
                  f"        .fault_i({{{', '.join(fault)}}}), .ready_o({rn}), .fault_o({fn}));"]
        insts.append(dict(name=name, module="ot_dp_landing_collect", xy_um=xy[node], flops=2,
                          active_inputs=len(ready), raw_reset=reset, depth_to_root=depth[node]+1))
    egress_cycles = 0
    if egress:
        ready, fault = nets(root)
        chain = egress.get("chain") or [dict(name=COLLECTOR_EGRESS_INSTANCE, xy_um=egress["xy_um"], node=root)]
        egress_cycles = egress["added_collector_cycles"]
        for row in insts:
            if row["module"] == "ot_dp_landing_collect":
                row["depth_to_root"] += egress_cycles
        for k, st in enumerate(chain):
            last = k == len(chain) - 1
            ro, fo = ("cland_up_ready", "cland_up_fault") if last else (f"cland_eg_r{k}", f"cland_eg_f{k}")
            if st["node"] == root:
                reset = root
            else:
                reset, added, copies = raw_reset(tree, st["node"], body+"\n"+"\n".join(lines), sites)
                lines.extend(added)
                insts.extend(copies)
            if not last:
                lines += [f"    wire {ro}, {fo};"]
            lines += [
                f"    ot_dp_landing_collect #(.N(1)) {st['name']} (",
                f"        .clk(clk), .rst_n({reset}), .ready_i({ready}), .fault_i({fault}),",
                f"        .ready_o({ro}), .fault_o({fo}));",
            ]
            insts.append(dict(name=st["name"], module="ot_dp_landing_collect", xy_um=st["xy_um"],
                              flops=2, active_inputs=1, raw_reset=reset, depth_to_root=len(chain) - k))
            ready, fault = ro, fo
        hops.extend(dict(src=root, dst=name, hop_um=distance) for name,distance in egress["legs_um"].items())
    check_local_resets(tree, body+"\n"+"\n".join(lines), sites)
    report = dict(rtl=lines, instances=insts, active=True, depth=max(depth.values())+1+egress_cycles,
                  max_hop_um=max([h["hop_um"] for h in hops]+[max_source_hop]), hops=hops,
                  source_count=len(sources), data_cycles_added=0)
    if egress:
        report["egress"] = egress
    return report


def build_hard_chain(tree, sources, *, reach_um=405):
    """Registered ready/fault chain in a HARD partition's soft wrapper.

    tree = clock_landing_plan._hard_tree: root rst_root_n at the delivered
    reset entry, relays cland_h* (<= reach) toward the landing ring. Every stage
    is an ot_dp_landing_collect on the wrapper's delivered reset rst_n (the reset
    its own stations use). Boot-only; zero data cycles. No child is tied.
    """
    relays={r["q"]:r for r in tree["relays"]}
    xy={"rst_root_n":tree["root"],**{q:r["xy"] for q,r in relays.items()}}
    leaf=tree["leaf_node"];lines,insts,hops=[],[],[]
    if not sources:raise ValueError("hard collector without a landing source")
    for src in sources:
        if src.get("node",leaf)!=leaf:raise ValueError(f"hard collector source {src['name']} not at the chain leaf")
        p=src.get("xy_um",xy[leaf]);hop=abs(p[0]-xy[leaf][0])+abs(p[1]-xy[leaf][1])
        if hop>reach_um+1e-6:_reach_info(f"hard collector source {src['name']}: {hop:.3f}um exceeds {reach_um}")
        hops.append(dict(src=src["name"],dst=leaf,hop_um=hop))
    chain=[leaf]
    while chain[-1]!="rst_root_n":chain.append(relays[chain[-1]]["d"])
    def nets(n):
        return ("cland_up_ready","cland_up_fault") if n=="rst_root_n" else (f"cland_r_{safe(n)}",f"cland_f_{safe(n)}")
    for i,n in enumerate(chain):
        if i==0:ready=[s["ready"] for s in sources];fault=[s["fault"] for s in sources]
        else:
            r,f=nets(chain[i-1]);ready,fault=[r],[f]
            d=abs(xy[chain[i-1]][0]-xy[n][0])+abs(xy[chain[i-1]][1]-xy[n][1])
            if d>reach_um+1e-6:_reach_info(f"hard collector {chain[i-1]}->{n}: {d:.3f}um exceeds {reach_um}")
            hops.append(dict(src=chain[i-1],dst=n,hop_um=d))
        rn,fn=nets(n)
        if n!="rst_root_n":lines.append(f"    wire {rn}, {fn};")
        name="u_cland_collect_"+safe(n)
        lines += [f"    ot_dp_landing_collect #(.N({len(ready)})) {name} (",
                  f"        .clk(clk), .rst_n(rst_n), .ready_i({{{', '.join(ready)}}}),",
                  f"        .fault_i({{{', '.join(fault)}}}), .ready_o({rn}), .fault_o({fn}));"]
        insts.append(dict(name=name,module="ot_dp_landing_collect",xy_um=xy[n],flops=2,active_inputs=len(ready),
                          raw_reset="rst_n (delivered, hard wrapper)",depth_to_root=len(chain)-i))
    return dict(rtl=lines,instances=insts,active=True,depth=len(chain),max_hop_um=max(h["hop_um"] for h in hops),
                hops=hops,source_count=len(sources),data_cycles_added=0,hard_wrapper=True)


def reattach_sources(info, tree, *, status_points=None, reach_um=405):
    """Reattach status sources after reset sites move, preserving their relative depth.

    The source and each registered collector edge retain the same cycle count
    when the old/new tree depth is equal. A depth change is explicit in the
    report. Actual hard-child ready/fault points may replace the old soft-band
    estimate; every point must reach the selected real reset relay.
    """
    import copy
    status_points = status_points or {}
    old = info["tree"]
    nodes = lambda t: {"rst_root_n": dict(xy=t["root"], depth=0),
                       **{r["q"]: r for r in t["relays"]}}
    before, after = nodes(old), nodes(tree)
    root = info.get("collector_root_node", "rst_root_n")
    if root != "rst_root_n":
        raise ValueError("rerooted collector reattachment requires an explicit parent seam event")
    if root not in after or tuple(before[root]["xy"]) != tuple(after[root]["xy"]):
        raise ValueError("collector root moved; requires an explicit parent seam event")
    added = tree["depth"] - old["depth"]
    rows = []
    for group in ("local_sources", "children"):
        for index, src in enumerate(info[group]):
            name = src.get("name", "child"+str(index))
            was = src.get("node", "rst_n_t"+str(src.get("tap", 0)))
            if was not in before:
                raise ValueError(f"collector source {name}: old node {was} absent")
            depth = before[was]["depth"] + added
            points = status_points.get(name, src.get("status_pins_xy_um", [src["xy_um"]]))
            dist = lambda r: max(abs(p[0]-r["xy"][0])+abs(p[1]-r["xy"][1]) for p in points)
            eligible = [(dist(r), n) for n, r in after.items()
                        if r["depth"] == depth and dist(r) <= reach_um+1e-6]
            if not eligible:       # LIMIT-BIND-1: no relay within reach -> nearest relay at that depth, reported
                far = sorted((dist(r), n) for n, r in after.items() if r["depth"] == depth)
                if not far:
                    raise ValueError(f"collector source {name}: no depth-{depth} relay")
                _reach_info(f"collector source {name}: nearest depth-{depth} relay {far[0][0]:.3f}um > {reach_um}")
                eligible = far[:1]
            keep = [(d,n) for d,n in eligible if n == was]
            hop, node = min(keep or eligible)
            src["node"] = node
            if re.fullmatch(r"rst_n_t\d+", node): src["tap"] = int(node[7:])
            else: src.pop("tap", None)
            if name in status_points:
                src["xy_um"] = list(points[0])
                src["status_pins_xy_um"] = [list(p) for p in points]
            rows.append(dict(name=name, old_node=was, node=node, old_depth=before[was]["depth"],
                             depth=depth, max_source_hop_um=hop))
    info["tree"] = copy.deepcopy(tree)
    return dict(added_collector_cycles=added, sources=rows,
                max_source_hop_um=max((r["max_source_hop_um"] for r in rows), default=0))
