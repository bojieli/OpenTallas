// One elastic V piece {out_vtag[2g+:2], out_v[128g+:128]} of the vport block carried over a 2-beat ot_rd_link.
// Producer end (ser) next to the vport block, consumer end (des) next to the kv3_pv_pair pins, R relays between.
// Contract: a piece is valid when its tag is non-zero; two valid pieces are at least N cycles apart (pair control
// II=2); out_tag is zero except on the one cycle a word is delivered; latency N+2+R. OT_RD_SLICE off: wires.
`default_nettype none
module ot_qwen_tp8_pv_vpiece_rd #(
    parameter integer N = 2,
    parameter integer R = 0,
    parameter integer MUT = 0            // bench only: 1 = link bit flip, 2 = out_tag not gated, 3 = tag bit dropped
)(
    input  wire         clk,
    input  wire         rst,
    input  wire [1:0]   in_tag,
    input  wire [127:0] in_d,
    output wire [1:0]   out_tag,
    output wire [127:0] out_d,
    output wire         fault
);
    localparam integer W  = 130;
    localparam integer NE = `OT_RD_NE(N);
    localparam integer LW = `OT_RD_LW(W, N);

    wire in_valid = |in_tag;
    wire tx_valid, tx_sof, rx_valid, rx_sof, out_valid, f_ser, f_des, crd, in_ready;
    wire [LW-1:0] tx_data, rx_data;
    wire [W-1:0]  q;

    ot_rd_ser #(.W(W), .N(N), .CRD(0)) u_ser (
        .clk(clk), .rst(rst), .in_valid(in_valid), .in_ready(in_ready), .in_data({in_tag, in_d}),
        .tx_valid(tx_valid), .tx_sof(tx_sof), .tx_data(tx_data), .crd_ret(1'b0), .fault(f_ser));

    wire [LW-1:0] tx_m = tx_data ^ {{(LW - 1){1'b0}}, (MUT == 1) & tx_valid};
    if (NE == 1 || R == 0) begin : g_w
        assign rx_valid = tx_valid;
        assign rx_sof   = tx_sof;
        assign rx_data  = tx_m;
    end else begin : g_r
        ot_rd_relay #(.LW(LW), .R(R)) u_relay (
            .clk(clk), .rst(rst), .i_valid(tx_valid), .i_sof(tx_sof), .i_data(tx_m),
            .o_valid(rx_valid), .o_sof(rx_sof), .o_data(rx_data), .i_crd(1'b0), .o_crd());
    end

    ot_rd_des #(.W(W), .N(N), .CRD(0)) u_des (
        .clk(clk), .rst(rst), .rx_valid(rx_valid), .rx_sof(rx_sof), .rx_data(rx_data), .crd_ret(crd),
        .out_valid(out_valid), .out_ready(1'b1), .out_data(q), .fault(f_des));

    // sliced off the pair sees the producer's tag unchanged
    assign out_tag = (NE == 1 || MUT == 2 || out_valid) ? (q[W-1:128] & ((MUT == 3) ? 2'b01 : 2'b11)) : 2'b00;
    assign out_d   = q[127:0];
    assign fault   = f_ser | f_des;
endmodule
`default_nettype wire
