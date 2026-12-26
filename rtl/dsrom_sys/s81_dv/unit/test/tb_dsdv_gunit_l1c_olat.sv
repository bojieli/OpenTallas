`timescale 1ps/1ps
// dsdv_gunit_l1c: OLAT 1 (latch open while clk is low) against OLAT 2 (falling-edge flop) at the ports. S81-GUNIT 12-25
// iverilog -g2012 -o s.vvp tb_dsdv_gunit_l1c_olat.sv ../dsdv_gunit_l1c.sv ../dsdv_gunit_sel.sv ../../../../lib/ot_rst_relay.sv && vvp s.vvp   (from this directory)
// PASS = 0 differences at all three sampling points and both controls above 0
module tb;
  localparam OW=316;
  reg clk=0, rst_n=0; reg fv=0,ff=0,fl=0,fg=0; reg [979:0] fd=0; reg [3:0] flt=0;
  wire [OW-1:0] o[0:3];
  genvar k;
  generate for(k=0;k<4;k=k+1) begin:u
    localparam integer OL = k==0?1 : k==1?2 : k==2?0 : 1;
    wire [OW-1:0] w;
    dsdv_gunit_l1c #(.OLAT(OL)) d(.clk(clk),.rst_n(rst_n),.f_v(fv),.f_f(ff),.f_l(fl),.f_g(fg),.f_d(fd),.f_flt(flt),
      .g_go(w[0]),.g_hit(w[24:1]),.g_a(w[66:25]),.i_v(w[67]),.i_ids(w[121:68]),.s_v(w[122]),.s_d(w[314:123]),.fault(w[315]));
    if(k==3) begin reg [OW-1:0] q; always @(posedge clk) q<=w; assign o[k]=q; end else assign o[k]=w;   // k=3: one cycle late (red control)
  end endgenerate
  always #500 clk=~clk;
  integer n=0,edges=0,dr=0,df=0,dany=0,late=0,o0=0,act=0,sv=0,fc=0,beat=0,len=0,i; reg [OW-1:0] last=0;
  // the two forms must agree at every time a rising-edge sampler looks, just after both edges, and in the middle of both phases
  always @(posedge clk) begin edges=edges+1; if(o[0]!==o[1]) dr=dr+1; if(o[0]!==o[3]) late=late+1; if(o[0]!==last) act=act+1; last=o[0]; if(o[0][67]) sv=sv+1; if(o[0][315]) fc=fc+1; end
  always @(clk) begin #1; if(o[0]!==o[1]) df=df+1; if(clk && o[0]!==o[2]) o0=o0+1; #249 if(o[0]!==o[1]) dany=dany+1; end
  initial begin
    i=32'd1225; i=$urandom(i);
    for(n=0;n<20000;n=n+1) begin
      @(posedge clk); #7;                                         // inputs move after the rising edge
      if(n<20) rst_n=0; else if(n%9000==8990) rst_n=0; else if(n%9000==3) rst_n=1; else if(n==20) rst_n=1;
      if(beat==0 && $urandom%3!=0) begin len=1+$urandom%6; beat=len; ff=1; end else ff=0;
      fv=(beat!=0); fl=(beat==1); if(beat!=0) beat=beat-1;
      fg=($urandom%4==0); flt=($urandom%4000==0)?(1<<($urandom%4)):0;
      for(i=0;i<31;i=i+1) fd[32*i+:32]=$urandom; 
    end
    $display("edges %0d | OLAT1 vs OLAT2 different: at rising edge %0d, 1 ps after an edge %0d, mid phase %0d | outputs changed at %0d edges, i_v %0d, fault %0d | controls: one cycle late %0d, OLAT 0 while clk high %0d",edges,dr,df,dany,act,sv,fc,late,o0);
    if (dr+df+dany==0 && late>0 && o0>0 && sv>0 && fc>0) $display("PASS"); else $fatal(1, "FAIL");
    $finish;
  end
endmodule
