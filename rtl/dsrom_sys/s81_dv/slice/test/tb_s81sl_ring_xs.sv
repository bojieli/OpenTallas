`timescale 1ns/1ps
// The whole ring of 16 slices with their x streamers: ring stop + register stage + control plane (as in tb_s81sl_ring_stage) and ot_s81sl_xs4
// on the gather outputs and the issuer word of every slice.  Programme: tools/s81_slice/ring_xs_gen.py.
// Checked in every cycle and slice: gather outputs and issuer words against the calculated dates; xw_v / xw_d of the streamer on the ring
// against ot_s81sl_xs (main form, one edge earlier) that gets the calculated words directly; no fault of a stop, a control plane, a streamer
// or the reference.  Every streamer must take all 80 beats of both gathers.
// +plan= +ci2= : registers in the ring, slice 15 first (plan 1: ci and dl one register; ci2 1: a second one on ci).
module tb_s81sl_ring_xs #(parameter integer N = 4096, LV = 3);
    localparam integer NS = 16, NT = 2, LW = 4416, SW = 822, XW = 3260;
    localparam [NS-1:0] HB = 16'b0000_0001_0100_0000;                    // ot_s81sl_xrt3 in s_3S (iq) and s_4S (c3x)
    reg [NS-1:0] PLAN, CI2; integer cycles;
    initial if (!$value$plusargs("plan=%b", PLAN) || !$value$plusargs("ci2=%b", CI2) || !$value$plusargs("cycles=%d", cycles) || cycles > N) begin $display("FAIL arguments"); $finish; end
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0, rst_r = 0; always @(posedge clk) rst_r <= rst_n;
    reg [LW + NS * SW - 1:0] sm [0:N-1], sw; reg [NS * XW - 1:0] em [0:N-1], ew;
    wire [1103:0] le [0:NS+NT-1], lw [0:NS+NT-1]; wire [275:0] vq [0:NS-1];
    wire [NS-1:0] rf, xf, sf, af, xv, av; wire [NS * XW - 1:0] got; wire [1100:0] xd [0:NS-1], ad [0:NS-1];
    genvar i;
    generate for (i = 0; i < NT; i = i + 1) begin : ends assign le[i] = sw[2208 * i +: 1104]; assign lw[NS+i] = sw[2208 * i + 1104 +: 1104]; end
    for (i = 0; i < NS; i = i + 1) begin : s
        wire [3:0] sid = i; wire [SW-1:0] st = sw[LW + SW * i +: SW];
        reg [276 * LV - 1:0] p = 0; always @(posedge clk) p <= {p, vq[i ^ 1]};
        wire [275:0] vi = st[275:0] | p[276 * LV - 1 -: 276], vo;
        reg [2:0] vt = 0; always @(posedge clk) vt <= {vt, vo[0] && (vo[3:1] == 3'd1 || vo[3:1] == 3'd2)};   // fragments 2..4 of a V train have no valid bit
        assign vq[i] = vo[0] || |vt ? vo : 276'd0;
        wire ev, wv, vv; wire [1103:0] de, dw; wire [275:0] dv; wire [2:0] cd; wire [1075:0] cb;
        reg ev1, wv1, vv1; reg [1075:1] de1, dw1; reg [275:1] dv1; reg [2:0] cd1, cd2; reg [1075:0] cb1, cb2;
        always @(posedge clk) begin ev1 <= ev; wv1 <= wv; vv1 <= vv; de1 <= de[1075:1]; dw1 <= dw[1075:1]; dv1 <= dv[275:1]; cd1 <= cd; cb1 <= cb; cd2 <= cd1; cb2 <= cb1; end
        wire [2:0] cdr = !PLAN[i] ? cd : CI2[i] ? cd2 : cd1; wire [1075:0] cbr = !PLAN[i] ? cb : CI2[i] ? cb2 : cb1;
        wire [2:0] gv, gf; wire [20:0] gx; wire [3071:0] gd; wire isv; wire [159:0] isd;
`define RP .clk(clk), .rst_n(rst_n), .sid(sid), .ri_w(le[i]), .ri_e(lw[i+NT]), .ro_e(le[i+NT]), .ro_w(lw[i]), .vi(vi), .vo(vo), \
            .xf_v(st[536 +: 5]), .xf_s(st[541 +: 5]), .xf({5{st[546 +: 276]}}), .nx_wi(), .nx_ei(), .nx_eo(173'd0), .nx_wo(173'd0), .g_v(gv), .g_fam(gf), .g_idx(gx), .g_d(gd), \
            .dl_ev(ev), .dl_e(de), .dl_wv(wv), .dl_w(dw), .dl_vv(vv), .dl_vb(dv), .ci_dir(cdr), .ci_b({28'd0, cbr}), .fault(rf[i])
        if (i == 1) begin : rx ot_s81sl_rstopt_xo r (`RP); end else begin : rn ot_s81sl_rstopt r (`RP); end
`define XC .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(PLAN[i] ? ev1 : ev), .dl_e(PLAN[i] ? de1 : de[1075:1]), .dl_wv(PLAN[i] ? wv1 : wv), \
            .dl_w(PLAN[i] ? dw1 : dw[1075:1]), .dl_vv(PLAN[i] ? vv1 : vv), .dl_vb(PLAN[i] ? dv1 : dv[275:1]), .ci_dir(cd), .ci_b(cb), \
            .lo_v(st[535] ? 5'd1 << st[534:532] : 5'd0), .lo_d({5{st[276 +: 256]}}), .p_v(5'd0), .p_d(160'd0), \
            .e_v(5'd0), .e_c(10'd0), .e_d(480'd0), .eg_v(1'b0), .eg_c(2'd0), .eg_d(32'd0), .x_rbv(1'b0), .x_rbd(32'd0), \
            .c_v(), .c_d(), .sw_v(), .sw_a(), .sw_d(), .is_v(isv), .is_d(isd), .fault(xf[i])
        if (HB[i]) begin : c3 ot_s81sl_xrt3 #(.FACE_LAND(2), .RING_LAND(2), .OLAT(1), .PDSK(15'o01234)) x (`XC, .bi(1046'd0)); end
        else begin : c1 ot_s81sl_xrt1 #(.FACE_LAND(2), .RING_LAND(2), .OLAT(1), .PDSK(15'o01234)) x (`XC); end
        ot_s81sl_xs4 xs (.clk(clk), .rst_n(rst_n), .g_v(gv), .g_fam(gf), .g_idx(gx), .g_d(gd), .is_v(isv), .is_d(isd), .xw_v(xv[i]), .xw_d(xd[i]), .fault(sf[i]));
        // reference: main's streamer on the calculated words, one edge later (ot_s81sl_xs4 = ot_s81sl_xs + one capture edge)
        wire [XW-1:0] e = ew[XW * i +: XW]; reg [XW-1:0] q; always @(posedge clk) q <= e;
        ot_s81sl_xs xr (.clk(clk), .rst_n(rst_r), .g_v({q[2066], q[1033], q[0]}), .g_fam({q[2067], q[1034], q[1]}), .g_idx({q[2068 +: 7], q[1035 +: 7], q[2 +: 7]}),
            .g_d({q[2075 +: 1024], q[1042 +: 1024], q[9 +: 1024]}), .is_v(q[3099]), .is_d(q[3100 +: 160]), .xw_v(av[i]), .xw_d(ad[i]), .fault(af[i]));
        reg [3098:0] gs; integer z;
        always @(*) for (z = 0; z < 3; z = z + 1) gs[1033 * z +: 1033] = gv[z] ? {gd[1024 * z +: 1024], gx[7 * z +: 7], gf[z], 1'b1} : 1033'd0;
        assign got[i * XW +: XW] = {isv ? {isd, 1'b1} : 161'd0, gs};
    end endgenerate
    integer t, k, z, badg = 0, badi = 0, badx = 0, nx = 0, nref = 0, first = -1, fcyc = -1, full = 0, xmin = 1 << 30; integer n80 [0:2*NS-1], nxw [0:NS-1];
    reg [79:0] seen [0:2*NS-1]; reg [4*NS-1:0] fseen = 0; reg [XW-1:0] g, e;
    initial begin
        $readmemh("stim.mem", sm, 0, cycles - 1); $readmemh("exp.mem", em, 0, cycles - 1); sw = 0; ew = 0;
        for (k = 0; k < NS; k = k + 1) begin nxw[k] = 0; seen[2*k] = 0; seen[2*k+1] = 0; end
        repeat (30) @(posedge clk); #0.1 rst_n = 1; repeat (60) @(posedge clk);
        for (t = 0; t < cycles; t = t + 1) begin
            #0.1 sw = sm[t]; ew = em[t]; #0.7;
            for (k = 0; k < NS; k = k + 1) begin g = got[k * XW +: XW]; e = ew[k * XW +: XW];
                if (g[3098:0] !== e[3098:0]) begin badg = badg + 1; if (first < 0) begin first = t; $display("MISMATCH gather cycle %0d slice %0d valid %b%b%b wanted %b%b%b", t, k, g[2066], g[1033], g[0], e[2066], e[1033], e[0]); end end
                if (g[XW-1:3099] !== e[XW-1:3099]) begin badi = badi + 1; if (badi < 4) $display("MISMATCH issuer word cycle %0d slice %0d valid %b wanted %b", t, k, g[3099], e[3099]); end
                for (z = 0; z < 3; z = z + 1) if (g[1033 * z]) seen[2 * k + g[1033 * z + 1]][g[1033 * z + 2 +: 7]] = 1'b1;
                if (xv[k] !== av[k] || xd[k] !== ad[k]) begin badx = badx + 1; if (badx < 4) $display("MISMATCH x word cycle %0d slice %0d valid %b wanted %b", t, k, xv[k], av[k]); end
                if (av[k]) begin nref = nref + 1; nxw[k] = nxw[k] + 1; end
            end
            if ({rf, xf, sf, af} != 0 && fcyc < 0) fcyc = t;
            fseen = fseen | {rf, xf, sf, af};
            @(posedge clk);
        end
        for (k = 0; k < NS; k = k + 1) begin full = full + (&seen[2*k]) + (&seen[2*k+1]); if (nxw[k] < xmin) xmin = nxw[k]; end
        $display("RING_XS gather mismatches %0d issuer mismatches %0d x word mismatches %0d complete gathers %0d of 32 x words per slice %0d first fault %0d (ring stops %b control planes %b streamers %b reference %b)",
            badg, badi, badx, full, xmin, fcyc, fseen[3*NS +: NS], fseen[2*NS +: NS], fseen[NS +: NS], fseen[0 +: NS]);
        if (badg == 0 && badi == 0 && badx == 0 && full == 32 && fcyc < 0 && xmin > 100) $display("PASS"); else $display("FAIL"); $finish;
    end
endmodule
