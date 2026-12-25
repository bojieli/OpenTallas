`timescale 1ns/1ps
// Real xrt1 / xrt3 -> ot_s81sl_rbw -> five leaves as delay + vq output timing -> real slice router (ot_s81sl_rstopt).
// The waits enter as an XFIN_GO beat on the ring (PATH 0 E, 1 W, 2 V); other commands and an ENG go with foreign waits follow before
// the result.  O0..O4: cycles from the xrt rb_v to the router input of each leaf (T28 sums).  W0..W4 waits.
module tb_s81sl_rbw_sys;
    parameter integer HB = 0, W = 10;
    integer O0, O1, O2, O3, O4, W0, W1, W2, W3, W4, Q, B, SID, PATH, TWICE;    // +args, one build per HB
    `define A(nam, def) if (!$value$plusargs(`"nam=%d`", nam)) nam = def;
    initial begin `A(O0,0) `A(O1,0) `A(O2,0) `A(O3,0) `A(O4,0) `A(W0,0) `A(W1,0) `A(W2,0) `A(W3,0) `A(W4,0) `A(Q,1) `A(B,1) `A(SID,9) `A(PATH,0) `A(TWICE,0) end
    reg clk = 0; always #1 clk = ~clk; reg rst_n = 0;
    reg ev = 0, wv = 0, vv = 0; reg [1103:0] beat = 0; reg x_rbv = 0; reg [31:0] x_rbd = 0;
    wire [4:0] c_v; wire [159:0] c_d; wire rb_v, x_go, x_mode; wire [31:0] rb_d, x_eps; wire f_xr;
    generate if (HB != 0) begin : g3
        ot_s81sl_xrt3 u_xr (.clk(clk), .rst_n(rst_n), .sid(SID[3:0]), .dl_ev(ev), .dl_e(beat[1075:1]), .dl_wv(wv), .dl_w(beat[1075:1]), .dl_vv(vv), .dl_vb(beat[275:1]),
            .c_v(c_v), .c_d(c_d), .lo_v(5'd0), .lo_d(1280'd0), .p_v(5'd0), .p_d(160'd0), .rb_v(rb_v), .rb_d(rb_d), .e_v(5'd0), .e_c(10'd0), .e_d(480'd0),
            .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_rbv(x_rbv), .x_rbd(x_rbd), .bi('0), .fault(f_xr));
    end else begin : g1
        ot_s81sl_xrt1 u_xr (.clk(clk), .rst_n(rst_n), .sid(SID[3:0]), .dl_ev(ev), .dl_e(beat[1075:1]), .dl_wv(wv), .dl_w(beat[1075:1]), .dl_vv(vv), .dl_vb(beat[275:1]),
            .c_v(c_v), .c_d(c_d), .lo_v(5'd0), .lo_d(1280'd0), .p_v(5'd0), .p_d(160'd0), .rb_v(rb_v), .rb_d(rb_d), .e_v(5'd0), .e_c(10'd0), .e_d(480'd0),
            .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_rbv(x_rbv), .x_rbd(x_rbd), .fault(f_xr));
    end endgenerate
    wire [4:0] lv; wire [31:0] ld; wire f_w;
    ot_s81sl_rbw #(.W(W)) u_rbw (.clk(clk), .rst_n(rst_n), .go(x_go), .mode(x_mode), .w(c_d[145:96]), .i_v(rb_v), .i_d(rb_d), .o_v(lv), .o_d(ld), .fault(f_w));
    reg [4:0] v = 0, s = 0; reg [1379:0] x = 0; wire [2:0] g_v, g_fam; wire [20:0] g_idx; wire [3071:0] g_d; wire f_r;
    ot_s81sl_rstopt u_r (.clk(clk), .rst_n(rst_n), .sid(SID[3:0]), .ri_w(1104'd0), .ri_e(1104'd0), .vi(276'd0), .xf_v(v), .xf_s(s), .xf(x), .nx_eo(173'd0), .nx_wo(173'd0),
        .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d), .ci_dir(3'd0), .ci_b(1104'd0), .fault(f_r));
    integer t = 0, k, f, st, i, j, n, two = 0, ok = 0, wrong = 0, sent = 0, tgo = -1, tbeat = -1, trbx = -1, trb = -1, wbad = 0, dbad = 0, nngo = 0, nego = 0; integer tl [0:4], off [0:4], wt [0:4];
    reg [1023:0] pay [0:9]; reg [1103:0] h; reg [9:0] got = 0; reg [6:0] ix;
    wire [49:0] fld = (50'(W0) | 50'(W1) << W | 50'(W2) << 2 * W | 50'(W3) << 3 * W | 50'(W4) << 4 * W);
    task cmd(input integer tgt, input [159:0] body); begin   // one CTL beat, one cycle
        beat = 0; beat[0] = 1; beat[12:9] = 4; beat[21 +: 186] = {body, 5'b11111, tgt[4:0], 16'd1 << SID};
        ev = PATH == 0; wv = PATH == 1; vv = PATH == 2; end endtask
    always @(posedge clk) t <= t + 1;
    always @(negedge clk) begin #0.5;                        // observe what the next rising edge takes (OLAT outputs change on the falling edge itself)
        if (x_go && !x_mode) begin nngo = nngo + 1; if (tgo < 0) tgo = t; end
        if (x_go && x_mode) nego = nego + 1;
        if (rb_v && trb < 0) trb = t;
        for (k = 0; k < 5; k = k + 1) if (lv[k] && tl[k] < 0) begin tl[k] = t; if (ld !== 32'h3F5A1234) dbad = dbad + 1; end
    end
    initial begin #0.1
        off[0]=O0; off[1]=O1; off[2]=O2; off[3]=O3; off[4]=O4; wt[0]=W0; wt[1]=W1; wt[2]=W2; wt[3]=W3; wt[4]=W4;
        for (k = 0; k < 5; k = k + 1) tl[k] = -1;
        for (i = 0; i < 10; i = i + 1) for (j = 0; j < 32; j = j + 1) pay[i][32 * j +: 32] = $urandom;
        repeat (40) @(posedge clk); #0.2 rst_n = 1; repeat (40) @(posedge clk);
        #0.2 cmd(1, {14'd0, {5{10'd77}}, 32'h1, 31'd0, 1'b1, 32'h2}); @(posedge clk);       // ENG go, foreign waits
        #0.2 ev = 0; wv = 0; vv = 0; repeat (3) @(posedge clk);
        #0.2 cmd(1, {14'd0, fld, 64'd0, 32'h358637BD}); tbeat = t; @(posedge clk);   // the NORM go
        for (i = 0; i < 8; i = i + 1) begin #0.2 cmd(i % 4, {5{$urandom}}); beat[21 + 26 + 32] = 1; @(posedge clk); end   // foreign bodies to targets 0..3; target 1 = two more ENG goes
        #0.2 ev = 0; wv = 0; vv = 0; beat = 0; repeat (30) @(posedge clk);
        #0.2 x_rbv = 1; x_rbd = 32'h3F5A1234; trbx = t; @(posedge clk); #0.2 x_rbv = 0; x_rbd = 32'hDEADBEEF;
        if (TWICE) begin @(posedge clk); #0.2 x_rbv = 1; @(posedge clk); #0.2 x_rbv = 0; end
        for (i = 0; i < 400; i = i + 1) begin
            @(negedge clk); #0.7 v = 0; s = 0; x = 0; n = 0;
            for (k = 0; k < 5; k = k + 1) if (tl[k] >= 0) begin st = t - tl[k] - off[k];
                for (f = 0; f < 2; f = f + 1) if ((f == 0 ? Q : B) != 0 && st >= 20 * f + 4 * k && st < 20 * f + 4 * k + 4) begin
                    h = 0; h[0] = 1; h[3:1] = f + 1; h[8:4] = 1; h[12:9] = SID; h[19:13] = 5 * (SID / 2) + k; h[21 +: 1024] = pay[5 * f + k];
                    v[k] = 1; s[k] = st == 20 * f + 4 * k; x[276 * k +: 276] = h[276 * (st - 20 * f - 4 * k) +: 276]; n = n + 1; if (s[k]) sent = sent + 1; end end
            if (n > 1) two = two + 1;
            if (g_v[0]) begin ix = g_idx[6:0] - 5 * (SID / 2); j = 5 * g_fam[0] + ix;
                if (ix < 5 && !got[j] && g_d[1023:0] === pay[j]) begin got[j] = 1; ok = ok + 1; end else wrong = wrong + 1; end
        end
        for (k = 0; k < 5; k = k + 1) if (tl[k] - trb != wt[k]) wbad = wbad + 1;
        $display("RESULT hb=%0d path=%0d q=%0d b=%0d off=%0d/%0d/%0d/%0d/%0d w=%0d/%0d/%0d/%0d/%0d go=%0d eng=%0d beat->x_go=%0d x_rbv->rb_v=%0d waitbad=%0d databad=%0d xrfault=%b waitfault=%b routerfault=%b two=%0d sent=%0d right=%0d wrong=%0d",
            HB, PATH, Q, B, O0, O1, O2, O3, O4, W0, W1, W2, W3, W4, nngo, nego, tgo - tbeat, trb - trbx, wbad, dbad, f_xr, f_w, f_r, two, sent, ok, wrong);
        $finish;
    end
endmodule
