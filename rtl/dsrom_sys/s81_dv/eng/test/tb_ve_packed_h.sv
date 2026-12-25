// Operand-register regression. The stubs terminate arithmetic ports only.
// Run from the repository root, with and without -DOT_S81_VE_M_PACKED_H.
// T=rtl/dsrom_sys/s81_dv/eng
// iverilog -g2012 -DSYNTHESIS -DVE_PACKED_H_TEST -s tb_ve_packed_h -o /tmp/ve_h rtl/lib/ot_rst_relay.sv $T/ot_s81sl_ve.sv $T/test/tb_ve_packed_h.sv && vvp /tmp/ve_h
`ifdef VE_PACKED_H_TEST
module ot_s81sl_ve_qmul #(parameter integer LAT=5)(
 input clk,rst_n,v,input [31:0] a,a2,b,b2,output [31:0] y,y2,output vo,f);
endmodule
module ot_s81sl_ve_qadd #(parameter integer LAT=4)(
 input clk,rst_n,v,input [31:0] a,a2,b,b2,output [31:0] y,y2,output vo,f);
endmodule

module tb_ve_packed_h;
 reg clk=0;
 reg [63:0] h;
 reg [127:0] fp,k,w;
 integer t;
 ot_s81sl_ve_m dut(.clk(clk),.rst_n(1'b0),.r_h(h),.r_k(k),.r_w(w));
 ot_s81sl_ve_mul4 full(.clk(clk),.h(fp),.k(k),.w(w));
 for(genvar i=0;i<4;i=i+1) begin : lane
  reg [31:0] expected,original,kw,ww;
  always @(posedge clk) begin
   original <= full.hp[32*i+:32];
   kw <= dut.mul.kp[32*i+:32];
   ww <= dut.mul.wp[32*i+:32];
`ifdef OT_S81_VE_M_PACKED_H
   expected <= {dut.mul.hp[32*i+16+:16],16'b0};
`else
   expected <= dut.mul.hp[32*i+:32];
`endif
  end
  always @(negedge clk) begin
   if ({dut.mul.lane[i].ha,dut.mul.lane[i].hb,dut.mul.lane[i].hwa,
        dut.mul.lane[i].ha2,dut.mul.lane[i].hb2,dut.mul.lane[i].hwa2} !== {6{expected}})
    $fatal(1,"packed H lane %0d cycle %0d",i,t);
   if ({full.lane[i].ha,full.lane[i].hb,full.lane[i].hwa,
        full.lane[i].ha2,full.lane[i].hb2,full.lane[i].hwa2} !== {6{original}})
    $fatal(1,"standalone FP32 lane %0d cycle %0d",i,t);
   if ({dut.mul.lane[i].ka,dut.mul.lane[i].ka2,dut.mul.lane[i].kb,
        dut.mul.lane[i].kb2,dut.mul.lane[i].kl,dut.mul.lane[i].wl,dut.mul.lane[i].wl2}
       !== {{5{kw}},{2{ww}}}) $fatal(1,"K/W lane %0d cycle %0d",i,t);
  end
 end
 initial begin
  dut.mul.hp = ~128'd0;
  for(t=0;t<64;t=t+1) begin
   h={$random,$random};
   fp={$random,$random,$random,$random};
   k={$random,$random,$random,$random};
   w={$random,$random,$random,$random};
   #1 clk=1;
   #1 clk=0;
  end
  #1 $display("PASS VE operands");
 end
endmodule
`endif
