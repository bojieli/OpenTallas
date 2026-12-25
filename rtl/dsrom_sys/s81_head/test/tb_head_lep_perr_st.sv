`timescale 1ns/1ps
// LEP-PERR-ST bench: two ot_s81hd_lep_idx_nr_txext (hd_lep0N parameters) with PERR_ST 0 / 1 on the same RX / TX stimulus.
// PASS = every output except fault equal in every cycle; clean traffic never faults; each injected RX pair error faults in
// both, PERR_ST 1 exactly one edge later; an RX overflow faults on the same edge.  HASH covers all outputs of the
// PERR_ST 0 copy (fault included): built with -DORIG on the unmodified source it must print the same value.
module lep_dut #(parameter integer P = 0)(input wire clk, rst_n, input wire [1103:0] ro, input wire [33:0] mu_c,
    input wire [3:0] lv, input wire [4*553-1:0] ld, output wire fault, output wire [9999:0] o);
  wire [1103:0] ri, wd; wire [31:0] rt; wire wv; wire [3:0] lir, trt, tps; wire [1:0] rx, rxb; wire [423:0] trst;
  wire [71:0] tpg; wire [2211:0] twd; wire [275:0] ca, cb;
  assign o = {'0, ri, wd, rt, wv, lir, trt, tps, rx, rxb, trst, tpg, twd, ca, cb};
  ot_s81hd_lep_idx_nr_txext #(.DT(512), .DR(28), .CRED(28), .SRAM(1), .NB(80), .RX_SRAM(1), .IN_PIPE(1), .NATIVE32(1), .IDX_EN(0),
      .TXI(16'h2222), .RXH(1)
`ifndef ORIG
      , .PERR_ST(P)
`endif
      ) u_lep(.clk(clk), .rst_n(rst_n), .rst_nr(16'hffff), .ro(ro), .ri(ri),
    .lo0_v(), .lo0_r(1'b0), .lo0_d(), .lo1_v(), .lo1_r(1'b0), .lo1_d(), .lo2_v(), .lo2_r(1'b0), .lo2_d(), .lo3_v(), .lo3_r(1'b0), .lo3_d(),
    .li0_v(lv[0]), .li0_r(lir[0]), .li0_d(ld[0*553+:553]), .li1_v(lv[1]), .li1_r(lir[1]), .li1_d(ld[1*553+:553]),
    .li2_v(lv[2]), .li2_r(lir[2]), .li2_d(ld[2*553+:553]), .li3_v(lv[3]), .li3_r(lir[3]), .li3_d(ld[3*553+:553]),
    .rxv(rx), .rxvb(rxb), .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .l2_f(3'd0), .l3_f(3'd0), .mu_c(mu_c), .mu_rt(rt),
    .ml_wv(wv), .ml_wd(wd), .ml_rv(1'b0), .ml_rd(1104'd0), .ml_f(1'b0), .fault(fault), .tl(276'd0), .ca(ca), .cb(cb),
    .tx_rt(trt), .tx_rst(trst), .tx_psh(tps), .tx_pg(tpg), .tx_wd(twd), .tx_ovf(4'd0));
endmodule

module tb_head_lep_perr_st;
  reg clk = 0; always #5 clk = ~clk;
  reg rst_n = 0; reg [1103:0] ro = 0; reg [33:0] mu_c = 0; reg [3:0] lv = 0; reg [4*553-1:0] ld = 0;
  wire fa, fb; wire [9999:0] oa, ob;
  lep_dut #(0) a(.clk(clk), .rst_n(rst_n), .ro(ro), .mu_c(mu_c), .lv(lv), .ld(ld), .fault(fa), .o(oa));
  lep_dut #(1) b(.clk(clk), .rst_n(rst_n), .ro(ro), .mu_c(mu_c), .lv(lv), .ld(ld), .fault(fb), .o(ob));
  integer errs = 0, cyc = 0, ta, tb, beats = 0, ta_ok = 0; reg [63:0] hash = 64'hcbf29ce484222325; reg [63:0] fold;
  always @(negedge clk) begin
    cyc = cyc + 1;
    if (fa && ta < 0) ta = cyc;
    if (fb && tb < 0) tb = cyc;
    if (oa[1103+0:0] !== ob[1103:0] || oa !== ob) begin errs = errs + 1; if (errs < 5) $display("FAIL output differs cyc %0d", cyc); end
    fold = {63'd0, fa}; for (int i = 0; i < 156; i++) fold = {fold[62:0], fold[63]} ^ oa[64*i +: 64];
    hash = (hash ^ fold) * 64'h100000001b3;
    if (a.ri[0]) beats = beats + 1;
  end
  function automatic [552:0] rnd553(); for (int i = 0; i < 18; i++) rnd553 = {rnd553[520:0], $urandom()}; endfunction
  // one trial: kind 0 clean, 1 parity A, 2 parity B, 3 type A, 4 type B, 5 pair collision, 6 RX overflow lane 0, 7 tree/Q type
  task trial(input int kind);
    int n, bad, pr; reg [552:0] x, y; reg sq;
    rst_n = 0; lv = 0; ro = 0; mu_c = 0; repeat (12) @(posedge clk); #1 rst_n = 1; repeat (12) @(posedge clk);
    ta = -1; tb = -1; n = 60; bad = 5 + $urandom_range(45); sq = 0;
    for (int k = 0; k < n; k++) begin
      @(posedge clk); #1; pr = k & 1; lv = 0; x = rnd553(); y = rnd553();
      x[0] = 1; y[552] = x[552]; y[511:493] = 0;           // ring beat, equal parity, MU tag field clear
      ro = {rnd553(), rnd553()}; ro[0] = 0;
      if (k == bad) begin
        case (kind)
          1: begin pr = 0; y[552] = !x[552]; end
          2: begin pr = 1; y[552] = !x[552]; end
          3: begin pr = 0; x[0] = 0; x[3:1] = $urandom_range(7); end
          4: begin pr = 1; x[0] = 0; x[3:1] = $urandom_range(7); end
          7: begin x[0] = 0; x[3:1] = 5 + (k & 1); x[4] = 1; end
          default: ;
        endcase
      end
      if (kind == 6 && k >= bad) begin lv = 4'b0001; ld[0+:553] = x; if (k == n - 1 && ta < 0 && n < 120) n = n + 1; end
      else if ($urandom_range(3) != 0 || k == bad) begin
        lv[2*pr] = 1; lv[2*pr+1] = 1; ld[2*pr*553+:553] = x; ld[(2*pr+1)*553+:553] = y;
        if (kind == 5 && k == bad) begin lv = 4'hf; ld[2*553+:553] = x; ld[3*553+:553] = y; ld[0+:553] = x; ld[553+:553] = y; end
      end
    end
    @(posedge clk); #1 lv = 0; repeat (30) @(posedge clk); #1;
`ifndef ORIG
    if (kind == 0) begin if (ta >= 0 || tb >= 0) begin errs++; $display("FAIL clean traffic faults %0d %0d", ta, tb); end end
    else if (ta < 0 || tb < 0 || tb - ta != ((kind == 6) ? 0 : 1)) begin errs++; if (errs < 20) $display("FAIL kind %0d fault edges %0d / %0d", kind, ta, tb); end
    else ta_ok++;
`endif
  endtask
  initial begin
    ta = -1; tb = -1;
    for (int r = 0; r < 60; r++) for (int kd = 0; kd < 8; kd++) trial(kd);
    $display("HASH %h beats %0d faults_checked %0d", hash, beats, ta_ok);
    if (errs == 0 && beats > 5000) $display("LEP_PERR_ST PASS"); else $display("LEP_PERR_ST FAIL errs=%0d", errs);
    $finish;
  end
endmodule
