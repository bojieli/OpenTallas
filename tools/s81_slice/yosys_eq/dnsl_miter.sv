`timescale 1ns/1ps
// Sequential equivalence miter: ot_s81sl_dnsl (sliced, D relays) against the plain bundle delayed D + 4 edges, the inputs
// held to the link contract (no c_v / sw_v in two consecutive cycles, none in the 4 cycles after reset release).
module dnsl_miter #(parameter integer D = 1) (input wire clk, input wire [593:0] d, output reg diff);
    reg [2:0] wu = 3'd0;
    always @(posedge clk) if (wu != 3'd4) wu <= wu + 3'd1;
    reg pc = 1'b0, ps = 1'b0;
    wire cv = d[593] & (wu == 3'd4) & ~pc, sv = d[432] & (wu == 3'd4) & ~ps;
    always @(posedge clk) begin pc <= cv; ps <= sv; end
    wire [593:0] di = {cv, d[592:433], sv, d[431:0]};
    wire [593:0] q; wire flt;
    ot_s81sl_dnsl #(.D(D)) u (.clk(clk), .rst_n(1'b1), .d(di), .q(q), .fault(flt));
    wire [593:0] r;
    ot_s81sl_rly #(.W(594), .D(D + 4)) u_ref (.clk(clk), .d(di), .q(r));
    // every edge: valids, the unsliced fields, the fault; the sliced words while valid
    initial diff = 1'b0;
    always @(posedge clk)
        diff <= q[593] != r[593] || q[432] != r[432] || q[157:0] != r[157:0] || flt ||
                (r[593] && q[592:433] != r[592:433]) || (r[432] && q[431:158] != r[431:158]);
endmodule
