// lockstep bench of tools/s81_dv/test_svc_path_regs.py: a block with N stages (OT_SVC_SMQX / GWX / SMRX) against the same source without the switch,
// its outputs delayed by N.  Random and job-like stimuli, resets in between.
`ifndef N
`define N 1
`endif
`ifdef T_GW
`define EQ(P,Q) (P[0] !== Q[0] || P[514] !== Q[514] || (P[0] && P !== Q))
`else
`define EQ(P,Q) (P !== Q)
`endif
module tb;
  reg clk = 0; always #5 clk = ~clk; reg rn = 0; integer seed, cyc = 0, bad = 0, cmp_ = 0, act = 0; int J;
  function automatic [1023:0] rw(); for (int i = 0; i < 32; i++) rw[32*i +: 32] = $urandom; endfunction
`ifdef T_SMQ
  localparam W = 1 + 14 + 16 + 512 + 3 + 8;
  localparam XW = 1 + 3 + 7 + 3 + 32 + 32 + 1 + 5 + 64 + 512;
  reg [3:0] g; reg j_st, r_v, r_p, e_v, o_vi, den; reg [3:0] k; reg [7:0] jid, f; reg [2:0] rj; reg [511:0] rd, ed; reg [255:0] od;
  wire [W-1:0] a, b; wire [XW-1:0] xa, xb; wire al_a, al_b;
`define P(M,O,X,AL) M (.clk(clk), .rst_in(rn), .cfg_g(g), .j_st(j_st), .j_kind(k), .j_jid(jid), .r_v(r_v), .r_p(r_p), .r_j(rj), .r_d(rd), \
   .s_v(X[0]), .p_v(X[1]), .c_v(X[2]), .c_nv(X[3+:7]), .c_lt(X[10+:3]), .c_scale(X[13+:32]), .c_sink(X[45+:32]), .cs_v(X[77]), .cs_i(X[78+:5]), .cs_d(X[83+:64]), .d_o(X[147+:512]), \
   .e_v(e_v), .e_d(ed), .o_vi(o_vi), .o_di(od), .den_v(den), .f_i(f), .w_v(O[0]), .w_a(O[1+:14]), .w_m(O[15+:16]), .w_d(O[31+:512]), .o_fu(O[543]), .o_fo(O[544]), .o_alive(AL), .o_den(O[545]), .o_rjid(O[546+:8]));
  `P(ot_s81_su_smq_b u_a, a, xa, al_a)
  `P(ot_s81_su_smq u_b, b, xb, al_b)
  initial g = 0;
  task drive;
    J = $urandom % 100;
    j_st <= J < 4; k <= ($urandom % 4 == 0) ? $urandom : 4 + ($urandom & 1); jid <= $urandom; r_v <= $urandom % 2; r_p <= $urandom % 2; rj <= $urandom % 5; rd <= rw(); ed <= rw(); od <= rw();
    e_v <= $urandom % 2; o_vi <= $urandom % 2; den <= $urandom % 16 == 0; f <= ($urandom % 400 == 0) ? $urandom : 0; if (!rn) g <= $urandom;
    if (o_vi || e_v) act++;
  endtask
  wire xok = (xa === xb) && al_a === al_b;
`elsif T_GW
  localparam W = 1 + 513 + 1;
  reg [3:0] hd; reg gv, gg; reg [6:0] gi; reg [1023:0] gd; reg [19:0] go; wire [W-1:0] a, b; wire [16:0] vc;
  dsdv_sm_gw_b u_a (.clk(clk), .rst_n(rn), .head(hd), .g_v(gv), .g_idx(gi), .g_d(gd), .g_owner(go), .g_group(gg), .gw_v(a[0]), .gw_d(a[1 +: 513]), .fault(a[514]));
  dsdv_sm_gw   u_b (.clk(clk), .rst_n(rn), .head(hd), .g_v(gv), .g_idx(gi), .g_d(gd), .g_owner(go), .g_group(gg), .gw_v(b[0]), .gw_d(b[1 +: 513]), .gw_vc(vc), .fault(b[514]));
  initial hd = 0; integer c4 = 0;
  task drive; c4 <= c4 + 1; gv <= (seed % 2) ? c4 % 4 == 0 : $urandom % 4 == 0; gg <= $urandom; gi <= $urandom; gd <= rw(); go <= $urandom; if (!rn) hd <= $urandom; if (gv) act++; endtask
  wire xok = vc === {17{b[0]}};   // gw_d counts only with gw_v: without it the word is not read, and h is not reset
`else
  localparam W = 1 + 4 + 8 + 1 + 1 + 3 + 512;
  reg q_v; reg [511:0] q_d; reg hb_h; reg [3:0] tile; wire [W-1:0] a, b;
  smr_h #(.X(0)) u_a (.clk(clk), .rn_a(rn), .q_v(q_v), .q_d(q_d), .hb_h(hb_h), .tile(tile), .o(a));
  smr_h #(.X(1)) u_b (.clk(clk), .rn_a(rn), .q_v(q_v), .q_d(q_d), .hb_h(hb_h), .tile(tile), .o(b));
  initial begin tile = 0; hb_h = 0; end
  task drive; begin reg [511:0] t; t = rw(); q_v <= $urandom % 3 != 0;
    if ($urandom % 2) begin t[511:508] = 9; t[503] = $urandom % 8 != 0; t[491:480] = $urandom % 7; t[4:1] = 4 + ($urandom & 1); end else begin t[491:480] = $urandom % 4; t[511:508] = $urandom % 9; end
    q_d <= t; hb_h <= $urandom; if (!rn) tile <= $urandom; if (a[13]) act++; end endtask
  wire xok = 1;
`endif
  reg [W-1:0] dl [0:15]; reg [15:0] rh = 0;
  always @(posedge clk) begin
    cyc <= cyc + 1; dl[0] <= a; for (int i = 1; i < 16; i++) dl[i] <= dl[i-1]; rh <= {rh[14:0], rn};
    drive;
    rn <= (cyc % 5000) > 20;
    if (&rh && rn) begin cmp_++; if (`EQ(b, dl[`N-1]) || !xok) begin bad++; if (bad < 4) $display("DIFF cyc %0d xok %b", cyc, xok); end end
    if (cyc == 40000) begin $display("%s N %0d seed %0d compared %0d active %0d differences %0d", bad == 0 && act > 2000 ? "PASS" : "FAIL", `N, seed, cmp_, act, bad); $finish; end
  end
  initial begin if (!$value$plusargs("seed=%d", seed)) seed = 1; void'($urandom(seed)); end
endmodule
