`timescale 1ns/1ps
// FUNC LB calibration: W14a tile glue params, real bundle (released ROM images) vs measured-view bundle, same stimulus.
module tb_cal;
 reg ck=0; always #0.4165 ck=~ck;
 reg rn=0; reg [564:0] di=0; wire [564:0] ov, orl;
 `TILE_PARAMS
 ot_s81hd_tile_native #(`P) uv(.ck(ck),.rst_n(rn),.i(di),.o(ov),.row0(17'd21888),.ten(1'b1),`HCI);
 ot_s81hd_tile_native_real #(`P) ur(.ck(ck),.rst_n(rn),.i(di),.o(orl),.row0(17'd21888),.ten(1'b1),`HCI);
 reg [255:0] xa[0:255], xb[0:63]; string dir; integer cyc=0,g0=0,m,mis=0,checks=0,tr=-1,tv=-1;
 always@(posedge ck)cyc<=cyc+1;
 always@(negedge ck) if(cyc>40) begin
  if(orl[514]&&tr<0) begin tr=cyc-g0; $display("CAL real result row%0d bits%08h flt%0d at%0d",orl[531:515],orl[563:532],orl[564],tr); end
  if(ov[514]&&tv<0) begin tv=cyc-g0; $display("CAL view result row%0d bits%08h flt%0d at%0d",ov[531:515],ov[563:532],ov[564],tv); end
  if(ov[512]!==orl[512]||ov[513]!==orl[513]||ov[514]!==orl[514]) mis++;
  if(orl[513] && ov[511:0]!==orl[511:0]) mis++;
  if(orl[514]) begin checks++; if(ov[564:512]!==orl[564:512]) mis++; end
 end
 initial begin
  if(!$value$plusargs("DIR=%s",dir)) $fatal(1,"DIR");
  $readmemh({dir,"/xa.hex"},xa); $readmemh({dir,"/xb.hex"},xb);
  repeat(8)@(negedge ck); rn=1; repeat(80)@(negedge ck);
  g0=cyc; di[512]=1; di[513]=1; di[514]=1; di[531:515]=17'h1ffff; di[563:532]=32'hff800000;
  @(negedge ck); di[514]=0; di[512]=0;
  for(m=0;m<8192+7*11+8;m++) begin while(cyc-g0!=5+m)@(negedge ck); di[255:0]=xa[m%256]; di[511:256]=xb[m%64]; end
  di[513]=0;
  while(cyc-g0<9400)@(negedge ck);
  $display("CAL_END real%0d view%0d delta%0d mismatches%0d checks%0d",tr,tv,tr-tv,mis,checks); $finish;
 end
endmodule
