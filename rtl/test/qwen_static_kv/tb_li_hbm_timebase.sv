`timescale 1ns/1ps
// LI-RESETORIGIN 12-06: release-skew bench of the KV PC controller scheduler origin (define OT_LI_HBM_TIMEBASE),
// tools/qwen_static_kv/run_li_hbm_timebase.sh.  Real RTL: qkd_ctrl_pc_sched_nc (strap, ot_qkd_static_ctrl_pc_emb,
// ot_qkd_static_kv_timing) for 8 PC straps (two per HBM channel share the row bus by cycle parity), each beside a GOLD
// copy = the fixed-release text released at the nominal edge (what the die compile assumes today).
// DUT p: its hbm reset is released S[p] edges late and (LI form) its timebase tap sits behind R[p] forwarding relays.
// Checked on every hclk edge once both run: the scheduler's row-slot parity (phase) and refresh counter mod PER (144 with CORE_CLOCK 1, 118 with 0) equal
// the GOLD's; every REFpb row command of the DUT is on a GOLD refresh edge mod 118; >= 2 refreshes; no fault; and the
// two PCs of a channel never drive a row command on the same edge.
// +S0..+S7 / +R0..+R7, or +SEED=n +NMAX=N +RMAX=M (random).  +TB0=k: edge the root leaves reset (default 5 = the origin equal to today's counted strap at zero skew).
module tb_li_hbm_timebase;
 parameter integer CC = 1;                          // CORE_CLOCK of the controller (1 = the KV plan binding)
 localparam integer NP = 8, PER = CC ? 144 : 118;
 integer PCS [0:NP-1];
 integer S[0:NP-1], R[0:NP-1], SEED=1, NMAX=-1, RMAX=0, TB0=5, x, i, errors=0, cmp=0;
 reg hck=0; always #0.512 hck=~hck;
 integer cyc=0; always @(posedge hck) cyc<=cyc+1;
 localparam integer EB = 8, RMX = 16;
 reg [NP-1:0] hr=0; reg hr_gold=0, tb_rst=0;
 wire [7:0] tb_root; ot_li_tb_root #(.P(PER),.W(8)) u_root(.clk(hck),.rst_n(tb_rst),.q(tb_root));
 wire [7:0] tbc [0:RMX];  assign tbc[0]=tb_root;
 genvar gr, gp;
 generate for (gr = 0; gr < RMX; gr = gr + 1) begin : g_rel
  ot_li_tb_relay #(.P(PER),.W(8)) u_r(.clk(hck),.d(tbc[gr]),.q(tbc[gr+1]));
 end endgenerate
 wire [327:0] po_d [0:NP-1], po_g [0:NP-1]; wire [NP-1:0] fo_d, fo_g;
 reg [4:0] pcv [0:NP-1];
 wire [NP-1:0] ph_d, ph_g, go_d, go_g; wire [7:0] rc_d [0:NP-1], rc_g [0:NP-1];
 generate for (gp = 0; gp < NP; gp = gp + 1) begin : g_pc
  wire [7:0] tap = tbc[R[gp]];
  qkd_ctrl_pc_sched_nc #(.CORE_CLOCK(CC),.ELASTIC(1)) u_d(.pll_hbm(hck),.hrst(hr[gp]),.pc(pcv[gp]),.po(po_d[gp]),.pi_v(1'b0),.ki(33'b0),.ko(),.fi(1'b0),.fo(fo_d[gp]),
   .static_cmd_owner(1'b0),.static_cmd(43'b0),.reserved_rd(1'b0),.reserved_static_col(1'b0),.reserved_write_col(1'b0),
   .static_epoch(16'b0),.expected_raw_valid(1'b0),.corrected_epoch(),.idle_hbm(),.drain_fault_hbm(),
   .p_col_v(),.p_col_we(),.p_col_sr(),.p_w_v(),.p_w_d(),.p_wd(288'b0),.p_kv_v(1'b0),.p_em_v(1'b0),.p_fault(1'b0),
   .e_sec(),.e_row(),.e_l_v(1'b0),.e_fault(1'b0),.pc_q(),.s_cr_o(),.c_v(1'b0),.c_d(287'b0),.c_context(62'b0),.f_ecdc(1'b0),
   .physical_context(),.physical_col_sr(),.expected_sr(),.obs_commit_valid(1'b0),.native_commit_valid(1'b0),.native_observer_fault(1'b0)
`ifdef OT_LI_HBM_TIMEBASE
   ,.li_tb(tap)
`endif
   );
  qkd_ctrl_pc_sched_nc_gold #(.CORE_CLOCK(CC),.ELASTIC(1)) u_g(.pll_hbm(hck),.hrst(hr_gold),.pc(pcv[gp]),.po(po_g[gp]),.pi_v(1'b0),.ki(33'b0),.ko(),.fi(1'b0),.fo(fo_g[gp]),
   .static_cmd_owner(1'b0),.static_cmd(43'b0),.reserved_rd(1'b0),.reserved_static_col(1'b0),.reserved_write_col(1'b0),
   .static_epoch(16'b0),.expected_raw_valid(1'b0),.corrected_epoch(),.idle_hbm(),.drain_fault_hbm(),
   .p_col_v(),.p_col_we(),.p_col_sr(),.p_w_v(),.p_w_d(),.p_wd(288'b0),.p_kv_v(1'b0),.p_em_v(1'b0),.p_fault(1'b0),
   .e_sec(),.e_row(),.e_l_v(1'b0),.e_fault(1'b0),.pc_q(),.s_cr_o(),.c_v(1'b0),.c_d(287'b0),.c_context(62'b0),.f_ecdc(1'b0),
   .physical_context(),.physical_col_sr(),.expected_sr(),.obs_commit_valid(1'b0),.native_commit_valid(1'b0),.native_observer_fault(1'b0));
  assign ph_d[gp] = u_d.u_ctl.core.on.phase; assign ph_g[gp] = u_g.u_ctl.core.on.phase;
  assign go_d[gp] = u_d.hgo; assign go_g[gp] = u_g.hgo;
  assign rc_d[gp] = 8'(u_d.u_ctl.core.on.ref_c % PER); assign rc_g[gp] = 8'(u_g.u_ctl.core.on.ref_c % PER);
 end endgenerate
 integer nref[0:NP-1], gref[0:NP-1], ncol=0, t0;
 wire [NP-1:0] rowv_d; generate for (gp = 0; gp < NP; gp = gp + 1) begin : g_rv assign rowv_d[gp] = po_d[gp][0]; end endgenerate
 always @(negedge hck) begin
  for (i = 0; i < NP; i = i + 1) begin
   if (po_g[i][0] && po_g[i][3:1] == 3'd6) gref[i] = cyc % PER;                       // GOLD refresh edge class
   if (go_d[i] && go_g[i]) begin
    cmp = cmp + 1;
    if (ph_d[i] !== ph_g[i] || rc_d[i] !== rc_g[i]) errors = errors + 1;
    if (po_d[i][0] && po_d[i][3:1] == 3'd6) begin
     nref[i] = nref[i] + 1; if (gref[i] < 0 || cyc % PER != gref[i]) errors = errors + 1;
    end
   end
  end
  for (i = 0; i < NP; i = i + 2) if (rowv_d[i] && rowv_d[i+1]) begin ncol = ncol + 1; errors = errors + 1; end   // shared row bus
 end
 initial begin
  PCS[0]=0; PCS[1]=1; PCS[2]=2; PCS[3]=3; PCS[4]=16; PCS[5]=17; PCS[6]=30; PCS[7]=31;
  for (i = 0; i < NP; i = i + 1) begin S[i]=0; R[i]=0; nref[i]=0; gref[i]=-1; pcv[i]=5'(PCS[i]); end
  x=$value$plusargs("SEED=%d",SEED); x=$value$plusargs("NMAX=%d",NMAX); x=$value$plusargs("RMAX=%d",RMAX); x=$value$plusargs("TB0=%d",TB0);
  if ($value$plusargs("S0=%d",x)) S[0]=x; if ($value$plusargs("S1=%d",x)) S[1]=x; if ($value$plusargs("S2=%d",x)) S[2]=x; if ($value$plusargs("S3=%d",x)) S[3]=x;
  if ($value$plusargs("S4=%d",x)) S[4]=x; if ($value$plusargs("S5=%d",x)) S[5]=x; if ($value$plusargs("S6=%d",x)) S[6]=x; if ($value$plusargs("S7=%d",x)) S[7]=x;
  if ($value$plusargs("SALL=%d",x)) for (i = 0; i < NP; i = i + 1) S[i]=x;
  if ($value$plusargs("RALL=%d",x)) for (i = 0; i < NP; i = i + 1) R[i]=x;
  if (NMAX >= 0) for (i = 0; i < NP; i = i + 1) begin S[i]=$urandom(SEED)%(NMAX+1); R[i]=$urandom(SEED)%(RMAX+1); end
  t0 = 0; for (i = 0; i < NP; i = i + 1) if (S[i] > t0) t0 = S[i];
  fork
   begin while (cyc != EB) @(negedge hck); hr_gold = 1; end
   begin while (cyc != 2 + TB0) @(negedge hck); tb_rst = 1; end
   begin : rel integer k; for (k = 0; k <= t0; k = k + 1) begin while (cyc != EB + k) @(negedge hck); for (i = 0; i < NP; i = i + 1) if (S[i] == k) hr[i] = 1; end end
  join
  repeat (PER * 6) @(negedge hck);
  for (i = 0; i < NP; i = i + 1) begin if (nref[i] < 2) errors = errors + 1; if (fo_d[i] !== 1'b0) errors = errors + 1; end
  $display("RESULT %s li_hbm_timebase skew %0d %0d %0d %0d %0d %0d %0d %0d relays %0d %0d %0d %0d %0d %0d %0d %0d tb0 %0d compared %0d refreshes %0d %0d %0d %0d %0d %0d %0d %0d row collisions %0d errors %0d",
   errors == 0 ? "PASS" : "FAIL", S[0],S[1],S[2],S[3],S[4],S[5],S[6],S[7], R[0],R[1],R[2],R[3],R[4],R[5],R[6],R[7], TB0, cmp,
   nref[0],nref[1],nref[2],nref[3],nref[4],nref[5],nref[6],nref[7], ncol, errors);
  $finish;
 end
endmodule
