`timescale 1ns/1ps
// LI-RESETORIGIN 12-06: forwarded timebase (latency-insensitive distribution of a periodic origin).
//
// A consumer that needs a die-wide periodic origin (KV PC refresh phase / row-slot parity: period P = 118 hclk edges, or 144
// controller edges where the plan binds the controller with CORE_CLOCK = 1; P must equal the consumer's period) must not
// take it from the edge its own reset is released (that makes every reset leg an exact-latency path) nor from a strobe
// whose relay depth it has to know.  Instead ONE root counts t mod P, and every relay stage forwards t + 1 mod P:
//   root:   q <= q + 1 mod P            (its own origin is arbitrary: everything on the die derives from it)
//   relay:  q <= d + 1 mod P            (one register stage of wire; the value at its output on any edge equals the
//                                        root's value on that edge, so EVERY tap of ANY depth sees the same t)
// Relays may be added or removed freely (closure adds stages; no pad, no per-tap constant, no schedule change).  A tap
// may register the bus only through ot_li_tb_relay (a plain flop on this bus makes the tap one edge late: the binder
// must treat the bus as class "timebase" and insert only this cell).  The root is reset once; a relay needs no reset
// (it is correct one edge after its input is).
module ot_li_tb_root #(parameter integer P = 144, parameter integer W = 8) (
    input wire clk, input wire rst_n, output reg [W-1:0] q);
    (* keep *) reg rn;
    always @(posedge clk) rn <= rst_n;
    always @(posedge clk or negedge rn)
        if (!rn) q <= {W{1'b0}};
        else q <= (q == W'(P - 1)) ? {W{1'b0}} : q + 1'b1;
endmodule

module ot_li_tb_relay #(parameter integer P = 144, parameter integer W = 8) (
    input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(posedge clk) q <= (d == W'(P - 1)) ? {W{1'b0}} : d + 1'b1;
endmodule
