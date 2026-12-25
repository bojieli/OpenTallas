`timescale 1ps/1ps
// Bench-only replacement of the die tile macro qfd_tile_nk_rp2_romleaf_rr (same port list).  Face registers as
// qfd_tile_nk_rp2_45 (RPH 3, REGROOT 3) / rtl/test/tb_q3h_tile_face.sv: tap_q, reset_q, n_a_q/n_b_q, t_out_q, mis_q/fy_q,
// n_y_q, REAL node leaf ot_qwen_tile_node.  The matrix engine is a beat generator: TLD edges after the captured go it
// presents a pseudo-random FP32 partial (instance-, beat- and seed-dependent).  Every face event is logged for check.py.
module qfd_tile_nk_rp2_romleaf_rr #(
    parameter integer G4_ROOTS = 1,
    parameter integer REGROOT_MODE = 3,
    parameter integer ROM_TILE = -1
) (
    input  wire ck, ck_rp0, ck_rp1, ck_rp2, ck_rp3, ck_rp4, ck_rp5, ck_rp6, ck_rp7, ck_rp8, ck_rp9,
    input  wire ck_tx0, ck_tx1, ck_tx2, ck_tx3, ck_tx4, ck_tx5, ck_tx6, ck_tx7,
    input  wire ck_rsw, ck_rnw, ck_dw, ck_de, ck_rs, ck_rn, ck_fa0, ck_fa1, ck_fa2, ck_fa3, ck_fa4,
    input  wire ck_lsl0, ck_lsl1, ck_lsl2, ck_lsl3, ck_lsl4, ck_lsl5, ck_lsl6, ck_lsl7, ck_node,
    input  wire         rst_n,
    input  wire [15:0]  tile_id,
    output wire         tie_hi,
    output wire         tie_lo,
    input  wire [507:0] tap,
    output wire [513:0] t_out,
    input  wire [513:0] n_a,
    input  wire [513:0] n_b,
    output wire [513:0] n_y
);
    localparam integer TLD = 5;
    assign tie_hi = 1'b1; assign tie_lo = 1'b0;
    reg [507:0] tap_q; reg reset_q;
    always @(posedge ck_fa4) begin tap_q <= tap; reset_q <= rst_n; end
    reg [63:0] h; integer seed;
    initial begin : mkh
        string s; integer i;
        s = $sformatf("%m"); h = 64'hcbf29ce484222325;
        for (i = 0; i < s.len(); i = i + 1) h = (h ^ {56'd0, s.getc(i)}) * 64'h100000001b3;
        if (!$value$plusargs("SEED=%d", seed)) seed = 1;
    end
    function automatic [31:0] rnd(input integer beat, input integer lane);
        reg [63:0] x;
        x = h ^ (64'(seed) * 64'h9E3779B97F4A7C15) ^ (64'(beat) << 8) ^ 64'(lane);
        x = x ^ (x >> 30); x = x * 64'hBF58476D1CE4E5B9;
        x = x ^ (x >> 27); x = x * 64'h94D049BB133111EB;
        x = x ^ (x >> 31);
        rnd = {x[63], 8'(120 + (x[39:32] % 14)), x[22:0]};
    endfunction
    reg [TLD-2:0] gd = 0; integer bop = 0; reg [511:0] td = 0; reg tvd = 0;
    integer l;
    always @(posedge ck) begin
        gd <= {gd, reset_q === 1'b1 && tap_q[0] === 1'b1};
        tvd <= gd[TLD-2];
        if (gd[TLD-2]) begin
            for (l = 0; l < 16; l = l + 1) td[32*l +: 32] <= rnd(bop, l);
            bop <= bop + 1;
        end else td <= 512'd0;
    end
    wire [511:0] to, ny; wire tv, nvy, nf;
    reg [513:0] n_a_q, n_b_q;
    always @(posedge ck_fa0) n_a_q <= n_a;
    always @(posedge ck_fa1) n_b_q <= n_b;
    ot_qwen_tile_node u_node (.clk(ck_node), .rst_n(reset_q), .a(n_a_q[511:0]), .b(n_b_q[511:0]), .va(n_a_q[512]),
                              .y(ny), .vy(nvy), .fault(nf), .t_d(td), .t_vd(tvd), .t_out(to), .t_vout(tv));
    reg [513:0] t_out_q;
    always @(posedge ck_fa2) begin
        t_out_q[511:0] <= to;
        t_out_q[513:512] <= reset_q ? {nf, tv} : 2'd0;
    end
    assign t_out = t_out_q;
    reg fy_q, mis_q;
    always @(posedge ck_fa3)
        if (!reset_q) begin fy_q <= 1'b0; mis_q <= 1'b0; end
        else begin
            mis_q <= mis_q | (n_a_q[512] ^ n_b_q[512]);
            fy_q  <= n_a_q[513] | n_b_q[513] | mis_q;
        end
    reg [513:0] n_y_q;
    always @(posedge ck_fa3) begin
        n_y_q[511:0] <= ny;
        n_y_q[513:512] <= reset_q ? {fy_q, nvy} : 2'd0;
    end
    assign n_y = n_y_q;
    // ---- log (sampled on the falling edge: values registered at the preceding rising edge, $time - T/2) ----
    reg misl = 0, fl = 0, rl = 0;
    always @(negedge ck) begin
        if (reset_q === 1'b1 && !rl) begin $display("RST %m %0d", $time); rl = 1; end
        if (reset_q !== 1'b1 && rl) begin $display("RSTDROP %m %0d", $time); rl = 0; end
        if (reset_q === 1'b1) begin
            if (tap_q[0] !== 1'b0) $display("GO %m %0d %b %h", $time, tap_q[0], tap_q[379:1]);
            if (tvd) $display("PART %m %0d %0d %h", $time, bop - 1, td);
            if (n_a_q[512] !== 1'b0) $display("LEGA %m %0d %b %h", $time, n_a_q[512], n_a_q[511:0]);
            if (n_b_q[512] !== 1'b0) $display("LEGB %m %0d %b %h", $time, n_b_q[512], n_b_q[511:0]);
            if (n_y_q[512] !== 1'b0) $display("NY %m %0d %b %b %h", $time, n_y_q[512], n_y_q[513], n_y_q[511:0]);
            if (mis_q !== 1'b0 && !misl) begin $display("MIS %m %0d %b", $time, mis_q); misl = 1; end
            if (n_y_q[513] !== 1'b0 && !fl) begin $display("NYF %m %0d %b", $time, n_y_q[513]); fl = 1; end
        end
    end
    final $display("END %m mis=%b fault=%b ny_fault=%b beats=%0d", mis_q, fy_q, n_y_q[513], bop);
endmodule
