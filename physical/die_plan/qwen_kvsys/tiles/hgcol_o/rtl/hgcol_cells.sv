`timescale 1ns/1ps
// verbatim from the R5f bind_cells.sv
module ot_dp_st #(parameter integer W = 1) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [W-1:0] d,
    input  wire         ea,
    output reg  [W-1:0] q,
    output reg          eq
);
    always @(posedge clk) q <= d;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) eq <= 1'b0; else eq <= ea;
endmodule
module ot_dp_rtail #(parameter integer D = 1) (
    input  wire clk,
    input  wire a,
    input  wire d,
    output wire q
);
    (* keep *) reg [D-1:0] r;
    integer i;
    always @(posedge clk or negedge a)
        if (!a) r <= {D{1'b0}};
        else begin
            r[0] <= d;
            for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
        end
    assign q = r[D-1];
endmodule
