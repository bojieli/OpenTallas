`timescale 1ns/1ps
// Bench stand-in for ot_dsrom_su_hcpost_lane_pr (CI-LEAF vp HIDD bench, matrix cases): same ports, same fixed latency
// HPL = 1 + ML + 4 AL + 1, o = a mix of EVERY data pin (so any pin difference reaches hw_d).  Not a model of the lane's
// arithmetic: the real lane runs in the `real_*` cases and in the beat bench.
module ot_dsrom_su_hcpost_lane_pr #(parameter integer ML = 7, parameter integer AL = 6) (
    input wire clk, input wire rst_n, input wire v, input wire [15:0] r0, input wire [15:0] r1, input wire [15:0] r2,
    input wire [15:0] r3, input wire [31:0] y, input wire [31:0] c0, input wire [31:0] c1, input wire [31:0] c2,
    input wire [31:0] c3, input wire [31:0] p, output wire vo, output wire [31:16] o, output wire fault
);
    localparam integer HPL = 1 + ML + 4 * AL + 1;
    function automatic [15:0] f(input [31:0] a, input integer k);
        f = ({a[15:0], a[31:16], a[15:0]} >> k) ^ a[31:16];
    endfunction
    wire [15:0] h = r0 ^ {r1[14:0], r1[15]} ^ {r2[13:0], r2[15:14]} ^ {r3[12:0], r3[15:13]} ^ f(y, 1) ^ f(c0, 3) ^ f(c1, 5)
                  ^ f(c2, 7) ^ f(c3, 9) ^ f(p, 11);
    reg [HPL-1:0] vq; reg [15:0] dq [0:HPL-1];
    always @(posedge clk or negedge rst_n) if (!rst_n) vq <= {HPL{1'b0}}; else vq <= {vq[HPL-2:0], v};
    always @(posedge clk) begin dq[0] <= h; for (int i = 1; i < HPL; i++) dq[i] <= dq[i - 1]; end
    assign vo = vq[HPL-1]; assign o = dq[HPL-1]; assign fault = 1'b0;
endmodule
