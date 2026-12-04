`timescale 1ns/1ps
// Construct (c) bank form: emitted C-bank wrapper `DC_DUT against one 1-cycle reference memory per chain.  Chain s issues
// in slot s.  Per chain: same read responses in order, same final memory.  Also measured: accesses per clock (no gaps).
module tb;
    localparam integer C = `DC_C, N = 200;
    reg ck = 0; always #0.5 ck = ~ck;
    reg rst_n = 0;
    reg re_l [0:C-1][0:N-1], we_l [0:C-1][0:N-1]; reg [3:0] ra_l [0:C-1][0:N-1], wa_l [0:C-1][0:N-1]; reg [15:0] wd_l [0:C-1][0:N-1];
    reg [15:0] ref_d [0:C-1][0:N-1], dut_d [0:C-1][0:N-1]; integer rn [0:C-1], dn [0:C-1], di [0:C-1], nrd [0:C-1];
    integer i, c, bad = 0, cyc = 0, first = -1, last = 0, nacc = 0;
    localparam integer SW = (C <= 2) ? 1 : $clog2(C);
    wire [SW-1:0] slot; wire b_rv, b_err, b_rdy; wire [15:0] b_rd; wire [7:0] b_rt;
    reg b_v = 0, b_re = 0, b_we = 0; reg [3:0] b_ra = 0, b_wa = 0; reg [15:0] b_wd = 0; reg [7:0] b_t = 0;
    `DC_DUT #(.MUT(`DC_MUT)) u_dut (.ck(ck), .rst_n(rst_n), .slot(slot), .req_v(b_v), .req_re(b_re), .req_we(b_we),
        .req_raddr(b_ra), .req_waddr(b_wa), .req_wdata(b_wd), .req_tag(b_t), .req_ready(b_rdy), .rsp_v(b_rv),
        .rsp_data(b_rd), .rsp_tag(b_rt), .err(b_err));
    genvar g;
    for (g = 0; g < C; g = g + 1) begin : g_ref
        reg v = 0, q_re = 0, q_we = 0; reg [3:0] q_ra = 0, q_wa = 0; reg [15:0] q_wd = 0; reg [7:0] q_t = 0;
        integer k = 0, m;
        wire rv, rdy, r0, w0; wire [15:0] rd, md, wd0; wire [7:0] rt; wire [3:0] ra0, wa0;
        ot_dc_mcp_port #(.AW(4), .DW(16), .TW(8), .IN_CYC(1), .OUT_CYC(1)) u (.ck(ck), .rst_n(rst_n), .req_v(v),
            .req_re(q_re), .req_we(q_we), .req_raddr(q_ra), .req_waddr(q_wa), .req_wdata(q_wd), .req_tag(q_t),
            .req_ready(rdy), .rsp_v(rv), .rsp_data(rd), .rsp_tag(rt), .m_r_ce(r0), .m_r_addr(ra0), .m_rd(md), .m_w_ce(w0),
            .m_w_addr(wa0), .m_wd(wd0), .err());
        tb_dc_slowmem u_m (.clk(ck), .r_ce_in(r0), .r_addr_in(ra0), .rd_out(md), .w_ce_in(w0), .w_addr_in(wa0), .wd_in(wd0));
        always @(negedge ck) if (rst_n) begin
            if (v) begin v = 0; k = k + 1; end
            if (k < N) begin v = 1; q_re = re_l[g][k]; q_we = we_l[g][k]; q_ra = ra_l[g][k]; q_wa = wa_l[g][k];
                q_wd = wd_l[g][k]; q_t = 8'(k); end
        end
        always @(posedge ck) if (rst_n && rv) begin ref_d[g][rn[g]] = rd; rn[g] = rn[g] + 1; end
        initial begin
            wait (rst_n); repeat (N * C * 3 + 40) @(negedge ck);
            if (rn[g] != nrd[g] || dn[g] != nrd[g]) bad = bad + 1;
            for (m = 0; m < nrd[g]; m = m + 1) if (dut_d[g][m] !== ref_d[g][m] || ^ref_d[g][m] === 1'bx) bad = bad + 1;
        end
    end
    always @(negedge ck) if (rst_n) begin
        if (b_v) begin di[b_t[7:5]] = di[b_t[7:5]] + 1; b_v = 0; end
        if (di[slot] < N) begin
            b_v = 1; b_re = re_l[slot][di[slot]]; b_we = we_l[slot][di[slot]]; b_ra = ra_l[slot][di[slot]];
            b_wa = wa_l[slot][di[slot]]; b_wd = wd_l[slot][di[slot]]; b_t = {3'(slot), 5'd0};
        end
    end
    always @(posedge ck) if (rst_n) begin
        cyc <= cyc + 1;
        if (b_v) begin nacc = nacc + 1; if (first < 0) first = cyc; last = cyc; end
        if (b_rv) begin dut_d[b_rt[7:5]][dn[b_rt[7:5]]] = b_rd; dn[b_rt[7:5]] = dn[b_rt[7:5]] + 1; end
    end
    // final memory per bank vs that chain's reference
    `define DC_MEMCMP(b) for (i = 0; i < 16; i = i + 1) if (u_dut.u_mac``b.u.mem[i] !== g_ref[b].u_m.mem[i]) bad = bad + 1;
    initial begin
        for (c = 0; c < C; c = c + 1) begin
            rn[c] = 0; dn[c] = 0; di[c] = 0; nrd[c] = 0;
            for (i = 0; i < N; i = i + 1) begin
                re_l[c][i] = ($urandom % 5) != 0; we_l[c][i] = ($urandom % 2) || !re_l[c][i];
                ra_l[c][i] = $urandom % 6; wa_l[c][i] = $urandom % 6; wd_l[c][i] = $urandom;
                if (re_l[c][i]) nrd[c] = nrd[c] + 1;
            end
        end
        repeat (4) @(negedge ck); rst_n = 1;
        repeat (N * C * 3 + 60) @(negedge ck);
        `DC_MEMCMP(0)
        `DC_MEMCMP(1)
        if (b_err !== 0 || nacc != N * C) bad = bad + 1;
        $display("%s bank C=%0d accesses=%0d in %0d clocks bad=%0d", bad ? "FAIL" : "PASS", C, nacc, last - first + 1, bad);
        $finish;
    end
endmodule
