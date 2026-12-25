`timescale 1ns/1ps
// Test stand-in for ot_s81sl_xs_ctl (tools/s81_slice/xs_xbpipe.sh, dense random case): every head field is a hash of the edges
// since reset release, so the reference (reset N edges later) sees the same head sequence N edges later.  Heads come on most
// edges, q and BF in any order, with few distinct rows, so consecutive reads of one macro and read / write meetings are frequent.
module ot_s81sl_xs_ctl (
    input  wire clk, input wire rst_n, input wire calendar_v, input wire [74:0] calendar_action, input wire go,
    input  wire [9:0] i_ph, input wire [2:0] i_np, input wire rom_gobf, input wire [47:0] rom_sq,
    output reg q_consume, output reg b_consume, output reg [47:0] hw_o, output reg [35:0] h_hi_o,
    output reg [15:0] h_b0_o, output reg [15:0] h_b1_o, output reg [609:0] bc_hr_o, output wire fault
);
    assign fault = 1'b0;
    reg [31:0] n;
    function automatic [31:0] h(input [31:0] a, input [31:0] b);
        reg [31:0] x;
        begin
            x = (a * 32'h9E3779B1) ^ (b * 32'h85EBCA77); x = x ^ (x >> 15); x = x * 32'h2C1B3C6D;
            x = x ^ (x >> 12); x = x * 32'h297A2D39; h = x ^ (x >> 15);
        end
    endfunction
    integer k; reg [31:0] r, u;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin
            n <= 0; q_consume <= 0; b_consume <= 0; hw_o <= 0; h_hi_o <= 0; h_b0_o <= 0; h_b1_o <= 0; bc_hr_o <= 0;
        end else begin
            n <= n + 1; r = h(n, 1);
            if (n >= 16) begin   // the reset regions of the parent (sync + relay stages) are open before the first head, as with the real controller
            q_consume <= r[1:0] != 0; b_consume <= r[3:2] != 0;
            hw_o <= {h(n, 2), h(n, 3)};
            h_b0_o <= (r[4] ? 16'd192 : 16'd0) + 16'(r[12:8] % 24);
            h_b1_o <= (r[4] ? 16'd192 : 16'd0) + 16'(r[20:16] % 24);
            for (k = 0; k < 4; k = k + 1) begin
                u = h(n, 10 + k); h_hi_o[9*k +: 9] <= (u[0] ? 9'd48 : 9'd0) + 9'(u[8:4] % 12);
            end
            for (k = 0; k < 19; k = k + 1) bc_hr_o[32*k +: 32] <= h(n, 100 + k);
            bc_hr_o[609:608] <= 2'(h(n, 200));
            end
        end
endmodule
