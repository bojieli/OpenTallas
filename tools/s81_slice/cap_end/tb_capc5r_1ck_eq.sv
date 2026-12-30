`timescale 1ns/1ps
// Lockstep of ot_s81sl_capc5r, connected as the current slices connect u_cap (five clock ports, here all one clock),
// against the one-clock wrapper ot_s81sl_capc5r_1ck. Stimulus as tb_capc5r_end_eq: lanes come from the die return chain
// (dsfd_node_NNfu -> dsfd_rstg -> dsfd_cfifo_crs) driven by a cap_model.py vector stream. Every output and the root's
// fcause are compared every edge.
// Lane words are launched on the golden calendar's advance, so the all-lane real streams run without a fault. Premise, NOT proved here: a slice's five ck_CAP_* clocks are one logical clock.
//   +DIR +T   -GNL=3 | 6 | 8 live lanes (3 and 6 are the row-end ties of the _w3 / _e6 slices)
//   -GCMUT: 0 none (must PASS). Wrong-input controls on the wrapper side only (each must give mismatches):
//   1 one rt_w data bit inverted; 2 wrapper MUT=2 (landing read off by one); 3 rt_e tied 0; 4 cfg_v tied 0;
//   5 cfg_d inverted; 6 one clock edge in 97 dropped; 7 rst_n_rs held in reset.
module tb_capc5r_1ck_eq #(parameter integer NL = 8, parameter integer CMUT = 0);
    reg clk = 0, rst_n = 0;
    always #0.5 clk = ~clk;
    integer cyc = 0;
    always @(posedge clk) cyc <= cyc + 1;
    reg [65:0] lw [0:7];
    reg cfg_v; reg [159:0] cfg_d;
    wire [559:0] rtf, rt;
    genvar gl;
    generate for (gl = 0; gl < 8; gl = gl + 1) begin : g_col
        wire [65:0] no, so; wire fo; wire [69:0] rd; wire [14:0] cc; wire [282:0] xa; wire [265:0] xb; wire [535:0] x2;
        wire rs;
        dsfd_node_NNfu u_node (.a(lw[gl]), .b(66'd0), .clk(clk), .fi(1'b0), .fo(fo), .o(no), .rst_n(rst_n));
        dsfd_rstg u_stg (.ck(clk), .i(no), .o(so), .rs(rst_n));
        dsfd_cfifo_crs u_cf (.cc(cc), .cr(clk), .cr_s(clk), .rd(rd), .ri(so), .rs(rs), .rst(rst_n), .st(2'b00),
            .xa(xa), .xb(xb), .xd(566'd0), .xf(clk), .x2(x2), .xd2(538'd0), .xf2(clk));
        assign rtf[70 * gl +: 70] = rd;
        assign rt[70 * gl +: 70] = gl < NL ? rd : 70'd0;     // the as-built die's tie
    end endgenerate
    wire [9:0] rv, vv; wire [119:0] ra, va; wire [319:0] rdd, vd; wire rf, vf;
    reg gate = 1;
    always @(negedge clk) gate <= (CMUT != 6) || ((cyc % 97) != 5);
    wire dck = clk & gate;
    wire [279:0] d_w = rt[279:0] ^ ((CMUT == 1) ? (280'd1 << 35) : 280'd0);
    wire [279:0] d_e = (CMUT == 3) ? 280'd0 : rt[559:280];
    wire d_cfg_v = (CMUT == 4) ? 1'b0 : cfg_v;
    wire [159:0] d_cfg = (CMUT == 5) ? ~cfg_d : cfg_d;
    wire d_rs = (CMUT == 7) ? 1'b0 : rst_n;
    ot_s81sl_capc5r u_ref (.ck_rt(clk), .ck_cw(clk), .ck_ce(clk), .ck_rn(clk), .ck_rs(clk),
        .rst_n_rt(rst_n), .rst_n_cw(rst_n), .rst_n_ce(rst_n), .rst_n_rn(rst_n), .rst_n_rs(rst_n),
        .rt_w(rt[279:0]), .rt_e(rt[559:280]), .cfg_v(cfg_v), .cfg_d(cfg_d),
        .cw_s_v(rv[5:0]), .cw_s_a(ra[71:0]), .cw_s_d(rdd[191:0]), .cw_n_v(rv[9:6]), .cw_n_a(ra[119:72]), .cw_n_d(rdd[319:192]), .fault(rf));
    ot_s81sl_capc5r_1ck #(.MUT((CMUT == 2) ? 2 : 0)) u_dut (.ck(dck),
        .rst_n_rt(rst_n), .rst_n_cw(rst_n), .rst_n_ce(rst_n), .rst_n_rn(rst_n), .rst_n_rs(d_rs),
        .rt_w(d_w), .rt_e(d_e), .cfg_v(d_cfg_v), .cfg_d(d_cfg),
        .cw_s_v(vv[5:0]), .cw_s_a(va[71:0]), .cw_s_d(vd[191:0]), .cw_n_v(vv[9:6]), .cw_n_a(va[119:72]), .cw_n_d(vd[319:192]), .fault(vf));
    wire [15:0] rfc = u_ref.u_rt.fcause, vfc = u_dut.u_core.u_rt.fcause;
    integer T, fs, r, n, k, cv, mism = 0, ns = 0, nn = 0, fe = 0, lw_n = 0;
    reg [1023:0] dir;
    reg [159:0] sc_d [0:65535]; reg sc_v [0:65535];
    reg [65:0] sl [0:65535][0:7];
    reg [159:0] c160; reg [67:0] l0, l1, l2, l3, l4, l5, l6, l7;
    initial begin
        if (!$value$plusargs("DIR=%s", dir)) $fatal(1, "+DIR");
        if (!$value$plusargs("T=%d", T)) $fatal(1, "+T");
        fs = $fopen($sformatf("%0s/stim.hex", dir), "r");
        if (fs == 0) $fatal(1, "stim");
        for (n = 0; n < T; n = n + 1) begin
            r = $fscanf(fs, "%d %h %h %h %h %h %h %h %h %h", cv, c160, l0, l1, l2, l3, l4, l5, l6, l7);
            sc_v[n] = cv[0]; sc_d[n] = c160;
            sl[n][0] = l0[65:0]; sl[n][1] = l1[65:0]; sl[n][2] = l2[65:0]; sl[n][3] = l3[65:0];
            sl[n][4] = l4[65:0]; sl[n][5] = l5[65:0]; sl[n][6] = l6[65:0]; sl[n][7] = l7[65:0];
        end
        for (k = 0; k < 8; k = k + 1) lw[k] = 66'd0;
        cfg_v = 0; cfg_d = 0;
        repeat (6) @(posedge clk);
        @(negedge clk); rst_n = 1;
        repeat (T + 400) @(posedge clk);
        $display("CAPC5R_1CK_EQ NL=%0d CMUT=%0d %s edges %0d lane_words %0d s_valid_edges %0d n_valid_edges %0d fault_edges %0d mismatches %0d",
                 NL, CMUT, (mism == 0 && ns > 0 && nn > 0) ? "PASS" : "FAIL", T + 400, lw_n, ns, nn, fe, mism);
        $finish;
    end
    always @(negedge clk) if (rst_n) begin
        if (cyc + 1 < T) begin
            // calendar launch advance of the golden vectors, as tb_s81sl_capc5r_gold: lanes 4..7 by 24 edges, lane 3 by 16
            for (k = 0; k < 8; k = k + 1) lw[k] <= (cyc + 1 + (k >= 4 ? 24 : (k == 3 ? 16 : 0)) < T) ?
                sl[cyc + 1 + (k >= 4 ? 24 : (k == 3 ? 16 : 0))][k] : 66'd0;
            cfg_v <= sc_v[cyc + 1]; cfg_d <= sc_d[cyc + 1];
        end else begin
            for (k = 0; k < 8; k = k + 1) lw[k] <= 66'd0;
            cfg_v <= 1'b0;
        end
    end
    always @(negedge clk) if (rst_n) begin
        for (k = 0; k < NL; k = k + 1) if (rt[70 * k + 1]) lw_n = lw_n + 1;
        if (|rv[5:0]) ns = ns + 1;
        if (|rv[9:6]) nn = nn + 1;
        if (rf === 1'b1) fe = fe + 1;
        if (rv !== vv || ra !== va || rdd !== vd || rf !== vf || rfc !== vfc) begin
            mism = mism + 1;
            if (mism < 8) $display("MISMATCH edge %0d v %h/%h f %b/%b fc %h/%h", cyc, rv, vv, rf, vf, rfc, vfc);
        end
    end
endmodule
