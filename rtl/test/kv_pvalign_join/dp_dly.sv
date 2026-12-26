`timescale 1ns/1ps
// bench copy of the bind's plain delay line (rtl/bind_cells.sv): D registers, no reset
module ot_dp_dly #(parameter integer W=1,parameter integer D=1)(input wire clk,input wire[W-1:0] d,output wire[W-1:0] q);
 reg[W-1:0] s[0:D];
 integer i;
 always @(posedge clk)begin s[0]<=d;for(i=1;i<D;i=i+1)s[i]<=s[i-1];end
 assign q=(D==0)?d:s[D-1];
endmodule
