`timescale 1ns/1ps
// Construct (a): emitted C-cycle wrapper `DC_DUT against the 1-cycle reference on the same request list.
// Same read responses (tag, data) in order, same final memory, constant extra latency IN + OUT - 2, err = 0.
module tb;
    localparam integer N = 400;
    reg ck = 0; always #0.5 ck = ~ck;
    reg rst_n = 0;
    reg re_l [0:N-1], we_l [0:N-1]; reg [3:0] ra_l [0:N-1], wa_l [0:N-1]; reg [15:0] wd_l [0:N-1];
    reg [15:0] ref_d [0:N-1], dut_d [0:N-1]; reg [7:0] ref_t [0:N-1], dut_t [0:N-1];
    integer ref_lat [0:N-1], dut_lat [0:N-1], ref_acc [0:N-1], dut_acc [0:N-1], ref_ri [0:N-1], dut_ri [0:N-1];
    integer cyc = 0; always @(posedge ck) cyc <= cyc + 1;
    reg a_v = 0, b_v = 0; integer ai = 0, bi = 0, an = 0, bn = 0, nrd = 0, ari = 0, bri = 0;
    wire a_rdy, b_rdy, a_rv, b_rv, a_err, b_err; wire [15:0] a_rd, b_rd; wire [7:0] a_rt, b_rt;
    wire r0, w0; wire [3:0] ra0, wa0; wire [15:0] rd0, wd0;
    ot_dc_mcp_port #(.AW(4), .DW(16), .TW(8), .IN_CYC(1), .OUT_CYC(1)) u_ref (.ck(ck), .rst_n(rst_n), .req_v(a_v),
        .req_re(re_l[ai]), .req_we(we_l[ai]), .req_raddr(ra_l[ai]), .req_waddr(wa_l[ai]), .req_wdata(wd_l[ai]),
        .req_tag(8'(ai)), .req_ready(a_rdy), .rsp_v(a_rv), .rsp_data(a_rd), .rsp_tag(a_rt), .m_r_ce(r0), .m_r_addr(ra0),
        .m_rd(rd0), .m_w_ce(w0), .m_w_addr(wa0), .m_wd(wd0), .err(a_err));
    tb_dc_slowmem u_refmem (.clk(ck), .r_ce_in(r0), .r_addr_in(ra0), .rd_out(rd0), .w_ce_in(w0), .w_addr_in(wa0), .wd_in(wd0));
    `DC_DUT #(.MUT(`DC_MUT)) u_dut (.ck(ck), .rst_n(rst_n), .req_v(b_v), .req_re(re_l[bi]), .req_we(we_l[bi]),
        .req_raddr(ra_l[bi]), .req_waddr(wa_l[bi]), .req_wdata(wd_l[bi]), .req_tag(8'(bi)), .req_ready(b_rdy),
        .rsp_v(b_rv), .rsp_data(b_rd), .rsp_tag(b_rt), .err(b_err));
    // drivers: present the next request when ready (3 of 4 cycles)
    integer i, bad = 0, seed = 7, ga = 0, gb = 0;
    always @(negedge ck) if (rst_n) begin
        if (a_v) begin a_v = 0; ai = ai + 1; end
        if (b_v) begin b_v = 0; bi = bi + 1; end
        if (ai < N && a_rdy && ($urandom % 4) != 0) a_v = 1;
        if (bi < N && b_rdy && ($urandom % 4) != 0) b_v = 1;
        if (ai >= N) ai = N; if (bi >= N) bi = N;
    end
    always @(posedge ck) if (rst_n) begin
        if (a_v && re_l[ai]) begin ref_acc[an] = cyc; an = an + 1; end
        if (b_v && re_l[bi]) begin dut_acc[bn] = cyc; bn = bn + 1; end
        if (a_rv) begin ref_d[ari] = a_rd; ref_t[ari] = a_rt; ref_lat[ari] = cyc - ref_acc[ari]; ari = ari + 1; end
        if (b_rv) begin dut_d[bri] = b_rd; dut_t[bri] = b_rt; dut_lat[bri] = cyc - dut_acc[bri]; bri = bri + 1; end
    end
    initial begin
        for (i = 0; i < N; i = i + 1) begin
            re_l[i] = ($urandom % 5) != 0; we_l[i] = ($urandom % 2) || !re_l[i];
            ra_l[i] = $urandom % 6; wa_l[i] = $urandom % 6; wd_l[i] = $urandom;
            if (re_l[i]) nrd = nrd + 1;
        end
        repeat (4) @(negedge ck); rst_n = 1;
        repeat (N * 12 + 50) @(negedge ck);
        if (ai != N || bi != N) begin bad = bad + 1; $display("not all issued %0d %0d", ai, bi); end
        if (ari != nrd || bri != nrd) begin bad = bad + 1; $display("responses ref %0d dut %0d want %0d", ari, bri, nrd); end
        for (i = 0; i < nrd; i = i + 1) begin
            if (dut_d[i] !== ref_d[i] || dut_t[i] !== ref_t[i] || ^ref_d[i] === 1'bx) bad = bad + 1;
            if (dut_lat[i] - ref_lat[i] != `DC_LAG) bad = bad + 1;
        end
        for (i = 0; i < 16; i = i + 1) if (u_dut.u_mac.u.mem[i] !== u_refmem.mem[i]) bad = bad + 1;
        if (a_err !== 0 || b_err !== 0 || u_refmem.viol != 0 || u_dut.u_mac.u.viol != 0) bad = bad + 1;
        $display("%s mcp reads=%0d lag=%0d dut_lat0=%0d viol=%0d bad=%0d", bad ? "FAIL" : "PASS", nrd,
                 `DC_LAG, dut_lat[0], u_dut.u_mac.u.viol, bad);
        $finish;
    end
endmodule
