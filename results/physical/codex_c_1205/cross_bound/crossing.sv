`timescale 1ns/1ps
`default_nettype none
module kv3_hgland_e (
    input wire clk, fclk_t, fclk_e, writer_t, writer_e, cland_start, ft6_reader_start_1,
    input wire rr_t19, rr_t23, rr_t31, rr_t40, rr_t63, rr_t21, rst_n_t21, rst_n_t58,
    input wire [5:0] strap_t, strap_e,
    input wire [1559:0] i_ectl_tN_i,
    input wire [32:0] i_ectl_eN_i,
    output wire [1558:0] a_bt_o,
    output wire [31:0] a_be_o,
    output wire t_ready, t_fault, e_ready, e_fault, t_epoch, e_epoch
);
    wire [3:0] raw_reset = {rr_t63, rr_t40, rr_t31, rr_t19};
    wire [3:0] reader;
    wire [3:0] predecessor = {reader[2:0], cland_start};
    for (genvar j=0; j<4; j=j+1) begin: g_reader
        ot_dp_landing_relay u_reader (.clk(clk), .rst_raw_n(raw_reset[j]), .d(predecessor[j]), .q(reader[j]));
    end
    wire last_reader;
    wire [50:0] reader_copies;
    ot_dp_landing_relay_rep #(.N(51)) u_last (.clk(clk), .rst_raw_n(rr_t63),
        .d(reader[3]), .q(last_reader), .qx(reader_copies));
    wire [1559:0] cq;
    wire macro_ready, macro_fault;
    kv_cland_w1560_ew_0433f u_cl (.clk(clk), .fclk(fclk_t), .rst_n(last_reader),
        .t_rst_n(writer_t), .rst_xn(reader_copies), .strap_k(strap_t), .d(i_ectl_tN_i),
        .q(cq), .ready(macro_ready), .fault(macro_fault));
    ot_dp_landing_collect #(.N(1)) u_collector (.clk(clk), .rst_n(rr_t40),
        .ready_i(macro_ready), .fault_i(macro_fault), .ready_o(t_ready), .fault_o(t_fault));
    wire [1559:0] bq, tq;
    ot_dp_st #(.W(1559)) u_bin (.clk(clk), .rst_n(rst_n_t58), .d(cq[1558:0]), .ea(cq[1559]),
        .q(bq[1558:0]), .eq(bq[1559]));
    ot_dp_dly #(.W(1560), .D(1)) u_lpad (.clk(clk), .d(bq), .q(tq));

    wire [31:0] eq;
    wire ee;
    kv3_hgi_eN_landing u_e (.clk(clk), .fclk(fclk_e), .writer_start(writer_e),
        .ft6_reader_start_1(ft6_reader_start_1), .rr_t19(rr_t19), .rr_t23(rr_t23),
        .rst_n_t21(rst_n_t21), .rr_t21(rr_t21), .k(strap_e), .d(i_ectl_eN_i),
        .payload(eq), .epoch(ee), .ready(e_ready), .fault(e_fault));
    wire [1558:0] bt;
    wire [31:0] be;
    kv3_hgi_broadcast_pack u_broadcast (.eN_q(eq), .tN_q(tq[1558:0]), .a_bt(bt), .a_be(be));
    // Add the same four cycles to every packed payload field and both epoch signals.
    ot_dp_dly #(.W(1593), .D(4)) u_cross (.clk(clk), .d({tq[1559],ee,be,bt}),
        .q({t_epoch,e_epoch,a_be_o,a_bt_o}));
endmodule
`default_nettype wire
