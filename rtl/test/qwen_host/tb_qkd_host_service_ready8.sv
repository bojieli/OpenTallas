`timescale 1ns/1ps
// TOKEN 12-08 service_ready review (run: tools/qwen_host/service_ready8_gate.sh OUT): 8 real host endpoints (qkd_host_service_guard + qkd_host_ctrl_service_packet) linked by
// actual packets, the real step controller on role 0 (qkd_host_ctl_service_pins), and per die the staged die-reset leg
// (80 x ot_dp_rrelay_aa + a 6-flop synchroniser).  program_ready is taken as already true (worst case).
// Invariant: no die may receive a step-start (hc[38]) while its reset destination is still in reset.
//   GCTL / GADV = settle-gate length on the controller input / on each die's advertisement (0 = ungated)
//   LATE = die whose die_rst_n releases LD cycles after the others (-1: none)
module tb_qkd_host_service_ready8;
 parameter integer GCTL=128, GADV=128, LATE=5, LD=300, EPOCH=0;
 reg ck=0; always #0.4165 ck=~ck;
 reg rst=0; reg [7:0] die_rst_n=0; integer cyc=0; always @(posedge ck) cyc<=cyc+1;
 wire [7:0] txv; wire [511:0] txd[0:7]; reg [7:0] rxv=0, txcr=0; reg [511:0] rxd[0:7];
 wire [7:0] fault, sbv, adv; wire [15:0] sbe[0:7], ape[0:7]; wire [7:0] ready8[0:7], ack8[0:7]; wire [7:0] permission;
 wire [7:0] gr, gabort, lsr, dst; wire [15:0] ge[0:7]; wire [92:0] gt[0:7]; wire [181:0] hcout[0:7];
 reg [7:0] iv=0, bv=0; reg [15:0] ih[0:7]; reg [31:0] bt[0:7];
 reg begin_v=0; reg [15:0] begin_epoch=1;
 wire [181:0] chc; wire [119:0] res; reg start=0; wire ctl_svc; wire [7:0] begin_avail;
 genvar g, i;
 for (g=0; g<8; g=g+1) begin : d
  qkd_host_service_guard guard(.ck_guard(ck),.rst_n(rst),.service_protocol_fault(1'b0),.raw_faults(25'b0),.die_id(3'(g)),.physical_faults(8'b0),.transport_faults(8'b0),
   .accepted_ing_v(iv[g]),.accepted_ing_cls(2'b0),.accepted_ing_header(ih[g]),.done_v(1'b0),.done_d(64'b0),.boot_barrier_v(bv[g]),.boot_barrier_target(bt[g]),
   .begin_v(sbv[g]),.begin_epoch(sbe[g]),.pending_advertised(adv[g]),.pending_epoch(ape[g]),.local_tk(93'b0),.guarded_tk(gt[g]),.abort(gabort[g]),.service_ready(gr[g]),.service_epoch(ge[g]),.diag_raw(),.status(),.groups(),.physical_diag(),.transport_diag());
  if (GADV!=0) begin : ga kvhw_settle #(.N(GADV)) u(.clk(ck),.arst_n(die_rst_n[g]),.d(gr[g]),.q(lsr[g])); end
  else begin : ga assign lsr[g]=gr[g]; end
  qkd_host_ctrl_service_packet #(.DIE(g),.STRAPPED(1),.ENABLE_SERVICE(1)) ep(.ck(ck),.rst_n(rst),.die_id(3'(g)),.rx_v(rxv[g]),.rx_d(rxd[g]),.rx_cr(),.tx_v(txv[g]),.tx_d(txd[g]),.tx_cr(txcr[g]),
   .local_tk(gt[g]),.local_kst(10'b0),.local_boot(2'b11),.cmd_v(g==0?chc[38]:1'b0),.cmd_hc(chc),.cmd_cr(),.hc(hcout[g]),.tk8(),.kst8(),.boot8(),.seen(),.fault(fault[g]),
   .startup_allowed(1'b1),.local_service_ready(lsr[g]),.local_service_epoch(ge[g]),.begin_v(g==0?begin_v:1'b0),.begin_epoch(begin_epoch),.begin_cr(),.begin_available(begin_avail[g]),
   .service_begin_v(sbv[g]),.service_begin_epoch(sbe[g]),.pending_advertised(adv[g]),.pending_epoch(ape[g]),.service_ready8(ready8[g]),.pending_ack8(ack8[g]),.service_epoch8(),.ingest_permission(permission[g]));
  wire [80:0] leg; assign leg[0]=die_rst_n[g];
  for (i=0; i<80; i=i+1) begin : s ot_dp_rrelay_aa c(.clk(ck),.d(leg[i]),.q(leg[i+1])); end
  ot_dp_rsync #(.W(1),.S(6)) sy(.clk(ck),.a(leg[80]),.q(dst[g]));
 end
 if (GCTL!=0) begin : gc kvhw_settle #(.N(GCTL)) u(.clk(ck),.arst_n(die_rst_n[0]),.d(gr[0]),.q(ctl_svc)); end
 else begin : gc assign ctl_svc=gr[0]; end
 qkd_host_ctl_service_pins #(.ENABLE_SERVICE(1)) u_ctl(.ck(ck),.rst_n(rst),.sys_ready(die_rst_n[0]),.pb_fault(1'b0),.die_id(3'd0),.req({60'd0,start}),.pr(143'd0),.tk(744'd0),
  .service_abort(1'b0),.service_ready(ctl_svc),.begin_block(1'b0),.epoch_fault(1'b0),.service_ready8(ready8[0]),.hc(chc),.res(res));
 // addressed link: one packet per edge, every endpoint keeps its own sequence
 reg [511:0] linkq[0:63]; integer lw=0, lr=0, lc=0, j, target;
 always @(negedge ck) if (rst) begin
  rxv=0; txcr=0;
  if (lc>0) begin target=linkq[lr][31:24]; for (j=0;j<8;j=j+1) if (target==(1<<j)) begin rxv[j]=1; rxd[j]=linkq[lr]; end lr=(lr+1)%64; lc=lc-1; end
  for (j=0;j<8;j=j+1) if (txv[j]) begin if (lc==64) $fatal(1,"link overflow"); linkq[lw]=txd[j]; lw=(lw+1)%64; lc=lc+1; txcr[j]=1; end
 end
 integer errs=0, starts=0, peer_starts=0, t_first=-1, m;
 always @(negedge ck) if (rst) begin
  if (chc[38]===1'b1) begin starts++; if (t_first<0) t_first=cyc;
   if (dst!==8'hFF) begin errs++; if (errs<5) $display("EARLY step issued cyc=%0d dst=%b ready8=%b", cyc, dst, ready8[0]); end end
  for (m=1;m<8;m=m+1) if (hcout[m][38]===1'b1) begin peer_starts++;
   if (dst[m]!==1'b1) begin errs++; if (errs<5) $display("EARLY step delivered to die %0d in reset cyc=%0d", m, cyc); end end
 end
 integer since=0;
 always @(negedge ck) begin since=(die_rst_n[0]&&starts==0)?since+1:0; start<=(since%8==1)&&!EPOCH; end
 task edges(input integer n); repeat (n) begin @(posedge ck); #0.01; end endtask
 task mark(input integer die); begin @(posedge ck); #0.1; iv[die]=1; ih[die]=2; @(posedge ck); #0.1; iv[die]=0; edges(10); @(posedge ck); #0.1; bv[die]=1; bt[die]=0; @(posedge ck); #0.1; bv[die]=0; end endtask
 task need(input reg ok, input [511:0] why); if (!ok) begin errs++; $display("FAIL %0s ready8=%b ack8=%b fault=%b", why, ready8[0], ack8[0], fault); end endtask
 integer k;
 initial begin
  for (j=0;j<8;j++) begin ih[j]=0; bt[j]=0; rxd[j]=0; end
  edges(4); rst=1; edges(20);
  @(negedge ck); die_rst_n=8'hFF; if (LATE>=0) die_rst_n[LATE]=1'b0;
  if (LATE>=0) begin edges(LD); @(negedge ck); die_rst_n[LATE]=1'b1; end
  edges(600);
  if (!EPOCH) begin
   need(starts==1, "exactly one step issued"); need(peer_starts==7, "all seven peers got the step"); need(fault==0, "no packet fault");
  end else begin
   // an active epoch with die soft resets (host domain stays up): the gated advertisement must still converge
   need(ready8[0]==8'hFF, "all ready before BEGIN");
   @(posedge ck); #0.1; begin_v=1; @(posedge ck); #0.1; begin_v=0; edges(200); need(ack8[0]==8'hFF && fault==0, "pending ack after BEGIN");
   for (k=0;k<8;k++) mark(k); edges(100); need(ready8[0]==8'hFF && fault==0, "all ready in epoch 1");
   @(negedge ck); die_rst_n[3]=0; edges(40); need(GADV==0 || ready8[0][3]==0, "peer die reset withdraws its bit");
   @(negedge ck); die_rst_n[3]=1; edges(400); need(ready8[0]==8'hFF && fault==0, "peer bit returns after its settle");
   @(negedge ck); die_rst_n[0]=0; edges(40); need(GADV==0 || ready8[0][0]==0, "role0 die reset withdraws bit 0");
   @(negedge ck); die_rst_n[0]=1; edges(400); need(ready8[0]==8'hFF && fault==0, "bit 0 returns after its settle");
   begin_epoch=2; @(posedge ck); #0.1; begin_v=1; @(posedge ck); #0.1; begin_v=0;
   @(negedge ck); die_rst_n[6]=0; edges(60); @(negedge ck); die_rst_n[6]=1; edges(300); need(ack8[0]==8'hFF && fault==0, "die reset during BEGIN: all acks");
   for (k=0;k<8;k++) mark(k); edges(100); need(ready8[0]==8'hFF && fault==0, "all ready in epoch 2");
  end
  $display("SRDY8 %0s GCTL=%0d GADV=%0d LATE=%0d EPOCH=%0d first_step=%0d starts=%0d peer_starts=%0d errors=%0d", errs==0?"PASS":"FAIL", GCTL, GADV, LATE, EPOCH, t_first, starts, peer_starts, errs);
  $finish;
 end
 initial begin #20000; $display("SRDY8 FAIL timeout"); $finish; end
endmodule
