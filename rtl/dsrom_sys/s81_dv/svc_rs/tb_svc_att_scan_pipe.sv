`timescale 1ns/1ps
// PVSO-ATT-SCAN (12-28): latency-aware lock-step of dsdv_svc_att built without (u_f, reference) and with (u_p)
// -DOT_SVC_ATT_RDPIPE [-DOT_SVC_ATT_SCPIPE].  run_att_scan_pipe.sh makes dsdv_svc_att_ref = the same source with
// those two macros never defined.  The programme is tb_svc_att_cut_prog's (same frames to both); each copy has its own
// PC model, so a copy may issue its requests on other edges.  Compared: per PC and request class (KV fetch, page cache,
// scale, write) the request sequence; the score beats, P.V words, SM row beats and GO lanes in order; at every GO the
// scanner's tables sel_held / x_own / x_rk / x_n / x_ovf; fault_code 0.  EXACT=1 adds: every output equal every cycle.
// plusargs: +seed= +nop= +nsel= (selected ranks, 0 = 40 / 25) +allown=1 (every rank fetched here: fills the FIFOs)
//   +lat= +latr= +wrst= +hwn= +gogap= +po_k= +pvo_k=
`ifndef SP_EXACT
`define SP_EXACT 0
`endif
module sp_stream #(parameter integer W = 1, parameter integer N = 4096) (
    input wire clk, input wire a_v, input wire [W-1:0] a_d, input wire b_v, input wire [W-1:0] b_d);
    reg [W-1:0] a [0:N-1], b [0:N-1];
    integer na = 0, nb = 0, nc = 0, err = 0;
    always @(posedge clk) begin
        if (a_v) begin a[na % N] = a_d; na = na + 1; end
        if (b_v) begin b[nb % N] = b_d; nb = nb + 1; end
        while (nc < na && nc < nb) begin
            if (a[nc % N] !== b[nc % N]) begin
                if (err == 0) $display("FIRST_MISMATCH %m item=%0d t=%0t ref=%h dut=%h", nc, $time, a[nc % N], b[nc % N]);
                err = err + 1;
            end
            nc = nc + 1;
        end
        if (na - nc >= N || nb - nc >= N) begin $display("FAIL %m stream buffer overflow"); $finish; end
    end
endmodule

module sp_pc_model (input wire clk, input wire rst_n, input wire [31:0] cyc, input wire [31:0] seed, input wire [31:0] lat,
                    input wire [31:0] latr, input wire [681:0] qrq, output reg [1:0] qrk, output reg [1:0] qwd,
                    output reg [1:0] qrv, output reg [511:0] qr_data, output reg [33:0] qr_tag, output reg [7:0] qr_beat);
    function automatic [31:0] xs(input [31:0] x); reg [31:0] y; y = x ^ (x << 13); y = y ^ (y >> 17); xs = y ^ (y << 5); endfunction
    reg [340:0] rqm [0:1][0:63]; integer rq_t [0:1][0:63]; integer rq_w [0:1], rq_r [0:1], rq_b [0:1];
    reg [255:0] mem [longint];
    integer pc_err = 0; reg [31:0] rm; reg seeded = 0;
    initial begin rq_w[0] = 0; rq_w[1] = 0; rq_r[0] = 0; rq_r[1] = 0; rq_b[0] = 0; rq_b[1] = 0; qrk = 0; qwd = 0; qrv = 0; qr_beat = 0; qr_data = 0; qr_tag = 0; end
    function automatic [255:0] mrd(input integer k, input [29:0] a);
        longint key; key = {33'd0, 1'(k), a};
        if (mem.exists(key)) mrd = mem[key];
        else for (int i = 0; i < 8; i++) mrd[32*i +: 32] = xs(32'(a) * 32'h9E3779B1 + 32'(k * 977 + i * 131 + 1));
    endfunction
    always @(negedge clk) begin : pcm
        integer k, h; reg [340:0] q; reg [255:0] d; longint key;
        if (!seeded) begin rm = 32'hC2B2_AE35 ^ (seed << 7); seeded = 1; end
        qrk = 0; qwd = 0; qrv = 0; qr_beat = 0;
        rm = xs(rm); qr_tag = {2'(rm), 32'(rm)}; qr_data = {16{xs(rm)}};
        for (k = 0; k < 2; k = k + 1) begin
            if (qrq[341*k]) begin
                if (rq_w[k] - rq_r[k] >= 64) pc_err = pc_err + 1;
                rm = xs(rm);
                rqm[k][rq_w[k] % 64] = qrq[341*k +: 341]; rq_t[k][rq_w[k] % 64] = cyc + lat + 32'(rm % (latr + 1)); rq_w[k] = rq_w[k] + 1;
            end
            if (rq_r[k] != rq_w[k] && cyc >= rq_t[k][rq_r[k] % 64]) begin
                h = rq_r[k] % 64; q = rqm[k][h];
                if (q[1]) begin
                    key = {33'd0, 1'(k), q[31:2]}; d = mrd(k, q[31:2]);
                    for (int b = 0; b < 32; b++) if (q[53 + b]) d[8*b +: 8] = q[85 + 8*b +: 8];
                    mem[key] = d; qwd[k] = 1'b1; qrk[k] = 1'b1; rq_r[k] = rq_r[k] + 1;
                end else begin
                    qrv[k] = 1'b1; qr_tag[17*k +: 17] = q[52:36]; qr_beat[4*k +: 4] = 4'(rq_b[k]);
                    qr_data[256*k +: 256] = mrd(k, q[31:2] + 30'(rq_b[k]));
                    rq_b[k] = rq_b[k] + 1;
                    if (rq_b[k] >= 32'(q[35:32])) begin rq_b[k] = 0; qrk[k] = 1'b1; rq_r[k] = rq_r[k] + 1; end
                end
            end
        end
        if (!rst_n) begin rq_r[0] = rq_w[0]; rq_r[1] = rq_w[1]; rq_b[0] = 0; rq_b[1] = 0; qrk = 0; qwd = 0; qrv = 0; end
    end
endmodule

module tb_svc_att_scan_pipe;
    parameter integer MAXCYC = 80000;
    localparam integer H = 8, XN = 128;
    localparam [3:0] SID = 4'd3, TILE = 4'd5;
    localparam [7:0] GD = 8'd17;
    localparam [9:0] PVS = 10'd40;
    reg clk = 0; always #0.5 clk = ~clk;
    reg rst_n = 0;
    integer cyc = 0, SEED = 1, NOP = 2, PO_K = 200, PVO_K = 250, GOGAP = 300, LAT = 6, LATR = 8, WRST = 1, HWN = 24;
    integer NSEL = 0, ALLOWN = 0;
    reg q_v = 0; reg [511:0] q_d = 0; reg hw_v = 0; reg [290:0] hw_d = 0;
    function automatic [31:0] xs(input [31:0] x); reg [31:0] y; y = x ^ (x << 13); y = y ^ (y >> 17); xs = y ^ (y << 5); endfunction
    reg [31:0] rp, rh, rm;                           // rng states: programme, host / idle, PC model
    function automatic [4:0] pcmap(input [29:0] s); reg [29:0] x; x = (s >> 2) ^ (s >> 7) ^ (s >> 12); pcmap = x[4:0]; endfunction
    function automatic [511:0] hdr(input [3:0] t, input [11:0] len, input [511:0] spec, input mine);
        hdr = spec; hdr[511:508] = t; hdr[507] = 1'b0; hdr[506:503] = {3'd0, mine}; hdr[491:480] = len;
    endfunction
    integer n_frames = 0, n_words = 0, prog_done = 0, n_go = 0, n_hw = 0;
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
        if ($value$plusargs("nsel=%d", NSEL)) ;
        if ($value$plusargs("allown=%d", ALLOWN)) ;
        if ($value$plusargs("nop=%d", NOP)) ;
        if ($value$plusargs("po_k=%d", PO_K)) ;
        if ($value$plusargs("pvo_k=%d", PVO_K)) ;
        if ($value$plusargs("gogap=%d", GOGAP)) ;
        if ($value$plusargs("lat=%d", LAT)) ;
        if ($value$plusargs("latr=%d", LATR)) ;
        if ($value$plusargs("wrst=%d", WRST)) ;
        if ($value$plusargs("hwn=%d", HWN)) ;
        rp = 32'h9E37_79B9 ^ SEED; rh = 32'h85EB_CA6B ^ (SEED << 3); rm = 32'hC2B2_AE35 ^ (SEED << 7);
        idle(8); rst_n = 1'b1; idle(30);
        for (o = 0; o < NOP; o = o + 1) begin
            WC = (o % 2 == 0) ? 12 : 7; NS = (NSEL != 0) ? NSEL : (o % 2 == 0) ? 40 : 25; WF = (o % 2 == 0) ? 100 : 125;
            US = (o % 2 == 0) ? 3 : 9; TG = (o % 2 == 0) ? 8'h5a : 8'h21;
            T = WC + NS; NPW = (T + 3) / 4;
            PO = 2 * T + PO_K; PVO = PO + 2 * NPW + 8 * ((T + 31) / 32) + PVO_K;
            $display("PROG op=%0d T=%0d wcount=%0d nsel=%0d wfirst=%0d user=%0d tag=%02h PO=%0d PVO=%0d cyc=%0d", o, T, WC, NS, WF, US, TG, PO, PVO, cyc);
            // CFG: WB 0x100, ST valid 0, ALLQ, PV identity owner {user, tag} valid
            w = 0; w[29:0] = 30'h100; w[32] = 1'b1; w[31:30] = 2'd0; w[54] = 1'b1; w[57] = 1'b1; w[53] = 1'b1; w[50:33] = {10'(US), TG};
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
                if (ALLOWN != 0 || r % 3 == 0) sid_g[r] = {11'(rp), 12'(3 * r + o), 1'(r >> 1), 2'd0, 2'd0, 4'(r % 16)};
                else if (r % 3 == 1) sid_g[r] = {11'(rp), 12'(rp >> 11), 1'(rp), 2'd0, 2'd1, 4'(rp)};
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
            for (r = 0; r < NS; r = r + 1) if (ALLOWN == 0 && r % 3 != 0) begin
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
                // PV: the pass's p words
                word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < NPW; i = i + 1) word(rwp());
                idle(GOGAP);
                // GO
                w = 0; w[15:0] = 16'(PO); w[31:16] = 16'(PVO); w[47:32] = 16'd0; w[48] = (j == 0);
                word(hdr(4'd13, 12'd0, w, 1'b1)); n_frames = n_frames + 1; n_go = n_go + 1;
                idle(GD + PVO + PVS + 40 + 80);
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
    // ---------------------------------------------------------------- copies, each with its own PC model
`define ATT_OUTS(P) \
        .l_v(P``_l_v), .l_d(P``_l_d), .pv_ov(P``_pv_ov), .pv_od(P``_pv_od), \
        .sm_st(P``_o[0]), .sm_kind(P``_o[4:1]), .sm_jid(P``_o[12:5]), .sm_rv(P``_o[13]), .sm_rp(P``_o[14]), .sm_rj(P``_o[17:15]), \
        .sm_rd(P``_sm_rd), .go_o(P``_o[18]), .tjob_o(P``_o[28:19]), .done(P``_o[29]), .tagj(P``_o[37:30]), .hcr(P``_o[39:38]), \
        .hack(P``_o[41:40]), .fault(P``_o[42]), .fault_code(P``_fc), .pio_o(P``_x[15:0]), .pvo_o(P``_x[31:16]), .jc_o(P``_x[47:32]), \
        .st_o(P``_x[49:48]), .allq_o(P``_x[50]), .hb_o(P``_x[51])
`define ATT_PORTS(P) \
        .clk(clk), .rst_n(rst_n), .sid(SID), .tile(TILE), .gd(GD), .pvs(PVS), .root(1'b0), \
        .q_v(q_v), .q_d(q_d), .hw_v(hw_v), .hw_d(hw_d), .qrq(P``_qrq), .qrk(P``_qrk), .qwd(P``_qwd), .qrv(P``_qrv), \
        .qr_data(P``_qr_data), .qr_tag(P``_qr_tag), .qr_beat(P``_qr_beat), `ATT_OUTS(P)
`define ATT_WIRES(P) \
    wire P``_l_v; wire [H*132+19:0] P``_l_d; wire P``_pv_ov; wire [512:0] P``_pv_od; wire [42:0] P``_o; \
    wire [511:0] P``_sm_rd; wire [31:0] P``_fc; wire [51:0] P``_x; wire [681:0] P``_qrq; \
    wire [1:0] P``_qrk, P``_qwd, P``_qrv; wire [511:0] P``_qr_data; wire [33:0] P``_qr_tag; wire [7:0] P``_qr_beat; \
    sp_pc_model P``_pc (.clk(clk), .rst_n(rst_n), .cyc(cyc), .seed(SEED), .lat(LAT), .latr(LATR), .qrq(P``_qrq), \
        .qrk(P``_qrk), .qwd(P``_qwd), .qrv(P``_qrv), .qr_data(P``_qr_data), .qr_tag(P``_qr_tag), .qr_beat(P``_qr_beat));
    `ATT_WIRES(f)
    `ATT_WIRES(p)
    dsdv_svc_att_ref #(.H(H), .SRAM_MACRO(1), .PV_IDENTITY(1), .ROWX(1), .XN(XN)) u_f (`ATT_PORTS(f));
    dsdv_svc_att     #(.H(H), .SRAM_MACRO(1), .PV_IDENTITY(1), .ROWX(1), .XN(XN)) u_p (`ATT_PORTS(p));

    wire on = rst_n && cyc > 12;
    integer n_dq = 0, n_dl = 0, n_dp = 0, n_ds = 0;
    reg [42:0] o_mask = 0; reg [51:0] x_mask = 0;
    // request streams
    for (genvar k = 0; k < 2; k++) begin : g_pc
        for (genvar c = 0; c < 4; c++) begin : g_c
            wire [340:0] a = f_qrq[341*k +: 341], b = p_qrq[341*k +: 341];
            sp_stream #(.W(341)) s (.clk(clk), .a_v(on && a[0] && (a[1] ? c == 3 : c == 32'(a[52:51]))), .a_d(a),
                                                .b_v(on && b[0] && (b[1] ? c == 3 : c == 32'(b[52:51]))), .b_d(b));
        end
    end
    sp_stream #(.W(H*132+20)) s_l (.clk(clk), .a_v(on && f_l_v), .a_d(f_l_d), .b_v(on && p_l_v), .b_d(p_l_d));
    sp_stream #(.W(513)) s_pv (.clk(clk), .a_v(on && f_pv_ov), .a_d(f_pv_od), .b_v(on && p_pv_ov), .b_d(p_pv_od));
    sp_stream #(.W(516)) s_sm (.clk(clk), .a_v(on && f_o[13]), .a_d({f_o[17:14], f_sm_rd}), .b_v(on && p_o[13]), .b_d({p_o[17:14], p_sm_rd}));
    sp_stream #(.W(18)) s_go (.clk(clk), .a_v(on && f_o[18]), .a_d({f_o[37:30], f_o[28:19]}), .b_v(on && p_o[18]), .b_d({p_o[37:30], p_o[28:19]}));
    // the scanner's tables at every GO of the copy
    function automatic [XN*10-1:0] rk_f(); rk_f = '0; for (int i = 0; i < XN; i++) if (i < 32'(u_f.x_n)) rk_f[10*i +: 10] = u_f.x_rk[i]; endfunction
    function automatic [XN*10-1:0] rk_p(); rk_p = '0; for (int i = 0; i < XN; i++) if (i < 32'(u_p.x_n)) rk_p[10*i +: 10] = u_p.x_rk[i]; endfunction
    localparam integer TW = 512 + 512 + 16 + 1 + XN*10;
    reg [TW-1:0] tf, tp; reg tf_v = 0, tp_v = 0;
    always @(posedge clk) begin
        tf_v <= on && f_o[18]; tp_v <= on && p_o[18];
        if (on && f_o[18]) tf <= {u_f.sel_held, u_f.x_own, 16'(u_f.x_n), u_f.x_ovf, rk_f()};
        if (on && p_o[18]) tp <= {u_p.sel_held, u_p.x_own, 16'(u_p.x_n), u_p.x_ovf, rk_p()};
    end
    sp_stream #(.W(TW), .N(64)) s_tab (.clk(clk), .a_v(tf_v), .a_d(tf), .b_v(tp_v), .b_d(tp));

    integer chk = 0, diff = 0, fc_f = 0, fc_p = 0, full_f = 0, full_p = 0, occ_err = 0, occ_max = 0, n_done_f = 0, n_done_p = 0;
    integer xn_max = 0, drain = 0;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (on) begin
            chk = chk + 1;
            if ({f_qrq, f_l_v, f_l_d, f_pv_ov, f_pv_od, f_o, f_sm_rd, f_fc, f_x} !== {p_qrq, p_l_v, p_l_d, p_pv_ov, p_pv_od, p_o, p_sm_rd, p_fc, p_x}) diff = diff + 1;
            // which output differs on which cycles (for a configuration that is not cycle-exact)
            if (f_qrq !== p_qrq) n_dq = n_dq + 1;
            if ({f_l_v, f_l_d} !== {p_l_v, p_l_d}) n_dl = n_dl + 1;
            if ({f_pv_ov, f_pv_od} !== {p_pv_ov, p_pv_od}) n_dp = n_dp + 1;
            if (f_sm_rd !== p_sm_rd) n_ds = n_ds + 1;
            o_mask = o_mask | (f_o ^ p_o);
            x_mask = x_mask | (f_x ^ p_x);
            if (f_fc != 0) fc_f = fc_f | f_fc;
            if (p_fc != 0) fc_p = fc_p | p_fc;
            if (u_f.sw_have && u_f.g_own && u_f.f_full) full_f = full_f + 1;
            if (u_p.sw_have && u_p.g_own && u_p.f_full) full_p = full_p + 1;
            if (f_o[29]) n_done_f = n_done_f + 1;
            if (p_o[29]) n_done_p = n_done_p + 1;
            if (32'(u_p.x_n) > xn_max) xn_max = 32'(u_p.x_n);
            for (int k = 0; k < 2; k++) begin
`ifdef OTP_SVC_ATT_SCPIPE
                if (32'(u_p.fqc[k]) != 32'(5'(u_p.fq_w[k] - u_p.fq_r[k])) + 32'(u_p.sp_v && u_p.sp_own && u_p.sp_bank == 1'(k))
`ifdef OTP_SVC_ATT_SCFAN
                        + 32'(u_p.sf_v[k])
`endif
                    ) occ_err = occ_err + 1;
`endif
                if (32'(5'(u_p.fq_w[k] - u_p.fq_r[k])) > occ_max) occ_max = 32'(5'(u_p.fq_w[k] - u_p.fq_r[k]));
            end
        end
        if (prog_done != 0) drain = drain + 1;
        if (drain == 2000 || cyc == MAXCYC) begin : verdict
            integer err, cnt, nrq, nkv;
            if (prog_done == 0) $display("TIMEOUT programme not finished at MAXCYC=%0d", MAXCYC);
            err = 0; cnt = 0; nrq = 0; nkv = 0;
`define S(x) err = err + x.err; if (x.na != x.nb) begin cnt = cnt + 1; $display("COUNT_MISMATCH %s ref=%0d dut=%0d", `"x`", x.na, x.nb); end
            `S(g_pc[0].g_c[0].s) `S(g_pc[0].g_c[1].s) `S(g_pc[0].g_c[2].s) `S(g_pc[0].g_c[3].s)
            `S(g_pc[1].g_c[0].s) `S(g_pc[1].g_c[1].s) `S(g_pc[1].g_c[2].s) `S(g_pc[1].g_c[3].s)
            `S(s_l) `S(s_pv) `S(s_sm) `S(s_go) `S(s_tab)
            nkv = g_pc[0].g_c[2].s.na + g_pc[1].g_c[2].s.na;
            $display("SCAN_PIPE seed=%0d checks=%0d kv_fetches=%0d score_beats=%0d pv_words=%0d sm_row_beats=%0d go=%0d done=%0d/%0d x_n_max=%0d fifo_max=%0d full_stall_cycles=%0d/%0d cycle_diffs=%0d fc=%08h/%08h occ_err=%0d",
                     SEED, chk, nkv, s_l.na, s_pv.na, s_sm.na, s_go.na, n_done_f, n_done_p, xn_max, occ_max, full_f, full_p, diff, fc_f, fc_p, occ_err);
            $display("SCAN_PIPE_CYCSIG qrq=%0d l=%0d pv=%0d sm=%0d o_mask=%011h x_mask=%013h", n_dq, n_dl, n_dp, n_ds, o_mask, x_mask);
            $display("SCAN_PIPE_VERDICT %s (item mismatches=%0d, count mismatches=%0d)",
                     (prog_done != 0 && err == 0 && cnt == 0 && fc_f == 0 && fc_p == 0 && occ_err == 0 && nkv > 0 && s_pv.na > 0 && occ_max <= 16 &&
                      n_done_f == n_done_p && (`SP_EXACT == 0 || diff == 0)) ? "PASS" : "FAIL", err, cnt);
            $finish;
        end
    end
endmodule
