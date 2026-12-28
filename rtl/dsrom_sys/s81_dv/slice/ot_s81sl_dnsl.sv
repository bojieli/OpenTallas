`timescale 1ns/1ps
// RD-C1X-BUS (27 Dec): the slice's leaf-down bundle time-sliced on the shared link (rtl/common/ot_rd_link.sv, contract
// OPUS-1225/redesign/CONTRACT.md).  Used only under +define+OT_RD_SLICE (the parents keep ot_s81sl_rly otherwise).
//   d / q = {c_v, c_d 160, sw_v, sw_a 10, sw_m 8, sw_d 256, rest 158 (cw, rb, g)}: the parents' 594-b u_dn bundle.
// c_d and {sw_a, sw_m, sw_d} each go as N = 2 beats (80 b and 137 b); rest is not sliced and takes N + 2 extra stages, so
// q is d exactly D + N + 2 edges later (d: D).  q.c_d / q.sw_* are defined only while q.c_v / q.sw_v.
// Calendar contract: c_v in two consecutive cycles, or sw_v in two consecutive cycles, is a sticky fault (word dropped).
module ot_s81sl_dnsl #(parameter integer D = 4) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [593:0] d,
    output wire [593:0] q,
    output wire         fault
);
    localparam integer N = 2;
    localparam integer NE = `OT_RD_NE(N);
`ifdef OT_S81SL_DNSL_MUT_SKEW
    localparam integer XD = (NE == 1) ? 0 : NE + 1;             // mutant: the unsliced fields one stage short
`else
    localparam integer XD = (NE == 1) ? 0 : NE + 2;
`endif
    localparam integer LC = `OT_RD_LW(160, N), LS = `OT_RD_LW(274, N);
    (* keep *) reg [1:0] rsy;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) rsy <= 2'b00; else rsy <= {rsy[0], 1'b1};
    wire rst = ~rsy[1];

    ot_s81sl_rly #(.W(158), .D(D + XD)) u_rest (.clk(clk), .d(d[157:0]), .q(q[157:0]));

    wire cv, cs, cvr, csr; wire [LC-1:0] cd, cdr;
    wire sv, ss, svr, ssr; wire [LS-1:0] sd, sdr;
    wire ftc, frc, fts, frs;
    ot_rd_ser #(.W(160), .N(N), .CRD(0)) u_ctx (.clk(clk), .rst(rst), .in_valid(d[593]), .in_ready(), .in_data(d[592:433]),
        .tx_valid(cv), .tx_sof(cs), .tx_data(cd), .crd_ret(1'b0), .fault(ftc));
    ot_rd_relay #(.LW(LC), .R(D)) u_cry (.clk(clk), .rst(rst), .i_valid(cv), .i_sof(cs), .i_data(cd),
        .o_valid(cvr), .o_sof(csr), .o_data(cdr), .i_crd(1'b0), .o_crd());
`ifdef OT_S81SL_DNSL_MUT_BIT
    wire [LC-1:0] cdm = cdr ^ {{(LC - 1){1'b0}}, 1'b1};          // mutant: one flipped wire on the c_d link
`else
    wire [LC-1:0] cdm = cdr;
`endif
    ot_rd_des #(.W(160), .N(N), .CRD(0)) u_crx (.clk(clk), .rst(rst), .rx_valid(cvr), .rx_sof(csr), .rx_data(cdm),
        .crd_ret(), .out_valid(q[593]), .out_ready(1'b1), .out_data(q[592:433]), .fault(frc));

    ot_rd_ser #(.W(274), .N(N), .CRD(0)) u_stx (.clk(clk), .rst(rst), .in_valid(d[432]), .in_ready(), .in_data(d[431:158]),
        .tx_valid(sv), .tx_sof(ss), .tx_data(sd), .crd_ret(1'b0), .fault(fts));
    ot_rd_relay #(.LW(LS), .R(D)) u_sry (.clk(clk), .rst(rst), .i_valid(sv), .i_sof(ss), .i_data(sd),
        .o_valid(svr), .o_sof(ssr), .o_data(sdr), .i_crd(1'b0), .o_crd());
    ot_rd_des #(.W(274), .N(N), .CRD(0)) u_srx (.clk(clk), .rst(rst), .rx_valid(svr), .rx_sof(ssr), .rx_data(sdr),
        .crd_ret(), .out_valid(q[432]), .out_ready(1'b1), .out_data(q[431:158]), .fault(frs));
    reg flt;
    always @(posedge clk) flt <= ftc | frc | fts | frs;
    assign fault = flt;
endmodule
