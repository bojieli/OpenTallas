`timescale 1ns/1ps
// LI-RESETORIGIN 12-06: release-skew bench of the hub boot chain (tools/qwen_static_kv/run_li_reset_origin.sh, hub part).
// Real RTL: a 3-slot chain  qkd_host_pc_slice_die_head -> qkd_host_pc_slice_die -> qkd_host_pc_slice_die  (bgi -> bgo),
// each with its real qkd_host_pc_slice (boot switch, boot self-test) inside.  The bench is the sequencer (one boot
// start TGO edges after the NOMINAL hbm release, as ot_qwen_sys_rst_seq T_HBM_GO) and, per slot, the PC controller's
// contract (qkd_ctrl_pc_nc): the controller leaves reset D edges after its slice and its scheduler STRAP (118) edges
// later; a boot command launched earlier is an f_early fault ("in-window start"); a slot that never gets its boot_go
// never boots ("early start": the start passed while the slot was still in hbm reset).
// Per-slot hbm release skew +S0 +S1 +S2 (edges after nominal), +D0 +D1 +D2 controller skew, or +SEED=n +NMAX=N +DMAX=M.
// PASS iff every slot: exactly one boot_go, a first boot command, launched >= controller release + STRAP, no fault.
module tb_li_boot_origin;
 localparam integer NS = 3, STRAP = 118, HB = 24;
 integer S[0:NS-1], D[0:NS-1], SEED=1, NMAX=-1, DMAX=0, TGO=160, x, j, errors=0;
 reg ck=0; always #0.4165 ck=~ck;
 integer cyc=0; always @(posedge ck) cyc<=cyc+1;
 reg host_rst_n=0; reg [NS-1:0] hbm_rst_n=0; reg bg0=0;
 wire [NS:0] bg; assign bg[0]=bg0;
 wire [287:0] es [0:NS-1]; wire [NS-1:0] fo_f;
 wire [31:0] sk[0:NS], sd[0:NS], so[0:NS], sf[0:NS]; wire [31:0] co[0:NS], ao[0:NS]; wire [290:0] fo[0:NS-1];
 qkd_host_pc_slice_die_head u_s0(.ck(ck),.host_rst_n(host_rst_n),.hbm_rst_n(hbm_rst_n[0]),.lpc(5'd0),.bgi(bg[0]),.bgo(bg[1]),
  .fi(291'b0),.fo(fo[0]),.co(co[1]),.ao(ao[1]),.fault_o(fo_f[0]),.land_es(288'b0),.land_er(),.ctrl_es(es[0]),.ctrl_er(261'b0),
  .ctrl_completion_v(1'b0),.ctrl_completion_we(1'b0),.sko(sk[1]),.sdo(sd[1]),.soo(so[1]),.sfo(sf[1]));
 genvar g;
 generate for (g = 1; g < NS; g = g + 1) begin : g_s
  qkd_host_pc_slice_die u_s(.ck(ck),.host_rst_n(host_rst_n),.hbm_rst_n(hbm_rst_n[g]),.lpc(5'(g)),.bgi(bg[g]),.bgo(bg[g+1]),
   .fi(291'b0),.fo(fo[g]),.ci(co[g]),.co(co[g+1]),.ai(ao[g]),.ao(ao[g+1]),.fault_i(1'b0),.fault_o(fo_f[g]),
   .land_es(288'b0),.land_er(),.ctrl_es(es[g]),.ctrl_er(261'b0),.ctrl_completion_v(1'b0),.ctrl_completion_we(1'b0),
   .ski(sk[g]),.sdi(sd[g]),.soi(so[g]),.sfi(sf[g]),.sko(sk[g+1]),.sdo(sd[g+1]),.soo(so[g+1]),.sfo(sf[g+1]));
 end endgenerate
 wire [NS-1:0] go = {g_s[2].u_s.u_slice.boot_go, g_s[1].u_s.u_slice.boot_go, u_s0.u_slice.boot_go};
 wire [NS-1:0] cmd = {es[2][0], es[1][0], es[0][0]};
 integer ngo[0:NS-1], first[0:NS-1], goat[0:NS-1];
 always @(negedge ck) for (j = 0; j < NS; j = j + 1) begin
  if (go[j] === 1'b1) begin ngo[j] = ngo[j] + 1; if (goat[j] < 0) goat[j] = cyc; end
  if (cmd[j] === 1'b1 && first[j] < 0) first[j] = cyc;
 end
 reg [8*8-1:0] nm;
 initial begin
  for (j = 0; j < NS; j = j + 1) begin S[j]=0; D[j]=0; ngo[j]=0; first[j]=-1; goat[j]=-1; end
  if ($value$plusargs("S0=%d",x)) S[0]=x; if ($value$plusargs("S1=%d",x)) S[1]=x; if ($value$plusargs("S2=%d",x)) S[2]=x;
  if ($value$plusargs("D0=%d",x)) D[0]=x; if ($value$plusargs("D1=%d",x)) D[1]=x; if ($value$plusargs("D2=%d",x)) D[2]=x;
  x=$value$plusargs("SEED=%d",SEED); x=$value$plusargs("NMAX=%d",NMAX); x=$value$plusargs("DMAX=%d",DMAX); x=$value$plusargs("TGO=%d",TGO);
  if (NMAX >= 0) for (j = 0; j < NS; j = j + 1) begin S[j]=$urandom(SEED)%(NMAX+1); D[j]=$urandom(SEED)%(DMAX+1); end
  repeat (4) @(negedge ck); host_rst_n = 1;
  fork
   begin while (cyc != HB + S[0]) @(negedge ck); hbm_rst_n[0] = 1; end
   begin while (cyc != HB + S[1]) @(negedge ck); hbm_rst_n[1] = 1; end
   begin while (cyc != HB + S[2]) @(negedge ck); hbm_rst_n[2] = 1; end
   begin while (cyc != HB + TGO) @(negedge ck); bg0 = 1; @(negedge ck); bg0 = 0; end
  join
  repeat (900) @(negedge ck);
  for (j = 0; j < NS; j = j + 1) begin
   if (ngo[j] != 1) errors = errors + 1;                                  // lost (0) or repeated start
   else if (first[j] < 0) errors = errors + 1;                            // never booted
   else if (first[j] < HB + S[j] + D[j] + 1 + STRAP) errors = errors + 1; // boot command inside the strap: f_early
   if (fo_f[j] !== 1'b0) errors = errors + 1;
  end
  $display("RESULT %s li_boot_origin tgo %0d skew %0d %0d %0d ctl %0d %0d %0d starts %0d %0d %0d go@release+ %0d %0d %0d cmd@ctl_release+ %0d %0d %0d (need >= %0d) errors %0d",
   errors == 0 ? "PASS" : "FAIL", TGO, S[0], S[1], S[2], D[0], D[1], D[2], ngo[0], ngo[1], ngo[2],
   goat[0] < 0 ? -1 : goat[0] - (HB + S[0]), goat[1] < 0 ? -1 : goat[1] - (HB + S[1]), goat[2] < 0 ? -1 : goat[2] - (HB + S[2]),
   first[0] < 0 ? -1 : first[0] - (HB + S[0] + D[0]), first[1] < 0 ? -1 : first[1] - (HB + S[1] + D[1]),
   first[2] < 0 ? -1 : first[2] - (HB + S[2] + D[2]), STRAP + 1, errors);
  $finish;
 end
endmodule
