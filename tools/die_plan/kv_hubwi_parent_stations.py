#!/usr/bin/env python3
"""KV-HR-DEEPCLK 11-24 (COORD ruling 03:1x): registered boundary stations and input lockup latches inside the kv3_hub_Wi
clustered host parent (physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv).

Why: the 21 qkd_hr_* hard cores of kv3_hub_Wi sit INSIDE the bound leaf u_host (form-S parent), so neither
asbuilt.land_intra_stations nor clock.core_input_lockup reaches them (both act on bound leaves only; the hub_Wi RTL of a
lockup plan was byte-equal to the plain one).  Core-to-core and core-to-glue boundary paths with less than the 150 ps
wire + margin budget (signed hr libs, early-tap credit) get a structural fix here, in the parent generator step:

  station  every output port of a core instance whose name starts with a listed prefix: the core pin drives a new wire
           and a D-stage register (kvhw_dly, reset-less, (* keep *)) drives the ORIGINAL net, so every load of that net
           (cores and glue alike) sees the bundle `stages` cycles later, together (+cycles pre-approved, declared in the
           receipt for LEC and the compiler).
  latch    listed input ports of a core instance: a negative-level lockup latch (kvhw_lk, transparent while the core
           clock is low, 0 cycles) between the net and the pin: the glue -> core hold check gains T/2.
  input_station  listed input ports of a core instance get a D-stage register in front of the pin (+cycles declared).
  fifo_pipe (KVT-HUBWI 12-01) elastic register stages on a FIFO port pair of a core, for handshakes that fail with zero
           wire.  Two-entry FIFOs (kvhw_fifo2) with registered full / empty: no combinational path from one side of a stage
           to the other, so back-pressure stays exact (one spare entry).  side "read": core FIFO head -> stage A -> stage B
           -> glue; core rd = !A.full; an optional glue decode ("precompute") is evaluated between A and B and carried as
           one extra bit.  side "write": glue -> stage T -> core FIFO write port; core wr = !T.empty (the core FIFO pushes
           only on wr && !wfull; T pops only on !wfull).  "quiet" assigns that test emptiness / no write in flight also see
           the stage contents.
  fifo_pipe "stages" (KV-RTL 12-08) 1..6 on either side (defaults unchanged: read 2, write 1): a chain of the same
           two-entry stages, for FIFO ports further than one stage reaches.  Full rate, order kept, +1 cycle per stage.
  channel  (KV-RTL 12-08) D register stages on a CREDIT or VALID-ONLY bundle at one core instance: valid + data forward
           and the credit-return pulse backward (valid / credit flops reset, data enable-free).  "side" out: v / d are
           core outputs and cr a core input; "side" in: the reverse.  Safe only where the sender is bounded by credits
           (or the receiver takes every beat): the credit count is unchanged, so nothing can overflow, but sustained rate
           is at most credits / round trip and the round trip grows by stages + cr_stages.  "quiet" assigns that test
           the valid net also see words and credits inside the pipe.
  reset_relay (KVT-HUBWI 12-01) a core reset output: assertion stays asynchronous, release goes through a root flop, mid
           flops and one leaf flop per load group (each core instance, each soft-logic block, the module output), so the
           release slips `stages` clocks.  "follow" delays a control output by the same count, cleared while the named reset
           is asserted.

Every inserted module is a plain wire under +define+KVHW_WIRE: that form is combinationally equivalent to parent_src.sv.

The generator reads the pristine parent (parent_src.sv, the KV-HOST-WI step-4 output) and the wrapper port directions
(wrappers_s/<module>/<module>.sv), and writes parent.sv + parent_stations.json.  Fail closed: unknown instance, a prefix
or port that matches nothing, a station on an input, a latch on an output, a ready/reset port (never stationed: a late
ready breaks valid/ready flow control), an output connection that is not a plain net / slice / concatenation of nets,
or an input that already carries a latch.

usage: kv_hubwi_parent_stations.py --dir DIR [--spec DIR/parent_stations_spec.json] [--check]
       (--check: regenerate in memory and exit 1 when parent.sv / parent_stations.json differ)
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MARK = "// KV-HR-DEEPCLK parent_stations:"
NEVER = re.compile(r"(^|_)(rdy|ready|rst_n|rst)$")
MODS = """
// KV-HR-DEEPCLK: D reset-less register stages (boundary station, +D cycles declared in parent_stations.json)
module kvhw_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
`ifdef KVHW_WIRE
  assign q = d;
`else
  (* keep *) reg [W-1:0] r [0:D-1];
  integer k;
  always @(posedge clk) begin
    r[0] <= d;
    for (k = 1; k < D; k = k + 1) r[k] <= r[k-1];
  end
  assign q = r[D-1];
`endif
endmodule
// KV-HR-DEEPCLK: negative-level lockup latch (transparent while clk is low; 0 cycles)
module kvhw_lk #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
`ifdef KVHW_WIRE
  always @* q = d;
`else
  always @* if (!clk) q = d;
`endif
endmodule
"""

FIFO_MOD = """// KVT-HUBWI: two-entry elastic stage, registered full / empty, data written into the free slot whenever not full
module kvhw_fifo2 #(parameter integer W = 1) (
  input wire clk, input wire rst_n, input wire wr, input wire [W-1:0] d, output wire full, output wire ready,
  input wire rd, output wire empty, output wire [W-1:0] q);
`ifdef KVHW_WIRE
  assign full = !rd;
  assign ready = !full;
  assign empty = !wr;
  assign q = d;
`else
  // control copy 0 owns the flags; every 48-bit data slice has its own kept copy of the write enable state and of the
  // read pointer (same next-state function, same edge), so no control flop drives more than one slice of data muxes
  localparam integer SW = 48, NS = (W + SW - 1) / SW;
  reg wp, rp, full_q, empty_q;
  (* keep *) reg ready_q;
  reg [1:0] n;
  wire push = wr && !full_q;
  wire pop = rd && !empty_q;
  wire [1:0] n_next = n + {1'b0, push} - {1'b0, pop};
  assign full = full_q;
  assign ready = ready_q;
  assign empty = empty_q;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) begin wp <= 1'b0; rp <= 1'b0; n <= 2'd0; full_q <= 1'b0; ready_q <= 1'b1; empty_q <= 1'b1; end
    else begin n <= n_next; full_q <= n_next == 2'd2; ready_q <= n_next != 2'd2; empty_q <= n_next == 2'd0; wp <= wp ^ push; rp <= rp ^ pop; end
  genvar g;
  generate for (g = 0; g < NS; g = g + 1) begin : g_s
    localparam integer LO = g * SW, HW = ((g + 1) * SW > W) ? W - g * SW : SW;
    (* keep *) reg wp_c, full_c, rp_c;
    reg [HW-1:0] m0, m1;
    always @(posedge clk or negedge rst_n)
      if (!rst_n) begin wp_c <= 1'b0; full_c <= 1'b0; rp_c <= 1'b0; end
      else begin wp_c <= wp ^ push; full_c <= n_next == 2'd2; rp_c <= rp ^ pop; end
    always @(posedge clk) begin
      if (!full_c && !wp_c) m0 <= d[LO +: HW];
      if (!full_c && wp_c) m1 <= d[LO +: HW];
    end
    assign q[LO +: HW] = rp_c ? m1 : m0;
  end endgenerate
`endif
endmodule
"""
RELAY_MOD = """// KVT-HUBWI: reset-relay flop: cleared asynchronously by arst_n, loads d on the clock (release = one clock per flop)
module kvhw_rflop (input wire clk, input wire arst_n, input wire d, output wire q);
`ifdef KVHW_WIRE
  assign q = d;
`else
  (* keep *) reg r;
  always @(posedge clk or negedge arst_n)
    if (!arst_n) r <= 1'b0;
    else r <= d;
  assign q = r;
`endif
endmodule
"""


class GenError(ValueError):
    pass


def wrapper_ports(text):
    """-> {port: (dir, width)} from a generated hr wrapper text (input/output wire [h:l] name;)"""
    out = {}
    for m in re.finditer(r"^\s*(input|output)\s+wire\s*(?:\[(\d+):(\d+)\])?\s*(\w+)\s*;", text, re.M):
        d, h, l, n = m.groups()
        out[n] = (d, abs(int(h) - int(l)) + 1 if h is not None else 1)
    return out


NET = r"(?:\\\S+\s*|[A-Za-z_][\w$]*\s*)(?:\[\d+(?::\d+)?\]\s*)?"
LVALUE = re.compile(rf"^\s*(?:{NET}|\{{\s*{NET}(?:,\s*{NET})*\}})\s*$")


IDENT = re.compile(r"\\\S+ |(?<![\w'$.\\])[A-Za-z_]\w*")


def idents(expr):
    return [m.group(0) for m in IDENT.finditer(expr)]


def cone_module(src, name, target, word, width):
    """-> text of module kvhw_pre_<name>(input [width-1:0] w, output y): the parent's own assign cone of net `target`,
    cut at the nets of the FIFO word expression `word` (which w drives)."""
    decl = {}
    for m in re.finditer(r"^  wire\s*(\[\d+:\d+\])?\s*(\\\S+ |\w+)\s*;", src, re.M):
        decl[m.group(2)] = m.group(1) or ""
    single, concat = {}, []
    for m in re.finditer(r"^  assign (.*?) = (.*);$", src, re.M):
        lhs, rhs = m.group(1), m.group(2)
        if lhs.startswith("{"):
            concat.append((m.group(0), idents(lhs), idents(rhs)))
        elif lhs in decl:
            single[lhs] = (m.group(0), idents(rhs))
    sources = set(idents(word))
    need, seen, lines, order = [target], set(), [], []
    while need:
        n = need.pop()
        if n in seen:
            continue
        seen.add(n)
        hits = [c for c in concat if n in c[1]]
        if n in single:
            hits.append((single[n][0], [n], single[n][1]))
        if not hits and n not in sources:
            raise GenError(f"precompute {name}: net {n!r} in the cone has no assign and is not part of the FIFO word")
        for line, lhs, rhs in hits:
            if line not in lines:
                lines.append(line)
                need += [x for x in rhs if x in decl] + [x for x in lhs if x in decl]
    used = sorted(seen | sources)
    body = [f"  wire {decl[n]} {n};" if decl[n] else f"  wire {n};" for n in used]
    return (f"// KVT-HUBWI: the parent's decode cone of {target.strip()} on a FIFO word (copied by the generator)\n"
            f"module kvhw_pre_{name} (input wire [{width - 1}:0] w, output wire y);\n" + "\n".join(body) +
            f"\n  assign {word} = w;\n" + "\n".join(lines) + f"\n  assign y = {target};\nendmodule\n")


def core_insts(src):
    return {m.group(3): (m.group(2), m.start(4), m.end(4))
            for m in re.finditer(r"\n(\s*)(qkd_hr_\w+)\s+(host__\w+)\s*\((.*?)\n\s*\);", src, re.S)}


def core_conns(src, insts, inst):
    if inst not in insts:
        raise GenError(f"{inst}: no such core instance in the parent")
    mod, a, b = insts[inst]
    return mod, a, {m.group(1): m for m in re.finditer(r"\.(\w+)\((.*?)\)(?=,?\s*$)", src[a:b], re.M)}


def edit_assign(out, lhs, old, new):
    """replace net `old` by `new` in the one assign of `lhs`"""
    hits = list(re.finditer(rf"^  assign {re.escape(lhs)} = (.*);$", out, re.M))
    if len(hits) != 1 or hits[0].group(1).count(old) != 1:
        raise GenError(f"quiet {lhs}: expected exactly one assign using {old!r} once")
    m = hits[0]
    return out[:m.start(1)] + m.group(1).replace(old, new) + out[m.end(1):]


def fifo_pipes(src, load, items):
    """-> (new text, declarations, cells, modules, rows)"""
    out, decl, cells, mods, rows = src, [], [], [], []
    for it in items:
        inst, p, side = it["inst"], it["prefix"], it["side"]
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        ports = wrapper_ports(load(mod))
        names = ("rd", "rdata", "rempty") if side == "read" else ("wr", "wdata", "wfull")
        want = ("input", "output", "output") if side == "read" else ("input", "input", "output")
        expr = []
        for n, d in zip(names, want):
            if ports.get(p + n, ("?",))[0] != d or p + n not in conns:
                raise GenError(f"fifo_pipe {inst}.{p}{n}: missing or not an {d}")
            expr.append(conns[p + n].group(2).strip() + (" " if conns[p + n].group(2).strip().startswith("\\") else ""))
        rst = conns.get(p + ("rrst_n" if side == "read" else "wrst_n"))
        ck = conns.get("ck")
        if rst is None or ck is None:
            raise GenError(f"fifo_pipe {inst}: no clock / FIFO reset connection")
        rst, clk = rst.group(2).strip() + " ", ck.group(2).strip()
        W = ports[p + names[1]][1]
        t = f"kvhw_fp{side[0]}_{p.strip('_').replace('u_', '')}"
        new = {}
        if side == "read":
            rd, word, empty = expr
            pre = it.get("precompute")
            D = int(it.get("stages", 2))
            if D < 1 or D > 6 or (pre and D < 2):
                raise GenError(f"fifo_pipe {inst}.{p}: stages 1..6 (at least 2 with a precompute)")
            decl += [f"  wire {t}_rd, {t}_rempty, {t}_b_full;", f"  wire [{W - 1}:0] {t}_rdata;"]
            new = {"rd": f"{t}_rd", "rdata": f"{t}_rdata", "rempty": f"{t}_rempty"}
            # stages a, a2, a3 ... then b (the consumer-facing one)
            av = ["a" if k == 0 else f"a{k + 1}" for k in range(D - 1)]
            if av:
                for x in av:
                    decl += [f"  wire {t}_{x}_full, {t}_{x}_empty;", f"  wire [{W - 1}:0] {t}_{x}_q;"]
                cells.append(f"  assign {t}_rd = !{t}_a_full;")
                bwr, bd = f"!{t}_rempty", f"{t}_rdata"
                for k, x in enumerate(av):
                    nxt = av[k + 1] if k + 1 < len(av) else "b"
                    cells.append(f"  kvhw_fifo2 #(.W({W})) u_{t}_{x} (.clk({clk}), .rst_n({rst}), .wr({bwr}), .d({bd}), "
                                 f".full({t}_{x}_full), .ready(), .rd(!{t}_{nxt}_full), .empty({t}_{x}_empty), .q({t}_{x}_q));")
                    bwr, bd = f"!{t}_{x}_empty", f"{t}_{x}_q"
            else:
                cells.append(f"  assign {t}_rd = !{t}_b_full;")
                bwr, bd = f"!{t}_rempty", f"{t}_rdata"
            bw, bq = W, word
            if pre:
                target = pre["net"]
                mods.append(cone_module(src, p.strip("_"), target, word, W))
                decl.append(f"  wire {t}_pre_d, {t}_pre_q;")
                hits = list(re.finditer(rf"^  assign {re.escape(target)} = (.*);$", out, re.M))
                if len(hits) != 1:
                    raise GenError(f"precompute: {target!r} needs exactly one assign")
                out = out[:hits[0].start(1)] + f"{t}_pre_q" + out[hits[0].end(1):]
                cells.append(f"  kvhw_pre_{p.strip('_')} u_{t}_pre (.w({bd}), .y({t}_pre_d));")
                bw, bd, bq = W + 1, f"{{{t}_pre_d, {bd}}}", f"{{{t}_pre_q, {word}}}"
            cells.append(f"  kvhw_fifo2 #(.W({bw})) u_{t}_b (.clk({clk}), .rst_n({rst}), .wr({bwr}), .d({bd}), "
                         f".full({t}_b_full), .ready(), .rd({rd}), .empty({empty}), .q({bq}));")
            decl.append(f"  wire {t}_all_empty;")
            mid = "".join(f" && {t}_{x}_empty" for x in av)
            cells.append(f"  assign {t}_all_empty = {empty}{mid} && {t}_rempty;")
            for q in it.get("quiet", []):
                out = edit_assign(out, q, empty, f"{t}_all_empty")
            cycles, stages = D, D
        else:
            wr, word, full = expr
            D = int(it.get("stages", 1))
            if D < 1 or D > 6:
                raise GenError(f"fifo_pipe {inst}.{p}: stages 1..6")
            decl += [f"  wire {t}_wr, {t}_wfull, {t}_t_empty;", f"  wire [{W - 1}:0] {t}_wdata;"]
            new = {"wr": f"{t}_wr", "wdata": f"{t}_wdata", "wfull": f"{t}_wfull"}
            # stages s0, s1 ... then t (the FIFO-facing one)
            sv = [f"s{k}" for k in range(D - 1)] + ["t"]
            for x in sv[:-1]:
                decl += [f"  wire {t}_{x}_full, {t}_{x}_empty;", f"  wire [{W - 1}:0] {t}_{x}_q;"]
            cells.append(f"  assign {t}_wr = !{t}_t_empty;")
            swr, sd = wr, word
            for k, x in enumerate(sv):
                last = x == "t"
                sfull = full if k == 0 else f"{t}_{x}_full"
                srd = f"!{t}_wfull" if last else ("!" + (f"{t}_{sv[k + 1]}_full"))
                sempty = f"{t}_t_empty" if last else f"{t}_{x}_empty"
                sq = f"{t}_wdata" if last else f"{t}_{x}_q"
                sready = (t + "_ready") if (k == 0 and it.get("ready")) else ""
                if last and k:
                    decl.append(f"  wire {t}_t_full;")
                cells.append(f"  kvhw_fifo2 #(.W({W})) u_{t}_{x} (.clk({clk}), .rst_n({rst}), .wr({swr}), .d({sd}), .full({sfull}), "
                             f".ready({sready}), .rd({srd}), .empty({sempty}), .q({sq}));")
                swr, sd = f"!{sempty}", sq
            if it.get("ready"):
                # the producer's ready pin gets its own flop (one load) instead of ! of the full flag
                decl.append(f"  wire {t}_ready;")
                hits = list(re.finditer(rf"^  assign {re.escape(it['ready'])} = (.*);$", out, re.M))
                if len(hits) != 1 or hits[0].group(1).replace(" ", "") != ("!" + full).replace(" ", ""):
                    raise GenError(f"fifo_pipe ready {it['ready']!r}: not the single assign ! {full!r}")
                out = out[:hits[0].start(1)] + f"{t}_ready" + out[hits[0].end(1):]
            decl.append(f"  wire {t}_busy;")
            more = "".join(f" || !{t}_{x}_empty" for x in sv[:-1])
            cells.append(f"  assign {t}_busy = {wr}{more} || !{t}_t_empty;")
            for q in it.get("quiet", []):
                out = edit_assign(out, q, wr, f"{t}_busy")
            cycles, stages = D, D
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        for n in sorted(names, key=lambda n: -conns[p + n].start(2)):
            m = conns[p + n]
            out = out[:a + m.start(2)] + new[n] + out[a + m.end(2):]
        rows.append(dict(kind="fifo_pipe", inst=inst, prefix=p, side=side, width=W, stages=stages, min_latency_cycles=cycles,
                         clk=clk, rst=rst.strip(), nets=[e.strip() for e in expr], quiet=it.get("quiet", []),
                         precompute=(it.get("precompute") or {}).get("net", "").strip()))
    return out, decl, cells, mods, rows


SOFT_BLOCK = re.compile(r"(?:g_mu\.)?(?:u_rank\.)?(?:g_mu\.)?((?:u_\w+)(?:\.g_mu\.u_\w+)?)")


def reset_relays(out, load, items):
    decl, cells, rows = [], [], []
    for it in items:
        inst, p, D = it["inst"], it["port"], int(it.get("stages", 3))
        if D < 2:
            raise GenError(f"reset_relay {inst}.{p}: stages must be >= 2")
        # "chain" N (default 0): N more flops PRIVATE to each leaf, between the shared mid flops and the leaf, so the placer can
        # spread every branch along its own route (one flop per <= reach).  Every branch gets the same N: all release D + N.
        H = int(it.get("chain", 0))
        if H < 0:
            raise GenError(f"reset_relay {inst}.{p}: chain must be >= 0")
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        if wrapper_ports(load(mod)).get(p, ("?", 0)) != ("output", 1) or p not in conns:
            raise GenError(f"reset_relay {inst}.{p}: not a connected 1-bit output")
        net = conns[p].group(2).strip()
        if not re.fullmatch(r"\w+", net):
            raise GenError(f"reset_relay {inst}.{p}: connection {net!r} is not a plain net")
        clk = conns["ck"].group(2).strip()
        t = f"kvhw_rr_{net}"
        m = conns[p]
        out = out[:a + m.start(2)] + f"{t}_raw" + out[a + m.end(2):]
        groups = {}

        def leaf(g):
            groups.setdefault(g, f"{t}_{g}")
            return groups[g]

        # 1. asynchronous uses in always blocks, grouped by the soft block of the reset flop
        def block(mm):
            body = mm.group(0)
            reg = re.search(r"if \(!%s\) (\\\S+|\w+)" % net, body)
            name = reg.group(1).lstrip("\\") if reg else "flat"
            g = SOFT_BLOCK.match(name)
            n = leaf("s_" + re.sub(r"\W", "_", g.group(1)) if g else "s_flat")
            return re.sub(rf"(?<![\w.\\]){net}(?![\w.])", n, body)

        out = re.sub(rf"^  always @\([^)]*negedge {net}\b[^)]*\)\n    if \(!{net}\) [^\n]*", block, out, flags=re.M)
        # 2. core input pins, one leaf per core instance
        insts = core_insts(out)
        for name in sorted(insts, key=lambda k: -insts[k][1]):
            _mod, x, y = insts[name]
            body, k = re.subn(rf"(\.\w+\(){net}(\)(?=,?\s*$))", lambda mm: mm.group(1) + leaf("c_" + name[len("host__"):]) + mm.group(2),
                              out[x:y], flags=re.M)
            if k:
                out = out[:x] + body + out[y:]
        # 3. combinational uses (assign right-hand sides)
        out = re.sub(rf"^(  assign .*? = )(.*(?<![\w.\\]){net}(?![\w.]).*);$",
                     lambda mm: mm.group(1) + re.sub(rf"(?<![\w.\\]){net}(?![\w.])", leaf("comb"), mm.group(2)) + ";", out, flags=re.M)
        # 4. whatever still reads `net` (module output and any other form) is driven by the port leaf
        decl.append(f"  wire {t}_raw;")
        prev = f"{t}_raw"
        cells.append(f"  // KVT-HUBWI reset relay {net}: release through {D} flops, assertion asynchronous")
        for k in range(D - 1):
            q = f"{t}_m{k}"
            decl.append(f"  wire {q};")
            cells.append(f"  kvhw_rflop u_{q} (.clk({clk}), .arst_n({prev}), .d({prev}), .q({q}));")
            prev = q
        def branch(stem):
            at = prev
            for j in range(H):
                h = f"{stem}_h{j}"
                decl.append(f"  wire {h};")
                cells.append(f"  kvhw_rflop u_{h} (.clk({clk}), .arst_n({at}), .d({at}), .q({h}));")
                at = h
            return at

        for g, q in sorted(groups.items()):
            decl.append(f"  wire {q};")
            at = branch(q)
            cells.append(f"  kvhw_rflop u_{q} (.clk({clk}), .arst_n({at}), .d({at}), .q({q}));")
        at = branch(f"{t}_port")
        cells.append(f"  kvhw_rflop u_{t}_port (.clk({clk}), .arst_n({at}), .d({at}), .q({net}));")
        row = dict(kind="reset_relay", inst=inst, port=p, net=net, stages=D, release_cycles=D + H, clk=clk,
                   leaves=sorted(groups) + ["port"])
        if H:
            row["chain"] = H
        rows.append(row)
        for f in it.get("follow", []):
            insts = core_insts(out)
            mod2, a2, c2 = core_conns(out, insts, f["inst"])
            if f["port"] not in c2:
                raise GenError(f"follow {f['port']}: unconnected")
            fn = c2[f["port"]].group(2).strip()
            if not re.fullmatch(r"\w+", fn):
                raise GenError(f"follow {f['port']}: {fn!r} is not a plain net")
            m2 = c2[f["port"]]
            ft = f"kvhw_fl_{fn}"
            # default reset = the relay's own raw reset.  A pulse that is sent while that reset is still low (boot_go: the sequencer releases
            # die_rst_n only after the boot it starts) is swallowed by the stages; name another relayed reset of the same core for it.
            arst = f"{t}_raw"
            if f.get("reset"):
                rm = c2.get(f["reset"])
                arst = rm.group(2).strip() if rm else ""
                if not re.fullmatch(r"kvhw_rr_\w+_raw", arst):
                    raise GenError(f"follow {f['port']}: reset {f['reset']} is no relayed reset (list its relay first)")
            out = out[:a2 + m2.start(2)] + f"{ft}_raw" + out[a2 + m2.end(2):]
            decl.append(f"  wire {ft}_raw;")
            prev = f"{ft}_raw"
            for k in range(D + H):      # the follower slips by the same count as the reset leaves
                q = f"{ft}_m{k}" if k < D + H - 1 else fn
                if k < D + H - 1:
                    decl.append(f"  wire {q};")
                cells.append(f"  kvhw_rflop u_{ft}_{k} (.clk({clk}), .arst_n({arst}), .d({prev}), .q({q}));")
                prev = q
            rows.append(dict(kind="follow", inst=f["inst"], port=f["port"], net=fn, cycles=D + H, reset=net if not f.get("reset") else arst[len("kvhw_rr_"):-len("_raw")], clk=clk))
    return out, decl, cells, rows


# ---- KV-SIGN 12-25: reset counter, admission gate, link-up mask and boot image gate (qkd_hubwi_rst_glue) -------------------------
def reset_glue(out, g):
    """one qkd_hubwi_rst_glue between the prompt core and the reset relays; every edit must hit exactly the stated number of times"""
    if not g:
        return out, [], [], []
    inst = g["inst"]
    insts = core_insts(out)

    def pin(port, new, dirn):
        nonlocal out
        mod, a, conns = core_conns(out, core_insts(out), inst)
        if port not in conns:
            raise GenError(f"reset_glue {inst}.{port}: not connected")
        m = conns[port]
        old = m.group(2).strip()
        if dirn == "output" and not re.fullmatch(r"kvhw_rr_\w+_raw", old):
            raise GenError(f"reset_glue {inst}.{port}: {old!r} is no relayed reset")
        out = out[:a + m.start(2)] + new + out[a + m.end(2):]
        return old, conns["ck"].group(2).strip()

    if inst not in insts:
        raise GenError(f"reset_glue {inst}: no such core instance in the parent")
    link, clk = pin(g["link_rst_n"], "kvrg_core_link_rst_n", "output")
    die, _ = pin(g["die_rst_n"], "kvrg_core_die_rst_n", "output")
    up, _ = pin(g["link_up"], "kvrg_core_link_up", "input")

    def swap(what, pat, new):
        nonlocal out
        out, n = re.subn(pat, new, out, flags=re.M)
        if n != 1:
            raise GenError(f"reset_glue {what}: {n} places, expected exactly 1")

    for lhs in g["admit_assigns"]:                   # service_ready = ... : no admission into a block in reset
        swap(lhs, rf"^(  assign {re.escape(lhs)} +)= ([^;]*);$", lambda m: f"{m.group(1)}= ({m.group(2)}) && kvrg_start_ok;")
    for i, p in g["admit_pins"]:                     # the ready bit this die reports to the other ranks
        mod, a, conns = core_conns(out, core_insts(out), i)
        if p not in conns:
            raise GenError(f"reset_glue {i}.{p}: not connected")
        m = conns[p]
        out = out[:a + m.start(2)] + f"({m.group(2).strip()} && kvrg_start_ok)" + out[a + m.end(2):]
    ir = g["image_ready"]
    swap(ir, rf"^  assign {ir} = ", "  assign kvrg_image_ready_raw = ")
    pf = g["physical_fault"]
    swap(pf, rf"^(  assign [^=]*= .*?)(?<![\w.\\]){pf}(?![\w.])(.*;)$", rf"\1({pf} | kvrg_drain_timeout)\2")
    decl = ["  wire kvrg_core_link_rst_n;", "  wire kvrg_core_die_rst_n;", "  wire [1:0] kvrg_core_link_up;", "  wire kvrg_start_ok;",
            "  wire kvrg_drain_timeout;", "  wire kvrg_image_ready_raw;"]
    par = ", ".join(f".{k}({v})" for k, v in sorted(g["params"].items()))
    cells = ["  // KV-SIGN: reset counter, admission gate, link-up mask, quiet wait and boot image gate around the signed core",
             f"  (* keep = \"true\" *) qkd_hubwi_rst_glue #({par}) u_kvrg (.clk({clk}), .por_n({g['por_n']}), "
             f".core_link_rst_n(kvrg_core_link_rst_n), .core_die_rst_n(kvrg_core_die_rst_n), .link_up({up}), "
             f".tx_v({g['tx_v']}), .rx_v({g['rx_v']}), .link_rst_n({link}), .die_rst_n({die}), .start_ok(kvrg_start_ok), "
             f".core_link_up(kvrg_core_link_up), .drain_timeout(kvrg_drain_timeout), .image_ready_i(kvrg_image_ready_raw), .image_ready_o({ir}));"]
    return out, decl, cells, [dict(kind="reset_glue", inst=inst, cell="u_kvrg", params=g["params"], clk=clk)]


# ---- KV-SIGN 12-25: token lock (qkd_hubwi_token_lock) in front of the token endpoint's result inputs --------------------------------
def token_lock(out, g):
    """while kv_flush is set a finished result reaches the signed endpoint as an unfinished fault; every other pin stays as it is"""
    if not g:
        return out, [], [], []
    inst = g["inst"]
    if inst not in core_insts(out):
        raise GenError(f"token_lock {inst}: no such core instance in the parent")
    want = {"done": 1, "fault": 1, "cause": 4}
    mod, a, conns = core_conns(out, core_insts(out), inst)
    old = {}
    for k in ("kv_flush", *want):
        m = conns.get(g[k])
        if m is None or not m.group(2).strip():
            raise GenError(f"token_lock {inst}.{g[k]}: not connected")
        old[k] = m.group(2).strip()
    for k in sorted(want, key=lambda k: -conns[g[k]].start(2)):       # last edit first: the offsets before it stay valid
        m = conns[g[k]]
        out = out[:a + m.start(2)] + f"kvtl_{k}" + out[a + m.end(2):]
    decl = ["  wire kvtl_done;", "  wire kvtl_fault;", "  wire [3:0] kvtl_cause;"]
    cells = ["  // KV-SIGN: no token leaves as finished once the KV die has stopped on a fault",
             f"  qkd_hubwi_token_lock u_kvtl (.kv_flush({old['kv_flush']} ), .result_done_i({old['done']} ), .result_fault_i({old['fault']} ), "
             f".result_cause_i({old['cause']} ), .result_done_o(kvtl_done), .result_fault_o(kvtl_fault), .result_cause_o(kvtl_cause));"]
    return out, decl, cells, [dict(kind="token_lock", inst=inst, module=mod, cell="u_kvtl", nets=old, cycles=0)]


# ---- KV-SIGN 12-25: link fault and KV stop into the service guard's raw faults ------------------------------------------------------
def guard_faults(out, g):
    """OR further fault levels into single bits of the guard's raw fault input.  The guard keeps them until its reset, drops
    service_ready and sets the die's fault bit; both go to die 0, the only die the host reads.  Without this an idle link fault stays local."""
    if not g:
        return out, [], [], []
    inst, port, W = g["inst"], g["port"], int(g["width"])
    if inst not in core_insts(out):
        raise GenError(f"guard_faults {inst}: no such core instance in the parent")
    mod, a, conns = core_conns(out, core_insts(out), inst)
    m = conns.get(port)
    if m is None or not m.group(2).strip():
        raise GenError(f"guard_faults {inst}.{port}: not connected")
    bits = {int(k): v for k, v in g["bits"].items()}
    if not bits or not all(0 <= k < W for k in bits):
        raise GenError(f"guard_faults {inst}.{port}: bits {sorted(bits)} outside {W}")
    for b, nets in bits.items():
        for n in nets:
            if not re.search(rf"^  wire (\[[^\]]*\] )?{re.escape(n)} ?;", out, re.M):
                raise GenError(f"guard_faults bit {b}: no net {n!r} in the parent")
    old = m.group(2).strip()
    out = out[:a + m.start(2)] + "kvgf_raw" + out[a + m.end(2):]
    add = " | ".join(f"({W}'d{1 << b} & {{{W}{{{' | '.join(f'(|{n} )' for n in nets)}}}}})" for b, nets in sorted(bits.items()))
    decl = [f"  wire [{W - 1}:0] kvgf_raw;"]
    cells = ["  // KV-SIGN: a link fault and a KV stop reach the guard, and so die 0 and the host, also with nothing in flight",
             f"  assign kvgf_raw = {old} | {add};"]
    return out, decl, cells, [dict(kind="guard_faults", inst=inst, module=mod, port=port, bits=g["bits"], cycles=0)]


# ---- KV-RTL 12-08: register stages on credit / valid-only bundles --------------------------------------------------
CHAN_MOD = """// KV-RTL: D register ranks on a (valid, data) beat; valid ranks reset, data enable-free
module kvhw_vp #(parameter integer W = 1, parameter integer D = 1) (
  input wire clk, input wire rst_n, input wire v, input wire [W-1:0] d, output wire qv, output wire [W-1:0] q, output wire busy);
`ifdef KVHW_WIRE
  assign qv = v;
  assign q = d;
  assign busy = 1'b0;
`else
  (* keep *) reg [W-1:0] dr [0:D-1];
  (* keep *) reg [D-1:0] vr;
  wire [D:0] vc = {vr, v};
  integer k;
  always @(posedge clk) begin
    dr[0] <= d;
    for (k = 1; k < D; k = k + 1) dr[k] <= dr[k-1];
  end
  always @(posedge clk or negedge rst_n)
    if (!rst_n) vr <= {D{1'b0}};
    else vr <= vc[D-1:0];
  assign qv = vr[D-1];
  assign q = dr[D-1];
  assign busy = |vr;
`endif
endmodule
// KV-RTL: D reset register ranks on a credit-return pulse
module kvhw_cp #(parameter integer D = 1) (input wire clk, input wire rst_n, input wire p, output wire q, output wire busy);
`ifdef KVHW_WIRE
  assign q = p;
  assign busy = 1'b0;
`else
  (* keep *) reg [D-1:0] r;
  wire [D:0] c = {r, p};
  always @(posedge clk or negedge rst_n)
    if (!rst_n) r <= {D{1'b0}};
    else r <= c[D-1:0];
  assign q = r[D-1];
  assign busy = |r;
`endif
endmodule
"""


def channels(out, load, items):
    """-> (new text, declarations, cells, rows)"""
    decl, cells, rows, seen = [], [], [], set()
    for it in items:
        name, inst, side = it["name"], it["inst"], it["side"]
        D = int(it.get("stages", 1))
        DC = int(it.get("cr_stages", D))
        if side not in ("out", "in") or D < 1 or DC < 1 or name in seen or not re.fullmatch(r"\w+", name):
            raise GenError(f"channel {name}: side out / in, stages >= 1, a unique plain name")
        seen.add(name)
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        ports = wrapper_ports(load(mod))
        v, ds, cr = it["v"], list(it["d"]), it.get("cr")
        fwd, back = ("output", "input") if side == "out" else ("input", "output")
        for p, want in [(v, fwd)] + [(x, fwd) for x in ds] + ([(cr, back)] if cr else []):
            if ports.get(p, ("?",))[0] != want or p not in conns or not conns[p].group(2).strip():
                raise GenError(f"channel {name}: {inst}.{p} is missing, unconnected or not an {want}")
            if conns[p].group(2).strip().startswith("kvhw_"):
                raise GenError(f"channel {name}: {inst}.{p} already carries a parent stage")
        if ports[v][1] != 1 or (cr and ports[cr][1] != 1) or not ds:
            raise GenError(f"channel {name}: valid and credit are one bit, data is not empty")
        rp = it["rst"]
        if ports.get(rp, ("?",))[0] != "input" or rp not in conns or "ck" not in conns:
            raise GenError(f"channel {name}: no reset / clock connection {inst}.{rp}")
        clk, rst = conns["ck"].group(2).strip(), conns[rp].group(2).strip() + " "

        def ex(p):
            e = conns[p].group(2).strip()
            return e + (" " if e.startswith("\\") else "")

        t = f"kvhw_ch_{name}"
        W = sum(ports[x][1] for x in ds)
        driven = ([v] + ds) if side == "out" else ([cr] if cr else [])
        for p in driven:
            if not LVALUE.match(ex(p).strip()):
                raise GenError(f"channel {name}: {inst}.{p} drives {ex(p)!r}, not a net / slice / concatenation")
        edits = {}
        for p in [v] + ds:
            w = f"{t}__{p}"
            decl.append(f"  wire [{ports[p][1] - 1}:0] {w};")
            edits[p] = w
        raw_d = "{" + ", ".join(edits[x] for x in ds) + "}"
        net_d = "{" + ", ".join(ex(x) for x in ds) + "}"
        if side == "out":
            vin, din, vq, dq = edits[v], raw_d, ex(v), net_d
        else:
            vin, din, vq, dq = ex(v), net_d, edits[v], raw_d
        decl.append(f"  wire {t}_busy, {t}_vbusy, {t}_cbusy;")
        cells.append(f"  kvhw_vp #(.W({W}), .D({D})) u_{t}_f (.clk({clk}), .rst_n({rst}), .v({vin}), .d({din}), "
                     f".qv({vq}), .q({dq}), .busy({t}_vbusy));")
        if cr:
            w = f"{t}__{cr}"
            decl.append(f"  wire {w};")
            edits[cr] = w
            cin, cq = (ex(cr), w) if side == "out" else (w, ex(cr))
            cells.append(f"  kvhw_cp #(.D({DC})) u_{t}_c (.clk({clk}), .rst_n({rst}), .p({cin}), .q({cq}), .busy({t}_cbusy));")
        else:
            cells.append(f"  assign {t}_cbusy = 1'b0;")
        cells.append(f"  assign {t}_busy = {t}_vbusy || {t}_cbusy;")
        for p in sorted(edits, key=lambda p: -conns[p].start(2)):
            m = conns[p]
            out = out[:a + m.start(2)] + edits[p] + out[a + m.end(2):]
        quiet = []
        for q in it.get("quiet", []):
            out = edit_assign(out, q["assign"], q["net"], f"({q['net']}|| {t}_busy)")
            quiet.append(q["assign"])
        rows.append(dict(kind="channel", name=name, inst=inst, port=v, side=side, data=ds, credit=cr, width=W, cycles=D,
                         credit_cycles=DC if cr else 0, clk=clk, rst=rst.strip(), quiet=quiet))
    return out, decl, cells, rows


# ---- KV-AREA-RST 12-08: optional die-settle gate on a core INPUT (spec "settle_gates"; absent = output unchanged) ------
# q = d & ok; ok rises `cycles` clocks after the named reset OUTPUT of a core is released and falls asynchronously with it.
# Use: u_control__service_ready of qkd_hr_core_prompt gated from u_control__die_rst_n.  The step-acceptance term of
# qkd_host_ctl_service_pins is ready_q && ... && service_q, so no host step is accepted until the staged die reset legs
# (reset.spine_relays) have released every destination.  sys_ready itself is consumed INSIDE the hard core and cannot be
# delayed from the parent.
SETTLE_MOD = '''
module kvhw_settle #(parameter integer N = 128) (input wire clk, input wire arst_n, input wire d, output wire q);
`ifdef KVHW_WIRE
  assign q = d;
`else
  reg [$clog2(N+1)-1:0] c;
  reg ok;
  always @(posedge clk or negedge arst_n)
    if (!arst_n) begin c <= 0; ok <= 1'b0; end
    else if (c == N - 1) ok <= 1'b1;
    else c <= c + 1'b1;
  assign q = d & ok;
`endif
endmodule
'''


def settle_gates(out, load, items, relay_rows):
    decl, cells, rows = [], [], []
    for it in items:
        inst, p, N = it["inst"], it["port"], int(it.get("cycles", 128))
        rs = it["reset"]
        if N < 2:
            raise GenError(f"settle_gate {inst}.{p}: cycles must be >= 2")
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        tie = bool(it.get("tie"))      # tie: a NEW wrapper input with no parent net; the gate itself is its only driver
        if tie:
            if wrapper_ports(load(mod)).get(p, ("?", 0)) != ("input", 1) or p in conns:
                raise GenError(f"settle_gate {inst}.{p}: tie needs an unconnected 1-bit input of the wrapper")
            expr = "1'b1"
        else:
            if wrapper_ports(load(mod)).get(p, ("?", 0)) != ("input", 1) or p not in conns or not conns[p].group(2).strip():
                raise GenError(f"settle_gate {inst}.{p}: not a connected 1-bit input")
            expr = conns[p].group(2).strip()
        relayed = [r for r in relay_rows if r["kind"] == "reset_relay" and (r["inst"], r["port"]) == (rs["inst"], rs["port"])]
        if relayed:
            rnet = relayed[0]["net"]                      # the relayed net, the one the parent actually uses
        else:
            rmod, _a, rconns = core_conns(out, insts, rs["inst"])
            if wrapper_ports(load(rmod)).get(rs["port"], ("?", 0)) != ("output", 1) or rs["port"] not in rconns:
                raise GenError(f"settle_gate {inst}.{p}: reset {rs['inst']}.{rs['port']} is not a connected 1-bit output")
            rnet = rconns[rs["port"]].group(2).strip()
        if "ck" not in conns:
            raise GenError(f"{inst}: no .ck connection")
        clk = conns["ck"].group(2).strip()
        w = f"kvhw_sg_{inst[len('host__'):]}__{p}"
        if tie:
            at = a + conns["ck"].start()
            out = out[:at] + f".{p}({w}),\n    " + out[at:]
        else:
            m = conns[p]
            out = out[:a + m.start(2)] + w + out[a + m.end(2):]
        decl.append(f"  wire {w};")
        cells.append(f"  kvhw_settle #(.N({N})) u_{w} (.clk({clk}), .arst_n({rnet} ), .d({expr} ), .q({w}));")
        rows.append(dict(kind="settle_gate", inst=inst, port=p, cycles=N, reset=rnet, clk=clk, net=expr, cell=f"u_{w}"))
    return out, decl, cells, rows


# ---- FUND-KVHUB 12-03: optional core bypass (OFF unless --bypass FILE is given) ---------------------------------
# dead: a FIFO prefix of a core whose write enable is constant 0 in this parent (checked here, fail closed): the FIFO is
#   never written, so it is always empty and rd has no effect (push = wr && !wfull, pop = rd && !rempty).  The parent nets
#   take the constants (rempty 1, rdata 0, ovf 0) and the core pins rd / wdata are tied 0.  0 cycles.
# soft: a FIFO prefix rebuilt as the SAME ot_link_afifo with the SAME parameters as soft logic of the parent, so the
#   placer may put it beside its producer and consumer.  0 cycles.  Needs every prefix of the instance to be dead or soft
#   (the hard core instance leaves the netlist; +define+KVHW_WIRE keeps the original instance for the wire-form LEC).
def const_zero(text, net):
    n = re.escape(net.strip()) + r"(?![\w$.\[])"
    seq = re.findall(rf"(?<![\w$.\\]){n}\s*<=\s*([^;]+);", text)
    comb = re.findall(rf"^\s*assign\s+{n}\s*=\s*([^;]+);", text, re.M)
    blocking = re.findall(rf"^\s*{n}\s*=\s*([^;]+);", text, re.M)
    rhs = seq + comb + blocking
    return bool(rhs) and all(r.strip() in ("1'h0", "1'b0") for r in rhs)


def either(orig, new):
    return f"\n`ifdef KVHW_WIRE\n      {orig}\n`else\n      {new}\n`endif\n    "


def member_params(wrapper, member):
    m = re.search(r"\bot_link_afifo\s*(#\((?:[^()]|\([^()]*\))*\))\s*%s\s*\(" % re.escape(member), wrapper)
    if not m:
        raise GenError(f"core_bypass soft {member}: the wrapper has no ot_link_afifo member of that name")
    return m.group(1)


def core_bypass(text, load, items):
    """-> (new text, rows)"""
    end = text.index("\nendmodule", text.index("module "))
    out, tail = text[:end], text[end:]
    rows = []
    for it in items:
        inst, dead, soft = it["inst"], list(it.get("dead", [])), list(it.get("soft", []))
        if not dead and not soft:
            raise GenError(f"core_bypass {inst}: neither dead nor soft")
        insts = core_insts(out)
        mod, a, conns = core_conns(out, insts, inst)
        ports = wrapper_ports(load(mod))
        clk = conns["ck"].group(2).strip()
        prefixes = sorted({p[:p.rindex("__") + 2] for p in ports if "__" in p})
        for p in dead + soft:
            if p not in prefixes:
                raise GenError(f"core_bypass {inst}: no port prefix {p!r}")
        if soft and sorted(dead + soft) != prefixes:
            raise GenError(f"core_bypass {inst}: soft needs every prefix covered ({prefixes})")
        expr = {n: m.group(2).strip() for n, m in conns.items()}
        sp = {n: (e + " " if e.startswith("\\") else e) for n, e in expr.items()}
        assigns, decl, edits, cells = [], [], {}, []
        for p in dead:
            need = [p + n for n in ("wr", "wdata", "rd", "rdata", "rempty")]
            if any(n not in expr for n in need):
                raise GenError(f"core_bypass dead {inst}.{p}: unconnected FIFO port")
            if not const_zero(out, expr[p + "wr"]):
                raise GenError(f"core_bypass dead {inst}.{p}: write enable {expr[p + 'wr']!r} is not constant 0")
            if any(expr[p + n].startswith("kvhw_") for n in ("rd", "rdata", "rempty")):
                raise GenError(f"core_bypass dead {inst}.{p}: a parent stage sits on this FIFO (drop its fifo_pipe)")
            consts = {"rempty": "1'b1", "rdata": f"{{{ports[p + 'rdata'][1]}{{1'b0}}}}", "ovf": "1'b0", "wfull": "1'b0"}
            for n, v in consts.items():
                if p + n in expr and ports[p + n][0] == "output" and expr[p + n]:
                    w = f"kvhw_dead_{inst[len('host__'):]}__{p}{n}"
                    decl.append(f"  wire [{ports[p + n][1] - 1}:0] {w};")
                    assigns.append(f"  assign {sp[p + n]} = {v};")
                    edits[p + n] = w
            edits[p + "rd"] = "1'b0"
            edits[p + "wdata"] = f"{{{ports[p + 'wdata'][1]}{{1'b0}}}}"
            rows.append(dict(kind="core_bypass_dead", inst=inst, prefix=p, cycles=0, wr=expr[p + "wr"],
                             tied={n: edits[n] for n in (p + "rd", p + "wdata")}))
        if not soft:
            body_at = {n: (a + conns[n].start(2), a + conns[n].end(2)) for n in edits}
            for n in sorted(edits, key=lambda n: -body_at[n][0]):
                x, y = body_at[n]
                out = out[:x] + either(out[x:y], edits[n]) + out[y:]
        else:
            for p in soft:
                member = p.rstrip("_")
                par = member_params(load(mod), member)
                need = [p + n for n in ("wr", "wdata", "wfull", "wrst_n", "rd", "rdata", "rempty", "rrst_n")]
                if any(not expr.get(n) for n in need):
                    raise GenError(f"core_bypass soft {inst}.{p}: unconnected FIFO port")
                c = lambda n: sp[p + n] if p + n in sp else ""
                cells.append(f"  ot_link_afifo {par} u_kvhw_soft_{member} (.wclk({clk}), .wrst_n({c('wrst_n')}), .wr({c('wr')}), "
                             f".wdata({c('wdata')}), .wfull({c('wfull')}), .wfreed(), .ovf({c('ovf')}), .rclk({clk}), "
                             f".rrst_n({c('rrst_n')}), .rd({c('rd')}), .rempty({c('rempty')}), .rdata({c('rdata')}), .rcount());")
                rows.append(dict(kind="core_bypass_soft", inst=inst, prefix=p, module="ot_link_afifo", params=par, cycles=0, clk=clk))
            m = re.search(rf"^[ \t]*{mod}\s+{inst}\s*\(.*?\n\s*\);", out, re.M | re.S)
            if not m:
                raise GenError(f"core_bypass {inst}: instance text not found")
            out = (out[:m.start()] + "`ifdef KVHW_WIRE\n" + m.group(0) + "\n`else\n  // FUND-KVHUB core bypass: " + inst
                   + " rebuilt in the parent\n" + "\n".join(cells) + "\n`endif" + out[m.end():])
            assigns = [x for x in assigns]
            rows.append(dict(kind="core_bypass_removed_core", inst=inst, module=mod))
        if not soft:
            at = out.index("\n  wire ") + 1
            out = out[:at] + "\n".join(decl) + "\n" + out[at:]
        if assigns:
            out += "\n`ifndef KVHW_WIRE\n  // FUND-KVHUB core bypass: never-written FIFO observers\n" + "\n".join(assigns) + "\n`endif"
    return out + tail, rows


# ---- HUBWI-RETIME 12-05: optional reset-release tree on an internal parent reset net (only with a spec that names it) ----
def net_reset_relays(out, items):
    """Every LOAD of reset net `net` (a synchroniser output inside the parent) moves to a leaf flop: assertion stays
    asynchronous, release goes through D-1 mid flops and one kept leaf flop per load group, so the whole domain of that
    net releases D clocks later, together.  Declaration lines and the synchroniser's own block are left alone.
    Fail closed: unknown net, a net the text assigns other than through its synchroniser, or no load."""
    rows = []
    for k, it in enumerate(items):
        net, clk, D = it["net"].strip(), it["clk"].strip(), int(it.get("stages", 3))
        if D < 2:
            raise GenError(f"net_reset_relay {net}: stages must be >= 2")
        base = net.split(" [")[0]
        if not re.search(rf"^  reg \[\d+:\d+\] {re.escape(base)} ;", out, re.M):
            raise GenError(f"net_reset_relay {net}: not a declared synchroniser pipe")
        tok = re.compile(re.escape(net))
        t = f"kvhw_nr{k}"
        groups, lines, cur, n = {}, out.split("\n"), None, 0

        def leaf(g):
            groups.setdefault(g, f"{t}_{g}")
            return groups[g]

        i = 0
        while i < len(lines):
            ln = lines[i]
            if ln.startswith("  always @") and tok.search(ln):
                # asynchronous use: group = the soft block of the flop this block resets
                body = ln + "\n" + lines[i + 1]
                m = re.search(r"if \(!%s\) (\\\S+|\w+)" % re.escape(net), body)
                if not m:
                    raise GenError(f"net_reset_relay {net}: unsupported always block at line {i + 1}")
                name = m.group(1).lstrip("\\")
                g = SOFT_BLOCK.search(name)
                q = leaf("s_" + re.sub(r"\W", "_", g.group(1) if g else "flat"))
                lines[i], c1 = tok.subn(q + " ", lines[i])
                lines[i + 1], c2 = tok.subn(q + " ", lines[i + 1])
                n += c1 + c2
                i += 2
                continue
            mi = re.match(r"\s*(?:qkd_hr_\w+|\w+\s+#\(.*?\))?\s*(host__\w+)\s*\($", ln) or re.match(r"\s*qkd_hr_\w+\s+(host__\w+)\s*\(", ln)
            if mi:
                cur = mi.group(1)[len("host__"):]
            if tok.search(ln):
                if re.match(r"\s*(wire|reg)\b", ln):
                    raise GenError(f"net_reset_relay {net}: appears in a declaration: {ln.strip()[:80]}")
                if re.match(r"\s*\.\w+\(", ln):
                    q = leaf("c_" + (cur or "inst"))
                elif ln.lstrip().startswith("assign"):
                    if re.match(rf"\s*assign\s+{re.escape(net)}\s*=", ln):
                        raise GenError(f"net_reset_relay {net}: net is assigned")
                    q = leaf("comb")
                else:
                    mc = re.search(r"\b(u_kvhw_\w+)\s*\(", ln)
                    if not mc:
                        raise GenError(f"net_reset_relay {net}: unsupported use: {ln.strip()[:100]}")
                    q = leaf("st_" + mc.group(1)[len("u_kvhw_"):])
                lines[i], c = tok.subn(q + " ", ln)
                n += c
            i += 1
        if not n:
            raise GenError(f"net_reset_relay {net}: no load")
        out = "\n".join(lines)
        decl, cells, prev = [], [f"  // HUBWI-RETIME reset tree on {net}: release through {D} flops, assertion asynchronous"], net + " "
        for j in range(D - 1):
            q = f"{t}_m{j}"
            decl.append(f"  wire {q};")
            cells.append(f"  kvhw_rflop u_{q} (.clk({clk}), .arst_n({prev}), .d({prev}), .q({q}));")
            prev = q
        for g, q in sorted(groups.items()):
            decl.append(f"  wire {q};")
            cells.append(f"  kvhw_rflop u_{q} (.clk({clk}), .arst_n({prev}), .d({prev}), .q({q}));")
        at = out.index("\n  wire ") + 1
        out = out[:at] + "\n".join(decl) + "\n" + out[at:]
        end = out.index("\nendmodule", out.index("module "))
        out = out[:end] + "\n" + "\n".join(cells) + out[end:]
        rows.append(dict(kind="net_reset_relay", net=net, stages=D, release_cycles=D, clk=clk, loads=n, leaves=sorted(groups)))
    return out, rows


def generate(src, wrappers_dir, spec):
    """wrappers from DIR/<module>/<module>.sv"""
    # spec "wrapper_overrides" {module: sibling wrappers dir} (opt-in; absent = every module from wrappers_dir)
    alt = (spec or {}).get("wrapper_overrides", {})
    return generate_text(src, lambda mod: ((Path(wrappers_dir).parent / alt[mod] if mod in alt else Path(wrappers_dir))
                                           / mod / f"{mod}.sv").read_text(), spec)


def generate_text(src, wrappers, spec):
    """-> (parent text, receipt dict); GenError on any rule.  wrappers: {module: wrapper text} or module -> text"""
    load = wrappers.__getitem__ if isinstance(wrappers, dict) else wrappers
    if MARK in src:
        raise GenError("source parent already carries parent_stations output")
    insts = {}
    for m in re.finditer(r"\n(\s*)(qkd_hr_\w+)\s+(host__\w+)\s*\((.*?)\n\s*\);", src, re.S):
        insts[m.group(3)] = (m.group(2), m.start(4), m.end(4))
    rows, edits, decl, cells = [], [], [], []
    plan = ([(s, "station") for s in spec.get("stations", [])] + [(l, "latch") for l in spec.get("latches", [])]
            + [(l, "input_station") for l in spec.get("input_stations", [])])
    for item, kind in plan:
        inst = item["inst"]
        if inst not in insts:
            raise GenError(f"{kind} {inst}: no such core instance in the parent")
        mod, a, b = insts[inst]
        ports = wrapper_ports(load(mod))
        body = src[a:b]
        conns = {m.group(1): m for m in re.finditer(r"\.(\w+)\((.*?)\)(?=,?\s*$)", body, re.M)}
        ck = conns.get("ck")
        if ck is None:
            raise GenError(f"{inst}: no .ck connection")
        clk = ck.group(2).strip()
        if kind == "station":
            names = sorted(p for p, (d, _) in ports.items() if d == "output" and any(p.startswith(x) for x in item["prefixes"]))
            empty = [x for x in item["prefixes"] if not any(p.startswith(x) for p in names)]
            if empty:
                raise GenError(f"station {inst}: prefix(es) {empty} match no output port")
            D = int(item.get("stages", 1))
            if D < 1:
                raise GenError(f"station {inst}: stages must be >= 1")
        else:
            names = list(item["ports"])
            D = int(item.get("stages", 1)) if kind == "input_station" else 0
        for p in names:
            if p not in ports:
                raise GenError(f"{kind} {inst}.{p}: not a port of {mod}")
            d, w = ports[p]
            if NEVER.search(p):
                raise GenError(f"{kind} {inst}.{p}: ready / reset ports are never stationed or latched")
            if (kind == "station") != (d == "output"):
                raise GenError(f"{kind} {inst}.{p}: is an {d}")
            m = conns.get(p)
            if m is None or not m.group(2).strip():
                raise GenError(f"{kind} {inst}.{p}: unconnected")
            expr = m.group(2).strip()
            if kind == "station" and not LVALUE.match(expr):
                raise GenError(f"station {inst}.{p}: connection {expr!r} is not a net / slice / concatenation of nets")
            tag = f"{inst[len('host__'):]}__{p}"
            wire = f"kvhw_{dict(station='st', latch='lk', input_station='is')[kind]}_{tag}"
            decl.append(f"  wire [{w - 1}:0] {wire};")
            if kind == "station":
                cells.append(f"  kvhw_dly #(.W({w}), .D({D})) u_{wire} (.clk({clk}), .d({wire}), .q({expr} ));")
            elif kind == "input_station":
                cells.append(f"  kvhw_dly #(.W({w}), .D({D})) u_{wire} (.clk({clk}), .d({expr} ), .q({wire}));")
            else:
                cells.append(f"  kvhw_lk #(.W({w})) u_{wire} (.clk({clk}), .d({expr} ), .q({wire}));")
            edits.append((a + m.start(2), a + m.end(2), wire))
            rows.append(dict(kind=kind, inst=inst, module=mod, port=p, dir=d, width=w, cycles=D, clk=clk, net=expr,
                             cell=f"u_{wire}"))
    if not rows and not spec.get("fifo_pipes") and not spec.get("reset_relays") and not spec.get("channels") and not spec.get("settle_gates"):
        raise GenError("empty spec")
    out = src
    for s, e, wire in sorted(edits, reverse=True):
        out = out[:s] + wire + out[e:]
    out, fdecl, fcells, fmods, frows = fifo_pipes(out, load, spec.get("fifo_pipes", []))
    out, rdecl, rcells, rrows = reset_relays(out, load, spec.get("reset_relays", []))
    out, gdecl, gcells, grows = reset_glue(out, spec.get("reset_glue"))
    rdecl, rcells, rrows = rdecl + gdecl, rcells + gcells, rrows + grows
    out, tdecl, tcells, trows = token_lock(out, spec.get("token_lock"))
    out, xdecl, xcells, xrows = guard_faults(out, spec.get("guard_faults"))
    tdecl, tcells, trows = tdecl + xdecl, tcells + xcells, trows + xrows
    out, cdecl, ccells, crows = channels(out, load, spec.get("channels", []))
    nst = sum(r["kind"] == "station" for r in rows)
    nlk = sum(r["kind"] == "latch" for r in rows)
    nis = sum(r["kind"] == "input_station" for r in rows)
    mods = MODS + ("".join(fmods) + FIFO_MOD if frows else "") + (RELAY_MOD if rrows else "") + (CHAN_MOD if crows else "")
    # declarations go before the first use (module body start), cells before endmodule
    if fdecl or rdecl or cdecl or tdecl:
        at = out.index("\n  wire ") + 1
        out = out[:at] + "  // KVT-HUBWI stage / relay nets\n" + "\n".join(fdecl + rdecl + tdecl + cdecl) + "\n" + out[at:]
    end = out.rindex("endmodule")
    out = (out[:end] + f"{MARK} {len(rows)} ports ({nst} stationed, {nlk} latched, {nis} input-stationed)\n"
           + "\n".join(decl + cells + fcells + rcells + tcells + ccells) + "\n" + out[end:])
    nrows = []
    if spec.get("net_reset_relays"):
        out, nrows = net_reset_relays(out, spec["net_reset_relays"])
        if not rrows:
            mods += RELAY_MOD
    grows = []
    if spec.get("settle_gates"):
        out, gdecl, gcells, grows = settle_gates(out, load, spec["settle_gates"], rrows)
        at = out.index("\n  wire ") + 1
        out = out[:at] + "  // KV-AREA-RST die-settle gate nets\n" + "\n".join(gdecl) + "\n" + out[at:]
        end = out.index("\nendmodule", out.rindex(MARK)) + 1      # before the parent module's own endmodule
        out = out[:end] + "\n".join(gcells) + "\n" + out[end:]
        mods += SETTLE_MOD
    out = out.rstrip("\n") + "\n" + mods
    rows = rows + frows + rrows + trows + crows + nrows + grows
    rec = dict(schema="kv-hubwi.parent_stations.v1", spec=spec,
               source_sha256=hashlib.sha256(src.encode()).hexdigest(),
               parent_sha256=hashlib.sha256(out.encode()).hexdigest(), rows=rows,
               declared_cycles={f"{r['inst']}.{r['port']}": r["cycles"] for r in rows if r["kind"] in ("station", "input_station", "channel")})
    return out, rec


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--spec")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--bypass", help="optional core-bypass file (default: none, output unchanged)")
    ap.add_argument("--out", help="output directory (required with --bypass; default DIR)")
    a = ap.parse_args(argv)
    if a.bypass and not a.out:
        print("PARENT_STATIONS_REFUSED --bypass needs --out (it never overwrites the bound parent)")
        return 2
    d = Path(a.dir)
    spec = json.loads(Path(a.spec or d / "parent_stations_spec.json").read_text())
    try:
        by = json.loads(Path(a.bypass).read_text()) if a.bypass else None
        if by:
            drop = {(x["inst"], x["prefix"]) for x in by.get("drop_fifo_pipes", [])}
            have = {(x["inst"], x["prefix"]) for x in spec.get("fifo_pipes", [])}
            if drop - have:
                raise GenError(f"drop_fifo_pipes: not in the spec: {sorted(drop - have)}")
            spec = dict(spec, fifo_pipes=[x for x in spec.get("fifo_pipes", []) if (x["inst"], x["prefix"]) not in drop])
        src = (d / "parent_src.sv").read_text()
        out, rec = generate(src, d / "wrappers_s", spec)
        if by:
            out, rows = core_bypass(out, lambda m: (d / "wrappers_s" / m / f"{m}.sv").read_text(), by["core_bypass"])
            rec = dict(rec, parent_sha256=hashlib.sha256(out.encode()).hexdigest(), bypass=by, rows=rec["rows"] + rows)
    except GenError as e:
        print(f"PARENT_STATIONS_REFUSED {e}")
        return 2
    txt = json.dumps(rec, indent=1) + "\n"
    if a.out:
        d = Path(a.out)
        d.mkdir(parents=True, exist_ok=True)
    if a.check:
        ok = (d / "parent.sv").read_text() == out and (d / "parent_stations.json").read_text() == txt
        print("PARENT_STATIONS_CHECK", "OK" if ok else "STALE")
        return 0 if ok else 1
    (d / "parent.sv").write_text(out)
    (d / "parent_stations.json").write_text(txt)
    print(f"PARENT_STATIONS {len(rec['rows'])} ports parent {rec['parent_sha256'][:12]} from {rec['source_sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
