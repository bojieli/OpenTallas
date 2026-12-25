`timescale 1ns/1ps
// QC-PIPE-RTL 12-25: falling-edge relay for a macro input that cannot meet hold from a rising-edge launch (QC-REBUILD-3: lane macro
// hold 346-446 ps, setup negative; negedge relay gives ~+326 ps hold / +450 setup).  q is d sampled at the falling edge in the middle of
// the cycle: a posedge launch -> this relay -> posedge capture chain is cycle-equal (+0 latency) to the direct connection, as long as d
// comes from posedge flops of the same clock (half-cycle setup into this relay, half-cycle setup out of it).  Reset-less, like ot_dp_dly.
module ot_dp_negrl #(parameter integer W = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    (* keep = 1 *) reg [W-1:0] r;
    always @(negedge clk) r <= d;
    assign q = r;
endmodule
