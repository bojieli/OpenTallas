`timescale 1ns/1ps
// RTL-RSTOP4 lockstep bench: the 4-lane ring stop (+define+OT_S81SL_RSTOP_LANES4) against the monolithic form of the same
// source (REF = `TB_LANES_REF, a renamed copy made by tools/s81_slice/rstop_lanes_bench.sh).  Four straps, the same random
// traffic on every port (full-width random words on every lane, own fragments, V fragment beats, xfin NX, control-plane
// injects including XB trains, mid-run resets); every output port is compared on every edge, fault included.
// Verdict: PASS rstop_lanes <dut> <checks> / FAIL rstop_lanes <dut> <bad> of <checks>.
`ifndef TB_LANES_DUT
`define TB_LANES_DUT ot_s81sl_rstopt
`define TB_LANES_REF ot_s81sl_rstopt_ref
`endif
module tb_s81sl_rstop_lanes;
    localparam integer W = 1104, V = 276, NP = 4, N = 20000;
    localparam integer OW = 2*W + V + 2*173 + 3 + 3 + 21 + 3072 + 1 + W + 1 + W + 1 + V + 1;
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg rst_n = 1'b0;
    reg [W-1:0] ri_w [0:NP-1], ri_e [0:NP-1], ci_b [0:NP-1]; reg [V-1:0] vi [0:NP-1];
    reg [4:0] xf_v [0:NP-1], xf_s [0:NP-1]; reg [5*V-1:0] xf [0:NP-1]; reg [172:0] nx_eo [0:NP-1], nx_wo [0:NP-1];
    reg [2:0] ci_dir [0:NP-1];
    wire [OW-1:0] o0 [0:NP-1], o1 [0:NP-1];
    localparam [15:0] SIDS = {4'd14, 4'd9, 4'd1, 4'd0};
    genvar g;
`define RSTOP_PINS(P, G) .clk(clk), .rst_n(rst_n), .sid(SIDS[4*G +: 4]), .ri_w(ri_w[G]), .ri_e(ri_e[G]), \
    .ro_e(P``roe), .ro_w(P``row), .vi(vi[G]), .vo(P``vo), .xf_v(xf_v[G]), .xf_s(xf_s[G]), .xf(xf[G]), .nx_wi(P``nwi), \
    .nx_ei(P``nei), .nx_eo(nx_eo[G]), .nx_wo(nx_wo[G]), .g_v(P``gv), .g_fam(P``gf), .g_idx(P``gi), .g_d(P``gd), \
    .dl_ev(P``dlev), .dl_e(P``dle), .dl_wv(P``dlwv), .dl_w(P``dlw), .dl_vv(P``dlvv), .dl_vb(P``dlvb), .ci_dir(ci_dir[G]), \
    .ci_b(ci_b[G]), .fault(P``flt)
`define RSTOP_WIRES(P) wire [W-1:0] P``roe, P``row, P``dle, P``dlw; wire [V-1:0] P``vo, P``dlvb; wire [172:0] P``nwi, P``nei; \
    wire [2:0] P``gv, P``gf; wire [20:0] P``gi; wire [3071:0] P``gd; wire P``dlev, P``dlwv, P``dlvv, P``flt;
`define RSTOP_OUTS(P) {P``roe, P``row, P``vo, P``nwi, P``nei, P``gv, P``gf, P``gi, P``gd, P``dlev, P``dle, P``dlwv, P``dlw, P``dlvv, P``dlvb, P``flt}
    generate for (g = 0; g < NP; g = g + 1) begin : g_p
        `RSTOP_WIRES(r_)
        `RSTOP_WIRES(d_)
        `TB_LANES_REF u_ref (`RSTOP_PINS(r_, g));
        `TB_LANES_DUT u_dut (`RSTOP_PINS(d_, g));
        assign o0[g] = `RSTOP_OUTS(r_);
        assign o1[g] = `RSTOP_OUTS(d_);
    end endgenerate
    integer i, p, t, bad = 0, nchk = 0, nact = 0, nfl = 0, seed = 7;
    function automatic [W-1:0] rbeat(input integer pct);
        reg [W-1:0] b; integer k;
        begin
            b = 0;
            if (($urandom % 100) < pct) begin
                for (k = 0; k < W; k = k + 32) b[k +: 32] = $urandom;
                b[0] = 1'b1; b[3:1] = $urandom % 4; b[8:4] = $urandom % 4;
            end
            rbeat = b;
        end
    endfunction
    initial begin
        for (p = 0; p < NP; p = p + 1) begin ri_w[p] = 0; ri_e[p] = 0; ci_b[p] = 0; vi[p] = 0; xf_v[p] = 0; xf_s[p] = 0; xf[p] = 0; nx_eo[p] = 0; nx_wo[p] = 0; ci_dir[p] = 0; end
        void'($urandom(seed));
        repeat (6) @(negedge clk); rst_n = 1'b1; repeat (8) @(negedge clk);
        for (t = 0; t < N; t = t + 1) begin
            @(negedge clk);
            // mid-run resets: traffic keeps running through them (this also clears the sticky fault)
            rst_n = !((t % 500) >= 490);
            for (p = 0; p < NP; p = p + 1) begin
                ri_w[p] = rbeat(8); ri_e[p] = rbeat(8);
                vi[p] = rbeat(8);
                xf_v[p] = (($urandom % 100) < 30) ? (5'd1 << ($urandom % 5)) : 5'd0; xf_s[p] = (($urandom % 100) < 15) ? xf_v[p] : 5'd0;
                for (i = 0; i < 5*V; i = i + 32) xf[p][i +: 32] = $urandom;
                nx_eo[p] = (($urandom % 100) < 4) ? {1'b1, 4'($urandom), 8'($urandom), 160'({$urandom, $urandom, $urandom, $urandom, $urandom})} : 173'd0;
                nx_wo[p] = (($urandom % 100) < 4) ? {1'b1, 4'($urandom), 8'($urandom), 160'({$urandom, $urandom, $urandom, $urandom, $urandom})} : 173'd0;
                ci_dir[p] = (($urandom % 100) < 5) ? 3'($urandom % 8) : 3'd0; ci_b[p] = ci_dir[p] != 0 ? rbeat(100) : rbeat(3);
            end
        end
        repeat (16) @(negedge clk);
        if (nact < 1000) begin bad = bad + 1; $display("MISMATCH bench activity too low: %0d active edges", nact); end
        $display("RSTOP_LANES active %0d fault_edges %0d", nact, nfl);
        if (bad == 0) $display("PASS rstop_lanes %s %0d checks", `"`TB_LANES_DUT`", nchk);
        else $display("FAIL rstop_lanes %s %0d of %0d checks", `"`TB_LANES_DUT`", bad, nchk);
        $finish;
    end
    reg live = 1'b0;                      // unreset data words are undefined only before the first load
    initial begin repeat (12) @(negedge clk); live = 1'b1; end
    always @(posedge clk) if (live) begin
        #0.1;
        for (p = 0; p < NP; p = p + 1) begin
            nchk = nchk + 1;
            if (o0[p] !== o1[p]) begin bad = bad + 1; if (bad < 12) $display("MISMATCH strap %0d t %0d", p, t); end
            if (|o0[p][OW-1:OW-2*W]) nact = nact + 1;
            if (o0[p][0]) nfl = nfl + 1;
        end
    end
endmodule
