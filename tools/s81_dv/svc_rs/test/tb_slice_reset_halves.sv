`timescale 1ns/1ps
// The slice reset through both halves of a split service slice, with the kit's own cells (ot_dp_st, ot_hdc_v41x_kreg, the reset cell):
//   main half: rinv -> PC faces (direct) and bit 1681 of o_attn_i0_p -> N1 stages -> second half: resets of rs core / softmax, u_rs0, u_rn
//   u_rs0 -> bit 827 of o_attn_o0_p -> N2 stages -> main half: u_rn_e -> attention engine
// The bus stages have NO reset on their data (ot_dp_st resets only eq), so the second half follows by clock edges.
module tb;
    parameter integer N1 = 2, N2 = 2;
    reg ck = 0, rst_n = 1'bx; always #0.4165 ck = ~ck;
    wire y; `CELL u_rinv (.A(rst_n), .Y(y));
    wire [N1:0] f; wire [N2:0] b; assign f[0] = y;
    wire rs0, rn, rn_e; assign b[0] = rs0;
    genvar g;
    generate for (g = 0; g < N1; g = g + 1) begin : F ot_dp_st #(.W(1)) u (.clk(ck), .rst_n(rst_n), .d(f[g]), .ea(rst_n), .q(f[g+1]), .eq()); end
             for (g = 0; g < N2; g = g + 1) begin : B ot_dp_st #(.W(1)) u (.clk(ck), .rst_n(rst_n), .d(b[g]), .ea(rst_n), .q(b[g+1]), .eq()); end endgenerate
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rs0  (.clk(ck), .rst_n(f[N1]), .d(1'b1), .q(rs0));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn   (.clk(ck), .rst_n(f[N1]), .d(rs0), .q(rn));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn_e (.clk(ck), .rst_n(b[N2]), .d(1'b1), .q(rn_e));
    integer t, i, a[0:4], r[0:4], glitch = 0; reg [4:0] s, p; reg run = 0;
    wire [4:0] w = {rn_e, rn, rs0, f[N1], y};
    integer k; always @(w) if (run && ^w !== 1'bx) for (k = 0; k < 5; k = k + 1) if (p[k] !== 1'bx && w[k] !== p[k]) begin glitch = glitch + 1; p[k] = w[k]; end else p[k] = w[k];
    task edges(input reg want, output integer o0, o1, o2, o3, o4); begin
        o0=-1;o1=-1;o2=-1;o3=-1;o4=-1;
        for (t = 0; t < 40; t = t + 1) begin #0.01;
            if (y===want && o0<0) o0=t; if (f[N1]===want && o1<0) o1=t; if (rs0===want && o2<0) o2=t; if (rn===want && o3<0) o3=t; if (rn_e===want && o4<0) o4=t;
            @(posedge ck); end end endtask
    integer c, x0,x1,x2,x3,x4, ok = 1;
    initial begin
        for (c = 0; c < 2; c = c + 1) begin                 // 0: power-on from X, 1: reset while running
            @(posedge ck); #0.1 rst_n = 0; edges(0, x0,x1,x2,x3,x4);
            $display("%s N1=%0d N2=%0d %s INTO  reset, clocks: PC faces %0d, second half %0d, rs0 %0d, rs core %0d, engine %0d", `NAME, N1, N2, c ? "running " : "power-on", x0,x1,x2,x3,x4);
            if (x0<0||x1<0||x2<0||x3<0||x4<0) ok = 0;
            @(posedge ck); #0.05 p = w; glitch = 0; run = 1; #0.05 rst_n = 1; edges(1, x0,x1,x2,x3,x4);
            $display("%s N1=%0d N2=%0d %s OUT OF reset, clocks: PC faces %0d, second half %0d, rs0 %0d, rs core %0d, engine %0d; edges seen %0d of 5", `NAME, N1, N2, c ? "running " : "power-on", x0,x1,x2,x3,x4, glitch);
            if (x0<0||x1<0||x2<0||x3<0||x4<0||glitch!=5) ok = 0; run = 0;
        end
        $display("%s N1=%0d N2=%0d %s", `NAME, N1, N2, ok ? "PASS" : "FAIL"); $finish;
    end
endmodule
