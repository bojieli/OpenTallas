`timescale 1ns/1ps
// Gate of the latency-insensitive cfg ROM read (LI-ROMREAD 2026-12-06): ot_s81_cfg7_seq_li / _li_bf / _li_bfp driving seven
// synchronous ROM models (rd_out = the word at the edge ce is sampled, held otherwise: the ot_rom_4096x72_m8 timing, LAYOUT 1
// image) through PER-ROM stage chains: Df(b) stages on {a, ce_b} to ROM b, Dr(b) stages on {q_b, rv_b} back, each 0..NLAT, re-drawn
// per trial (trial 0: all 0, 1: all NLAT, 2: 6..0 so that seven words arrive on one edge, 3: full extent 1,024 phases, others random).
// The stage flops are never initialised (X until flushed).  Scoreboard (event based, no cycle lockstep): every load the tile
// starts must deliver exactly its 25 words, in order, with the reference payload (np OR-ed into word 16); go_e = go + 4 edges
// and the phase's class-valid bit; go_tag; no fault in clean traffic; busy clears in bounded time; BFP: the 82-bit descriptor
// and f_prog lockstep against ot_s81_bf_prog_seq.  Directed: latest-broadcast-wins / second-broadcast fault, go before the load
// finished = fault, PQ 1 held loads and go guard, a valid with no outstanding read is ignored, resets in the middle of a load.
// TB_LI_SKEW=s: q_b up to s stages earlier or later than rv_b (tolerance, must PASS for s <= 3).
// Negative controls (must FAIL): TB_LI_MUT_DLATE / TB_LI_MUT_DEARLY (data 4 stages later / earlier than its valid on one ROM),
// TB_LI_MUT_DROP (one valid dropped), TB_LI_MUT_ASKEW (address one stage behind its ce on ROM 0), and the RTL mutants
// OT_S81_CFG7_LI_MUT_NOWAIT / _ORDER / _NOOUT / _NOFAULT / _NOBOOTQ / _NOGUARD (PQ 1) / _ROW (BFP).
module tb_ot_s81_cfg7_seq_li;
    parameter integer PQ = 0;
    parameter integer NLAT = 8;
    parameter integer NTRIAL = 10;
    parameter integer SEED = 1;
`ifdef TB_LI_SKEW
    localparam integer SK = `TB_LI_SKEW;
`else
    localparam integer SK = 0;
`endif
`ifdef TB_LI_BFP
    localparam integer BFP = 1;
`else
    localparam integer BFP = 0;
`endif
    localparam integer PHW = 10, CW = 25, NW = CW << PHW, DMAX = 40, GG = 13;
    reg clk = 0;
    always #0.416667 clk = ~clk;
    reg rst_n = 0, cfg_go = 0, go = 0;
    reg [PHW-1:0] phase = 0;
    reg [2:0] np = 0;
    reg [1:0] ef = 2'b11;
    reg [31:0] rng;
    function [31:0] nx(input [31:0] r); nx = {r[30:0], r[31] ^ r[21] ^ r[1] ^ r[0]}; endfunction
    // ---- content ----
    reg [81:0] dtab [0:(1<<PHW)-1];
    reg [71:0] mem [0:6][0:4095];
    function [47:0] word_at(input integer g);
        reg [47:0] w;
        begin
            w = {16'(g ^ 16'hb51d), 16'(g * 37 + 19), 16'(g * 73 + 7)};
            if (g % 25 >= 8 && g % 25 < 16) w[0] = (g / 25) % 3 != 0;   // class-valid bits: every third phase inactive
            word_at = w;
        end
    endfunction
    integer g, p, k;
    initial begin
        rng = 32'h5eed1015;
        for (p = 0; p < (1 << PHW); p = p + 1) begin : dt
            reg [81:0] d; reg [13:0] n; reg [7:0] per, off;
            rng = nx(rng); n = 14'(rng % 24); rng = nx(rng); per = 8'(2 + rng % 6); rng = nx(rng); off = 8'(1 + rng % 9);
            rng = nx(rng);
            d = 82'd0;
            d[13:0] = n; d[14] = rng[0]; d[22:15] = off; d[30:23] = per; d[44:31] = 14'(rng[15:2]); d[58:45] = 14'h7f;
            d[59] = rng[16]; d[61:60] = 2'(rng[18:17] % 2); d[68:66] = 3'(rng[21:19] % 3); d[71:69] = 3'd7; d[75:72] = rng[0] ? 4'hf : 4'h7;
            dtab[p] = d;
        end
        for (g = 0; g < NW; g = g + 1) begin : ct
            reg [71:0] w;
            p = g / CW; k = g % CW;
            w[47:0] = word_at(g);
            w[71:48] = (k < 4) ? 24'({14'd0, dtab[p]} >> (24 * k)) : 24'(g * 131 + 5);
            mem[k % 7][4 * p + k / 7] = w;
        end
    end
    // ---- DUT ----
    wire [11:0] a;
    wire [6:0] ce;
    wire [53:0] cfg;
    wire ge;
    wire [1:0] st, gtag;
    wire [37:0] fp;
    wire [71:0] qs [0:6];
    wire [6:0] rvs;
`ifdef TB_LI_BFP
    initial if (PQ != 0) $fatal(1, "TB_LI_BFP is the PQ 0 master");
    assign gtag = 2'd0;
    ot_s81_cfg7_seq_li_bfp dut (.clk(clk), .rst_n(rst_n), .lc({np, phase, cfg_go, go}), .a(a),
        .ce0(ce[0]), .ce1(ce[1]), .ce2(ce[2]), .ce3(ce[3]), .ce4(ce[4]), .ce5(ce[5]), .ce6(ce[6]),
        .q0(qs[0]), .q1(qs[1]), .q2(qs[2]), .q3(qs[3]), .q4(qs[4]), .q5(qs[5]), .q6(qs[6]),
        .rv0(rvs[0]), .rv1(rvs[1]), .rv2(rvs[2]), .rv3(rvs[3]), .rv4(rvs[4]), .rv5(rvs[5]), .rv6(rvs[6]),
        .cfg(cfg), .go_e(ge), .st(st), .f_prog(fp));
`define LDP dut.u_ld
`elsif TB_LI_BF
    initial if (PQ != 0) $fatal(1, "TB_LI_BF is the PQ 0 master");
    assign gtag = 2'd0; assign fp = 38'd0;
    ot_s81_cfg7_seq_li_bf dut (.clk(clk), .rst_n(rst_n), .lc({np, phase, cfg_go, go}), .a(a),
        .ce0(ce[0]), .ce1(ce[1]), .ce2(ce[2]), .ce3(ce[3]), .ce4(ce[4]), .ce5(ce[5]), .ce6(ce[6]),
        .q0(qs[0][47:0]), .q1(qs[1][47:0]), .q2(qs[2][47:0]), .q3(qs[3][47:0]), .q4(qs[4][47:0]), .q5(qs[5][47:0]), .q6(qs[6][47:0]),
        .rv0(rvs[0]), .rv1(rvs[1]), .rv2(rvs[2]), .rv3(rvs[3]), .rv4(rvs[4]), .rv5(rvs[5]), .rv6(rvs[6]),
        .cfg(cfg), .go_e(ge), .st(st));
`define LDP dut.u_impl
`else
    assign fp = 38'd0;
    ot_s81_cfg7_seq_li #(.PQ(PQ)) dut (.clk(clk), .rst_n(rst_n), .lc({np, phase, cfg_go, go}), .a(a),
        .ce0(ce[0]), .ce1(ce[1]), .ce2(ce[2]), .ce3(ce[3]), .ce4(ce[4]), .ce5(ce[5]), .ce6(ce[6]),
        .q0(qs[0][47:0]), .q1(qs[1][47:0]), .q2(qs[2][47:0]), .q3(qs[3][47:0]), .q4(qs[4][47:0]), .q5(qs[5][47:0]), .q6(qs[6][47:0]),
        .rv0(rvs[0]), .rv1(rvs[1]), .rv2(rvs[2]), .rv3(rvs[3]), .rv4(rvs[4]), .rv5(rvs[5]), .rv6(rvs[6]),
        .cfg(cfg), .go_e(ge), .st(st), .ef(ef), .go_tag(gtag));
`define LDP dut.u_impl
`endif
    // ---- per-ROM stage chains, ROM models, ROM-side valid flops ----
    integer DFC [0:6], DFA [0:6], DRQ [0:6], DRV [0:6];
    reg [6:0] spur = 7'd0;
    integer nrv = 0, dropn = -1;
    genvar b;
    generate for (b = 0; b < 7; b = b + 1) begin : g_rom
        reg [12:0] fch [0:DMAX-1];
        reg [72:0] rch [0:DMAX-1];
        reg [71:0] qrom;
        integer i;
        wire [12:0] f0 = {ce[b], a};
        wire ce_rom = (DFC[b] == 0) ? f0[12] : fch[DFC[b]-1][12];
        wire [11:0] a_rom = (DFA[b] == 0) ? f0[11:0] : fch[DFA[b]-1][11:0];
        wire [0:0] rvl;
        ot_s81_cfg7_rv u_rv (.clk(clk), .ce(ce_rom), .rv(rvl));
        wire [72:0] r0 = {rvl, qrom};
        always @(posedge clk) begin
            fch[0] <= f0; rch[0] <= r0;
            for (i = 1; i < DMAX; i = i + 1) begin fch[i] <= fch[i-1]; rch[i] <= rch[i-1]; end
            if (ce_rom === 1'b1) qrom <= mem[b][a_rom];
        end
        assign qs[b] = (DRQ[b] == 0) ? r0[71:0] : rch[DRQ[b]-1][71:0];
        wire rv_raw = (DRV[b] == 0) ? r0[72] : rch[DRV[b]-1][72];
        reg drop_now = 0;
        assign rvs[b] = (rv_raw & ~drop_now) | spur[b];
    end endgenerate
    // one valid dropped (TB_LI_MUT_DROP): the dropn-th valid seen at the sequencer pins
    wire [6:0] rv_all = {g_rom[6].rv_raw, g_rom[5].rv_raw, g_rom[4].rv_raw, g_rom[3].rv_raw, g_rom[2].rv_raw, g_rom[1].rv_raw, g_rom[0].rv_raw};
    integer vb;
    always @(negedge clk) begin
        g_rom[2].drop_now = 0;
        if (rst_n && g_rom[2].rv_raw === 1'b1) begin
            nrv = nrv + 1;
            if (nrv == dropn) g_rom[2].drop_now = 1;
        end
    end
    // ---- scoreboard ----
    reg [PHW-1:0] xq_ph [0:3]; reg [2:0] xq_np [0:3];
    integer xq_w = 0, xq_r = 0, xcnt = 0, worst_load = 0;
    integer xq_t [0:3];
    integer words = 0, loads = 0, gos = 0, admits = 0, faults_seen = 0, checks = 0, cyc = 0, multi_ce = 0, reads = 0;
    reg [PHW-1:0] last_done_ph; reg last_done_v = 0;
    reg chk_go = 0; reg exp_act = 0; reg exp_nofault = 1;
    reg [3:0] gsh = 0;
    reg [1:0] stag = 0;
    wire [47:0] xw = word_at(xq_ph[xq_r[1:0]] * CW + xcnt) | ((xcnt == 16) ? {42'd0, xq_np[xq_r[1:0]], 3'd0} : 48'd0);
    wire rel = `LDP.rst_c;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            xq_w = 0; xq_r = 0; xcnt = 0; gsh <= 0; stag <= 0; last_done_v = 0;
        end else begin
            cyc = cyc + 1;
            if (|ce) begin reads = reads + 1; if ((ce & (ce - 7'd1)) != 0) multi_ce = multi_ce + 1; end
            if (rel && `LDP.ld_start) begin
                xq_ph[xq_w[1:0]] = `LDP.sph; xq_np[xq_w[1:0]] = `LDP.cfg_go ? `LDP.cfg_np : `LDP.np_q;
                xq_t[xq_w[1:0]] = cyc; xq_w = xq_w + 1; loads = loads + 1;
                if (xq_w - xq_r > 2) $fatal(1, "LI FAIL: three loads in flight");
            end
            if (cfg[53] === 1'bx || ge === 1'bx || st[0] === 1'bx || st[1] === 1'bx) $fatal(1, "LI FAIL: X on an output cyc=%0d", cyc);
            if (cfg[53]) begin
                checks = checks + 1;
                if (xq_w == xq_r) $fatal(1, "LI FAIL: word with no load in flight cyc=%0d a=%0d", cyc, cfg[4:0]);
                if (cfg[4:0] !== 5'(xcnt) || cfg[52:5] !== xw)
                    $fatal(1, "LI FAIL: word mismatch cyc=%0d phase=%0d: dut a%0d %h, expected a%0d %h", cyc, xq_ph[xq_r[1:0]], cfg[4:0], cfg[52:5], xcnt, xw);
                words = words + 1; xcnt = xcnt + 1;
                if (xcnt == CW) begin if (cyc - xq_t[xq_r[1:0]] > worst_load) worst_load = cyc - xq_t[xq_r[1:0]]; last_done_ph = xq_ph[xq_r[1:0]]; last_done_v = 1; xq_r = xq_r + 1; xcnt = 0; end
            end
            gsh <= {gsh[2:0], go & `LDP.rst_p};
            if (gsh[3]) begin
                gos = gos + 1;
                if (PQ != 0 && gtag !== stag) $fatal(1, "LI FAIL: go_tag %0d, spine tag %0d cyc=%0d", gtag, stag, cyc);
                stag <= stag + 2'd1;
            end
            if (chk_go && ge !== (gsh[3] && exp_act)) $fatal(1, "LI FAIL: go_e %b, expected %b (go + 4 edges, class-valid %b) cyc=%0d", ge, gsh[3] && exp_act, exp_act, cyc);
            if (!chk_go && ge && !gsh[3]) $fatal(1, "LI FAIL: go_e without go cyc=%0d", cyc);
            if (ge) admits = admits + 1;
            if (exp_nofault && st[1]) $fatal(1, "LI FAIL: unexpected fault cyc=%0d", cyc);
        end
    end
`ifdef TB_LI_BFP
    // programme lockstep: reference producer on the DUT's go_e and the phase's descriptor
    reg [PHW-1:0] cur = 0;
    wire [37:0] rfp; wire rpf;
    ot_s81_bf_prog_seq ref_prog (.ck(clk), .rst_n(dut.rn), .go(ge), .desc(dtab[cur]), .f_prog(rfp), .fault(rpf));
    integer nissue = 0;
    always @(posedge clk) if (rst_n && dut.rn) begin
        if (chk_go && fp !== rfp) $fatal(1, "LI FAIL: BFP f_prog mismatch cyc=%0d %h ref %h", cyc, fp, rfp);
        if (fp[0]) nissue = nissue + 1;
    end
`endif
    // ---- stimulus ----
    task tick; @(negedge clk); endtask
    integer maxloop = 0, t0, tmo, n, tr, i, h, lt;
    task set_lat(input integer mode);
        integer bb, s;
        begin
            maxloop = 0;
            for (bb = 0; bb < 7; bb = bb + 1) begin
                rng = nx(rng); DFC[bb] = rng[15:0] % (NLAT + 1);
                rng = nx(rng); DRQ[bb] = rng[15:0] % (NLAT + 1);
                if (mode == 0) begin DFC[bb] = 0; DRQ[bb] = 0; end
                if (mode == 1) begin DFC[bb] = NLAT; DRQ[bb] = NLAT; end
                if (mode == 2) begin DFC[bb] = 6 - bb; DRQ[bb] = 0; end
                DFA[bb] = DFC[bb]; DRV[bb] = DRQ[bb];
                if (SK != 0 && mode != 0) begin
                    rng = nx(rng); s = (rng[15:0] % (2 * SK + 1)) - SK;
                    if (s > 0) DRV[bb] = DRV[bb] + s;          // data s stages earlier than its valid
                    if (s < 0) DRQ[bb] = DRQ[bb] - s;          // data -s stages later than its valid
                end
                if (DFC[bb] + DRV[bb] > maxloop) maxloop = DFC[bb] + DRV[bb];
                if (DFC[bb] + DRQ[bb] > maxloop) maxloop = DFC[bb] + DRQ[bb];
            end
`ifdef TB_LI_MUT_DLATE
            DRQ[5] = DRQ[5] + 4;
`endif
`ifdef TB_LI_MUT_DEARLY
            DRV[2] = DRV[2] + 4;
`endif
`ifdef TB_LI_MUT_ASKEW
            DFA[0] = DFA[0] + 1;          // ROM 0 reads on the first edge of a row: its address may not be late (ROM b tolerates b)
`endif
        end
    endtask
    task do_reset(input integer len);
        begin rst_n = 0; cfg_go = 0; go = 0; ef = 2'b11; repeat (len) tick(); rst_n = 1; exp_nofault = 1; repeat (4) tick(); end   // the reset relay releases 3 edges after rst_n
    endtask
    // wait until the tile is idle (busy low for 6 edges: st is 1-2 edges behind the loader)
    task wait_idle(input integer limit);
        integer q;
        begin
            q = 0; tmo = 0;
            while (q < 6) begin
                tick(); tmo = tmo + 1;
                if (st[0] === 1'b0) q = q + 1; else q = 0;
                if (tmo > limit) $fatal(1, "LI FAIL: busy does not clear in %0d edges (trial %0d, max loop %0d)", limit, tr, maxloop);
            end
        end
    endtask
    task one_load(input [PHW-1:0] ph, input [2:0] npv, input integer do_go);
        integer w0;
        begin
            w0 = words; t0 = cyc;
            phase = ph; np = npv; cfg_go = 1; tick(); cfg_go = 0;
            wait_idle(CW + 2 * maxloop + 64 + 14 + 60);
            if (words - w0 != CW) $fatal(1, "LI FAIL: load of phase %0d delivered %0d words", ph, words - w0);
            if (!last_done_v || last_done_ph !== ph) $fatal(1, "LI FAIL: loaded phase %0d, broadcast %0d", last_done_ph, ph);
`ifdef TB_LI_BFP
            if (dut.desc[81:0] !== dtab[ph]) $fatal(1, "LI FAIL: BFP descriptor of phase %0d: %h, expected %h", ph, dut.desc[81:0], dtab[ph]);
            cur = ph;
`endif
            if (do_go) begin
                exp_act = (ph % 3 != 0); chk_go = 1;
                go = 1; tick(); go = 0;
                repeat (BFP ? 24 * 8 + 30 : 8) tick();
                chk_go = 0;
            end
        end
    endtask
    integer ce_t, go_t;
    task wait_ce;
        integer q;
        begin
            q = 0;
            while (!(|ce)) begin tick(); q = q + 1; if (q > 300) $fatal(1, "LI FAIL: no read issued 300 edges after a broadcast"); end
        end
    endtask
    initial begin
        rng = 32'h725ace19 ^ (SEED * 32'h9e3779b9);
        if (rng == 0) rng = 32'h1;
        for (i = 0; i < 7; i = i + 1) begin DFC[i] = 0; DFA[i] = 0; DRQ[i] = 0; DRV[i] = 0; end
`ifdef TB_LI_MUT_DROP
        dropn = 60;
`endif
        for (tr = 0; tr < NTRIAL; tr = tr + 1) begin
            rst_n = 0; set_lat(tr < 3 ? tr : 3); do_reset(3); tick();
            // (1) directed loads, each followed by its go; the first broadcast falls into the boot quiet and is held
            n = (tr == 3) ? (1 << PHW) : 12;
            for (i = 0; i < n; i = i + 1) begin
                rng = nx(rng);
                one_load((tr == 3) ? PHW'(i) : rng[PHW-1:0], rng[13:11], 1);
            end
            // (2) a valid with no outstanding read is ignored: idle, and on ROM 6 at the start of a load
            wait_idle(400);
            repeat (PQ != 0 ? GG + 2 : 0) tick();
            spur = 7'h7f; tick(); spur = 7'd0; repeat (3) tick(); spur = 7'h15; tick(); spur = 7'd0; repeat (8) tick();
            rng = nx(rng);
            phase = rng[PHW-1:0]; np = rng[13:11]; t0 = words; cfg_go = 1; tick(); cfg_go = 0; spur = 7'h40; tick(); spur = 7'd0;
            wait_idle(CW + maxloop + 160);
            if (words - t0 != CW || last_done_ph !== phase) $fatal(1, "LI FAIL: load with a stray valid: %0d words", words - t0);
            // (3) broadcasts during a load: PQ 0 the latest wins (the running load completes first); PQ 1 a fault
            rng = nx(rng); h = rng[PHW-1:0];
            t0 = words; i = loads;
            if (PQ != 0) exp_nofault = 0;
            phase = PHW'(h); np = 3'd1; cfg_go = 1; tick(); cfg_go = 0; repeat (3 + tr % 5) tick();
            phase = PHW'(h + 77); np = 3'd2; cfg_go = 1; tick(); cfg_go = 0; repeat (2 + tr % 7) tick();
            phase = PHW'(h + 301); np = 3'd5; cfg_go = 1; tick(); cfg_go = 0;
            wait_idle(2 * (CW + maxloop) + 200);
            if (words - t0 != 2 * CW || loads - i != 2 || last_done_ph !== PHW'(h + 301))
                $fatal(1, "LI FAIL: overlapping broadcasts: %0d words, %0d loads, last phase %0d (expected %0d)", words - t0, loads - i, last_done_ph, PHW'(h + 301));
            if (PQ != 0) begin
                if (!st[1]) $fatal(1, "LI FAIL: second broadcast before the load finished did not fault (PQ 1)");
                faults_seen = faults_seen + 1; do_reset(3); tick();
            end
            // (4) go before the load finished: sticky fault at every PQ
            rng = nx(rng);
            phase = rng[PHW-1:0]; cfg_go = 1; tick(); cfg_go = 0;
            wait_ce(); repeat (8) tick();
            if (!st[0]) $fatal(1, "LI FAIL: not busy in the middle of a load");
            exp_nofault = 0; go = 1; tick(); go = 0; repeat (8) tick();
            if (!st[1]) $fatal(1, "LI FAIL: go before the load finished did not fault");
            faults_seen = faults_seen + 1;
            wait_idle(CW + maxloop + 200);
            // (5) reset in the middle of a load, a broadcast right after it: stale valids must not be taken
            rng = nx(rng);
            phase = rng[PHW-1:0]; cfg_go = 1; tick(); cfg_go = 0;
            wait_ce(); repeat (5 + (tr * 3) % 17) tick();
            do_reset(2); repeat (4) tick();
            rng = nx(rng); one_load(rng[PHW-1:0], rng[13:11], 1);
            if (PQ != 0) begin
                // (6) held loads: ef low 1..40 edges after the broadcast
                for (h = 0; h < 12; h = h + 1) begin
                    rng = nx(rng); t0 = words;
                    phase = rng[PHW-1:0]; np = 3'(h); ef = 2'(h % 3); cfg_go = 1; tick(); cfg_go = 0;
                    repeat (1 + (h * 7) % 40) tick();
                    ef = 2'b11;
                    wait_idle(CW + maxloop + 200);
                    if (words - t0 != CW || last_done_ph !== phase) $fatal(1, "LI FAIL: held load %0d: %0d words", h, words - t0);
                    go = 1; tick(); go = 0; repeat (GG + 4) tick();
                end
                // (7) go guard: a broadcast right after a go issues its first read no earlier than GG edges after the go
                wait_idle(400);
                go = 1; tick(); go = 0; go_t = cyc; phase = 10'd5; cfg_go = 1; tick(); cfg_go = 0;
                ce_t = -1;
                for (i = 0; i < 200 && ce_t < 0; i = i + 1) begin tick(); if (|ce) ce_t = cyc; end
                if (ce_t < 0 || ce_t - go_t < GG) $fatal(1, "LI FAIL: go guard: first read %0d edges after the go (need >= %0d)", ce_t - go_t, GG);
                wait_idle(CW + maxloop + 200);
            end
            // (8) random traffic with resets: every started load must still deliver exactly its words
            exp_nofault = 0;
            for (n = 0; n < 3000; n = n + 1) begin
                rng = nx(rng);
                rst_n = (n % 811 != 0); phase = rng[PHW-1:0]; np = rng[12:10];
                cfg_go = (n == 4 || rng[18:13] == 0);
                go = (rng[24:19] == 0);
                ef = (PQ != 0) ? {rng[26:25] != 0, rng[28:27] != 0} : 2'b11;
                tick();
            end
            cfg_go = 0; go = 0; ef = 2'b11; rst_n = 1;
            wait_idle(3 * (CW + maxloop) + 400);
            do_reset(3); tick();
            rng = nx(rng); one_load(rng[PHW-1:0], rng[13:11], 1);
        end
        if (multi_ce != 0) $fatal(1, "LI FAIL: %0d cycles with more than one macro enabled", multi_ce);
        if (admits == 0) $fatal(1, "LI FAIL: go_e never admitted");
        $display("PASS ot_s81_cfg7_seq_li PQ%0d BFP%0d: trials=%0d NLAT=%0d skew=%0d seed=%0d words=%0d loads=%0d reads=%0d go=%0d go_e=%0d faults(expected)=%0d worst load start->last word=%0d edges",
                 PQ, BFP, NTRIAL, NLAT, SK, SEED, words, loads, reads, gos, admits, faults_seen, worst_load);
        $finish;
    end
    initial begin #40000000; $fatal(1, "LI FAIL: global timeout"); end
endmodule
