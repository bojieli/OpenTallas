`timescale 1ns/1ps
// TOKEN 12-08: ingest_permission must not be open while any die's staged reset destinations are held.  Die modules:
// qkd_host_service_guard_mu + qkd_host_ctrl_token_service_packet_collected_mu_sa (parameters of the KV tx core).
// CASE 0 BEGIN after all dies settled   1 BEGIN inside the settle window   2 peer 5 releases late   3 peer 5 never
// releases   4 soft reset of die 3 with ingest open   5 EPOCH-ABORT OBLIGATION: after that reset die 3 must not report
// ready again for the SAME epoch (its die-domain and HBM contents are gone; nothing but a new BEGIN may re-admit it)
// 6 the host-side recovery: it issues a new BEGIN once all report ready and re-sends.  LOCK=1 compares every output with the ORIGINAL packet each cycle.
module tb_qkd_host_ingest_settle;
 parameter integer SA=1, SAMUT=0, GADV=128, CASE=1, LOCK=0, TIE=0, SLACK=24, CAPQ=0;
 reg ck=0; always #0.4165 ck=~ck;
 reg rst=0; reg [7:0] die_rst_n=0; integer cyc=0; always @(posedge ck) cyc<=cyc+1;
 reg [7:0] rxv=0, txcr=0; reg [511:0] rxd[0:7]; wire [7:0] txv; wire [511:0] txd[0:7];
 wire [7:0] gr, lsr, dst, settled, perm, fault; wire [15:0] ge[0:7]; wire [92:0] gt[0:7]; wire [7:0] ready8[0:7], ack8[0:7];
 reg [7:0] iv=0, bv=0; reg [15:0] ih[0:7]; reg [31:0] bt[0:7];
 reg begin_v=0; reg [15:0] begin_epoch=1; integer mism=0;
 integer early_ack=0;
 genvar g, i;
 for (g=0; g<8; g=g+1) begin : d
  wire  a_rx_cr, b_rx_cr;
  wire  a_tx_v, b_tx_v;
  wire [511:0] a_tx_d, b_tx_d;
  wire  a_cmd_cr, b_cmd_cr;
  wire [39-1:0] a_hc, b_hc;
  wire [743:0] a_tk8, b_tk8;
  wire [79:0] a_kst8, b_kst8;
  wire [15:0] a_boot8, b_boot8;
  wire [7:0] a_seen, b_seen;
  wire  a_fault, b_fault;
  wire  a_begin_cr, b_begin_cr;
  wire  a_begin_available, b_begin_available;
  wire  a_service_begin_v, b_service_begin_v;
  wire [15:0] a_service_begin_epoch, b_service_begin_epoch;
  wire  a_pending_advertised, b_pending_advertised;
  wire [15:0] a_pending_epoch, b_pending_epoch;
  wire [7:0] a_service_ready8, b_service_ready8;
  wire [7:0] a_pending_ack8, b_pending_ack8;
  wire [127:0] a_service_epoch8, b_service_epoch8;
  wire  a_ingest_permission, b_ingest_permission;
  wire  a_token_request_valid, b_token_request_valid;
  wire [17:0] a_token_request_token, b_token_request_token;
  wire [17:0] a_token_request_position, b_token_request_position;
  wire [1:0] a_token_request_generation, b_token_request_generation;
  wire  a_token_grant_ready, b_token_grant_ready;
  wire  a_token_epoch_valid, b_token_epoch_valid;
  wire [15:0] a_token_epoch, b_token_epoch;
  wire  a_cancel_valid, b_cancel_valid;
  wire [58:0] a_cancel_tag, b_cancel_tag;
  wire [1:0] a_cancel_generation, b_cancel_generation;
  wire  a_cancel_done, b_cancel_done;
  wire  a_cancel_fault, b_cancel_fault;
  wire [3:0] a_cancel_drained, b_cancel_drained;

  qkd_host_service_guard_mu guard(.ck_guard(ck),.rst_n(rst),.raw_faults(25'b0),.die_id(3'(g)),.physical_faults(8'b0),.transport_faults(8'b0),
   .accepted_ing_v(iv[g]),.accepted_ing_cls(2'b0),.accepted_ing_header(ih[g]),.done_v(1'b0),.done_d(64'b0),.boot_barrier_v(bv[g]),.boot_barrier_target(bt[g]),
   .begin_v(a_service_begin_v),.begin_epoch(a_service_begin_epoch),.pending_advertised(a_pending_advertised),.pending_epoch(a_pending_epoch),.local_tk(93'b0),
   .guarded_tk(gt[g]),.abort(),.service_ready(gr[g]),.service_epoch(ge[g]),.diag_raw(),.status(),.groups(),.physical_diag(),.transport_diag(),.service_protocol_fault(1'b0));
  kvhw_settle #(.N(128)) flag(.clk(ck),.arst_n(die_rst_n[g]),.d(1'b1),.q(settled[g]));
  if (GADV!=0) begin : ga kvhw_settle #(.N(GADV)) u(.clk(ck),.arst_n(die_rst_n[g]),.d(gr[g]),.q(lsr[g])); end else begin : ga assign lsr[g]=gr[g]; end
  // CAPQ=1: the capture flop of the core_tx wrapper (wrappers_sa), on the controller reset
  wire raw_settled=TIE?1'b1:settled[g];
  reg cap_q=0; always @(posedge ck or negedge rst) if(!rst) cap_q<=0; else cap_q<=raw_settled;
  qkd_host_ctrl_token_service_packet_collected_mu_sa #(.SETTLE_ACK(SA),.SA_MUT(SAMUT),.DIE(0),.STRAPPED(1),.ENABLE_SERVICE(1),.ENABLE_TOKEN(1),.HCW(39),.MU(1),.HDR_PREDECODE(1),.RP_REPL(4))
   ep(.ck(ck),.rst_n(rst),.die_id(3'(g)),.rx_v(rxv[g]),.rx_d(rxd[g]),.rx_cr(a_rx_cr),.tx_v(a_tx_v),.tx_d(a_tx_d),.tx_cr(txcr[g]),.local_tk(gt[g]),.local_kst(10'b0),.local_boot(2'b11),.cmd_v(1'b0),.cmd_hc(39'b0),.cmd_cr(a_cmd_cr),.hc(a_hc),.tk8(a_tk8),.kst8(a_kst8),.boot8(a_boot8),.seen(a_seen),.fault(a_fault),.startup_allowed(1'b1),.local_service_ready(lsr[g]),.local_service_epoch(ge[g]),.begin_v((g==0)&&begin_v),.begin_epoch(begin_epoch),.begin_cr(a_begin_cr),.begin_available(a_begin_available),.service_begin_v(a_service_begin_v),.service_begin_epoch(a_service_begin_epoch),.pending_advertised(a_pending_advertised),.pending_epoch(a_pending_epoch),.service_ready8(a_service_ready8),.pending_ack8(a_pending_ack8),.service_epoch8(a_service_epoch8),.ingest_permission(a_ingest_permission),.por_n(rst),.token_wrap_fence_valid('0),.token_wrap_drained('0),.token_wrap_link_reset_seen('0),.token_wrap_retraining_done('0),.token_allocator_fault('0),.package_abort('0),.abort_drained(4'b0),.token_request_valid(a_token_request_valid),.token_request_ready(1'b0),.token_request_token(a_token_request_token),.token_request_position(a_token_request_position),.token_request_generation(a_token_request_generation),.token_grant_valid('0),.token_grant_ready(a_token_grant_ready),.token_grant_epoch('0),.token_grant_token('0),.token_grant_position('0),.token_grant_generation('0),.token_grant_tag('0),.allocated_valid('0),.allocated_delivered('0),.allocated_epoch('0),.allocated_token('0),.allocated_position('0),.allocated_generation('0),.token_epoch_valid(a_token_epoch_valid),.token_epoch(a_token_epoch),.cancel_valid(a_cancel_valid),.cancel_tag(a_cancel_tag),.cancel_generation(a_cancel_generation),.cancel_done(a_cancel_done),.cancel_fault(a_cancel_fault),.cancel_drained(a_cancel_drained),.terminal_accepted('0),.settled(CAPQ?cap_q:raw_settled));
  if (LOCK) begin : ref_
   qkd_host_ctrl_token_service_packet_collected_mu #(.DIE(0),.STRAPPED(1),.ENABLE_SERVICE(1),.ENABLE_TOKEN(1),.HCW(39),.MU(1),.HDR_PREDECODE(1),.RP_REPL(4)) ep(.ck(ck),.rst_n(rst),.die_id(3'(g)),.rx_v(rxv[g]),.rx_d(rxd[g]),.rx_cr(b_rx_cr),.tx_v(b_tx_v),.tx_d(b_tx_d),.tx_cr(txcr[g]),.local_tk(gt[g]),.local_kst(10'b0),.local_boot(2'b11),.cmd_v(1'b0),.cmd_hc(39'b0),.cmd_cr(b_cmd_cr),.hc(b_hc),.tk8(b_tk8),.kst8(b_kst8),.boot8(b_boot8),.seen(b_seen),.fault(b_fault),.startup_allowed(1'b1),.local_service_ready(lsr[g]),.local_service_epoch(ge[g]),.begin_v((g==0)&&begin_v),.begin_epoch(begin_epoch),.begin_cr(b_begin_cr),.begin_available(b_begin_available),.service_begin_v(b_service_begin_v),.service_begin_epoch(b_service_begin_epoch),.pending_advertised(b_pending_advertised),.pending_epoch(b_pending_epoch),.service_ready8(b_service_ready8),.pending_ack8(b_pending_ack8),.service_epoch8(b_service_epoch8),.ingest_permission(b_ingest_permission),.por_n(rst),.token_wrap_fence_valid('0),.token_wrap_drained('0),.token_wrap_link_reset_seen('0),.token_wrap_retraining_done('0),.token_allocator_fault('0),.package_abort('0),.abort_drained(4'b0),.token_request_valid(b_token_request_valid),.token_request_ready(1'b0),.token_request_token(b_token_request_token),.token_request_position(b_token_request_position),.token_request_generation(b_token_request_generation),.token_grant_valid('0),.token_grant_ready(b_token_grant_ready),.token_grant_epoch('0),.token_grant_token('0),.token_grant_position('0),.token_grant_generation('0),.token_grant_tag('0),.allocated_valid('0),.allocated_delivered('0),.allocated_epoch('0),.allocated_token('0),.allocated_position('0),.allocated_generation('0),.token_epoch_valid(b_token_epoch_valid),.token_epoch(b_token_epoch),.cancel_valid(b_cancel_valid),.cancel_tag(b_cancel_tag),.cancel_generation(b_cancel_generation),.cancel_done(b_cancel_done),.cancel_fault(b_cancel_fault),.cancel_drained(b_cancel_drained),.terminal_accepted('0));
   always @(negedge ck) if (rst && ({a_rx_cr,a_tx_v,a_tx_d,a_cmd_cr,a_hc,a_tk8,a_kst8,a_boot8,a_seen,a_fault,a_begin_cr,a_begin_available,a_service_begin_v,a_service_begin_epoch,a_pending_advertised,a_pending_epoch,a_service_ready8,a_pending_ack8,a_service_epoch8,a_ingest_permission,a_token_request_valid,a_token_request_token,a_token_request_position,a_token_request_generation,a_token_grant_ready,a_token_epoch_valid,a_token_epoch,a_cancel_valid,a_cancel_tag,a_cancel_generation,a_cancel_done,a_cancel_fault,a_cancel_drained} !== {b_rx_cr,b_tx_v,b_tx_d,b_cmd_cr,b_hc,b_tk8,b_kst8,b_boot8,b_seen,b_fault,b_begin_cr,b_begin_available,b_service_begin_v,b_service_begin_epoch,b_pending_advertised,b_pending_epoch,b_service_ready8,b_pending_ack8,b_service_epoch8,b_ingest_permission,b_token_request_valid,b_token_request_token,b_token_request_position,b_token_request_generation,b_token_grant_ready,b_token_epoch_valid,b_token_epoch,b_cancel_valid,b_cancel_tag,b_cancel_generation,b_cancel_done,b_cancel_fault,b_cancel_drained})) mism++;
  end
  // requirement: no pending acknowledgement is recorded (at the die itself or at die 0) before that die has settled
  reg own_d=0, root_d=0;
  always @(negedge ck) if (rst) begin
   if (a_pending_ack8[g]===1'b1 && !own_d && settled[g]!==1'b1) early_ack++;
   if (ack8[0][g]===1'b1 && !root_d && settled[g]!==1'b1) early_ack++;
   own_d=a_pending_ack8[g]===1'b1; root_d=ack8[0][g]===1'b1;
  end
  assign txv[g]=a_tx_v; assign txd[g]=a_tx_d; assign perm[g]=a_ingest_permission; assign fault[g]=a_fault; assign ready8[g]=a_service_ready8; assign ack8[g]=a_pending_ack8;
  wire [80:0] leg; assign leg[0]=die_rst_n[g];
  for (i=0; i<80; i=i+1) begin : s ot_dp_rrelay_aa c(.clk(ck),.d(leg[i]),.q(leg[i+1])); end
  ot_dp_rsync #(.W(1),.S(6)) sy(.clk(ck),.a(leg[80]),.q(dst[g]));
 end
 reg [511:0] linkq[0:127]; integer lw=0, lr=0, lc=0, j, target;
 always @(negedge ck) if (rst) begin
  rxv=0; txcr=0;
  if (lc>0) begin target=linkq[lr][31:24]; for (j=0;j<8;j=j+1) if (target==(1<<j)) begin rxv[j]=1; rxd[j]=linkq[lr]; end lr=(lr+1)%128; lc=lc-1; end
  for (j=0;j<8;j=j+1) if (txv[j]) begin if (lc==128) $fatal(1,"link overflow"); linkq[lw]=txd[j]; lw=(lw+1)%128; lc=lc+1; txcr[j]=1; end
 end
 integer errs=0, run_=0, worst=0, t_open=-1, t_begin=-1;
 always @(negedge ck) if (rst) begin
  if (perm[0]===1'b1 && t_open<0 && t_begin>=0) t_open=cyc-t_begin;
  // consecutive cycles with ingest open at die 0 while some die's destinations are held
  if (perm[0]===1'b1 && dst!==8'hFF) begin run_++; if (run_>worst) worst=run_; end else run_=0;
 end
 task edges(input integer n); repeat (n) begin @(posedge ck); #0.01; end endtask
 task mark(input integer die); begin @(posedge ck); #0.1; iv[die]=1; ih[die]=2; @(posedge ck); #0.1; iv[die]=0; edges(10); @(posedge ck); #0.1; bv[die]=1; bt[die]=0; @(posedge ck); #0.1; bv[die]=0; end endtask
 task begin_(input integer e); begin begin_epoch=e; @(posedge ck); #0.1; begin_v=1; t_begin=cyc; t_open=-1; @(posedge ck); #0.1; begin_v=0; end endtask
 task need(input reg ok, input [511:0] why); if (!ok) begin errs++; $display("FAIL %0s ready8=%b ack8=%b perm=%b fault=%b", why, ready8[0], ack8[0], perm, fault); end endtask
 integer k;
 initial begin
  for (j=0;j<8;j++) begin ih[j]=0; bt[j]=0; rxd[j]=0; end
  edges(4); rst=1; edges(40);
  @(negedge ck); die_rst_n=8'hFF; if (CASE==2||CASE==3) die_rst_n[5]=0;
  if (CASE==0||CASE>=4) edges(400); else if (CASE==1) edges(10); else edges(180);
  begin_(1);
  if (CASE==2) begin edges(200); @(negedge ck); die_rst_n[5]=1; end
  edges(500);
  if (CASE==3) begin need(perm[0]===1'b0 && fault==0, "ingest stays closed with a peer never released"); end
  else begin
   need(perm[0]===1'b1 && fault==0, "ingest opens once every die released");
   for (k=0;k<8;k++) mark(k); edges(150); need(ready8[0]==8'hFF && fault==0, "all ready after barriers");
  end
  if (CASE==4) begin
   @(negedge ck); die_rst_n[3]=0; edges(200); need(perm[0]===1'b0 || SA==0, "ingest closes on a die soft reset");
   @(negedge ck); die_rst_n[3]=1; edges(400); need(ready8[0]==8'hFF && fault==0, "die back after its settle");
   need(perm[0]===1'b1, "ingest reopens");
  end
  if (CASE==5||CASE==6) begin
   @(negedge ck); die_rst_n[3]=0; edges(200); @(negedge ck); die_rst_n[3]=1; edges(400);
   if (CASE==5) need(!(ready8[0]==8'hFF && begin_epoch==1), "reset die re-admitted into the same epoch with no new BEGIN");
   else begin
    need(ready8[0]==8'hFF && fault==0, "all ready before the recovery BEGIN");
    begin_(2); edges(500); need(perm[0]===1'b1 && ready8[0]!=8'hFF && fault==0, "new epoch: ingest open, nobody ready until re-sent");
    for (k=0;k<8;k++) mark(k); edges(150); need(ready8[0]==8'hFF && fault==0, "ready after the re-send");
   end
  end
  if (worst > (CASE>=4 ? SLACK : 0)) begin errs++; $display("FAIL ingest open with a die held in reset for %0d cycles", worst); end
  if (early_ack!=0) begin errs++; $display("FAIL %0d acknowledgements recorded for a die that had not settled", early_ack); end
  if (LOCK && mism!=0) begin errs++; $display("FAIL lockstep mismatches %0d", mism); end
  $display("ING %0s CAPQ=%0d", errs==0?"PASS":"FAIL", CAPQ);
  $display("ING %0s SA=%0d SAMUT=%0d CASE=%0d LOCK=%0d TIE=%0d begin_to_open=%0d exposed=%0d mismatches=%0d errors=%0d", errs==0?"PASS":"FAIL", SA, SAMUT, CASE, LOCK, TIE, t_open, worst, mism, errs);
  $finish;
 end
 initial begin #30000; $display("ING FAIL timeout"); $finish; end
endmodule
