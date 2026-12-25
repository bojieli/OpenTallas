`timescale 1ns/1ps
// S81-A1 SRX lock-step bench (S81-ARCH-RTL-2 11-11): rtl/test/tb_hdc_v41x_attn_s.sv plus SRX / SRXT / SRXMUT and a
// per-beat trace (BSC / BPV output beats with full data, IJ / IQ / IKV / IP input accepts).  Run SRX = 0 and SRX = n
// on the same vectors; svc_srx_lockstep.py (same dir) checks every output beat is bit-identical, scores land
// exactly n cycles later, P.V exactly 2n later, and every input accept is identical (p: n later).  -DSRX_DUT_S81
// selects the S81 copy ot_s81_svc_attn_s (OT_SVC_MERGE_H4 form).
// Streaming-engine (ot_hdc_v41x_attn_s, REPL = 2 controller + FPL/FML/NBANKP) copy of rtl/test/tb_hdc_v41x_attn_lat.sv; only the DUT module name differs.
// Performance + bit-exactness bench of ot_hdc_v41x_attn_s against tools/hdc_golden_v41.py (chunk8), driven by
// tools/rtl_hdc_v41x_attn_campaign.py.  Jobs (one layer's attention each) run back to back:
//   job_v -> q (H words) -> KV rows (NL per beat, from row 0; after q when KV_AFTER_Q) -> scores out, compared
//   -> P_DELAY cycles after the job's last score (the stream unit's softmax barrier) the probabilities
//   stream in (one word per cycle) -> pv out, compared.
// BUB > 0 inserts random bubbles on every input stream and random credit-return delays (flow-control test).
// Files (+dir=<path>): jobs.hex {pv_off, sc_off, p_off, kv_off, T} x 32 bits, q.hex, kv.hex, p.hex, sc.hex, pv.hex.
// Prints per job  V41XJOB ...  and a summary  V41XATTN ...
// PWORDS = 2: each probability handshake carries min(2, words left) consecutive words (low word first); an unused
// high word is filled with all-ones (NaN BF16) so a write from it would be visible.  +psup=<n> (default PWORDS)
// models the upstream producer: with n < PWORDS the words arrive n per cycle into a PWORDS-word buffer (it holds at
// most PWORDS words not yet accepted) and a handshake is offered only once its words have been supplied.  PWORDS = 1 at the default +psup drives exactly as before.
module tb_hdc_v41x_attn (input wire clk);
    parameter integer SRX = 0;
    parameter [1023:0] SRXT = 1024'd0;
    parameter integer SRXMUT = 0;
    parameter [63:0] SRXA = 64'd0;         // S81 DUT only: SVC-LO-STG per-tile taps (svc_srx_lockstep.py --srxa)
    parameter integer XSX = 0;             // S81 DUT only: engine XSX (svc_srx_lockstep.py --xsx)
    parameter integer BANDX = 0;           // S81 DUT only: ot_s81_svc_band form (svc_srx_lockstep.py --band)
    parameter integer BANDMUT = 0;
    parameter integer BANDM = 0;
    parameter integer BANDT = 0;
    parameter integer H = 16;
    parameter integer D = 512;
    parameter integer TD = 64;
    parameter integer NL = 4;
    parameter integer TROWS = 640;
    parameter integer SRAM_MACRO = 0;
    parameter integer NJOBMAX = 2;
    parameter integer NKV = 1280;
    parameter integer NP = 320;
    parameter integer NSC = 1280;
    parameter integer NPV = 1024;
    parameter integer KV_AFTER_Q = 1;
    parameter integer P_DELAY = 0;
    parameter integer BUB = 0;             // percent
    parameter integer MAXCYC = 200000;
    parameter integer PWORDS = 1;          // probability words per handshake
    parameter integer FPL = 3;             // add / product latencies (3/3 = as built)
    parameter integer FML = 3;
    parameter integer SC_CRED = 64;        // consumer credits (cover the score / pv round trip)
    parameter integer PV_CRED = 64;
    parameter integer NBANKP = 0;          // stationary banks (0 = as built)
    parameter integer ILV = 0;             // position-interleaved verify mode (engine ILV)
    parameter integer REPL = 0;            // engine REPL (per-tile index copies; needs ILV)
    parameter integer NSTAGE = 1;          // engine NSTAGE (2: two staging buffers; needs ILV; jobs carry no reuse flag)
    parameter integer TILE_S = 0;          // engine TILE_S (head-group tile)
    parameter integer NARROW = 0;          // engine NARROW (block counters BKW bits)
    parameter integer MFAN = 0;            // engine MFAN (per-head merge control copies)
    parameter integer F12 = 0;             // engine F12 (1.2 GHz f12 FP32 adds)
    parameter integer FPLX = 0;            // engine FPLX (lane-tree / merge add latency)
    parameter integer TRX = 0;             // engine TRX (decoded transposer selects)
    localparam integer S = D / TD;
    localparam integer NT = NL * S;
    localparam integer DPT = D / NT;
    localparam integer G = D / 32;
    localparam integer ROWW = G * 265;
    localparam integer R = TD / H;

    reg [159:0]      jobs [0:NJOBMAX-1];
    reg [D*16-1:0]   qm   [0:NJOBMAX*H-1];
    integer NJOB = NJOBMAX;
    reg [ROWW-1:0]   kvm  [0:NKV-1];
    reg [TD*16-1:0]  pm   [0:NP-1];
    reg [H*33-1:0]   scm  [0:NSC-1];
    reg [H*33-1:0]   pvm  [0:NPV-1];
    reg [1023:0] dir;
    integer seed = 1;
    integer psup = PWORDS;                 // upstream words supplied per cycle
    integer su_l0 = 0;                     // ILV: SU latency from a chain's start to its first p word
    integer p_delay = P_DELAY;             // ILV = 0: cycles from a job's last score to its first p word (+pdelay)
    initial begin
        if (!$value$plusargs("dir=%s", dir)) begin $display("+dir missing"); $finish; end
        if ($value$plusargs("seed=%d", seed)) ;
        if ($value$plusargs("njob=%d", NJOB)) ;
        if ($value$plusargs("psup=%d", psup)) ;
        if ($value$plusargs("su_l0=%d", su_l0)) ;
        if ($value$plusargs("pdelay=%d", p_delay)) ;
        $readmemh({dir, "/jobs.hex"}, jobs);
        $readmemh({dir, "/q.hex"}, qm);
        $readmemh({dir, "/kv.hex"}, kvm);
        $readmemh({dir, "/p.hex"}, pm);
        $readmemh({dir, "/sc.hex"}, scm);
        $readmemh({dir, "/pv.hex"}, pvm);
    end
    function automatic integer jT(input integer j);   jT = jobs[j][15:0];      endfunction
    function automatic bit jR(input integer j);       jR = jobs[j][16];        endfunction   // ILV: reuse staged KV
    function automatic integer jKV(input integer j);  jKV = jobs[j][63:32];    endfunction
    function automatic integer jP(input integer j);   jP = jobs[j][95:64];     endfunction
    function automatic integer jSC(input integer j);  jSC = jobs[j][127:96];   endfunction
    function automatic integer jPV(input integer j);  jPV = jobs[j][159:128];  endfunction

    reg rst_n = 1'b0;
    integer cyc = 0;

    // ---- DUT ----
    reg job_v = 0; reg [15:0] job_t = 0; wire job_ready;
    reg q_v = 0; reg [D*16-1:0] q_w = 0; wire q_ready;
    reg kv_v = 0; reg [NL-1:0] kv_m = 0; reg [NL*ROWW-1:0] kv_w = 0; wire kv_ready;
    wire sc_v; wire [15:0] sc_row; wire [NL-1:0] sc_m; wire [NL*H*32-1:0] sc_y; wire [NL*H-1:0] sc_f;
    reg sc_cr = 0;
    reg p_v = 0; reg [PWORDS*TD*16-1:0] p_w = 0; wire p_ready;
    wire pv_v; wire [7:0] pv_c; wire [NT*H*32-1:0] pv_y; wire [NT*H-1:0] pv_f;
    reg pv_cr = 0;
    wire qk_iss, pv_iss;
`ifdef SRX_DUT_S81
    ot_s81_svc_attn_s
`else
    ot_hdc_v41x_attn_s
`endif
                       #(.H(H), .D(D), .TD(TD), .NL(NL), .TROWS(TROWS),
                        .SRAM_MACRO(SRAM_MACRO != 0), .PWORDS(PWORDS), .ILV(ILV), .FPL(FPL), .FML(FML), .SC_CRED(SC_CRED), .PV_CRED(PV_CRED), .NBANKP(NBANKP), .REPL(REPL), .NSTAGE(NSTAGE), .TILE_S(TILE_S), .NARROW(NARROW), .MFAN(MFAN), .F12(F12), .FPLX(FPLX), .TRX(TRX), .SRX(SRX), .SRXT(SRXT), .SRXMUT(SRXMUT)
`ifdef SRX_DUT_S81
                        , .BANDX(BANDX), .BANDMUT(BANDMUT), .BANDM(BANDM), .BANDT(BANDT), .SRXA(SRXA), .XSX(XSX)
`endif
                        ) dut (
        .clk(clk), .rst_n(rst_n), .job_v(job_v), .job_t(job_t), .job_ready(job_ready),
        .q_v(q_v), .q_w(q_w), .q_ready(q_ready), .kv_v(kv_v), .kv_m(kv_m), .kv_w(kv_w), .kv_ready(kv_ready),
        .sc_v(sc_v), .sc_row(sc_row), .sc_m(sc_m), .sc_y(sc_y), .sc_f(sc_f), .sc_cr(sc_cr),
        .p_v(p_v), .p_w(p_w), .p_ready(p_ready), .pv_v(pv_v), .pv_c(pv_c), .pv_y(pv_y), .pv_f(pv_f),
        .pv_cr(pv_cr), .qk_iss(qk_iss), .pv_iss(pv_iss));

    // ---- driver state ----
    integer dj = 0;             // job being driven
    integer st = 0;             // 0 wait job_ready, 1 q, 2 kv, 3 wait scores, 4 p, 5 done-driving
    integer qn = 0, kvr = 0, pn = 0, pwait = 0, psupplied = 0, pnw = 0, pstep = 0, pw;
    integer enter [0:65535];    // entry cycle of each row of the job being driven (by row)
    integer sc_last_cyc [0:63];
    integer p_last_cyc [0:63];
    integer pv_last_cyc [0:63];
    integer qk_first [0:63], qk_last [0:63], pv_first [0:63], pv_last [0:63];
    integer qk_beats [0:63], pv_beats [0:63];
    // ILV driver state
    integer fj = 0, fst = 0, pj = 0, staged = 0, su_free = 0, busy_qk = 0, busy_pv = 0, first_acc = -1;
    integer p_first_cyc [0:63], su_start [0:63], job_acc [0:63];
    // ---- checker state ----
    integer sj = 0, srows = 0;  // score job / rows received
    integer vj = 0, vdims = 0;  // pv job / dims received
    integer sc_chk = 0, sc_err = 0, pv_chk = 0, pv_err = 0, nflt = 0;
    integer lat_sc_max = 0, lat_sc_min = 1 << 30, lat_pv_max = 0;
    integer ij_qk = 0, ij_pv = 0;   // job of the issue counters
    integer qk_rows_iss = 0, pv_beats_iss = 0;
    integer sc_pend = 0, pv_pend = 0, sc_hold = 0, pv_hold = 0;
    integer i, l, h, k, tt, ok;
    // mid-run resets (+rstat0=<cycle> +rstlen0=<cycles low>, also 1 and 2; none = as before): rst_n falls after the
    // edge of cycle rstat, stays low rstlen cycles, and the drivers / checkers restart from job 0
    integer rst_at [0:2], rst_len [0:2];
    integer rst_i = 0, rst_hold = 0, in_rst = 0;
    initial begin
        rst_at[0] = -1; rst_at[1] = -1; rst_at[2] = -1; rst_len[0] = 1; rst_len[1] = 1; rst_len[2] = 1;
        if ($value$plusargs("rstat0=%d", rst_at[0])) ;
        if ($value$plusargs("rstat1=%d", rst_at[1])) ;
        if ($value$plusargs("rstat2=%d", rst_at[2])) ;
        if ($value$plusargs("rstlen0=%d", rst_len[0])) ;
        if ($value$plusargs("rstlen1=%d", rst_len[1])) ;
        if ($value$plusargs("rstlen2=%d", rst_len[2])) ;
    end

    function automatic bit bub();
        bub = (BUB > 0) && (($urandom % 100) < BUB);
    endfunction

    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (cyc == 3) rst_n <= 1'b1;
        if (in_rst != 0) begin
            rst_hold = rst_hold - 1;
            if (rst_hold <= 0) begin rst_n <= 1'b1; in_rst = 0; end
        end else if (rst_i < 3 && rst_at[rst_i] >= 0 && cyc == rst_at[rst_i]) begin
            rst_n <= 1'b0; rst_hold = rst_len[rst_i]; in_rst = 1; rst_i = rst_i + 1;
            $display("RST %0d %0d", cyc, rst_hold);
        end
        // ---------------- trace ----------------
        if (rst_n && job_v && job_ready) $display("IJ %0d %h", cyc, job_t);
        if (rst_n && q_v && q_ready) $display("IQ %0d", cyc);
        if (rst_n && kv_v && kv_ready) $display("IKV %0d %h", cyc, kv_m);
        if (rst_n && p_v && p_ready) $display("IP %0d", cyc);
        if (sc_v) $display("BSC %0d %h %h %h %h", cyc, sc_row, sc_m, sc_y, sc_f);
        if (pv_v) $display("BPV %0d %h %h %h", cyc, pv_c, pv_y, pv_f);
        // ---------------- drive ----------------
        job_v <= 1'b0;
        if (ILV == 0) begin
            if (q_v && q_ready) begin qn = qn + 1; q_v <= 1'b0; end
            if (kv_v && kv_ready) begin
                for (l = 0; l < NL; l = l + 1) if (kv_m[l]) enter[kvr + l] = cyc;
                kvr = kvr + NL; kv_v <= 1'b0;
            end
            if (p_v && p_ready) begin
                pnw = (jT(dj) + R - 1) / R;
                pn = pn + ((pnw - pn < PWORDS) ? pnw - pn : PWORDS); p_v <= 1'b0; p_last_cyc[dj] = cyc;
            end
            if (rst_n && dj < NJOB) begin
                case (st)
                    0: if (job_ready && !job_v) begin
                           job_v <= 1'b1; job_t <= jT(dj); qn = 0; kvr = 0; pn = 0; st = 1;
                           qk_first[dj] = -1; pv_first[dj] = -1; qk_beats[dj] = 0; pv_beats[dj] = 0;
                       end
                    default: ;
                endcase
                if (st >= 1 && st <= 4) begin
                    // q words
                    if (qn < H && !(q_v && !q_ready) && !bub()) begin
                        q_v <= 1'b1; q_w <= qm[dj * H + qn];
                    end
                    if (qn >= H) q_v <= 1'b0;
                    // kv rows
                    if ((KV_AFTER_Q == 0 || qn >= H) && kvr < jT(dj) && !bub()) begin
                        kv_v <= 1'b1;
                        for (l = 0; l < NL; l = l + 1) begin
                            kv_m[l] <= (kvr + l) < jT(dj);
                            kv_w[l*ROWW +: ROWW] <= ((kvr + l) < jT(dj)) ? kvm[jKV(dj) + kvr + l] : {ROWW{1'b0}};
                        end
                    end
                    // probabilities after the job's last score + P_DELAY
                    if (sj > dj && pwait < p_delay) pwait = pwait + 1;
                    pnw = (jT(dj) + R - 1) / R;
                    pstep = (pnw - pn < PWORDS) ? pnw - pn : PWORDS;
                    if (psup < PWORDS && sj > dj && pwait >= p_delay && psupplied < pnw && psupplied - pn < PWORDS) psupplied = psupplied + psup;
                    if (sj > dj && pwait >= p_delay && pn < pnw && (psup >= PWORDS || psupplied >= pn + pstep) && !bub()) begin
                        p_v <= 1'b1;
                        if (PWORDS == 1) p_w <= pm[jP(dj) + pn];
                        else for (pw = 0; pw < PWORDS; pw = pw + 1)
                            p_w[pw*TD*16 +: TD*16] <= (pw < pstep) ? pm[jP(dj) + pn + pw] : {TD*16{1'b1}};
                    end
                    if (pn >= pnw && qn >= H && kvr >= jT(dj)) begin
                        dj = dj + 1; st = 0; pwait = 0; psupplied = 0;
                    end
                end
            end
        end else begin
            // ---- ILV: front driver (job, q, kv) and the SU model for the probabilities, independent ----
            if (q_v && q_ready) begin qn = qn + 1; q_v <= 1'b0; end
            if (kv_v && kv_ready) begin
                for (l = 0; l < NL; l = l + 1) if (kv_m[l]) enter[kvr - kvr % NL + l] = cyc;
                kvr = (kvr - kvr % NL + NL < jT(fj)) ? kvr - kvr % NL + NL : jT(fj);
                staged = kvr; kv_v <= 1'b0;
            end
            if (p_v && p_ready) begin
                pnw = (jT(pj) + R - 1) / R;
                pn = pn + ((pnw - pn < PWORDS) ? pnw - pn : PWORDS); p_v <= 1'b0; p_last_cyc[pj] = cyc;
                if (p_first_cyc[pj] < 0) p_first_cyc[pj] = cyc;
            end
            if (rst_n && fj < NJOB) begin
                if (fst == 0) begin
                    if (job_ready && !job_v) begin
                        job_v <= 1'b1; job_t <= {jR(fj) ? 1'b1 : 1'b0, 15'(jT(fj))}; qn = 0; fst = 1;
                        if (jR(fj)) kvr = staged; else begin kvr = 0; staged = 0; end
                        qk_first[fj] = -1; pv_first[fj] = -1; qk_beats[fj] = 0; pv_beats[fj] = 0;
                        p_first_cyc[fj] = -1; su_start[fj] = -1; job_acc[fj] = cyc;
                    end
                end else begin
                    if (qn < H && !(q_v && !q_ready) && !bub()) begin
                        q_v <= 1'b1; q_w <= qm[fj * H + qn];
                    end
                    if (qn >= H) q_v <= 1'b0;
                    if ((KV_AFTER_Q == 0 || qn >= H) && kvr < jT(fj) && !bub()) begin
                        kv_v <= 1'b1;
                        for (l = 0; l < NL; l = l + 1) begin
                            tt = kvr - kvr % NL + l;
                            kv_m[l] <= (tt >= kvr) && (tt < jT(fj));
                            kv_w[l*ROWW +: ROWW] <= ((tt >= kvr) && (tt < jT(fj))) ? kvm[jKV(fj) + tt] : {ROWW{1'b0}};
                        end
                    end
                    if (qn >= H && kvr >= jT(fj)) begin fj = fj + 1; fst = 0; end
                end
            end
            // SU: position pj's chain starts at its last score or when the previous position's p stream has
            // ended, whichever is later; its first word is offered SU_L0 cycles later, then PWORDS words per cycle
            if (rst_n && pj < NJOB && sj > pj) begin
                if (su_start[pj] < 0) su_start[pj] = (sc_last_cyc[pj] > su_free) ? sc_last_cyc[pj] : su_free;
                pnw = (jT(pj) + R - 1) / R;
                pstep = (pnw - pn < PWORDS) ? pnw - pn : PWORDS;
                if (cyc >= su_start[pj] + su_l0) begin
                    if (psupplied < pnw && psupplied - pn < PWORDS) psupplied = psupplied + psup;
                    if (pn < pnw && psupplied >= pn + pstep && !bub()) begin
                        p_v <= 1'b1;
                        if (PWORDS == 1) p_w <= pm[jP(pj) + pn];
                        else for (pw = 0; pw < PWORDS; pw = pw + 1)
                            p_w[pw*TD*16 +: TD*16] <= (pw < pstep) ? pm[jP(pj) + pn + pw] : {TD*16{1'b1}};
                    end
                end
                if (pn >= pnw) begin su_free = cyc; pj = pj + 1; pn = 0; psupplied = 0; end
            end
        end
        // ---------------- issue counters ----------------
        if (qk_iss) busy_qk = busy_qk + 1;
        if (pv_iss) busy_pv = busy_pv + 1;
        if (qk_iss) begin
            if (qk_first[ij_qk] < 0) qk_first[ij_qk] = cyc;
            qk_last[ij_qk] = cyc; qk_beats[ij_qk] = qk_beats[ij_qk] + 1;
            qk_rows_iss = qk_rows_iss + NL;
            if (qk_rows_iss >= jT(ij_qk)) begin ij_qk = ij_qk + 1; qk_rows_iss = 0; end
        end
        if (pv_iss) begin
            if (pv_first[ij_pv] < 0) pv_first[ij_pv] = cyc;
            pv_last[ij_pv] = cyc; pv_beats[ij_pv] = pv_beats[ij_pv] + 1;
            pv_beats_iss = pv_beats_iss + 1;
            if (pv_beats_iss >= ((jT(ij_pv) + TD - 1) / TD) * DPT) begin ij_pv = ij_pv + 1; pv_beats_iss = 0; end
        end
        // ---------------- check scores ----------------
        sc_cr <= 1'b0;
        if (sc_v) begin
            sc_pend = sc_pend + 1;
            for (l = 0; l < NL; l = l + 1) if (sc_m[l]) begin
                tt = sc_row + l;
                for (h = 0; h < H; h = h + 1) begin
                    sc_chk = sc_chk + 1;
                    if (scm[jSC(sj) + tt][h*33 + 32]) begin
                        nflt = nflt + 1;
                        if (!sc_f[l*H + h]) begin
                            sc_err = sc_err + 1;
                            if (sc_err < 8) $display("SC MISS-FAULT job %0d row %0d head %0d", sj, tt, h);
                        end
                    end else if (sc_f[l*H + h] || sc_y[(l*H + h)*32 +: 32] !== scm[jSC(sj) + tt][h*33 +: 32]) begin
                        sc_err = sc_err + 1;
                        if (sc_err < 8) $display("SC MISMATCH job %0d row %0d head %0d got %08x f%0d exp %08x", sj, tt, h,
                                                 sc_y[(l*H + h)*32 +: 32], sc_f[l*H + h], scm[jSC(sj) + tt][h*33 +: 32]);
                    end
                end
                if (cyc - enter[tt] > lat_sc_max && sj == dj) lat_sc_max = cyc - enter[tt];
                if (cyc - enter[tt] < lat_sc_min && sj == dj) lat_sc_min = cyc - enter[tt];
                srows = srows + 1;
            end
            if (srows >= jT(sj)) begin sc_last_cyc[sj] = cyc; sj = sj + 1; srows = 0; end
        end
        if (sc_pend > 0) begin
            if (sc_hold > 0) sc_hold = sc_hold - 1;
            else begin sc_cr <= 1'b1; sc_pend = sc_pend - 1; if (BUB > 0) sc_hold = $urandom % 4; end
        end
        // ---------------- check pv ----------------
        pv_cr <= 1'b0;
        if (pv_v) begin
            pv_pend = pv_pend + 1;
            for (k = 0; k < NT; k = k + 1) begin
                tt = k * DPT + pv_c;
                for (h = 0; h < H; h = h + 1) begin
                    pv_chk = pv_chk + 1;
                    if (pvm[jPV(vj) + tt][h*33 + 32]) begin
                        nflt = nflt + 1;
                        if (!pv_f[k*H + h]) begin
                            pv_err = pv_err + 1;
                            if (pv_err < 8) $display("PV MISS-FAULT job %0d dim %0d head %0d", vj, tt, h);
                        end
                    end else if (pv_f[k*H + h] || pv_y[(k*H + h)*32 +: 32] !== pvm[jPV(vj) + tt][h*33 +: 32]) begin
                        pv_err = pv_err + 1;
                        if (pv_err < 8) $display("PV MISMATCH job %0d dim %0d head %0d got %08x f%0d exp %08x", vj, tt, h,
                                                 pv_y[(k*H + h)*32 +: 32], pv_f[k*H + h], pvm[jPV(vj) + tt][h*33 +: 32]);
                    end
                end
            end
            vdims = vdims + NT;
            if (vdims >= D) begin
                pv_last_cyc[vj] = cyc;
                if (cyc - p_last_cyc[vj] > lat_pv_max) lat_pv_max = cyc - p_last_cyc[vj];
                $display("V41XJOB job=%0d T=%0d qk_first=%0d qk_last=%0d qk_beats=%0d pv_first=%0d pv_last=%0d pv_beats=%0d last_score=%0d last_p=%0d last_pv=%0d",
                         vj, jT(vj), qk_first[vj], qk_last[vj], qk_beats[vj], pv_first[vj], pv_last[vj], pv_beats[vj],
                         sc_last_cyc[vj], p_last_cyc[vj], cyc);
                vj = vj + 1; vdims = 0;
            end
        end
        if (pv_pend > 0) begin
            if (pv_hold > 0) pv_hold = pv_hold - 1;
            else begin pv_cr <= 1'b1; pv_pend = pv_pend - 1; if (BUB > 0) pv_hold = $urandom % 4; end
        end
        if (in_rst != 0) begin
            // restart: every driver / checker variable back to its initial value (the last assignment of the cycle)
            job_v <= 1'b0; q_v <= 1'b0; kv_v <= 1'b0; p_v <= 1'b0; sc_cr <= 1'b0; pv_cr <= 1'b0;
            dj = 0; st = 0; qn = 0; kvr = 0; pn = 0; pwait = 0; psupplied = 0; pnw = 0;
            fj = 0; fst = 0; pj = 0; staged = 0; su_free = 0;
            sj = 0; srows = 0; vj = 0; vdims = 0; ij_qk = 0; ij_pv = 0; qk_rows_iss = 0; pv_beats_iss = 0;
            sc_pend = 0; pv_pend = 0; sc_hold = 0; pv_hold = 0;
        end
        if (vj >= NJOB || cyc >= MAXCYC) begin
            $display("V41XATTN jobs=%0d sc_checked=%0d sc_errors=%0d pv_checked=%0d pv_errors=%0d faults=%0d lat_score_max=%0d lat_score_min=%0d lat_pv_max=%0d cycles=%0d timeout=%0d",
                     vj, sc_chk, sc_err, pv_chk, pv_err, nflt, lat_sc_max, lat_sc_min, lat_pv_max, cyc, cyc >= MAXCYC);
            if (ILV != 0) begin
                for (i = 0; i < vj; i = i + 1)
                    $display("V41XPOS job=%0d accept=%0d su_start=%0d p_first=%0d p_last=%0d", i, job_acc[i], su_start[i],
                             p_first_cyc[i], p_last_cyc[i]);
                $display("V41XILV su_l0=%0d qk_beats=%0d pv_beats=%0d busy=%0d cycles=%0d", su_l0, busy_qk, busy_pv,
                         busy_qk + busy_pv, cyc);
            end
`ifdef OT_ATTN_SETCHECK
            $display("V41XSETCHK loads=%0d reads=%0d errors=%0d", dut.sck_ld, dut.sck_reads, dut.sck_errors);
`endif
            $finish;
        end
    end
endmodule
