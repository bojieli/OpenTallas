`timescale 1ns/1ps
// Cycle comparison of the calendar unit before (dcal_old) and after (dcal_new) the registered reset copy of its profile reader.
// Before every release the eight profile words are overwritten with random values in both units, so a late reader shows up.
// XD delays the reset copy of dcal_new by XD further edges: the planted fault.  Run by test_dcal_reset_copy.py.
module tb; parameter integer XD=0; parameter integer SEED=1;
reg ck=0, rst_n=0, reload=0, ego=0, halt=0, tw=0, rw=0; reg [5:0] a=0; reg [31:0] d=0; always #1 ck=~ck;
wire [52:0] o,n;
`define P(x) .cfg_tx_we(x[0]),.cfg_rx_we(x[1]),.cfg_addr(x[7:2]),.cfg_data(x[39:8]),.cal_start(x[40]),.cal_seg(x[41]),.cal_ready(x[42]),.running(x[43]),.layer(x[49:44]),.adm_done(x[50]),.tok_start(x[51]),.fault(x[52])
dcal_old #(.VIAMAP(`MAP)) u_o(.ck(ck),.rst_n(rst_n),.reload(reload),.epoch_go(ego),.halt(halt),.bcfg_tx_we(tw),.bcfg_rx_we(rw),.bcfg_addr(a),.bcfg_data(d),`P(o));
dcal_new #(.XD(XD),.VIAMAP(`MAP)) u_n(.ck(ck),.rst_n(rst_n),.reload(reload),.epoch_go(ego),.halt(halt),.bcfg_tx_we(tw),.bcfg_rx_we(rw),.bcfg_addr(a),.bcfg_data(d),`P(n));
integer s=SEED, bad=0, cyc=0, starts=0, toks=0, faults=0, wr=0, rsts=0, first=-1, xs=0;
always @(posedge ck) begin #0.5; cyc=cyc+1; if (o[52:0]!==n[52:0]) begin bad=bad+1; if(first<0) first=cyc; end if (^o[52:0]===1'bx) xs=xs+1;
 if(o[40]===1)starts=starts+1; if(o[51]===1)toks=toks+1; if(o[52]===1)faults=faults+1; if(o[0]===1||o[1]===1)wr=wr+1; end
task tick(input integer k); repeat(k) @(negedge ck); endtask
reg [31:0] g; integer q;
`define G(f) g=$random(s); u_o.f=g; u_n.f=g;
task garble; begin @(negedge ck); @(negedge ck); `G(profile_period) `G(profile_tx_seg1) `G(profile_rx_seg1) `G(profile_tx_seg2) `G(profile_rx_seg2) `G(profile_adm_ofs) `G(profile_adm_len) `G(profile_first_ofs) end endtask
task boot(input integer good); integer i; begin for(i=0;i<66;i=i+1) begin tw=(i%2==0); rw=!tw; a=i<64?i/2:32; d=i<64?$random(s):(i==64?u_o.profile_tx_seg2:u_o.profile_rx_seg2)^(good?0:1); @(negedge ck); end tw=0;rw=0; end endtask
integer r;
// edges between the last SEG2 load and the first edge the sequencer runs (rel1), smallest over all resets
integer co=0,cn=0,mo=999,mn=999,lo=0,ln=0; reg po=0,pn=0;
always @(posedge ck) begin #0.6;
 if(u_o.profile_tag_valid && u_o.profile_tag==40 && u_o.profile_phase<4) lo=cyc+1; if(u_n.profile_tag_valid && u_n.profile_tag==40 && u_n.profile_phase<4) ln=cyc+1;
 if(u_o.rel1[0]&&!po && cyc>3 && cyc+1-lo<mo) mo=cyc+1-lo; if(u_n.rel1[0]&&!pn && cyc>3 && cyc+1-ln<mn) mn=cyc+1-ln; po=u_o.rel1[0]; pn=u_n.rel1[0]; end
initial begin tick(5);
 for(r=0;r<28;r=r+1) begin
  rst_n=0; rsts=rsts+1; fork garble; join tick(4+($unsigned($random(s))%((r%3==0)?3:40))); rst_n=1;
  if(r%4==1) begin tick(1+$unsigned($random(s))%12); rst_n=0; tick(1+$unsigned($random(s))%4); rst_n=1; end       // reset again while the reader runs
  tick((r%5==2)?$unsigned($random(s))%20:(r%5==4)?$unsigned($random(s))%4:80+$unsigned($random(s))%30);
  if(r%7!=3 && r%5!=4) boot(r%6!=4);
  if(r%8==5) begin reload=1; tick(1); reload=0; tick(90); end
  tick((r%5==4)?1:1+$unsigned($random(s))%40); ego=1; tick((r%4)?1800:6000);
  if(r%6==1) begin halt=1; tick(3); halt=0; tick(200); end
  ego=0; tick(5); if(r%3==1) begin ego=1; tick(1800); ego=0; tick(3); end
 end
 $display("XD %0d SEED %0d cycles %0d resets %0d different %0d first %0d | old: starts %0d token starts %0d writes %0d fault cycles %0d unknown cycles %0d | profile loaded this many edges before the core runs: old %0d new %0d",XD,SEED,cyc,rsts,bad,first,starts,toks,wr,faults,xs,mo,mn); $finish; end
endmodule
