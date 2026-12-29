#!/usr/bin/env python3
"""qc_cb16_resolve.py -- AUTOLOOP/CONS-QC: the automatic consumer of a QC lane lag on the CB16 reduction tree.

A CB16 node tile adds n_a + n_b on ONE edge, so a register stage on one leg needs a compensating pad on the other leg
(and moves the cluster root).  This tool takes the die lag table and re-solves the as-built R8 extra tables
(asbuilt.land_r8_extra) from the finished base bind; nothing is placed or bound here.

  regen  --bind BASEBIND --tree TREE --asbuilt AB --plan PLAN --lag autoloop_lag.json --out DIR [--graph G]
         [--in-place] [--repair-base]
         DIR/tables/<rel> = every land_r8_extra table (byte copy when unchanged; an empty lag changes none),
         DIR/resolve.json (lane cycles, compensations, cluster root added cycles), DIR/graph.json, DIR/depths.json,
         DIR/off.json + DIR/on.json (depth-model netlists for exact_check x_structural), DIR/view_*.json.
         --in-place also writes the changed tables into TREE (row use; the tree must be the caller's private fork).
  audit  --bind BASEBIND --tree TREE --asbuilt AB      are the legs of every node of the BOUND die on one edge? exit 0/1
         [--strap LEAF.PORT=N]  what-if: the leg's parent-tied R8 pad-count strap set to N (control cases)
  check  --dir DIR [--side ref|on] [--mutate stale-phase-table|one-leg-not-shifted|one-lane-missed|half-word]
         independent bench: edge depths rebuilt from the EMITTED tables the way bind.py realises them (extra pad over
         R8 pad; INNER landed), every node's legs on one edge, cluster roots moved by exactly the claimed cycles.
         exit 0 PASS, 1 FAIL.  A mutation run exits 1 only if EVERY variant of it fails (else 0 = blind).

Time zero.  The legs start at the column heads outside c16 (qfd_dv_s5_xhead3, dvs_<s>.u_core.u_sub.u_xh<i>), whose
n_d / s_d outputs carry N_PAD / S_PAD extra edges set at bind (param_regen.json).  Those offsets are READ from the
bind (changed params, cross-checked with record.qc_fabric_transport column_pads); missing or inconsistent = refused,
never assumed zero.  Without them 192 of the 720 nodes of r002m look misaligned (refuted by simulation, lane QC-CB16
12-03: 6 of those nodes simulated).  Not modelled: the one u_pc_nk pin flop on every tile pin (equal on both legs of
every node, so no verdict depends on it).

The solve is the minimum added pad on the earlier leg of every node (cb16_pads.py rule) applied incrementally to the
coherent as-built state: new depth = bound(+lane cycles) + effective pad (+compensation).  R8 pads that move because
bound depths moved are taken from the same derivation the row gate runs (land_r8_derive.derive + the table's pin).
A base die whose nodes are NOT coherent (a stale table: r8_refresh re-bases bound/landed and keeps the pads) is
REFUSED BASE-INCOHERENT.  --repair-base re-solves the alignment table from scratch first (every member of it must be a
pure alignment pad); the lag is then solved on that repaired reference and both changes are reported separately.
Stdlib only.
"""
import argparse
import copy
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_files as BF  # noqa: E402  (plain, .zst or .gz)

HERE = Path(__file__).resolve().parent
TILE = re.compile(r"\.u_t_\d_\d$")
ROOT_LEAF = ".u_t_0_0"
HALF = "half-word"


class ResolveError(ValueError):
    pass


def need(c, why):
    if not c:
        raise ResolveError(why)


def load_json(p):
    p = Path(p)
    if not p.exists() and Path(str(p) + ".gz").exists():
        p = Path(str(p) + ".gz")
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt") as f:
        return json.load(f)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def member_id(sink, m):
    """tools/die_plan/r8.py mkey on a bus-group member"""
    sb = ",".join("%d:%d" % (a, b) for a, b in m["sink_bits"])
    return "%s.%s[%s]<-%s@%s" % (sink, m["sink_port"], sb, m["source"], m.get("asbuilt_lane_stages", m["asbuilt_stages"]))


# ------------------------------------------------------------------------------------------------------------- graph
def build_graph(sinks, bg):
    """sinks = bind_sinks.json, bg = bus_groups.json -> the CB16 timing graph.
    edges["leaf port"] = {leaf, port, src (leaf), sport, depth, asbuilt, bits, cross}.  One source and depth per word."""
    per = defaultdict(set)
    nbit = defaultdict(int)
    for k, v in sinks.items():
        if not k.startswith("c16_") or v[0] != "pin" or ".tie" in str(v[1]):
            continue
        lp = k.rsplit("[", 1)[0]
        leaf, port = lp.rsplit(".", 1)
        if port in ("tile_id", "rst_n", "sidx"):
            continue
        sl, sp = v[1].rsplit("[", 1)[0].rsplit(".", 1)
        per[leaf, port].add((sl, sp, int(v[2])))
        nbit[leaf, port] += 1
    asb, cross = {}, defaultdict(list)
    for g in bg["landing"]:
        for m in g["members"]:
            if g["sink"].startswith("c16_"):
                cross[g["sink"], m["sink_port"]].append(m)
    for m in bg.get("internal", []):
        if m["sink"].startswith("c16_"):
            asb[m["sink"], m["sink_port"]] = int(m["asbuilt_stages"])
    edges = {}
    for (leaf, port), v in sorted(per.items()):
        need(len(v) == 1, "PARTIAL-WORD: %s.%s has more than one source / depth: %s" % (leaf, port, sorted(v)))
        sl, sp, depth = next(iter(v))
        ms = cross.get((leaf, port), [])
        if ms:
            a = {int(m["asbuilt_stages"]) for m in ms}
            need(len(a) == 1, "%s.%s: members disagree on the as-built depth %s" % (leaf, port, a))
            a = a.pop()
        else:
            a = asb.get((leaf, port), depth)
        edges["%s %s" % (leaf, port)] = dict(leaf=leaf, port=port, src=sl, sport=sp, depth=depth, asbuilt=a,
                                            bits=nbit[leaf, port], cross=bool(ms))
    # cluster root consumers (outside c16)
    roots = []
    for g in bg["landing"]:
        if g["sink"].startswith("c16_"):
            continue
        for m in g["members"]:
            if m["source"].startswith("c16_"):
                roots.append(dict(sink=g["sink"], port=m["sink_port"], source=m["source"], lane=m.get("lane")))
    return dict(schema="opentallas.qc.cb16_graph.v1", edges=edges, root_consumers=roots)


def edge_members(bg):
    out = defaultdict(list)
    for g in bg["landing"]:
        if not g["sink"].startswith("c16_"):
            continue
        for m in g["members"]:
            out["%s %s" % (g["sink"], m["sink_port"])].append(
                dict(id=member_id(g["sink"], m), lane=m.get("lane"), bound=int(m["bound_stages"]), bits=m["sink_bits"],
                     sink_part=g.get("sink_part"), src_part=g.get("src_part")))
    return out


def lagged_bg(bg, lanes):
    """bus groups as the bind head will report them: +cycles on every member riding a changed lane"""
    new = copy.deepcopy(bg)
    for g in new["landing"]:
        for m in g["members"]:
            d = lanes.get(m.get("lane"), 0)
            if d:
                m["bound_stages"] += d
                m["landed_stages"] += d
    return new


# ------------------------------------------------------------------------------------------------------------ depths
def table_pads(r8, extras):
    """member id -> (pad, bound, table index or -1) as bind.py merges them (extras authoritative, later wins);
    and the INNER edges: (sink leaf, port, source leaf, asbuilt) -> (landed, table index, member id)"""
    eff = {m["id"]: (int(m["pad"]), int(m["bound"]), -1) for m in r8["members"]}
    inner = {}
    for i, t in enumerate(extras):
        for m in t["members"]:
            if m["id"].startswith("INNER:"):
                inner[m["sink"], m["sink_port"], m["source"], int(m["asbuilt"])] = (int(m["landed"]), i, m["id"])
            else:
                eff[m["id"]] = (int(m["pad"]), int(m.get("bound", eff.get(m["id"], (0, 0, 0))[1])), i)
    return eff, inner


def depths(graph, members, r8, extras):
    """per edge: list of (bit range, depth) exactly as the binder realises the tables on bus groups `members`"""
    eff, inner = table_pads(r8, extras)
    out = {}
    for k, e in graph["edges"].items():
        ms = members.get(k)
        if e["cross"]:
            need(ms, "%s: crossing edge without bus-group members" % k)
            out[k] = [(tuple(map(tuple, m["bits"])), m["bound"] + (eff[m["id"]][0] if m["id"] in eff else 0)) for m in ms]
        else:
            w = inner.get((e["leaf"], e["port"], e["src"], e["asbuilt"]))
            if w is None:      # a member naming `leaf.port` as its source (candidate_inner form) never names a c16 edge
                out[k] = [(None, e["depth"])]
            else:
                out[k] = [(None, w[0])]
    return out


def word_depth(k, v):
    d = {x for _, x in v}
    need(len(d) == 1, "PARTIAL-WORD: %s: bits of one word land at %s" % (k, sorted(d)))
    return d.pop()


def inputs_of(graph, leaf, port, byleaf):
    """the input ports output `port` of `leaf` depends on in time"""
    ins = byleaf[leaf]
    if TILE.search(leaf):
        sel = ["tap"] if port == "t_out" else ["n_a", "n_b"]
    else:
        sel = sorted(ins)
        need(len(sel) == 1, "unsupported multi-input fabric station %s: %s" % (leaf, sel))
    return [p for p in sel if p in ins]


def index(graph):
    byleaf = defaultdict(dict)
    for e in graph["edges"].values():
        byleaf[e["leaf"]][e["port"]] = e
    return byleaf


HEAD = re.compile(r"dvs_(\w+)\.u_core\.u_sub\.u_xh(\d)")
# cluster index of each root name in record.qc_fabric_transport.slices[s].roots
ROOT_CLUSTER = {"Sfar": 0, "Snear": 1, "Nnear": 2, "Nfar": 3}


def external_sources(graph):
    leaves = {e["leaf"] for e in graph["edges"].values()}
    return sorted({(e["src"], e["sport"]) for e in graph["edges"].values() if e["src"] not in leaves})


def source_offsets(graph, regen):
    """regen = the bind's param_regen.json -> {"leaf port": edges added at that source over as-built}"""
    slices = ((regen.get("record") or {}).get("qc_fabric_transport") or {}).get("slices")
    need(slices, "SOURCE-OFFSET: param_regen.json has no record.qc_fabric_transport.slices")
    changed = {(c["inst"], c["param"]): c for c in regen.get("changed") or []}
    out = {}
    for src, sport in external_sources(graph):
        m = HEAD.fullmatch(src)
        need(m and sport in ("n_d", "s_d"), "SOURCE-OFFSET: %s.%s feeds c16 and has no known launch offset" % (src, sport))
        s, col, side = m.group(1), int(m.group(2)), sport[0].upper()
        pads = (slices.get(s) or {}).get("column_pads", {}).get(side)
        need(pads is not None and col < len(pads), "SOURCE-OFFSET: no column_pads %s for slice %s column %d" % (side, s, col))
        want = int(pads[col])
        c = changed.get((src, side + "_PAD"))
        if c is None:
            need(want == 0, "SOURCE-OFFSET: param_regen.json lacks the %s_PAD entry of %s (column_pads says %d)" % (side, src, want))
            out["%s %s" % (src, sport)] = 0
        else:
            need(int(c["bound"]) == want, "SOURCE-OFFSET: %s %s_PAD entry %s != column_pads %d" % (src, side, c["bound"], want))
            out["%s %s" % (src, sport)] = int(c["bound"]) - int(c["asbuilt"])
    return out


def record_roots(graph, sig, regen):
    """(agreeing, compared) of the model's cluster roots with the bind's own record (report only)"""
    got = roots(graph, sig)
    pairs = [(v, got.get("c16_%s_%d" % (s, ROOT_CLUSTER[k])))
             for s, r in regen["record"]["qc_fabric_transport"]["slices"].items()
             for k, v in (r.get("roots") or {}).items()]
    pairs = [p for p in pairs if p[1] is not None]
    return sum(a == b for a, b in pairs), len(pairs)


def arrivals(graph, shift):
    """longest-path arrival shift of every (leaf, output port); shift[edge key] = depth - as-built.  Sources outside
    c16 are the epoch (0); their launch offsets are in shift (shifts())."""
    byleaf = index(graph)
    memo, busy = {}, set()
    legs = {}

    def sig(leaf, port):
        if leaf not in byleaf:
            return 0
        k = (leaf, port)
        if k in memo:
            return memo[k]
        stack = [k]
        while stack:                                     # iterative: the forwarding chains are long
            lf, pt = stack[-1]
            if (lf, pt) in memo:
                stack.pop()
                continue
            deps = []
            for p in inputs_of(graph, lf, pt, byleaf):
                e = byleaf[lf][p]
                if e["src"] in byleaf and (e["src"], e["sport"]) not in memo:
                    deps.append((e["src"], e["sport"]))
            if deps:
                need((lf, pt) not in busy, "combinational timing cycle at %s.%s" % (lf, pt))
                busy.add((lf, pt))
                stack.extend(deps)
                continue
            vals = {}
            for p in inputs_of(graph, lf, pt, byleaf):
                e = byleaf[lf][p]
                vals[p] = (memo[e["src"], e["sport"]] if e["src"] in byleaf else 0) + shift["%s %s" % (lf, p)]
            memo[lf, pt] = max(vals.values(), default=0)
            if TILE.search(lf) and {"n_a", "n_b"} <= set(vals) and pt != "t_out":
                legs[lf] = vals
            stack.pop()
        return memo[k]
    for leaf in sorted(byleaf):
        if TILE.search(leaf) and {"n_a", "n_b"} <= set(byleaf[leaf]):
            sig(leaf, "n_y")
    return sig, legs


def roots(graph, sig):
    return {leaf.split(".")[0]: sig(leaf, "n_y") for leaf in sorted(index(graph))
            if leaf.endswith(ROOT_LEAF) and {"n_a", "n_b"} <= set(index(graph)[leaf])}


def shifts(graph, dep):
    """per edge: cycles over as-built, including the launch offset of a source outside c16"""
    off = graph["source_offsets"]
    return {k: word_depth(k, v) - graph["edges"][k]["asbuilt"]
            + off.get("%s %s" % (graph["edges"][k]["src"], graph["edges"][k]["sport"]), 0) for k, v in dep.items()}


def misaligned(legs):
    return sorted((n, v) for n, v in legs.items() if v["n_a"] != v["n_b"])


# ------------------------------------------------------------------------------------------------------------- solve
def solve_pads(graph, pre_shift):
    """minimum added cycles on the earlier leg of every node, in dependency order.  -> {edge key: add}"""
    byleaf = index(graph)
    add = {}
    sh = dict(pre_shift)
    for _ in range(len(byleaf)):
        sig, legs = arrivals(graph, sh)
        bad = misaligned(legs)
        if not bad:
            return add
        # pad only nodes whose own inputs have no misaligned node upstream (shallowest first)
        badset = {n for n, _ in bad}

        def clean(leaf, port, seen):
            if leaf not in byleaf or (leaf, port) in seen:
                return True
            seen.add((leaf, port))
            for p in inputs_of(graph, leaf, port, byleaf):
                e = byleaf[leaf][p]
                if TILE.search(e["src"]) and e["src"] in badset and e["sport"] != "t_out":
                    return False
                if not clean(e["src"], e["sport"], seen):
                    return False
            return True
        progressed = False
        for node, v in bad:
            if not clean(node, "n_y", set()):
                continue
            hi = max(v.values())
            for p, x in v.items():
                if x < hi:
                    k = "%s %s" % (node, p)
                    add[k] = add.get(k, 0) + hi - x
                    sh[k] += hi - x
                    progressed = True
        need(progressed, "phase solve does not converge (a leg feeds its own node)")
    raise ResolveError("phase solve does not converge")


def apply_adds(graph, add, members, r8_new, extras, home):
    """edit `extras` (list of table dicts): + add on the member(s) of each edge, bound re-based on `members`.
    home = index of the CB16 alignment table (new members go there).  -> changed table indexes"""
    eff, inner = table_pads(r8_new, extras)
    r8m = {m["id"]: m for m in r8_new["members"]}
    changed = set()

    def find(i, mid):
        return next(m for m in extras[i]["members"] if m["id"] == mid)
    bounds = {m["id"]: m["bound"] for v in members.values() for m in v}
    for i, t in enumerate(extras):          # what r8_refresh does in the gate: re-base bound / landed of listed members
        for m in t["members"]:
            b = bounds.get(m["id"])
            if b is not None and m.get("bound") != b:
                m["bound"], m["landed"] = b, b + int(m["pad"])
                changed.add(i)
    for k, a in sorted(add.items()):
        e = graph["edges"][k]
        if e["cross"]:
            for mm in members[k]:
                if mm["id"] in eff and eff[mm["id"]][2] >= 0:
                    i = eff[mm["id"]][2]
                    m = find(i, mm["id"])
                else:
                    i = home
                    need(mm["id"] in r8m, "%s: crossing member absent from the R8 table" % mm["id"])
                    m = dict(r8m[mm["id"]], tree_align=0, why="")
                    extras[i]["members"].append(m)
                m["pad"] = int(m["pad"]) + a
                m["bound"] = mm["bound"]
                m["landed"] = mm["bound"] + m["pad"]
                m["tree_align"] = int(m.get("tree_align", 0)) + a
                changed.add(i)
        else:
            w = inner.get((e["leaf"], e["port"], e["src"], e["asbuilt"]))
            if w:
                i = w[1]
                m = find(i, w[2])
                m["pad"] = int(m.get("pad", m["landed"] - m["asbuilt"])) + a
                m["landed"] = int(m["landed"]) + a
                m["tree_align"] = int(m.get("tree_align", 0)) + a
            else:
                i = home
                part = home_part(graph, members, e["leaf"])
                m = dict(id="INNER:%s:%s.%s<-%s@%d" % (part, e["leaf"], e["port"], e["src"], e["asbuilt"]),
                         sink=e["leaf"], sink_part=part, src_part=part, sink_port=e["port"], sink_bits=[],
                         source=e["src"], asbuilt=e["asbuilt"], bound=e["asbuilt"], pad=e["depth"] - e["asbuilt"] + a,
                         landed=e["depth"] + a, lane=None, tree_align=a,
                         why="CB16 phase re-solve: intra-partition leg")
                extras[i]["members"].append(m)
            changed.add(i)
    return changed


def strip_alignment(extras, home, r8):
    """copy of `extras` with every member of the CB16 table back at its un-aligned depth.  Refuses a member that is not
    a pure alignment pad (nothing else may be lost)."""
    new = copy.deepcopy(extras)
    r8m = {m["id"]: m for m in r8["members"]}
    for m in new[home]["members"]:
        a = m.get("tree_align")
        need(a is not None, "REPAIR: %s carries no tree_align (not a pure alignment member)" % m["id"])
        base = 0 if m["id"].startswith("INNER:") else r8m.get(m["id"], {}).get("pad")
        need(base is not None and int(m["pad"]) - int(a) == base,
             "REPAIR: %s pad %s - align %s is not the plain R8 pad %s" % (m["id"], m["pad"], a, base))
        m["pad"], m["tree_align"] = base, 0
        m["landed"] = (int(m["asbuilt"]) if m["id"].startswith("INNER:") else int(m.get("bound", 0))) + base
    return new


def home_part(graph, members, leaf):
    p = graph.get("part_of", {}).get(leaf)
    need(p, "no partition known for leaf %s (bind_names.json)" % leaf)
    return p


# ------------------------------------------------------------------------------------------------------------- netlist
def netlist(graph, dep, probes):
    """depth-model netlist (yosys write_json form) of the CB16 timing graph for exact_netlist: one register chain per
    edge (chain length = depth), one AND per node (a gate needs both inputs equally late), one output per cluster root,
    one probe output per changed lane (chain length = that lane's cycles)."""
    byleaf = index(graph)
    bit = [2]

    def new():
        bit[0] += 1
        return bit[0]
    clk = new()
    ports, cells, names = {"clk": dict(direction="input", bits=[clk])}, {}, {}

    def inp(n):
        if n not in ports:
            ports[n] = dict(direction="input", bits=[new()])
        return ports[n]["bits"][0]

    def chain(name, src, n):
        b = src
        for i in range(n):
            q = new()
            cells["$ff$%s.p[%d]" % (name, i)] = dict(type="$_DFF_P_", parameters={},
                                                      port_directions=dict(C="input", D="input", Q="output"),
                                                      connections=dict(C=[clk], D=[b], Q=[q]))
            names["%s.p[%d]" % (name, i)] = dict(hide_name=0, bits=[q])
            b = q
        return b
    memo = {}

    def out(leaf, port):
        """bit carrying output `port` of `leaf`, built iteratively"""
        stack = [(leaf, port)]
        while stack:
            lf, pt = stack[-1]
            if (lf, pt) in memo:
                stack.pop()
                continue
            if lf not in byleaf:
                memo[lf, pt] = inp("src:%s.%s" % (lf, pt))
                stack.pop()
                continue
            ins = inputs_of(graph, lf, pt, byleaf)
            deps = [(byleaf[lf][p]["src"], byleaf[lf][p]["sport"]) for p in ins]
            deps = [d for d in deps if d not in memo]
            if deps:
                stack.extend(deps)
                continue
            legs = []
            for p in ins:
                k = "%s %s" % (lf, p)
                if k + "#end" not in memo:
                    e = byleaf[lf][p]
                    memo[k + "#end"] = chain("e:%s.%s" % (lf, p), memo[e["src"], e["sport"]], word_depth(k, dep[k]))
                legs.append(memo[k + "#end"])
            if not legs:
                v = inp("src:%s.%s" % (lf, pt))
            elif len(legs) == 1:
                v = legs[0]
            else:
                v = new()
                cells["$and$%s.%s" % (lf, pt)] = dict(type="$_AND_", parameters={},
                                                      port_directions=dict(A="input", B="input", Y="output"),
                                                      connections=dict(A=[legs[0]], B=[legs[1]], Y=[v]))
            memo[lf, pt] = v
            stack.pop()
        return memo[leaf, port]
    for leaf in sorted(byleaf):
        if leaf.endswith(ROOT_LEAF) and {"n_a", "n_b"} <= set(byleaf[leaf]):
            ports["root_%s" % leaf.split(".")[0]] = dict(direction="output", bits=[out(leaf, "n_y")])
    for name, n in sorted(probes.items()):
        ports["probe_%s" % name] = dict(direction="output", bits=[chain("probe:%s" % name, inp("pin_%s" % name), n)])
    for n, p in ports.items():
        names[n] = dict(hide_name=0, bits=p["bits"])
    return dict(modules=dict(cb16=dict(attributes=dict(top=1), ports=ports, cells=cells, netnames=names)))


# --------------------------------------------------------------------------------------------------------------- main
def tools_path(tree):
    for p in (Path.cwd() / "tools/die_plan", HERE, Path(tree) / "tools/die_plan"):
        if p.is_dir() and str(p) not in sys.path:
            sys.path.append(str(p))


def derive_r8(raw, bg, old, table_path, tree):
    import land_r8_derive as DR
    import r8_refresh as RR
    text, _ = DR.derive(raw, bg, DR.options(old))
    pre, extra, why = RR.pin_policy(table_path, str(tree))
    need(not why, why)
    if pre:
        text = DR.pinned(text, pre, int(extra))
    return json.loads(text)


def lane_cycles(raw, entries):
    """changed lanes of the plan row (rows_autoloop_lane) -> {lane id: added cycles}; raw is edited"""
    import rows_autoloop_lane as R
    rep = R.apply(raw, entries)
    return {i: v["after"] - v["before"] for i, v in rep["lanes"].items()}, rep


def lane_name(scope):
    return re.sub(r"[^A-Za-z0-9_]", "_", scope)


def load_base(a, tree, ab):
    """the base bind's graph + bus groups + tables; the depth model must reproduce the bound netlist"""
    path = lambda r: Path(r) if os.path.isabs(r) else tree / r
    bind = Path(a.bind)
    bg = load_json(bind / "bus_groups.json")
    if a.graph and os.path.exists(a.graph):
        graph = load_json(a.graph)
    else:
        graph = build_graph(BF.load(bind / "bind_sinks.json"), bg)
        names = load_json(bind / "bind_names.json")
        graph["part_of"] = {leaf: k.split(".", 1)[0] for k, leaf in names.items() if leaf.startswith("c16_")}
    need((bind / "param_regen.json").exists(), "SOURCE-OFFSET: %s/param_regen.json is absent" % bind)
    graph["source_offsets"] = source_offsets(graph, load_json(bind / "param_regen.json"))
    rels = list(ab.get("land_r8_extra") or [])
    r8_old = load_json(path(ab["land_r8"]))
    extras = [load_json(path(r)) for r in rels]
    home = next((i for i, t in enumerate(extras) if t.get("kind") == "cb16_tree_align_pads"), None)
    need(home is not None, "no land_r8_extra table of kind cb16_tree_align_pads in %s" % a.asbuilt)
    mem = edge_members(bg)
    dep = depths(graph, mem, r8_old, extras)
    wrong = [k for k, v in dep.items() if any(d != graph["edges"][k]["depth"] for _, d in v)]
    need(not wrong, "BASE-MODEL: tables do not reproduce the base bind depth on %d edge(s), e.g. %s" % (len(wrong), wrong[:3]))
    return bg, graph, r8_old, extras, home, mem, dep


def strap_what_if(bind, graph, dep, spec):
    """`LEAF.PORT=N`: depth of that leg with its strap_r8pad_<tile>_<port>[_in] set to N instead of the bound value"""
    m = re.fullmatch(r"(c16_\w+)\.(u_t_\d_\d)\.(\w+)=(\d+)", spec)
    need(m, "--strap wants c16_X_n.u_t_c_r.port=N, got %r" % spec)
    cl, tile, port, new = m.group(1), m.group(2), m.group(3), int(m.group(4))
    part = graph["part_of"].get("%s.%s" % (cl, tile))
    top = next(Path(bind, "rtl").glob("*_bound_top.sv")).read_text()
    inst = re.search(r"^\s*[A-Za-z]\w*\s+(?:#\([^;]*?\)\s*)?%s\s*\(" % part, top, re.M)
    need(inst, "--strap: partition of %s.%s not in the bound top" % (cl, tile))
    body = top[inst.start():top.find("\n    );", inst.end())]
    s = re.search(r"\.strap_r8pad_%s_%s(?:_in)?\(\s*\d+'b([01]+)\s*\)" % (tile, port), body)
    need(s, "--strap: %s has no strap_r8pad on %s.%s" % (part, tile, port))
    k = "%s.%s %s" % (cl, tile, port)
    dep[k] = [(b, x + new - int(s.group(1), 2)) for b, x in dep[k]]
    return "%s %s strap %d -> %d" % (part, k, int(s.group(1), 2), new)


def audit(a):
    tree = Path(a.tree)
    tools_path(tree)
    ab = load_json(a.asbuilt if os.path.isabs(a.asbuilt) else tree / a.asbuilt)
    bg, graph, r8_old, extras, home, mem, dep = load_base(a, tree, ab)
    for spec in a.strap or []:
        print("what-if: " + strap_what_if(a.bind, graph, dep, spec))
    sig, legs = arrivals(graph, shifts(graph, dep))
    bad = misaligned(legs)
    ok, n = record_roots(graph, sig, load_json(Path(a.bind) / "param_regen.json"))
    print("  cluster roots agree with the bind's qc_fabric_transport record: %d of %d; %d column source offset(s), %d non-zero"
          % (ok, n, len(graph["source_offsets"]), sum(1 for v in graph["source_offsets"].values() if v)))
    for n, v in bad[:8]:
        print("  %s %s" % (n, v))
    print("%s %d of %d two-leg nodes have legs on different edges (bound netlist depth model: %d edges)"
          % ("FAIL" if bad else "PASS", len(bad), len(legs), len(graph["edges"])))
    return 1 if bad else 0


def write_into_tree(src, target):
    """replace a table of the caller's private tree fork (new inode; through a launch-tree symlink; never a sealed tree)"""
    import tree_write_guard as TWG
    real = Path(os.path.realpath(target))
    why = TWG.refusal(real, TWG.root_for(real, None))
    need(not why, "IN-PLACE refused: %s" % why)
    tmp = real.with_name(real.name + ".cb16.tmp")
    shutil.copyfile(src, tmp)
    os.replace(tmp, real)


def regen(a):
    tree, out = Path(a.tree), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ab = load_json(a.asbuilt if os.path.isabs(a.asbuilt) else tree / a.asbuilt)
    rel_r8 = ab["land_r8"]
    rels = list(ab.get("land_r8_extra") or [])
    path = lambda r: Path(r) if os.path.isabs(r) else tree / r
    for r in rels:
        dst = out / "tables" / r.lstrip("/")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path(r), dst)
    table = load_json(a.lag) if a.lag and os.path.exists(a.lag) else dict(die="QC", entries=[])
    need(table.get("die") == "QC", "lag table is for die %s" % table.get("die"))
    entries = list(table.get("entries") or [])
    rep = dict(schema="opentallas.qc.cb16_resolve.v1", lag=entries, lanes={}, adds={}, root_added={}, changed_tables=[],
               extra_tables=rels, land_r8=rel_r8, verdict="UNCHANGED")

    def done():
        (out / "resolve.json").write_text(json.dumps(rep, indent=1, sort_keys=True) + "\n")
        print("qc_cb16_resolve: %s, %d lane(s), %d compensated edge(s), root added %s -> %s"
              % (rep["verdict"], len(rep["lanes"]), len(rep["adds"]),
                 sorted(set(rep["root_added"].values())) or [0], out))
        return 0
    if not entries:
        return done()
    tools_path(tree)
    raw = load_json(a.plan if os.path.isabs(a.plan) else tree / a.plan)
    types = set(raw["partition_types"])
    entries = [e for e in entries if e["type"] in types]
    if not entries:
        return done()
    bind = Path(a.bind)
    bg, graph, r8_old, extras, home, mem_old, dep_live = load_base(a, tree, ab)
    _, legs_live = arrivals(graph, shifts(graph, dep_live))
    rep["base_misaligned_nodes"] = len(misaligned(legs_live))
    need(not rep["base_misaligned_nodes"] or a.repair_base,
         "BASE-INCOHERENT: %d of %d two-leg nodes of the base bind are not on one edge (stale CB16 table %s), e.g. %s; "
         "a lag cannot be solved on it without --repair-base" % (rep["base_misaligned_nodes"], len(legs_live),
                                                                 rels[home], misaligned(legs_live)[:2]))
    r8_same = derive_r8(raw, bg, r8_old, path(rel_r8), tree)
    pads = lambda t: {m["id"]: (m["pad"], m["bound"]) for m in t["members"]}
    need(pads(r8_same) == pads(r8_old), "BASE-R8: the R8 derivation of the base bus groups differs from %s on %d member(s)"
         % (rel_r8, sum(pads(r8_same).get(k) != v for k, v in pads(r8_old).items())))
    # reference = the base die; with --repair-base on an incoherent base, the base re-solved from scratch
    ref = extras
    repaired = bool(rep["base_misaligned_nodes"])
    if repaired:
        ref = strip_alignment(extras, home, r8_old)
        add0 = solve_pads(graph, shifts(graph, depths(graph, mem_old, r8_old, ref)))
        apply_adds(graph, add0, mem_old, r8_old, ref, home)
    dep_old = depths(graph, mem_old, r8_old, ref)
    sig_old, legs_old = arrivals(graph, shifts(graph, dep_old))
    need(not misaligned(legs_old), "SOLVE: reference still incoherent %s" % misaligned(legs_old)[:4])
    if repaired:
        sig_live, _ = arrivals(graph, shifts(graph, dep_live))
        live, fixed = roots(graph, sig_live), roots(graph, sig_old)
        rep["base_repair"] = dict(edges_changed={k: word_depth(k, dep_old[k]) - word_depth(k, dep_live[k])
                                                 for k in dep_old if word_depth(k, dep_old[k]) != word_depth(k, dep_live[k])},
                                  root_added={c: fixed[c] - live[c] for c in sorted(live)})
    lanes, row = lane_cycles(raw, entries)
    rep["lanes"] = lanes
    rep["row_skipped"] = row.get("skipped", [])
    if not lanes:
        return done()
    bg_new = lagged_bg(bg, lanes)
    r8_new = derive_r8(raw, bg_new, r8_old, path(rel_r8), tree)
    mem_new = edge_members(bg_new)
    old = shifts(graph, dep_old)
    pre = shifts(graph, depths(graph, mem_new, r8_new, ref))
    add = solve_pads(graph, pre)
    new_extras = copy.deepcopy(ref)
    apply_adds(graph, add, mem_new, r8_new, new_extras, home)
    for i, t in enumerate(new_extras):
        if t["members"] == extras[i]["members"]:
            continue
        t["cb16_resolve"] = dict(lag=[e["request"] for e in entries], base_table_sha=sha(path(rels[i])),
                                 compensated_edges=len(add), base_repaired=repaired)
        dst = out / "tables" / rels[i].lstrip("/")
        dst.write_text(json.dumps(t, indent=1) + "\n")
        rep["changed_tables"].append(rels[i])
        if a.in_place:
            write_into_tree(dst, path(rels[i]))
    dep_new = depths(graph, mem_new, r8_new, new_extras)
    sig_new, legs_new = arrivals(graph, shifts(graph, dep_new))
    need(not misaligned(legs_new), "SOLVE: tree still incoherent %s" % misaligned(legs_new)[:4])
    r_old, r_new = roots(graph, sig_old), roots(graph, sig_new)
    rep["root_added"] = {c: r_new[c] - r_old[c] for c in sorted(r_old)}
    # the die-level calendar consumers of the cluster roots (SU result stations): no automatic one exists; listed
    rep["root_calendar_open"] = sorted(
        "%s.%s <- %s +%d" % (c["sink"], c["port"], c["source"].split(".")[0], rep["root_added"][c["source"].split(".")[0]])
        for c in graph.get("root_consumers", []) if rep["root_added"].get(c["source"].split(".")[0]))
    # partitions whose wrapper pads changed (their types must be rebuilt)
    ptype = {p["name"]: p["type"] for p in raw.get("partitions", [])}
    old_m = {m["id"]: m for t in extras for m in t["members"]}
    parts = {m.get("sink_part") for t in new_extras for m in t["members"]       # other tables may carry no `pad` key
             if m["id"] not in old_m or old_m[m["id"]].get("pad") != m.get("pad")}
    rep["types_pads_changed"] = sorted({ptype[p] for p in parts if p in ptype})
    rep["adds"] = add
    rep["edges_lagged"] = sorted(k for k in pre if pre[k] != old[k])
    rep["pad_flops_added"] = sum(v * graph["edges"][k]["bits"] for k, v in add.items())
    po, pn = pads(r8_old), pads(r8_new)
    rep["r8_main_pad_changes"] = sorted(k for k in pn if k in po and pn[k][0] != po[k][0])[:200]
    rep["verdict"] = "RESOLVED"
    rep["inputs"] = dict(bus_groups=sha(bind / "bus_groups.json"), land_r8=sha(path(rel_r8)))
    # bench inputs: everything the independent check needs
    (out / "graph.json").write_text(json.dumps(graph, separators=(",", ":")) + "\n")
    cbids = {m["id"] for v in mem_old.values() for m in v}
    slim = lambda t: dict(members=[m for m in t["members"] if m["id"] in cbids])
    bench = dict(schema="opentallas.qc.cb16_bench.v1", members_old=mem_old, members_new=mem_new, r8_old=slim(r8_old),
                 r8_new=slim(r8_new), rels=rels, home=home, lanes=lanes,
                 ref_extras=[dict(members=t["members"]) for t in ref])
    (out / "depths.json").write_text(json.dumps(bench, separators=(",", ":")) + "\n")
    # consumer views + depth-model netlists
    import rows_autoloop_lane as R
    scopes = {}
    for e in entries:
        s = e["scope"].split(":")
        if s[0] == "lane":
            ids = [i for i in R.dst_lanes(raw, s[1], s[2]) if i in lanes]
            scopes[e["scope"]] = dict(lanes=ids, delta=e["delta_cycles"])
            for side, mm in (("off", mem_old), ("on", mem_new)):
                v = {m["id"]: m["bound"] for ms in mm.values() for m in ms if m["lane"] in set(ids)}
                (out / ("view_%s_%s.json" % (lane_name(e["scope"]), side))).write_text(
                    json.dumps(dict(bound=v), indent=0, sort_keys=True) + "\n")
    rep["scopes"] = scopes
    for side, v in (("off", r_old), ("on", r_new)):
        (out / ("view_root_%s.json" % side)).write_text(json.dumps(v, indent=0, sort_keys=True) + "\n")
    probes_on = {lane_name(s): v["delta"] for s, v in scopes.items()}
    for side, dep, pr in (("off", dep_old, {k: 0 for k in probes_on}), ("on", dep_new, probes_on)):
        (out / ("%s.json" % side)).write_text(json.dumps(netlist(graph, dep, pr), separators=(",", ":")) + "\n")
    return done()


# --------------------------------------------------------------------------------------------------------------- check
def judge(graph, bench, extras, claim_root, claim_lanes, mem_new=None, mem_over=None):
    """independent of the solver's `add`: rebuild depths from the tables, test coherence, root shift, edge floors.
    -> list of failures"""
    mem_new = mem_new or bench["members_new"]
    bad = []
    try:
        d0 = depths(graph, bench["members_old"], bench["r8_old"], bench["ref_extras"])
        d1 = depths(graph, mem_new, bench["r8_new"], extras)
        if mem_over:
            for k, v in mem_over.items():
                d1[k] = v
        s0, s1 = shifts(graph, d0), shifts(graph, d1)
        sig0, legs0 = arrivals(graph, s0)
        sig1, legs = arrivals(graph, s1)
    except ResolveError as e:
        return [str(e)]
    for n, v in misaligned(legs0):
        bad.append("reference node %s legs %s" % (n, v))
    for n, v in misaligned(legs):
        bad.append("node %s legs %s" % (n, v))
    r0, r1 = roots(graph, sig0), roots(graph, sig1)
    for c in sorted(r0):
        if r1[c] - r0[c] != claim_root.get(c, 0):
            bad.append("root %s moved %+d, claimed %+d" % (c, r1[c] - r0[c], claim_root.get(c, 0)))
    for k, v in mem_new.items():             # every word of a lagged lane carries exactly the lane's cycles
        for m in v:
            old = next(x for x in bench["members_old"][k] if x["id"] == m["id"])
            want = claim_lanes.get(m["lane"], 0)
            if m["bound"] - old["bound"] != want:
                bad.append("%s: lane %s bound moved %+d, lag says %+d" % (k, m["lane"], m["bound"] - old["bound"], want))
    for k in s0:
        if s1[k] < s0[k] and not graph["edges"][k]["cross"]:
            bad.append("%s: intra leg got shorter" % k)
    return bad


def mutants(name, graph, bench, extras, rep, tables_on):
    """-> yields (variant label, kwargs for judge)"""
    if name == "stale-phase-table":
        yield "reference tables with the lagged lanes", dict(extras=bench["ref_extras"])
        return
    adds = rep["adds"]
    d1 = depths(graph, bench["members_new"], bench["r8_new"], extras)
    if name == "one-leg-not-shifted":                    # drop ONE compensated leg, every one in turn
        for k, a in sorted(adds.items()):
            yield k, dict(extras=extras, mem_over={k: [(b, x - a) for b, x in d1[k]]})
    elif name == "one-lane-missed":
        for lane in sorted(rep["lanes"]):
            mm = copy.deepcopy(bench["members_new"])
            hit = False
            for v in mm.values():
                for m in v:
                    if m["lane"] == lane:
                        m["bound"] -= rep["lanes"][lane]
                        hit = True
            if hit:
                yield lane, dict(extras=extras, mem_new=mm)
    elif name == HALF:                                   # half of one word keeps the old depth, every changed word in turn
        for k in sorted(set(adds) | set(rep["edges_lagged"])):
            dlt = adds.get(k) or rep["lanes_on_edge"][k]
            w = graph["edges"][k]["bits"]
            b, x = d1[k][0]
            yield k, dict(extras=extras, mem_over={k: [(((0, w // 2 - 1),), x), (((w // 2, w - 1),), x - dlt)]})
    else:
        raise ResolveError("unknown mutation %s" % name)


def check(a):
    d = Path(a.dir)
    rep = load_json(d / "resolve.json")
    if rep["verdict"] == "UNCHANGED" and not rep["lanes"]:
        print("PASS nothing re-solved (empty lag)")
        return 0
    graph, bench = load_json(d / "graph.json"), load_json(d / "depths.json")
    extras = [load_json(d / "tables" / r.lstrip("/")) for r in bench["rels"]]
    rep["lanes_on_edge"] = {k: next((rep["lanes"][m["lane"]] for m in bench["members_new"].get(k, []) if m["lane"] in rep["lanes"]), 0)
                            for k in rep["edges_lagged"]}
    kw = dict(claim_root=rep["root_added"], claim_lanes=rep["lanes"])
    if a.side == "ref":                      # the reference tables on the base lanes: coherent, nothing moved
        bad = judge(graph, bench, bench["ref_extras"], {}, {}, mem_new=bench["members_old"])
        for b in bad[:8]:
            print("  " + b)
        print("%s reference, %d failure(s)" % ("FAIL" if bad else "PASS", len(bad)))
        return 1 if bad else 0
    if not a.mutate:
        bad = judge(graph, bench, extras, **kw)
        for b in bad[:8]:
            print("  " + b)
        print("%s %d edge(s), %d compensated, %d failure(s)" % ("FAIL" if bad else "PASS", len(graph["edges"]), len(rep["adds"]), len(bad)))
        return 1 if bad else 0
    n, blind = 0, []
    for label, m in mutants(a.mutate, graph, bench, extras, rep, None):
        n += 1
        if not judge(graph, bench, **dict(kw, **m)):
            blind.append(label)
    if not n:
        print("BLIND %s: no variant exists" % a.mutate)
        return 0
    if blind:
        print("BLIND %s: %d of %d variant(s) pass, e.g. %s" % (a.mutate, len(blind), n, blind[:4]))
        return 0
    print("FAIL %s: all %d variant(s) rejected" % (a.mutate, n))
    return 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("regen")
    for x in ("bind", "tree", "asbuilt", "plan", "out"):
        r.add_argument("--" + x, required=True)
    r.add_argument("--lag"); r.add_argument("--graph"); r.add_argument("--in-place", action="store_true")
    r.add_argument("--repair-base", action="store_true")
    q = sub.add_parser("audit")
    for x in ("bind", "tree", "asbuilt"):
        q.add_argument("--" + x, required=True)
    q.add_argument("--graph")
    q.add_argument("--strap", action="append")
    c = sub.add_parser("check")
    c.add_argument("--dir", required=True)
    c.add_argument("--side", choices=("ref", "on"), default="on")
    c.add_argument("--mutate", choices=("stale-phase-table", "one-leg-not-shifted", "one-lane-missed", HALF))
    a = ap.parse_args(argv)
    try:
        return {"regen": regen, "check": check, "audit": audit}[a.cmd](a)
    except ResolveError as e:
        print("REFUSED %s" % e)
        return 3


if __name__ == "__main__":
    sys.exit(main())
