`timescale 1ns/1ps
// S81-DSDV-OUTLINE 12-17: XOUT equivalence bench of the ring stop ot_s81sl_rstopt_xo (derived from tb_s81sl_rstop_xmid; DUT =
// `TB_XMID_DUT, default ot_s81sl_rstopt_xo; K = `TB_XOUT_K, default 2).  Pairs of stops with the same strap get the same sparse random traffic on every input port
// (line beats from W / E with random kind / hops, V fragments, own leaf fragments, xfin NX, control-plane injects);
// ro_e / ro_w with XOUT = K must equal the XOUT 0 ro_e / ro_w K edges earlier, and EVERY OTHER output (vo, nx_*, g_*, dl_*, fault)
// must equal the XOUT 0 output of the same edge (not delayed), every edge.
// Verdict: PASS rstop_xout <dut> <edges> / FAIL rstop_xout <dut> <bad> of <checks>.
// Mutants (must FAIL): +define+OT_S81SL_RSTOP_MUT_XOUT (the chain has K - 1 stages); +define+OT_S81SL_RSTOP_MUT_XORST (with TB_XOUT_MIDRST: the chain
// valid bits have no async reset).
// +define+TB_XOUT_K=0 : the XOUT 0 form against itself (with TB_XOUT_OMIT the second instance omits .XOUT, so it takes the macro default:
//   changing the default 0 -> 1 turns this red; with a bare define OT_S81SL_RSTOP_XOUT<n> + TB_XOUT_K=n it checks the define chain).
// +define+TB_XOUT_MIDRST : three mid-run resets (rst_n low 3 edges); while the stop's reset is asserted the relay valid bits of ro_e / ro_w must be 0
//   (at least one such sample is required); the pair compare is suspended until the reference delay line is flushed.
`ifndef TB_XMID_DUT
`define TB_XMID_DUT ot_s81sl_rstopt_xo
`endif
`ifndef TB_XOUT_K
`define TB_XOUT_K 2
`endif
module tb_s81sl_rstop_xout;
    localparam integer W = 1104, V = 276, NP = 4, N = 6000;
    localparam integer OW = 2*W + V + 2*173 + 3 + 3 + 21 + 3072 + 1 + W + 1 + W + 1 + V + 1;
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg rst_n = 1'b0;
    reg [W-1:0] ri_w [0:NP-1], ri_e [0:NP-1], ci_b [0:NP-1]; reg [V-1:0] vi [0:NP-1];
    reg [4:0] xf_v [0:NP-1], xf_s [0:NP-1]; reg [5*V-1:0] xf [0:NP-1]; reg [172:0] nx_eo [0:NP-1], nx_wo [0:NP-1];
    reg [2:0] ci_dir [0:NP-1];
    wire [OW-1:0] o0 [0:NP-1], o1 [0:NP-1];
    localparam [15:0] SIDS = {4'd14, 4'd9, 4'd5, 4'd0};
    genvar g, x;
    generate for (g = 0; g < NP; g = g + 1) begin : g_p
        for (x = 0; x < 2; x = x + 1) begin : g_x
            wire [W-1:0] roe, row, dle, dlw; wire [V-1:0] vo, dlvb; wire [172:0] nwi, nei;
            wire [2:0] gv, gf; wire [20:0] gi; wire [3071:0] gd; wire dlev, dlwv, dlvv, flt;
`ifdef TB_XOUT_OMIT
            if (x == 1) begin : g_om
            `TB_XMID_DUT u (.clk(clk), .rst_n(rst_n), .sid(SIDS[4*g +: 4]), .ri_w(ri_w[g]), .ri_e(ri_e[g]),
                .ro_e(roe), .ro_w(row), .vi(vi[g]), .vo(vo), .xf_v(xf_v[g]), .xf_s(xf_s[g]), .xf(xf[g]), .nx_wi(nwi), .nx_ei(nei),
                .nx_eo(nx_eo[g]), .nx_wo(nx_wo[g]), .g_v(gv), .g_fam(gf), .g_idx(gi), .g_d(gd), .dl_ev(dlev), .dl_e(dle),
                .dl_wv(dlwv), .dl_w(dlw), .dl_vv(dlvv), .dl_vb(dlvb), .ci_dir(ci_dir[g]), .ci_b(ci_b[g]), .fault(flt));
            end else begin : g_nm
            `TB_XMID_DUT #(.XOUT(x * `TB_XOUT_K)) u (.clk(clk), .rst_n(rst_n), .sid(SIDS[4*g +: 4]), .ri_w(ri_w[g]), .ri_e(ri_e[g]),
                .ro_e(roe), .ro_w(row), .vi(vi[g]), .vo(vo), .xf_v(xf_v[g]), .xf_s(xf_s[g]), .xf(xf[g]), .nx_wi(nwi), .nx_ei(nei),
                .nx_eo(nx_eo[g]), .nx_wo(nx_wo[g]), .g_v(gv), .g_fam(gf), .g_idx(gi), .g_d(gd), .dl_ev(dlev), .dl_e(dle),
                .dl_wv(dlwv), .dl_w(dlw), .dl_vv(dlvv), .dl_vb(dlvb), .ci_dir(ci_dir[g]), .ci_b(ci_b[g]), .fault(flt));
            end
`else
            `TB_XMID_DUT #(.XOUT(x * `TB_XOUT_K)) u (.clk(clk), .rst_n(rst_n), .sid(SIDS[4*g +: 4]), .ri_w(ri_w[g]), .ri_e(ri_e[g]),
                .ro_e(roe), .ro_w(row), .vi(vi[g]), .vo(vo), .xf_v(xf_v[g]), .xf_s(xf_s[g]), .xf(xf[g]), .nx_wi(nwi), .nx_ei(nei),
                .nx_eo(nx_eo[g]), .nx_wo(nx_wo[g]), .g_v(gv), .g_fam(gf), .g_idx(gi), .g_d(gd), .dl_ev(dlev), .dl_e(dle),
                .dl_wv(dlwv), .dl_w(dlw), .dl_vv(dlvv), .dl_vb(dlvb), .ci_dir(ci_dir[g]), .ci_b(ci_b[g]), .fault(flt));
`endif
            if (x == 0) assign o0[g] = {roe, row, vo, nwi, nei, gv, gf, gi, gd, dlev, dle, dlwv, dlw, dlvv, dlvb, flt};
            else        assign o1[g] = {roe, row, vo, nwi, nei, gv, gf, gi, gd, dlev, dle, dlwv, dlw, dlvv, dlvb, flt};
        end
    end endgenerate
    localparam integer KD = (`TB_XOUT_K > 0) ? `TB_XOUT_K : 1;
    reg [OW-1:0] o0d [0:KD-1][0:NP-1];
    reg xskip = 1'b0; integer nrst = 0;
    integer kk;
    integer i, p, t, bad = 0, nchk = 0, nact = 0, seed = 7;
    function automatic [W-1:0] rbeat(input integer pct);
        reg [W-1:0] b; integer k;
        begin
            b = 0;
            if (($urandom % 100) < pct) begin
                for (k = 0; k < W; k = k + 32) b[k +: 32] = $urandom;
                b[0] = 1'b1; b[3:1] = $urandom % 4; b[8:4] = $urandom % 8;
            end
            rbeat = b;
        end
    endfunction
    always @(posedge clk) for (p = 0; p < NP; p = p + 1) begin
        o0d[0][p] <= o0[p];
        for (kk = 1; kk < KD; kk = kk + 1) o0d[kk][p] <= o0d[kk-1][p];
    end
    initial begin
        for (p = 0; p < NP; p = p + 1) begin ri_w[p] = 0; ri_e[p] = 0; ci_b[p] = 0; vi[p] = 0; xf_v[p] = 0; xf_s[p] = 0; xf[p] = 0; nx_eo[p] = 0; nx_wo[p] = 0; ci_dir[p] = 0; end
        void'($urandom(seed));
        repeat (6) @(negedge clk); rst_n = 1'b1; repeat (8) @(negedge clk);
        for (t = 0; t < N; t = t + 1) begin
            @(negedge clk);
`ifdef TB_XOUT_MIDRST
            if (t == 1500 || t == 3000 || t == 4500) begin
                xskip = 1'b1; rst_n = 1'b0; repeat (3) @(negedge clk); rst_n = 1'b1;
                repeat (`TB_XOUT_K + 6) @(negedge clk); xskip = 1'b0;
            end
`endif
            for (p = 0; p < NP; p = p + 1) begin
                ri_w[p] = rbeat(8); ri_e[p] = rbeat(8);
                vi[p] = rbeat(5); vi[p][3:1] = $urandom % 4;
                xf_v[p] = (($urandom % 100) < 6) ? (5'd1 << ($urandom % 5)) : 5'd0; xf_s[p] = xf_v[p] & $urandom;
                for (i = 0; i < 5*V; i = i + 32) xf[p][i +: 32] = $urandom;
                nx_eo[p] = (($urandom % 100) < 4) ? {1'b1, 4'($urandom), 8'($urandom), 160'({$urandom, $urandom, $urandom, $urandom, $urandom})} : 173'd0;
                nx_wo[p] = (($urandom % 100) < 4) ? {1'b1, 4'($urandom), 8'($urandom), 160'({$urandom, $urandom, $urandom, $urandom, $urandom})} : 173'd0;
                ci_dir[p] = (($urandom % 100) < 4) ? 3'(1 << ($urandom % 3)) : 3'd0; ci_b[p] = ci_dir[p] != 0 ? rbeat(100) : rbeat(3);
            end
        end
        for (p = 0; p < NP; p = p + 1) begin ri_w[p] = 0; ri_e[p] = 0; ci_b[p] = 0; vi[p] = 0; xf_v[p] = 0; nx_eo[p] = 0; nx_wo[p] = 0; ci_dir[p] = 0; end
        repeat (16) @(negedge clk);
`ifdef TB_XOUT_MIDRST
        if (nrst < 3 * NP) begin bad = bad + 1; $display("MISMATCH reset check not exercised: %0d samples", nrst); end
`endif
        if (nact < 1000) begin bad = bad + 1; $display("MISMATCH bench activity too low: %0d active edges", nact); end
        if (bad == 0) $display("PASS rstop_xout %s %0d checks %0d active", `"`TB_XMID_DUT`", nchk, nact);
        else $display("FAIL rstop_xout %s %0d of %0d checks", `"`TB_XMID_DUT`", bad, nchk);
        $finish;
    end
`ifdef TB_XOUT_MIDRST
    // while the stop's reset is asserted the XOUT stages' valid bits must be 0 (ro_e[0] / ro_w[0] of the XOUT instance)
    always @(posedge clk) if (!rst_n) begin
        #0.1;
        for (p = 0; p < NP; p = p + 1) begin
            nrst = nrst + 1;
            if (o1[p][OW-W] !== 1'b0 || o1[p][OW-2*W] !== 1'b0) begin bad = bad + 1; if (bad < 12) $display("MISMATCH reset pair %0d edge %0t: relay valid bit set while reset", p, $time); end
        end
    end
`endif
    always @(posedge clk) if (rst_n && !xskip) begin
        #0.1;
        for (p = 0; p < NP; p = p + 1) begin
            nchk = nchk + 1;
            if ((`TB_XOUT_K == 0 ? o0[p] : {o0d[KD-1][p][OW-1:OW-2*W], o0[p][OW-2*W-1:0]}) !== o1[p]) begin bad = bad + 1; if (bad < 12) $display("MISMATCH pair %0d edge %0t", p, $time); end
            if (|o0d[KD-1][p][OW-1:OW-2*W]) nact = nact + 1;
        end
    end
endmodule
