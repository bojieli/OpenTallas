`timescale 1ns/1ps
module tb #(parameter integer MUT = 0, parameter integer NBC = 1, parameter integer KPD = 1);
    reg clk = 0; always #5 clk = ~clk;
    reg rel_i = 0;
    reg [1:0] strap_hid = 2'b10;
    reg [1558:0] bc_t = 0; reg [15:0] bc_e = 0;
    reg [1558:0] bt [0:7]; reg [15:0] be [0:7];
    wire [33:0] g_res; wire [34:0] own_o;
    reg [33:0] rd [0:7];
    reg [33:0] kp_e1_0_i = 0, kp_e1_0_i_d = 0; wire [33:0] kp_e1_0_i_t = KPD ? kp_e1_0_i_d : kp_e1_0_i;
    reg [33:0] kp_e1_1_i = 0, kp_e1_1_i_d = 0; wire [33:0] kp_e1_1_i_t = KPD ? kp_e1_1_i_d : kp_e1_1_i;
    reg [33:0] kp_e3_0_i = 0, kp_e3_0_i_d = 0; wire [33:0] kp_e3_0_i_t = KPD ? kp_e3_0_i_d : kp_e3_0_i;
    reg [33:0] kp_e3_1_i = 0, kp_e3_1_i_d = 0; wire [33:0] kp_e3_1_i_t = KPD ? kp_e3_1_i_d : kp_e3_1_i;
    reg [33:0] kp_e5_0_i = 0, kp_e5_0_i_d = 0; wire [33:0] kp_e5_0_i_t = KPD ? kp_e5_0_i_d : kp_e5_0_i;
    reg [33:0] kp_e5_1_i = 0, kp_e5_1_i_d = 0; wire [33:0] kp_e5_1_i_t = KPD ? kp_e5_1_i_d : kp_e5_1_i;
    reg [33:0] kp_e7_0_i = 0, kp_e7_0_i_d = 0; wire [33:0] kp_e7_0_i_t = KPD ? kp_e7_0_i_d : kp_e7_0_i;
    reg [33:0] kp_e7_1_i = 0, kp_e7_1_i_d = 0; wire [33:0] kp_e7_1_i_t = KPD ? kp_e7_1_i_d : kp_e7_1_i;
    wire [232:0] fk_e1_0_o_g, fk_e1_0_o_t;
    wire [232:0] fk_e1_1_o_g, fk_e1_1_o_t;
    wire [232:0] fk_e3_0_o_g, fk_e3_0_o_t;
    wire [232:0] fk_e3_1_o_g, fk_e3_1_o_t;
    wire [232:0] fk_e5_0_o_g, fk_e5_0_o_t;
    wire [232:0] fk_e5_1_o_g, fk_e5_1_o_t;
    wire [232:0] fk_e7_0_o_g, fk_e7_0_o_t;
    wire [232:0] fk_e7_1_o_g, fk_e7_1_o_t;
    reg [1:0] a_ft0_i = 0, a_ft0_p = 0;
    wire [1:0] a_ft0_o;
    reg [48:0] a_ft2_i = 0, a_ft2_p = 0;
    wire [48:0] a_ft2_o;
    reg [15:0] a_ft5_i = 0, a_ft5_p = 0;
    wire [15:0] a_ft5_o;
    wire [1558:0] a_bt_o;
    wire [31:0] a_be_o;
    reg [1056:0] b_ft6_i = 0, b_ft6_p = 0;
    wire [1056:0] b_ft6_o;
    reg [34:0] b_r0_i = 0, b_r0_p = 0;
    wire [34:0] b_r0_o;
    reg [34:0] b_r1_i = 0, b_r1_p = 0;
    wire [34:0] b_r1_o;
    reg [1558:0] a_bt_p; reg [31:0] a_be_p; reg [15:0] be_other = 0;
    wire [1558:0] a_bt_i = (NBC == 0) ? bc_t : bt[NBC-1];
    wire [15:0] be_mine = (NBC == 0) ? bc_e : be[NBC-1];
    wire [31:0] a_be_i = {be_mine, be_other};
    kv3_hgcol_ec_gold g (.clk(clk), .rel_i(rel_i), .strap_hid(strap_hid), .g_bc_t(bc_t), .g_bc_e(bc_e), .g_res(g_res), .kp_e1_0_i(kp_e1_0_i), .kp_e1_1_i(kp_e1_1_i), .kp_e3_0_i(kp_e3_0_i), .kp_e3_1_i(kp_e3_1_i), .kp_e5_0_i(kp_e5_0_i), .kp_e5_1_i(kp_e5_1_i), .kp_e7_0_i(kp_e7_0_i), .kp_e7_1_i(kp_e7_1_i), .fk_e1_0_o(fk_e1_0_o_g), .fk_e1_1_o(fk_e1_1_o_g), .fk_e3_0_o(fk_e3_0_o_g), .fk_e3_1_o(fk_e3_1_o_g), .fk_e5_0_o(fk_e5_0_o_g), .fk_e5_1_o(fk_e5_1_o_g), .fk_e7_0_o(fk_e7_0_o_g), .fk_e7_1_o(fk_e7_1_o_g));
    kv3_hgcol_ec #(.MUT(MUT)) t (.clk(clk), .rel_i(rel_i), .strap_hid(strap_hid), .kp_e1_0_i(kp_e1_0_i_t), .kp_e1_1_i(kp_e1_1_i_t), .kp_e3_0_i(kp_e3_0_i_t), .kp_e3_1_i(kp_e3_1_i_t), .kp_e5_0_i(kp_e5_0_i_t), .kp_e5_1_i(kp_e5_1_i_t), .kp_e7_0_i(kp_e7_0_i_t), .kp_e7_1_i(kp_e7_1_i_t), .fk_e1_0_o(fk_e1_0_o_t), .fk_e1_1_o(fk_e1_1_o_t), .fk_e3_0_o(fk_e3_0_o_t), .fk_e3_1_o(fk_e3_1_o_t), .fk_e5_0_o(fk_e5_0_o_t), .fk_e5_1_o(fk_e5_1_o_t), .fk_e7_0_o(fk_e7_0_o_t), .fk_e7_1_o(fk_e7_1_o_t), .a_ft0_i(a_ft0_i), .a_ft0_o(a_ft0_o), .a_ft2_i(a_ft2_i), .a_ft2_o(a_ft2_o), .a_ft5_i(a_ft5_i), .a_ft5_o(a_ft5_o), .a_bt_i(a_bt_i), .a_bt_o(a_bt_o), .a_be0_i(a_be_i[15:0]), .a_be1_i(a_be_i[31:16]), .a_be0_o(a_be_o[15:0]), .a_be1_o(a_be_o[31:16]), .b_ft6_i(b_ft6_i), .b_ft6_o(b_ft6_o), .b_r0_i(b_r0_i), .b_r0_o(b_r0_o), .b_r1_i(b_r1_i), .b_r1_o(b_r1_o));
    assign own_o = b_r1_o;
    integer cyc = 0, err = 0, rerr = 0, terr = 0, i, nz = 0, rnz = 0, k;
    always @(posedge clk) begin
        bt[0] <= bc_t; be[0] <= bc_e; for (k = 1; k < 8; k = k + 1) begin bt[k] <= bt[k-1]; be[k] <= be[k-1]; end
        rd[0] <= own_o[33:0]; for (k = 1; k < 8; k = k + 1) rd[k] <= rd[k-1];
        kp_e1_0_i_d <= kp_e1_0_i;
        kp_e1_1_i_d <= kp_e1_1_i;
        kp_e3_0_i_d <= kp_e3_0_i;
        kp_e3_1_i_d <= kp_e3_1_i;
        kp_e5_0_i_d <= kp_e5_0_i;
        kp_e5_1_i_d <= kp_e5_1_i;
        kp_e7_0_i_d <= kp_e7_0_i;
        kp_e7_1_i_d <= kp_e7_1_i;
        a_bt_p <= a_bt_i; a_be_p <= a_be_i;
        a_ft0_p <= a_ft0_i;
        a_ft2_p <= a_ft2_i;
        a_ft5_p <= a_ft5_i;
        b_ft6_p <= b_ft6_i;
        b_r0_p <= b_r0_i;
    end
    task rnd; begin
        for (i = 0; i < 1559; i = i + 1) bc_t[i] = $urandom;
        bc_e = $urandom; be_other = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e1_0_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e1_1_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e3_0_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e3_1_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e5_0_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e5_1_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e7_0_i[i] = $urandom;
        for (i = 0; i < 34; i = i + 1) kp_e7_1_i[i] = $urandom;
        for (i = 0; i < 2; i = i + 1) a_ft0_i[i] = $urandom;
        for (i = 0; i < 49; i = i + 1) a_ft2_i[i] = $urandom;
        for (i = 0; i < 16; i = i + 1) a_ft5_i[i] = $urandom;
        for (i = 0; i < 1057; i = i + 1) b_ft6_i[i] = $urandom;
        for (i = 0; i < 35; i = i + 1) b_r0_i[i] = $urandom;
        for (i = 0; i < 35; i = i + 1) b_r1_i[i] = $urandom;
    end endtask
    always @(negedge clk) begin
        cyc = cyc + 1; rnd; if (cyc == 5) rel_i = 1;
        if (cyc > 60) begin
            if (fk_e1_0_o_g !== fk_e1_0_o_t) err = err + 1; if (|fk_e1_0_o_t === 1'b1) nz = nz + 1;
            if (fk_e1_1_o_g !== fk_e1_1_o_t) err = err + 1; if (|fk_e1_1_o_t === 1'b1) nz = nz + 1;
            if (fk_e3_0_o_g !== fk_e3_0_o_t) err = err + 1; if (|fk_e3_0_o_t === 1'b1) nz = nz + 1;
            if (fk_e3_1_o_g !== fk_e3_1_o_t) err = err + 1; if (|fk_e3_1_o_t === 1'b1) nz = nz + 1;
            if (fk_e5_0_o_g !== fk_e5_0_o_t) err = err + 1; if (|fk_e5_0_o_t === 1'b1) nz = nz + 1;
            if (fk_e5_1_o_g !== fk_e5_1_o_t) err = err + 1; if (|fk_e5_1_o_t === 1'b1) nz = nz + 1;
            if (fk_e7_0_o_g !== fk_e7_0_o_t) err = err + 1; if (|fk_e7_0_o_t === 1'b1) nz = nz + 1;
            if (fk_e7_1_o_g !== fk_e7_1_o_t) err = err + 1; if (|fk_e7_1_o_t === 1'b1) nz = nz + 1;
            if (g_res !== own_o[33:0]) rerr = rerr + 1; if (|g_res === 1'b1) rnz = rnz + 1;
        end
    end
    always @(posedge clk) begin #2; if (cyc > 60) begin
        if (a_bt_o !== a_bt_p || a_be_o !== a_be_p) terr = terr + 1;
        if (a_ft0_o !== a_ft0_p) terr = terr + 1;
        if (a_ft2_o !== a_ft2_p) terr = terr + 1;
        if (a_ft5_o !== a_ft5_p) terr = terr + 1;
        if (b_ft6_o !== b_ft6_p) terr = terr + 1;
        if (b_r0_o !== b_r0_p) terr = terr + 1;
    end end
    initial begin repeat (600) @(posedge clk); $display("KV3_HGCOL_EC MUT=%0d NBC=%0d KPD=%0d front_mismatch=%0d result_mismatch=%0d thru=%0d nonzero=%0d/%0d %s", MUT, NBC, KPD, err, rerr, terr, nz, rnz, (err == 0 && rerr == 0 && terr == 0 && nz > 100 && rnz > 100) ? "PASS" : "FAIL"); $finish; end
endmodule
