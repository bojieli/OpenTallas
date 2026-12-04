#!/usr/bin/env python3
"""REP-KV: the EVEN head-column tiles kv3_hgcol_ea (column A, far from the east strip) and kv3_hgcol_ec (column C, near).

    python3 -I gen_hgcol_even.py --src R5F_SEED --bind R5F_BIND --repo REPO --odd ODD_DIR --out DIR

The tile is the flat R5f wiring of one head's even column, verbatim instance statements of the sealed bind, with:
  * own reset: one face flop on the release, tails D=2 (same release edge as the flat D=3 tails);
  * the broadcast taps the column's own feed-through bus (a_bt/a_be).  The die ranks a signal passes to reach a column
    replace stations the flat type had in front of it: column A (3 ranks: D, C, B) has NO local gather stage, column C
    (1 rank: D) keeps two of the three.  Total depth 3 for both, as flat;
  * the head result leaves on the W->E feed-through bus: column A drives b_r0_o from the score flops (ranks B, C, D
    follow = 3 stages, flat s1 + s2 + output station), column C drives b_r1_o after its two relays (+ rank D = 3).
    The east strip therefore has no output station for the two result buses;
  * the eight odd-lane K-tree inputs keep ONE parent stage (u_kst1): their first stage moved into the odd tile;
  * one rank of every other bus crossing the column.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_hgcol as G   # noqa: E402

W, H, THRU, ODD = G.W, G.H, G.THRU, G.ODD
EVEN = (0, 2, 4, 6)
VAR = dict(kv3_hgcol_ea=dict(head=2, far=True, e_lo=0), kv3_hgcol_ec=dict(head=3, far=False, e_lo=16))
GATHER = {2: ["u_hst2_g", "u_hst2_t1", "u_hst2_t2"], 3: ["u_hst3_g", "u_head2_u_ftg", "u_hst3_t2"]}
RESULT = {2: ["u_hst2_s1", "u_hst2_s2"], 3: ["u_hst3_s1", "u_head2_u_fts"]}
CORE_SITE = {0: (73.44, 17.28, "MX"), 2: (73.44, 388.8, "R0"), 4: (73.44, 656.64, "R0"), 6: (73.44, 941.76, "R0")}
CLK_XY = (160.008, 630.024)
# tap plan (DIECOMP v1.3b): soft taps in the gaps between the cores, one tap per nested core at its mid height
SOFT_TAPS = {"clk": CLK_XY, "clk_t1": (160.008, 311.04), "clk_t2": (160.008, 908.28), "clk_t3": (160.008, 1337.04)}
CORE_TAPS = {0: ("clk_c1", 30.024, 125.28), 2: ("clk_c2", 30.024, 496.8), 4: ("clk_c3", 30.024, 764.64),
             6: ("clk_c4", 30.024, 1049.76)}
VIEW = {"kv3_head_eighth_e0": "physical/die_plan/qwen_kvsys/hgclk_1030/views/kv3_head_eighth_e0",
        "kv3_head_eighth_e2": "physical/die_plan/qwen_kvsys/plan_of_record/views_e2s/kv3_head_eighth_e2",
        "kv3_head_eighth_e6": "physical/die_plan/qwen_kvsys/hgclk_1030/views/kv3_head_eighth_e6_37e42e90"}


def statements(text):
    """instance name -> full statement text (attributes stripped)"""
    body = text[text.index(");\n", text.index("module kv3_hgi_part")) + 3:]
    body = re.sub(r"//.*", "", body)
    body = re.sub(r"\(\*.*?\*\)", "", body)
    out = {}
    for x in body.split(";"):
        x = x.strip()
        m = re.match(r"^([A-Za-z_]\w*)\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*([A-Za-z_]\w*)\s*\(", x)
        if m and m.group(1) not in ("wire", "assign", "input", "output", "logic"):
            out[m.group(3)] = x
    widths = {n: (int(w) + 1 if w else 1) for w, n in re.findall(r"\bwire\s*(?:\[(\d+):0\])?\s*([A-Za-z_]\w*)\s*[;=]", body)}
    return out, widths


def outport(mod, port):
    if mod.startswith("kv3_head"):
        return bool(re.search(r"__(f_t2|f_t3|kp_o|kpv_o|gf_o|sc_d|sc_f|g_f|pack_fault)$", port))
    if mod in ("ot_dp_rtail", "ot_dp_lk", "ot_dp_dly"):
        return port == "q"
    if mod == "qkh_head_gather_stage":
        return port in ("ti_b", "e_b")
    if mod == "qkh_head_sstage":
        return port == "s_b"
    return port.endswith("_o") or port == "kt_rst_n"


def nets(e):
    e = re.sub(r"\d+'[bhd][0-9a-fA-F_xz]+", "", re.sub(r"\[[^\]]*\]", "", e))
    return re.findall(r"[A-Za-z_]\w*", e)


def select(insts, head):
    """the flat column: every instance of this head's even column, found by name and closed over its reset tails"""
    sel = [f"u_head{head}_e{k}" for k in EVEN]
    sel += sorted(n for n in insts if re.match(rf"u_lk_nk_head{head}_e[0246]_", n))
    sel += sorted((n for n in insts if re.match(rf"u_head{head}_g_t_\d+_u_kst[01]$", n)),
                  key=lambda n: (int(n.split("_g_t_")[1].split("_")[0]), n))
    sel += [f"u_pc_lp_head{head}_u_score_pack_fault_0", f"u_head{head}_u_score"] + GATHER[head] + RESULT[head]
    used = {x for n in sel for p, e in insts[n][1].items() if not outport(insts[n][0], p) for x in nets(e)}
    sel += sorted(n for n, (m, c, _) in insts.items() if m == "ot_dp_rtail" and nets(c["q"])[0] in used)
    return sel


def odd_driven(insts, head):
    """lane kst0 instances whose input is an ODD core of this head -> (odd core k, lane j in the odd tile)"""
    odd = G.column(insts, head)
    out = {}
    for r in odd:
        for j, mt in enumerate(sorted(r["stk"])):
            net = f"w_head{head}_e{r['k']}_g_t_{mt}_u_stk_kp_o[31:0]"
            lane = [n for n, (m, c, _) in insts.items() if m == "ot_qkh_head_kst_native" and c.get("kp_i") == net]
            assert len(lane) == 1
            out[lane[0]] = (r["k"], j, r, mt)
    return odd, out


BC_STAGE = False      # --bc-stage
LK_FLOP = False       # --lk-flop
RES_STAGE = False     # --res-stage
MID_BT = False        # --mid-bt
STAGED = []


def ports(var):
    p = [("clk", "input", 1), ("rel_i", "input", 1), ("strap_hid", "input", 2)]
    p += [(n, "input", 1) for n in list(SOFT_TAPS)[1:] + [CORE_TAPS[k][0] for k in EVEN]]
    for k in ODD:
        for j in (0, 1):
            p.append((f"fk_e{k}_{j}_o", "output", G.FT))
    for k in ODD:
        for j in (0, 1):
            p.append((f"kp_e{k}_{j}_i", "input", 34))
    for n, w, ep, _ in THRU:
        p.append((f"{n}_i", "input", w + ep))
        p.append((f"{n}_o", "output", w + ep))
    return p


def split_be(text_):
    """a_be[31:0] -> a_be0 (bits 15:0) and a_be1 (31:16) in the emitted tile text / pin names"""
    text_ = re.sub(r"\ba_be_([io])\[(\d+):(\d+)\]",
                   lambda m: f"a_be{int(m.group(3)) // 16}_{m.group(1)}[{int(m.group(2)) % 16}:{int(m.group(3)) % 16}]", text_)
    return re.sub(r"\ba_be_([io])\[(\d+)\]", lambda m: f"a_be{int(m.group(2)) // 16}_{m.group(1)}[{int(m.group(2)) % 16}]", text_)


def build(insts, stm, widths, text, var, gold=False):
    v = VAR[var]
    head, far = v["head"], v["far"]
    odd, lanes = odd_driven(insts, head)
    sel = select(insts, head)
    drop = set()
    ren = {}        # source net (whole expression head) -> replacement
    # odd lanes: the odd tile's buses
    for k0, (k, j, r, mt) in lanes.items():
        kk, jj = k, j
        for f, s in (("kp_o", "[31:0]"), ("kpv_o", "[32]"), ("gf_o", "[33]")):
            ren[f"w_head{head}_e{k}_g_t_{mt}_u_stk_{f}"] = (f"kp_e{kk}_{jj}_i", s)
        if not gold:
            drop.add(k0)
            t = k0.split("_g_t_")[1].split("_")[0]
            for f, s in (("kp_o", "[31:0]"), ("kpv_o", "[32]"), ("gf_o", "[33]")):
                ren[f"w_head{head}_g_t_{t}_u_kst0_{f}"] = (f"kp_e{kk}_{jj}_i", s)
        for jj2, tt in enumerate(sorted(r["stin"])):
            src = r["stin"][tt]["cr_i"][1]           # the even core's front bus feeding this odd station
            ren["__out__" + src] = f"fk_e{k}_{jj2}_o"
    g, rs = GATHER[head], RESULT[head]
    bc_t, bc_e = ("a_bt_i", ""), ("a_be_i", f"[{v['e_lo'] + 15}:{v['e_lo']}]")
    if gold:
        bc_t, bc_e = ("g_bc_t", ""), ("g_bc_e", "")
    if not gold:
        # column A: all three gather stages and both result relays are die ranks; column C: only the first gather stage is
        gone = g if far else g[:1]
        drop |= set(gone) | (set(rs) if far else set())
        last = insts[gone[-1]][1]
        ren[nets(last["ti_b"])[0]] = bc_t
        ren[nets(last["e_b"])[0]] = bc_e
    port_list = ports(var)
    body = []
    for n in sel:
        if n in drop:
            continue
        mod, c, params = insts[n]
        cc = {}
        for port, e in c.items():
            if n == g[0] and port == "ti_a":
                e = bc_t[0] + bc_t[1]
            elif n == g[0] and port == "e_a":
                e = bc_e[0] + bc_e[1]
            elif port == "strap_hid":
                e = "strap_hid"
            elif port == "strap_bsel":
                p = e.split("[")[0]
                e = "2'b" + re.search(rf"parameter \[1:0\] {p} = 2'b([01]{{2}})", text).group(1)
            elif mod == "ot_dp_rtail" and port == "d":
                assert e == "ri_head2_u_score_rst_n_q[0]", (n, e)
                e = "rel_i" if gold else f"rl_{n}"
            else:
                def sub(m):
                    name, rng = m.group(1), m.group(2) or ""
                    if name not in ren:
                        return m.group(0)
                    new, s = ren[name]
                    if s and rng:       # compose a slice of a net that is itself a slice of the new bus
                        sb = [int(x) for x in s[1:-1].split(":")]
                        rb = [int(x) for x in rng[1:-1].split(":")]
                        lo = sb[-1]
                        assert rb[0] <= sb[0] - lo, (n, port, m.group(0), s)
                        return new + (f"[{rb[0] + lo}:{rb[-1] + lo}]" if len(rb) == 2 else f"[{rb[0] + lo}]")
                    return new + (rng or s)
                e = re.sub(r"\b([A-Za-z_]\w*)(\[[^\]]*\])?", sub, e)
            cc[port] = e
        if mod == "ot_dp_rtail" and not gold:
            params = params.replace(".D(3)", ".D(2)")
            assert ".D(2)" in params
        body.append((n, mod, params, cc))
    return port_list, body, ren, sel, lanes


def declare(body, widths, ports_, extra=()):
    known = {p[0] for p in ports_} | set(extra) | {"clk"}
    used = []
    for n, mod, params, cc in body:
        for port, e in cc.items():
            for x in nets(e):
                if x not in known and x not in used:
                    used.append(x)
    driven = {x for n, mod, p, cc in body for port, e in cc.items() if outport(mod, port) for x in nets(e)}
    loose = [x for x in used if x not in driven]
    if loose:
        raise SystemExit(f"nets with no driver in the column: {loose[:8]}")
    return [f"    wire [{widths[x] - 1}:0] {x};" for x in used]


def inst_text(n, mod, params, cc):
    return f"    {mod} {params} {n} (\n        " + ",\n        ".join(f".{a}({b})" for a, b in cc.items()) + ");"


def tile_rtl(insts, stm, widths, text, var):
    v = VAR[var]
    head, far = v["head"], v["far"]
    port_list, body, ren, sel, lanes = build(insts, stm, widths, text, var)
    own = "b_r0" if far else "b_r1"
    score = insts[f"u_head{head}_u_score"][1]
    res = (f"{{{nets(score['gf_o'])[0]}, {nets(score['sf_o'])[0]}, {nets(score['sc_o'])[0]}}}" if far else
           nets(insts[RESULT[head][-1]][1]["s_b"])[0])
    s = [f"// GENERATED by gen_hgcol_even.py (REP-KV): KV head-column tile, even column {'A (far)' if far else 'C (near)'}.  Do not edit.",
         "`timescale 1ns/1ps", "`default_nettype none", f"module {var} #(",
         "    parameter integer MUT = 0    // negative controls of the exactness bench only", ") ("]
    s.append(",\n".join(G.decl(*p) for p in port_list))
    s.append(");")
    s.append("    // own reset: every tail has its own registered relay straight from rel_i, placed and clocked with the tail (one")
    s.append("    // reset relay per tap region).  Flat tails: relay + D=2 (the flat D=3 release edge)")
    tails = [n for n, mod, params, cc in body if mod == "ot_dp_rtail"]
    for n in tails:
        s.append(f"    (* keep *) reg rl_{n};")
        s.append(f"    always @(posedge clk) rl_{n} <= rel_i;")
    for n, w, ep, _ in THRU:
        if ep and n != own:
            s.append(f"    (* keep *) reg rs0_{n};")
            s.append(f"    always @(posedge clk) rs0_{n} <= rel_i;")
            s.append(f"    (* keep *) reg rs_{n};")
            s.append(f"    always @(posedge clk) rs_{n} <= rs0_{n};")
            s.append(f"    wire rn_{n};")
            s.append(f"    ot_dp_rtail #(.D(1)) u_rt_{n} (.clk(clk), .a(1'b1), .d(rs_{n}), .q(rn_{n}));")
    s += declare(body, widths, port_list, extra=tuple(f"rl_{n}" for n in tails))
    for k in port_list:
        pass
    s.append("    // the flat column, verbatim (sealed R5f bind instance statements).  Input latches (ot_dp_lk): ONE per core and")
    s.append("    // source (kept): synthesis had folded the identical latches of all four cores into one copy beside one core, so the")
    s.append("    // other three cores were reached across the whole column (place setup -498 ps).  Same data, same phase.")
    first = {}
    for n, mod, params, cc in body:
        if mod != "ot_dp_lk":
            s.append(inst_text(n, mod, params, cc))
            continue
        core = re.match(r"u_lk_nk_head\d+_(e\d)_", n).group(1)
        key = (core, params.replace(" ", ""), cc["d"].replace(" ", ""))
        if key in first:
            s.append(f"    assign {cc['q']} = {first[key]};   // {n}: this core's copy")
        else:
            first[key] = cc["q"]
            if LK_FLOP:
                # full-cycle face flop on the core instead of the half-cycle transparent-low latch (FUND-KVPV core_face form)
                w = int(re.search(r"\.W\((\d+)\)", params).group(1))
                s.append(f"    (* keep *) reg [{w - 1}:0] lkf_{n[5:]};   // replaces latch {n}\n"
                         f"    always @(posedge clk) lkf_{n[5:]} <= {cc['d']};\n    assign {cc['q']} = lkf_{n[5:]};")
                STAGED.append(n)
                continue
            if BC_STAGE and cc["d"].lstrip().startswith(("a_bt_i", "a_be_i", "w_hst")):
                # +1 broadcast stage (STRATEGY / owner 12-03: registers first, equivalence later; EQUIVALENCE_PENDING)
                w = int(re.search(r"\.W\((\d+)\)", params).group(1))
                r = f"bcq_{n[5:]}"
                s.append(f"    (* keep *) reg [{w - 1}:0] {r};\n    always @(posedge clk) {r} <= {cc['d']};")
                cc = dict(cc, d=r)
                STAGED.append(n)
            s.append(inst_text(n, mod, params, cc))
    s.append("    // front buses to the odd tile: the even cores' own port flops, same cycle as flat")
    for key, port in ren.items():
        if key.startswith("__out__"):
            src = key[7:]
            if port == "fk_e3_0_o":
                s.append(f"    assign {port} = (MUT == 1) ? {{{src}[232:2], {src}[0], {src}[1]}} : {src};")
            else:
                s.append(f"    assign {port} = {src};")
    s.append("    // head result onto the W->E bus (bit 34 = the bus epoch, constant after release)")
    s.append("    (* keep *) reg rs0_own;")
    s.append("    always @(posedge clk) rs0_own <= rel_i;")
    s.append("    (* keep *) reg rs_own;")
    s.append("    always @(posedge clk) rs_own <= rs0_own;")
    if RES_STAGE and far:
        s.append(f"    (* keep *) reg [33:0] resq;\n    always @(posedge clk) resq <= {res};\n    assign {own}_o[33:0] = resq;   // +1 stage score -> result pins")
        STAGED.append("result")
    else:
        s.append(f"    assign {own}_o[33:0] = {res};")
    s.append(f"    assign {own}_o[34] = rs_own;")
    s.append("    // feed-through budget: one rank per bus crossing the column")
    for n, w, ep, _ in THRU:
        if n == own:
            continue
        if ep:
            s.append(f"    ot_dp_st #(.W({w})) u_ft_{n} (.clk(clk), .rst_n(rn_{n}), .d({n}_i[{w - 1}:0]), .ea({n}_i[{w}]), "
                     f".q({n}_o[{w - 1}:0]), .eq({n}_o[{w}]));")
        else:
            # keep: the near column's first local gather stage has the same D; the die rank must stay its own face flop
            s.append(f"    (* keep *) reg [{w - 1}:0] {n}_q;")
            s.append(f"    always @(posedge clk) {n}_q <= {n}_i;")
            s.append(f"    assign {n}_o = {n}_q;")
    s += ["endmodule", "`default_nettype wire", ""]
    t = "\n".join(s)
    for d in ("input", "output"):
        x = d[0]
        t, n = re.subn(rf"( *{d} +wire) \[31:0\] a_be_{x}\b", rf"\1 [15:0] a_be0_{x},\n\1 [15:0] a_be1_{x}", t)
        assert n == 1, d
    old = "    (* keep *) reg [31:0] a_be_q;\n    always @(posedge clk) a_be_q <= a_be_i;\n    assign a_be_o = a_be_q;"
    assert old in t
    t = t.replace(old, "\n".join(f"    (* keep *) reg [15:0] a_be{h}_q;\n    always @(posedge clk) a_be{h}_q <= a_be{h}_i;\n"
                                 f"    assign a_be{h}_o = a_be{h}_q;" for h in (0, 1)))
    t = split_be(t)
    assert not re.search(r"\ba_be_[io]\b", t)
    return t


def gold_rtl(insts, stm, widths, text, var):
    v = VAR[var]
    head = v["head"]
    port_list, body, ren, sel, lanes = build(insts, stm, widths, text, var, gold=True)
    pl = [p for p in port_list if not p[0].startswith(("a_", "b_"))]
    pl += [("g_bc_t", "input", 1559), ("g_bc_e", "input", 16), ("g_res", "output", 34)]
    s = ["// GENERATED: the even column exactly as the flat R5f wrapper wires it (gold of the exactness bench)",
         "`timescale 1ns/1ps", f"module {var}_gold ("]
    s.append(",\n".join(G.decl(*p) for p in pl))
    s.append(");")
    s += declare(body, widths, pl)
    for n, mod, params, cc in body:
        s.append(inst_text(n, mod, params, cc))
    for key, port in ren.items():
        if key.startswith("__out__"):
            s.append(f"    assign {port} = {key[7:]};")
    s.append(f"    assign g_res = {nets(insts[RESULT[head][-1]][1]['s_b'])[0]};")
    s += ["endmodule", ""]
    return "\n".join(s)


def stubs(insts, widths, var):
    """behavioural stand-ins of the even cores: every output is a registered mix of all its data inputs plus a phase
    counter from the core's own reset release, so a wrong bit, a wrong cycle or a shifted release is visible"""
    head = VAR[var]["head"]
    out, done = [], set()
    for k in EVEN:
        mod, c, _ = insts[f"u_head{head}_e{k}"]
        if mod in done:
            continue
        done.add(mod)
        wid = {}
        for port, e in c.items():
            parts = [x.strip() for x in (e[1:-1].split(",") if e.startswith("{") else [e])]
            total = 0
            for x in parts:
                m = re.match(r"([A-Za-z_]\w*)(?:\[(\d+)(?::(\d+))?\])?$", x)
                if port == "strap_hid" or port == "strap_bsel":
                    total = 2
                elif port.endswith("clk") or port.endswith("rst_n"):
                    total = 1
                elif m and m.group(2) is not None:
                    total += int(m.group(2)) - int(m.group(3) or m.group(2)) + 1
                else:
                    total += widths[m.group(1)]
            wid[port] = total
        ins = [p for p in c if not outport(mod, p)]
        outs = [p for p in c if outport(mod, p)]
        clk = next(p for p in ins if p.endswith("clk"))
        rst = sorted(p for p in ins if p.endswith("rst_n"))
        data = [p for p in ins if not p.endswith(("clk", "rst_n"))]
        decl = [f"    input wire [{wid[p] - 1}:0] {p}" for p in ins] + [f"    output reg [{wid[p] - 1}:0] {p}" for p in outs]
        body = ["    reg [31:0] h; integer i;", "    reg [15:0] ph;",
                f"    always @(posedge {clk}) ph <= {rst[0]} ? ph + 16'd1 : 16'd0;" if rst else "    initial ph = 0;",
                "    always @* begin", "        h = 32'h1234567;"]
        for n, p in enumerate(data):
            body.append(f"        for (i = 0; i < {wid[p]}; i = i + 1) h = {{h[30:0], h[31] ^ {p}[i] ^ h[{3 + n % 20}]}};")
        for p in rst:
            body.append(f"        h = {{h[30:0], h[31] ^ {p}}};")
        body.append("    end")
        for n, p in enumerate(outs):
            body.append(f"    always @(posedge {clk}) {p} <= {{{(wid[p] + 31) // 32}{{h ^ {{16'd{n}, ph}}}}}};")
        out.append(f"module {mod} (\n" + ",\n".join(decl) + "\n);\n" + "\n".join(body) + "\nendmodule\n")
    return "\n".join(out)


def tb_rtl(var):
    """gold (flat) vs tile with its inputs arriving as in the die: broadcast after the ranks passed (A: 3, C: 1),
    odd-lane buses one cycle late; the result compared after the ranks that follow it (A: 2 more than flat, C: 0)"""
    far = VAR[var]["far"]
    e_lo = VAR[var]["e_lo"]
    nbc, nres = (3, 2) if far else (1, 0)
    pl = ports(var)
    ins = [p for p in pl if p[1] == "input" and p[0].startswith("kp_")]
    outs = [p for p in pl if p[0].startswith("fk_")]
    own = "b_r0" if far else "b_r1"
    s = ["`timescale 1ns/1ps", "module tb #(parameter integer MUT = 0, parameter integer NBC = %d, parameter integer KPD = 1);" % nbc,
         "    reg clk = 0; always #5 clk = ~clk;", "    reg rel_i = 0;", "    reg [1:0] strap_hid = 2'b10;",
         "    reg [1558:0] bc_t = 0; reg [15:0] bc_e = 0;", "    reg [1558:0] bt [0:7]; reg [15:0] be [0:7];",
         "    wire [33:0] g_res; wire [34:0] own_o;", f"    reg [33:0] rd [0:7];"]
    for n, _, w in ins:
        s.append(f"    reg [{w - 1}:0] {n} = 0, {n}_d = 0; wire [{w - 1}:0] {n}_t = KPD ? {n}_d : {n};")
    for n, _, w in outs:
        s.append(f"    wire [{w - 1}:0] {n}_g, {n}_t;")
    for n, w, ep, _ in THRU:
        if n not in ("a_bt", "a_be"):
            s.append(f"    reg [{w + ep - 1}:0] {n}_i = 0, {n}_p = 0;")
        s.append(f"    wire [{w + ep - 1}:0] {n}_o;")
    s.append("    reg [1558:0] a_bt_p; reg [31:0] a_be_p; reg [15:0] be_other = 0;")
    s.append("    wire [1558:0] a_bt_i = (NBC == 0) ? bc_t : bt[NBC-1];")
    s.append("    wire [15:0] be_mine = (NBC == 0) ? bc_e : be[NBC-1];")
    s.append(f"    wire [31:0] a_be_i = {'{be_other, be_mine}' if e_lo == 0 else '{be_mine, be_other}'};")
    s.append(f"    {var}_gold g (.clk(clk), .rel_i(rel_i), .strap_hid(strap_hid), .g_bc_t(bc_t), .g_bc_e(bc_e), .g_res(g_res), " +
             ", ".join([f".{n}({n})" for n, _, _ in ins] + [f".{n}({n}_g)" for n, _, _ in outs]) + ");")
    thr = []
    for n, w, ep, _ in THRU:
        if n == "a_be":
            thr += [".a_be0_i(a_be_i[15:0])", ".a_be1_i(a_be_i[31:16])", ".a_be0_o(a_be_o[15:0])", ".a_be1_o(a_be_o[31:16])"]
            continue
        thr.append(f".{n}_i({n}_i)")
        thr.append(f".{n}_o({n}_o)")
    s.append(f"    {var} #(.MUT(MUT)) t (.clk(clk), .rel_i(rel_i), .strap_hid(strap_hid), " +
             ", ".join([f".{n}({n}_t)" for n, _, _ in ins] + [f".{n}({n}_t)" for n, _, _ in outs] + thr) + ");")
    s.append(f"    assign own_o = {own}_o;")
    s.append("    integer cyc = 0, err = 0, rerr = 0, terr = 0, i, nz = 0, rnz = 0, k;")
    s.append("    always @(posedge clk) begin\n        bt[0] <= bc_t; be[0] <= bc_e; for (k = 1; k < 8; k = k + 1) begin bt[k] <= bt[k-1]; be[k] <= be[k-1]; end")
    s.append("        rd[0] <= own_o[33:0]; for (k = 1; k < 8; k = k + 1) rd[k] <= rd[k-1];")
    for n, _, _ in ins:
        s.append(f"        {n}_d <= {n};")
    s.append("        a_bt_p <= a_bt_i; a_be_p <= a_be_i;")
    for n, w, ep, _ in THRU:
        if n not in ("a_bt", "a_be", own):
            s.append(f"        {n}_p <= {n}_i;")
    s.append("    end")
    s.append("    task rnd; begin")
    s.append("        for (i = 0; i < 1559; i = i + 1) bc_t[i] = $urandom;\n        bc_e = $urandom; be_other = $urandom;")
    for n, _, w in ins:
        s.append(f"        for (i = 0; i < {w}; i = i + 1) {n}[i] = $urandom;")
    for n, w, ep, _ in THRU:
        if n not in ("a_bt", "a_be"):
            s.append(f"        for (i = 0; i < {w + ep}; i = i + 1) {n}_i[i] = $urandom;")
    s.append("    end endtask")
    s.append("    always @(negedge clk) begin\n        cyc = cyc + 1; rnd; if (cyc == 5) rel_i = 1;\n        if (cyc > 60) begin")
    for n, _, _ in outs:
        s.append(f"            if ({n}_g !== {n}_t) err = err + 1; if (|{n}_t === 1'b1) nz = nz + 1;")
    res_t = "rd[%d]" % (nres - 1) if nres else "own_o[33:0]"
    s.append(f"            if (g_res !== {res_t}) rerr = rerr + 1; if (|g_res === 1'b1) rnz = rnz + 1;")
    s.append("        end\n    end")
    s.append("    always @(posedge clk) begin #2; if (cyc > 60) begin")
    s.append("        if (a_bt_o !== a_bt_p || a_be_o !== a_be_p) terr = terr + 1;")
    for n, w, ep, _ in THRU:
        if n not in ("a_bt", "a_be", own):
            s.append(f"        if ({n}_o !== {n}_p) terr = terr + 1;")
    s.append("    end end")
    s.append(f'    initial begin repeat (600) @(posedge clk); $display("{var.upper()} MUT=%0d NBC=%0d KPD=%0d front_mismatch=%0d result_mismatch=%0d thru=%0d nonzero=%0d/%0d %s", '
             'MUT, NBC, KPD, err, rerr, terr, nz, rnz, (err == 0 && rerr == 0 && terr == 0 && nz > 100 && rnz > 100) ? "PASS" : "FAIL"); $finish; end')
    s.append("endmodule\n")
    return "\n".join(s)


def make_pins(insts, var, odd_pins, views):
    head = VAR[var]["head"]
    pins = []
    opp = {p["name"]: p for p in odd_pins}
    for p in odd_pins:
        n = p["name"]
        if n.startswith("fk_"):
            pins.append(dict(name=n.replace("_i[", "_o["), layer="M4", x=W, y=p["y"]))
        elif n.startswith("kp_"):
            pins.append(dict(name=n.replace("_o[", "_i["), layer="M4", x=W, y=p["y"]))
        elif n.startswith(("a_", "b_")):
            pins.append(dict(name=n, layer="M4", x=p["x"], y=p["y"]))      # same faces: columns abut in one orientation
    for n, (x, y) in SOFT_TAPS.items():
        pins.append(dict(name=n, layer="M5", x=x, y=y))
    for n, x, y in CORE_TAPS.values():
        pins.append(dict(name=n, layer="M5", x=x, y=y))
    used = {p["y"] for p in pins if p["x"] == 0.0}
    y = G.m4(626.0)
    for name in ("rel_i", "strap_hid[0]", "strap_hid[1]"):
        while y in used:
            y = round(y + 0.048, 3)
        used.add(y)
        pins.append(dict(name=name, layer="M4", x=0.0, y=y))
    assert "a_bt_i[0]" in opp
    if MID_BT:
        # broadcast + result buses in one contiguous band around mid-core height (probe: the odd tile must take the same y)
        move = lambda n: re.match(r"(a_bt|a_be|a_be[01]|b_r[01])_[io]\[", n)
        mine = [p for p in pins if move(p["name"])]
        keep = [p for p in pins if not move(p["name"])]
        taken = {round((p["y"] - 0.024) / 0.048) for p in keep if p["layer"] == "M4"}
        bits = []
        for p in mine:
            b = re.sub(r"_[io]\[", "[", p["name"])
            if b not in bits:
                bits.append(b)
        k = round((600.0 - len(bits) * 0.096 - 0.024) / 0.048)
        y_of = {}
        for b in bits:
            while any(k + d in taken for d in (-1, 0, 1)):
                k += 1
            y_of[b] = round(0.024 + k * 0.048, 3)
            k += 4
        for p in mine:
            p["y"] = y_of[re.sub(r"_[io]\[", "[", p["name"])]
        print("MID_BT", len(bits), "bits, band", min(y_of.values()), max(y_of.values()))
    return pins


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, type=Path)
    ap.add_argument("--bind", required=True, type=Path)
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--odd", required=True, type=Path, help="generated odd-tile directory (pins)")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--bc-stage", action="store_true", help="+1 register on the broadcast into the core latches (EQUIVALENCE_PENDING)")
    ap.add_argument("--mid-bt", action="store_true", help="broadcast and result pins in a mid-face band (probe)")
    ap.add_argument("--no-banks", action="store_true", help="core taps carry only the core clock pin")
    ap.add_argument("--lk-flop", action="store_true", help="replace the core input latches by full-cycle rising-edge flops (+1 cycle, EQUIVALENCE_PENDING)")
    ap.add_argument("--res-stage", action="store_true", help="+1 register score -> result pins (column A)")
    a = ap.parse_args()
    global BC_STAGE, MID_BT, LK_FLOP, RES_STAGE
    BC_STAGE, MID_BT, LK_FLOP, RES_STAGE = a.bc_stage, a.mid_bt, a.lk_flop, a.res_stage
    repo = a.repo.resolve()
    plan_path = a.src / "physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-PUB-R5-F.json"
    assert G.sha(plan_path) == G.PLAN_SHA
    plan = json.loads(plan_path.read_text())
    wrap = a.bind / "rtl/kv3_hgi_part.sv"
    text = wrap.read_text()
    insts = G.instances(text)
    stm, widths = statements(text)
    cells = (a.bind / "rtl/bind_cells.sv").read_text()
    odd_pins = json.loads((a.odd / "pins_o.json").read_text())["pins"]
    leaf = ["rtl/qwen_sys/split_20261014/ot_qkh_head_kst.sv", "rtl/qwen_sys/split_20261014/qkh_head_stages.sv",
            "rtl/qwen_sys/split_20261014/qkh_head_gather_stage.sv"]
    for var, v in VAR.items():
        head = v["head"]
        o = a.out / var

        def rel(p):
            p = p.resolve()
            return str(p.relative_to(repo)) if p.is_relative_to(repo) else str(p)

        for d in ("rtl", "tb", "kit_rtl/kv3_hgcol"):
            (o / d).mkdir(parents=True, exist_ok=True)
        STAGED.clear()
        (o / f"rtl/{var}.sv").write_text(tile_rtl(insts, stm, widths, text, var))
        if BC_STAGE or LK_FLOP or RES_STAGE:
            assert STAGED, "stage flags staged nothing"
            (o / "EQUIVALENCE_PENDING.json").write_text(json.dumps(dict(
                equivalence="PENDING", changes=[dict(kind="stage", where=f"{var}: {len(STAGED)} stage group(s): " + ", ".join(x[:40] for x in STAGED[:6]) + " ...",
                                                     cycles=1)],
                lag_consumers_missing=["even-core front data +1: even front buses to the odd tile, K-tree lane alignment, score, calendar"],
                plan_sha=G.PLAN_SHA, lane="REP-KV2"), indent=1) + "\n")
        mods = sorted({insts[n][0] for n in select(insts, head)})
        sub = [re.search(rf"^module {m}\b.*?^endmodule", cells, re.M | re.S).group(0)
               for m in sorted(set(mods) | {"ot_dp_st", "ot_dp_rtail"}) if re.search(rf"^module {m}\b", cells, re.M)]
        sub = [x.replace("output reg  [W-1:0] q\n);\n    always @(*)", "(* keep *) output reg  [W-1:0] q   // one per core\n);\n    always @(*)")
               if x.startswith("module ot_dp_lk") else x for x in sub]
        assert sum("(* keep *) output reg" in x for x in sub) == 1, "ot_dp_lk not marked"
        (o / "rtl/hgcol_cells.sv").write_text("`timescale 1ns/1ps\n// verbatim from the R5f bind_cells.sv (ot_dp_lk: keep added)\n" + "\n".join(sub) + "\n")
        # leaf RTL of the column (verbatim bound files); score4 from the bound source of the R5f tree
        files = [o / f"rtl/{var}.sv", o / "rtl/hgcol_cells.sv"]
        for f in leaf:
            dst = o / "rtl" / Path(f).name
            dst.write_text((repo / f).read_text())
            files.append(dst)
        src = []
        for f, m in (("rtl/qwen_sys/split_20261014/ot_qkh_head_native_r4.sv", "ot_qkh_head_score4_native"),
                     ("rtl/hdc/nearhbm/ot_qwen_nearhbm_head_hs.sv", "ot_qkh_relay"), ("rtl/lib/ot_rst_relay.sv", "ot_rst_relay")):
            src.append(f"// verbatim from {f}\n" + re.search(rf"^module {m}\b.*?^endmodule", (repo / f).read_text(), re.M | re.S).group(0))
        (o / "rtl/score4_src.sv").write_text("`timescale 1ns/1ps\n" + "\n".join(src) + "\n")
        (o / "tb/gold.sv").write_text(gold_rtl(insts, stm, widths, text, var))
        (o / "tb/stubs.sv").write_text(stubs(insts, widths, var))
        (o / "tb/tb.sv").write_text(tb_rtl(var))
        ecores = {insts[f"u_head{head}_e{k}"][0] for k in EVEN}
        pins = make_pins(insts, var, odd_pins, ecores)
        port_list = ports(var)
        decls, cls = {}, {}
        for n, d, w in port_list:
            decls[n] = [d, w - 1, 0]
            for b in range(w):
                cls[n if w == 1 else f"{n}[{b}]"] = "clk" if n.startswith("clk") else ("in" if d == "input" else "out")
        for x in ("i", "o"):
            del decls[f"a_be_{x}"]
            for h in (0, 1):
                decls[f"a_be{h}_{x}"] = ["input" if x == "i" else "output", 15, 0]
        cls = {split_be(k): c for k, c in cls.items()}
        pins = [dict(p, name=split_be(p["name"])) for p in pins]
        assert set(cls) == {p["name"] for p in pins}, sorted(set(cls) ^ {p["name"] for p in pins})[:10]
        (o / "pins.json").write_text(json.dumps(dict(schema="opentallas.die_plan.core_pins.v1", core=var, pins=pins)) + "\n")
        files += [o / "rtl/score4_src.sv"]
        (o / f"{var}_core.json").write_text(json.dumps(dict(
            schema="opentallas.kv.core_rtl.v1", module=var, type="kv3_hgcol", inst="e", port_decl=decls, pin_class=cls,
            report=dict(straps=[], added=[], gap_bits=[], clock_nets=None), files=[rel(f) for f in files]), indent=1) + "\n")
        (o / "kit_rtl/kv3_hgcol/kit_rtl.json").write_text('{"hard_macros": {}}\n')
        (o / "hard_children.json").write_text(json.dumps(dict(
            module=var, outline_um=[W, H], children={m: VIEW[m] for m in sorted(ecores)},
            blocks=[dict(inst=f"u_head{head}_e{k}", master=insts[f"u_head{head}_e{k}"][0], x=CORE_SITE[k][0],
                         y=CORE_SITE[k][1], orient=CORE_SITE[k][2]) for k in EVEN]), indent=1) + "\n")
        (o / "plan_tile.json").write_text(json.dumps(dict(
            die=dict(period_ps=plan["die"]["period_ps"]), clock=dict(insertion_ps=250.0, insertion_tol_ps=40.0),
            partition_types=dict(kv3_hgcol=dict(hard_cores=[dict(inst="e", module=var, outline_um=[W, H],
                                                                  pins_file="pins.json")]))), indent=1) + "\n")
        own = "b_r0" if v["far"] else "b_r1"
        timed = ["rel_i"] + [f"fk_e{k}_{j}_o" for k in ODD for j in (0, 1)] + ["a_bt_i", "a_bt_o", f"a_be{v['e_lo'] // 16}_i", f"a_be{v['e_lo'] // 16}_o", f"{own}_i", f"{own}_o", "strap_hid"]
        (o / "recipes_tile.json").write_text(json.dumps({
            "_default": {"util": 0.55, "sigmax": "M7", "face_flops": True},
            var: {"face_skip": ["rel_i"], **({"face_skip_inst": "^bcq_"} if BC_STAGE else {}),
                  **({"seam_in_min": f"physical/die_plan/qwen_kvsys/tiles/seam/seam_in_min_{var[-2:]}.json"}
                     if (repo / f"physical/die_plan/qwen_kvsys/tiles/seam/seam_in_min_{var[-2:]}.json").is_file() else {}),
                  "clock_taps": {"banks": not a.no_banks, "core_taps": [[CORE_TAPS[k][0], f"u_head{head}_e{k}"] for k in EVEN],
                                 "follow": ["^(rl_|u_rs_|u_rt_|rs0_|rs_)"]},
                  "timed_face": {"buses": timed, "ruling": "REP-KV tile contract (owner-approved KV redesign 2026-12-03)",
                                 "reason": "front buses and the near/far result leave from signed-core / score port flops; the "
                                           "broadcast taps its own feed-through bus, so those rank pins share their input with the tap (rank + local tap / transparent-low latch "
                                           "into the core's input flop); the replaced bus input is unused; hid is a die strap"},
                  "ft_pairs": [[f"{n}_i", f"{n}_o"] for n, _, _, _ in THRU if n not in (own, "a_bt", "a_be")] +
                              [[f"a_be{1 - v['e_lo'] // 16}_i", f"a_be{1 - v['e_lo'] // 16}_o"]]}}, indent=1) + "\n")
        (o / "provenance.json").write_text(json.dumps(dict(plan_sha256=G.PLAN_SHA, wrapper_sha256=G.sha(wrap), head=head,
                                                           far=v["far"], flat_instances=len(select(insts, head))), indent=1) + "\n")
        print(var, json.dumps(dict(pins=len(pins), flat_instances=len(select(insts, head)), cores=sorted(ecores))))


if __name__ == "__main__":
    main()
