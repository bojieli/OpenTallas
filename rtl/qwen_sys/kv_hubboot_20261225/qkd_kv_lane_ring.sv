`timescale 1ns/1ps
// KV-HG 2026-12-25: boot-adjustable lane delay of hub_C: q = d delayed by n + F edges, 0 <= n < 2^NB, F = (NB + 1) / 2 (NB 6: 3,
// NB 8: 4, NB 9: 5).  n is static: a checked field of qkd_kv_hub_boot_ext, held from before the first start.
// NB binary steps (1, 2, 4, .. registers or a bypass) with a register after every second step, so no path crosses more than two
// 2:1 selects.  The fixed F edges are the same for every pad of one kind and belong to the lane's cycle count.
// Uses: NB 6 = pads of the return lanes (31 bit) and result lanes (258 bit); NB 9 = launch of the E read (valid + tag) from the
// request, one delay per V port.
// No reset: the valid bits of a lane are flushed by the reset length rule (reset held > n + F + lane with the clock running).
// The selects are registered copies, one per COPY bits.
module qkd_kv_lane_ring #(parameter integer W = 31, parameter integer NB = 6, parameter integer COPY = 32) (
    input wire ck, input wire [NB-1:0] n, input wire [W-1:0] d, output wire [W-1:0] q);
    genvar c, k;
    generate for (c = 0; c < W; c = c + COPY) begin : g_c
        localparam integer B = (W - c < COPY) ? W - c : COPY;
        (* keep = "true" *) reg [NB-1:0] s;
        always @(posedge ck) s <= n;
        wire [B-1:0] x [0:NB];
        assign x[0] = d[c +: B];
        for (k = 0; k < NB; k = k + 1) begin : g_k
            localparam integer L = 1 << k;
            reg [B*L-1:0] r;
            if (L == 1) begin : g_1 always @(posedge ck) r <= x[k]; end
            else begin : g_n always @(posedge ck) r <= {r[B*(L-1)-1:0], x[k]}; end
            wire [B-1:0] m = s[k] ? r[B*(L-1) +: B] : x[k];
            if (k % 2 == 1 || k == NB - 1) begin : g_p reg [B-1:0] p; always @(posedge ck) p <= m; assign x[k+1] = p; end
            else begin : g_w assign x[k+1] = m; end
        end
        assign q[c +: B] = x[NB];
    end endgenerate
endmodule
