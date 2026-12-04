`timescale 1ns/1ps
// FUND-SVCATT (12-03): exact bench of -DOT_SVC_ATT_WSTG (a face register on every att-controller memory write).  The
// programme, rng and page-cache model are tb_svc_att_land_prog's (CFG / OWN_ROW / WIN_LOAD / SEL_IDS / ROWS / ROWX /
// ATTN_Q / SMJ / PV / GO, H8 two passes, host writes, warm resets).  One DUT; the knob-off and knob-on builds each run
// against their own page-cache model and write a trace; run_svc_att_wstg.sh compares them.  PC response lanes never
// depend on the DUT's timing except through its own requests.  +pvlate=S sends the P frame after GO (stale-schedule test).
// Generated from tb_svc_att_land_prog.sv by tools/s81_dv/svc_rs/mk_tb_att_wstg.py.
module tb_dsdv_svc_att_wstg;
    parameter integer ROWX = 1;
    parameter integer MAXCYC = 60000;
    localparam integer H = 8;
    localparam [3:0] SID = 4'd3, TILE = 4'd5;
    localparam [7:0] GD = 8'd17;
    localparam [9:0] PVS = 10'd40;
    // the compared output vector (MSB first): qrq 682 | l_v | l_d | pv_ov | pv_od | o 43 | sm_rd | fault_code | x 52
    localparam integer AW = 682 + 1 + H*132 + 20 + 1 + 513 + 43 + 512 + 32 + 52;
    localparam integer RW = AW - 682;                // everything below qrq (+2 lanes)
    localparam integer O_X = 0, O_FC = 52, O_SMRD = 84, O_O = 596, O_PVOD = 639, O_PVOV = 1152, O_LD = 1153,
                       O_LV = 1153 + H*132 + 20;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0;
    integer XWAIT = 300, OWNM = 3, XE = 0;
    integer PVLATE = -1;                                // +pvlate=S: the P frame starts S cycles AFTER the GO word (on-die P)
    integer cyc = 0, SEED = 1, NOP = 4, PO_K = 200, PVO_K = 250, GOGAP = 300, LAT = 6, LATR = 8, WRST = 1, HWN = 24;
    // ---------------------------------------------------------------- stimulus
    reg q_v = 0; reg [511:0] q_d = 0; reg hw_v = 0; reg [290:0] hw_d = 0;
    reg [1:0] qrk = 0, qwd = 0, qrv = 0; reg [511:0] qr_data = 0; reg [33:0] qr_tag = 0; reg [7:0] qr_beat = 0;
    function automatic [31:0] xs(input [31:0] x); reg [31:0] y; y = x ^ (x << 13); y = y ^ (y >> 17); xs = y ^ (y << 5); endfunction
    reg [31:0] rp, rh, rm;                           // rng states: programme, host / idle, PC model
    function automatic [4:0] pcmap(input [29:0] s); reg [29:0] x; x = (s >> 2) ^ (s >> 7) ^ (s >> 12); pcmap = x[4:0]; endfunction
    function automatic [511:0] hdr(input [3:0] t, input [11:0] len, input [511:0] spec, input mine);
        hdr = spec; hdr[511:508] = t; hdr[507] = 1'b0; hdr[506:503] = {3'd0, mine}; hdr[491:480] = len;
    endfunction
    integer n_frames = 0, n_words = 0, prog_done = 0, n_go = 0, n_hw = 0, n_xf = 0;
    function automatic [511:0] rwp();                // a random word from the programme rng
        for (int i = 0; i < 16; i++) begin rp = xs(rp); rwp[32*i +: 32] = rp; end
    endfunction
    function automatic [511:0] rwh();                // a random word from the idle / host rng
        for (int i = 0; i < 16; i++) begin rh = xs(rh); rwh[32*i +: 32] = rh; end
    endfunction
    task automatic word(input [511:0] w);
        @(negedge clk); q_v = 1'b1; q_d = w; n_words = n_words + 1;
    endtask
    task automatic idle(input integer n);
        repeat (n) begin @(negedge clk); q_v = 1'b0; q_d = rwh(); end   // idle data is noise (must be ignored)
    endtask
    // ---------------------------------------------------------------- programme
    integer o, j, r, i, T, WC, NS, WF, US, NPW, PO, PVO, nrw;
    reg [7:0] TG; reg [511:0] w; reg [31:0] sid_g [0:511]; integer ord [0:1023];
    initial begin
        if ($value$plusargs("seed=%d", SEED)) ;
        if ($value$plusargs("nop=%d", NOP)) ;
        if ($value$plusargs("po_k=%d", PO_K)) ;
        if ($value$plusargs("pvo_k=%d", PVO_K)) ;
        if ($value$plusargs("gogap=%d", GOGAP)) ;
        if ($value$plusargs("lat=%d", LAT)) ;
        if ($value$plusargs("latr=%d", LATR)) ;
        if ($value$plusargs("wrst=%d", WRST)) ;
        if ($value$plusargs("hwn=%d", HWN)) ;
        if ($value$plusargs("xwait=%d", XWAIT)) ;
        if ($value$plusargs("pvlate=%d", PVLATE)) ;
        rp = 32'h9E37_79B9 ^ SEED; rh = 32'h85EB_CA6B ^ (SEED << 3); rm = 32'hC2B2_AE35 ^ (SEED << 7);
        idle(8); rst_n = 1'b1; idle(30);
        for (o = 0; o < NOP; o = o + 1) begin
            WC = (o % 2 == 0) ? 12 : 7; NS = (o % 2 == 0) ? 40 : 25; WF = (o % 2 == 0) ? 100 : 125;
            US = (o % 2 == 0) ? 3 : 9; TG = (o % 2 == 0) ? 8'h5a : 8'h21;
            T = WC + NS; NPW = (T + 3) / 4; OWNM = (ROWX != 0 && o % 2 == 0) ? 4 : 3;
            PO = 2 * T + PO_K; PVO = PO + 2 * NPW + 8 * ((T + 31) / 32) + PVO_K;
            $display("PROG op=%0d T=%0d wcount=%0d nsel=%0d wfirst=%0d user=%0d tag=%02h PO=%0d PVO=%0d cyc=%0d", o, T, WC, NS, WF, US, TG, PO, PVO, cyc);
            // CFG: WB 0x100, ST valid 0, ALLQ, PV identity owner {user, tag} valid
            w = 0; w[29:0] = 30'h100; w[32] = 1'b1; w[31:30] = 2'd0; w[54] = 1'b1; w[53] = 1'b1; w[50:33] = {10'(US), TG};
            word(hdr(4'd12, 12'd0, w, 1'b1)); n_frames = n_frames + 1; idle(2);
            // OWN_ROW x WC: the window slots WF .. WF + WC - 1 of user US
            for (r = 0; r < WC; r = r + 1) begin
                w = rwp(); w[479:459] = 21'(WF + r); w[458:449] = 10'(US);
                word(hdr(4'd3, 12'd16, w, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < 16; i = i + 1) word(rwp());
                if (r % 4 == 3) idle(1 + rp % 3);
            end
            idle(4);
            // a frame for other slices (mask 0): ignored here
            word(hdr(4'd1, 12'd3, rwp(), 1'b0)); word(rwp()); word(rwp()); word(rwp()); n_frames = n_frames + 1;
            // WIN_LOAD
            w = 0; w[29:0] = 30'h1000 + 30'(o * 30'h400); w[88:81] = 8'(WC); w[98:89] = 10'(NS); w[119:99] = 21'(WF);
            w[458:449] = 10'(US); w[502:495] = TG; w[479:459] = 21'(WF + WC);
            word(hdr(4'd2, 12'd0, w, 1'b1)); n_frames = n_frames + 1; idle(2);
            // SEL_IDS: rank r owned (die 0, stack 0) when r % 3 == 0: PC r[1], block 3 r + o, row k = r % 16;
            // else held by another die of this stack (r % 3 == 1) or another stack (r % 3 == 2)
            for (r = 0; r < NS; r = r + 1) begin
                rp = xs(rp);
                if (r % OWNM == 0) sid_g[r] = {11'(rp), 12'(3 * r + o), 1'(r >> 1), 2'd0, 2'd0, 4'(r % 16)};
                else if (r % OWNM == 1) sid_g[r] = {11'(rp), 12'(rp >> 11), 1'(rp), 2'd0, 2'd1, 4'(rp)};
                else sid_g[r] = {11'(rp), 12'(rp >> 11), 1'(rp), 2'd2, 2'(rp), 4'(rp)};
            end
            w = 0; w[9:0] = 10'd0; w[19:10] = 10'(NS);
            word(hdr(4'd7, 12'((NS + 15) / 16), w, 1'b1)); n_frames = n_frames + 1;
            for (i = 0; i < (NS + 15) / 16; i = i + 1) begin
                w = rwp();
                for (r = 0; r < 16; r = r + 1) if (16 * i + r < NS) w[32*r +: 32] = sid_g[16 * i + r];
                word(w);
            end
            idle(3);
            // ROWS: every non-owned rank for this pair (tile[3:1]) + every 2nd one also for another pair; shuffled
            nrw = 0;
            for (r = 0; r < NS; r = r + 1) if (r % OWNM != 0) begin
                ord[nrw] = 8 * r + TILE[3:1]; nrw = nrw + 1;
                if (r % 2 == 0) begin ord[nrw] = 8 * r + ((TILE[3:1] + 1 + r % 5) % 8); nrw = nrw + 1; end
            end
            for (i = nrw - 1; i > 0; i = i - 1) begin rp = xs(rp); r = rp % (i + 1); j = ord[i]; ord[i] = ord[r]; ord[r] = j; end
            word(hdr(4'd6, 12'(nrw), 512'd0, 1'b1)); n_frames = n_frames + 1;
            for (i = 0; i < nrw; i = i + 1) begin
                w = rwp(); w[9:0] = 10'(ord[i] / 8); w[30:10] = sid_g[ord[i] / 8][20:0]; w[33:31] = 3'(ord[i] % 8);
                word(w);
            end
            idle(4);
            if (ROWX != 0) begin
                // ROWX export (type 11, len 0) of this die's held rows, after they have landed (PC fetch); ends before GO
                idle(XWAIT);
                w = 0; w[15:0] = 16'd8;
                if (o % 2 == 0) begin                       // RO = 0 held list: ceil(held / 2) words, LAST, XB 0
                    XE = ((NS + OWNM - 1) / OWNM + 1) / 2; XE = ((XE + 4) / 5) * 5;
                    w[21:16] = 6'(XE); w[28:22] = 7'd0; w[29] = 1'b1; w[30] = 1'b0;
                end else begin                              // RO = 1 rank-order slots: NXW 5, NP 3, XP 20
                    XE = 5; w[21:16] = 6'd5; w[30] = 1'b1; w[34:31] = 4'd2; w[46:35] = 12'd20; XE = 2 * 20 + 5;
                end
                word(hdr(4'd11, 12'd0, w, 1'b1)); n_frames = n_frames + 1; n_xf = n_xf + 1;
                idle(GD + 8 + PVS + 1 + XE + 40);
            end
            for (j = 0; j < 2; j = j + 1) begin
                // ATTN_Q pass j
                w = 0; w[448] = 1'(j);
                word(hdr(4'd1, 12'd128, w, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < 128; i = i + 1) word(rwp());
                idle(2);
                // SMJ SE job (kind 4) + 2 parameter rows
                w = 0; w[0] = 1'b1; w[4:1] = 4'd4; w[12:5] = 8'(8'h30 + 2 * o + j);
                word(hdr(4'd9, 12'd2, w, 1'b1)); n_frames = n_frames + 1;
                w = 0; w[64 +: 7] = 7'((T + 15) / 16); w[96 +: 32] = 32'h3dc00000; w[128 +: 3] = 3'($clog2((T + 15) / 16)); word(w);
                w = 0; for (i = 0; i < 16; i = i + 1) w[32*i +: 32] = 32'hc0000000 | (i << 18); word(w);
                idle(2);
                // SMJ operand rows ([13]): 3 rows, head mask with this tile, then 2 rows, mask without it
                w = 0; w[0] = 1'b0; w[4:1] = 4'd6; w[12:5] = 8'h44; w[13] = 1'b1; w[29:14] = 16'h00ff | (16'd1 << TILE);
                word(hdr(4'd9, 12'd3, w, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < 3; i = i + 1) word(rwp());
                w = 0; w[4:1] = 4'd6; w[12:5] = 8'h45; w[13] = 1'b1; w[29:14] = ~(16'd1 << TILE);
                word(hdr(4'd9, 12'd2, w, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < 2; i = i + 1) word(rwp());
                idle(2);
                // PV: the pass's p words (before the GO, or +pvlate=S after it)
                if (PVLATE < 0) begin
                    word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                    for (i = 0; i < NPW; i = i + 1) word(rwp());
                end
                idle(GOGAP);
                // GO
                w = 0; w[15:0] = 16'(PO); w[31:16] = 16'(PVO); w[47:32] = 16'd0; w[48] = (j == 0);
                word(hdr(4'd13, 12'd0, w, 1'b1)); n_frames = n_frames + 1; n_go = n_go + 1;
                if (PVLATE >= 0) begin
                    idle(PVLATE);
                    word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                    for (i = 0; i < NPW; i = i + 1) word(rwp());
                    idle(GD + PVO + PVS + 40 + 80 - PVLATE - NPW - 1);
                end else idle(GD + PVO + PVS + 40 + 80);
            end
            // SMJ kind 5 (broadcast) + 2 parameter rows
            w = 0; w[0] = 1'b1; w[4:1] = 4'd5; w[12:5] = 8'(8'h50 + o);
            word(hdr(4'd9, 12'd2, w, 1'b1)); n_frames = n_frames + 1; word(rwp()); word(rwp());
            idle(40);
            if (WRST != 0 && o + 1 < NOP) begin
                @(negedge clk); rst_n = 1'b0; idle(20); rst_n = 1'b1; idle(20);
                $display("PROG warm reset done cyc=%0d", cyc);
            end
        end
        idle(100);
        prog_done = 1;
    end
    // ---------------------------------------------------------------- host sector writes (hw lane, this slice's PCs)
    reg [29:0] h_adr [0:63];
    initial begin : hsel
        integer n; reg [29:0] a; reg [4:0] pm; n = 0; a = 30'h5000;
        while (n < 64) begin pm = pcmap(a); if (pm[4:1] == SID) begin h_adr[n] = a; n = n + 1; end a = a + 30'd3; end
    end
    always @(negedge clk) begin
        hw_v = 1'b0; rh = xs(rh); hw_d = {3'(rh), 32'(rh * 7), {8{xs(rh)}}};      // noise when not valid
        if (rst_n && cyc > 200 && n_hw < HWN && cyc % 97 == 0) begin
            hw_v = 1'b1; hw_d = {2'b00, 1'b1, 2'b00, h_adr[n_hw % 64], {8{32'(rh ^ n_hw)}}}; n_hw = n_hw + 1;
        end
    end
    // ---------------------------------------------------------------- page-cache model (both PCs, from f's qrq)
    reg [340:0] rqm [0:1][0:63]; integer rq_t [0:1][0:63]; integer rq_w [0:1], rq_r [0:1], rq_b [0:1];
    reg [255:0] mem [longint];
    integer n_rd = 0, n_wr = 0, n_rbeat = 0, pc_err = 0;
    initial begin rq_w[0] = 0; rq_w[1] = 0; rq_r[0] = 0; rq_r[1] = 0; rq_b[0] = 0; rq_b[1] = 0; end
    function automatic [255:0] mrd(input integer k, input [29:0] a);
        longint key; key = {33'd0, 1'(k), a};
        if (mem.exists(key)) mrd = mem[key];
        else for (int i = 0; i < 8; i++) mrd[32*i +: 32] = xs(32'(a) * 32'h9E3779B1 + 32'(k * 977 + i * 131 + 1));
    endfunction
    wire [681:0] u_qrq;
    always @(negedge clk) begin : pcm
        integer k, h; reg [340:0] q; reg [255:0] d; longint key;
        qrk = 0; qwd = 0; qrv = 0; qr_beat = 0;
        rm = xs(rm); qr_tag = {2'(rm), 32'(rm)}; qr_data = {16{xs(rm)}};          // noise when not valid
        for (k = 0; k < 2; k = k + 1) begin
            if (u_qrq[341*k]) begin
                if (rq_w[k] - rq_r[k] >= 64) pc_err = pc_err + 1;
                rm = xs(rm);
                rqm[k][rq_w[k] % 64] = u_qrq[341*k +: 341]; rq_t[k][rq_w[k] % 64] = cyc + LAT + 32'(rm % 32'(LATR + 1)); rq_w[k] = rq_w[k] + 1;
            end
            if (rq_r[k] != rq_w[k] && cyc >= rq_t[k][rq_r[k] % 64]) begin
                h = rq_r[k] % 64; q = rqm[k][h];
                if (q[1]) begin                                                       // write: merge by strobe
                    key = {33'd0, 1'(k), q[31:2]}; d = mrd(k, q[31:2]);
                    for (int b = 0; b < 32; b++) if (q[53 + b]) d[8*b +: 8] = q[85 + 8*b +: 8];
                    mem[key] = d; qwd[k] = 1'b1; qrk[k] = 1'b1; rq_r[k] = rq_r[k] + 1; n_wr = n_wr + 1;
                end else begin                                                        // read: len beats in order
                    qrv[k] = 1'b1; qr_tag[17*k +: 17] = q[52:36]; qr_beat[4*k +: 4] = 4'(rq_b[k]);
                    qr_data[256*k +: 256] = mrd(k, q[31:2] + 30'(rq_b[k])); n_rbeat = n_rbeat + 1;
                    rq_b[k] = rq_b[k] + 1;
                    if (rq_b[k] >= 32'(q[35:32])) begin rq_b[k] = 0; qrk[k] = 1'b1; rq_r[k] = rq_r[k] + 1; n_rd = n_rd + 1; end
                end
            end
        end
        if (!rst_n) begin rq_r[0] = rq_w[0]; rq_r[1] = rq_w[1]; rq_b[0] = 0; rq_b[1] = 0; qrk = 0; qwd = 0; qrv = 0; end   // flush on reset
    end
    // ---------------------------------------------------------------- one DUT, traced
    wire u_l_v; wire [H*132+19:0] u_l_d; wire u_pv_ov; wire [512:0] u_pv_od; wire [42:0] u_o;
    wire [511:0] u_sm_rd; wire [31:0] u_fc; wire [51:0] u_x;
    dsdv_svc_att #(.H(H), .SRAM_MACRO(1), .PV_IDENTITY(1), .ROWX(ROWX)) u (
        .clk(clk), .rst_n(rst_n), .sid(SID), .tile(TILE), .gd(GD), .pvs(PVS), .root(1'b0),
        .q_v(q_v), .q_d(q_d), .hw_v(hw_v), .hw_d(hw_d), .qrq(u_qrq), .qrk(qrk), .qwd(qwd), .qrv(qrv),
        .qr_data(qr_data), .qr_tag(qr_tag), .qr_beat(qr_beat),
        .l_v(u_l_v), .l_d(u_l_d), .pv_ov(u_pv_ov), .pv_od(u_pv_od),
        .sm_st(u_o[0]), .sm_kind(u_o[4:1]), .sm_jid(u_o[12:5]), .sm_rv(u_o[13]), .sm_rp(u_o[14]), .sm_rj(u_o[17:15]),
        .sm_rd(u_sm_rd), .go_o(u_o[18]), .tjob_o(u_o[28:19]), .done(u_o[29]), .tagj(u_o[37:30]), .hcr(u_o[39:38]),
        .hack(u_o[41:40]), .fault(u_o[42]), .fault_code(u_fc), .pio_o(u_x[15:0]), .pvo_o(u_x[31:16]), .jc_o(u_x[47:32]),
        .st_o(u_x[49:48]), .allq_o(u_x[50]), .hb_o(u_x[51]));
    // trace: S score beats, P P.V words, M SM rows, O job / host outputs (cycle-stamped: static programme dates), and
    // R / F / W the PC requests per PC without a cycle (window + scale reads / row fetches / writes: elastic boundary)
    string trf; integer tr = 0;
    initial if ($value$plusargs("trace=%s", trf)) tr = $fopen(trf, "w");
    integer n_l = 0, n_pv = 0, n_flt = 0, first_flt = -1, n_fetch = 0, n_rd = 0, n_wr = 0, n_rbeat = 0;
    reg [31:0] fc_or = 0; reg [42:0] o_q = 0;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (cyc > 12 && rst_n) begin
            if (u_l_v) begin n_l = n_l + 1; $fwrite(tr, "S %0d %h\n", cyc, u_l_d); end
            if (u_pv_ov) begin n_pv = n_pv + 1; $fwrite(tr, "P %0d %h\n", cyc, u_pv_od); end
            if (u_o[13] || u_o[0]) $fwrite(tr, "M %0d %h %h\n", cyc, u_o[17:0], u_o[13] ? u_sm_rd : 512'd0);
            if (u_o[18] || u_o[29] != o_q[29] || u_o[39:38] != 0 || u_o[41:40] != 0)
                $fwrite(tr, "O %0d go=%b tjob=%0d done=%b tag=%h hcr=%0d hack=%0d\n", cyc, u_o[18], u_o[28:19], u_o[29], u_o[37:30], u_o[39:38], u_o[41:40]);
            o_q <= u_o;
            for (int k = 0; k < 2; k++) if (u_qrq[341*k]) begin
                reg [340:0] q; q = u_qrq[341*k +: 341];
                if (q[1]) $fwrite(tr, "W %0d %h\n", k, q);
                else if (q[52:51] == 2'd2) begin n_fetch = n_fetch + 1; $fwrite(tr, "F %0d %h\n", k, q[52:0]); end
                else $fwrite(tr, "R %0d %h\n", k, q[52:0]);
            end
            if (u_o[42]) begin n_flt = n_flt + 1; if (first_flt < 0) first_flt = cyc; end
            fc_or = fc_or | u_fc;
        end
        if (prog_done != 0 || cyc == MAXCYC) begin
            $display("WSTG_PROG seed=%0d rowx=%0d done=%0d cyc=%0d score_beats=%0d pv_words=%0d go_frames=%0d fetch_reqs=%0d fault_cycles=%0d first_fault=%0d fault_code_or=%08h verdict=%s",
                     SEED, ROWX, prog_done, cyc, n_l, n_pv, n_go, n_fetch, n_flt, first_flt, fc_or, (prog_done != 0 && fc_or == 0 && n_l > 0 && n_pv > 0) ? "PASS" : "FAIL");
            if (tr != 0) $fclose(tr);
            $finish;
        end
    end
endmodule
