`timescale 1ps/1ps
module kv_pv_e_align #(parameter TARGET=1, LO_PAD=0, HI_PAD=0)(
  input wire clk, input wire [255:0] v, input wire [22:0] bc,
  input wire [5:0] bcx, input wire [31:0] e,
  output wire [255:0] vo, output wire [22:0] bco,
  output wire [5:0] bcxo, output wire [31:0] eo
);
  ot_dp_dly #(.W(285),.D(TARGET)) u_group(
    .clk(clk), .d({v,bc,bcx}), .q({vo,bco,bcxo}));
  if(LO_PAD>0) begin:g_lo
    ot_dp_dly #(.W(16),.D(LO_PAD)) u_e(.clk(clk),.d(e[15:0]),.q(eo[15:0]));
  end else assign eo[15:0]=e[15:0];
  if(HI_PAD>0) begin:g_hi
    ot_dp_dly #(.W(16),.D(HI_PAD)) u_e(.clk(clk),.d(e[31:16]),.q(eo[31:16]));
  end else assign eo[31:16]=e[31:16];
endmodule
