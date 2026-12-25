`timescale 1ns/1ps
// KV-RTL 12-08: a column of NPC real ingest stations, each feeding its real static port, driven by a source that holds
// four credits per PC (returned on the real reverse credit vector).  REF = the original column (HOP=0, HES=0, one read
// pointer), DUT = HOP / HES ranks and pointer copies.  Both columns get the same per-PC word sequence; the per-PC order
// and value of the words launched to the controller must equal what was sent, with no fault, and the credits must all
// come home.  Reports first-word latency and saturated words per 1000 cycles per PC position.
// -Ptb.MUT=2 (valid of the added ranks one rank early) must FAIL.
module col #(parameter integer NPC=4,HOP=0,HES=0,RSEL=1,MUT=0,MODE=0,TOTAL=200)(
 input wire ck,rst_n,output reg done,output integer errors,output integer cycles_used,
 output integer lat_first,output integer lat_last_pc);
 reg[290:0]src=0;
 wire[290:0]f[0:NPC];assign f[0]=src;
 wire[31:0]c[0:NPC],ak[0:NPC];assign c[NPC]=0;assign ak[NPC]=0;
 wire fl[0:NPC];assign fl[NPC]=0;
 wire[287:0]hes[0:NPC-1];wire hcr[0:NPC-1],hak[0:NPC-1],hf[0:NPC-1];
 wire[287:0]ces[0:NPC-1];reg[260:0]cer[0:NPC-1];reg cv[0:NPC-1],cwe[0:NPC-1];
 reg[255:0]sent[0:NPC*1024-1];integer ns[0:NPC-1],nr[0:NPC-1],cred[0:NPC-1],owe[0:NPC-1],pc,t=0,first_t=-1,k,start_t[0:NPC-1];
 genvar g;
 generate for(g=0;g<NPC;g=g+1)begin:g_pc
  qkd_host_ingest_station #(.MUT(MUT),.HOP_STAGES(HOP),.HES_STAGES(HES))st(.ck(ck),.rst_n(rst_n),.lpc(5'(g)),
   .fi(f[g]),.fo(f[g+1]),.host_es(hes[g]),.host_cr(hcr[g]),.host_ack(hak[g]),.host_fault(hf[g]),
   .ci(c[g+1]),.co(c[g]),.ai(ak[g+1]),.ao(ak[g]),.fault_i(fl[g+1]),.fault_o(fl[g]));
  wire[260:0]ler;wire lak;
  qkd_host_static_pc_emback #(.RSEL_COPIES(RSEL))sp(.ck(ck),.rst_n(rst_n),.land_es(288'd0),.land_er(ler),
   .host_es(hes[g]),.host_cr(hcr[g]),.host_ack(hak[g]),.land_ack(lak),.ctrl_es(ces[g]),.ctrl_er(cer[g]),
   .completion_v(cv[g]),.completion_we(cwe[g]),.fault(hf[g]));
  // controller: returns the scheduler credit and the write completion a few cycles after each launch
  reg[5:0]dl;
  always @(posedge ck or negedge rst_n)
   if(!rst_n)dl<=0;else dl<={dl[4:0],ces[g][0]};
  always @* begin cer[g]=0;cer[g][259]=dl[2];cv[g]=dl[4];cwe[g]=1'b1;end
  // checker: word i for this PC = the i-th word the source sent to it
  always @(posedge ck)if(rst_n&&ces[g][0])begin
   if(nr[g]>=ns[g]||ces[g][256:1]!==sent[g*1024+nr[g]])begin errors=errors+1;if(errors<5)$display("%m word %0d wrong t=%0d",nr[g],t);end
   if(first_t<0&&g==0)first_t=t;
   if(g==NPC-1&&nr[g]==0)lat_last_pc=t-start_t[g];
   if(g==0&&nr[g]==0)lat_first=t-start_t[g];
   nr[g]=nr[g]+1;
  end
 end endgenerate
 integer total,i,b;reg[255:0]d;
 initial begin
  errors=0;done=0;cycles_used=0;lat_first=-1;lat_last_pc=-1;
  for(i=0;i<NPC;i=i+1)begin ns[i]=0;nr[i]=0;cred[i]=4;start_t[i]=-1;end
  wait(rst_n);repeat(4)@(negedge ck);
  total=0;
  // MODE 0: PCs in turn (deterministic, same sequence in both columns).  MODE 1+p: saturate PC p only.
  pc=0;
  while(total<TOTAL)begin
   @(negedge ck);t=t+1;
   for(i=0;i<NPC;i=i+1)if(c[0][i])cred[i]=cred[i]+1;
   if(MODE!=0)pc=MODE-1;
   src=0;
   if(cred[pc]>0)begin
    for(b=0;b<8;b=b+1)d[b*32+:32]=32'(total*32'h9e3779b1)^32'(b*32'h01000193)^32'(pc);
    sent[pc*1024+ns[pc]]=d;if(ns[pc]==0)start_t[pc]=t;
    src={d,19'(total),5'd9,5'd7,5'(pc),1'b1};
    ns[pc]=ns[pc]+1;cred[pc]=cred[pc]-1;total=total+1;
    if(MODE==0)pc=(pc+1)%NPC;
   end
  end
  cycles_used=t;
  @(negedge ck);src=0;for(i=0;i<NPC;i=i+1)if(c[0][i])cred[i]=cred[i]+1;
  repeat(400)begin @(negedge ck);t=t+1;for(i=0;i<NPC;i=i+1)if(c[0][i])cred[i]=cred[i]+1;end
  for(i=0;i<NPC;i=i+1)begin
   if(nr[i]!=ns[i])begin errors=errors+1;$display("%m pc %0d launched %0d of %0d",i,nr[i],ns[i]);end
   if(cred[i]!=4)begin errors=errors+1;$display("%m pc %0d credits %0d",i,cred[i]);end
  end
  if(fl[0])begin errors=errors+1;$display("%m station fault chain set");end
  done=1;
 end
endmodule

module tb_qkd_host_pc_hop;
 parameter integer MUT=0,HOP=2,HES=1,RSEL=9,NPC=4,MODE=0,TOTAL=200;
 reg ck=0;always #5 ck=~ck;reg rst_n=0;
 wire dr,dd;integer er,ed,cr,cd,lr0,lrn,ld0,ldn;
 col #(.NPC(NPC),.MODE(MODE),.TOTAL(TOTAL))r(.ck(ck),.rst_n(rst_n),.done(dr),.errors(er),.cycles_used(cr),.lat_first(lr0),.lat_last_pc(lrn));
 col #(.NPC(NPC),.HOP(HOP),.HES(HES),.RSEL(RSEL),.MUT(MUT),.MODE(MODE),.TOTAL(TOTAL))d(.ck(ck),.rst_n(rst_n),.done(dd),.errors(ed),.cycles_used(cd),.lat_first(ld0),.lat_last_pc(ldn));
 initial begin repeat(8)@(negedge ck);rst_n=1;wait(dr&&dd);
  $display("HOP=%0d HES=%0d RSEL=%0d MUT=%0d MODE=%0d ref_errors=%0d dut_errors=%0d send_cycles ref=%0d dut=%0d first_word_latency pc0 ref=%0d dut=%0d pc%0d ref=%0d dut=%0d",
   HOP,HES,RSEL,MUT,MODE,er,ed,cr,cd,lr0,ld0,NPC-1,lrn,ldn);
  if(er==0&&ed==0)$display("TB_PASS");else $display("TB_FAIL");
  $finish;
 end
 initial begin #4000000;$display("TB_FAIL timeout");$finish;end
endmodule
