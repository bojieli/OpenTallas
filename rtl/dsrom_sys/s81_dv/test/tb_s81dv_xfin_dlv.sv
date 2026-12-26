`timescale 1ns/1ps
// ot_s81dv_xfin DLV = 1..8 (extra delivery stages to the finish cores), SVC-RTL 12-25.  Two sets of 16 real ot_s81dv_xfin on the snake
// exchange ring (as tb_s81dv_xfin16 / 16e) get the same stimulus: A = the architecture (DLV 1), B = the option (DLV of slice g = DLVS[4 g +: 4],
// so a die with mixed values can be run).  Job list, each with its own go:
//   0 NORM, 1 ENG, 2 NORM with a wrong slice id (duplicate leaves: sticky core fault), 3 NORM, 4 ENG with the wrong id, 5 ENG.
// EQ / CQ = 1: set B also has OT_S81DV_EOQ (registered core results) / OT_S81DV_ECQ (registered collector write): e_* one cycle later for
// each, rb_* unchanged; the ENG core faults one later with ECQ.  Digit F in DLVS = that slice of B is the architecture; MIX = 1 (slices
// differ, so the ring slots differ): values, counts and cleanliness are checked, not the dates.
// RV = n: set B also has n return stages (OT_S81DV_XF_RLV<n>): rb_* and e_* n later, fault not.  CAL: the digits the checks assume instead of
// DLVS (a calendar with another value than the RTL must FAIL).
// +gapo=G sets the go distance 1 -> 2: a go on, just before and just after the ENG totals of a good job must drop the same ones as A.
// ECQ delays the ENG data, not the go: a go that cuts off totals (gapo below the last total) cuts one cycle more of them than in A.  Those
// differences, only in the first cycles after that go, are counted as cut; the go distance that keeps all 64 totals grows by one with ECQ.
// One run alone can't tell which of them are right: xfin_dlv_bench.sh compares the EP lines (every e_* event after go 1) across runs: B at
// distance G + 1 must give exactly A's events at G, dE later.
// FV = n: set B also has n stages on the core fault lines (OT_S81DV_XF_FLV<n>): only fault rises n later, everything else as before.
// +crb=1 / +ce=1 / +cf=1: the checks expect rb_* / e_* / the fault one cycle later than the RTL gives them (must FAIL).
// +rstat=R +rstlen=L: a reset of L cycles, R cycles after go 2, while the fault of the bad job 2 stands (nothing else in flight): it must not come back.
// +rd0=N: reset is released N cycles before go 0 (NORM first), +rd1=N: reset again after job 0, released N cycles before go 1 (ENG first);
// without them it is released at cycle 3 once.
// +short=1: the next go may come before the bad job's fault, so B need not show it.
// +gap=G sets the go distance 2 -> 3, +gape=G 4 -> 5, so the new go can be placed on, just before and just after the old fault.
// +define+XFIN_DLV_REPLAY: the group's 80 partials and golden rstd are replayed from np.mem (cycle after go, index, value; last line = rstd),
// written by the full bench, which checks them through the golden y vectors.
// Checks: every rb_* / e_* event of B equals A's, in the same order, exactly DLV - 1 cycles later; the good jobs give the golden rstd (via
// the golden y vectors) and golden csum totals; jobs 0 and 1 are clean, both bad jobs fault, and in
// every slice B's fault output rises DLV - 1 later than A's and falls in the same cycle (a new go clears it on time).  (The job after a bad one also faults, in the architecture as well: its cores were left unfinished.)
module tb_s81dv_xfin_dlv #(parameter [63:0] DLVS = 64'h2222222222222222, parameter integer EQ = 0, parameter integer CQ = 0, parameter integer RV = 0, parameter integer FV = 0, parameter integer MIX = 0, parameter [63:0] CAL = 64'h0, parameter integer LS = 9, parameter integer LE = 29);
    localparam integer NS = 16, NVL = 5, D = 5120, N = 64, NV = D / N, KW = 1 + 4 + 8 + NVL * 32, NB = 80, NP = 12 * NVL, NJ = 6;
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg [31:0] xm [0:4*D-1], wm [0:D-1], cfg [0:19], ey [0:D-1], pm [0:12*NB-1], tm [0:11];
    initial begin $readmemh("x.mem", xm); $readmemh("w.mem", wm); $readmemh("cfg.mem", cfg); $readmemh("ey.mem", ey);
        $readmemh("p.mem", pm); $readmemh("t.mem", tm); end
    reg rst_n = 0, go = 0, gog = 0, in_v = 0, wl_v = 0, sv = 0, mode = 0, bad = 0; reg [7:0] wl_i = 0, beat = 0, si = 0; reg [3:0] vv = 0; reg [2:0] ll = 0;
    reg [4*N*32-1:0] in_x; reg [N*32-1:0] wl_d; integer j, k;
    always @(*) begin
        for (k = 0; k < 4; k = k + 1) for (j = 0; j < N; j = j + 1) in_x[(k * N + j) * 32 +: 32] = xm[k * D + beat * N + j];
        for (j = 0; j < N; j = j + 1) wl_d[j * 32 +: 32] = wm[wl_i * N + j];
    end
    integer cyc = 0, job = -1, t0 = 0; wire jm = (job == 1 || job == 4 || job == 5);
    wire s_v, y_v, gf; wire [7:0] s_i, y_i; wire [31:0] s; wire [N*32-1:0] y;
    wire [NS-1:0] rb_v [0:1], flt [0:1], e_v [0:1]; wire [31:0] rb_d [0:1][0:NS-1]; wire [97:0] ed [0:1][0:NS-1];
`ifdef XFIN_DLV_REPLAY
    reg s_vr = 0; reg [7:0] s_ir = 0; reg [31:0] s_r = 0; reg [63:0] np [0:NV]; integer ip;
    initial $readmemh("np.mem", np);
    assign s_v = s_vr; assign s_i = s_ir; assign s = s_r; assign y_v = 1'b0; assign y_i = 8'd0; assign y = 0; assign gf = 1'b0;
    always @(posedge clk) begin s_vr <= 1'b0; for (ip = 0; ip < NV; ip = ip + 1) if (job >= 0 && !jm && cyc == t0 + np[ip][63:48] - 1) begin s_vr <= 1'b1; s_ir <= np[ip][39:32]; s_r <= np[ip][31:0]; end end
`else
    integer fh, nw = 0; initial fh = $fopen("np.out", "w");
    always @(posedge clk) if (job == 0) begin
        if (s_v) $fdisplay(fh, "%04h%04h%08h", 16'(cyc - t0), {8'd0, s_i}, s);
        if (rb_v[1][0]) begin $fdisplay(fh, "00000000%08h", rb_d[1][0]); $fflush(fh); end end
    reg rbg_v; reg [31:0] rbg_d; always @(posedge clk) begin rbg_v <= rb_v[1][0]; rbg_d <= rb_d[1][0]; end
    xf_grp u_g (.clk(clk), .rst_n(rst_n), .go(gog), .in_v(in_v), .in_x(in_x), .pre({cfg[3], cfg[2], cfg[1], cfg[0]}),
        .wl_v(wl_v), .wl_i(wl_i), .wl_d(wl_d), .rb_v(rbg_v), .rb_d(rbg_d), .s_v(s_v), .s_i(s_i), .s(s), .y_v(y_v), .y_i(y_i), .y(y), .gf(gf));
`endif
    genvar a, g;
    generate for (a = 0; a < 2; a = a + 1) begin : set
        wire [KW-1:0] eo [0:NS-1], wo [0:NS-1], wi [0:NS-1], ei [0:NS-1];
        for (g = 0; g < NS; g = g + 1) begin : sl
            localparam integer DV = (a == 0) ? 1 : DLVS[4*g +: 4];
            wire mine = s_v && s_i >= g * NVL && s_i < (g + 1) * NVL;
            wire [7:0] li = s_i - g * NVL;
            wire [31:0] sg = pm[vv * NB + g * NVL + ll];
`define XF_PORTS (.clk(clk), .rst_n(rst_n), .go(go), .mode(mode), \
                .sid((bad && g == 5) ? 4'd4 : g[3:0]), .eps(mode ? 32'h358637bd : cfg[5]), \
                .s_v(mode ? sv : mine), .s_i(mode ? si : li), .s(mode ? sg : s), \
                .wi_v(wi[g][KW-1]), .wi_h(wi[g][KW-2 -: 4]), .wi_b(wi[g][KW-6 -: 8]), .wi_d(wi[g][NVL*32-1:0]), \
                .ei_v(ei[g][KW-1]), .ei_h(ei[g][KW-2 -: 4]), .ei_b(ei[g][KW-6 -: 8]), .ei_d(ei[g][NVL*32-1:0]), \
                .eo_v(eo[g][KW-1]), .eo_h(eo[g][KW-2 -: 4]), .eo_b(eo[g][KW-6 -: 8]), .eo_d(eo[g][NVL*32-1:0]), \
                .wo_v(wo[g][KW-1]), .wo_h(wo[g][KW-2 -: 4]), .wo_b(wo[g][KW-6 -: 8]), .wo_d(wo[g][NVL*32-1:0]), \
                .rb_v(rb_v[a][g]), .rb_d(rb_d[a][g]), .e_v(e_v[a][g]), .e_c(ed[a][g][97:96]), .e_hh(ed[a][g][95:64]), .e_kk(ed[a][g][63:32]), \
                .e_dd(ed[a][g][31:0]), .fault(flt[a][g]))
            // one library per value (xfin_dlv_bench.sh); set B may use the mutant's
            if (a == 0 || DV == 15) begin : u_a xf_arch u `XF_PORTS; end
            else if (DV == 1) begin : u_1 xf_opt1 u `XF_PORTS; end
            else if (DV == 2) begin : u_2 xf_opt2 u `XF_PORTS; end
            else if (DV == 3) begin : u_3 xf_opt3 u `XF_PORTS; end
            else if (DV == 4) begin : u_4 xf_opt4 u `XF_PORTS; end
            else if (DV == 5) begin : u_5 xf_opt5 u `XF_PORTS; end
            else if (DV == 6) begin : u_6 xf_opt6 u `XF_PORTS; end
            else if (DV == 7) begin : u_7 xf_opt7 u `XF_PORTS; end
            else begin : u_8 xf_opt8 u `XF_PORTS; end
            localparam integer L = (g == 7 || g == NS - 1) ? LE : LS;
            ot_hdc_delay #(.W(KW), .D(L), .RESET(1)) u_le (.clk(clk), .rst_n(rst_n), .d(eo[g]), .q(wi[(g + 1) % NS]));
            ot_hdc_delay #(.W(KW), .D(L), .RESET(1)) u_lw (.clk(clk), .rst_n(rst_n), .d(wo[(g + 1) % NS]), .q(ei[g]));
        end
    end endgenerate
    // ---- job calendar
    integer i, q, n = 0, gap = 1200, gape = 1200, gapo = 1200, rd0 = -1, rd1 = -1, dE, dR, fE, T [0:NJ], err = 0, ord = 0, shift = 0, ny = 0;
    integer ne [0:NJ-1], nrb [0:NJ-1], tf [0:1], tfe [0:1]; reg [NJ-1:0] fseen [0:1]; integer first_r [0:1], first_e [0:1], last_e [0:1], nea = 0, neb = 0, cut = 0, crb = 0, ce = 0, cf1 = 0, rstat = 0, rstlen = 1, short = 0;
    initial begin void'($value$plusargs("gap=%d", gap)); void'($value$plusargs("gape=%d", gape)); void'($value$plusargs("gapo=%d", gapo)); void'($value$plusargs("crb=%d", crb)); void'($value$plusargs("ce=%d", ce)); void'($value$plusargs("cf=%d", cf1)); void'($value$plusargs("rstat=%d", rstat)); void'($value$plusargs("rd0=%d", rd0)); void'($value$plusargs("rd1=%d", rd1)); void'($value$plusargs("rstlen=%d", rstlen)); void'($value$plusargs("short=%d", short)); void'($value$plusargs("ord=%d", ord));
        T[0] = 100; T[1] = 1300; T[2] = 1300 + gapo; T[3] = T[2] + gap; T[4] = T[3] + 1200; T[5] = T[4] + gape; T[6] = T[5] + 1200;
        for (i = 0; i < NJ; i = i + 1) begin ne[i] = 0; nrb[i] = 0; end fseen[0] = 0; fseen[1] = 0; tf[0] = -1; tf[1] = -1; tfe[0] = -1; tfe[1] = -1;
        first_r[0] = -1; first_r[1] = -1; first_e[0] = -1; first_e[1] = -1; last_e[0] = -1; last_e[1] = -1; end
    // A's results, delayed by up to 3 for the comparison
    reg [NS-1:0] hv [0:31], hr [0:31], hf [0:31]; integer fd = 0;          // fd = cycles x slices where B's fault is not A's, delayed
    reg [97:0] he [0:31][0:NS-1]; reg [31:0] hd [0:31][0:NS-1];
    wire [63:0] dls = CAL == 0 ? DLVS : CAL; integer sh, hh; reg fexp;
    always @(posedge clk) begin
        cyc <= cyc + 1; if (cyc == (rd0 < 0 ? 3 : T[0] - rd0)) rst_n <= 1'b1;
        if (rd1 >= 0) begin if (cyc == T[1] - 300) rst_n <= 1'b0; if (cyc == T[1] - rd1) rst_n <= 1'b1; end
        if (rstat > 0) begin if (cyc == T[2] + rstat) rst_n <= 1'b0; if (cyc == T[2] + rstat + rstlen) rst_n <= 1'b1; end
        go <= 0; gog <= 0; sv <= 0; in_v <= 0; wl_v <= 0;
        if (cyc >= 10 && cyc < 10 + NV) begin wl_v <= 1; wl_i <= cyc - 10; end
        for (i = 0; i < NJ; i = i + 1) if (cyc == T[i]) begin
            job = i; t0 = cyc; n = 0; go <= 1; mode <= (i == 1 || i == 4 || i == 5); gog <= !(i == 1 || i == 4 || i == 5); bad <= (i == 2 || i == 4);
        end
        if (job >= 0 && !jm && cyc >= t0 + 2 && cyc < t0 + 2 + NV) begin in_v <= 1; beat <= cyc - t0 - 2; end
        if (job >= 0 && jm && cyc > t0 + 1 && n < NP) begin
            sv <= 1; if (ord == 0) begin vv <= n % 12; ll <= n / 12; si <= (n % 12) * NVL + n / 12; end else begin vv <= n / NVL; ll <= n % NVL; si <= n; end
            n = n + 1;
        end
        if (y_v) begin ny = ny + 1;
            if (job == 0 || job == 3) for (j = 0; j < N; j = j + 1) if (y[j*32 +: 32] !== ey[y_i * N + j]) begin err = err + 1; if (err < 6) $display("Y MISMATCH job %0d beat %0d", job, y_i); end end
        for (i = 0; i < NS; i = i + 1) begin
            sh = dls[4*i +: 4] == 15 ? 0 : dls[4*i +: 4] - 1; dR = dls[4*i +: 4] == 15 ? 0 : sh + RV + crb; dE = dls[4*i +: 4] == 15 ? 0 : sh + EQ + CQ + RV + ce; fE = dls[4*i +: 4] == 15 ? 0 : sh + FV + cf1 + (job == 4 ? CQ : 0);       // job 4: the fault comes with the data; job 5: with its go (cores left unfinished)
            // B against A delayed by DLV - 1 (index 0 = this cycle)
            if (rb_v[1][i] !== (dR == 0 ? rb_v[0][i] : hr[dR][i]) || (rb_v[1][i] && rb_d[1][i] !== (dR == 0 ? rb_d[0][i] : hd[dR][i]))
              || e_v[1][i] !== (dE == 0 ? e_v[0][i] : hv[dE][i]) || (e_v[1][i] && ed[1][i] !== (dE == 0 ? ed[0][i] : he[dE][i]))) begin
                if (CQ != 0 && job == 2 && cyc - t0 <= 12 + dE) cut = cut + 1; else shift = shift + 1; if (shift < 6 && rst_n && cyc > 40) $display("OPTION DIFFERS slice %0d cycle %0d job %0d rb %b/%b e %b/%b", i, cyc, job, rb_v[1][i], dR == 0 ? rb_v[0][i] : hr[dR][i], e_v[1][i], dE == 0 ? e_v[0][i] : hv[dE][i]); end
            fexp = flt[0][i]; for (q = 1; q <= fE; q = q + 1) fexp = fexp && hf[q][i];
            if (flt[1][i] !== fexp) begin fd = fd + 1; if (fd < 6 && cyc > 40) $display("FAULT DIFFERS slice %0d cycle %0d job %0d at go + %0d: %b", i, cyc, job, cyc - t0, flt[1][i]); end
            if (cyc < 40 || MIX != 0) begin shift = 0; cut = 0; fd = 0; end
            if (job == 1 || job == 2) begin nea = nea + e_v[0][i]; neb = neb + e_v[1][i];
                if (CQ != 0) for (q = 0; q < 2; q = q + 1) if (e_v[q][i]) $display("EP %0d %0d %0d %h", q, i, cyc - T[1], ed[q][i]); end      // for the exact check across go distances
            if (rb_v[1][i] && job >= 0) begin nrb[job] = nrb[job] + 1;
`ifdef XFIN_DLV_REPLAY
                if ((job == 0 || job == 3) && rb_d[1][i] !== np[NV][31:0]) begin err = err + 1; if (err < 6) $display("RSTD MISMATCH job %0d slice %0d", job, i); end
`endif
            end
            if (e_v[1][i] && job >= 0) begin ne[job] = ne[job] + 1;
                if ((job == 1 || job == 5) && ed[1][i][95:0] !== {tm[ed[1][i][97:96]], tm[4 + ed[1][i][97:96]], tm[8 + ed[1][i][97:96]]}) begin err = err + 1; if (err < 6) $display("E MISMATCH job %0d slice %0d", job, i); end end
        end
        if (job == 0) for (q = 0; q < 2; q = q + 1) if (first_r[q] < 0 && |rb_v[q]) first_r[q] = cyc - t0;
        if (job == 1) for (q = 0; q < 2; q = q + 1) if (|e_v[q]) begin if (first_e[q] < 0) first_e[q] = cyc - t0; last_e[q] = cyc - t0; end
        if (job >= 0 && cyc > t0 + 5) for (q = 0; q < 2; q = q + 1) if (flt[q] != 0) begin
            if (!fseen[q][job]) $display("FAULT set %0d job %0d at go + %0d slices %b", q, job, cyc - t0, flt[q]); fseen[q][job] <= 1; end
        hf[1] <= flt[0]; hr[1] <= rb_v[0]; hv[1] <= e_v[0];
        for (hh = 2; hh < 32; hh = hh + 1) begin hf[hh] <= hf[hh-1]; hr[hh] <= hr[hh-1]; hv[hh] <= hv[hh-1]; end
        for (i = 0; i < NS; i = i + 1) begin hd[1][i] <= rb_d[0][i]; he[1][i] <= ed[0][i];
            for (hh = 2; hh < 32; hh = hh + 1) begin hd[hh][i] <= hd[hh-1][i]; he[hh][i] <= he[hh-1][i]; end end
        if (cyc == T[6]) begin
            $display("DVXFINDLV dlvs=%h gap=%0d gape=%0d ord=%0d value_err=%0d differs_from_architecture=%0d rstd=%0d,%0d totals=%0d,%0d fault A=%b B=%b fault_differs=%0d first_rstd A=%0d B=%0d gf=%b eoq=%0d ecq=%0d rlv=%0d flv=%0d cal=%h mix=%0d rst=%0d,%0d gapo=%0d cut=%0d totals_job1 A=%0d B=%0d at A=%0d..%0d B=%0d..%0d",
                DLVS, gap, gape, ord, err, shift, nrb[0], nrb[3], ne[1], ne[5], fseen[0], fseen[1], fd, first_r[0], first_r[1], gf, EQ, CQ, RV, FV, dls, MIX, rstat, rstat == 0 ? 0 : rstlen, gapo, cut, nea, neb, first_e[0], last_e[0], first_e[1], last_e[1]);
            if (err == 0 && shift == 0 && !$isunknown(DLVS) && nrb[0] == NS && nrb[3] == NS && (gapo != 1200 && (CQ == 0 || nea < 4*NS) ? CQ != 0 || nea == neb : neb == 4*NS || gapo != 1200 && cut != 0) && ne[5] == 4*NS && fd == 0 && fseen[1][1:0] == 0 && (short != 0 || fseen[1][2] && fseen[1][4])) $display("PASS"); else $display("FAIL");
            $display("ARCH_CLEAN %0d", fseen[0][1:0] == 0); $finish;
        end
    end
endmodule
