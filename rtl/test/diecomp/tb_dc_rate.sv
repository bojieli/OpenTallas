`timescale 1ns/1ps
// Construct (b): a non-elastic k = 4 loop  addr reg -> memory core -> hard core WITHOUT enable -> parent reg -> addr reg
// (plus a read-modify-write of the same memory).  Reference: every clock, 1-cycle memory.  DUT: emitted rate-1/C phase,
// the memory ce = en, the enable-less core on the ICG clock, memory timing as the emitted SDC grants (C / C).
// Equality: loop state after active edge n == reference state after edge n, inputs consumed per ACTIVE edge.
module dc_tb_core (input wire ck, input wire rst_n, input wire [15:0] d, input wire [15:0] s, output reg [15:0] q);
    always @(posedge ck or negedge rst_n) if (!rst_n) q <= 16'h0001; else q <= (d + {s[8:0], s[15:9]}) ^ 16'h5a3c;
endmodule
module dc_tb_loop #(parameter integer BADREG = 0) (
    input wire ck, input wire gck, input wire rst_n, input wire en, input wire [15:0] x,
    output reg [15:0] acc,
    output wire r_ce, output reg [3:0] aq, input wire [15:0] rd,
    output wire w_ce, output reg [3:0] wq, output reg [15:0] wdq);
    wire [15:0] q;
    dc_tb_core u_core (.ck(gck), .rst_n(rst_n), .d(rd), .s(acc), .q(q));
    assign r_ce = en & rst_n, w_ce = en & rst_n;
    wire acc_en = (BADREG != 0) ? 1'b1 : en;            // mutant: one loop register left at full rate
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin aq <= '0; acc <= 16'h1234; wq <= '0; wdq <= '0; end
        else begin
            if (acc_en) acc <= q + (acc << 1) + x;
            if (en) begin aq <= acc[3:0] ^ q[7:4]; wq <= acc[7:4]; wdq <= acc ^ q; end
        end
endmodule
module tb;
    localparam integer N = 300;
    reg ck = 0; always #0.5 ck = ~ck;
    reg rst_n = 0;
    reg [15:0] stim [0:N+4], ref_s [0:N-1], dut_s [0:N-1];
    wire [15:0] a_acc, b_acc, a_rd, b_rd, a_wd, b_wd; wire [3:0] a_a, b_a, a_w, b_w; wire a_r, a_we, b_r, b_we, en, gck;
    integer an = 0, bn = 0, clk_n = 0, i, bad = 0, taken;
    dc_tb_loop u_ref (.ck(ck), .gck(ck), .rst_n(rst_n), .en(1'b1), .x(stim[an]), .acc(a_acc), .r_ce(a_r), .aq(a_a),
        .rd(a_rd), .w_ce(a_we), .wq(a_w), .wdq(a_wd));
    tb_dc_slowmem u_refmem (.clk(ck), .r_ce_in(a_r), .r_addr_in(a_a), .rd_out(a_rd), .w_ce_in(a_we), .w_addr_in(a_w), .wd_in(a_wd));
    `DC_DUT #(.MUT(`DC_MUT)) u_ph (.ck(ck), .rst_n(rst_n), .en(en), .gck(gck));
    // the consumer of the rate: it advances its input per active edge (mutant DC_BADCONS: per clock)
    wire [15:0] bx = `DC_BADCONS ? stim[(clk_n < N) ? clk_n : N] : stim[bn];
    dc_tb_loop #(.BADREG(`DC_BADREG)) u_loop (.ck(ck), .gck(gck), .rst_n(rst_n), .en(en), .x(bx), .acc(b_acc), .r_ce(b_r),
        .aq(b_a), .rd(b_rd), .w_ce(b_we), .wq(b_w), .wdq(b_wd));
    dc_tb_mac u_mac (.clk(ck), .r_ce_in(b_r), .r_addr_in(b_a), .rd_out(b_rd), .w_ce_in(b_we), .w_addr_in(b_w), .wd_in(b_wd));
    always @(posedge ck) if (rst_n) begin
        taken = (en === 1'b1);
        clk_n <= clk_n + 1;
        if (an < N) an <= an + 1;
        if (taken && bn < N) bn <= bn + 1;
        #0.2;
        if (an <= N && an > 0) ref_s[an-1] = a_acc;
        if (taken && bn > 0) dut_s[bn-1] = b_acc;
    end
    initial begin
        for (i = 0; i <= N + 4; i = i + 1) stim[i] = $urandom;
        repeat (4) @(negedge ck); rst_n = 1;
        repeat (N * 5 + 20) @(negedge ck);
        if (bn != N) bad = bad + 1;
        for (i = 0; i < N - 1; i = i + 1) if (dut_s[i] !== ref_s[i] || ^ref_s[i] === 1'bx) bad = bad + 1;
        $display("%s rate states=%0d active=%0d viol=%0d bad=%0d", bad ? "FAIL" : "PASS", N - 1, bn, u_mac.u.viol, bad);
        $finish;
    end
endmodule
