`timescale 1ns/1ps
// SVC-SCANX (SVC-RTL 12-26, -DOT_SVC_SCANX): the sw memory of dsdv_svc_att (SEL_IDS words, 16 ids of 32 bits, 21 used): the same two banks of
// ot_sram_1r1w_32x128_m1_r0c0 (even / odd entries, instance names as dsdv_svc_mem_la / _lr).  Every macro has its own registers on every way to
// and from it and its own entry register; nothing connects two macros.  The unused 11 bits of an id are written as 0 and not kept.
//   read:  pointer and load each go through NG + 1 registers.  A load at edge e moves the pointer at e; the entry register takes the macro's
//          word at e+NG+1, while the macro still shows the old address (it reads the new one at e+NG+2).  Both banks are taken; the scanner
//          selects the bank with the entry's own pointer bit.
//   write: NG + 1 registers.  The reader loads an entry at the earliest two edges after the write pointer moved (edge t), so it samples the
//          macro's read of edge t+NG+2 at the earliest; the write is at t+NG+1.  No bypass is needed.
module dsdv_svc_mem_sx #(parameter integer NG = 1)(
    input  wire          clk,
    input  wire [4:0]    rp,
    input  wire          ld,
    input  wire          we,
    input  wire [4:0]    wa,
    input  wire [511:0]  wd,
    output wire [8*84-1:0] rd                        // per macro {bank, group}: 4 ids of 21 bits
);
    genvar b, g, i;
    generate
        for (b = 0; b < 2; b = b + 1) begin : g_b
            for (g = 0; g < 4; g = g + 1) begin : g_m
                (* keep *) reg [3:0] ra [0:NG];
                (* keep *) reg [NG:0] lq;
                (* keep *) reg [NG:0] wq;
                (* keep *) reg [3:0] waq [0:NG];
                (* keep *) reg [83:0] dq [0:NG];
                (* keep *) reg [83:0] e;
                wire [127:0] q, d; wire [83:0] qs, ds;
                for (i = 0; i < 4; i = i + 1) begin : g_i
                    assign ds[21*i +: 21] = wd[128*g + 32*i +: 21];
                    assign d[32*i +: 32] = {11'd0, dq[NG][21*i +: 21]};
                    assign qs[21*i +: 21] = q[32*i +: 21];
                end
                always @(posedge clk) begin
                    ra[0] <= rp[4:1]; lq[0] <= ld; wq[0] <= we && wa[0] == 1'(b); waq[0] <= wa[4:1]; dq[0] <= ds;
                    for (int k = 1; k <= NG; k = k + 1) begin
                        ra[k] <= ra[k-1]; lq[k] <= lq[k-1]; wq[k] <= wq[k-1]; waq[k] <= waq[k-1]; dq[k] <= dq[k-1];
                    end
                    if (lq[NG]) e <= qs;
                end
                ot_sram_1r1w_32x128_m1_r0c0 u_mem (
                    .clk(clk), .r_ce_in(1'b1), .r_addr_in({1'b0, ra[NG]}), .rd_out(q),
                    .w_ce_in(wq[NG]), .w_addr_in({1'b0, waq[NG]}), .wd_in(d), .w_mask_in({128{1'b1}}));
                assign rd[84*(4*b + g) +: 84] = e;
            end
        end
    endgenerate
endmodule
