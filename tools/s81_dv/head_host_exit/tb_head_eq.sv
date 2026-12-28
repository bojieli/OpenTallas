`timescale 1ns/1ps
// Head control with HOST_EXIT 0 and 1 side by side, random ring words of every kind but 6 and random tags: all outputs equal in every clock.
// +K6=1 (control): one host frame in between must make a difference.
module tb_head_eq;
 reg ck=0;always #0.5 ck=~ck;reg rn=0;integer t=0,diff=0,sent=0,k6=0,s=1,k;reg[1103:0]ri=0;reg[31:0]mt=0;reg hv=0;reg[552:0]hd=0;wire[275:0]hl;
 wire[2300:0]o[0:1];
 ot_s81hd_host276_tx u_h(.ck(ck),.rn(rn),.v(hv),.frame(hd),.lane(hl),.fault());
 genvar g;generate for(g=0;g<2;g++)begin:x
  ot_s81hd_ctl_core #(.CTL_PRE(1),.HOST_EXIT(g)) h(.ck(ck),.rst_n(rn),.start_i(1'b0),.lep_fault_i(1'b0),.lw_i(11'd0),.lepk_i0(ri),.lepk_o0(o[g][1103:0]),.lepf_o0(o[g][1104]),.unit_o0(o[g][1149:1105]),
   .ctrl_i0(mt),.x_o(o[g][1714:1150]),.b_i(565'd0),.h_tx_o(o[g][1991:1715]),.h_rx_i(hl),.a_tx_o(o[g][2055:1992]),.b7_tx_o(o[g][2119:2056]),.n_tx_o(o[g][2183:2120]),
   .a_rx_i(64'd0),.b7_rx_i(64'd0),.n_rx_i(64'd0));
  assign o[g][2300:2184]=0;
 end endgenerate
 initial begin void'($value$plusargs("K6=%d",k6));void'($value$plusargs("SEED=%d",s));void'($urandom(s));end
 always@(posedge ck)if(rn&&t>310&&o[0]!==o[1])diff<=diff+1;
 always@(negedge ck)begin t=t+1;if(t==300)rn=1;ri=0;hv=0;
  if(t>400&&$urandom_range(3)!=0)begin for(k=0;k<34;k++)ri[32*k+:32]=$urandom;ri[1103:1088]=16'($urandom);ri[0]=1;while(ri[3:1]==6)ri[3:1]=3'($urandom);
   if($urandom_range(1)==0)ri[3:1]=2;ri[20]=0;mt=$urandom;sent=sent+1;end
  if(t%97==0&&t>400)begin hv=1;hd={1'b1,24'd0,{16{$urandom}},8'd0,2'd0,2'd0,4'd7};end
  if(k6!=0&&t==5000)begin ri=0;ri[0]=1;ri[3:1]=6;ri[21+:32]=32'h31454248;end
  if(t==60000)begin $display("HEADEQ seed %0d words %0d clocks different %0d head fault %b",s,sent,diff,o[0][1104]);$finish;end end
endmodule
