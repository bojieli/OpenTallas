"""age_wide_tb.py WIDE_CTL_SRC OUT_TB : bench text for age_wide.sh.  The two packing assigns are copied from the control source.

Boot image words -> wide die cfg -> packing of kvs_ctl -> hub_C parent wiring -> age check, pair controls, attention calendar."""
import re, sys
src = open(sys.argv[1]).read()
pv = re.search(r'^\s*assign dcfg__age_pv = .*;$', src, re.M).group(0)
att = re.search(r'^\s*assign o_attn = .*;$', src, re.M).group(0)
tb = r'''`timescale 1ns/1ps
// KV hub_C: boot-sealed ages -> kvs_ctl packing -> parent wiring -> users. WIDE=1 full vectors; WIDE=0 (red control) the parent as bound today.
module chain #(parameter integer WIDE = 1) (input wire ck, por_n, ok, input wire we, input wire [7:0] addr, input wire [63:0] data, output wire sealed, cfg_fault, fia_fault);
  wire [32:0] w_dcfg__age_attn; wire [17:0] w_dcfg__age_pv; wire w_dcfg__fused_program_capability;
  qkd_kv_die_cfg_aw_c32 #(.NRST(43), .CAP(1), .AGES(1), .MUT(0)) u_dcfg (.ck(ck), .por_n(por_n), .cfg_we(we), .cfg_addr(addr), .cfg_data(data),
    .ectl_a_cfg(), .ectl_b_cfg(), .ectl_c_cfg(), .rst_dly(), .fused_program_capability(w_dcfg__fused_program_capability),
    .age_attn(w_dcfg__age_attn), .age_pv(w_dcfg__age_pv), .age_vport(), .sealed(sealed), .fault(cfg_fault));
  wire [17:0] w_lprg__token = 18'd0; wire w_lprg__stage_start = 1'b0; wire [5:0] w_lprg__stage = 6'd0; wire [17:0] w_lprg__position = 18'd0;
  wire [15:0] w_lprg__epoch = 16'd0; wire [13:0] w_lprg__ctx_t = 14'd0; wire w_lprg__attention_run = 1'b0, w_lprg__attention_issue = 1'b0, w_lprg__active = 1'b0;
  wire [17:0] dcfg__age_pv; wire [109:0] o_attn;
@PV@
@ATT@
  wire [17:0] pa; wire [109:0] oa;
  assign pa = WIDE ? dcfg__age_pv : {2'b00, dcfg__age_pv[15:0]};
  assign oa = WIDE ? o_attn : {1'b0, o_attn[108:0]};
  // parent, as in the netlist: kvhb_fia.age = {[17],[15:8],[16],[7:0]}, pvw_0 = {[16],[7:0]}, pvw_1 = {[17],[15:8]}
  qkd_kv_fia_check u_fia (.ck(ck), .por_n(por_n), .ok(ok), .field({9'd360, 9'd360}), .age({pa[17], pa[15:8], pa[16], pa[7:0]}), .i_fault(1'b0), .o_fault(fia_fault));
  ot_qwen_tp8_pv_wide_ctl_tbfl #(.END_FLOOR(1), .FIRST_INPUT_AGE(511), .MUT(0), .RESET_PIN(1)) u_pvw0 (.clk(ck), .rst_n(por_n), .cfg_fia({pa[16], pa[7:0]}), .pair_id(1'b0), .start(1'b0));
  ot_qwen_tp8_pv_wide_ctl_tbfl #(.END_FLOOR(1), .FIRST_INPUT_AGE(511), .MUT(0), .RESET_PIN(1)) u_pvw1 (.clk(ck), .rst_n(por_n), .cfg_fia({pa[17], pa[15:8]}), .pair_id(1'b1), .start(1'b0));
  qkd_kvs_attn_fl_r18 #(.RETIRE_STATIC(1)) u_attn (.ck(ck), .rst_n(por_n), .i_ctl(oa), .cfg_x({92'd0, 9'd297, 10'd0}));
endmodule

module tb;
  reg ck = 0, por_n = 0, ok = 0, we = 0; reg [7:0] addr = 0; reg [63:0] data = 0; always #1 ck = ~ck;
  wire s1, c1, f1, s0, c0, f0;
  chain #(.WIDE(1)) w (.ck(ck), .por_n(por_n), .ok(ok), .we(we), .addr(addr), .data(data), .sealed(s1), .cfg_fault(c1), .fia_fault(f1));
  chain #(.WIDE(0)) n (.ck(ck), .por_n(por_n), .ok(ok), .we(we), .addr(addr), .data(data), .sealed(s0), .cfg_fault(c0), .fia_fault(f0));
  localparam integer D_RL = 288, FIA = 360;
  task wr(input [7:0] a, input [63:0] d); begin @(negedge ck); we = 1; addr = a; data = d; @(negedge ck); we = 0; repeat (3) @(negedge ck); end endtask
  integer i, bad = 0;
  initial begin
    repeat (5) @(negedge ck); por_n = 1; repeat (8) @(negedge ck);
    for (i = 0; i < 76; i = i + 1) wr(8'(i), 64'd0);                                    // ectl, reset, capability words
    wr(8'd76, 64'd38 | (64'd55 << 8) | (64'd5 << 16) | (64'(D_RL) << 24));              // attention word (kv_bootage.words_of)
    wr(8'd77, 64'(FIA)); wr(8'd78, 64'(FIA));                                           // pair 0, pair 1
    for (i = 79; i < 95; i = i + 1) wr(8'(i), 64'd60 | (64'd4 << 8));                   // vport
    wr(8'd95, 64'h514b5644_43464731);                                                   // seal
    repeat (20) @(negedge ck); ok = 1; repeat (3000) @(negedge ck);
    $display("cfg sealed=%b fault=%b", s1, c1);
    $display("WIDE   fia_fault=%b pv0 fia=%0d pv1 fia=%0d pv0 FIRSTI=%0d attn D_RL=%0d D_RL+ADD=%0d", f1, w.u_pvw0.fia_q, w.u_pvw1.fia_q, w.u_pvw0.k_fi, w.u_attn.u_core.u_attn_cal.c_dr, w.u_attn.u_core.u_attn_cal.k_dr0);
    $display("NARROW fia_fault=%b pv0 fia=%0d pv1 fia=%0d pv0 FIRSTI=%0d attn D_RL=%0d D_RL+ADD=%0d", f0, n.u_pvw0.fia_q, n.u_pvw1.fia_q, n.u_pvw0.k_fi, n.u_attn.u_core.u_attn_cal.c_dr, n.u_attn.u_core.u_attn_cal.k_dr0);
    if (!s1 || c1) bad = 1;
    if (f1 !== 0 || w.u_pvw0.fia_q != FIA || w.u_pvw1.fia_q != FIA || w.u_attn.u_core.u_attn_cal.c_dr != D_RL || w.u_attn.u_core.u_attn_cal.k_dr0 != D_RL + 297) bad = 1;
    if (f0 !== 1 || n.u_pvw0.fia_q != FIA - 256 || n.u_attn.u_core.u_attn_cal.c_dr != D_RL - 256) bad = 1;   // red control must show the fault
    if (bad) $display("FAIL"); else $display("PASS");
    $finish;
  end
endmodule
'''
open(sys.argv[2], 'w').write(tb.replace('@PV@', pv).replace('@ATT@', att))
