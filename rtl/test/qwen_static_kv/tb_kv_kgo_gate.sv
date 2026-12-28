`timescale 1ns/1ps
// KV-HUB-HGI 12-28: the hg ECTL kgo source (kvs_ctl layer programme, die-bound qkd_static_kv_layer_programme_nc32) can
// not raise kgo without a start pulse (st = calendar tok_start in the die netlist).  Phase A: programme fully configured
// and authorised, every other input toggling at random, start low, before and after a second reset: kgo must stay 0.
// Phase B (positive control): one start pulse -> kgo appears.  Red control (RED=1): one start inside a no-start phase is seen as early kgo.
module tb_kv_kgo_gate;
 reg ck=0; always #0.5 ck=~ck;
 reg rst_n=0, we=0, start=0; reg[8:0]ad=0; reg[63:0]da=0;
 reg[15:0]pe=16'h5a5a, ae=0; reg[63:0]pd=64'h0123456789abcdef; reg[17:0]at=0, ap=0; reg[1:0]ag=0;
 wire cg,kg,vg,ai,ar,ws,ls,ss,sd,q,cg_e,kg_e,vg_e,cf,ac,dn,ft; wire[5:0]cs,st,ly,ly_e; wire[15:0]ep,ep_e; wire[17:0]tk,ps; wire[13:0]ct,ct_e; wire[1:0]gn; wire[7:0]fc; wire[31:0]age,tc;
 qkd_static_kv_layer_programme_nc32 #(.MUT(0),.MU(1),.CTLSRAM(2),.RCOPIES(32)) u (.ck(ck),.rst_n(rst_n),.cfg_we(we),.cfg_addr(ad),.cfg_data(da),
  .start(start),.authority_valid(1'b1),.programme_authorized(1'b1),.programme_epoch(pe),.programme_digest(pd),.authority_epoch(ae),.authority_token(at),
  .authority_position(ap),.authority_generation(ag),.ctrl_go(cg),.kgo(kg),.vgo(vg),.attention_issue(ai),.attention_run(ar),.writer_start(ws),.link_start(ls),
  .stage_start(ss),.stage_done(sd),.expected_upstream_quiet(q),.completed_stage(cs),.stage(st),.layer(ly),.epoch(ep),.token(tk),.position(ps),.ctx_t(ct),.generation(gn),
  .ctrl_go_e(cg_e),.kgo_e(kg_e),.vgo_e(vg_e),.layer_e(ly_e),.epoch_e(ep_e),.ctx_t_e(ct_e),.configured(cf),.active(ac),.done(dn),.fault(ft),.fault_code(fc),.age(age),.token_cycles(tc));
 integer cyc=0, phase=0, early=0, after=0, first=-1, tstart=0; always @(posedge ck) cyc<=cyc+1;
 always @(negedge ck) if (kg!==1'b0 || kg_e!==1'b0) begin if (phase==1) early=early+1; else if (phase==2) begin after=after+1; if (first<0) first=cyc-tstart; end end
 reg[31:0]row[0:8]; integer s,w,lim,i; reg[31:0]e;
 task wr(input[8:0]a, input[63:0]d); begin @(negedge ck); we=1; ad=a; da=d; @(negedge ck); we=0; end endtask
 task boot; begin rst_n=0; we=0; start=0; repeat(20) @(negedge ck); rst_n=1; phase=1; repeat(200) @(negedge ck);
  for(s=0;s<36;s=s+1) begin e=32'd24+($urandom%48); lim=e-1;
   row[0]=3+$urandom%(lim-12); row[1]=3+$urandom%(lim-12); row[2]=3+$urandom%(lim-12); row[3]=3+$urandom%(lim-12); row[4]=row[3]+4+$urandom%4; row[5]=3+$urandom%(lim-12); row[6]=3+$urandom%(lim-12); row[7]=e-1; row[8]=e;
   for(w=0;w<9;w=w+1) wr(9*s+w,{32'd0,row[w]}); end
  wr(324,pd); wr(325,{48'd0,pe}); for(w=0;w<144;w=w+1) wr(326+w,64'd0); wr(470,64'h514b564c59523336); repeat(8) @(negedge ck); end endtask
 parameter integer RED=0; // control: one spontaneous start in a no-start phase (the authority changes stop for it)
 task quiet(input integer n); begin for(i=0;i<n;i=i+1) begin @(negedge ck); start = (RED!=0 && phase==1 && i==50); if(!(RED!=0 && phase==1 && i>=40 && i<60)) begin ae={14'($urandom),2'd0}; at=18'($urandom); ap=18'($urandom%8192); ag=2'($urandom); end end end endtask
 initial begin
  boot; $display("boot 0 configured %b fault %b code %02h", cf, ft, fc); if (cf!==1'b1 || ft!==1'b0) begin $display("KGO_GATE_FAIL boot"); $finish; end
  quiet(20000);
  boot; if (cf!==1'b1 || ft!==1'b0) begin $display("KGO_GATE_FAIL reboot cf %b ft %b fc %02h",cf,ft,fc); if (early==0) $finish; end
  quiet(20000);
  $display("kgo without start: %0d edges in 2 boots", early);
  @(negedge ck); ae={14'h1230,2'd0}; at=18'd1000; ap=18'd8000; ag=0; phase=2; tstart=cyc; start=1; @(negedge ck); start=0;
  quiet(4000);
  $display("after start: kgo edges %0d, first %0d cycles after the start pulse, fault %b", after, first, ft);
  $display("%0s", (early==0 && after>0 && !ft) ? "KGO_GATE_PASS" : "KGO_GATE_FAIL"); $finish; end
 initial begin #200000; $display("KGO_GATE_FAIL time limit"); $finish; end
endmodule
