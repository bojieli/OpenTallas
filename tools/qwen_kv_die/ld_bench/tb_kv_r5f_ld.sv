`timescale 1ps/1fs
// KV-R5F-BENCH 12-04: does the PC return path of a +1 group-bus group need LD+1?
// One calendar group of the R5f compile (qkd_kvs_grp_h SAME_CLOCK=1 + 4 x qkd_kvs_pc, nc32 tile family), loaded with
// the R5f MIXED-image calendar words of that group (landing LD/RC from the image, +LD_ADD for the trial), the D
// registered group-bus stages of the plan (slg.o_pc{0..3} -> kvpc i_grp, D = 0 or 1, same clock) and a PHY model
// (RL 23).  Stage-1 K pass (kgo + ctrl_go at one core cycle) and V pass (vgo 1141 cycles later) with a real
// controller; scoreboard at the group boundary: every landing expected_put (l_put) must meet an actual_valid from its
// PC on the SAME edge, every put counted, no landing / calendar / ring / front fault.
// plusargs: +D=n  +LDOV=n (override LD field of word 3, default image)  +T=ctx  +STACK=s +GROUP=g +DIR=path
module tb_kv_r5f_ld;
 integer RCOV=-1, LAY=1, CSK=0, RL=23, D=0, LDOV=-1, T=200, STACK=0, GROUP=1, GORD=3;
 string dir;
 reg ck=0; initial begin #1000; forever #312.5 ck=~ck; end   // one clock (SAME_CLOCK): HBM edge = core edge
 reg rst_n=0;
 reg [270:0] i_ctl=0;
 wire [127:0] o_pc [0:3];
 wire [304:0] i_pc [0:3];
 // ---- group-bus stages (relay_depth D on slg.o_pc*; ot_dp_dly stages on the die clock) ----
 reg [127:0] st [0:3][0:7];
 wire [127:0] f_pc [0:3];
 genvar q;
 generate for (q=0;q<4;q=q+1) begin : g_st
  integer k;
  always @(posedge ck) begin st[q][0] <= o_pc[q]; for (k=1;k<8;k=k+1) st[q][k] <= st[q][k-1]; end
  assign f_pc[q] = (D==0) ? o_pc[q] : st[q][D-1];
 end endgenerate
 wire [1055:0] rsp; wire [1061:0] krsp; wire afo; wire yest; wire [17:0] ytok; wire [15:0] ytep; wire [270:0] odn; wire [143:0] octl;
 qkd_kvs_grp g (.ck(ck), .rst_n(rst_n), .afk(1'b0), .afv(1'b0), .afu(1'b0), .i_up(144'b0), .hck(ck), .hrst_n(rst_n), .slg__cfg_stack(2'(STACK)), .slg__cfg_group(3'(GROUP)),
  .kreq(38'b0), .vreq(15'b0), .x__est(13'b0), .x__tok(18'b0), .x__tep(16'b0), .rsp(rsp), .krsp(krsp), .af__fault(afo), .y__est__0_1(yest), .y__tok(ytok), .y__tep(ytep),
  .i_ctl(i_ctl), .i_pc0(i_pc[0]), .i_pc1(i_pc[1]), .i_pc2(i_pc[2]), .i_pc3(i_pc[3]), .o_pc0(o_pc[0]), .o_pc1(o_pc[1]), .o_pc2(o_pc[2]), .o_pc3(o_pc[3]), .o_dn(odn), .o_ctl(octl));
 wire [270:0] odn_w = odn;
 wire [327:0] po [0:3]; reg [288:0] pi [0:3]; wire [3:0] rfault;
 generate for (q=0;q<4;q=q+1) begin : g_pc
  wire [0:0] fo, cv, cwe, hcv, hcwe; wire [260:0] er, her; wire [32:0] ko; wire [287:0] land_es; wire [298:0] o_next; wire [779:0] o_prev;
  assign rfault[q] = u.w_pc__return_fault_core | u.w_pc__return_fault_hbm | u.w_pc__cal_fault_hbm | u.w_pc__front_fault_go_hbm | u.w_pc__front_fault_overflow_hbm;
  qkd_kvs_pc u (.ck(ck), .rst_n(rst_n), .hck(ck), .hrst_n(rst_n), .pc__pc(5'(4*GORD+q)), .pc__pi(pi[q]), .pc__ki(33'b0), .pc__fi(1'b0), .pc__cfg_stack(2'(STACK)),
   .pc__front_hbm_data({4{ck}}), .pc__return_hbm_data({4{ck}}), .x__est__0_1(1'b0), .pc__land_er(261'b0), .pc__hes(288'b0),
   .pc__fo(fo), .pc__er(er), .pc__ko(ko), .pc__po(po[q]), .pc__completion_v(cv), .pc__completion_we(cwe), .pc__land_es(land_es), .pc__her(her),
   .pc__hcompletion_v(hcv), .pc__hcompletion_we(hcwe), .i_grp(f_pc[q]), .i_next(780'b0), .i_prev(299'b0), .o_grp(i_pc[q]), .o_next(o_next), .o_prev(o_prev));
 end endgenerate
 // ---- PHY model (RL 23 core/HBM edges), one per PC ----
 function automatic [71:0] ecc(input [63:0] d);
  reg [71:0] c; integer j; begin c=0; j=0; for (integer p=1;p<=71;p++) if ((p&(p-1))!=0) begin c[p-1]=d[j]; j++; end
  for (integer k=0;k<7;k++) for (integer p=1;p<=71;p++) if ((p&(1<<k))!=0) c[(1<<k)-1]^=c[p-1]; c[71]=^c[70:0]; ecc=c; end
 endfunction
 function automatic [287:0] encode(input [255:0] d); for (integer j=0;j<4;j++) encode[j*72+:72]=ecc(d[j*64+:64]); endfunction
 function automatic [255:0] payload(input integer sector, row);
  for (integer j=0;j<8;j++) payload[j*32+:32]=32'hac100000^32'(sector*311+j*31+row*65537);
 endfunction
 reg [288:0] due [0:3][0:200000]; integer last_arr [0:3]; integer openrow [0:3][0:31]; integer edge_num=0; reg phy_on=0; integer reads[0:3];
 initial for (integer p=0;p<4;p++) begin last_arr[p]=0; reads[p]=0; for (integer j=0;j<=200000;j++) due[p][j]=0; for (integer j=0;j<32;j++) openrow[p][j]=-1; end
 always @(posedge ck) begin
  edge_num++;
  for (integer p=0;p<4;p++) begin
   if (po[p][0] && po[p][3:1]==1) openrow[p][po[p][8:4]] = po[p][27:9];
   if (phy_on && po[p][28] && !po[p][29]) begin : rd
    automatic integer bank=po[p][34:30], col=po[p][39:35], sec=((bank>>2)<<7)|(col<<2)|(bank&3), arrival=edge_num+RL;
    if (arrival<=last_arr[p]) arrival=last_arr[p]+1; last_arr[p]=arrival;
    due[p][arrival]={encode(payload(sec,openrow[p][bank])),1'b1}; reads[p]++;
   end
  end
 end
 always @(negedge ck) for (integer p=0;p<4;p++) begin pi[p] = due[p][edge_num+1]; due[p][edge_num+1] = 0; end
 // ---- scoreboard at the group boundary: l_put (landing expected) vs actual_valid (PC return) ----
 integer put_t [0:3][$]; integer act_t [0:3][$]; integer cyc=0;
 always @(posedge ck) begin
  cyc++;
  for (integer p=0;p<4;p++) begin
   if (g.w_lcal__l_put[p]) put_t[p].push_back(cyc);
   if (i_pc[p][288]) act_t[p].push_back(cyc);
  end
 end
 // ---- debug: first return-ring fault condition of PC0 ----
 integer dbg=0;
 integer dbg2=0; integer dbg3=0;
 always @(posedge ck) if (dbg2<12 && g_pc[0].u.u_pc.u_pce.u_path.u_return.slot) begin dbg2++; $display("SLOT cyc=%0d ra=%0d pub=%b rd_meta=%h meta=%h wp=%0d", cyc, g_pc[0].u.u_pc.u_pce.u_path.u_return.ra, g_pc[0].u.u_pc.u_pce.u_path.u_return.pub_sync2, g_pc[0].u.u_pc.u_pce.u_path.u_return.read_data[287:256], g_pc[0].u.u_pc.u_pce.u_path.u_return.meta, g_pc[0].u.u_pc.u_pce.u_path.u_return.wp); end
 always @(posedge ck) if (dbg<6 && g_pc[0].u.u_pc.u_pce.u_path.u_return.slot) begin : dbgb
  automatic integer ra = g_pc[0].u.u_pc.u_pce.u_path.u_return.ra;
  if (g_pc[0].u.u_pc.u_pce.u_path.u_return.pub_sync2[ra] !== ~g_pc[0].u.u_pc.u_pce.u_path.u_return.rp[3] || g_pc[0].u.u_pc.u_pce.u_path.u_return.observed_valid[ra] !== 1'b1 || g_pc[0].u.u_pc.u_pce.u_path.u_return.read_data[287:256] !== g_pc[0].u.u_pc.u_pce.u_path.u_return.meta) begin
   dbg++; $display("RINGFAULT cyc=%0d ra=%0d pub=%b rp3=%b obsv=%b rd_meta=%h meta=%h", cyc, ra, g_pc[0].u.u_pc.u_pce.u_path.u_return.pub_sync2[ra], g_pc[0].u.u_pc.u_pce.u_path.u_return.rp[3], g_pc[0].u.u_pc.u_pce.u_path.u_return.observed_valid[ra], g_pc[0].u.u_pc.u_pce.u_path.u_return.read_data[287:256], g_pc[0].u.u_pc.u_pce.u_path.u_return.meta);
  end
 end
 always @(posedge ck) if (g_pc[0].u.u_pc.u_pce.u_path.u_return.write_slot && dbg3<12) begin dbg3++; $display("WRITE cyc=%0d wa=%0d hd_meta=%h", cyc, g_pc[0].u.u_pc.u_pce.u_path.u_return.wa, g_pc[0].u.u_pc.u_pce.u_path.u_return.hd[287:256]); end
 integer dbg4=0, dbg5=0, dbg6=0;
 always @(posedge ck) begin
  if (i_ctl[174] && dbg4<3) begin dbg4++; $display("KGO_IN cyc=%0d", cyc); end
  if (i_ctl[182] && dbg4<3) $display("CTRLGO_IN cyc=%0d", cyc);
  if (f_pc[0][105] && dbg5<2) begin dbg5++; $display("CTRLGO_PC cyc=%0d", cyc); end
  if (f_pc[0][71] && dbg6<12) begin dbg6++; $display("BLKGO_PC cyc=%0d", cyc); end
 end
 integer dbg7=0;
 always @(posedge ck) if (po[0][28] && !po[0][29] && dbg7<4) begin dbg7++; $display("RD_PO cyc=%0d bank=%0d col=%0d", cyc, po[0][34:30], po[0][39:35]); end
 reg w_done=0; reg w_land=0, w_ring=0;
 always @(posedge ck) if (!w_done && put_t[0].size()==60) begin w_done=1; w_land=g.w_slg__fault; w_ring=|rfault; end
 reg rf_seen=0, lf_seen=0;
 always @(posedge ck) begin
  if (|rfault && !rf_seen) begin rf_seen=1; $display("FIRST_PCFAULT cyc=%0d rfault=%b ret_core=%b ret_hbm=%b cal=%b fgo=%b fovf=%b", cyc, rfault, g_pc[0].u.w_pc__return_fault_core, g_pc[0].u.w_pc__return_fault_hbm, g_pc[0].u.w_pc__cal_fault_hbm, g_pc[0].u.w_pc__front_fault_go_hbm, g_pc[0].u.w_pc__front_fault_overflow_hbm); end
  if (g.w_slg__fault && !lf_seen) begin lf_seen=1; $display("FIRST_LANDFAULT cyc=%0d pc0: put=%b act=%b ps=%h as=%h ae=%h/%h al=%h/%h armed=%b lcal_arm=%b", cyc, g.u_slg.g_pc[0].u_pc.put_q, g.u_slg.g_pc[0].u_pc.actual_q, g.u_slg.g_pc[0].u_pc.ps_q, g.u_slg.g_pc[0].u_pc.as_q, g.u_slg.g_pc[0].u_pc.ae_q, g.u_slg.g_pc[0].u_pc.active_epoch, g.u_slg.g_pc[0].u_pc.al_q, g.u_slg.g_pc[0].u_pc.active_layer, g.u_slg.g_pc[0].u_pc.armed, g.w_lcal__arm); end
 end
 // ---- boot + passes ----
 reg [63:0] landw [0:5], frontw [0:5], pcw0 [0:31], pcw1 [0:31], pcw2 [0:31], pcw3 [0:31];
 function automatic [63:0] pcword(input integer p, input integer a); case (p) 0: pcword=pcw0[a]; 1: pcword=pcw1[a]; 2: pcword=pcw2[a]; default: pcword=pcw3[a]; endcase endfunction
 task automatic tick; @(negedge ck); endtask
 task automatic cfg_pc(input integer p);
  for (integer a=0;a<32;a++) begin
   tick(); i_ctl[7:0]=8'(a); i_ctl[71:8]=pcword(p,a);
   i_ctl[183 + 2*p +: 2] = {1'b1, (a==31) ? 1'b1 : 1'b0};   // {we, last} -> [184+2p]=we, [183+2p]=last
  end
  tick(); i_ctl[183 + 2*p +: 2] = 2'b00;
 endtask
 integer fk_land=0, fk_ring=0, f_ring_end=0, ldw, fails=0, n_put=0, n_act=0, bad_delta=0, dmin=1000, dmax=-1000, f_land, f_front, f_ring, f_cal, f_phase, f_lcal, f_seg;
 string f;
 initial begin
  void'($value$plusargs("D=%d", D)); void'($value$plusargs("RCOV=%d", RCOV)); void'($value$plusargs("LAY=%d", LAY)); void'($value$plusargs("CSK=%d", CSK)); void'($value$plusargs("RL=%d", RL)); void'($value$plusargs("LDOV=%d", LDOV)); void'($value$plusargs("T=%d", T));
  void'($value$plusargs("STACK=%d", STACK)); void'($value$plusargs("GROUP=%d", GROUP)); void'($value$plusargs("GORD=%d", GORD));
  if (!$value$plusargs("DIR=%s", dir)) $fatal(1, "FAIL missing +DIR");
  $readmemh({dir, "/land.hex"}, landw); $readmemh({dir, "/front.hex"}, frontw);
  $readmemh({dir, "/pc0.hex"}, pcw0); $readmemh({dir, "/pc1.hex"}, pcw1); $readmemh({dir, "/pc2.hex"}, pcw2); $readmemh({dir, "/pc3.hex"}, pcw3);
  if (RCOV >= 0) landw[3] = (landw[3] & ~64'hf) | 64'(RCOV);
  if (LDOV >= 0) landw[3] = (landw[3] & ~64'h1f0) | (64'(LDOV) << 4);
  repeat(5) @(negedge ck); rst_n=1; repeat(40) tick();
  for (integer p=0;p<4;p++) cfg_pc(p);
  // front calendar (CDC, no seal) and landing calendar (direct) share the bcdcf addr/data
  for (integer a=0;a<6;a++) begin tick(); i_ctl[79:72]=8'(a); i_ctl[143:80]=frontw[a]; i_ctl[192:191] = {1'b1, (a==5) ? 1'b1 : 1'b0}; end
  tick(); i_ctl[192:191]=0;
  for (integer a=0;a<6;a++) begin tick(); i_ctl[79:72]=8'(a); i_ctl[143:80]=landw[a]; i_ctl[193]=1'b1; end
  tick(); i_ctl[193]=0;
  repeat(300) tick(); phy_on=1;
  // K pass: ctrl_go + kgo on one core cycle; V pass vgo 1141 cycles later (stage-1 roots of the image)
  tick(); i_ctl[157:144]=14'(T); i_ctl[173:158]=16'h0190; i_ctl[180:175]=6'(LAY);
  if (CSK > 0) begin i_ctl[182]=1'b1; tick(); i_ctl[182]=0; repeat(CSK-1) tick(); i_ctl[174]=1'b1; tick(); i_ctl[174]=0; end   // ctrl_go CSK edges BEFORE kgo
  else if (CSK < 0) begin i_ctl[174]=1'b1; tick(); i_ctl[174]=0; repeat(-CSK-1) tick(); i_ctl[182]=1'b1; tick(); i_ctl[182]=0; end
  else begin i_ctl[174]=1'b1; i_ctl[182]=1'b1; tick(); i_ctl[174]=0; i_ctl[182]=0; end
  repeat(1000) tick();
  fk_land=g.w_slg__fault; fk_ring=|rfault;
  repeat(139) tick();
  i_ctl[181]=1'b1; tick(); i_ctl[181]=0;
  repeat(900) tick();
  f_land=g.w_slg__fault; f_front=g.w_fcal__fault; f_lcal=g.w_lcal__fault; f_phase=g.w_phase__fault_core|g.w_phase__fault_hbm;
  f_seg=0;
  for (integer p=0;p<4;p++) begin
   if (put_t[p].size() != act_t[p].size()) begin fails++; $display("COUNT pc%0d puts=%0d actuals=%0d", p, put_t[p].size(), act_t[p].size()); end
   n_put += put_t[p].size(); n_act += act_t[p].size();
   for (integer i=0;i<put_t[p].size() && i<act_t[p].size();i++) begin
    automatic integer dl = act_t[p][i]-put_t[p][i];
    if (dl<dmin) dmin=dl; if (dl>dmax) dmax=dl; if (dl!=0) bad_delta++;
   end
  end
  $display("WINDOW first60puts: land_fault=%0d ring_fault=%0d", w_land, w_ring);
  $display("STATS D=%0d LD=%0d(word3=%h) T=%0d group=%0d stack=%0d reads=%0d/%0d/%0d/%0d puts=%0d actuals=%0d delta[min,max]=[%0d,%0d] bad_delta=%0d faults land_at_K_end=%0d land_end=%0d ring=%0d/%0d front=%0d lcal=%0d phase=%0d afo=%0d",
   D, (landw[3]>>4)&31, landw[3], T, GROUP, STACK, reads[0], reads[1], reads[2], reads[3], n_put, n_act, dmin, dmax, bad_delta, fk_land, f_land, fk_ring, (|rfault), f_front, f_lcal, f_phase, afo);
  if (n_put==0 || n_act==0) $display("FAIL no traffic");
  else if (fails || bad_delta || w_land || w_ring || f_front || f_lcal || f_phase) $display("FAIL LD_RETURN D=%0d LD=%0d put/data misaligned or faulted", D, (landw[3]>>4)&31);
  else $display("PASS LD_RETURN D=%0d LD=%0d: %0d puts met %0d actuals on the same edge, no fault", D, (landw[3]>>4)&31, n_put, n_act);
  $finish;
 end
 initial begin #40000000; $display("FAIL timeout"); $finish; end
endmodule
