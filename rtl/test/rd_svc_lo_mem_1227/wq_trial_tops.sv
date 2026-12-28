`timescale 1ns/1ps
// RD-SVC-LO-MEM P&R trial tops: the write-queue datapath of dsdv_svc_att as built (18 macros, 341-b heads, 682-b qrq)
// against the sliced write-queue tiles (6 macros, 2 x 88-b link).  Same push / pop inputs.  Not used by any build.
module rd_wq_base (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [2:0]    push_v,
    input  wire [2:0]    push_pc,
    input  wire [1022:0] push_d,
    input  wire [1:0]    pop_v,
    input  wire [3:0]    pop_c,
    input  wire [1:0]    rd_v,
    input  wire [105:0]  rd_cmd,
    output reg  [681:0]  qrq
);
    reg [2:0] wpush, wpush_pc; reg [1022:0] wpush_d;
    always @(posedge clk or negedge rst_n) if (!rst_n) wpush <= 0; else wpush <= push_v;
    always @(posedge clk) begin wpush_pc <= push_pc; wpush_d <= push_d; end
    reg [2:0] wq_w [0:2][0:1], wq_r [0:2][0:1];
    wire [340:0] hd [0:2][0:1];
    for (genvar c = 0; c < 3; c = c + 1) begin : g_wqm
        for (genvar p = 0; p < 2; p = p + 1) begin : g_pc
            wire pop = pop_v[p] && pop_c[2*p +: 2] == 2'(c);
            wire we = wpush[c] && wpush_pc[c] == 1'(p);
            always @(posedge clk or negedge rst_n)
                if (!rst_n) begin wq_w[c][p] <= 0; wq_r[c][p] <= 0; end
                else begin if (we) wq_w[c][p] <= wq_w[c][p] + 1'b1; if (pop) wq_r[c][p] <= wq_r[c][p] + 1'b1; end
            dsdv_svc_mem_ar #(.W(341), .DEPTH(8), .AW(3)) u_wq_mem (
                .clk(clk), .ra_n(pop ? wq_r[c][p] + 3'd1 : wq_r[c][p]), .we(we), .wa(wq_w[c][p]),
                .wd(wpush_d[341*c +: 341]), .rd(hd[c][p]));
        end
    end
    for (genvar p = 0; p < 2; p = p + 1) begin : g_q
        always @(posedge clk)
            qrq[341*p +: 341] <= pop_v[p] ? (pop_c[2*p +: 2] == 2'd0 ? hd[0][p] : pop_c[2*p +: 2] == 2'd1 ? hd[1][p] : hd[2][p])
                                  : rd_v[p] ? {288'd0, rd_cmd[53*p +: 53]} : 341'd0;
    end
endmodule

module rd_wq_tile (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [2:0]    push_v,
    input  wire [2:0]    push_pc,
    input  wire [1022:0] push_d,
    input  wire [1:0]    pop_v,
    input  wire [3:0]    pop_c,
    input  wire [1:0]    rd_v,
    input  wire [105:0]  rd_cmd,
    output wire [175:0]  qrq,
    output wire          fault
);
    wire [2:0] tv, tf; wire [257:0] td; reg [2:0] tpc;
    for (genvar c = 0; c < 3; c = c + 1) begin : g_ser
        ot_rd_ser #(.W(341), .N(4), .CRD(0)) u_ser (.clk(clk), .rst(!rst_n), .in_valid(push_v[c]), .in_ready(),
            .in_data(push_d[341*c +: 341]), .tx_valid(tv[c]), .tx_sof(), .tx_data(td[86*c +: 86]), .crd_ret(1'b0), .fault(tf[c]));
        always @(posedge clk) if (push_v[c]) tpc[c] <= push_pc[c];
    end
    assign fault = |tf;
    for (genvar p = 0; p < 2; p = p + 1) begin : g_wqt
        dsdv_svc_wqt u_wqt (.clk(clk), .rst_n(rst_n), .pv(tv & (p == 1 ? tpc : ~tpc)), .pd(td),
            .pop_v(pop_v[p]), .pop_c(pop_c[2*p +: 2]), .rd_v(rd_v[p]), .rd_cmd(rd_cmd[53*p +: 53]), .o_q(qrq[88*p +: 88]));
    end
endmodule
