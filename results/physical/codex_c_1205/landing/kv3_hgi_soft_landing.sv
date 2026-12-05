`timescale 1ns/1ps
`default_nettype none
// All bits, including the high epoch bit, use the original count-aligned landing.
module kv3_hgi_narrow_ring #(parameter W=2) (
    input wire clk, fclk, writer_start, reader_start,
    input wire [5:0] k,
    input wire [W-1:0] d,
    output wire [W-1:0] q,
    output wire ready, fault
);
    ot_dp_clk_landing_cas #(.W(W), .DEPTH(4), .CONTROL_STATUS_COPY(1),
        .STATUS_REG(1), .GUARD_REG(1), .WFALL(1), .WREG(1), .DSREP(1), .NARROW(1))
    u_ring (.clk(clk), .fclk(fclk), .t_rst_n(writer_start), .rst_n(reader_start),
            .strap_k(k), .d(d), .q(q), .ready(ready), .fault(fault));
endmodule

module kv3_hgi_eN_landing (
    input wire clk, fclk, writer_start, ft6_reader_start_1, rr_t19, rr_t23, rst_n_t21, rr_t21,
    input wire [5:0] k,
    input wire [32:0] d,
    output wire [31:0] payload,
    output wire epoch, ready, fault
);
    wire s2, s3, s4, ring_ready, ring_fault;
    wire [32:0] landed;
    ot_dp_landing_relay u_s2 (.clk(clk), .rst_raw_n(rr_t19), .d(ft6_reader_start_1), .q(s2));
    ot_dp_landing_relay u_s3 (.clk(clk), .rst_raw_n(rr_t23), .d(s2), .q(s3));
    ot_dp_landing_relay u_s4 (.clk(clk), .rst_raw_n(rr_t23), .d(s3), .q(s4));
    kv3_hgi_narrow_ring #(.W(33)) u_rx (.clk(clk), .fclk(fclk), .writer_start(writer_start),
        .reader_start(s4), .k(k), .d(d), .q(landed), .ready(ring_ready), .fault(ring_fault));
    ot_dp_st #(.W(32)) u_bin (.clk(clk), .rst_n(rst_n_t21), .d(landed[31:0]), .ea(landed[32]), .q(payload), .eq(epoch));
    ot_dp_landing_collect #(.N(1)) u_c21 (.clk(clk), .rst_n(rr_t21), .ready_i(ring_ready),
        .fault_i(ring_fault), .ready_o(ready), .fault_o(fault));
endmodule

module kv3_hgi_broadcast_pack (
    input wire [31:0] eN_q,
    input wire [1558:0] tN_q,
    output wire [1558:0] a_bt,
    output wire [31:0] a_be
);
    assign a_bt = {tN_q[1542:0], eN_q[31:16]};
    assign a_be = {tN_q[1558:1543], eN_q[15:0]};
endmodule

module kv3_hgi_east_ft_landings (
    input wire clk, start, rr_t13, rr_t14, rr_t6, rr_t12, rr_t2, rst_n,
    input wire [2:0] fclk, writer_start,
    input wire [5:0] k0, k2, k5,
    input wire [1:0] ft0_i,
    input wire [48:0] ft2_i,
    input wire [15:0] ft5_i,
    output wire [1:0] a_ft0,
    output wire [48:0] a_ft2,
    output wire [15:0] a_ft5,
    output wire ready_t2, fault_t2, ready_t12, fault_t12
);
    wire [4:0] s0, s5;
    wire s2_final;
    wire [3:0] raw = {rr_t12, rr_t6, rr_t14, rr_t13};
    wire [3:0] d0 = {s0[2:0], start};
    wire [3:0] d5 = {s5[2:0], start};
    for (genvar j=0; j<4; j=j+1) begin : g_reader
        ot_dp_landing_relay u_ft0 (.clk(clk), .rst_raw_n(raw[j]), .d(d0[j]), .q(s0[j]));
        ot_dp_landing_relay u_ft5 (.clk(clk), .rst_raw_n(raw[j]), .d(d5[j]), .q(s5[j]));
    end
    ot_dp_landing_relay u_s0 (.clk(clk), .rst_raw_n(rr_t2), .d(s0[3]), .q(s0[4]));
    ot_dp_landing_relay u_s2 (.clk(clk), .rst_raw_n(rr_t12), .d(s0[3]), .q(s2_final));
    ot_dp_landing_relay u_s5 (.clk(clk), .rst_raw_n(rr_t12), .d(s5[3]), .q(s5[4]));
    wire [2:0] ready, fault;
    wire [1:0] q0;
    wire [48:0] q2, q2_s0;
    kv3_hgi_narrow_ring #(.W(2)) u_ft0 (.clk(clk), .fclk(fclk[0]), .writer_start(writer_start[0]),
        .reader_start(s0[4]), .k(k0), .d(ft0_i), .q(q0), .ready(ready[0]), .fault(fault[0]));
    kv3_hgi_narrow_ring #(.W(49)) u_ft2 (.clk(clk), .fclk(fclk[1]), .writer_start(writer_start[1]),
        .reader_start(s2_final), .k(k2), .d(ft2_i), .q(q2), .ready(ready[1]), .fault(fault[1]));
    kv3_hgi_narrow_ring #(.W(16)) u_ft5 (.clk(clk), .fclk(fclk[2]), .writer_start(writer_start[2]),
        .reader_start(s5[4]), .k(k5), .d(ft5_i), .q(a_ft5), .ready(ready[2]), .fault(fault[2]));
    // Four downstream columns contribute one ot_dp_st each, completing the flat 5/6/4 ranks.
    ot_dp_st #(.W(1)) u_ft0_s0 (.clk(clk), .rst_n(rst_n), .d(q0[0]), .ea(q0[1]), .q(a_ft0[0]), .eq(a_ft0[1]));
    ot_dp_st #(.W(48)) u_ft2_s0 (.clk(clk), .rst_n(rst_n), .d(q2[47:0]), .ea(q2[48]), .q(q2_s0[47:0]), .eq(q2_s0[48]));
    ot_dp_st #(.W(48)) u_ft2_s1 (.clk(clk), .rst_n(rst_n), .d(q2_s0[47:0]), .ea(q2_s0[48]), .q(a_ft2[47:0]), .eq(a_ft2[48]));
    ot_dp_landing_collect #(.N(1)) u_c2 (.clk(clk), .rst_n(rr_t2), .ready_i(ready[0]), .fault_i(fault[0]),
        .ready_o(ready_t2), .fault_o(fault_t2));
    ot_dp_landing_collect #(.N(2)) u_c12 (.clk(clk), .rst_n(rr_t12), .ready_i({ready[1],ready[2]}),
        .fault_i({fault[1],fault[2]}), .ready_o(ready_t12), .fault_o(fault_t12));
endmodule
`default_nettype wire
