`timescale 1ns/1ps
// LEP-RX-ADVCOPY bench: hd_lep0N's endpoint before (modules renamed *_o by the runner) and after the option, same RX / TX stimulus.
// PASS = every output, fault included, equal in every cycle, with ring traffic at several rates, RX pair errors and a full RX FIFO.
`define LEP_PORTS (.clk(clk), .rst_n(rst_n), .rst_nr(16'hffff), .ro(ro), .ri(ri), \
    .lo0_v(), .lo0_r(1'b0), .lo0_d(), .lo1_v(), .lo1_r(1'b0), .lo1_d(), .lo2_v(), .lo2_r(1'b0), .lo2_d(), .lo3_v(), .lo3_r(1'b0), .lo3_d(), \
    .li0_v(lv[0]), .li0_r(lir[0]), .li0_d(ld[0*553+:553]), .li1_v(lv[1]), .li1_r(lir[1]), .li1_d(ld[1*553+:553]), \
    .li2_v(lv[2]), .li2_r(lir[2]), .li2_d(ld[2*553+:553]), .li3_v(lv[3]), .li3_r(lir[3]), .li3_d(ld[3*553+:553]), \
    .rxv(rx), .rxvb(rxb), .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .l2_f(3'd0), .l3_f(3'd0), .mu_c(mu_c), .mu_rt(rt), \
    .ml_wv(wv), .ml_wd(wd), .ml_rv(1'b0), .ml_rd(1104'd0), .ml_f(1'b0), .fault(fault), .tl(276'd0), .ca(ca), .cb(cb), \
    .tx_rt(trt), .tx_rst(trst), .tx_psh(tps), .tx_pg(tpg), .tx_wd(twd), .tx_ovf(4'd0))
`define LEP_PARM #(.DT(512), .DR(28), .CRED(28), .SRAM(1), .NB(80), .RX_SRAM(1), .IN_PIPE(1), .NATIVE32(1), .IDX_EN(0), .TXI(16'h2222), .RXH(1))
module lep_dut #(parameter integer P = 0)(input wire clk, rst_n, input wire [1103:0] ro, input wire [33:0] mu_c,
    input wire [3:0] lv, input wire [4*553-1:0] ld, output wire fault, output wire [9999:0] o);
  wire [1103:0] ri, wd; wire [31:0] rt; wire wv; wire [3:0] lir, trt, tps; wire [1:0] rx, rxb; wire [423:0] trst;
  wire [71:0] tpg; wire [2211:0] twd; wire [275:0] ca, cb;
  assign o = {'0, fault, ri, wd, rt, wv, lir, trt, tps, rx, rxb, trst, tpg, twd, ca, cb};
  if (P == 0) begin : g ot_s81hd_lep_idx_nr_txext_o `LEP_PARM u_lep `LEP_PORTS; end
  else begin : g ot_s81hd_lep_idx_nr_txext `LEP_PARM u_lep `LEP_PORTS; end
endmodule

module tb;
  reg clk = 0; always #5 clk = ~clk;
  reg rst_n = 0; reg [1103:0] ro = 0; reg [33:0] mu_c = 0; reg [3:0] lv = 0; reg [4*553-1:0] ld = 0;
  wire fa, fb; wire [9999:0] oa, ob;
  lep_dut #(0) a(.clk(clk), .rst_n(rst_n), .ro(ro), .mu_c(mu_c), .lv(lv), .ld(ld), .fault(fa), .o(oa));
  lep_dut #(1) b(.clk(clk), .rst_n(rst_n), .ro(ro), .mu_c(mu_c), .lv(lv), .ld(ld), .fault(fb), .o(ob));
  integer errs = 0, cyc = 0, beats = 0, faults = 0; reg fd = 0; reg [31:0] lh = 0;
  always @(negedge clk) begin
    cyc = cyc + 1; if (oa !== ob) begin errs = errs + 1; if (errs < 4) $display("FAIL output differs cyc %0d", cyc); end
    if (a.ri[0]) beats = beats + 1;
    if (fa && !fd) faults = faults + 1; fd = fa;
  end
  function automatic [552:0] rnd553(); for (int i = 0; i < 18; i++) rnd553 = {rnd553[520:0], $urandom()}; endfunction
  // kind 0..2 clean at 3/4, 1/8 and full rate; 3 parity error; 4 bad type; 5 both pairs at once; 6..9 one lane alone until its FIFO overflows
  task trial(input int kind);
    int n, bad, pr, go; reg [552:0] x, y;
    rst_n = 0; lv = 0; ro = 0; mu_c = 0; repeat (12) @(posedge clk); #1 rst_n = 1; repeat (12) @(posedge clk);
    n = 90; bad = 5 + $urandom_range(45);
    for (int k = 0; k < n; k++) begin
      @(posedge clk); #1; pr = k & 1; lv = 0; x = rnd553(); y = rnd553();
      x[0] = 1; y[552] = x[552]; y[511:493] = 0; ro = {rnd553(), rnd553()}; ro[0] = 0;
      if (kind == 3 && k == bad) y[552] = !x[552];
      if (kind == 4 && k == bad) begin x[0] = 0; x[3:1] = $urandom_range(7); end
      go = (kind == 1) ? ($urandom_range(7) == 0) : (kind == 2) ? 1 : ($urandom_range(3) != 0);
      if (kind >= 6) begin
        if (k >= 10) begin lv[kind-6] = ($urandom_range(5) != 0); ld[(kind-6)*553+:553] = x;            // fill one lane past full
          if (k > 75) begin lv[(kind-6)^1] = 1; ld[((kind-6)^1)*553+:553] = y; end end                 // then let the pair drain
      end else if (go || k == bad) begin
        lv[2*pr] = 1; lv[2*pr+1] = 1; ld[2*pr*553+:553] = x; ld[(2*pr+1)*553+:553] = y;
        if (kind == 5 && k == bad) begin lv = 4'hf; ld[0+:553] = x; ld[553+:553] = y; ld[2*553+:553] = x; ld[3*553+:553] = y; end
      end
    end
    @(posedge clk); #1 lv = 0; repeat (40) @(posedge clk); #1;
  endtask
  initial begin
    for (int r = 0; r < 40; r++) for (int kd = 0; kd < 10; kd++) trial(kd);
    $display("cycles %0d beats %0d fault_trials %0d errs %0d", cyc, beats, faults, errs);
    if (errs == 0 && beats > 5000 && faults > 200) $display("LEP_RX_ADVCOPY PASS"); else $display("LEP_RX_ADVCOPY FAIL");
    $finish;
  end
endmodule
