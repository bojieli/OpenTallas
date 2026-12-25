`timescale 1ns/1ps
module tb #(parameter integer MUT = 0, parameter integer KD = 1);
    reg clk = 0; always #5 clk = ~clk;
    reg rel_i = 0;
    reg [232:0] fk_e1_0_i = 0;
    reg [232:0] fk_e1_1_i = 0;
    reg [232:0] fk_e3_0_i = 0;
    reg [232:0] fk_e3_1_i = 0;
    reg [232:0] fk_e5_0_i = 0;
    reg [232:0] fk_e5_1_i = 0;
    reg [232:0] fk_e7_0_i = 0;
    reg [232:0] fk_e7_1_i = 0;
    wire [33:0] kp_e1_0_o_g, kp_e1_0_o_t, kp_e1_0_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e1_0_o (.clk(clk), .kp_i(kp_e1_0_o_c[31:0]), .kpv_i(kp_e1_0_o_c[32]), .gf_i(kp_e1_0_o_c[33]), .kp_o(kp_e1_0_o_t[31:0]), .kpv_o(kp_e1_0_o_t[32]), .gf_o(kp_e1_0_o_t[33]));
    wire [33:0] kp_e1_1_o_g, kp_e1_1_o_t, kp_e1_1_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e1_1_o (.clk(clk), .kp_i(kp_e1_1_o_c[31:0]), .kpv_i(kp_e1_1_o_c[32]), .gf_i(kp_e1_1_o_c[33]), .kp_o(kp_e1_1_o_t[31:0]), .kpv_o(kp_e1_1_o_t[32]), .gf_o(kp_e1_1_o_t[33]));
    wire [33:0] kp_e3_0_o_g, kp_e3_0_o_t, kp_e3_0_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e3_0_o (.clk(clk), .kp_i(kp_e3_0_o_c[31:0]), .kpv_i(kp_e3_0_o_c[32]), .gf_i(kp_e3_0_o_c[33]), .kp_o(kp_e3_0_o_t[31:0]), .kpv_o(kp_e3_0_o_t[32]), .gf_o(kp_e3_0_o_t[33]));
    wire [33:0] kp_e3_1_o_g, kp_e3_1_o_t, kp_e3_1_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e3_1_o (.clk(clk), .kp_i(kp_e3_1_o_c[31:0]), .kpv_i(kp_e3_1_o_c[32]), .gf_i(kp_e3_1_o_c[33]), .kp_o(kp_e3_1_o_t[31:0]), .kpv_o(kp_e3_1_o_t[32]), .gf_o(kp_e3_1_o_t[33]));
    wire [33:0] kp_e5_0_o_g, kp_e5_0_o_t, kp_e5_0_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e5_0_o (.clk(clk), .kp_i(kp_e5_0_o_c[31:0]), .kpv_i(kp_e5_0_o_c[32]), .gf_i(kp_e5_0_o_c[33]), .kp_o(kp_e5_0_o_t[31:0]), .kpv_o(kp_e5_0_o_t[32]), .gf_o(kp_e5_0_o_t[33]));
    wire [33:0] kp_e5_1_o_g, kp_e5_1_o_t, kp_e5_1_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e5_1_o (.clk(clk), .kp_i(kp_e5_1_o_c[31:0]), .kpv_i(kp_e5_1_o_c[32]), .gf_i(kp_e5_1_o_c[33]), .kp_o(kp_e5_1_o_t[31:0]), .kpv_o(kp_e5_1_o_t[32]), .gf_o(kp_e5_1_o_t[33]));
    wire [33:0] kp_e7_0_o_g, kp_e7_0_o_t, kp_e7_0_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e7_0_o (.clk(clk), .kp_i(kp_e7_0_o_c[31:0]), .kpv_i(kp_e7_0_o_c[32]), .gf_i(kp_e7_0_o_c[33]), .kp_o(kp_e7_0_o_t[31:0]), .kpv_o(kp_e7_0_o_t[32]), .gf_o(kp_e7_0_o_t[33]));
    wire [33:0] kp_e7_1_o_g, kp_e7_1_o_t, kp_e7_1_o_c;
    ot_qkh_head_kst_native #(.D(KD)) k_kp_e7_1_o (.clk(clk), .kp_i(kp_e7_1_o_c[31:0]), .kpv_i(kp_e7_1_o_c[32]), .gf_i(kp_e7_1_o_c[33]), .kp_o(kp_e7_1_o_t[31:0]), .kpv_o(kp_e7_1_o_t[32]), .gf_o(kp_e7_1_o_t[33]));
    reg [1:0] a_ft0_i = 0, a_ft0_p = 0;
    wire [1:0] a_ft0_o;
    reg [48:0] a_ft2_i = 0, a_ft2_p = 0;
    wire [48:0] a_ft2_o;
    reg [15:0] a_ft5_i = 0, a_ft5_p = 0;
    wire [15:0] a_ft5_o;
    reg [1558:0] a_bt_i = 0, a_bt_p = 0;
    wire [1558:0] a_bt_o;
    reg [31:0] a_be_i = 0, a_be_p = 0;
    wire [31:0] a_be_o;
    reg [1056:0] b_ft6_i = 0, b_ft6_p = 0;
    wire [1056:0] b_ft6_o;
    reg [34:0] b_r0_i = 0, b_r0_p = 0;
    wire [34:0] b_r0_o;
    reg [34:0] b_r1_i = 0, b_r1_p = 0;
    wire [34:0] b_r1_o;
    hgcol_o_gold g (.clk(clk), .rel_i(rel_i),.fk_e1_0_i(fk_e1_0_i),.fk_e1_1_i(fk_e1_1_i),.fk_e3_0_i(fk_e3_0_i),.fk_e3_1_i(fk_e3_1_i),.fk_e5_0_i(fk_e5_0_i),.fk_e5_1_i(fk_e5_1_i),.fk_e7_0_i(fk_e7_0_i),.fk_e7_1_i(fk_e7_1_i),.kp_e1_0_o(kp_e1_0_o_g),.kp_e1_1_o(kp_e1_1_o_g),.kp_e3_0_o(kp_e3_0_o_g),.kp_e3_1_o(kp_e3_1_o_g),.kp_e5_0_o(kp_e5_0_o_g),.kp_e5_1_o(kp_e5_1_o_g),.kp_e7_0_o(kp_e7_0_o_g),.kp_e7_1_o(kp_e7_1_o_g));
    kv3_hgcol_o #(.MUT(MUT)) t (.clk(clk), .rel_i(rel_i),.fk_e1_0_i(fk_e1_0_i),.fk_e1_1_i(fk_e1_1_i),.fk_e3_0_i(fk_e3_0_i),.fk_e3_1_i(fk_e3_1_i),.fk_e5_0_i(fk_e5_0_i),.fk_e5_1_i(fk_e5_1_i),.fk_e7_0_i(fk_e7_0_i),.fk_e7_1_i(fk_e7_1_i),.kp_e1_0_o(kp_e1_0_o_c),.kp_e1_1_o(kp_e1_1_o_c),.kp_e3_0_o(kp_e3_0_o_c),.kp_e3_1_o(kp_e3_1_o_c),.kp_e5_0_o(kp_e5_0_o_c),.kp_e5_1_o(kp_e5_1_o_c),.kp_e7_0_o(kp_e7_0_o_c),.kp_e7_1_o(kp_e7_1_o_c),.a_ft0_i(a_ft0_i), .a_ft0_o(a_ft0_o),.a_ft2_i(a_ft2_i), .a_ft2_o(a_ft2_o),.a_ft5_i(a_ft5_i), .a_ft5_o(a_ft5_o),.a_bt_i(a_bt_i), .a_bt_o(a_bt_o),.a_be_i(a_be_i), .a_be_o(a_be_o),.b_ft6_i(b_ft6_i), .b_ft6_o(b_ft6_o),.b_r0_i(b_r0_i), .b_r0_o(b_r0_o),.b_r1_i(b_r1_i), .b_r1_o(b_r1_o));
    always @(posedge clk) a_ft0_p <= a_ft0_i;
    always @(posedge clk) a_ft2_p <= a_ft2_i;
    always @(posedge clk) a_ft5_p <= a_ft5_i;
    always @(posedge clk) a_bt_p <= a_bt_i;
    always @(posedge clk) a_be_p <= a_be_i;
    always @(posedge clk) b_ft6_p <= b_ft6_i;
    always @(posedge clk) b_r0_p <= b_r0_i;
    always @(posedge clk) b_r1_p <= b_r1_i;
    integer cyc = 0, err = 0, terr = 0, i, nz = 0;
    task rnd; begin
        for (i = 0; i < 233; i = i + 1) fk_e1_0_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e1_1_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e3_0_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e3_1_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e5_0_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e5_1_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e7_0_i[i] = $urandom;
        for (i = 0; i < 233; i = i + 1) fk_e7_1_i[i] = $urandom;
        for (i = 0; i < 2; i = i + 1) a_ft0_i[i] = $urandom;
        for (i = 0; i < 49; i = i + 1) a_ft2_i[i] = $urandom;
        for (i = 0; i < 16; i = i + 1) a_ft5_i[i] = $urandom;
        for (i = 0; i < 1559; i = i + 1) a_bt_i[i] = $urandom;
        for (i = 0; i < 32; i = i + 1) a_be_i[i] = $urandom;
        for (i = 0; i < 1057; i = i + 1) b_ft6_i[i] = $urandom;
        for (i = 0; i < 35; i = i + 1) b_r0_i[i] = $urandom;
        for (i = 0; i < 35; i = i + 1) b_r1_i[i] = $urandom;
    end endtask
    always @(negedge clk) begin
        cyc = cyc + 1; rnd; if (cyc == 5) rel_i = 1;
        if (cyc > 20) begin
            if (kp_e1_0_o_g !== kp_e1_0_o_t) err = err + 1; if (kp_e1_0_o_t != 0) nz = nz + 1;
            if (kp_e1_1_o_g !== kp_e1_1_o_t) err = err + 1; if (kp_e1_1_o_t != 0) nz = nz + 1;
            if (kp_e3_0_o_g !== kp_e3_0_o_t) err = err + 1; if (kp_e3_0_o_t != 0) nz = nz + 1;
            if (kp_e3_1_o_g !== kp_e3_1_o_t) err = err + 1; if (kp_e3_1_o_t != 0) nz = nz + 1;
            if (kp_e5_0_o_g !== kp_e5_0_o_t) err = err + 1; if (kp_e5_0_o_t != 0) nz = nz + 1;
            if (kp_e5_1_o_g !== kp_e5_1_o_t) err = err + 1; if (kp_e5_1_o_t != 0) nz = nz + 1;
            if (kp_e7_0_o_g !== kp_e7_0_o_t) err = err + 1; if (kp_e7_0_o_t != 0) nz = nz + 1;
            if (kp_e7_1_o_g !== kp_e7_1_o_t) err = err + 1; if (kp_e7_1_o_t != 0) nz = nz + 1;
        end
    end
    always @(posedge clk) begin #2; if (cyc > 20) begin
        if (a_ft0_o !== a_ft0_p) terr = terr + 1;
        if (a_ft2_o !== a_ft2_p) terr = terr + 1;
        if (a_ft5_o !== a_ft5_p) terr = terr + 1;
        if (a_bt_o !== a_bt_p) terr = terr + 1;
        if (a_be_o !== a_be_p) terr = terr + 1;
        if (b_ft6_o !== b_ft6_p) terr = terr + 1;
        if (b_r0_o !== b_r0_p) terr = terr + 1;
        if (b_r1_o !== b_r1_p) terr = terr + 1;
    end end
    initial begin repeat (2000) @(posedge clk); $display("HGCOL_O KD=%0d MUT=%0d cycles=%0d mismatches=%0d thru=%0d nonzero=%0d %s", KD, MUT, cyc, err, terr, nz, (err == 0 && terr == 0 && nz > 1000) ? "PASS" : "FAIL"); $finish; end
endmodule
