#!/usr/bin/env python3
"""REP-KV (owner-approved KV redesign, 2026-12-03): the KV head-column TILE, odd column (kv3_hgcol_o).

    python3 -I gen_hgcol.py --src R5F_TREE --bind R5F_BIND --out DIR

One tile = the four ODD head_eighth cores of one head (e1, e3, e5, e7; columns B and D of kv3_hgi are the same netlist),
built with the core flow (gen_core_kit_kv.py --hard-children, cores nested untouched):
  * the eight 233-bit front -> station buses from the even column get ONE register at the tile W face (the one pipelined
    hop of the boundary), and every other input of the odd cores that varies in time (the reset release) is delayed by the
    same one cycle, so each core's outputs are exactly the flat outputs one cycle later;
  * the flat form's FIRST K-tree input stage (parent ot_qkh_head_kst_native u_kst0) of those eight lanes is removed in
    the receiving (even) tile: the stage has moved from behind the core to in front of it.  NET 0 added cycles.  (Padding
    instead is impossible: lanes 0 and 1 of the K-tree live inside the signed e0 core.)
  * the station outputs (kp / kpv / gf) leave from the cores' own port flops into the even tile's remaining kst rank;
  * feed-through budget per face = one rank of every bus that crosses the column (no new stations: the rank is one of
    the die stations the flat type already had);
  * per-tile clock tap plan (DIECOMP INPUT-SCHEMA v1.3b): soft-logic taps clk, clk_t1..t3 in the gaps between the cores,
    one tap clk_c<k> per nested core; the registers talking to a core hang on that core's tap branch (tap_banks.tcl), so
    CTS balances them against the core clock pin plus its Liberty internal clock delay.  All taps are co-timed die pins.
  * own reset tails, each fed by its OWN registered relay straight from the release port (one reset relay per tap region:
    relay and tail sit on one tap, so no reset pair crosses taps).  Same release edge as the flat form.
The input netlist is the sealed R5f bind of kv3_hgi (the DIECOMP / Codex migration seed); the generator extracts the
column wiring from it and refuses anything that is not the expected form (no logic between the cores).
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

PLAN_SHA = "11ede0580d2cb37da3675d34ddb1d874c3827c3a20de56690c6bad81f6335bb6"
W, H = 319.68, 1520.64
ODD = (1, 3, 5, 7)
CORE_SITE = {1: (77.76, 17.28, "MX"), 3: (77.76, 336.96, "R0"), 5: (43.2, 639.36, "R0"), 7: (43.2, 915.84, "R0")}
FT = 233
# feed-through budget: name -> (payload width, has epoch bit, direction)   a_ = E face in -> W face out, b_ = W -> E
THRU = [("a_ft0", 1, True, "a"), ("a_ft2", 48, True, "a"), ("a_ft5", 15, True, "a"),
        ("a_bt", 1559, False, "a"), ("a_be", 32, False, "a"),   # be: both heads' 16 e bits (eN[15:0] for column A, tN[1558:1543] for C)
       
        ("b_ft6", 1056, True, "b"), ("b_r0", 34, True, "b"), ("b_r1", 34, True, "b")]
CLK_XY = (160.008, 600.024)
SOFT_TAPS = {"clk": CLK_XY, "clk_t1": (160.008, 285.0), "clk_t2": (160.008, 885.0), "clk_t3": (160.008, 1325.0)}
CORE_TAPS = {1: ("clk_c1", 30.024, 125.28), 3: ("clk_c2", 30.024, 444.96), 5: ("clk_c3", 20.040, 747.36),
             7: ("clk_c4", 20.040, 1023.84)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- source netlist
def conns(c):
    out, i = {}, 0
    while True:
        m = re.compile(r"\.(\w+)\s*\(").search(c, i)
        if not m:
            return out
        j, d = m.end(), 1
        while d:
            d += {"(": 1, ")": -1}.get(c[j], 0)
            j += 1
        out[m.group(1)] = c[m.end():j - 1].strip()
        i = j


def instances(text):
    body = text[text.index(");\n", text.index("module kv3_hgi_part")) + 3:]
    body = re.sub(r"//.*", "", body)
    body = re.sub(r"\(\*.*?\*\)", "", body)
    out = {}
    for x in body.split(";"):
        m = re.match(r"^([A-Za-z_]\w*)\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*([A-Za-z_]\w*)\s*\((.*)\)$",
                     x.strip(), re.S)
        if m and m.group(1) not in ("wire", "assign", "input", "output", "logic"):
            out[m.group(3)] = (m.group(1), conns(m.group(4)), m.group(2) or "")
    return out


def column(insts, head):
    """the odd column of one head, checked: list of per-core records"""
    cores = []
    for k in ODD:
        mod, c, _ = insts[f"u_head{head}_e{k}"]
        even = rf"w_head{head}_e{k - 1}_g_front_\d_u_front_f_t"
        rec = dict(k=k, module=mod, stin={}, stk={}, clk=[], rst={}, strap=None)
        for port, e in c.items():
            m = re.match(r"g_t_(\d+)_u_(\w+?)__(\w+)$", port)
            if port == "strap_bsel":
                rec["strap"] = f"S_head{head}_e{k}_strap_bsel"
                assert e == rec["strap"] + "[1:0]", (port, e)
            elif m is None:
                raise SystemExit(f"unexpected core port {port}")
            elif m.group(3) == "clk":
                assert e == "clk", (port, e)
                rec["clk"].append(port)
            elif m.group(3) == "rst_n":
                r = re.match(r"rs_ri_head2_u_score_rst_n_r(\d+)\[0\]$", e)   # one spine for both heads
                assert r, (port, e)
                rec["rst"][port] = int(r.group(1))
            elif m.group(3) in ("cr_i", "dr_i"):
                want = "[232:217]" if m.group(3) == "cr_i" else "[216:0]"
                r = re.match(even + r"(\d)" + re.escape(want) + "$", e)
                assert r, ("stin is not a direct even-core bus", port, e)
                rec["stin"].setdefault(int(m.group(1)), {})[m.group(3)] = (port, e[:e.index("[")])
            else:
                assert e == f"w_head{head}_e{k}_g_t_{m.group(1)}_u_stk_{m.group(3)}", (port, e)
                rec["stk"].setdefault(int(m.group(1)), {})[m.group(3)] = port
        assert len(rec["stin"]) == 2 and len(rec["stk"]) == 2 and len(set(rec["rst"].values())) == 1, rec
        cores.append(rec)
    for k, r in zip(ODD, cores):
        n = r["rst"] and next(iter(r["rst"].values()))
        mod, c, p = insts[f"u_rs_ri_head2_u_score_rst_n_r{n}"]
        assert mod == "ot_dp_rtail" and ".D(3)" in p and c["a"] == "1'b1" and c["d"] == "ri_head2_u_score_rst_n_q[0]"
    return cores


def shape(cores):
    return [(r["module"], sorted(r["stin"]), sorted(p for d in r["stin"].values() for p, _ in d.values()),
             [(t, r["stin"][t]["cr_i"][1].split("_", 2)[2], r["stin"][t]["dr_i"][1].split("_", 2)[2]) for t in sorted(r["stin"])],
             sorted(r["clk"]), sorted(r["rst"])) for r in cores]


# ---------------------------------------------------------------- RTL
def ports(straps):
    """[(name, dir, width)] in order"""
    p = [("clk", "input", 1), ("rel_i", "input", 1)]
    p += [(n, "input", 1) for n in list(SOFT_TAPS)[1:] + [CORE_TAPS[k][0] for k in ODD]]
    for k in ODD:
        for j in (0, 1):
            p.append((f"fk_e{k}_{j}_i", "input", FT))
    for k in ODD:
        for j in (0, 1):
            p.append((f"kp_e{k}_{j}_o", "output", 34))
    for n, w, ep, _ in THRU:
        p.append((f"{n}_i", "input", w + ep))
        p.append((f"{n}_o", "output", w + ep))
    return p


def decl(name, d, w):
    rng = f"[{w - 1}:0] " if w > 1 else ""
    return f"    {d + ' ':7}wire {rng}{name}"


def tile_rtl(cores, strapv):
    s = ["// GENERATED by gen_hgcol.py (REP-KV): KV head-column tile, odd column.  Do not edit.",
         "`timescale 1ns/1ps", "`default_nettype none", "module kv3_hgcol_o #(",
         "    parameter integer FACE = 1,   // 1 = the tile W-face register on the even->odd buses (+1 cycle); 0 = LEC only",
         "    parameter integer MUT  = 0    // negative controls of the exactness bench only",
         ") ("]
    s.append(",\n".join(decl(*p) for p in ports(strapv)))
    s.append(");")
    s.append("    // own reset: every tail has its own registered relay(s) straight from rel_i (= the synchronised release of")
    s.append("    // the type's reset spine), placed and clocked with the tail (one reset relay per tap region)")
    s.append("    // Core: rel_c<k> then D=3: release one edge after the flat D=3 tails (all core inputs are delayed by one cycle)")
    ranks = [(next(iter(r["rst"].values())), r["k"]) for r in cores]
    assert len({n for n, _ in ranks}) == len(ranks), "two cores share a reset rank"
    for n, k in ranks:
        s.append(f"    (* keep *) reg rel_c{k};")
        s.append(f"    always @(posedge clk) rel_c{k} <= rel_i;")
        s.append(f"    wire rn_r{n};")
        s.append(f"    wire rd_r{n} = (MUT == 3) ? rel_i : rel_c{k};   // mutation 3: reset release not delayed with the data")
        s.append(f"    ot_dp_rtail #(.D(3)) u_rt_r{n} (.clk(clk), .a(1'b1), .d(rd_r{n}), .q(rn_r{n}));")
    s.append("    // feed-through valid bits: relay rs0 -> rs -> tail D=1 beside the epoch flop (release depth 3 from rel_i)")
    for n, _, ep, _ in THRU:
        if ep:
            s.append(f"    (* keep *) reg rs0_{n};")
            s.append(f"    always @(posedge clk) rs0_{n} <= rel_i;")
            s.append(f"    (* keep *) reg rs_{n};")
            s.append(f"    always @(posedge clk) rs_{n} <= rs0_{n};")
            s.append(f"    wire rn_{n};")
            s.append(f"    ot_dp_rtail #(.D(1)) u_rt_{n} (.clk(clk), .a(1'b1), .d(rs_{n}), .q(rn_{n}));")
    s.append("    // one pipelined hop at the tile boundary: the even->odd front buses")
    for r in cores:
        for j, t in enumerate(sorted(r["stin"])):
            n = f"fk_e{r['k']}_{j}"
            s.append(f"    wire [{FT - 1}:0] {n};")
            src = f"{n}_i"
            if r["k"] == 3 and j == 0:   # mutations: swapped bits / hop dropped on one bus
                src = f"(MUT == 1 ? {{{n}_i[{FT - 1}:2], {n}_i[0], {n}_i[1]}} : {n}_i)"
            s.append(f"    generate if (FACE == 1{' && MUT != 2' if (r['k'], j) == (5, 1) else ''}) begin : g_{n}")
            s.append(f"        reg [{FT - 1}:0] q;")
            s.append(f"        always @(posedge clk) q <= {src};")
            s.append(f"        assign {n} = q;")
            s.append(f"    end else begin : w_{n}")
            s.append(f"        assign {n} = {src};")
            s.append("    end endgenerate")
    s.append("    // signed head_eighth cores, nested untouched")
    for r in cores:
        c = [f".{p}(clk)" for p in r["clk"]]
        c += [f".{p}(rn_r{v})" for p, v in r["rst"].items()]
        for j, t in enumerate(sorted(r["stin"])):
            n = f"fk_e{r['k']}_{j}"
            c.append(f".{r['stin'][t]['cr_i'][0]}({n}[232:217])")
            c.append(f".{r['stin'][t]['dr_i'][0]}({n}[216:0])")
        for j, t in enumerate(sorted(r["stk"])):
            o = f"kp_e{r['k']}_{j}_o"
            st = r["stk"][t]
            c += [f".{st['kp_o']}({o}[31:0])", f".{st['kpv_o']}({o}[32])", f".{st['gf_o']}({o}[33])"]
        c.append(f".strap_bsel(2'b{strapv[r['k']]})")
        s.append(f"    {r['module']} u_e{r['k']} (\n        " + ",\n        ".join(c) + ");")
    s.append("    // feed-through budget: one rank per bus crossing the column")
    for n, w, ep, _ in THRU:
        if ep:
            s.append(f"    ot_dp_st #(.W({w})) u_ft_{n} (.clk(clk), .rst_n(rn_{n}), .d({n}_i[{w - 1}:0]), .ea({n}_i[{w}]), "
                     f".q({n}_o[{w - 1}:0]), .eq({n}_o[{w}]));")
        else:
            s.append(f"    reg [{w - 1}:0] {n}_q;")
            s.append(f"    always @(posedge clk) {n}_q <= {n}_i;")
            s.append(f"    assign {n}_o = {n}_q;")
    s += ["endmodule", "`default_nettype wire", ""]
    return "\n".join(s)


def gold_rtl(insts, cores, strapv):
    """the same column exactly as the flat R5f wrapper wires it (verbatim connections, nets renamed to tile ports)"""
    head = 2
    ren = {}
    for r in cores:
        for j, t in enumerate(sorted(r["stin"])):
            assert r["stin"][t]["cr_i"][1] == r["stin"][t]["dr_i"][1]
            ren[r["stin"][t]["cr_i"][1]] = f"fk_e{r['k']}_{j}_i"
    s = ["// GENERATED: the odd column as the sealed R5f flat wrapper wires it (gold of the exactness bench)",
         "`timescale 1ns/1ps", "module hgcol_o_gold ("]
    s.append(",\n".join(decl(*p) for p in ports(strapv) if not p[0].startswith(("a_", "b_"))))
    s.append(");")
    s.append("    wire [0:0] ri_q = rel_i;")
    for n in sorted({n for r in cores for n in r["rst"].values()}):
        _, c, p = insts[f"u_rs_ri_head{head}_u_score_rst_n_r{n}"]
        s.append(f"    wire [0:0] rs_ri_head{head}_u_score_rst_n_r{n};")
        s.append(f"    ot_dp_rtail {p} u_rs_r{n} (.clk(clk), .a(1'b1), .d(ri_q[0]), .q(rs_ri_head{head}_u_score_rst_n_r{n}[0]));")
    for r in cores:
        mod, c, _ = insts[f"u_head{head}_e{r['k']}"]
        cc = []
        for port, e in c.items():
            if port == "strap_bsel":
                e = f"2'b{strapv[r['k']]}"
            else:
                for a, b in ren.items():
                    if e == a or e.startswith(a + "["):
                        e = b + e[len(a):]
                        break
            cc.append(f".{port}({e})")
        for t in sorted(r["stk"]):
            for f, n in (("kp_o", 32), ("kpv_o", 1), ("gf_o", 1)):
                s.append(f"    wire [{n - 1}:0] w_head{head}_e{r['k']}_g_t_{t}_u_stk_{f};")
        s.append(f"    {mod} u_e{r['k']} (\n        " + ",\n        ".join(cc) + ");")
        for j, mt in enumerate(sorted(r["stk"])):
            # the lane number of the die is the parent's (a reused master keeps its own port names)
            net = f"w_head{head}_e{r['k']}_g_t_{mt}_u_stk_kp_o[31:0]"
            lane = [n for n, (m2, c2, _) in insts.items()
                    if m2 == "ot_qkh_head_kst_native" and c2.get("kp_i") == net]
            assert len(lane) == 1 and lane[0].endswith("_u_kst0"), (net, lane)
            t = int(re.search(r"_g_t_(\d+)_u_kst0$", lane[0]).group(1))
            for st in (0, 1):
                m2, c2, p2 = insts[f"u_head{head}_g_t_{t}_u_kst{st}"]
                assert m2 == "ot_qkh_head_kst_native" and ".D(1)" in p2.replace(" ", "")
                if st == 0:
                    assert c2["kp_i"] == net, (t, c2["kp_i"])
                    for f, n in (("kp_o", 32), ("kpv_o", 1), ("gf_o", 1)):
                        s.append(f"    wire [{n - 1}:0] w_head{head}_g_t_{t}_u_kst0_{f};")
                cc2 = dict(c2)
                if st == 1:
                    o = f"kp_e{r['k']}_{j}_o"
                    cc2.update(kp_o=o + "[31:0]", kpv_o=o + "[32]", gf_o=o + "[33]")
                s.append(f"    ot_qkh_head_kst_native {p2} u_t{t}_kst{st} (" +
                         ", ".join(f".{a}({b})" for a, b in cc2.items()) + ");")
    s += ["endmodule", ""]
    return "\n".join(s)


def core_stubs(cores, lefs):
    """behavioural stand-ins of the black-boxed cores for the wrapper-equivalence bench: every output is a registered
    mix of all inputs and the strap, so a swapped bit or a lane arriving at a different cycle changes the outputs"""
    out = []
    done = set()
    for r in cores:
        m = r["module"]
        if m in done:
            continue
        done.add(m)
        pr = ["    input wire " + p for p in r["clk"]] + ["    input wire " + p for p in r["rst"]]
        pr.append("    input wire [1:0] strap_bsel")
        body = []
        for t in sorted(r["stin"]):
            cr, dr = r["stin"][t]["cr_i"][0], r["stin"][t]["dr_i"][0]
            st = r["stk"][t]
            pr += [f"    input wire [15:0] {cr}", f"    input wire [216:0] {dr}",
                   f"    output reg [31:0] {st['kp_o']}", f"    output reg {st['kpv_o']}", f"    output reg {st['gf_o']}"]
            rst = next(p for p in r["rst"] if p.startswith(f"g_t_{t}_u_stk"))
            body.append(
                f"    wire [233:0] x{t} = {{1'b0, {cr}, {dr}}};\n"
                f"    wire [33:0] h{t} = x{t}[33:0] ^ {{x{t}[66:34], x{t}[67]}} ^ x{t}[101:68] ^ {{x{t}[134:102], x{t}[135]}}"
                f" ^ x{t}[169:136] ^ {{x{t}[202:170], x{t}[203]}} ^ {{4'b0, x{t}[233:204]}} ^ {{32'b0, strap_bsel}};\n"
                f"    reg [15:0] ph{t};   // free-running phase since this core's own reset release\n"
                f"    always @(posedge {r['clk'][0]}) ph{t} <= {rst} ? ph{t} + 16'd1 : 16'd0;\n"
                f"    always @(posedge {r['clk'][0]}) {{{st['gf_o']}, {st['kpv_o']}, {st['kp_o']}}} <= {rst} ? h{t} ^ {{18'b0, ph{t}}} : 34'b0;")
        out.append(f"module {m} (\n" + ",\n".join(pr) + "\n);\n" + "\n".join(body) + "\nendmodule\n")
    return "\n".join(out)


def tb_rtl(strapv):
    p = [q for q in ports(strapv) if not q[0].startswith(("a_", "b_"))]
    ins = [q for q in p if q[1] == "input" and q[0] != "rel_i" and not q[0].startswith("clk")]
    # the receiving (even) tile keeps exactly one kst rank on these lanes
    outs = [q for q in p if q[1] == "output"]
    s = ["`timescale 1ns/1ps", "module tb #(parameter integer MUT = 0, parameter integer KD = 1);", "    reg clk = 0; always #5 clk = ~clk;",
         "    reg rel_i = 0;"]
    for n, _, w in ins:
        s.append(f"    reg [{w - 1}:0] {n} = 0;")
    for n, _, w in outs:
        s.append(f"    wire [{w - 1}:0] {n}_g, {n}_t, {n}_c;")
        s.append(f"    ot_qkh_head_kst_native #(.D(KD)) k_{n} (.clk(clk), .kp_i({n}_c[31:0]), .kpv_i({n}_c[32]), "
                 f".gf_i({n}_c[33]), .kp_o({n}_t[31:0]), .kpv_o({n}_t[32]), .gf_o({n}_t[33]));")
    for n, w, ep, _ in THRU:
        s.append(f"    reg [{w + ep - 1}:0] {n}_i = 0, {n}_p = 0;\n    wire [{w + ep - 1}:0] {n}_o;")
    s.append("    hgcol_o_gold g (.clk(clk), .rel_i(rel_i)," + ",".join(f".{n}({n})" for n, _, _ in ins) + "," +
             ",".join(f".{n}({n}_g)" for n, _, _ in outs) + ");")
    s.append("    kv3_hgcol_o #(.MUT(MUT)) t (.clk(clk), .rel_i(rel_i)," + ",".join(f".{n}({n})" for n, _, _ in ins) + "," +
             ",".join(f".{n}({n}_c)" for n, _, _ in outs) + "," +
             ",".join(f".{n}_i({n}_i), .{n}_o({n}_o)" for n, _, _, _ in THRU) + ");")
    for n, w, ep, _ in THRU:
        s.append(f"    always @(posedge clk) {n}_p <= {n}_i;")
    s.append("    integer cyc = 0, err = 0, terr = 0, i, nz = 0;")
    s.append("    task rnd; begin")
    for n, _, w in ins:
        s.append(f"        for (i = 0; i < {w}; i = i + 1) {n}[i] = $urandom;")
    for n, w, ep, _ in THRU:
        s.append(f"        for (i = 0; i < {w + ep}; i = i + 1) {n}_i[i] = $urandom;")
    s.append("    end endtask")
    s.append("    always @(negedge clk) begin\n        cyc = cyc + 1; rnd; if (cyc == 5) rel_i = 1;")
    s.append("        if (cyc > 20) begin")
    for n, _, _ in outs:
        s.append(f"            if ({n}_g !== {n}_t) err = err + 1; if ({n}_t != 0) nz = nz + 1;")
    s.append("        end\n    end")
    s.append("    always @(posedge clk) begin #2; if (cyc > 20) begin")
    for n, w, ep, _ in THRU:
        s.append(f"        if ({n}_o !== {n}_p) terr = terr + 1;")
    s.append("    end end")
    s.append('    initial begin repeat (2000) @(posedge clk); $display("HGCOL_O KD=%0d MUT=%0d cycles=%0d mismatches=%0d thru=%0d '
             'nonzero=%0d %s", KD, MUT, cyc, err, terr, nz, (err == 0 && terr == 0 && nz > 1000) ? "PASS" : "FAIL"); $finish; end')
    s.append("endmodule\n")
    return "\n".join(s)


# ---------------------------------------------------------------- views of the cores, pins, kit inputs
def lef_pins(path):
    s = Path(path).read_text()
    w, h = map(float, re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", s).groups())
    out = {}
    for n, body in re.findall(r"^\s*PIN\s+(\S+)(.*?)END\s+\1\s*$", s, re.S | re.M):
        r = re.search(r"LAYER\s+(\S+)\s*;\s*RECT\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", body)
        if r:
            x0, y0, x1, y1 = map(float, r.groups()[1:])
            out[n.replace("\\", "")] = (r.group(1), (x0 + x1) / 2, (y0 + y1) / 2)
    return w, h, out


def m4(y):
    return 0.024 + round((y - 0.024) / 0.048) * 0.048


def make_pins(cores, views):
    pins, used = [], {"W": set(), "E": set()}

    def put(face, name, y):
        k = round((y - 0.024) / 0.048)
        step = 0
        while k + step in used[face] or k - step in used[face]:
            if k + step not in used[face]:
                k += step
                break
            if k - step not in used[face]:
                k -= step
                break
            step += 1
        used[face].add(k)
        pins.append(dict(name=name, layer="M4", x=0.0 if face == "W" else W, y=round(0.024 + k * 0.048, 3)))

    low = {}
    for r in cores:
        k = r["k"]
        _, ch, lp = lef_pins(views[r["module"]])
        ox, oy, orient = CORE_SITE[k]
        ty = lambda y: oy + (ch - y if orient == "MX" else y)
        for j, t in enumerate(sorted(r["stin"])):
            for key, base, n in (("dr_i", 0, 217), ("cr_i", 217, 16)):
                port = r["stin"][t][key][0]
                for b in range(n):
                    layer, x, y = lp[f"{port}[{b}]"]
                    assert x < 1.0, (port, "stin pin not on the W face")
                    put("W", f"fk_e{k}_{j}_i[{base + b}]", ty(y))
        for j, t in enumerate(sorted(r["stk"])):
            st = r["stk"][t]
            bits = [(f"{st['kp_o']}[{b}]", b) for b in range(32)] + [(st["kpv_o"], 32), (st["gf_o"], 33)]
            for nm, b in bits:
                layer, x, y = lp.get(nm) or lp[nm + "[0]"]
                name = f"kp_e{k}_{j}_o[{b}]"
                if x < 1.0:
                    put("W", name, ty(y))
                else:   # S-face core pin: leave in the gap on the side the core's S face points to
                    low.setdefault(k, []).append(name)
    for k, names in low.items():
        ox, oy, orient = CORE_SITE[k]
        y0 = oy - 3.0 - len(names) * 0.192 if orient == "R0" else oy + 216 + 3.0
        for i, name in enumerate(names):
            put("W", name, y0 + i * 0.192)
    # feed-through: the same y on both faces (abutting tiles align), in the horizontal gaps between the cores
    gaps = [(235.5, 334.8), (555.2, 637.2), (857.6, 913.6), (1134.0, 1514.0)]
    taken = used["W"] | used["E"]
    slots = []
    for lo, hi in gaps:
        k = int((lo - 0.024) / 0.048) + 1
        while 0.024 + k * 0.048 < hi:
            if all(k + d not in taken for d in range(-1, 2)):
                slots.append(k)
                k += 4
            else:
                k += 1
    bits = [(n, b) for n, w, ep, _ in THRU for b in range(w + ep)]
    if len(slots) < len(bits):
        raise SystemExit(f"feed-through budget: {len(bits)} bits, {len(slots)} slots")
    for i, (n, b) in enumerate(bits):
        k = slots[i * len(slots) // len(bits)]
        y = round(0.024 + k * 0.048, 3)
        inface = "E" if n.startswith("a_") else "W"
        for face, port in ((inface, f"{n}_i"), ("W" if inface == "E" else "E", f"{n}_o")):
            used[face].add(k)
            pins.append(dict(name=f"{port}[{b}]", layer="M4", x=0.0 if face == "W" else W, y=y))
    for n, (x, y) in SOFT_TAPS.items():
        pins.append(dict(name=n, layer="M5", x=x, y=y))
    for n, x, y in CORE_TAPS.values():
        pins.append(dict(name=n, layer="M5", x=x, y=y))
    pins.append(dict(name="rel_i", layer="M4", x=0.0, y=m4(596.0)))
    return pins, dict(slots=len(slots), thru_bits=len(bits))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    ap.add_argument("--bind", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--repo", type=Path, help="repository root: core views are read there, kit paths are repo-relative")
    a = ap.parse_args()
    plan_path = a.src / "physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-PUB-R5-F.json"
    assert sha(plan_path) == PLAN_SHA, "not the R5f plan of the migration seed"
    plan = json.loads(plan_path.read_text())
    wrap = a.bind / "rtl/kv3_hgi_part.sv"
    text = wrap.read_text()
    insts = instances(text)
    c2, c3 = column(insts, 2), column(insts, 3)
    assert shape(c2) == shape(c3), "columns B and D are not one netlist"
    strapv = {}
    for k in ODD:
        v = [re.search(rf"parameter \[1:0\] S_head{h}_e{k}_strap_bsel = 2'b([01]{{2}})", text).group(1) for h in (2, 3)]
        assert v[0] == v[1]
        strapv[k] = v[0]
    hcs = {h["module"]: h for h in plan["partition_types"]["kv3_hgi"]["hard_cores"]}
    repo = (a.repo or a.src).resolve()
    views = {m: repo / hcs[m]["lef"] for m in sorted({r["module"] for r in c2})}
    o = a.out
    (o / "rtl").mkdir(parents=True, exist_ok=True)
    (o / "tb").mkdir(exist_ok=True)
    (o / "kit_rtl/kv3_hgcol").mkdir(parents=True, exist_ok=True)
    (o / "rtl/kv3_hgcol_o.sv").write_text(tile_rtl(c2, strapv))
    cells = (a.bind / "rtl/bind_cells.sv").read_text()
    sub = []
    for m in ("ot_dp_st", "ot_dp_rtail"):
        sub.append(re.search(rf"^module {m}\b.*?^endmodule", cells, re.M | re.S).group(0))
    (o / "rtl/hgcol_cells.sv").write_text("`timescale 1ns/1ps\n// verbatim from the R5f bind_cells.sv\n" + "\n".join(sub) + "\n")
    (o / "tb/gold.sv").write_text(gold_rtl(insts, c2, strapv))
    (o / "tb/kst.sv").write_text((repo / "rtl/qwen_sys/split_20261014/ot_qkh_head_kst.sv").read_text())
    (o / "tb/stubs.sv").write_text(core_stubs(c2, views))
    (o / "tb/tb.sv").write_text(tb_rtl(strapv))
    pins, budget = make_pins(c2, views)
    assert len({p["name"] for p in pins}) == len(pins)
    (o / "pins_o.json").write_text(json.dumps(dict(schema="opentallas.die_plan.core_pins.v1", core="kv3_hgcol_o",
                                                   pins=pins)) + "\n")
    def rel(p):
        p = p.resolve()
        return str(p.relative_to(repo)) if p.is_relative_to(repo) else str(p)

    decls, cls = {}, {}
    for n, d, w in ports(strapv):
        decls[n] = [d, w - 1, 0]
        for b in range(w):
            cls[n if w == 1 else f"{n}[{b}]"] = "clk" if n.startswith("clk") else ("in" if d == "input" else "out")
    assert set(cls) == {p["name"] for p in pins}, "pins file and ports differ"
    (o / "kv3_hgcol_o_core.json").write_text(json.dumps(dict(
        schema="opentallas.kv.core_rtl.v1", module="kv3_hgcol_o", type="kv3_hgcol", inst="o", port_decl=decls,
        pin_class=cls, report=dict(straps=[], added=[], gap_bits=[], clock_nets=None),
        files=[rel(o / "rtl/kv3_hgcol_o.sv"), rel(o / "rtl/hgcol_cells.sv")]), indent=1) + "\n")
    outs = [f"kp_e{k}_{j}_o" for k in ODD for j in (0, 1)]
    (o / "recipes_tile.json").write_text(json.dumps({
        "_default": {"util": 0.55, "sigmax": "M7", "face_flops": True},
        "kv3_hgcol_o": {
            "timed_face": {"buses": outs + ["rel_i"], "ruling": "REP-KV tile contract (owner-approved KV redesign 2026-12-03)",
                           "reason": "driven directly by the signed head_eighth cores' own port flops (stk kp/kpv/gf); "
                                     "the tile adds no logic; timed through the signed child ETM.  rel_i: one synchronised "
                                     "release into a relay flop at each tap region (timed port -> flop)"},
            "face_skip": ["rel_i"],
            # construct 3: face-in hold / setup timed against the neighbouring tiles' own clock (measured, seam.py)
            **({"seam_in_min": "physical/die_plan/qwen_kvsys/tiles/seam/seam_in_min_o.json"}
               if (repo / "physical/die_plan/qwen_kvsys/tiles/seam/seam_in_min_o.json").is_file() else {}),
            "clock_taps": {"core_taps": [[CORE_TAPS[k][0], f"u_e{k}"] for k in ODD], "follow": ["^(rel_c|u_rt_|rs0_|rs_)"]},
            "ft_pairs": [[f"{n}_i", f"{n}_o"] for n, _, _, _ in THRU]}}, indent=1) + "\n")
    (o / "kit_rtl/kv3_hgcol/kit_rtl.json").write_text('{"hard_macros": {}}\n')
    children = {m: str(Path(hcs[m]["lef"]).parent) for m in views}
    (o / "hard_children_o.json").write_text(json.dumps(dict(
        module="kv3_hgcol_o", outline_um=[W, H], children=children,
        blocks=[dict(inst=f"u_e{r['k']}", master=r["module"], x=CORE_SITE[r["k"]][0], y=CORE_SITE[r["k"]][1],
                     orient=CORE_SITE[r["k"]][2]) for r in c2]), indent=1) + "\n")
    clock = plan["clock"] if "clock" in plan else {}
    (o / "plan_tile.json").write_text(json.dumps(dict(
        die=dict(period_ps=plan["die"]["period_ps"]),
        clock=dict(insertion_ps=250.0, insertion_tol_ps=40.0),
        partition_types=dict(kv3_hgcol=dict(hard_cores=[dict(inst="o", module="kv3_hgcol_o", outline_um=[W, H],
                                                              pins_file="pins_o.json")]))), indent=1) + "\n")
    (o / "provenance.json").write_text(json.dumps(dict(
        plan_sha256=PLAN_SHA, wrapper="KV-PUB-R5/combF/gateF/bind/rtl/kv3_hgi_part.sv (epyc10)", wrapper_sha256=sha(wrap), columns_identical=["head2 odd", "head3 odd"],
        core_views={m: sha(v) for m, v in views.items()}, pins=len(pins), budget=budget,
        die_clock_keys=sorted(clock)), indent=1) + "\n")
    print(json.dumps(dict(pins=len(pins), budget=budget, straps=strapv, children=children)))


if __name__ == "__main__":
    main()
