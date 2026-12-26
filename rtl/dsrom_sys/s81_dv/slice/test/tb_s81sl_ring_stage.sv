`timescale 1ns/1ps
// Four neighbour slices (columns 2..5, tier N): ring stop + control plane, both real, joined pin to pin, the slices of PLAN with one
// register stage (relay row, D 1) on ci_dir + ci_b and on dl_ev dl_e dl_wv dl_w dl_vv dl_vb.  Stimulus and expected outputs come from
// tools/s81_slice/ring_stage_gen.py; every line word, V word, leaf command and row write is compared in every cycle and no sticky fault
// may be set.  Mutants: MUT_DLD dl data without the stage (valid with it), MUT_CID ci_dir without the stage, MUT_CIB ci_b without it.
`ifndef STOP
`define STOP ot_s81sl_rstopt
`endif
module tb_s81sl_ring_stage #(parameter [3:0] PLAN = 4'b1111, parameter integer HB = 0, N = 3000);   // PLAN[i] = slice i
    localparam integer NS = 4, XW = 1104 * 2 + 276 + 165 + 1335;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0; reg [2208 + 4 * 536 - 1:0] sm [0:N-1], sw; reg [NS * XW - 1:0] em [0:N-1], ew;
    wire [1103:0] le [0:NS], lw [0:NS]; assign le[0] = sw[0 +: 1104]; assign lw[NS] = sw[1104 +: 1104];
    wire [NS-1:0] rf, xf; wire [NS * XW - 1:0] got; reg [NS*2-1:0] fseen = 0; integer ffirst = -1;
    genvar i, l;
    generate for (i = 0; i < NS; i = i + 1) begin : s
        wire [3:0] sid = 4 + 2 * i; wire [535:0] st = sw[2208 + 536 * i +: 536];
        wire ev, wv, vv, evx, wvx, vvx; wire [1103:0] de, dw; wire [275:0] dv; wire [1075:1] dex, dwx; wire [275:1] dvx;
        wire [2:0] cd, cdr; wire [1075:0] cb, cbr; wire [275:0] vo;
        reg ev1, wv1, vv1; reg [1075:1] de1, dw1; reg [275:1] dv1; reg [2:0] cd1; reg [1075:0] cb1;
        always @(posedge clk) begin ev1 <= ev; wv1 <= wv; vv1 <= vv; de1 <= de[1075:1]; dw1 <= dw[1075:1]; dv1 <= dv[275:1]; cd1 <= cd; cb1 <= cb; end
        assign {evx, wvx, vvx} = PLAN[i] ? {ev1, wv1, vv1} : {ev, wv, vv};
`ifdef MUT_DLD
        assign {dex, dwx, dvx} = {de[1075:1], dw[1075:1], dv[275:1]};
`else
        assign {dex, dwx, dvx} = PLAN[i] ? {de1, dw1, dv1} : {de[1075:1], dw[1075:1], dv[275:1]};
`endif
`ifdef MUT_CID
        assign cdr = cd;
`else
        assign cdr = PLAN[i] ? cd1 : cd;
`endif
`ifdef MUT_CIB
        assign cbr = cb;
`else
        assign cbr = PLAN[i] ? cb1 : cb;
`endif
        wire [4:0] lo_v = st[535] ? 5'd1 << st[534:532] : 5'd0; wire [1279:0] lo_d = {5{st[276 +: 256]}};
        `STOP r (.clk(clk), .rst_n(rst_n), .sid(sid), .ri_w(le[i]), .ri_e(lw[i+1]), .ro_e(le[i+1]), .ro_w(lw[i]), .vi(st[275:0]), .vo(vo),
            .xf_v(5'd0), .xf_s(5'd0), .xf(1380'd0), .nx_wi(), .nx_ei(), .nx_eo(173'd0), .nx_wo(173'd0), .g_v(), .g_fam(), .g_idx(), .g_d(),
            .dl_ev(ev), .dl_e(de), .dl_wv(wv), .dl_w(dw), .dl_vv(vv), .dl_vb(dv), .ci_dir(cdr), .ci_b({28'd0, cbr}), .fault(rf[i]));
        wire [4:0] c_v, sv; wire [159:0] c_d; wire [49:0] sa; wire [1279:0] sd;
        ot_s81sl_xrt #(.HB(HB), .FACE_LAND(1), .PDSK(15'o01234)) x (.clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(evx), .dl_e(dex), .dl_wv(wvx),
            .dl_w(dwx), .dl_vv(vvx), .dl_vb(dvx), .ci_dir(cd), .ci_b(cb), .bi(1046'd0), .lo_v(lo_v), .lo_d(lo_d), .p_v(5'd0), .p_d(160'd0),
            .e_v(5'd0), .e_c(10'd0), .e_d(480'd0), .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .x_rbv(1'b0), .x_rbd(32'd0),
            .c_v(c_v), .c_d(c_d), .sw_v(sv), .sw_a(sa), .sw_d(sd), .fault(xf[i]));
        // row writes: {valid, row, data} of each leaf
        reg [1334:0] sx; integer q;
        always @(*) for (q = 0; q < 5; q = q + 1) sx[267 * q +: 267] = sv[q] ? {1'b1, sa[10 * q +: 10], sd[256 * q +: 256]} : 267'd0;
        assign got[i * XW +: XW] = {sx, (c_v != 0) ? {c_v, c_d} : 165'd0, vo[0] ? vo : 276'd0, lw[i][0] ? lw[i] : 1104'd0, le[i+1][0] ? le[i+1] : 1104'd0};
    end endgenerate
    integer t, k, bad = 0, nb = 0, nw = 0; reg [XW-1:0] g, e; reg lim = 0;
    initial begin
        $readmemh("stim.mem", sm); $readmemh("exp.mem", em); sw = 0; ew = 0;
        repeat (30) @(posedge clk); #0.1 rst_n = 1; repeat (40) @(posedge clk);
        for (t = 0; t < N; t = t + 1) begin
            #0.1 sw = sm[t]; ew = em[t]; #0.2;
            for (k = 0; k < NS; k = k + 1) begin g = got[k * XW +: XW]; e = ew[k * XW +: XW];
                if (e != 0) nw = nw + 1;
                if (g !== e) begin bad = bad + 1; if (bad <= 6) $display("MISMATCH cycle %0d slice %0d  E %b W %b V %b c %b sw %b (1 = differs; got valid %b%b%b, wanted %b%b%b)", t, k,
                    g[0 +: 1104] !== e[0 +: 1104], g[1104 +: 1104] !== e[1104 +: 1104], g[2208 +: 276] !== e[2208 +: 276], g[2484 +: 165] !== e[2484 +: 165], g[2649 +: 1335] !== e[2649 +: 1335],
                    g[0], g[1104], g[2208], e[0], e[1104], e[2208]); end end
            if ({rf, xf} !== 0 && ffirst < 0) begin ffirst = t; fseen = {rf, xf}; end
            @(posedge clk);
        end
        $display("RING_STAGE stage slices %b HB %0d cycles %0d words compared %0d mismatches %0d first fault %0d (ring stops %b control planes %b) final faults %b %b",
            PLAN, HB, N, nw, bad, ffirst, fseen[7:4], fseen[3:0], rf, xf);
        if (bad == 0 && ffirst < 0 && nw > 0) $display("PASS"); else $display("FAIL"); $finish;
    end
endmodule
