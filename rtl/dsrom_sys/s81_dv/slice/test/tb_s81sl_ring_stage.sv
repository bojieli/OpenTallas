`timescale 1ns/1ps
// Four neighbour slices (columns 2..5 of one tier), or with NS 16 the whole ring (slice i = sid i = 2 * column + tier, two lines of 8,
// V out of a stop on the V pin of its column partner LV cycles later): ring stop + control plane, both real, joined pin to pin, the slices of PLAN with one
// register stage (relay row, D 1) on ci_dir + ci_b and on dl_ev dl_e dl_wv dl_w dl_vv dl_vb.  Stimulus and expected outputs come from
// tools/s81_slice/ring_stage_gen.py; every line word, V word, gather word, leaf / issuer command and row write is compared in every cycle and no sticky fault
// may be set.  Mutants: DLD dl data without the stage (valid with it), CID ci_dir without the stage, CIB ci_b without it.
// CI2[i] = 1: slice i has a second register on ci_dir + ci_b (row D 2, only with PLAN[i]).  Mutants: CID1 ci_dir keeps one register, CIB1 ci_b keeps one.
`ifndef STOP
`define STOP ot_s81sl_rstopt
`endif
module tb_s81sl_ring_stage #(parameter integer NS = 4, N = 3000, LV = 3, LAND = 0, parameter [NS-1:0] HB = {NS{1'b0}});   // PLAN[i] = slice i; HB[i] = ot_s81sl_xrt3 (c3x, iq), else xrt1
    localparam integer NT = NS == 16 ? 2 : 1, NC = NS / NT, LW = 2208 * NT, XW = 1104 * 2 + 276 + 165 + 1335 + 3099 + 161, SW = 1868;
    // LAND 1 = the pin flop form of the bound slices (FACE_LAND 2, RING_LAND 2, OLAT 1), 0 = the plain form, same cycles
    // +plan= +ci2= (binary, slice NS-1 first) and +mut=DLD|CID|CIB|CID1|CIB1 are read at start: one build serves every arrangement
    reg [NS-1:0] PLAN = {NS{1'b1}}, CI2 = {NS{1'b0}}; reg [8*8-1:0] mut = ""; reg mdld = 0, mcid = 0, mcib = 0, mcid1 = 0, mcib1 = 0;
    initial begin
        if (!$value$plusargs("plan=%b", PLAN)) PLAN = {NS{1'b1}}; if (!$value$plusargs("ci2=%b", CI2)) CI2 = {NS{1'b0}};
        if ($value$plusargs("mut=%s", mut)) begin mdld = mut == "DLD"; mcid = mut == "CID"; mcib = mut == "CIB"; mcid1 = mut == "CID1"; mcib1 = mut == "CIB1";
            if (!(mdld | mcid | mcib | mcid1 | mcib1)) begin $display("FAIL unknown mutant"); $finish; end end
    end
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0; reg [LW + NS * SW - 1:0] sm [0:N-1], sw; reg [NS * XW - 1:0] em [0:N-1], ew;
    wire [1103:0] le [0:NS+NT-1], lw [0:NS+NT-1]; wire [275:0] vq [0:NS-1];       // le[i], lw[i] = west side of slice i
    wire [NS-1:0] rf, xf; wire [NS * XW - 1:0] got; reg [NS*2-1:0] fseen = 0; integer ffirst = -1;
    genvar i, l;
    generate for (i = 0; i < NT; i = i + 1) begin : ends assign le[i] = sw[2208 * i +: 1104]; assign lw[NS+i] = sw[2208 * i + 1104 +: 1104]; end
    for (i = 0; i < NS; i = i + 1) begin : s
        wire [3:0] sid = NS == 16 ? i : 4 + 2 * i; wire [SW-1:0] st = sw[LW + SW * i +: SW]; wire [275:0] vi;
        if (NS == 16) begin : vl reg [276 * LV - 1:0] p = 0; always @(posedge clk) p <= {p, vq[i ^ 1]}; assign vi = st[275:0] | p[276 * LV - 1 -: 276]; end
        else begin : vl assign vi = st[275:0]; end
        assign vq[i] = vx ? vo : 276'd0;
        wire ev, wv, vv, evx, wvx, vvx; wire [1103:0] de, dw; wire [275:0] dv; wire [1075:1] dex, dwx; wire [275:1] dvx;
        wire [2:0] cd, cdr; wire [1075:0] cb, cbr; wire [275:0] vo;
        wire [2:0] gv, gf; wire [20:0] gx; wire [3071:0] gd; wire isv; wire [159:0] isd; reg [3098:0] gs; integer z;
        always @(*) for (z = 0; z < 3; z = z + 1) gs[1033 * z +: 1033] = gv[z] ? {gd[1024 * z +: 1024], gx[7 * z +: 7], gf[z], 1'b1} : 1033'd0;
        wire vx = vo[0] || ew[i * XW + 2208 +: 276] != 0;             // fragments 2..4 of a V train have no valid bit
        reg ev1, wv1, vv1; reg [1075:1] de1, dw1; reg [275:1] dv1; reg [2:0] cd1, cd2; reg [1075:0] cb1, cb2;
        always @(posedge clk) begin ev1 <= ev; wv1 <= wv; vv1 <= vv; de1 <= de[1075:1]; dw1 <= dw[1075:1]; dv1 <= dv[275:1]; cd1 <= cd; cb1 <= cb; cd2 <= cd1; cb2 <= cb1; end
        assign {evx, wvx, vvx} = PLAN[i] ? {ev1, wv1, vv1} : {ev, wv, vv};
        assign {dex, dwx, dvx} = PLAN[i] && !mdld ? {de1, dw1, dv1} : {de[1075:1], dw[1075:1], dv[275:1]};
        assign cdr = !PLAN[i] || mcid ? cd : CI2[i] && !mcid1 ? cd2 : cd1;
        assign cbr = !PLAN[i] || mcib ? cb : CI2[i] && !mcib1 ? cb2 : cb1;
        wire [4:0] lo_v = st[535] ? 5'd1 << st[534:532] : 5'd0; wire [1279:0] lo_d = {5{st[276 +: 256]}};
        `STOP r (.clk(clk), .rst_n(rst_n), .sid(sid), .ri_w(le[i]), .ri_e(lw[i+NT]), .ro_e(le[i+NT]), .ro_w(lw[i]), .vi(vi), .vo(vo),
            .xf_v(st[536 +: 5]), .xf_s(st[541 +: 5]), .xf({5{st[546 +: 276]}}), .nx_wi(), .nx_ei(), .nx_eo(173'd0), .nx_wo(173'd0), .g_v(gv), .g_fam(gf), .g_idx(gx), .g_d(gd),
            .dl_ev(ev), .dl_e(de), .dl_wv(wv), .dl_w(dw), .dl_vv(vv), .dl_vb(dv), .ci_dir(cdr), .ci_b({28'd0, cbr}), .fault(rf[i]));
        wire [4:0] c_v, sv; wire [159:0] c_d; wire [49:0] sa; wire [1279:0] sd;
`define XC .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(evx), .dl_e(dex), .dl_wv(wvx), \
            .dl_w(dwx), .dl_vv(vvx), .dl_vb(dvx), .ci_dir(cd), .ci_b(cb), .lo_v(lo_v), .lo_d(lo_d), .p_v(5'd0), .p_d(160'd0), \
            .e_v(5'd0), .e_c(10'd0), .e_d(480'd0), .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .x_rbv(1'b0), .x_rbd(32'd0), \
            .c_v(c_v), .c_d(c_d), .sw_v(sv), .sw_a(sa), .sw_d(sd), .is_v(isv), .is_d(isd), .fault(xf[i])
        if (HB[i]) begin : c3 ot_s81sl_xrt3 #(.FACE_LAND(LAND ? 2 : 1), .RING_LAND(LAND ? 2 : 0), .OLAT(LAND), .PDSK(15'o01234)) x (`XC, .bi(st[822 +: 1046])); end
        else begin : c1 ot_s81sl_xrt1 #(.FACE_LAND(LAND ? 2 : 1), .RING_LAND(LAND ? 2 : 0), .OLAT(LAND), .PDSK(15'o01234)) x (`XC); end
        // row writes: {valid, row, data} of each leaf
        reg [1334:0] sx; integer q;
        always @(*) for (q = 0; q < 5; q = q + 1) sx[267 * q +: 267] = sv[q] ? {1'b1, sa[10 * q +: 10], sd[256 * q +: 256]} : 267'd0;
        assign got[i * XW +: XW] = {isv ? {isd, 1'b1} : 161'd0, gs, sx, (c_v != 0) ? {c_v, c_d} : 165'd0, vx ? vo : 276'd0, lw[i][0] ? lw[i] : 1104'd0, le[i+NT][0] ? le[i+NT] : 1104'd0};
    end endgenerate
    integer t, k, bad = 0, nb = 0, nw = 0; reg [XW-1:0] g, e; reg lim = 0;
    initial begin
        $readmemh("stim.mem", sm); $readmemh("exp.mem", em); sw = 0; ew = 0;
        repeat (30) @(posedge clk); #0.1 rst_n = 1; repeat (40) @(posedge clk);
        for (t = 0; t < N; t = t + 1) begin
            #0.1 sw = sm[t]; ew = em[t]; #0.7;                             // after the falling edge: LAND 1 outputs change there
            for (k = 0; k < NS; k = k + 1) begin g = got[k * XW +: XW]; e = ew[k * XW +: XW];
                if (e != 0) nw = nw + 1;
                if (g !== e) begin bad = bad + 1; if (bad <= 6) $display("MISMATCH cycle %0d slice %0d  E %b W %b V %b c %b sw %b g %b is %b (1 = differs; got valid %b%b%b, wanted %b%b%b)", t, k,
                    g[0 +: 1104] !== e[0 +: 1104], g[1104 +: 1104] !== e[1104 +: 1104], g[2208 +: 276] !== e[2208 +: 276], g[2484 +: 165] !== e[2484 +: 165], g[2649 +: 1335] !== e[2649 +: 1335], g[3984 +: 3099] !== e[3984 +: 3099], g[7083 +: 161] !== e[7083 +: 161],
                    g[0], g[1104], g[2208], e[0], e[1104], e[2208]); end end
            if ({rf, xf} !== 0 && ffirst < 0) begin ffirst = t; fseen = {rf, xf}; end
            @(posedge clk);
        end
        $display("RING_STAGE stage slices %b second ci register %b xrt3 %b cycles %0d words compared %0d mismatches %0d first fault %0d (ring stops %b control planes %b) final faults %b %b",
            PLAN, CI2, HB, N, nw, bad, ffirst, fseen[NS +: NS], fseen[0 +: NS], rf, xf);
        if (bad == 0 && ffirst < 0 && nw > 0) $display("PASS"); else $display("FAIL"); $finish;
    end
endmodule
