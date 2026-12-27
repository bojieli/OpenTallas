`timescale 1ns/1ps
// OT_UCIE_RELAY: the relayed share (TXS sender stages, RXS receiver stages; receive slot given RXS clocks after its frame, the face's
// rx_expect) must equal the unrelayed share: phy_tx / phy_tx_valid exactly TXS clocks later, rx_frames / rx_valid exactly RXS clocks
// later, fault (here from a sender-side illegal cycle) TXS clocks later.  A skipped or miscounted stage is an error.
// Legal calendar traffic (one slot or none, valid = slot, PHY valid = a receive slot, zero padding), then illegal cycles so fault is compared too.
module tb_ucie_share_relay #(parameter integer TXS=2, parameter integer RXS=1, parameter integer ETXS=TXS, parameter integer ERXS=RXS);
 // TXS/RXS build the share, ETXS/ERXS are what the check expects (they differ only in the red controls)
 reg clk=0; always #5 clk=~clk;
 reg rst_n=0; reg [1:0] tx_slot=0,tx_valid=0,rx_slot=0; reg phy_rx_valid=0; reg [18:0] sel=0; reg [1:0] rx_slot_d=0, rx_q[0:7];
 reg [596:0] p=0, phy=0; reg [564:0] r=0;
 wire ov0,ov1,f0,f1; wire [1:0] rv0,rv1; wire [1042:0] t0,t1; wire [1161:0] x0,x1;
 share_old #(.RXW(597)) a(.clk(clk),.rst_n(rst_n),.tx_slot(tx_slot),.tx_valid(tx_valid),
`ifdef OT_UCIE_TIMING
  .tx_sel_r(sel),
`endif
  .p_frame(p),.r_frame(r),.rx_slot(rx_slot),.phy_rx_valid(phy_rx_valid),.phy_rx(phy),.phy_tx_valid(ov0),.phy_tx(t0),.rx_valid(rv0),.rx_frames(x0),.fault(f0));
 share_new #(.RXW(597),.RELAY_TX(TXS),.RELAY_RX(RXS)) b(.clk(clk),.rst_n(rst_n),.tx_slot(tx_slot),.tx_valid(tx_valid),
`ifdef OT_UCIE_TIMING
  .tx_sel_r(sel),
`endif
  .p_frame(p),.r_frame(r),.rx_slot(rx_slot_d),.phy_rx_valid(phy_rx_valid),.phy_rx(phy),.phy_tx_valid(ov1),.phy_tx(t1),.rx_valid(rv1),.rx_frames(x1),.fault(f1));
 function [596:0] rnd; input dummy; integer i; reg [607:0] w; begin for(i=0;i<608;i=i+32) w[i+:32]=$urandom; rnd=w[596:0]; end endfunction
 reg [1043:0] th[0:7]; reg [1163:0] xh[0:7];   // reference history, [0] = the cycle now applied
 integer n, errs=0, checked=0, faults_seen=0; integer k, j;
 initial begin
  for(j=0;j<8;j=j+1) rx_q[j]=0;
  repeat(4) @(negedge clk); rst_n=1;
  for(n=0;n<3000;n=n+1) begin
   @(negedge clk);                                   // new inputs half a cycle before the edge
   k=$urandom%3; tx_slot = k==0?2'b00:(k==1?2'b01:2'b10);
   k=$urandom%3; rx_slot = k==0?2'b00:(k==1?2'b01:2'b10);
   tx_valid=tx_slot; phy_rx_valid=|rx_slot; sel={19{tx_slot[1]}};
   for(j=7;j>0;j=j-1) rx_q[j]=rx_q[j-1]; rx_q[0]=rx_slot; rx_slot_d=rx_q[RXS];
   p=rnd(0); r=rnd(0); phy=rnd(0); if(rx_slot[1]) phy[596:565]=0;
   if(n==2000) begin tx_slot=2'b11; tx_valid=2'b11; end   // illegal: both streams in one slot
   #1;
   for(j=7;j>0;j=j-1) begin th[j]=th[j-1]; xh[j]=xh[j-1]; end
   th[0]={ov0,t0}; xh[0]={rv0,x0};
   if(n>6 && n<2000) begin
    checked=checked+1;
    if({ov1,t1}!==th[ETXS]) errs=errs+1;
    if({rv1,x1}!==xh[ERXS]) errs=errs+1;
   end
   @(posedge clk); #1;
   if(f1) faults_seen=faults_seen+1;
  end
  if(f0!==1'b1 || f1!==1'b1) errs=errs+1;               // the injected illegal cycle must latch in both
  $display("checked %0d errors %0d fault_cycles %0d", checked, errs, faults_seen);
  if(errs==0 && checked>1900) $display("UCIE_RELAY_PASS"); else $display("UCIE_RELAY_FAIL");
  $finish;
 end
 // fault latency: the relayed fault rises exactly one edge after the reference fault
 integer t_f0=-1, t_f1=-1, cyc=0;
 always @(posedge clk) begin cyc<=cyc+1; #1; if(f0 && t_f0<0) t_f0=cyc; if(f1 && t_f1<0) t_f1=cyc; end
 final begin $display("fault_edge ref %0d relay %0d", t_f0, t_f1); if(t_f1!=t_f0+ETXS) $display("UCIE_RELAY_FAULT_LATENCY_FAIL"); end
endmodule
