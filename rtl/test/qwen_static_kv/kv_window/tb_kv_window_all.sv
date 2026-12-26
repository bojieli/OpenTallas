`timescale 1ns/1ps
`ifndef CC
`define CC 1        // 1 = controller on the 833 ps core clock, 0 = original 1024 ps HBM clock
`endif
// One PC of a stack (run 32 processes for the stack), 36 layers of one token, the real KV writer, one embedding read in the last layer's window.
// +T token row  +AT first writer word (edges after layer go)  +DAT extra edges per layer  +ERPC PC of the embedding read
// (-1 = none)  +EAT its edge  +JIT extra PHY latency
module tb_kv_window_all;
 localparam N=1;      // one PC per process (+PC=0..31): 32 processes with the same word stream = one stack
 integer T=0, AT=700, DAT=131, ERPC=3, EAT=3000, LPER=7168, LAYERS=36, JIT=0, PCN=0, SKEW=0, TAIL=17000, GAP=0, SEED=1, gp=0, WAT=-1, EB=7, EC=3, WG=4, lmin=999999; reg run=0;
 reg hck=0, ck=0;
 real HH=`CC ? 0.4167 : 0.512; always #(HH) hck=~hck;
 initial begin #0.137; forever #0.4167 ck=~ck; end
 reg hrst=0, rsi=0, crn=0, seal=0, go=0; reg [N-1:0] cwe_=0; reg [4:0] ca=0; reg [63:0] cd [0:N-1];
 reg [15:0] ep=100; reg [5:0] lay=0;
 reg wvld=0; reg [10:0] wtag=0; reg [511:0] wdat=0; reg [58:0] wid=0; reg [1:0] wix=0;
 wire [4*288-1:0] es; wire [19:0] epc; wire [3:0] ev; wire [1:0] est; wire [28:0] eaddr; wire [317:0] ectx;
 wire [60:0] eid; wire wfault; wire [7:0] wfc;
 qkd_kv_static_writer #(.RST_RELAY(0), .VMAP(1)) u_w (.ck(ck), .rst_n(rsi), .word_valid(wvld), .word_tag(wtag),
  .word_data(wdat), .word_identity(wid), .word_generation(2'd1), .compiled_word_slot(wvld), .compiled_word_index(wix),
  .compiled_identity(wid), .compiled_generation(2'd1), .es(es), .dest_pc(), .dest_stack(), .identity(), .generation(),
  .write_mask(), .native_kv(), .expected_valid(ev), .expected_pc(epc), .expected_stack(est), .expected_identity(),
  .expected_generation(), .expected_address(eaddr), .es_context(ectx), .es_expected_identity(eid), .fault(wfault),
  .fault_code(wfc));
 function automatic [71:0] ecc(input [63:0] d); reg [71:0] c; integer j; begin
  c=0; j=0;
  for (integer p=1;p<=71;p++) if ((p&(p-1))!=0) begin c[p-1]=d[j]; j++; end
  for (integer k=0;k<7;k++) for (integer p=1;p<=71;p++) if ((p&(1<<k))!=0) c[(1<<k)-1]^=c[p-1];
  c[71]=^c[70:0]; ecc=c; end endfunction
 function automatic [287:0] encode(input [255:0] d);
  for (integer j=0;j<4;j++) encode[j*72+:72]=ecc(d[j*64+:64]); endfunction
 integer en=0, g0=0, ecnt=0;
 always @(posedge hck) en++;
 always @(posedge ck) ecnt++;
 integer rd[0:N-1], wr[0:N-1], cv_n[0:N-1], exp_n[0:N-1], erd[0:N-1], ers[0:N-1], bad[0:N-1], ff[0:N-1];
 integer lastrd[0:N-1], firstw[0:N-1], lastw[0:N-1], es_t[0:N-1], lat[0:N-1];
 reg [N-1:0] flt; reg [N-1:0] erq=0;
 reg e2=0; integer BOF=619, EG=0, EB2=7, eq[$], sq2[$], lc=0, ls=0, sc, ly; // second read (scale) +EG edges after the code read; latency per read in issue order
 integer ret=0, retl=0, rbad=0, rlay=0, short=0;
 event chk_all;
 genvar p;
 generate for (p=0;p<N;p++) begin : g
  reg [288:0] pi=0; reg [288:0] due[0:63]; integer row[0:31]; reg [287:0] mem[integer]; reg [255:0] want[integer];
  reg [287:0] e; reg hit; integer q; integer la=0; integer wk[0:4]='{-1,-1,-1,-1,-1};
  wire [260:0] er; wire [297:0] pcfx; wire [327:0] po; wire fo,cv,cw,cf,ic,ih,dfc,dfh,calf,ncv;
  always @* begin
   e=288'd0; hit=0;
   for (q=0;q<4;q=q+1) if (ev[q] && epc[5*q+:5]==5'(PCN) && est==2'd0) begin e=es[288*q+:288]; hit=1; end
`ifndef KV_ENDPOINT
   if (erq[p]) e={1'b0,1'b0,5'(e2?EB2:EB),5'(EC),19'(e2?24428:24427),256'd0,1'b1};   // bank, column, row (as the endpoint)
`endif
  end
  // the word reaches the controller face one ck after the writer registers
  reg [287:0] e_q=0; reg hit_q=0; reg [317:0] ctx_q=0; reg [60:0] id_q=0; reg [28:0] ad_q=0;
  always @(posedge ck) begin
`ifndef KV_ENDPOINT
   e_q<=e;
`endif
   hit_q<=hit; ctx_q<=hit&&!erq[p]?ectx:318'd0; id_q<=eid; ad_q<=eaddr;
   if (erq[p]) begin es_t[p]=ecnt; eq.push_back(ecnt); sq2.push_back(e2); end
  end
`ifdef KV_ENDPOINT
  // both reads go through the PC's embedding endpoint: the calendar's issue, and its return slot MERGE + LAT edges later
  integer LAT=535, ETB=-1, bn=0, bbad=0, bh=-1; initial begin void'($value$plusargs("LAT=%d",LAT)); void'($value$plusargs("ETB=%d",ETB)); end   // +ETB: token bits {12:11, 1:0} = low bank bits of the scale and of the code word
  reg [17:0] etok=0; reg slot=0; integer sl[$], ek=0; reg [24:0] bq[$]; wire [287:0] es_m; wire bv,bs,bhf,bf,bo; wire [255:0] bd; wire [17:0] bt; wire [5:0] bw; wire [15:0] be;
  function automatic [255:0] eword(input [17:0] k, input s); reg [9:0] q; begin q = s ? 10'd384+{3'd0,k[17:11]} : k[9:0];
   eword={8{32'((s?24427+148:24427+k[17:10])*1024 + {q[9:7],q[1:0]}*32 + q[6:2])}}; end endfunction
  // home {stack 0, PC} = token[10:4] for the code half and the scale; the free bits run over banks and rows
  always @(posedge erq[p]) if (!e2) begin etok={7'((ek*13+PCN*5)%74),2'd0,5'(PCN),4'(ek*7+PCN)}; if (ETB>=0) begin etok[12:11]=2'(ETB>>2); etok[1:0]=2'(ETB); end ek++; end
  always @(negedge ck) begin slot=0; if (sl.size()>0 && ecnt==sl[0]) begin slot=1; void'(sl.pop_front()); end end
  always @(posedge ck) begin
   if (erq[p]) begin sl.push_back(ecnt+2+LAT); bq.push_back({6'(e2?0:PCN/2),e2,etok}); end
   if (bv) begin bn++; if (bq.size()==0) bbad++; else begin if ({bw,bs,bt}!==bq[0] || bhf!==(bs?1'b0:PCN[0]) || be!==16'h5a00+16'(bn) || bd!==eword(bq[0][17:0],bq[0][18])) begin bbad++; if (bbad<4) $display("BEAT %0d label %h want %h data %h want %h",bn,{bw,bs,bt},bq[0],bd[31:0],eword(bq[0][17:0],bq[0][18])); end void'(bq.pop_front()); end end
   if (bf && bh<0) begin bh=ecnt; $display("FIRST pc=%0d endpoint fault en=%0d er[0]=%b er[260:257]=%b slot=%b issue=%b", PCN, en, er[0], er[260:257], slot, erq[p]); end
  end
  integer in_=0; always @(posedge ck) if (erq[p]) in_<=in_+1;
  qkd_static_kv_pc_es_merge u_ep(.ck(ck),.rst_n(rsi),.pc(5'(PCN)),.cfg_stack(2'd0),.wes(hit?e:288'd0),.emb_boot_ready(1'b1),
   .emb_issue_v(erq[p]),.emb_token(etok),.emb_word_index(6'(e2?0:PCN/2)),.emb_half(e2?1'b0:PCN[0]),.emb_scale(e2),.emb_epoch(16'h5a01+16'(in_)),
   .emb_return_slot(slot),.es(es_m),.er(er),.beat_v(bv),.beat_data(bd),.beat_token(bt),.beat_word(bw),.beat_half(bhf),.beat_scale(bs),
   .beat_epoch(be),.corrected(),.emb_outstanding(bo),.fault(bf));
  always @* e_q=es_m;
`endif
  qkd_static_kv_pc_path_nc_sc #(.MU(1), .CORE_CLOCK(`CC)) u (.pcf_x(pcfx), .pll_hbm(hck), .pll_hbm_port(hck), .pll_hbm_ecc(hck),
   .pll_hbm_cdc(hck), .pll_hbm_obs(hck), .hrst(hrst), .ck(ck), .rsi(rsi), .pc(5'(PCN)), .es(e_q[0]?e_q:288'd0), .er(er),
   .po(po), .pi(pi), .ki(33'd0), .ko(), .fi(1'b0), .fo(fo), .cfg_stack(2'd0), .es_context(ctx_q),
   .es_expected_valid(hit_q), .es_expected_identity(id_q), .es_expected_address(ad_q), .es_expected_pc(5'(PCN)),
   .es_expected_stack(2'd0), .native_commit_valid(ncv), .native_commit_identity(), .native_commit_address(),
   .completion_v(cv), .completion_we(cw), .completion_fault(cf), .idle_core(ic), .idle_hbm(ih),
   .drain_fault_core(dfc), .drain_fault_hbm(dfh), .cal_hck(hck), .cal_rst_n(crn), .cal_cfg_we(cwe_[p]),
   .cal_cfg_addr(ca), .cal_cfg_data(cd[p]), .cal_seal(seal), .cal_go(go), .cal_epoch(ep), .cal_layer(lay),
   .cal_fault_hbm(calf), .cal_idle_hbm(), .front_hck(hck), .front_hbm_data(4'd0), .front_blk_go(1'b0),
   .return_hck(hck), .return_ck(ck), .return_hbm_data(4'd0), .expected_put(1'b0), .expected_sector(10'd0),
   .expected_epoch(16'd0), .expected_layer(6'd0));
  hbm_cmd_chk #(.PC(0)) u_chk(.ck(hck),.po(po));
  initial begin
   rd[p]=0; wr[p]=0; cv_n[p]=0; exp_n[p]=0; erd[p]=0; ers[p]=0; bad[p]=0; ff[p]=-1; lastrd[p]=0;
   firstw[p]=999999; lastw[p]=0; lat[p]=0; flt[p]=0;
   for (integer j=0;j<64;j++) due[j]=0;
   for (integer j=0;j<32;j++) row[j]=0;
  end
  always @(posedge hck) begin : m
   automatic integer a, key;
   if (wk[4]>=0) mem[wk[4]]=po[327:40];      // write data is on the pins 5 edges after its command (write observer)
   if (po[0] && po[3:1]==1) row[po[8:4]] = po[27:9];
   key = row[po[34:30]]*1024 + po[34:30]*32 + po[39:35];
   if (po[28] && po[29]) begin
    wr[p]++;
    if (en-g0<firstw[p]) firstw[p]=en-g0;
    if (en-g0>lastw[p]) lastw[p]=en-g0;
   end
   if (po[28] && !po[29]) begin
    a=en+(`CC ? 29 : 23)+JIT;   // HBM_RL at 833 ps = ceil(23*1024/833) (qkd_static_kv_return_calendar)
    if (a<=la) a=la+1; la=a; due[a%64]={encode({8{32'(key)}}),1'b1};
    if (row[po[34:30]]>=24427) erd[p]++;
    else begin rd[p]++; if (en-g0>lastrd[p]) lastrd[p]=en-g0; end
   end
  // every returned word: order, sector, epoch and all 256 data bits against the address the calendar must have read
  if (pcfx[0]) begin : retchk
   automatic integer q=ret/512, x=ret%512, o=x-256, sec=x<256 ? x : 512+((o&8)<<4)+((o>>4)<<3)+(o&7);
   automatic integer key=(64+sg[q]-1)*1024+(((sec>>7)<<2)|(sec&3))*32+((sec>>2)&31);
   if ({pcfx[11:9],pcfx[7:1]}!=10'(sec) || pcfx[281:26]!=={8{32'(key)}} || pcfx[297:282]!=16'(100+4*q)) rbad++;
   ret++;
  end
   for (integer j=4;j>0;j--) wk[j]=wk[j-1];
   wk[0]=(po[28]&&po[29])?key:-1;
   if (!flt[p] && (fo|calf|dfh|cf)) begin flt[p]=1; ff[p]=en;
    $display("FIRST pc=%0d en=%0d edge=%0d layer=%0d fo=%b cal=%b dfh=%b compl=%b | ctl=%b port=%b ecc=%b ecdc=%b cmd=%b early=%b tag=%b raw=%b obs=%b", PCN, en, en-g0, lay, fo, calf, dfh, cf,
     u.u_ctrl.u_sched.ctl_fault, u.u_ctrl.u_sched.port_fault, u.u_ctrl.u_sched.ecc_fault, u.u_ctrl.u_sched.f_ecdc, u.u_ctrl.u_sched.f_cmd, u.u_ctrl.u_sched.f_early, u.u_ctrl.u_sched.f_tag,
     u.u_ctrl.u_sched.raw_bad, u.u_ctrl.u_sched.native_observer_fault); end
  end
`define K u.u_ctrl.u_sched.u_ctl.core.on
`define KP u.u_ctrl.u_sched.u_ctl.core
  // refresh account: per bank count and longest gap (edges), the core's own fault 'a due refresh could not issue'
  integer rl[0:31], rc[0:31], rgap=0, rall=0, rmin=0, rmax=0, r0=-1, ropen=0, rfe=-1; initial for (integer j=0;j<32;j++) begin rl[j]=-1; rc[j]=0; end
  always @(posedge hck) begin
   if (po[0] && po[3:1]==6) begin
    if (rl[po[8:4]]>=0 && en-rl[po[8:4]]>rgap) rgap=en-rl[po[8:4]];
    rl[po[8:4]]=en; rc[po[8:4]]++; rall++; if (r0<0) r0=en;
   end
   if (`K.fault_r===1'b1 && rfe<0) rfe=en-g0;
  end
  task refsum; begin rmin=999999; for (integer j=0;j<32;j++) begin if (rc[j]<rmin) rmin=rc[j]; if (rc[j]>rmax) rmax=rc[j]; if (en-rl[j]>ropen) ropen=en-rl[j]; end
   $display("REFRESH pc=%0d edges=%0d refreshes=%0d due=%0d per_bank_min=%0d per_bank_max=%0d longest_gap=%0d open_gap_at_end=%0d overdue_fault_edge=%0d", PCN, en-r0, rall, (en-r0)/(`CC?144:118)+1, rmin, rmax, rgap, ropen, rfe); end endtask
  reg dbg=0; integer nd=0, DL=1, DB=0; initial begin void'($value$plusargs("DL=%d",DL)); void'($value$plusargs("DB=%d",DB)); end initial if ($test$plusargs("DBG")) dbg=1;
  always @(posedge hck) if (dbg && lay>=DL && en>g0-DB && nd<400) begin
   if (po[0]) begin nd++; $display("ROW edge=%0d op=%0d bank=%0d row=%0d", en-g0, po[3:1], po[8:4], po[27:9]); end
   if (`KP.reserved_rd && !`K.legal_rd) begin nd<=nd+40; $display("ILLEGAL edge=%0d j=%0d n=%0d rd_oh=%08x open=%08x stale=%08x rcd_z=%08x blk=%08x ccdl=%b running=%b streaming=%b rd_ok_base=%b wtr=%0d wbrdy=%b wqn=%0d s_go=%b s_pblk=%08x rowk=%0d ref_c=%0d rr=%0d ctxa=%b",
     en-g0, `K.j, `K.n, `K.rd_oh, `K.open, `K.stale, `K.rcd_z, `K.blk, `K.ccdl_z, `K.running, `K.streaming, `K.rd_ok_base, `K.wtr_c, `K.wr_bank_rdy, `K.wq_n, `K.s_go, 32'd0, `K.row, `K.ref_c, `K.refresh_rr, `K.context_active); end
  end
  always @(negedge hck) begin pi=due[(en+1)%64]; due[(en+1)%64]=0; end
  always @(posedge ck) begin
   if (cv) cv_n[p]++;
   if (er[0]) begin ers[p]++; if (eq.size()>0) begin ly=ecnt-eq.pop_front(); sc=sq2.pop_front(); if (ly>lat[p]) lat[p]=ly; if (ly<lmin) lmin=ly; if (sc!=0) begin if (ly>ls) ls=ly; end else if (ly>lc) lc=ly; end end
   if (hit && !erq[p]) begin exp_n[p]++; want[{eaddr[28:10],eaddr[9:0]}]=e[256:1]; end
  end
  always @(chk_all) foreach (want[k]) if (!mem.exists(k) || mem[k]!==encode(want[k])) bad[p]++;
 end endgenerate
 task word(input integer ix, input integer l);
  @(negedge ck); wvld=1; wix=2'(ix); wtag={3'b010,5'd0,wix[1],1'b0,wix[0]}; wid=0; wid[18:6]=13'(T); wid[42:37]=6'(sg[l]);
  wdat={16{32'(T*65536+l*256+ix*16)}}; for (integer j=0;j<16;j++) wdat[32*j+:4]=4'(j);
  @(negedge ck); wvld=0;
 endtask
 reg [63:0] img [0:1023]; string ip, touched, sq; integer fd, ns, b0; integer st[0:1023], su[0:1023], sg[0:1023];
 // writer words of every layer at +WAT edges after its launch (-1 = none); embedding read at +EAT edges after every token begin (stage 1 launch - 619)
 integer wl, el;
 initial begin wait(run); if (WAT>=0) for (wl=0;wl<ns;wl++) begin while (en<b0+st[wl]+WAT) @(negedge hck);
  for (integer x=0;x<4;x++) begin word(x,wl); repeat(WG) @(negedge ck); end end end
 initial begin wait(run); if (ERPC==PCN) for (el=0;el<ns;el++) if (sg[el]==1) begin while (en<b0+st[el]-BOF+EAT) @(negedge hck);
  @(negedge ck); erq[0]=1; @(negedge ck); erq=0; if (EG>0) begin repeat(EG-1) @(negedge ck); e2=1; erq[0]=1; @(negedge ck); erq=0; e2=0; end end end
 integer EPU=0; initial void'($value$plusargs("EPU=%d",EPU));   // +EPU=1: every layer runs for user 1, the writer writes for user 0: the core must fault
 integer tr=0,tw=0,tc=0,te=0,ter=0,ters=0,tb=0,tf=0,mr=0,mw0=999999,mw1=0,ml=0,f0=-1;
 initial begin
  void'($value$plusargs("T=%d",T)); void'($value$plusargs("AT=%d",AT)); void'($value$plusargs("DAT=%d",DAT));
  void'($value$plusargs("ERPC=%d",ERPC)); void'($value$plusargs("EAT=%d",EAT));
  void'($value$plusargs("LAYERS=%d",LAYERS)); void'($value$plusargs("JIT=%d",JIT));
  void'($value$plusargs("PC=%d",PCN)); void'($value$plusargs("SKEW=%d",SKEW)); void'($value$plusargs("TAIL=%d",TAIL)); void'($value$plusargs("GAP=%d",GAP)); void'($value$plusargs("WAT=%d",WAT)); void'($value$plusargs("EB=%d",EB)); void'($value$plusargs("EC=%d",EC)); void'($value$plusargs("BOF=%d",BOF)); void'($value$plusargs("EG=%d",EG)); void'($value$plusargs("EB2=%d",EB2)); void'($value$plusargs("WG=%d",WG)); void'($value$plusargs("SEED=%d",SEED)); void'($value$plusargs("LPER=%d",LPER));
  if (!$value$plusargs("IMAGE=%s",ip)) $fatal(1,"no IMAGE");
  $readmemh(ip,img);
  for (integer j=0;j<N;j++) cd[j]=0;
  repeat(8) @(negedge hck); hrst=1; rsi=1; crn=1; repeat(150) @(negedge hck);
  for (integer i=0;i<32;i++) begin
   cwe_='1; ca=5'(i); for (integer j=0;j<N;j++) cd[j]=img[32*PCN+i];
   @(negedge hck);
  end
  cwe_=0; repeat(3) @(negedge hck); seal=1; @(negedge hck); seal=0; repeat(500+SKEW) @(negedge hck);
  // frame form: launches of the interleaved users at their compiled times (+SEQ: "edge user stage" per line), no pauses
  if (!$value$plusargs("SEQ=%s",sq)) $fatal(1,"no SEQ");
  fd=$fopen(sq,"r"); ns=0; while ($fscanf(fd,"%d %d %d\n",st[ns],su[ns],sg[ns])==3) ns++;
  if (LAYERS<ns) ns=LAYERS;
  b0=en; run=1;
  for (integer l=0;l<ns;l++) begin
   while (en<b0+st[l]) @(negedge hck);
   lay=6'(sg[l]-1); ep=16'(100+4*l+EPU); go=1; g0=en; @(negedge hck); go=0;
  end
  while (en<g0+LPER) @(negedge hck);
  repeat(TAIL) @(negedge hck);
  -> chk_all; #1; touched="";
  for (integer j=0;j<N;j++) begin
   tr+=rd[j]; tw+=wr[j]; tc+=cv_n[j]; te+=exp_n[j]; ter+=erd[j]; ters+=ers[j]; tb+=bad[j]; tf+=flt[j];
   if (lastrd[j]>mr) mr=lastrd[j];
   if (firstw[j]<mw0) mw0=firstw[j];
   if (lastw[j]>mw1) mw1=lastw[j];
   if (lat[j]>ml) ml=lat[j];
   if (flt[j] && (f0<0 || ff[j]<f0)) f0=ff[j];
   if (exp_n[j]>0) touched={touched,"yes"};
  end
  g[0].refsum; g[0].u_chk.report;
`ifdef KV_ENDPOINT
  $display("ENDPOINT pc=%0d beats=%0d wrong=%0d still_open=%0d", PCN, g[0].bn, g[0].bbad, g[0].bo);
  if (g[0].bbad!=0 || g[0].bo || g[0].bn!=ter) $display("FIRST pc=%0d endpoint beats %0d of %0d wrong %0d", PCN, g[0].bn, ter, g[0].bbad);
`endif
  $display("RES launches=%0d T=%0d pc=%0d kv_reads=%0d returned=%0d wrong_data=%0d short_layers=%0d offered=%0d writes=%0d completions=%0d wrong_or_missing=%0d emb_reads=%0d emb_returns=%0d emb_lat=%0d emb_lat_min=%0d lat_code=%0d lat_scale=%0d writer_fault=%0b/%02x pcs_with_fault=%0d first=%0d mask=%08x last_kv_read=%0d write_first=%0d write_last=%0d written=%s",
   ns,T,PCN,tr,ret,rbad,short,te,tw,tc,tb,ter,ters,ml,lmin,lc,ls,wfault,wfc,tf,f0,flt,mr,mw0,mw1,touched);
  $finish;
 end
endmodule
