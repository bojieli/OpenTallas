`timescale 1ns/1ps
// SVC-SCANX (SVC-RTL 12-25, -DOT_SVC_SCANX): the sw memory of dsdv_svc_att (SEL_IDS words) with a plain registered read: the same two
// banks of ot_sram_1r1w_32x128_m1_r0c0 (even / odd entries, instance names as dsdv_svc_mem_la / _lr), the row address straight from the
// pointer flops, no write bypass, and one entry register behind the bank select.
//   edge t    : the entry is written, the write pointer moves (the reader sees "not empty" from then on)
//   edge t+1  : both banks read row rp[AW-1:1]; the reader sets its read valid at the same edge if the queue was not empty
//   edge t+2 =>: with the read valid, ld takes the bank of rp[0] (registered at the read edge) into rd
// The reader drops its read valid at the edge of ld (the pointer moves there), so a word of the old address is never taken.
module dsdv_svc_mem_sx #(
    parameter integer W = 512,
    parameter integer AW = 5
)(
    input  wire          clk,
    input  wire [AW-1:0] rp,
    input  wire          ld,
    input  wire          we,
    input  wire [AW-1:0] wa,
    input  wire [W-1:0]  wd,
    output wire [W-1:0]  rd
);
    localparam integer MW = 128;
    localparam integer N = (W + MW - 1) / MW;
    localparam integer RW = AW - 1;
    wire [N*MW-1:0] wdp = (N*MW)'(wd);
    wire [N*MW-1:0] rdb [0:1];
    reg  [N*MW-1:0] h;
    (* keep *) reg [N-1:0] bs;                       // bank of the word at the macro outputs, one copy per 128 bits
    always @(posedge clk) bs <= {N{rp[0]}};
    genvar b, g;
    generate
        if (RW > 5) begin : g_bad
            $error("dsdv_svc_mem_sx: bank deeper than the 32-entry macro");
        end
        for (b = 0; b < 2; b = b + 1) begin : g_b
            wire bw = we && wa[0] == 1'(b);
            for (g = 0; g < N; g = g + 1) begin : g_m
                ot_sram_1r1w_32x128_m1_r0c0 u_mem (
                    .clk(clk), .r_ce_in(1'b1), .r_addr_in(5'(rp[AW-1:1])), .rd_out(rdb[b][g*MW +: MW]),
                    .w_ce_in(bw), .w_addr_in(5'(wa[AW-1:1])), .wd_in(wdp[g*MW +: MW]), .w_mask_in({MW{1'b1}}));
            end
        end
        for (g = 0; g < N; g = g + 1) begin : g_h
            always @(posedge clk) if (ld) h[g*MW +: MW] <= bs[g] ? rdb[1][g*MW +: MW] : rdb[0][g*MW +: MW];
        end
    endgenerate
    assign rd = h[W-1:0];
endmodule
