`timescale 1ns/1ps
// OT_S81SL_LEP_RXQ1 lockstep: DUT = the lep top with the define, reference = the same file without it (modules renamed ref_*), same inputs.
// Frames on both lane pairs (random lane skew and gaps, ring / landed / tagged / index-tree / query frames) plus replay beats.  Every edge:
//   ri, mu_rt, ml_wv, ml_wd, mcol-type faults, ca, cb, ql of the DUT = reference EXP edges earlier (EXP = 1);
//   li*_r, rxv, rxvb = reference on the same edge, the transmit lanes = reference TXN edges earlier (TXP) (query frames carry relay count 0 here; a relayed one is + 1).
// ERR = 1 injects parity / pairing / replay-collision errors: both must raise fault, the DUT 0 or 1 edges later.
`ifndef LEP_TOP
`define LEP_TOP ot_s81sl_lep_mu_ab_idxq
`endif
`define CAT2(a,b) a``b
`define REF(x) `CAT2(ref_,x)
`ifdef LEP_TPR
 `define CAN tp_o
`else
 `define CAN ca
`endif
module tb_lep_rxq;
    parameter integer N = 60000;
    // plusargs, so that one build serves many cases
    integer SEED = 1, EXP = 1, ERR = 0, GAP = 4,
        TXN = 0,           // +TXN: transmit lanes of the DUT = reference TXN edges earlier (OT_S81SL_LEP_TXP<TXN>)
        OWN = 0;           // +OWN=1: each side gets the credits of its own transmit beats back (random return delay): beat order and count, not edges
    localparam integer H = 552, TG = 1045;
    reg clk = 0, rst_n = 0; always #1 clk = ~clk;
    reg [3:0] lv; reg [552:0] ld [0:3]; reg ml_rv; reg [1103:0] ml_rd; reg [1103:0] ro; reg [33:0] mu_c; reg [275:0] tl;
    wire [1103:0] ri [0:1], mlwd [0:1]; wire [31:0] rt [0:1]; wire mlwv [0:1], flt [0:1];
    wire [3:0] lr [0:1]; wire [1:0] rxv [0:1], rxvb [0:1]; wire [3:0] lov [0:1]; wire [552:0] lod [0:1][0:3]; reg [3:0] lor [0:1];
    wire [275:0] ca [0:1], cb [0:1]; wire [512:0] ql [0:1];
`ifdef LEP_HAS_Q
 `define QP(k) .tm(276'd0), .qc(258'd0), .ql(ql[k]),
`else
 `define QP(k)
    assign ql[0] = 0; assign ql[1] = 0;
`endif
`ifdef LEP_HAS_CB
 `define CBP(k) .cb(cb[k]),
`else
 `define CBP(k)
    assign cb[0] = 0; assign cb[1] = 0;
`endif
`ifdef LEP_HST
 `define HSP .l0_st(2'd0), .l1_st(2'd0), .t_host(77'd0), .t_kd(54'd0), .f_host(), .f_lf(), .f_ks(),
`else
 `define HSP
`endif
`ifdef LEP_HST
 `define TLP .tp_i(tl),
`elsif LEP_HAS_TL
 `define TLP .tl(tl),
`else
 `define TLP
`endif
`ifdef LEP_NO_RT
 `define RTP(k)
    assign rt[0] = 0; assign rt[1] = 0;
`else
 `define RTP(k) .mu_rt(rt[k]),
`endif
`define INST(M, I, k) M #(.CRED(12), .DR(12), .DT(512), .IN_PIPE(1), .NATIVE32(1), .NB(80), .RX_SRAM(1), .SRAM(1)) I ( \
    .clk(clk), .rst_n(rst_n), .ro(ro), .ri(ri[k]), .lo0_v(lov[k][0]), .lo0_r(lor[k][0]), .lo0_d(lod[k][0]), .lo1_v(lov[k][1]), .lo1_r(lor[k][1]), .lo1_d(lod[k][1]), \
    .li0_v(lv[0]), .li0_r(lr[k][0]), .li0_d(ld[0]), .li1_v(lv[1]), .li1_r(lr[k][1]), .li1_d(ld[1]), .rxv(rxv[k]), \
    .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .mu_c(mu_c), `RTP(k) .ml_wv(mlwv[k]), .ml_wd(mlwd[k]), \
    .ml_rv(ml_rv), .ml_rd(ml_rd), .ml_f(1'b0), .lo2_v(lov[k][2]), .lo2_r(lor[k][2]), .lo2_d(lod[k][2]), .lo3_v(lov[k][3]), .lo3_r(lor[k][3]), .lo3_d(lod[k][3]), \
    .li2_v(lv[2]), .li2_r(lr[k][2]), .li2_d(ld[2]), .li3_v(lv[3]), .li3_r(lr[k][3]), .li3_d(ld[3]), .rxvb(rxvb[k]), .l2_f(3'd0), .l3_f(3'd0), \
    `TLP `HSP `CBP(k) `QP(k) .`CAN(ca[k]), .fault(flt[k]));
    `INST(`REF(`LEP_TOP), u_ref, 0)
    `INST(`LEP_TOP, u_dut, 1)

    // per lane arrival calendar: slot s releases at s; one lane of the pair lands exactly at s, the other 0..5 edges earlier (order kept)
    reg       cv [0:3][0:N+63]; reg [552:0] cd [0:3][0:N+63]; reg rv [0:N+63]; reg [1103:0] rd [0:N+63];
    integer last [0:3]; integer s, p, k, w, a0, a1, kind, qleft, nrel, nland, nidx, nq, nrep, ntag, inj;
    reg [1103:0] fr; reg par;
    function automatic [1103:0] rnd1104(); begin for (int i = 0; i < 35; i++) rnd1104[32*i +: 32] = $urandom; end endfunction
    initial begin
        void'($value$plusargs("SEED=%d", SEED)); void'($value$plusargs("EXP=%d", EXP)); void'($value$plusargs("ERR=%d", ERR));
        void'($value$plusargs("GAP=%d", GAP)); void'($value$plusargs("TXN=%d", TXN)); void'($value$plusargs("OWN=%d", OWN));
        void'($urandom(SEED)); nrel = 0; nland = 0; nidx = 0; nq = 0; nrep = 0; ntag = 0; inj = 0; qleft = 0;
        for (s = 0; s < N + 64; s++) begin rv[s] = 0; rd[s] = 0; for (k = 0; k < 4; k++) begin cv[k][s] = 0; cd[k][s] = 0; end end
        for (k = 0; k < 4; k++) last[k] = 60;
        for (s = 70; s < N; s++) begin
            kind = $urandom % (GAP + 8); p = $urandom % 2; fr = rnd1104(); par = $urandom;
            if (kind >= 8) continue;
            if (kind == 7) begin rv[s+1] = 1; rd[s+1] = fr; rd[s+1][0] = 1; if ($urandom % 4 != 0) begin rd[s+1][3:1] = 3'd1; rd[s+1][TG] = 1; end nrep++; continue; end
            if (kind == 6 && `ifdef LEP_HAS_CB 1 `else p == 0 `endif ) begin fr[3:0] = {3'd5, 1'b0}; fr[4] = 1; fr[9:8] = `ifdef LEP_HAS_CB p ? 2'd2 : 2'd3 `else 2'd2 `endif ; nidx++; end
`ifdef LEP_HAS_Q
            else if (kind == 5) begin p = 1; fr[3:0] = {3'd6, 1'b0}; fr[4] = 1;
                if (qleft == 0) begin qleft = 1 + $urandom % 4; fr[4 + 509 +: 4] = 4'd10; fr[4 + 481 +: 12] = 12'(qleft); fr[4 + 5 +: 4] = 4'd0; end else qleft--;
                nq++; end
`endif
            else begin
                fr[0] = 1; fr[TG] = 0; fr[TG+1] = $urandom;
                if ($urandom % 4 != 0) begin fr[3:1] = ($urandom % 2) ? 3'd2 : 3'd1; fr[TG] = 1; ntag++; if (fr[TG+1]) begin nland++; if ($urandom % 2) begin rv[s+1] = 1; rd[s+1] = rnd1104(); rd[s+1][0] = 1; nrep++; end end end
            end
            a0 = s; a1 = s - $urandom % 6; if ($urandom % 2) begin a0 = a1; a1 = s; end
            if (a0 <= last[2*p]) a0 = last[2*p] + 1; if (a1 <= last[2*p+1]) a1 = last[2*p+1] + 1;
            if (a0 > s || a1 > s) $fatal(1, "calendar");
            last[2*p] = a0; last[2*p+1] = a1; nrel++;
            cv[2*p][a0] = 1; cd[2*p][a0] = {par, fr[551:0]}; cv[2*p+1][a1] = 1; cd[2*p+1][a1] = {par, fr[1103:552]};
        end
        if (ERR == 1) cd[1][last[1]][552] = ~cd[1][last[1]][552];                       // last pair-A frame: halves of two frames
        if (ERR == 2) for (s = N / 2; s < N && inj == 0; s++) if (cv[0][s] && cv[1][s] && cd[0][s][0] && !(cd[1][s][TG-552])) begin rv[s+1] = 1; inj = 1; end   // replay on a cut-through beat
    end
    integer pend [0:1][0:3] = '{default: 0}; integer nref [0:3] = '{default: 0}, ndut [0:3] = '{default: 0};
    integer hold = 1, nro = 0, queued = 0, seqbad = 0; reg txbad = 0; reg [552:0] sq [0:3][$], dq [0:3][$];
    reg [3:0] h_lv [0:7]; reg [552:0] h_ld [0:7][0:3];
    integer cyc = 0, bad = 0, first = -1, fr0 = -1, fr1 = -1, cmp = 0, live = 0;
    reg [1103:0] dri, dml; reg [31:0] drt; reg dwv; reg [275:0] dca, dcb; reg [512:0] dql;
    reg [1103:0] h_ri [0:3], h_ml [0:3]; reg [31:0] h_rt [0:3]; reg h_wv [0:3]; reg [275:0] h_ca [0:3], h_cb [0:3]; reg [512:0] h_ql [0:3];
    always @(posedge clk) begin
        cyc <= cyc + 1; rst_n <= cyc >= 10;
        for (int j = 0; j < 4; j++) begin lv[j] <= cyc < N && cv[j][cyc]; ld[j] <= cd[j][cyc < N ? cyc : 0]; end
        ml_rv <= cyc < N && rv[cyc]; ml_rd <= rd[cyc < N ? cyc : 0];
        ro <= 0; mu_c <= 0; tl <= 0;
        if (cyc > 60 && cyc < N && (cyc % 2000 < 700 ? $urandom % 8 != 0 : $urandom % 6 == 0) && queued < 480) begin ro <= rnd1104(); ro[3:0] <= $urandom % 2 ? 4'b0101 : 4'b0011; nro = nro + 1; end
        if (cyc > 60 && cyc < N && cyc % 1000 == 300) mu_c <= {21'($urandom), 10'd5, 1'($urandom), 1'($urandom), 1'b1};     // tag window, user 5, pair A or B
        for (int j = 0; j < 2; j++) begin
            for (int l = 0; l < 4; l++) if (lov[OWN ? j : 0][l] === 1'b1) pend[j][l] = pend[j][l] + 1;
            for (int l = 0; l < 4; l++) begin lor[j][l] <= 0;
                if (pend[j][l] > 0 && ((OWN ? $urandom : hold) % 3 != 0)) begin pend[j][l] = pend[j][l] - 1; lor[j][l] <= 1; end end
        end
        hold = $urandom;
        if (OWN != 0) for (int l = 0; l < 4; l++) begin
            if (lov[0][l]) begin sq[l].push_back(lod[0][l]); nref[l]++; end
            if (lov[1][l]) begin dq[l].push_back(lod[1][l]); ndut[l]++; end
            while (sq[l].size() > 0 && dq[l].size() > 0) if (sq[l].pop_front() !== dq[l].pop_front()) seqbad++;
        end
        queued = nro - nref[0] - nref[2];
        for (int i = 7; i > 0; i--) begin h_lv[i] = h_lv[i-1]; for (int l = 0; l < 4; l++) h_ld[i][l] = h_ld[i-1][l]; end
        h_lv[0] = lov[0]; for (int l = 0; l < 4; l++) h_ld[0][l] = lod[0][l];
        if (OWN == 0) for (int l = 0; l < 4; l++) if (lov[0][l]) nref[l]++;
        txbad = OWN == 0 && (lov[1] !== h_lv[TXN] || lod[1][0] !== h_ld[TXN][0] || lod[1][1] !== h_ld[TXN][1] || lod[1][2] !== h_ld[TXN][2] || lod[1][3] !== h_ld[TXN][3]);
        for (int i = 3; i > 0; i--) begin h_ri[i] = h_ri[i-1]; h_ml[i] = h_ml[i-1]; h_rt[i] = h_rt[i-1]; h_wv[i] = h_wv[i-1]; h_ca[i] = h_ca[i-1]; h_cb[i] = h_cb[i-1]; h_ql[i] = h_ql[i-1]; end
        h_ri[0] = ri[0]; h_ml[0] = mlwd[0]; h_rt[0] = rt[0]; h_wv[0] = mlwv[0]; h_ca[0] = ca[0]; h_cb[0] = cb[0]; h_ql[0] = ql[0];
        if (cyc > 40) begin
            cmp <= cmp + 1; live <= live + ri[1][0];
            if (ri[1] !== h_ri[EXP] || rt[1] !== h_rt[EXP] || mlwv[1] !== h_wv[EXP] || mlwd[1] !== h_ml[EXP] || ca[1] !== h_ca[EXP] || cb[1] !== h_cb[EXP] || ql[1] !== h_ql[EXP]
                || lr[0] !== lr[1] || rxv[0] !== rxv[1] || rxvb[0] !== rxvb[1] || txbad) begin
                bad <= bad + 1; if (first < 0) begin first <= cyc;
                    $display("MISMATCH cyc=%0d ri=%0d rt=%0d wv=%0d wd=%0d ca=%0d cb=%0d ql=%0d lr=%0d lo=%0d", cyc, ri[1] !== h_ri[EXP], rt[1] !== h_rt[EXP], mlwv[1] !== h_wv[EXP],
                             mlwd[1] !== h_ml[EXP], ca[1] !== h_ca[EXP], cb[1] !== h_cb[EXP], ql[1] !== h_ql[EXP], lr[0] !== lr[1], txbad); end
            end
            if (flt[0] && fr0 < 0) fr0 <= cyc; if (flt[1] && fr1 < 0) fr1 <= cyc;
        end
        if (cyc == N + 2500) begin
            $display("LEP_RXQ top cycles=%0d frames=%0d tagged=%0d landed=%0d idx=%0d q=%0d replay=%0d ri_beats=%0d mismatches=%0d first=%0d fault_ref=%0d fault_dut=%0d tx_ref=%0d/%0d tx_dut=%0d seqbad=%0d",
                     cmp, nrel, ntag, nland, nidx, nq, nrep, live, bad, first, fr0, fr1, nref[0], nref[2], ndut[0], seqbad);
            if (bad == 0 && seqbad == 0 && nref[0] + nref[2] == nro && nref[0] > N / 20 && nref[2] > N / 50 && (OWN == 0 || (nref[0] == ndut[0] && nref[1] == ndut[1] && nref[2] == ndut[2] && nref[3] == ndut[3])) && nland > 100 && nrep > 100 && nidx > 100 && live > N / 10 && (ERR == 0 ? (fr0 < 0 && fr1 < 0) : (fr0 > 0 && fr1 >= fr0 && fr1 <= fr0 + 1)))
                $display("LEP_RXQ PASS"); else $display("LEP_RXQ FAIL");
            $finish;
        end
    end
endmodule
