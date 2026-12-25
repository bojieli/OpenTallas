`timescale 1ns/1ps
// hd_host_w boot test: the same host (two link endpoints), three DUTs: counted gates, RTL as built (defaults), RTL with valid values.
module host_dut #(parameter integer KIND=0, // 0 gates babf48a7ce, 1 RTL defaults, 2 RTL valid
 parameter integer BH=2502)(input wire ck,input wire go);
 localparam [47:0]F=48'hffffffffffff;
 reg rst=0,pst=0;reg[1:0]pv=0;reg[552:0]pd0=0,pd1=0;wire[511:0]ptx0,ptx1;wire[1:0]prv;wire[552:0]prd0,prd1;wire[3:0]pf0,pf1;
 wire[511:0]co0,co1;wire[557:0]sr;wire[553:0]st;reg[557:0]srq=0;reg[553:0]stq=0;always@(posedge ck)begin srq<=sr;stq<=st;end
 ot_s81hd_mesh_lane p0(.ck(ck),.rst_n(rst),.chb(1'b1),.rx({2'b10,co0}),.tx(ptx0),.tx_v(pv[0]),.tx_d(pd0),.rx_v(prv[0]),.rx_d(prd0),.flt(pf0));
 ot_s81hd_mesh_lane p1(.ck(ck),.rst_n(rst),.chb(1'b1),.rx({2'b10,co1}),.tx(ptx1),.tx_v(pv[1]),.tx_d(pd1),.rx_v(prv[1]),.rx_d(prd1),.flt(pf1));
 ot_s81hd_host_e_core he(.ck(ck),.rst_n(rst),.coll_i1({2'b10,ptx1}),.coll_o1(co1),.l1_rx_o(sr),.l1_tx_i(stq));
 wire[275:0]hrx;wire ctxv;wire[7:0]hf_;wire[47:0]be;wire l0v;wire[2:0]rdy;
 reg[5:0]KH=6'b111110;initial void'($value$plusargs("KH=%b",KH));
 event e_gl,e_rtl;reg[47:0]sv;
 generate if(KIND==0)begin:g_gl
  ot_s81hd_host_w_ep_gl dut(`include "hostw_pins.svh"
   .arst_n(rst),.start_i(1'b0),.strap_rst_ph(1'b0),.strap_ca_efall(1'b1),.strap_ca_pad(1'b0),.strap_ca_k_coll_i0(KH),.cland_tstart_in(pst),
   .cland_fstart_in_coll_i0(pst),.cland_dn_ready_coll_i0(1'b1),.cland_dn_fault_coll_i0(1'b0),.cland_dn_ready_l1_rx_i(1'b1),.cland_dn_fault_l1_rx_i(1'b0),
   .coll_i0({1'b1,2'b10,ptx0}),.coll_o0({unused_e0,co0}),.h_tx_i({1'b1,277'd0}),.h_rx_o({unused_e1,hrx}),.l1_rx_i({1'b1,srq}),.l1_tx_o({unused_e2,st}),
   .cland_up_ready_h_rx_o(rdy[0]),.cland_up_fault_h_rx_o(rdy[1]));
  wire unused_e0,unused_e1,unused_e2;
  `include "hostw_probe.svh"
 end else begin:g_rtl
  localparam V=KIND==2;
  ot_s81hd_host_w_core #(.LOCAL_STAGE(V?1:255),.LOCAL_RANK(V?0:4),.PHASE_BOUND(V?1:0),.CLOCK_RESET_ID(V?64'h5381C7C0DE1021:64'd0),
   .BOOT_HEADER_EDGE(V?48'(BH):F),.BOOT_COMMIT_EDGE(V?48'(BH+10):F))
   dut(.ck(ck),.rst_n(rst),.start_i(1'b0),.coll_i0({2'b10,ptx0}),.coll_o0(co0),.h_tx_i(277'd0),.h_rx_o(hrx),.l1_rx_i(srq),.l1_tx_o(st));
  assign ctxv=dut.ctxv,hf_=dut.hbc_fault,be=dut.u_hbc.boot_edge,l0v=dut.from_prev[0];
  always@(e_rtl)begin
   dut.u_hbc.g_hbc.u_loader.g_hbc.g_clock[0].u_boot.q=sv[11:0];dut.u_hbc.g_hbc.u_loader.g_hbc.g_clock[1].u_boot.q=sv[23:12];
   dut.u_hbc.g_hbc.u_loader.g_hbc.g_clock[2].u_boot.q=sv[35:24];dut.u_hbc.g_hbc.u_loader.g_hbc.g_clock[3].u_boot.q=sv[47:36];end
 end endgenerate
 // hd_ctl's own receiver for the host276 bus
 wire cv,cf;wire[552:0]cd;ot_s81hd_host276_rx port(.ck(ck),.rn(rst),.lane(hrx),.v(cv),.frame(cd),.fault(cf));
 integer cyc=0,ncsr=0,nstat=0,nfwd=0,nctx=0,L=0;reg cq=0;string nm;integer A;string vec;reg[511:0]rec[0:2],r[0:2];integer id,z,k;
 always@(posedge ck)begin cyc<=cyc+1;cq<=ctxv===1'b1;
  if(l0v===1'b1&&rst&&nm!="")$display("%s  record or frame at the boot loader, boot edge %h",nm,be);
  if(ctxv===1'b1&&!cq)begin nctx++;$display("%s  CONTEXT VALID",nm);end
  if(cv&&rst)begin if(cd[3:0]==6)begin ncsr++;$display("%s  setting %0d = %0d at hd_ctl port",nm,cd[23:16],cd[87:24]);end
   else if(cd[3:0]==7)nfwd++;else begin nstat++;$display("%s  type %0d frame at hd_ctl port, loader fault %b",nm,cd[3:0],hf_);end end end
 task tick;@(negedge ck);endtask task hold(input integer n);repeat(n)tick;endtask
 function automatic[552:0]hfr(input[511:0]x);hfr={1'b1,24'd0,x,12'd0,4'd7};endfunction
 task csr(input[7:0]a,input[63:0]d);begin pd1=0;pd1[552]=1;pd1[3:0]=6;pd1[23:16]=a;pd1[87:24]=d;pv[1]=1;tick;pv[1]=0;hold(10);end endtask
 // id 0: rank 0 stage 1 record at boot edge BH.  id 1: the values as built (stage 255, rank 4 -> 2 bits 0, ID 0), at boot edge ffffffffffff
 task run(input integer which);begin
  ncsr=0;nstat=0;nfwd=0;nctx=0;rst=0;pst=0;hold(300);rst=1;hold(100);pst=1;hold(600);
  for(k=0;k<3;k++)r[k]=rec[k];
  if(which==0)begin r[0][289:242]=48'(BH+4);r[2][289:242]=48'(BH+10);while(be<48'(BH-A))tick;end
  else begin for(k=0;k<3;k+=2)begin r[k][47:40]=8'd255;r[k][49:48]=2'd0;r[k][177:114]=64'd0;end r[0][289:242]=48'd3;r[2][289:242]=F;end
  if(which==1)if(KIND==0)setgl(F-48'(A));else setrtl(F-48'(A));
  for(z=0;z<20;z++)begin pv[0]=(z==0||z==4||z==10);pd0=hfr(r[z==0?0:z==4?1:2]);tick;end pv[0]=0;
  hold(200);csr(0,4);csr(8,1);csr(7,0);hold(400);
  $display("%s  RESULT record %s: context valid %0d, settings at hd_ctl port %0d of 3, loader fault %b, landing ready %b fault %b, link faults %h %h",nm,which==0?"rank 0 stage 1":"built-in defaults",nctx,ncsr,hf_,KIND==0?rdy[0]:1'b1,KIND==0?rdy[1]:1'b0,pf0,pf1);
 end endtask
 task setgl(input[47:0]x);begin sv=x;->e_gl;#0.01;end endtask task setrtl(input[47:0]x);begin sv=x;->e_rtl;#0.01;end endtask
 reg done=0;
 initial begin nm=KIND==0?"GATES babf48a7ce":KIND==1?"RTL defaults    ":"RTL valid       ";void'($value$plusargs("VEC=%s",vec));$readmemh({vec,"/m0.memh"},rec);
  A=KIND==0?40:30;if(KIND==0)void'($value$plusargs("AG=%d",A));else void'($value$plusargs("AR=%d",A));
  run(0);run(1);done=1;end
endmodule
module tb;reg ck=0;always #0.4165 ck=~ck;
 host_dut #(0)g(ck,1'b1);host_dut #(1)d(ck,1'b1);host_dut #(2)v(ck,1'b1);
 initial begin wait(g.done&&d.done&&v.done);$finish;end initial begin #100000 $display("TIMEOUT");$finish;end
endmodule
