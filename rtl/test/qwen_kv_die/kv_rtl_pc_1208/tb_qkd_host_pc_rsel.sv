`timescale 1ns/1ps
// KV-RTL 12-08: lock-step of qkd_host_static_pc_emback RSEL_COPIES=1 (original) against RSEL_COPIES=N on the same
// credit-legal random traffic: every output equal on every edge.  -Ptb.MUT=2 (one stale pointer copy) must FAIL.
module tb_qkd_host_pc_rsel;
 parameter integer MUT=0, N=9, CYCLES=40000;
 reg ck=0;always #5 ck=~ck;
 reg rst_n=0;
 reg[287:0]land_es=0,host_es=0;reg[260:0]ctrl_er=0;reg completion_v=0,completion_we=0;
 wire[260:0]er_a,er_b;wire[287:0]es_a,es_b;wire hcr_a,hcr_b,hak_a,hak_b,lak_a,lak_b,f_a,f_b;
 qkd_host_static_pc_emback #(.MUT(0),.RSEL_COPIES(1))a(.ck(ck),.rst_n(rst_n),.land_es(land_es),.land_er(er_a),
  .host_es(host_es),.host_cr(hcr_a),.host_ack(hak_a),.land_ack(lak_a),.ctrl_es(es_a),.ctrl_er(ctrl_er),
  .completion_v(completion_v),.completion_we(completion_we),.fault(f_a));
 qkd_host_static_pc_emback #(.MUT(MUT),.RSEL_COPIES(N))b(.ck(ck),.rst_n(rst_n),.land_es(land_es),.land_er(er_b),
  .host_es(host_es),.host_cr(hcr_b),.host_ack(hak_b),.land_ack(lak_b),.ctrl_es(es_b),.ctrl_er(ctrl_er),
  .completion_v(completion_v),.completion_we(completion_we),.fault(f_b));
 integer lc=4,hc=4,pend=0,cyc,launched=0,nh=0,nl=0,errors=0,i;
 reg wq[$];
 function [287:0] rnd288(input dummy);
  integer k;begin for(k=0;k<9;k=k+1)rnd288[k*32+:32]=$urandom;end
 endfunction
 initial begin
  repeat(4)@(negedge ck);rst_n=1;repeat(2)@(negedge ck);
  for(cyc=0;cyc<CYCLES;cyc=cyc+1)begin
   @(negedge ck);
   if(es_a!==es_b||er_a!==er_b||hcr_a!==hcr_b||hak_a!==hak_b||lak_a!==lak_b||f_a!==f_b)begin
    errors=errors+1;if(errors<4)$display("MISMATCH cycle %0d es %b/%b",cyc,es_a[0],es_b[0]);
   end
   // returns observed on the reference
   if(hcr_a)hc=hc+1;
   if(er_a[259])lc=lc+1;
   if(es_a[0])begin launched=launched+1;wq.push_back(es_a[286]);end
   land_es=rnd288(0);land_es[0]=0;
   if(lc>0&&($urandom%100)<60)begin land_es[0]=1;lc=lc-1;nl=nl+1;end
   host_es=rnd288(0);host_es[0]=0;
   if(hc>0&&($urandom%100)<60)begin host_es[0]=1;host_es[287:286]=2'b11;hc=hc-1;nh=nh+1;end
   ctrl_er=rnd288(0);ctrl_er[0]=($urandom%100)<30;ctrl_er[260]=0;ctrl_er[259]=0;
   // scheduler credit: one per launched word, a few cycles later
   if(pend<launched&&($urandom%100)<50)begin ctrl_er[259]=1;pend=pend+1;end
   completion_v=0;completion_we=$urandom;
   if(wq.size()>0&&($urandom%100)<45)begin completion_v=1;completion_we=wq.pop_front();end
  end
  if(f_a)begin errors=errors+1;$display("reference fault: stimulus illegal");end
  if(launched<CYCLES/20)begin errors=errors+1;$display("too little traffic");end
  $display("RSEL N=%0d MUT=%0d cycles=%0d launched=%0d host=%0d land=%0d errors=%0d",N,MUT,CYCLES,launched,nh,nl,errors);
  if(errors==0)$display("TB_PASS");else $display("TB_FAIL");
  $finish;
 end
endmodule
