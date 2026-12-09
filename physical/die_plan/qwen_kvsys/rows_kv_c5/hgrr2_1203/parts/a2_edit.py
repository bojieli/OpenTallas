#!/usr/bin/env python3
"""HGRR2-A2 source edits (count-guarded).  Merged form: where part A1 is already applied (start_a / first_ja present) the same A2
edit is anchored on A1's text and keeps both intents; without A1 it is A2's own edit unchanged."""
import sys
from pathlib import Path
def sub(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)
W = Path(sys.argv[1])
p = W / "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
s = p.read_text()
# (3) quiet
s = sub(s, "    wire         quiet = stl == 8'd0;\n", """    // HGRR2-A2 (3) begin: quiet = (stl == 0) from a next-state flop (0 cycles); loud_me_q = the keep copy for r_me -> u_e* w_ce
    (* keep *) reg loud_q;
    (* keep *) reg loud_me_q;
    wire         a2_loud_d = start ? (8'(DT + 16) != 8'd0) : (stl[7:1] != 7'd0);
    always @(posedge ck or negedge rn_q12)
        if (!rn_q12) begin loud_q <= 1'b0; loud_me_q <= 1'b0; end else begin loud_q <= a2_loud_d; loud_me_q <= a2_loud_d; end
    wire         quiet = !loud_q;
    wire         quiet_me = !loud_me_q;
    // HGRR2-A2 (3) end
""")
# (2) trigger
s = sub(s, "    wire static_trigger = schedule_active && schedule_age == exp_age-16'd1;\n", """    // HGRR2-A2 (2) begin: static_trigger = schedule_active && schedule_age == exp_age - 1, registered from next state (0 cycles)
    function automatic a2_sum_is(input [15:0] a, input [15:0] b, input [15:0] c);   // (a + b) mod 2^16 == c, no carry chain
        a2_sum_is = (a ^ b ^ c) == {(a[14:0] & b[14:0]) | ((a[14:0] ^ b[14:0]) & ~c[14:0]), 1'b0};
    endfunction
    wire a2_trig_start = a2_sum_is(cal_exp_q, {8'd0, eo_q}, 16'd1);                  // next: age 0, exp = cal_exp_q + eo_q
    wire a2_trig_run = schedule_active && ((schedule_age == 16'hffff) ? (exp_age == 16'd0) : a2_sum_is(schedule_age, 16'd2, exp_age));
    (* keep *) reg trig_q;
    always @(posedge ck or negedge rn_q4)
        if (!rn_q4) trig_q <= 1'b0; else trig_q <= start ? a2_trig_start : a2_trig_run;
    wire static_trigger = trig_q;
    // HGRR2-A2 (2) end
""")
if "reg start_a;" in s:   # merged with A1: trig_q sits in the schedule_age / exp_age cluster, so it reads that cluster's start copy
    s = sub(s, "trig_q <= start ? a2_trig_start : a2_trig_run;", "trig_q <= start_a ? a2_trig_start : a2_trig_run;   // merged: A1's start copy (a)")
# (1) b_pos
s = sub(s, """    qkd_astk_seq_s u_sb (.ck(ck), .rn(rn_q7), .start(start), .trig(trig_b), .T(T), .S(S2), .v(b_v), .g(b_g), .gam(b_gam), .k(b_k),
                       .klst(b_kl), .busy(b_busy), .sg_o(b_sg));
""", """    wire [3:0]   a2_gam_d, a2_k_d;   // HGRR2-A2 (1): u_sb's next gam / k
    qkd_astk_seq_s_a2 u_sb (.ck(ck), .rn(rn_q7), .start(start), .trig(trig_b), .T(T), .S(S2), .v(b_v), .g(b_g), .gam(b_gam), .k(b_k),
                       .klst(b_kl), .busy(b_busy), .sg_o(b_sg), .gam_d(a2_gam_d), .k_d(a2_k_d));
""")
s = sub(s, "    wire         b_pos = {1'b0, b_k, S4, b_gam, Q4} < T;\n", """    // HGRR2-A2 (1) begin: b_pos = {1'b0, b_k, S4, b_gam, Q4} < T computed one cycle early (next gam / k, T = the D of qq[14:1]);
    // S4 / Q4 = the static die strap (sq constant).  One keep copy per sink cluster: bpos_q (bp_q), g_ch[h].bpos_q (jb_q).
    wire         a2_bpos_d = {1'b0, a2_k_d, S4, a2_gam_d, Q4} < qi[14:1];
    (* keep *) reg bpos_q;
    always @(posedge ck) bpos_q <= a2_bpos_d;
    // HGRR2-A2 (1) end
""")
s = sub(s, "        bp_q <= b_pos; row_in_q", "        bp_q <= bpos_q; row_in_q")
# merged: A1 gave each chain its own `first` copy (first_ja); A2's b_pos copy sits beside it
ja = "first_ja" if "reg first_ja;" in s else "first"
s = sub(s, "        always @(posedge ck) begin ja_q <= %s ? 32'd0 : zq[11 + 32*h +: 32]; jb_q <= b_pos ? e[32*h +: 32] : 32'd0; end\n" % ja,
"""        /* verilator lint_off VARHIDDEN */   // per-chain copy of the module-level bpos_q, on purpose
        (* keep *) reg bpos_q;                                             // HGRR2-A2 (1)
        /* verilator lint_on VARHIDDEN */
        always @(posedge ck) bpos_q <= a2_bpos_d;                          // HGRR2-A2 (1)
        always @(posedge ck) begin ja_q <= %s ? 32'd0 : zq[11 + 32*h +: 32]; jb_q <= bpos_q ? e[32*h +: 32] : 32'd0; end
""" % ja)
# (3) r_me
s = sub(s, "    wire         r_me = rq[0] && rq[8:6] == Q7 && quiet;\n", """    wire [2:0]   a2_me_q7 = Q7;      // HGRR2-A2 (3): the e-row owner strap (merged: part A1's sq_q7, strap -> sq_p7 -> sq_q7)
    wire         r_me = rq[0] && rq[8:6] == a2_me_q7 && quiet_me;   // HGRR2-A2 (3)
""")
# (4) jq
s = sub(s, "    reg  [2:0]   jq;\n", "    (* keep *) reg [7:0] jsel_q;     // HGRR2-A2 (4): one-hot of the old jq, bit i beside the macro holding e_row[64 i]\n")
s = sub(s, "    always @(posedge ck) jq <= so_q[3:1];\n", "    always @(posedge ck) jsel_q <= 8'd1 << so_q[3:1];   // HGRR2-A2 (4)\n")
a = s.index("    wire [63:0]  e_rd = (jq == 3'd0)")
end = "                        (jq == 3'd6) ? e_row[384 +: 64] : e_row[448 +: 64];\n"
b = s.index(end) + len(end)
s = s[:a] + """    // HGRR2-A2 (4) begin: AND-OR select (was an 8:1 priority ternary on jq)
    wire [63:0]  e_rd = ({64{jsel_q[0]}} & e_row[0 +: 64])   | ({64{jsel_q[1]}} & e_row[64 +: 64])  |
                        ({64{jsel_q[2]}} & e_row[128 +: 64]) | ({64{jsel_q[3]}} & e_row[192 +: 64]) |
                        ({64{jsel_q[4]}} & e_row[256 +: 64]) | ({64{jsel_q[5]}} & e_row[320 +: 64]) |
                        ({64{jsel_q[6]}} & e_row[384 +: 64]) | ({64{jsel_q[7]}} & e_row[448 +: 64]);
    // HGRR2-A2 (4) end
""" + s[b:]
# sequencer copy with next-state outputs
st = (W / "rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv").read_text()
a = st.index("module qkd_astk_seq_s (")
m = st[a:st.index("endmodule", a) + len("endmodule")]
m = sub(m, "module qkd_astk_seq_s (", "module qkd_astk_seq_s_a2 (")
m = sub(m, "    output wire          sg_o\n);", "    output wire          sg_o,\n    output wire [3:0]    gam_d,              // the next gam / k\n    output wire [3:0]    k_d\n);")
m = sub(m, "    assign busy = act; assign sg_o = sg;\n", "    assign busy = act; assign sg_o = sg;\n    assign gam_d = gm[3:0]; assign k_d = kk;\n")
s = s.rstrip("\n") + "\n\n// HGRR2-A2 (1): qkd_astk_seq_s (rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv) verbatim plus the gam_d / k_d outputs\n" + m + "\n"
p.write_text(s)
# (5) owner leaves, on top of PREHIT
for rel in ("rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv", "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv"):
    p = W / rel
    s = p.read_text()
    assert "KV-HGRR PREHIT" in s
    ind = " " if "_head" not in rel else None
    lines = s.split("\n")
    def line_sub(match, new):
        global s
        s = sub(s, match, new)
    s = sub(s, "// KV-HGRR PREHIT: == dv[5] && da[5] bank == owner_q\n", "// KV-HGRR PREHIT: == dv[5] && da[5] bank == owner_q\n reg [N-1:0] hit0_q;  // HGRR2-A2 (5): == dv[0] && da[0] bank == owner_q\n reg [N-1:0] hit2_q;  // HGRR2-A2 (5): == dv[2] && da[2] bank == owner_q\n")
    s = sub(s, "if(dv[0][k] && da[0][11*k+3+:3]==owner_q)", "if(hit0_q[k])   // HGRR2-A2 (5)")
    s = sub(s, "if(dv[2][k] && da[2][11*k+3+:3]==owner_q) begin", "if(hit2_q[k]) begin   // HGRR2-A2 (5)")
    s = sub(s, "if(dv[2][m] && da[2][11*m+3+:3]==owner_q) collide=1;", "if(hit2_q[m]) collide=1;   // HGRR2-A2 (5)")
    s = sub(s, "hit_q<=0;\n", "hit_q<=0;\n   hit0_q<=0; hit2_q<=0;   // HGRR2-A2 (5)\n")
    s = sub(s, "next_v<=dv[0]; pv_q<=prev_v;", """next_v<=dv[0]; pv_q<=prev_v;
   // HGRR2-A2 (5) begin: the aso / collide hits registered one edge early (owner_q static)
   for(integer k=0;k<N;k=k+1) begin
    hit0_q[k]<=read_v[k] && read_addr[11*k+3+:3]==owner_q;
    hit2_q[k]<=dv[1][k] && da[1][11*k+3+:3]==owner_q;
   end
   // HGRR2-A2 (5) end""")
    p.write_text(s)
