`timescale 1ns/1ps
// KV-HG 2026-12-25: boot-adjustable lane pad of hub_C: q = d delayed by n + 3 edges, 0 <= n <= 63 (n static, a checked field of
// qkd_kv_hub_boot_ext, held from before the first start).
// Six binary steps (1, 2, 4, 8, 16, 32 registers or a bypass) with a register after every second step, so no path crosses more
// than two 2:1 selects.  The fixed 3 edges are the same for every pad and belong to the lane's cycle count.
// No reset: the valid bits of a lane are flushed by the reset length rule (reset held > n + 3 + lane with the clock running).
// The selects are registered copies, one per COPY bits.
module qkd_kv_lane_ring #(parameter integer W = 31, parameter integer COPY = 32) (
    input wire ck, input wire [5:0] n, input wire [W-1:0] d, output wire [W-1:0] q);
    genvar c;
    generate for (c = 0; c < W; c = c + COPY) begin : g_c
        localparam integer B = (W - c < COPY) ? W - c : COPY;
        (* keep = "true" *) reg [5:0] s;
        always @(posedge ck) s <= n;
        reg [B-1:0] r1, a1, a2;                                    // steps 1, 2
        reg [B-1:0] p1, p2, p3;                                    // the three fixed registers
        reg [B-1:0] b4 [0:3]; reg [B-1:0] b8 [0:7]; reg [B-1:0] c16 [0:15]; reg [B-1:0] c32 [0:31];
        wire [B-1:0] x0 = d[c +: B];
        wire [B-1:0] x1 = s[0] ? r1 : x0;
        wire [B-1:0] x2 = s[1] ? a2 : x1;
        wire [B-1:0] x3 = s[2] ? b4[3] : p1;
        wire [B-1:0] x4 = s[3] ? b8[7] : x3;
        wire [B-1:0] x5 = s[4] ? c16[15] : p2;
        wire [B-1:0] x6 = s[5] ? c32[31] : x5;
        integer i;
        always @(posedge ck) begin
            r1 <= x0; a1 <= x1; a2 <= a1;
            b4[0] <= p1; b8[0] <= x3; c16[0] <= p2; c32[0] <= x5;
            for (i = 1; i < 4; i = i + 1) b4[i] <= b4[i-1];
            for (i = 1; i < 8; i = i + 1) b8[i] <= b8[i-1];
            for (i = 1; i < 16; i = i + 1) c16[i] <= c16[i-1];
            for (i = 1; i < 32; i = i + 1) c32[i] <= c32[i-1];
            p1 <= x2; p2 <= x4; p3 <= x6;
        end
        assign q[c +: B] = p3;
    end endgenerate
endmodule
