`timescale 1ns/1ps
// KV-HG-STAGES 2026-12-08: equivalence-by-bench of the hg endpoint boundary stages (qkd_astk_strip_st_hgstg).
// A = the strip with no stage, B = the strip with NQ / NS / NR / NX.  B runs on the shifted calendar the compiler must use:
// EXP + NS + CEX, Z + NQ + NS + NX + CEX, LMAX + NQ + NS + CEX (CEX = extra margin, default 0), and its engine stimulus is
// A's, NQ edges later (the engine takes the same NQ on its start side).  Latency differs, so streams are compared as
// sequences of values: per endpoint the EX operands (valid-qualified xa), the join output words (valid-qualified zo),
// the return-chain word changes (xo), the e-row read data per request, and the controller's ap / lt changes.
// B must raise no fault.  Must FAIL: NOCAL=1 (calendar not shifted), MUT 1 / 2 / 3 of the wrapper.
module tb_qkd_astk_strip_hgstg #(parameter integer NQ = 6, NS = 5, NR = 3, NX0 = 8, NX1 = 6, NX2 = 4, NX3 = 1, MUT = 0, NOCAL = 0);
 localparam integer EXP_AGE = 500, LMAX_AGE = 350, Z_AGE = 1000, Z_STRIDE = 16;
 localparam integer NXA = (NX0 > NX1) ? NX0 : NX1, NXB = (NX2 > NX3) ? NX2 : NX3, NX = (NXA > NXB) ? NXA : NXB;   // = the ep's EXM
 localparam integer DS = NOCAL ? 0 : NS, DZ = NOCAL ? 0 : NQ + NS + NX, DL = NOCAL ? 0 : NQ + NS;
 function automatic [31:0] score_word(input integer eng, addr, head, pass);
  score_word = 32'h30000000 | (pass << 20) | (eng << 12) | (addr << 2) | head;
 endfunction
 reg ck = 0, rst_n = 0; always #1 ck = ~ck;
 reg [539:0] aq = 0; reg [35:0] am = 0;
 wire [47:0] cal_a = {16'(EXP_AGE), 16'(Z_AGE), 16'(LMAX_AGE)};
 wire [47:0] cal_b = {16'(EXP_AGE + DS), 16'(Z_AGE + DZ), 16'(LMAX_AGE + DL)};
 reg [413*8-1:0] so = 0;
 wire [413*8-1:0] so_b;
 hgstg_dly #(.W(413*8), .D(NQ)) u_eng (.clk(ck), .d(so), .q(so_b));   // the engine of B runs NQ later
 wire [633*8-1:0] si_a, si_b; wire [42:0] ap_a, ap_b; wire af_a, af_b; wire [20:0] lt_a, lt_b;
 qkd_astk_strip_st_hgstg #(.RL(1), .Z_STRIDE(Z_STRIDE)) ua (.ck_c(ck), .ck_z({4{ck}}), .ck_x({32{ck}}), .ck_e({8{ck}}),
  .ck_r(ck), .rst_n(rst_n), .st(2'd0), .aq(aq), .am(am), .cal(cal_a), .ap(ap_a), .af(af_a), .lt(lt_a), .so(so), .si(si_a));
 qkd_astk_strip_st_hgstg #(.RL(1), .Z_STRIDE(Z_STRIDE), .NQ(NQ), .NS(NS), .NR(NR), .NX0(NX0), .NX1(NX1), .NX2(NX2), .NX3(NX3), .MUT(MUT)) ub (.ck_c(ck),
  .ck_z({4{ck}}), .ck_x({32{ck}}), .ck_e({8{ck}}), .ck_r(ck), .rst_n(rst_n), .st(2'd0), .aq(aq), .am(am), .cal(cal_b),
  .ap(ap_b), .af(af_b), .lt(lt_b), .so(so_b), .si(si_b));

 // stream signatures: count and order-dependent hash, per side
 function automatic [63:0] fold(input [650:0] v);
  integer i; reg [671:0] x; begin x = {21'd0, v}; fold = 64'd0; for (i = 0; i < 21; i = i + 1) fold = {fold[52:0], fold[63:53]} ^ {32'd0, x[32*i +: 32]}; end
 endfunction
 reg [63:0] hxa[0:1][0:7], hzo[0:1][0:7], hxo[0:1][0:7], her[0:1][0:7], hap[0:1], hlt[0:1];
 integer nxa[0:1][0:7], nzo[0:1][0:7], nxo[0:1][0:7], ner[0:1][0:7], nap[0:1], nlt[0:1];
 integer txa[0:1], tzo[0:1], cycle = 0;
 reg chk = 0;
 `define ACC(h, n, v) begin h = (h * 64'h100000001b3) ^ fold(v); n = n + 1; end
 genvar e;
 generate for (e = 0; e < 8; e = e + 1) begin : g_obs
  reg [266:0] xo_a_d = 0, xo_b_d = 0;
  reg [2:0] rq_a = 0, rq_b = 0;
  always @(negedge ck) if (rst_n && chk) begin
   if (ua.xa_p[e][0]) begin `ACC(hxa[0][e], nxa[0][e], {387'd0, ua.xa_p[e]}) if (e == 0 && txa[0] < 0) txa[0] = cycle; end
   if (ub.xa_p[e][0]) begin `ACC(hxa[1][e], nxa[1][e], {387'd0, ub.xa_p[e]}) if (e == 0 && txa[1] < 0) txa[1] = cycle; end
   if (ua.zo[e+1][0]) begin `ACC(hzo[0][e], nzo[0][e], ua.zo[e+1]) if (e == 0 && tzo[0] < 0) tzo[0] = cycle; end
   if (ub.zo[e+1][0]) begin `ACC(hzo[1][e], nzo[1][e], ub.zo[e+1]) if (e == 0 && tzo[1] < 0) tzo[1] = cycle; end
   if (ua.xo[e+1] !== xo_a_d) `ACC(hxo[0][e], nxo[0][e], {384'd0, ua.xo[e+1]})
   if (ub.xo[e+1] !== xo_b_d) `ACC(hxo[1][e], nxo[1][e], {384'd0, ub.xo[e+1]})
   // the e word three edges after the request reaches the endpoint (ERL)
   if (rq_a[2]) `ACC(her[0][e], ner[0][e], {587'd0, si_a[633*e + 569 +: 64]})
   if (rq_b[2]) `ACC(her[1][e], ner[1][e], {587'd0, si_b[633*e + 569 +: 64]})
  end
  always @(negedge ck) begin
   xo_a_d <= ua.xo[e+1]; xo_b_d <= ub.xo[e+1];
   rq_a <= {rq_a[1:0], rst_n && so[413*e]}; rq_b <= {rq_b[1:0], rst_n && so_b[413*e] === 1'b1};
  end
 end endgenerate
 reg [42:0] ap_a_d = 0, ap_b_d = 0; reg [20:0] lt_a_d = 0, lt_b_d = 0;
 integer afa = 0, afb = 0, epf_a = 0, epf_b = 0;
 always @(negedge ck) begin
  cycle = cycle + 1;
  if (rst_n && chk) begin
   afa = afa | (af_a === 1'b1); afb = afb | (af_b !== 1'b0);
   if (ap_a !== ap_a_d) `ACC(hap[0], nap[0], {608'd0, ap_a})
   if (ap_b !== ap_b_d) `ACC(hap[1], nap[1], {608'd0, ap_b})
   if (lt_a !== lt_a_d) `ACC(hlt[0], nlt[0], {630'd0, lt_a})
   if (lt_b !== lt_b_d) `ACC(hlt[1], nlt[1], {630'd0, lt_b})
  end
  ap_a_d <= ap_a; ap_b_d <= ap_b; lt_a_d <= lt_a; lt_b_d <= lt_b;
 end
 generate for (e = 1; e < 8; e = e + 1) begin : g_f
  always @(negedge ck) if (rst_n && chk) begin
   if (ua.g_ep[e].g_body.u_ep.f) epf_a = epf_a | (1 << e);
   if (ub.g_ep[e].g_body.u_ep.f) epf_b = epf_b | (1 << e);
  end
 end endgenerate
 always @(negedge ck) if (rst_n && chk) begin
  if (ua.g_ep[0].g_head.u_ep.f) epf_a = epf_a | 1;
  if (ub.g_ep[0].g_head.u_ep.f) epf_b = epf_b | 1;
 end
 integer t, i, h, s, errors = 0, bad;
 task automatic pass_run(input integer T_, input integer pass, input integer len);
  aq[14:1] = 14'(T_); aq[0] = 1; @(negedge ck); aq[0] = 0;
  for (t = 0; t < len; t = t + 1) begin
   for (i = 0; i < 8; i = i + 1) begin
    so[413*i +: 413] = 0; so[413*i + 410] = 1;
    if (t >= 40 && t < 296) begin so[413*i + 13] = 1; so[413*i + 14 +: 12] = {1'b0, 8'(t-40), 3'(i)};
     for (h = 0; h < 4; h = h + 1) so[413*i + 26 + 32*h +: 32] = score_word(i, t-40, h, pass); end
    if (t >= 1300 && t < 3348 && ((t-1300) % 8 == i)) begin so[413*i] = 1; so[413*i + 1 +: 12] = 12'(t-1300); end
   end
   am = 0;
   if (t >= 360 && t < 364) am = {32'(32'h3f800000 + pass), 2'(t-360), 1'b0, 1'b1};
   @(negedge ck);
  end
  so = 0; am = 0; repeat (200) @(negedge ck);
 endtask
 `define CMP(nm, h0, h1, n0, n1) begin if (n0 != n1 || h0 !== h1 || n0 == 0) begin bad = bad + 1; \
   if (bad < 6) $display("MISMATCH %s ep=%0d count a=%0d b=%0d hash a=%h b=%h", nm, s, n0, n1, h0, h1); end end
 initial begin
  for (s = 0; s < 8; s = s + 1) for (i = 0; i < 2; i = i + 1) begin
   hxa[i][s] = 0; hzo[i][s] = 0; hxo[i][s] = 0; her[i][s] = 0; nxa[i][s] = 0; nzo[i][s] = 0; nxo[i][s] = 0; ner[i][s] = 0; end
  for (i = 0; i < 2; i = i + 1) begin hap[i] = 0; hlt[i] = 0; nap[i] = 0; nlt[i] = 0; txa[i] = -1; tzo[i] = -1; end
  repeat (24) @(negedge ck); rst_n = 1; repeat (40) @(negedge ck); chk = 1;
  pass_run(8192, 0, 3500);
  bad = 0;
  for (s = 0; s < 8; s = s + 1) begin
   `CMP("xa", hxa[0][s], hxa[1][s], nxa[0][s], nxa[1][s])
   `CMP("zo", hzo[0][s], hzo[1][s], nzo[0][s], nzo[1][s])
   `CMP("xo", hxo[0][s], hxo[1][s], nxo[0][s], nxo[1][s])
   `CMP("e_row", her[0][s], her[1][s], ner[0][s], ner[1][s])
  end
  s = -1;
  if (nap[0] != nap[1] || hap[0] !== hap[1]) begin bad = bad + 1; $display("MISMATCH ap count a=%0d b=%0d", nap[0], nap[1]); end
  if (nlt[0] != nlt[1] || hlt[0] !== hlt[1]) begin bad = bad + 1; $display("MISMATCH lt count a=%0d b=%0d", nlt[0], nlt[1]); end
  $display("INFO streams ep0 xa=%0d zo=%0d xo=%0d e_row=%0d ap=%0d lt=%0d shift xa=%0d zo=%0d", nxa[0][0], nzo[0][0], nxo[0][0], ner[0][0], nap[0], nlt[0], txa[1]-txa[0], tzo[1]-tzo[0]);
  $display("INFO faults A af=%0d ep=%h  B af=%0d ep=%h", afa, epf_a, afb, epf_b);
  if (afa || epf_a) begin errors = errors + 1; $display("INFO reference faulted"); end
  if (afb || epf_b) errors = errors + 1;
  if (bad) errors = errors + 1;
  if (errors == 0) $display("PASS hgstg NQ %0d NS %0d NR %0d NXmax %0d MUT %0d NOCAL %0d shift xa %0d zo %0d", NQ, NS, NR, NX, MUT, NOCAL, txa[1]-txa[0], tzo[1]-tzo[0]);
  else $display("FAIL hgstg mismatches=%0d NQ %0d NS %0d NR %0d NXmax %0d MUT %0d NOCAL %0d", bad, NQ, NS, NR, NX, MUT, NOCAL);
  $finish;
 end
endmodule
