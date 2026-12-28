// Which relative dates raise the fault at an end slice: swept on the RTL, to be compared with calendar_order_check.py.
`timescale 1ns/1ps
module tb_s81sl_lep_order;
    localparam integer NB = 4;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0; integer cyc = 0; always @(posedge clk) cyc <= cyc + 1;
    reg [1103:0] ro = 0; reg [275:0] tl = 0; reg [257:0] qc = 0; reg [33:0] mu_c = 0; reg [275:0] tm = 0;
    wire fault; wire v0, v1, v2, v3; wire [552:0] d0, d1, d2, d3;
    ot_s81sl_lep_mu_ab_idxq #(.NB(NB), .RX_SRAM(1), .IN_PIPE(1), .NATIVE32(1)) dut (.clk(clk), .rst_n(rst_n), .ro(ro), .ri(),
        .lo0_v(v0), .lo0_r(1'b1), .lo0_d(d0), .lo1_v(v1), .lo1_r(1'b1), .lo1_d(d1), .li0_v(1'b0), .li0_r(), .li0_d(553'd0),
        .li1_v(1'b0), .li1_r(), .li1_d(553'd0), .rxv(), .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .mu_c(mu_c), .mu_rt(), .ml_wv(), .ml_wd(),
        .ml_rv(1'b0), .ml_rd(1104'd0), .ml_f(1'b0), .lo2_v(v2), .lo2_r(1'b1), .lo2_d(d2), .lo3_v(v3), .lo3_r(1'b1), .lo3_d(d3),
        .li2_v(1'b0), .li2_r(), .li2_d(553'd0), .li3_v(1'b0), .li3_r(), .li3_d(553'd0), .rxvb(), .l2_f(3'd0), .l3_f(3'd0), .fault(fault),
        .tl(tl), .ca(), .cb(), .tm(tm), .qc(qc), .ql());
    // landing store
    reg lwv = 0; reg [1103:0] lwd = 0; reg [10:0] rc = 0; wire rv, lf; wire [1103:0] rd;
    dsdv_mu_land #(.NB(NB)) lnd (.clk(clk), .rst_n(rst_n), .wv(lwv), .wd(lwd), .rc(rc), .rv(rv), .rd(rd), .fault(lf));
    integer stamps, first_rv; reg f_seen, l_seen;
    always @(posedge clk) if (!rst_n) begin stamps <= 0; f_seen <= 0; l_seen <= 0; first_rv <= -1; end
        else begin if (dut.u.stamp) stamps <= stamps + 1; if (fault) f_seen <= 1; if (lf) l_seen <= 1; if (rv && first_rv < 0) first_rv <= cyc; end
    integer t0, d, m, k, c;
    // words are driven after edge t0 + x, i.e. "visible at the pin after edge t0 + x"
    task one(input integer mode, input integer off, input integer lim);
        begin
            rst_n <= 0; ro <= 0; tl <= 0; qc <= 0; mu_c <= 0; rc <= 0; lwv <= 0; repeat (30) @(posedge clk);
            rst_n <= 1; repeat (60) @(posedge clk); t0 = 40;
            for (c = 0; c < 140; c = c + 1) begin
                ro <= 0; tl <= 0; qc <= 0; mu_c <= 0; rc <= 0; lwv <= 0;
                if (mode == 0 || mode == 1) if (c == t0) ro <= {1100'd5, 3'd2, 1'b1};
                if (mode == 0 && c == t0 + off) tl <= {270'd9, 2'd2, 3'd0, 1'b1};
                if (mode == 1 || mode == 4) begin
                    if (c == t0 + off) qc <= {256'd7, 1'b0, 1'b1}; if (c == t0 + off + 1) qc <= {256'd8, 1'b1, 1'b1}; end
                if (mode == 4 && c == t0) tl <= {270'd9, 2'd2, 3'd0, 1'b1};
                if (mode == 2 || mode == 3) begin
                    if (c >= t0 && c < t0 + NB) ro <= {1100'(c), 3'd2, 1'b1};
                    if (mode == 3 && c >= t0 + 20 && c < t0 + 20 + NB) ro <= {1100'(c), 3'd2, 1'b1};
                    if (c == t0 + (mode == 2 ? off : -6)) mu_c <= {21'd3, 10'd5, 1'b0, 1'b0, 1'b1};
                    if (mode == 3 && c == t0 + NB - 1 + off) mu_c <= {21'd4, 10'd6, 1'b0, 1'b0, 1'b1}; end
                if (mode == 5) begin
                    if (c >= t0 && c < t0 + NB) begin lwv <= 1; lwd <= (1104'd1 << 1045) | (1104'd9 << 1047) | (1104'd77 << 1057); end
                    if (c == t0 + NB - 1 + off) begin rc <= {10'd9, 1'b1}; m = cyc + 1; end end
                @(posedge clk);
            end
            $display("ORDER mode %0d off %0d fault %0d stamps %0d land_fault %0d replay_after %0d", mode, off, f_seen, stamps, l_seen, first_rv < 0 ? -1 : first_rv - m);
        end
    endtask
    initial begin
        for (d = -6; d <= 4; d = d + 1) one(0, d, 0);
        for (d = -7; d <= 4; d = d + 1) one(1, d, 0);
        for (d = -5; d <= 5; d = d + 1) one(4, d, 0);
        for (d = -5; d <= 3; d = d + 1) one(2, d, 0);
        for (d = -4; d <= 5; d = d + 1) one(3, d, 0);
        for (d = -2; d <= 4; d = d + 1) one(5, d, 0);
        $display("ORDER_END"); $finish;
    end
endmodule
