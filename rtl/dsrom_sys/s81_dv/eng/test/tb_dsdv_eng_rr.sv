`timescale 1ps/1ps
// S81-RTLGAP/RG-ENG (10-21): composition bench of the Engram row-read path + join (dsdv_eng_rr.sv) on REAL RTL:
//   dsdv_eng_rr_c (window former + CLOSED-source dsfd_engram_lkp_static14 + head + XQ join) -> request chain through 16
//   dsdv_eng_tap (west end + 15) with CS relay stages a hop -> 16 dsfd_ctrl_rg3 (real controller RTL, svc face idle) ->
//   per-PC PHY models (in-order, LAT ckh cycles, 8-deep queue: k_rdy = occupancy < 8) holding the Engram rows -> responses back through the
//   taps' response chain -> lookup -> XQ trains on both V rung directions.
// Concurrent traffic: a bench reader on tap/controller RD (both lanes, realistic dsdv_idx_rg3 tag codes incl. the
//   g 0 / sc 1 / cell 0 scale reads) in phases between the Engram windows, overlapping their HBM flight; rung pass-through
//   traffic (CTL single V beats both ways) before every window.
// Checks (TB_ENG_RR): windows = NgramHashState of the f_ks stream (synthetic id map in the ROM images, pos blocking);
//   every lookup row beat = the PHY image row (codes + scale byte); 24 XQ trains a window on EACH direction with the
//   rank's idx set; reader beats / tags / data / pops exact and no Engram beat leaks to the reader; rung pass-through
//   exact (+2 edges); every fault / status output 0.  Bit-exactness of the XQ payloads vs hdc_golden_v41
//   (decode_engram_rows -> quant_fp8) is checked by tools/s81_dv/eng_rr/check_eng_rr.py on the OB / XQ log lines.
// Mutants: XQ_MUT 1 (idx), 2 (e0 / e1 swapped) -> python FAIL; TAP_MUT 1 (demux without sc: steals reader scan beats),
//   2 (pops unfiltered) -> TB_ENG_RR FAIL.
module tb_dsdv_eng_rr;
    parameter integer XQ_MUT = 0;
    parameter integer TAP_MUT = 0;
    parameter integer RETURN_AGE = 1536;      // S81-FIX2/ENG 10-21: ra640 (was 512)
    parameter integer CS = 2;                  // relay stages a chain hop (die stations between controller slots)
    parameter integer RD = 5;                  // controller of the bench reader
    parameter [1:0] RANK = 2'd2;
    parameter [0:0] LAYER = 1'b1;              // hash layer: 0 = H0, 1 = H1 (H0 is one edge slower in the split)
    localparam [29:0] PCBASE = 30'h1000_0000;
    integer SEED = 1, LAT = 100, NW = 6;
    integer RDQ = 12;                          // open reader requests a lane before a window (0 = no reader traffic: age probe only)
    initial begin
        void'($value$plusargs("SEED=%d", SEED)); void'($value$plusargs("LAT=%d", LAT)); void'($value$plusargs("RDQ=%d", RDQ)); void'($value$plusargs("NW=%d", NW));
    end
    reg ck = 0, ckh = 0, rst = 0;
    always begin #417 ck = 1; #416 ck = 0; end
    always #450 ckh = ~ckh;
    longint cyc = 0, hcyc = 0;
    always @(posedge ck) cyc <= cyc + 1;
    always @(posedge ckh) hcyc <= hcyc + 1;
    function automatic [31:0] mix(input longint a);
        longint z; z = a * 64'h9E3779B97F4A7C15 + 64'(SEED) * 64'hBF58476D1CE4E5B9;
        z = (z ^ (z >> 30)) * 64'hBF58476D1CE4E5B9; z = (z ^ (z >> 27)) * 64'h94D049BB133111EB; z = z ^ (z >> 31);
        mix = z[31:0];
    endfunction
    // ------------------------------------------------------------------ DUT cluster
    reg  [52:0]  f_ks = 0;
    longint t_ks = 0;                          // edge of the last f_ks start
    wire [42:0]  rco_h; wire [267:0] pci_h;
    reg  [275:0] vi_s = 0, vi_n = 0; wire [275:0] vo_s, vo_n; wire [3:0] st;
    dsdv_eng_rr_c #(.RETURN_AGE(RETURN_AGE), .PCBASE(PCBASE), .XQ_MUT(XQ_MUT)) u_rr (.ck(ck), .rst_n(rst), .cfg_en(1'b1),
        .cfg_layer(LAYER), .cfg_rank(RANK), .f_ks(f_ks), .rco(rco_h), .pci(pci_h), .vi_s(vi_s), .vo_s(vo_s), .vi_n(vi_n),
        .vo_n(vo_n), .st(st));
`ifdef OT_S81ENG_RR_SPLIT_LOCKSTEP
    // CORE-S81-ENG 10-23: the three-core split (dsdv_eng_rr_split = cores E + H0 + H1) runs in LOCKSTEP beside the monolith on
    // the same inputs; every output bit is compared on every edge after reset release (and the crossing against the
    // monolith's lookup -> xq nets).  SPLIT_MUT 1 / 2 = negative controls (hash crossing bit flip / layer halves swapped).
    parameter integer SPLIT_MUT = 0;
    // S81-RTL-MAIN 12-25: relay rows of a plan and E's hash wait.  With HXWAIT = 12 + D the split requests its rows D edges
    // after the monolith; it is given the responses D edges later too, so the response of a request is never early.
    // rco is compared D edges apart; vo_s, vo_n and st at the same edge (the emission is timed by RETURN_AGE).
    parameter integer ROW_IN0 = 0, ROW_IN1 = 0, ROW_RES = 0;
    parameter integer HXW = 12;                // the wait in force: compiled (OT_S81ENG_HXWAIT) or from the boot word
    localparam integer LK_D = HXW - 12;
    wire [42:0] rco_hd; wire [267:0] pci_hd;
    dsdv_eng_rr_rows #(.W(268), .N(LK_D)) u_lk_pci (.ck(ck), .d(pci_h), .q(pci_hd));
    dsdv_eng_rr_rows #(.W(43), .N(LK_D)) u_lk_rco (.ck(ck), .d(rco_h), .q(rco_hd));
    wire [42:0] rco_sp; wire [275:0] vo_s_sp, vo_n_sp; wire [3:0] st_sp;
    // the split's own compiled age; BOOT_WORD 1: the bench sends RETURN_AGE and the wait HXW as a boot word on the
    // rung (2: north rung, 3: wrong unit id, 4: only as raw fragment of an XQ train, 5: without the flags, 6: age out of range)
    parameter integer SPLIT_AGE = RETURN_AGE, BOOT_WORD = 0;
    dsdv_eng_rr_split_rows #(.RETURN_AGE(SPLIT_AGE), .PCBASE(PCBASE), .XQ_MUT(XQ_MUT), .SPLIT_MUT(SPLIT_MUT),
        .ROW_IN0(ROW_IN0), .ROW_IN1(ROW_IN1), .ROW_RES(ROW_RES)) u_sp (.ck(ck),
        .rst_n(rst), .cfg_en(1'b1), .cfg_layer(LAYER), .cfg_rank(RANK), .f_ks(f_ks), .rco(rco_sp), .pci(pci_hd), .vi_s(vi_s),
        .vo_s(vo_s_sp), .vi_n(vi_n), .vo_n(vo_n_sp), .st(st_sp));
    longint lk_unf = 0;                        // edges with a wrong rung word while the split's fault st[1] is not set
    longint lk_cyc = 0, lk_bad = 0, lk_xv = 0, lk_rco = 0, lk_vo = 0;
    always @(negedge ck) if (rst) begin
        lk_cyc <= lk_cyc + 1;
        if (u_rr.o_v) lk_xv <= lk_xv + 1;
        if (rco_h[0]) lk_rco <= lk_rco + 1;
        if (vo_s[0] || vo_n[0]) lk_vo <= lk_vo + 1;
        if ((vo_s_sp !== vo_s || vo_n_sp !== vo_n) && !st_sp[1]) lk_unf <= lk_unf + 1;
        if (rco_sp !== rco_hd || vo_s_sp !== vo_s || vo_n_sp !== vo_n || st_sp !== st ||
            u_sp.hx_w !== u_rr.u_lkp.u_e.win_n) begin
            lk_bad <= lk_bad + 1;
            if (lk_bad < 4) $display("TB_ENG_RR_LOCKSTEP mismatch cyc %0d rco %0d vo_s %0d vo_n %0d st %b/%b", cyc,
                                     rco_sp !== rco_hd, vo_s_sp !== vo_s, vo_n_sp !== vo_n, st_sp, st);
        end
    end
    // S81-KITS-RTLA 10-24: the H cores capture in_w in one pin flop (+1 edge): the crossing res_m is the monolith's hres
    // one ck edge later.  Both change on negedges only, so they are compared at posedge against last posedge's hres.
    // DIE-S81-51/RF-C 11-03: H0 (res_m[575:0]) is the RE-FORM _pr half = one more edge (+2 vs hres); H1 stays +1.
    // hx_w launched at posedge (HXW_POS) and every relay row add one edge each.
`ifdef OT_S81ENG_HXW_POS
    localparam integer LK_P = 2;
`else
    localparam integer LK_P = 1;
`endif
    localparam integer LK_X1 = LK_P + ROW_IN1 + ROW_RES, LK_X0 = LK_P + 1 + ROW_IN0 + ROW_RES;
    reg [1151:0] lk_hres_d [1:16]; longint lk_xbad = 0; reg lk_arm = 0; integer lk_i;
    longint lk_age = 0;
    // dates of the request words at core E's rco pins and of the fragments at its rung pins, in edges from the f_ks start
    longint rq_f = 0, rq_l = 0, xq_f = 0, xq_l = 0; integer rq_n = 0, xq_c = 0;
    always @(negedge ck) if (rst) begin
        if (f_ks[52]) begin rq_n = 0; xq_c = 0; end
        if (rco_sp[0]) begin if (rq_n == 0) rq_f = cyc - t_ks; rq_l = cyc - t_ks; rq_n = rq_n + 1; end
        if (u_sp.u_e.u_xq.tx) begin if (xq_c == 0) xq_f = cyc - t_ks + 1; xq_l = cyc - t_ks + 1; xq_c = xq_c + 1; end
    end
    always @(posedge ck) begin
        if (rst && lk_arm && {u_sp.res_m[1151:576], u_sp.res_m[575:0]} !== {lk_hres_d[LK_X1][1151:576], lk_hres_d[LK_X0][575:0]}) begin
            lk_xbad <= lk_xbad + 1;
            if (lk_xbad < 4) $display("TB_ENG_RR_LOCKSTEP crossing mismatch cyc %0d", cyc);
        end
        lk_hres_d[1] <= u_rr.u_lkp.u_e.hres; for (lk_i = 2; lk_i <= 16; lk_i = lk_i + 1) lk_hres_d[lk_i] <= lk_hres_d[lk_i - 1];
        lk_arm <= rst;
        if (u_sp.u_e.u_lkp.u_e.hr_valid && u_sp.u_e.u_lkp.u_e.age > lk_age) lk_age <= u_sp.u_e.u_lkp.u_e.age;
    end
`endif
    // ------------------------------------------------------------------ taps, chains, controllers, PHY
    wire [42:0]  rci [0:15]; wire [42:0] rco [0:15]; wire [267:0] pci [0:15]; wire [267:0] pco [0:15];
    wire [91:0]  rqi [0:15]; wire [91:0] rqo [0:15]; wire [543:0] rri [0:15]; wire [543:0] rro [0:15];
    wire [15:0]  tf; wire [561:0] rd [0:15];
    reg  [91:0]  rdr_rq = 0;                   // bench reader lanes (controller RD)
    wire [1:0] kv [0:15], krdy [0:15], kwe [0:15], kwd [0:15], krv [0:15], krrdy [0:15];
    wire [59:0] kad [0:15]; wire [7:0] kln [0:15], krb [0:15]; wire [33:0] ktg [0:15], krt [0:15];
    wire [511:0] kwdat [0:15], krd [0:15]; wire [63:0] kws [0:15];
    // relay stages a hop (registers only)
    genvar k, s;
    generate for (k = 0; k < 16; k = k + 1) begin : g_c
        // request chain: head -> tap 15 -> ... -> tap 0 ; response chain: tap 0 -> ... -> tap 15 -> head
        reg [42:0] rq_d [0:CS]; reg [267:0] rp_d [0:CS];
        wire [42:0] rsrc = (k == 15) ? rco_h : rco[k + 1];
        wire [267:0] psrc = (k == 0) ? 268'd0 : pco[k - 1];
        always @(posedge ck) begin : g_rly
            integer i; rq_d[0] <= rsrc; rp_d[0] <= psrc;
            for (i = 1; i <= CS; i = i + 1) begin rq_d[i] <= rq_d[i - 1]; rp_d[i] <= rp_d[i - 1]; end
        end
        assign rci[k] = rq_d[CS]; assign pci[k] = rp_d[CS];
        assign rqi[k] = (k == RD) ? rdr_rq : 92'd0;
        dsdv_eng_tap_c #(.WEST(k == 0), .MUT(TAP_MUT)) u_t (.ck(ck), .rst_n(rst), .sid(4'(k)), .rci(rci[k]), .rco(rco[k]),
            .pci(pci[k]), .pco(pco[k]), .rqi(rqi[k]), .rqo(rqo[k]), .rri(rri[k]), .rro(rro[k]), .fault(tf[k]));
        dsfd_ctrl_rg3 #(.DQ(8), .RFD(24)) u_k (.clk(ck), .ckh(ckh), .rst_n(rst), .rq(682'd0), .rd(rd[k]), .ck_o(),
            .rrq(rqo[k]), .rrd(rri[k]),
            .k_v(kv[k]), .k_rdy(krdy[k]), .k_addr(kad[k]), .k_len(kln[k]), .k_tag(ktg[k]), .k_we(kwe[k]), .k_wdata(kwdat[k]),
            .k_wstrb(kws[k]), .k_wr_done(kwd[k]), .kr_v(krv[k]), .kr_rdy(krrdy[k]), .kr_tag(krt[k]), .kr_beat(krb[k]), .kr_data(krd[k]));
    end endgenerate
    reg [267:0] h_d [0:CS];
    always @(posedge ck) begin : g_hr
        integer i; h_d[0] <= pco[15]; for (i = 1; i <= CS; i = i + 1) h_d[i] <= h_d[i - 1];
    end
    assign pci_h = h_d[CS];
    // HBM image: Engram atoms written by the bench at request time; everything else = pdat
    reg [255:0] mem [longint];
    function automatic [255:0] pdat(input [29:0] a, input integer pc);
        pdat = {8{mix(64'h5100_0000 + 64'(a) * 64 + pc)}};
    endfunction
    function automatic [255:0] rdmem(input integer pc, input [29:0] a);
        longint key; key = (longint'(pc) << 32) | longint'(a);
        rdmem = mem.exists(key) ? mem[key] : pdat(a, pc);
    endfunction
    typedef struct packed { longint rdy_t; logic [29:0] a; logic [3:0] ln; logic [16:0] tg; } ent_t;
    integer pq_max = 0; longint lat_max = 0;   // OT_ENG_TB_PCC: most requests in a channel, longest read (ckh, lanes included)
    integer PHYD = 0; initial void'($value$plusargs("PHYD=%d", PHYD));
    integer e_ovf = 0;                         // DS85-RG3: PHY queue overruns (credit contract)
    genvar gp;
    generate for (k = 0; k < 16; k = k + 1) begin : g_phy
        for (gp = 0; gp < 2; gp = gp + 1) begin : g_pc
`ifdef OT_ENG_TB_PCC
            // S81-RTL-MAIN 12-25: the real channel controller ot_s81_hbm_pcc (refresh, bank timing) with its device model,
            // 1 + PHYD ckh of lane each way; the data comes from the bench image as in the plain model below
            localparam integer QMSK = 511;
            reg [64:0] rqp [0:QMSK]; reg [21:0] rsp [0:QMSK]; reg [8:0] pw = 0; integer pi;
            initial for (pi = 0; pi <= QMSK; pi = pi + 1) begin rqp[pi] = 0; rsp[pi] = 0; end
            wire [8:0] pr = pw - 9'd1 - 9'(PHYD); wire [64:0] rqo_ = rqp[pr]; wire [21:0] rso_ = rsp[pr];
            wire q_rdy, r_v; wire [16:0] r_tag; wire [3:0] r_beat; wire [2:0] dc; wire [3:0] dbk; wire [20:0] drw; wire [4:0] dcl;
            wire [255:0] dw, dr; wire [31:0] ds; wire drv, vio;
            ot_s81_hbm_pcc u_p (.clk(ckh), .rst_n(rst), .q_v(rqo_[0]), .q_rdy(q_rdy), .q_addr(rqo_[30:1]), .q_len(rqo_[34:31]),
                .q_tag(rqo_[51:35]), .q_we(1'b0), .q_wdata(256'd0), .q_wstrb(32'd0), .wr_done(), .r_v(r_v), .r_rdy(1'b1),
                .r_tag(r_tag), .r_beat(r_beat), .r_data(), .d_cmd(dc), .d_bank(dbk), .d_row(drw), .d_col(dcl), .d_wdata(dw),
                .d_wstrb(ds), .d_rv(drv), .d_rdata(dr), .n_ref(), .n_rd());
            ot_s81_hbm3e_dev_bm u_dv (.clk(ckh), .rst_n(rst), .d_cmd(dc), .d_bank(dbk), .d_row(drw), .d_col(dcl), .d_wdata(dw),
                .d_wstrb(ds), .d_rv(drv), .d_rdata(dr), .viol(vio), .viol_code());
            reg [29:0] aq [$]; reg [3:0] lq [$]; longint tq [$]; integer nq = 0; reg [255:0] rdat = 0; reg [21:0] rs1 = 0;
            assign krdy[k][gp] = 1'b1; assign kwd[k][gp] = 1'b0;
            assign krv[k][gp] = rs1[0]; assign krt[k][17 * gp +: 17] = rs1[21:5]; assign krb[k][4 * gp +: 4] = rs1[4:1];
            assign krd[k][256 * gp +: 256] = rdat;
            always @(posedge ckh) begin
                pw <= pw + 1;
                rqp[pw] <= {13'd0, ktg[k][17 * gp +: 17], kln[k][4 * gp +: 4], kad[k][30 * gp +: 30], kv[k][gp]};
                rsp[pw] <= {r_tag, r_beat, r_v};
                if (rst && rqo_[0] && !q_rdy) begin e_ovf = e_ovf + 1; $display("TB_ENG_RR channel controller %0d.%0d refused a request", k, gp); end
                if (kv[k][gp]) begin aq.push_back(kad[k][30 * gp +: 30]); lq.push_back(kln[k][4 * gp +: 4]); tq.push_back(hcyc); nq = nq + 1; if (nq > pq_max) pq_max = nq; end
                rs1 <= rso_;
                if (rso_[0]) begin
                    rdat <= rdmem(2 * k + gp, aq[0] + 30'(rso_[4:1]));
                    if (rso_[4:1] + 4'd1 == lq[0]) begin
                        if (hcyc - tq[0] > lat_max) lat_max = hcyc - tq[0];
                        void'(aq.pop_front()); void'(lq.pop_front()); void'(tq.pop_front()); nq = nq - 1;
                    end
                end
                if (rs1[0] && !krrdy[k][gp]) begin e_ovf = e_ovf + 1; $display("TB_ENG_RR response refused %0d.%0d", k, gp); end
                if (vio) begin e_ovf = e_ovf + 1; end
            end
`else
            ent_t q[$];
            reg [3:0] bt = 0; reg rv = 0; reg [16:0] rtg = 0; reg [3:0] rbt = 0; reg [255:0] rdat = 0;
            // DS85-RG3 11-10: PHY face contract since S81-TRANSPORT-FIX (930bc9c0c2): the controller presents by end-to-end
            // credit (PQD 8 outstanding until the last beat / wr_done) into the bound ot_s81_hbm_pcc's 8-deep queue (q_rdy =
            // occupancy < QD), so the PHY never refuses.  The former random refusing k_rdy (mod 4) dropped every word
            // presented while low (only kv && krdy was queued).  q holds a request until its last beat, so q.size() <= the
            // controller's outstanding count <= 8; a word presented with 8 queued FAILS the bench (credit overrun).
            assign krdy[k][gp] = rst && q.size() < 8;
            assign krv[k][gp] = rv; assign krt[k][17 * gp +: 17] = rtg; assign krb[k][4 * gp +: 4] = rbt;
            assign krd[k][256 * gp +: 256] = rdat; assign kwd[k][gp] = 1'b0;
            always @(posedge ckh) begin
                if (kv[k][gp] && q.size() >= 8) begin e_ovf = e_ovf + 1; $display("TB_ENG_RR PHY queue overflow ctrl %0d pc %0d (credit contract)", k, gp); end
                else if (kv[k][gp]) q.push_back('{hcyc + LAT, kad[k][30 * gp +: 30], kln[k][4 * gp +: 4], ktg[k][17 * gp +: 17]});
                if (rv && krrdy[k][gp]) rv <= 1'b0;
                if ((!rv || krrdy[k][gp]) && q.size() > 0 && q[0].rdy_t <= hcyc) begin
                    rv <= 1'b1; rtg <= q[0].tg; rbt <= bt; rdat <= rdmem(2 * k + gp, q[0].a + 30'(bt));
                    if (bt + 4'd1 == q[0].ln) begin bt <= 0; void'(q.pop_front()); end else bt <= bt + 4'd1;
                end
            end
`endif
        end
    end endgenerate
    // ------------------------------------------------------------------ Engram rows (written when the lookup requests)
    integer e_unf = 0;                         // wrong row beats while the fault st[1] is not set
    integer errs = 0, e_win = 0, e_ob = 0, e_xq = 0, e_rd = 0, e_rung = 0, e_flt = 0;
    integer win_n = 0, ob_n = 0, xq_n [0:1], rd_rq = 0, rd_beats = 0, rd_pops = 0, rung_n = 0;
    reg [7:0] rowb [0:5][0:271];
    // log lines carry the window by count (48 row beats, 24 trains a window): at GAP 1 the next window has already started
    integer req_j = 0;
    always @(negedge ck) if (rst && u_rr.hq_v) begin : g_fill
        integer j, kk, off; reg [31:0] crc, m; longint atom, key; reg [35:0] ba;
        j = u_rr.hq_tag;
        ba = u_rr.u_lkp.u_e.baddr[j];
        off = ba[4:0];
        if (ba[35:5] !== u_rr.hq_atom) begin e_ob = e_ob + 1; $display("TB_ENG_RR request atom %h != baddr %h", u_rr.hq_atom, ba); end
        crc = 32'hffffffff;
        for (kk = 0; kk < 264; kk = kk + 1) begin : g_b
            integer bi;
            m = mix(64'h6100_0000 + 64'(win_n) * 4096 + j * 300 + kk);
            if (kk < 256) rowb[j][kk] = (m[6:0] == 7'h7F) ? {m[7], 7'h7E} : m[7:0];            // no NaN code
            else rowb[j][kk] = 8'd110 + 8'(m % 26);                                           // scale 2^-17 .. 2^8
            for (bi = 7; bi >= 0; bi = bi - 1) crc = {crc[30:0], 1'b0} ^ ((crc[31] ^ rowb[j][kk][bi]) ? 32'h04c11db7 : 32'd0);
        end
        for (kk = 0; kk < 4; kk = kk + 1) rowb[j][264 + kk] = crc[8 * kk +: 8];
        for (kk = 268; kk < 272; kk = kk + 1) rowb[j][kk] = 8'd0;
        for (kk = 0; kk < 9; kk = kk + 1) begin : g_a
            reg [255:0] w; integer b;
            atom = longint'(ba[35:5]) + kk;
            key = (longint'(atom & 31) << 32) | longint'(PCBASE + 30'(atom >> 5));
            w = mem.exists(key) ? mem[key] : 256'd0;
            for (b = 0; b < 32; b = b + 1) if (32 * kk + b >= off && 32 * kk + b - off < 272) w[8 * b +: 8] = rowb[j][32 * kk + b - off];
            mem[key] = w;
        end
    end
    // lookup row beats: = the image row; logged for the python bit-exact check
    always @(negedge ck) if (rst && u_rr.o_v) begin : g_ob
        integer j, kk; reg [263:0] exp_;
        j = u_rr.o_col - 5'(6 * RANK);
        for (kk = 0; kk < 32; kk = kk + 1) exp_[8 * kk +: 8] = rowb[j][32 * u_rr.o_beat + kk];
        exp_[263:256] = rowb[j][256 + u_rr.o_beat];
        if (u_rr.o_d !== exp_) begin e_ob = e_ob + 1; if (!st[1]) e_unf = e_unf + 1; if (e_ob <= 4) $display("TB_ENG_RR row beat mismatch col %0d beat %0d", u_rr.o_col, u_rr.o_beat); end
        $display("OB %0d %0d %0d %h", ob_n / 48, u_rr.o_col, u_rr.o_beat, u_rr.o_d);
        ob_n = ob_n + 1;
    end
    // latency record (priced into the compiler schedule): f_ks start -> win_v / first request / max response age at the
    // lookup engine / first and last XQ fragment on the rung
    longint l_win = 0, l_rq = 0, l_x0 = 0, l_x1 = 0; integer age_max = 0, nfr = 0;
    always @(negedge ck) if (rst) begin
        if (f_ks[52]) begin t_ks = cyc; nfr = 0; end
        if (u_rr.win_v) l_win = cyc - t_ks;
        if (u_rr.hq_v && u_rr.hq_tag == 0) l_rq = cyc - t_ks;
        if (u_rr.u_lkp.u_e.hr_valid && u_rr.u_lkp.u_e.age > age_max) age_max = u_rr.u_lkp.u_e.age;
        if (u_rr.u_xq.tx) begin if (nfr == 0) l_x0 = cyc - t_ks; nfr = nfr + 1; l_x1 = cyc - t_ks; end
    end
    // ------------------------------------------------------------------ windows: NgramHashState model
    function automatic [16:0] cid(input [20:0] t); cid = 17'((longint'(t) * 7919 + 11) % 99092); endfunction
    reg [16:0] hist [0:63][0:2];
    reg [67:0] exp_win [$];
    always @(negedge ck) if (rst && u_rr.win_v) begin
        if (exp_win.size() == 0 || u_rr.win_ids !== exp_win[0]) begin
            e_win = e_win + 1; $display("TB_ENG_RR window %0d mismatch %h exp %h", win_n, u_rr.win_ids, exp_win.size() ? exp_win[0] : 68'd0);
        end
        if (exp_win.size()) void'(exp_win.pop_front());
        win_n = win_n + 1;
    end
    // ------------------------------------------------------------------ XQ trains on both directions
    reg [1103:0] fb [0:1]; integer fn [0:1];
    initial begin fn[0] = 0; fn[1] = 0; xq_n[0] = 0; xq_n[1] = 0; end
    reg [275:0] ps [0:1][0:1];
    always @(posedge ck) begin ps[0][0] <= vi_s; ps[0][1] <= ps[0][0]; ps[1][0] <= vi_n; ps[1][1] <= ps[1][0]; end
    reg prev_tx = 0;                           // tx during the previous cycle: vo carries that cycle's fragment
    always @(negedge ck) if (rst) begin : g_xq
        integer d; reg [275:0] v;
        // rung pass-through (+2 edges) whenever the previous cycle sent no own fragment
        if (!prev_tx && cyc > 40 && (vo_n !== ps[0][1] || vo_s !== ps[1][1])) begin
            e_rung = e_rung + 1; if (e_rung <= 4) $display("TB_ENG_RR rung pass-through mismatch cyc %0d", cyc);
        end
        for (d = 0; d < 2; d = d + 1) begin
            v = d ? vo_n : vo_s;
            if (prev_tx || fn[d] != 0) begin
                if (fn[d] == 0 && !(v[0] && v[3:1] == 3'd1)) begin e_xq = e_xq + 1; $display("TB_ENG_RR dir %0d train without XQ header", d); end
                fb[d][276 * fn[d] +: 276] = v;
                if (fn[d] == 3) begin
                    $display("XQ %0d %0d %0d %h", d, xq_n[d] / 24, fb[d][20:13], fb[d][552:21]);
                    if (fb[d][20:13] < 8'(24 * RANK) || fb[d][20:13] >= 8'(24 * RANK + 24)) begin e_xq = e_xq + 1; $display("TB_ENG_RR idx %0d outside the rank", fb[d][20:13]); end
                    xq_n[d] = xq_n[d] + 1; fn[d] = 0;
                end else fn[d] = fn[d] + 1;
            end
        end
        prev_tx = u_rr.u_xq.tx;
    end
    // ------------------------------------------------------------------ rung pass-through (+2 edges)
    // ------------------------------------------------------------------ bench reader (controller RD, both lanes)
    typedef struct packed { logic [29:0] a; logic [3:0] ln; logic [9:0] t; } rq_t;
    rq_t rqq [0:1][$];
    reg [3:0] rbeat [0:1]; integer own [0:1];
    initial begin rbeat[0] = 0; rbeat[1] = 0; own[0] = 0; own[1] = 0; end
    always @(negedge ck) if (rst) begin : g_rchk
        integer p; reg [271:0] l;
        for (p = 0; p < 2; p = p + 1) begin
            l = rro[RD][272 * p +: 272];
            if (l[1]) begin rd_pops = rd_pops + 1; own[p] = own[p] - 1; end
            if (l[0]) begin
                rd_beats = rd_beats + 1;
                if (rqq[p].size() == 0) begin e_rd = e_rd + 1; if (e_rd <= 4) $display("TB_ENG_RR reader beat with no request pc %0d tag %h", p, l[15:6]); end
                else begin
                    if (l[15:6] !== rqq[p][0].t || l[5:2] !== rbeat[p] || l[271:16] !== pdat(rqq[p][0].a + 30'(rbeat[p]), 2 * RD + p)) begin
                        e_rd = e_rd + 1; if (e_rd <= 4) $display("TB_ENG_RR reader beat mismatch pc %0d tag %h/%h", p, l[15:6], rqq[p][0].t);
                    end
                    if (rbeat[p] + 4'd1 == rqq[p][0].ln) begin rbeat[p] = 0; void'(rqq[p].pop_front()); end else rbeat[p] = rbeat[p] + 4'd1;
                end
            end
        end
    end
    function automatic [9:0] rtag(input integer n);       // dsdv_idx_rg3 tag10 codes {g, slot3, cell4, sc, s3}
        reg [31:0] m; m = mix(64'h6300_0000 + n);
        case (m[1:0])
            2'd0: rtag = {1'b0, m[4:2], 4'd0, 1'b1, m[5]};                     // scan k 0: scales (sc 1, cell 0)
            2'd1, 2'd2: rtag = {1'b0, m[4:2], {m[8:6], 1'b0}, 1'b0, m[5]};     // scan cells 0, 2, .. 14 (sc 0)
            default: rtag = {1'b1, m[4:2], m[9:6], m[10], m[5]};               // gather
        endcase
    endfunction
    // ------------------------------------------------------------------ stimulus
    parameter integer GAP = 400;                       // idle edges between windows; the lookup needs at least 1: active falls RETURN_AGE + 64 edges after the accept
    localparam integer SP = RETURN_AGE + 64 + GAP;     // edges between windows
    initial begin : g_run
        integer w, u, p, n, kk, users [0:5], posn [0:63]; reg [20:0] tok; longint t0, tw;
        users[0] = 3; users[1] = 7; users[2] = 3; users[3] = 9; users[4] = 3; users[5] = 7;
        for (u = 0; u < 64; u = u + 1) posn[u] = 0;
        repeat (20) @(posedge ck); rst = 1; t0 = cyc;
`ifdef OT_S81ENG_RR_SPLIT_LOCKSTEP
        if (BOOT_WORD != 0) begin : g_aw
            reg [275:0] aw;
            repeat (60) @(negedge ck);
            aw = 276'd0; aw[0] = 1'b1; aw[41] = 1'b1; aw[49:42] = (BOOT_WORD == 3) ? 8'hE7 : 8'hE6; aw[50] = BOOT_WORD != 5; aw[65] = aw[50]; aw[71:66] = HXW[5:0];
            aw[64:51] = (BOOT_WORD == 6) ? 14'd63 : RETURN_AGE[13:0];
            if (BOOT_WORD == 4) begin vi_s = {272'd0, 3'd1, 1'b1}; repeat (2) begin @(negedge ck); vi_s = aw; end @(negedge ck); vi_s = 276'd1 << 100; end
            else if (BOOT_WORD == 2) vi_n = aw; else vi_s = aw;
            @(negedge ck); vi_s = 276'd0; vi_n = 276'd0;
        end
`endif
        n = 0;
        for (w = 0; w < NW; w = w + 1) begin
            tw = t0 + 200 + w * SP;
            // rung traffic + reader burst before the window (reader responses still in flight when it starts)
            while (cyc < tw - 160) begin
                @(negedge ck);
                vi_s = 0; vi_n = 0; rdr_rq[0] = 0; rdr_rq[46] = 0;
                rdr_rq[1] = own[0] > 0; rdr_rq[47] = own[1] > 0;   // reader window: open while its requests are owed
                if (cyc >= tw - 250 && cyc < tw - 40 && cyc % 9 == 0) begin
                    vi_s[275:20] = {8{mix(cyc * 3 + 1)}}; vi_s[3:0] = 4'b0001; rung_n = rung_n + 1; end
                if (cyc >= tw - 250 && cyc < tw - 40 && cyc % 11 == 0) begin
                    vi_n[275:20] = {8{mix(cyc * 5)}}; vi_n[3:0] = 4'b0001; rung_n = rung_n + 1; end
            end
            while (cyc < tw - 20) begin
                @(negedge ck);
                vi_s = 0; vi_n = 0; rdr_rq[0] = 0; rdr_rq[46] = 0;
                rdr_rq[1] = 1; rdr_rq[47] = 1;
                for (p = 0; p < 2; p = p + 1) if (own[p] < RDQ && mix(64'h5600_0000 + cyc * 2 + p) % 3 == 0) begin : g_i
                    rq_t r; reg [31:0] m;
                    m = mix(64'h5700_0000 + n);
                    r.a = 30'(50000 + 16 * n + p); r.ln = 4'(1 + m[1:0]); r.t = rtag(n);
                    rdr_rq[46 * p +: 46] = {r.t, r.ln, r.a, 1'b1, 1'b1};
                    rqq[p].push_back(r); own[p] = own[p] + 1; rd_rq = rd_rq + 1; n = n + 1;
                end
            end
            @(negedge ck); rdr_rq[0] = 0; rdr_rq[46] = 0; rdr_rq[1] = own[0] > 0; rdr_rq[47] = own[1] > 0;
            // the token start of user users[w % 6]
            u = users[w % 6]; tok = 21'(mix(64'h6200_0000 + w) % 129280);
            begin : g_exp
                reg [16:0] c; reg b1, b2, b3;
                c = cid(tok); b1 = posn[u] < 1; b2 = b1 | (posn[u] < 2); b3 = b2 | (posn[u] < 3);
                exp_win.push_back({b3 ? 17'd2 : hist[u][2], b2 ? 17'd2 : hist[u][1], b1 ? 17'd2 : hist[u][0], c});
                hist[u][2] = hist[u][1]; hist[u][1] = hist[u][0]; hist[u][0] = c;
            end
            f_ks = {1'b1, 10'(u), tok, 21'(posn[u])}; posn[u] = posn[u] + 1;
            @(negedge ck); f_ks = 0; rdr_rq[1] = own[0] > 0; rdr_rq[47] = own[1] > 0;
        end
        while (cyc < t0 + 200 + NW * SP + (GAP < 200 ? 200 : 0)) begin @(negedge ck); rdr_rq[1] = own[0] > 0; rdr_rq[47] = own[1] > 0; end
        // ------------------------------------------------------------------ verdict
        if (win_n != NW) begin e_win = e_win + 1; $display("TB_ENG_RR windows %0d != %0d", win_n, NW); end
        if (ob_n != 48 * NW) begin e_ob = e_ob + 1; $display("TB_ENG_RR row beats %0d != %0d", ob_n, 48 * NW); end
        if (xq_n[0] != 24 * NW || xq_n[1] != 24 * NW) begin e_xq = e_xq + 1; $display("TB_ENG_RR XQ trains %0d / %0d != %0d", xq_n[0], xq_n[1], 24 * NW); end
        if (rqq[0].size() != 0 || rqq[1].size() != 0) begin e_rd = e_rd + 1; $display("TB_ENG_RR reader requests unanswered %0d %0d", rqq[0].size(), rqq[1].size()); end
        if (rd_pops != rd_rq) begin e_rd = e_rd + 1; $display("TB_ENG_RR reader pops %0d != requests %0d", rd_pops, rd_rq); end
        if (st !== 4'd0 || tf !== 16'd0) begin e_flt = e_flt + 1; $display("TB_ENG_RR faults st %b taps %b", st, tf); end
        for (kk = 0; kk < 16; kk = kk + 1) if (rd[kk][561] !== 1'b0) begin e_flt = e_flt + 1; $display("TB_ENG_RR controller %0d status fault", kk); end
        errs = e_win + e_ob + e_xq + e_rd + e_rung + e_flt + e_ovf;
`ifdef OT_S81ENG_RR_SPLIT_LOCKSTEP
        $display("TB_ENG_RR_LOCKSTEP split_mut %0d cycles %0d row_beats %0d rco_words %0d rung_words %0d mismatches %0d",
                 SPLIT_MUT, lk_cyc, lk_xv, lk_rco, lk_vo, lk_bad + lk_xbad);
        $display("TB_ENG_RR_LOCKSTEP_CFG layer %0d wait %0d rows in0 %0d in1 %0d res %0d output_mismatches %0d crossing_mismatches %0d max_response_age %0d / RETURN_AGE %0d split_st %b unflagged_rung %0d unflagged_rows %0d",
                 LAYER, 12 + LK_D, ROW_IN0, ROW_IN1, ROW_RES, lk_bad, lk_xbad, lk_age, RETURN_AGE, st_sp, lk_unf, e_unf);
        $display("TB_ENG_RR_LOCKSTEP_DATES (split, edges from the f_ks start, last window) request words %0d first %0d last %0d ; fragments %0d first %0d last %0d",
                 rq_n, rq_f, rq_l, xq_c, xq_f, xq_l);
        if (lk_bad != 0 || lk_xbad != 0 || lk_xv == 0) errs = errs + 1;
`endif
        if (pq_max != 0) $display("TB_ENG_RR_HBM channel queue max %0d longest read %0d ckh (PHYD %0d each way) max_response_age %0d / RETURN_AGE %0d", pq_max, lat_max, PHYD, age_max, RETURN_AGE);
        $display("TB_ENG_RR_LAT (edges from the f_ks start, last window) win_v %0d first_request %0d max_response_age %0d / RETURN_AGE %0d first_fragment %0d last_fragment %0d",
                 l_win, l_rq, age_max, RETURN_AGE, l_x0 + 1, l_x1 + 1);
        $display("TB_ENG_RR_STATS xq_mut %0d tap_mut %0d seed %0d lat %0d windows %0d row_beats %0d xq %0d/%0d reader rq %0d beats %0d pops %0d rung %0d errs win %0d ob %0d xq %0d rd %0d rung %0d flt %0d",
                 XQ_MUT, TAP_MUT, SEED, LAT, win_n, ob_n, xq_n[0], xq_n[1], rd_rq, rd_beats, rd_pops, rung_n, e_win, e_ob, e_xq, e_rd, e_rung, e_flt);
        if (errs != 0 || rd_rq == 0 || rung_n == 0) $display("TB_ENG_RR FAIL"); else $display("TB_ENG_RR PASS");
        $finish;
    end
endmodule
