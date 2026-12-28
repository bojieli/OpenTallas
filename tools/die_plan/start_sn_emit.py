#!/usr/bin/env python3
"""t_sn START body (S81, START with one synchronizer chain per start group): die-level RTL from the START step table.

  emit   TREE.tsv RANGE.tsv --out DIR [--bind BIND.json] [--fault NAME]
         DIR/start_stages.sv    module ot_die_start_stages: rst_raw_n, one clock port per node site, one pst_<block> output
         DIR/start_stages.json  every flop, delay chain, clock port and site, for placement and die clock taps
  check  TREE.tsv RANGE.tsv DIR/start_stages.sv [--gate RINGS.tsv GROUPS.tsv OUT.tsv]
         read the tree back from the netlist text, compare it with the table and (--gate) run start_sn_gate on it

Table meaning (START-rlc1 st.tsv / st.range.tsv):
  root row      die root counter ot_dp_landing_root #(SETTLE)
  node rows     one die flop on the node's clock tap (step exact) or a two-flop synchronizer (step SYNC), on the rising or
                falling edge (column edge); "x" and "x!f" are two nodes on one tap
  block rows    no die flop: the block's own first START flop captures.  The parent node drives the block's cland_tstart_in
                through extra_regs more flops (range table) on the parent's clock and edge, then the delay chain
  delay_cells   HB1xp67 before one BUFx24, per edge of the tree
Reset: only the root takes rst_raw_n.  A reset wave runs beside START through the same steps (same flops, edges and delay
chains, so the same timing); each node's data flop is cleared synchronously by its own wave output.  START leaves the root
SETTLE cycles after the release, so every node is released about SETTLE cycles before START reaches it.  rst_raw_n must
stay low for longer than the deepest chain (wave flops have no reset).

bind JSON (all optional): {"settle": N, "clock_port": {node_site: port}, "block_net": {block: net}}
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = "ot_start_sn/1"
ROOT_SETTLE = 3831      # root_settle_cycles of the landing table this tree serves
FAULTS = ("block_late", "block_early", "sync_in_group", "wrong_edge", "reset_late")


class StartSnError(ValueError):
    pass


def rows(path):
    with open(path) as f:
        return list(csv.DictReader((l for l in f if l[0] != "#"), delimiter="\t"))


def block_of(node):
    if not node.startswith("t_") or "__clk" not in node:
        raise StartSnError(f"block row without a clock tap name: {node}")
    return node[2:node.rfind("__clk")]


def sv(name):
    return re.sub(r"[^A-Za-z0-9_]", "_", name.replace("!f", "_f"))


def site_of(node):
    return node[:-2] if node.endswith("!f") else node


def default_port(site):
    return sv(site) if site.startswith("t_sn_") and site.endswith("__clk") else f"t_sn_{sv(site)}__clk"


def load(tree_tsv, range_tsv, bind=None):
    """-> model dict: root, nodes (name -> row, pruned to the block paths), blocks (name -> dict)"""
    bind = bind or {}
    H = rows(tree_tsv)
    D = {}
    for r in H:
        if r["node"] in D:
            raise StartSnError(f"node twice: {r['node']}")
        D[r["node"]] = r
    roots = [r["node"] for r in H if r["step"] == "root"]
    if len(roots) != 1:
        raise StartSnError(f"one root row needed, found {roots}")
    R = {r["block"]: r for r in rows(range_tsv)}
    B = {}
    for r in H:
        if r["kind"] == "block":
            b = block_of(r["node"])
            if b in B:
                raise StartSnError(f"block twice: {b}")
            if r["step"] != "exact" or r["edge"] != "rise":
                raise StartSnError(f"block row must be an exact rising step: {r['node']}")
            B[b] = r
    if set(B) != set(R):
        raise StartSnError(f"tree and range tables name different blocks: {sorted(set(B) ^ set(R))[:6]}")
    keep, blocks = set(), {}
    for b, r in sorted(B.items()):
        path, n = [], r["parent"]
        while True:
            if n not in D:
                raise StartSnError(f"block {b}: parent {n} is not in the table")
            if n in path:
                raise StartSnError(f"block {b}: loop at {n}")
            if D[n]["kind"] == "block":
                raise StartSnError(f"block {b}: a block row is a parent: {n}")
            path.append(n)
            if n == roots[0]:
                break
            n = D[n]["parent"]
        keep.update(path)
        cyc = 1 + int(r["extra_cycles"]) + sum(2 if D[k]["step"] == "SYNC" else 1 + int(D[k]["extra_cycles"])
                                               for k in path[:-1])
        if cyc != int(r["cycle_min"]) or cyc != int(R[b]["tree_cycles"]):
            raise StartSnError(f"block {b}: steps sum to {cyc}, tables say {r['cycle_min']} / {R[b]['tree_cycles']}")
        extra = int(R[b]["extra_regs"])
        if extra < 0:
            raise StartSnError(f"block {b}: negative extra_regs")
        blocks[b] = dict(row=r, parent=r["parent"], path=path[::-1], extra=extra, cycle=cyc,
                         syncs=sum(D[k]["step"] == "SYNC" for k in path), group=R[b]["group"],
                         rel=int(R[b]["rel_start_cycle"]), delay=int(r["delay_cells"]),
                         net=(bind.get("block_net") or {}).get(b, f"pst_{sv(b)}"))
    ids, ports, sites = {}, {}, {}
    for n in keep:
        i = sv(n)
        if i in ids.values():
            raise StartSnError(f"two nodes give the name {i}")
        ids[n] = i
        s = site_of(n)
        p = (bind.get("clock_port") or {}).get(s, default_port(s))
        if sites.setdefault(p, s) != s:
            raise StartSnError(f"two sites on one clock port {p}: {sites[p]}, {s}")
        ports[n] = p
    if len({v["net"] for v in blocks.values()}) != len(blocks):
        raise StartSnError("two blocks on one net")
    depth = {roots[0]: 0}
    order = [roots[0]]
    kids = {}
    for n in sorted(keep):
        if n != roots[0]:
            kids.setdefault(D[n]["parent"], []).append(n)
    for n in order:
        for c in kids.get(n, []):
            depth[c] = depth[n] + 1
            order.append(c)
    return dict(root=roots[0], nodes={n: D[n] for n in order}, blocks=blocks, ids=ids, ports=ports,
                pruned=sorted(n for n, r in D.items() if n not in keep and r["kind"] != "block"),
                settle=int(bind.get("settle", ROOT_SETTLE)), all_rows=D)


def inject(M, fault):
    """planted faults for the bench / gate controls"""
    B, N = M["blocks"], M["nodes"]
    shared = [b for b in sorted(B) if sum(v["group"] == B[b]["group"] for v in B.values()) > 1]
    if fault == "block_late":
        B[shared[0]]["extra"] += 1
    elif fault == "block_early":
        b = next(b for b in shared if B[b]["extra"] > 0)
        B[b]["extra"] -= 1
    elif fault == "sync_in_group":
        n = next(B[b]["parent"] for b in shared if N[B[b]["parent"]]["kind"] == "group")
        N[n] = dict(N[n], step="SYNC")
    elif fault == "wrong_edge":
        n = next(B[b]["parent"] for b in shared if N[B[b]["parent"]]["edge"] == "rise")
        N[n] = dict(N[n], edge="fall")
    elif fault == "reset_late":
        M["reset_late_node"] = B[shared[0]]["parent"]
    elif fault:
        raise StartSnError(f"unknown fault {fault}")


HEADER = """// GENERATED by tools/die_plan/start_sn_emit.py ({schema}); do not edit.
// table {tree} range {rng}
"""

LIB = """
// one delay chain (delay_cells x HB1xp67, then one BUFx24); SIM_PS is the bench's wire delay
(* keep_hierarchy *) module ot_die_start_dly #(parameter integer N = 0, parameter integer SIM_PS = 0) (
    input wire a, output wire y);
`ifdef SYNTHESIS
    wire [N:0] t;
    assign t[0] = a;
    for (genvar i = 0; i < N; i = i + 1) begin : g_d
        (* keep = "true" *) HB1xp67_ASAP7_75t_R u_d (.A(t[i]), .Y(t[i+1]));
    end
    (* keep = "true" *) BUFx24_ASAP7_75t_R u_b (.A(t[N]), .Y(y));
`else
    assign #(SIM_PS) y = a;
`endif
endmodule

// reset-wave flop (no reset: the wave itself)
(* keep_hierarchy *) module ot_die_start_ff #(parameter bit FALL = 0) (input wire clk, input wire d, output reg q);
    if (FALL) begin : g_f
        always @(negedge clk) q <= d;
    end else begin : g_r
        always @(posedge clk) q <= d;
    end
endmodule

// START flop, cleared synchronously by the node's reset-wave output
(* keep_hierarchy *) module ot_die_start_ffr #(parameter bit FALL = 0) (
    input wire clk, input wire rst_raw_n, input wire d, output reg q);
    if (FALL) begin : g_f
        always @(negedge clk) if (!rst_raw_n) q <= 1'b0; else q <= d;
    end else begin : g_r
        always @(posedge clk) if (!rst_raw_n) q <= 1'b0; else q <= d;
    end
endmodule

// two-flop synchronizer of a SYNC step (false path to s0.D only).  LATE (simulation only) adds the one cycle by which
// the capture of an asynchronous arrival is uncertain.
(* keep_hierarchy *) module ot_die_start_sync2 #(parameter bit FALL = 0, parameter bit LATE = 0) (
    input wire clk, input wire rst_raw_n, input wire d, output wire q);
    (* async_reg = "true", keep = "true" *) reg s0, s1;
    wire c = FALL ? ~clk : clk;
    wire din;
`ifdef SYNTHESIS
    assign din = d;
    if (FALL) begin : g_f
        always @(negedge clk) if (!rst_raw_n) begin s0 <= 1'b0; s1 <= 1'b0; end else begin s0 <= din; s1 <= s0; end
    end else begin : g_r
        always @(posedge clk) if (!rst_raw_n) begin s0 <= 1'b0; s1 <= 1'b0; end else begin s0 <= din; s1 <= s0; end
    end
`else
    reg dl;
    always @(posedge c) dl <= d;
    assign din = LATE ? dl : d;
    always @(posedge c) if (!rst_raw_n) begin s0 <= 1'b0; s1 <= 1'b0; end else begin s0 <= din; s1 <= s0; end
`endif
    assign q = s1;
endmodule
"""


def render(M, tree_sha="?", range_sha="?"):
    N, B, ids, ports, root = M["nodes"], M["blocks"], M["ids"], M["ports"], M["root"]
    clocks = sorted(set(ports.values()))
    nets = [B[b]["net"] for b in sorted(B)]
    pl = ["    input  wire rst_raw_n"] + [f"    input  wire {c}" for c in clocks] + [f"    output wire {n}" for n in nets]
    out = [HEADER.format(schema=SCHEMA, tree=tree_sha, rng=range_sha), "module ot_die_start_stages (", ",\n".join(pl), ");"]
    man_nodes, man_blocks = [], []
    for n, r in N.items():
        i = ids[n]
        out.append(f"    wire q_{i}, rr_{i};")
    for n, r in N.items():
        i, clk, fall = ids[n], ports[n], int(r["edge"] == "fall")
        rec = dict(node=n, id=i, kind=r["kind"], group=r["group"], step=r["step"], edge=r["edge"], clock_port=clk,
                   site=site_of(n), x_um=float(r["x_um"]), y_um=float(r["y_um"]))
        if n == root:
            out.append(f"    wire start_d_{i};")
            out.append(f"    assign rr_{i} = rst_raw_n;")
            out.append(f"    ot_dp_landing_root #(.SETTLE({M['settle']})) u_st_{i} (.clk({clk}), "
                       f".rst_raw_n(rst_raw_n), .start(q_{i}), .start_d(start_d_{i}));")
            rec.update(parent=None, delay_cells=0, flops=[f"u_st_{i}"])
        else:
            p = ids[r["parent"]]
            d = 0 if r["delay_cells"] == "-" else int(r["delay_cells"])
            out.append(f"    wire d_{i}, rd_{i};")
            out.append(f"    ot_die_start_dly #(.N({d})) u_dly_{i} (.a(q_{p}), .y(d_{i}));")
            out.append(f"    ot_die_start_dly #(.N({d})) u_rdly_{i} (.a(rr_{p}), .y(rd_{i}));")
            late = M.get("reset_late_node") == n
            wave = f"rr_{i}"
            if r["step"] == "SYNC":
                out.append(f"    ot_die_start_sync2 #(.FALL({fall})) u_rw_{i} (.clk({clk}), .rst_raw_n(1'b1), "
                           f".d(rd_{i}), .q({wave}));")
                clr = wave
            else:
                out.append(f"    ot_die_start_ff #(.FALL({fall})) u_rw_{i} (.clk({clk}), .d(rd_{i}), .q({wave}));")
                clr = wave
            if late:     # planted fault: this node's clear comes SETTLE + 40 cycles late
                k = M["settle"] + 40
                out.append(f"    reg [{k - 1}:0] late_{i}; always @(posedge {clk}) late_{i} <= {{late_{i}[{k - 2}:0], {wave}}};")
                clr = f"late_{i}[{k - 1}]"
            mod = "ot_die_start_sync2" if r["step"] == "SYNC" else "ot_die_start_ffr"
            out.append(f"    {mod} #(.FALL({fall})) u_st_{i} (.clk({clk}), .rst_raw_n({clr}), .d(d_{i}), .q(q_{i}));")
            rec.update(parent=r["parent"], delay_cells=d,
                       flops=[f"u_st_{i}", f"u_rw_{i}"], flop_bits=4 if r["step"] == "SYNC" else 2)
        man_nodes.append(rec)
    for b in sorted(B):
        v = B[b]
        p, r = ids[v["parent"]], N[v["parent"]]
        clk, fall = ports[v["parent"]], int(r["edge"] == "fall")
        prev, chain = f"q_{p}", []
        for k in range(v["extra"]):
            w = f"x_{sv(b)}_{k}"
            out.append(f"    wire {w};")
            out.append(f"    ot_die_start_ffr #(.FALL({fall})) u_x_{sv(b)}_{k} (.clk({clk}), .rst_raw_n(rr_{p}), "
                       f".d({prev}), .q({w}));")
            prev = w
            chain.append(f"u_x_{sv(b)}_{k}")
        out.append(f"    ot_die_start_dly #(.N({v['delay']})) u_pst_{sv(b)} (.a({prev}), .y({v['net']}));")
        man_blocks.append(dict(block=b, net=v["net"], parent=v["parent"], group=v["group"], rel_start_cycle=v["rel"],
                               extra_regs=v["extra"], extra_flops=chain, clock_port=clk, edge=r["edge"],
                               at_site=site_of(v["parent"]), delay_cells=v["delay"], tree_cycles=v["cycle"],
                               synchronizers=v["syncs"], x_um=float(v["row"]["x_um"]), y_um=float(v["row"]["y_um"])))
    out.append("endmodule")
    doc = dict(schema=SCHEMA, tree_sha256=tree_sha, range_sha256=range_sha, settle=M["settle"], root=root,
               clock_ports=clocks, nodes=man_nodes, blocks=man_blocks, pruned_nodes=M["pruned"],
               counts=dict(nodes=len(man_nodes), sync_nodes=sum(x["step"] == "SYNC" for x in man_nodes),
                           blocks=len(man_blocks), extra_flops=sum(x["extra_regs"] for x in man_blocks),
                           node_flop_bits=sum(x.get("flop_bits", 0) for x in man_nodes), clock_ports=len(clocks)))
    return "\n".join(out) + "\n" + LIB, doc


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def emit(tree, rng, bind=None, fault=None):
    M = load(tree, rng, bind)
    inject(M, fault)
    return render(M, sha(tree), sha(rng))


def read_netlist(text):
    """the tree as built, from the netlist text: nodes {id: (parent_id, sync, fall, delay, clock)}, blocks {net: (...)}"""
    body = text[:text.index("\nendmodule")]
    clk, mod, fall, dly, src, ext = {}, {}, {}, {}, {}, {}
    for m in re.finditer(r"ot_die_start_dly #\(\.N\((\d+)\)\) u_(dly|pst)_(\w+) \(\.a\((\w+)\), \.y\((\w+)\)\);", body):
        d, kind, name, a, y = m.groups()
        if kind == "dly":
            dly[name] = (a[2:], int(d))
        else:
            src[y] = (a, int(d))
    for m in re.finditer(r"(ot_die_start_ffr|ot_die_start_sync2) #\(\.FALL\((\d)\)\) u_(st|x)_(\w+) \(\.clk\((\w+)\), "
                         r"\.rst_raw_n\(([^)]*)\), \.d\((\w+)\), \.q\((\w+)\)\);", body):
        kind, f, what, name, c, clr, d, q = m.groups()
        if what == "st":
            mod[name], fall[name], clk[name] = kind, int(f), c
        else:
            ext[q] = (d, int(f), c)
    m = re.search(r"ot_dp_landing_root #\(\.SETTLE\((\d+)\)\) u_st_(\w+) \(\.clk\((\w+)\)", body)
    if not m:
        raise StartSnError("netlist has no root counter")
    root = m.group(2)
    nodes = {n: (dly[n][0], mod[n] == "ot_die_start_sync2", fall[n], dly[n][1], clk[n]) for n in mod}
    nodes[root] = (None, False, 0, 0, m.group(3))
    blocks = {}
    for net, (a, d) in src.items():
        chain = []
        while a in ext:
            chain.append(ext[a])
            a = ext[a][0]
        blocks[net] = (a[2:], len(chain), d, {(f, c) for _, f, c in chain})
    return root, nodes, blocks


def check(tree, rng, text, bind=None):
    """-> (list of differences netlist vs table, rows for start_sn_gate built from the netlist)"""
    M = load(tree, rng, bind)
    root, nodes, blocks = read_netlist(text)
    ids, bad = M["ids"], []
    rev = {v: k for k, v in ids.items()}
    if root != ids[M["root"]]:
        bad.append(("root", root))
    if set(nodes) != set(rev):
        bad.append(("node set", sorted(set(nodes) ^ set(rev))[:6]))
    for i in sorted(set(nodes) & set(rev)):
        n, r = rev[i], M["nodes"][rev[i]]
        if n == M["root"]:
            continue
        want = (ids[r["parent"]], r["step"] == "SYNC", int(r["edge"] == "fall"),
                0 if r["delay_cells"] == "-" else int(r["delay_cells"]), M["ports"][n])
        if nodes[i] != want:
            bad.append(("node", n, nodes[i], want))
    by_net = {v["net"]: b for b, v in M["blocks"].items()}
    if set(blocks) != set(by_net):
        bad.append(("block set", sorted(set(blocks) ^ set(by_net))[:6]))
    H = []
    for i, (p, sync, fall, d, c) in nodes.items():
        n = rev.get(i, i)
        t = M["all_rows"].get(n, {})
        H.append(dict(t, node=n, parent=rev.get(p, "None") if p else "None",
                      step="root" if not p else "SYNC" if sync else "exact"))
    for net, (p, extra, d, clocks) in blocks.items():
        b = by_net.get(net)
        if b is None:
            continue
        v = M["blocks"][b]
        if (p, extra, d) != (ids[v["parent"]], v["extra"], v["delay"]):
            bad.append(("block", b, (p, extra, d), (ids[v["parent"]], v["extra"], v["delay"])))
        r = M["nodes"][v["parent"]]
        if clocks - {(int(r["edge"] == "fall"), M["ports"][v["parent"]])}:
            bad.append(("extra flop clock", b, sorted(clocks)))
        H.append(dict(v["row"], parent=rev.get(p, p), extra_regs=str(extra)))
    return bad, H


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("emit")
    e.add_argument("tree"), e.add_argument("range")
    e.add_argument("--out", required=True), e.add_argument("--bind"), e.add_argument("--fault", choices=FAULTS)
    c = sub.add_parser("check")
    c.add_argument("tree"), c.add_argument("range"), c.add_argument("netlist"), c.add_argument("--bind")
    c.add_argument("--gate", nargs=3, metavar=("RINGS", "GROUPS", "OUT"))
    a = ap.parse_args(argv)
    bind = json.loads(Path(a.bind).read_text()) if a.bind else None
    if a.cmd == "emit":
        text, doc = emit(a.tree, a.range, bind, a.fault)
        d = Path(a.out)
        d.mkdir(parents=True, exist_ok=True)
        (d / "start_stages.sv").write_text(text)
        (d / "start_stages.json").write_text(json.dumps(doc, indent=1) + "\n")
        print("start_sn_emit", json.dumps(doc["counts"]), "pruned", len(doc["pruned_nodes"]))
        return 0
    bad, H = check(a.tree, a.range, Path(a.netlist).read_text(), bind)
    print("NETLIST", "differences" if bad else "equals table", len(bad), bad[:4])
    if a.gate:
        import start_sn_gate as G
        red = G.run(H, rows(a.gate[0]), rows(a.gate[1]), a.gate[2])
        bad = bad or list(red)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
