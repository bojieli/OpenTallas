`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: unit bench of qkd_pv_el_etag: word and valid pair leave on the same edge, one edge after the
// response; pair = {valid & t[6], valid & ~t[6]} on all 4 head pieces of the lane.  KVPE_ETAG PASS|FAIL.  -Ptb.MUT=n
module tb;
 parameter integer MUT=0;
 localparam integer N=4;
 reg ck=0,rst_n=0;always #5 ck=~ck;
 reg[N-1:0] v=0;reg[11*N-1:0] a=0;reg[64*N-1:0] d=0;
 reg[N-1:0] v_q;reg[11*N-1:0] a_q;reg[64*N-1:0] d_q;
 wire[64*N-1:0] ed;wire[8*N-1:0] et;
 qkd_pv_el_etag #(.N(N),.MUT(MUT)) dut(.ck(ck),.rst_n(rst_n),.response_v(v),.response_addr(a),.response_data(d),.e_data(ed),.e_tag(et));
 integer i,k,err=0,nv=0;
 always @(posedge ck)begin v_q<=v;a_q<=a;d_q<=d;end
 initial begin
  repeat(4)@(negedge ck);rst_n=1;repeat(4)@(negedge ck);
  for(i=0;i<2000;i=i+1)begin
   v=$urandom;a=$urandom;d={$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom};
   @(negedge ck);
   if(i>0)for(k=0;k<N;k=k+1)begin
    if(ed[64*k+:64]!==d_q[64*k+:64])err=err+1;
    if(et[8*k+:8]!=={4{v_q[k]&&a_q[11*k+6],v_q[k]&&!a_q[11*k+6]}})err=err+1;
    if(v_q[k])nv=nv+1;
   end
  end
  $display("KVPE_ETAG mut=%0d valid=%0d errors=%0d %s",MUT,nv,err,(err==0&&nv>1000)?"PASS":"FAIL");
  $finish;
 end
endmodule
