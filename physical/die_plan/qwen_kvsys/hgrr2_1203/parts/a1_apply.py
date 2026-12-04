#!/usr/bin/env python3
# KV-HGRR2 part A1: edit qkd_astk_ep_s_e.sv in place (count-guarded literal replacements)
import sys, re
p = sys.argv[1]
s = open(p).read()
assert 'HGRR2-A1' not in s
def sub(old, new, n=1):
    global s
    assert s.count(old) == n, (old, s.count(old))
    s = s.replace(old, new)

# ---- item 1 + 3: static strap stages / bank copies (declared after qsel2_q, before the pin flops) ----
sub("""    (* keep *) reg [7:0] qsel2_q;  // the same decode for the xdq engine inputs
    always @(posedge ck) qsel2_q <= 8'd1 << sq[2:0];
""", """    (* keep *) reg [7:0] qsel2_q;  // the same decode for the xdq engine inputs
    always @(posedge ck) qsel2_q <= 8'd1 << sq[2:0];
    // HGRR2-A1 begin: static-ID strap tree (sq is the die-ID strap: extra stages cost 0 functional cycles; required: sq holds its
    // final value from 2 cycles before the cycle `start` is high, was 1; proof hgrr2_1203/A1: settle2 proven, settle1 refuted).
    //  sq_p5 = pipeline stage between the strap landing and the join banks; one
    // registered keep copy of the decoded `first` per sink bank (row_in; one per g_ch[].ja_q).  Q5 stays for the trigger logic.
    (* keep *) reg [2:0] sq_p5;      always @(posedge ck) sq_p5 <= sq[2:0];
    (* keep *) reg       first_row;  always @(posedge ck) first_row <= sq_p5 == 3'd0;
    // HGRR2-A1 end
""")
sub("""    (* keep *) reg [2:0] sq_q7;   always @(posedge ck) sq_q7 <= sq[2:0];
""", """    (* keep *) reg [2:0] sq_p7;   always @(posedge ck) sq_p7 <= sq[2:0];   // HGRR2-A1: strap stage towards the r_me compare
    (* keep *) reg [2:0] sq_q7;   always @(posedge ck) sq_q7 <= sq_p7;     // HGRR2-A1
""")
sub("bp_q <= b_pos; row_in_q <= first ? 512'd0 : zq[650:139];", "bp_q <= b_pos; row_in_q <= first_row ? 512'd0 : zq[650:139] /* HGRR2-A1 first_row */;")
sub("""        always @(posedge ck) begin ja_q <= first ? 32'd0 : zq[11 + 32*h +: 32];""",
    """        (* keep *) reg first_ja;                                              // HGRR2-A1: this bank's copy of `first`
        always @(posedge ck) first_ja <= sq_p5 == 3'd0;                       // HGRR2-A1
        always @(posedge ck) begin ja_q <= first_ja ? 32'd0 : zq[11 + 32*h +: 32];""")

# ---- item 5(a): start copy of the schedule_age / exp_age group; qq[0] keeps group (b) ----
sub("""    // Compiler ages are measured in edges AFTER the local start edge.
""", """    // HGRR2-A1 begin: start copy (a) for the schedule_age / schedule_active / exp_age group, from qq[0]'s own D (qi[0]);
    // qq[0] (`start`) is then copy (b) alone: tb_sr, sio[0], xd/mc/stl/tokd/f, the sequencers (busy).
    (* keep *) reg start_a;
    always @(posedge ck or negedge rn_q4) if (!rn_q4) start_a <= 1'b0; else start_a <= qi[0];
    // HGRR2-A1 end
    // Compiler ages are measured in edges AFTER the local start edge.
""")
sub("""        else if (start) begin schedule_age<=0; schedule_active<=1; end""",
    """        else if (start_a) begin schedule_age<=0; schedule_active<=1; end   // HGRR2-A1""")

# ---- item 2: eo operand copy beside the exp_age adder ----
sub("""    (* keep *) reg [7:0] eo_q;
    always @(posedge ck) begin cal_exp_q <= cal_exp; eo_q <= eo; end
    always @(posedge ck) if (start) exp_age <= cal_exp_q + {8'd0, eo_q};""",
    """    (* keep *) reg [7:0] eo_q;
    (* keep *) reg [7:0] eo_s;                              // HGRR2-A1: strap stage; eo_q is the copy beside the adder
    always @(posedge ck) begin cal_exp_q <= cal_exp; eo_s <= eo; eo_q <= eo_s; end   // HGRR2-A1
    always @(posedge ck) if (start_a) exp_age <= cal_exp_q + {8'd0, eo_q};   // HGRR2-A1""")

# ---- item 6: u_sa with SRAM-side output copies ----
sub("""    qkd_astk_seq_s u_sa (.ck(ck), .rn(rn_q6), .start(start), .trig(trig), .T(T), .S(S1), .v(a_v), .g(a_g), .gam(a_gam), .k(a_k),
                       .klst(a_kl), .busy(a_busy), .sg_o(a_sg));""",
    """    wire         a_v_sc, a_g_sc;                             // HGRR2-A1: u_sa's SRAM-side output copies
    wire [3:0]   a_gam_sc, a_k_sc;                           // HGRR2-A1
    qkd_astk_seq_sx u_sa (.ck(ck), .rn(rn_q6), .start(start), .trig(trig), .T(T), .S_i(S1), .v(a_v), .g(a_g), .gam(a_gam), .k(a_k),
                       .klst(a_kl), .busy(a_busy), .sg_o(a_sg),
                       .v_sc(a_v_sc), .g_sc(a_g_sc), .gam_sc(a_gam_sc), .k_sc(a_k_sc));   // HGRR2-A1""")
for i, neg in ((0, "!"), (1, "")):
    sub(f"u_sc{i} (.clk(ck), .r_ce_in(a_v && {neg}a_g), .r_addr_in({{a_k, a_gam}}), .rd_out(sc_q{i}),",
        f"u_sc{i} (.clk(ck), .r_ce_in(a_v_sc && {neg}a_g_sc), .r_addr_in({{a_k_sc, a_gam_sc}}), .rd_out(sc_q{i}),   /* HGRR2-A1 */")

# ---- item 4: one copy of the score select per xa slice ----
sub("""    reg          sc_rg;
    always @(posedge ck) sc_rg <= a_g;
""", "")
sub("""    wire [127:0] sc_rd = sc_rg ? sc_q1 : sc_q0;
""", "")
sub("""        always @(posedge ck) xa[66*gx + 1 +: 65] <= {a_g1 ? M[128 + 32*gx +: 32] : M[32*gx +: 32], sc_rd[32*gx +: 32], a_p1};""",
    """        (* keep *) reg sc_rg;                                    // HGRR2-A1: this slice's score select (sc_rg's D, same cycle)
        always @(posedge ck) sc_rg <= a_g;                       // HGRR2-A1
        wire [31:0] sc_rd = sc_rg ? sc_q1[32*gx +: 32] : sc_q0[32*gx +: 32];   // HGRR2-A1
        always @(posedge ck) xa[66*gx + 1 +: 65] <= {a_g1 ? M[128 + 32*gx +: 32] : M[32*gx +: 32], sc_rd, a_p1};""")

# ---- the sequencer with SRAM-side copies (qkd_astk_static_leaves.sv stays byte-identical) ----
stat = open(sys.argv[2]).read()
m = re.search(r"^module qkd_astk_seq_s \($.*?^endmodule$", stat, re.M | re.S)
q = m.group(0)
def qs(old, new):
    global q
    assert q.count(old) == 1, old
    q = q.replace(old, new)
qs("module qkd_astk_seq_s (", "module qkd_astk_seq_sx (")
qs("    output wire          sg_o\n);", """    output wire          sg_o,
    (* keep *) output reg       v_sc,        // copies of v / g / gam / k from the same D, for the score SRAMs
    (* keep *) output reg       g_sc,
    (* keep *) output reg [3:0] gam_sc,
    (* keep *) output reg [3:0] k_sc
);""")
qs("    input  wire [1:0]    S,", "    input  wire [1:0]    S_i,")
# both sides keep: otherwise opt_merge folds the original v / g / gam / k into the kept copies (seen in the ORFS synth)
qs("    output reg           v,", "    (* keep *) output reg       v,")
qs("    output reg           g,", "    (* keep *) output reg       g,")
qs("    output reg  [3:0]    gam,", "    (* keep *) output reg [3:0] gam,")
qs("    output reg  [3:0]    k,", "    (* keep *) output reg [3:0] k,")
qs("{5'd0, S, 7'd0}", "{5'd0, S_i, 7'd0}")
qs("klst <= kk == kl; end\n", """klst <= kk == kl; end
    // the SRAM-side copies: the same next-state expressions as v / g / gam / k above
    always @(posedge ck or negedge rn)
        if (!rn) v_sc <= 1'b0; else v_sc <= start ? 1'b0 : emit;
    always @(posedge ck) begin g_sc <= sg; gam_sc <= gm[3:0]; k_sc <= kk; end
""")
s = s.rstrip('\n') + """

// HGRR2-A1 begin: qkd_astk_seq_s (qkd_astk_static_leaves.sv) plus a second set of v / g / gam / k flops
// (lint waivers: the warnings of the copied body are the ones qkd_astk_seq_s already has)
/* verilator lint_off DECLFILENAME */
/* verilator lint_off WIDTH */
/* verilator lint_off UNUSEDSIGNAL */
""" + q + """
/* verilator lint_on UNUSEDSIGNAL */
/* verilator lint_on WIDTH */
/* verilator lint_on DECLFILENAME */
// HGRR2-A1 end
"""
open(p, 'w').write(s)
