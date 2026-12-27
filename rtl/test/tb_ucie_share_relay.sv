`timescale 1ns/1ps
// OT_UCIE_RELAY: the relayed share must equal the unrelayed share exactly one clock later (every output, fault included).
// Legal calendar traffic (one slot or none, valid = slot, PHY valid = a receive slot, zero padding), then illegal cycles so fault is compared too.
module tb_ucie_share_relay;
 reg clk=0; always #5 clk=~clk;
 reg rst_n=0; reg [1:0] tx_slot=0,tx_valid=0,rx_slot=0; reg phy_rx_valid=0; reg [18:0] sel=0;
 reg [596:0] p=0, phy=0; reg [564:0] r=0;
 wire ov0,ov1,f0,f1; wire [1:0] rv0,rv1; wire [1042:0] t0,t1; wire [1161:0] x0,x1;
 share_old #(.RXW(597)) a(.clk(clk),.rst_n(rst_n),.tx_slot(tx_slot),.tx_valid(tx_valid),
`ifdef OT_UCIE_TIMING
  .tx_sel_r(sel),
`endif
  .p_frame(p),.r_frame(r),.rx_slot(rx_slot),.phy_rx_valid(phy_rx_valid),.phy_rx(phy),.phy_tx_valid(ov0),.phy_tx(t0),.rx_valid(rv0),.rx_frames(x0),.fault(f0));
 share_new #(.RXW(597)) b(.clk(clk),.rst_n(rst_n),.tx_slot(tx_slot),.tx_valid(tx_valid),
`ifdef OT_UCIE_TIMING
  .tx_sel_r(sel),
`endif
  .p_frame(p),.r_frame(r),.rx_slot(rx_slot),.phy_rx_valid(phy_rx_valid),.phy_rx(phy),.phy_tx_valid(ov1),.phy_tx(t1),.rx_valid(rv1),.rx_frames(x1),.fault(f1));
 function [596:0] rnd; input dummy; integer i; begin for(i=0;i<597;i=i+32) rnd[i+:32]=$urandom; end endfunction
 reg eov; reg [1:0] erv; reg [1042:0] et; reg [1161:0] ex;
 integer n, errs=0, checked=0, faults_seen=0; integer k;
 initial begin
  repeat(4) @(negedge clk); rst_n=1;
  for(n=0;n<3000;n=n+1) begin
   @(negedge clk);                                   // new inputs half a cycle before the edge
   k=$urandom%3; tx_slot = k==0?2'b00:(k==1?2'b01:2'b10);
   k=$urandom%3; rx_slot = k==0?2'b00:(k==1?2'b01:2'b10);
   tx_valid=tx_slot; phy_rx_valid=|rx_slot; sel={19{tx_slot[1]}};
   p=rnd(0); r=rnd(0); phy=rnd(0); if(rx_slot[1]) phy[596:565]=0;
   if(n==2000) begin tx_slot=2'b11; tx_valid=2'b11; end   // illegal: both streams in one slot
   #1;
   // the NEW inputs are applied: the relayed block still shows the cycle before, the reference already shows this one
   if(n>2) begin
    checked=checked+1;
    if({ov1,rv1}!=={eov,erv} || t1!==et || x1!==ex) errs=errs+1;
   end
   eov=ov0; erv=rv0; et=t0; ex=x0;
   @(posedge clk); #1;
   if(f1) faults_seen=faults_seen+1;
  end
  if(f0!==1'b1 || f1!==1'b1) errs=errs+1;               // the injected illegal cycle must latch in both
  $display("checked %0d errors %0d fault_cycles %0d", checked, errs, faults_seen);
  if(errs==0 && checked>2900) $display("UCIE_RELAY_PASS"); else $display("UCIE_RELAY_FAIL");
  $finish;
 end
 // fault latency: the relayed fault rises exactly one edge after the reference fault
 integer t_f0=-1, t_f1=-1, cyc=0;
 always @(posedge clk) begin cyc<=cyc+1; #1; if(f0 && t_f0<0) t_f0=cyc; if(f1 && t_f1<0) t_f1=cyc; end
 final begin $display("fault_edge ref %0d relay %0d", t_f0, t_f1); if(t_f1!=t_f0+1) $display("UCIE_RELAY_FAULT_LATENCY_FAIL"); end
endmodule
