#!/usr/bin/env python3
# FUND-SVCATT: add -DOT_SVC_ATT_WSTG (face register on every att-controller memory write) to dsdv_svc_att.sv
import sys, re
p = sys.argv[1]
s = open(p).read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, n, old)
    s = s.replace(old, new)

# ---- header comment + mutant selector
rep("""`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5""", """// OT_SVC_ATT_WSTG (FUND-SVCATT 12-03, default off; undefined = unchanged logic): a face register on EVERY memory write
// of the share -- the SEL queue (sw / sw_base / sw_n), qmem, pmem, land / wsc (both PC response ports and ROWS), the fetch
// FIFO fq, sel_held / x_own / x_rk and pvq.  Valid, address and data are registered together and the write completes one
// cycle later; every flag that lets a reader see the entry (sw_w, pw, pres, spres, fq's committed pointer fq_wc, pvw)
// moves with it.  Allocation / full flags (fq_w in f_full, q_have, x_n) stay where they were.  Data copies are kept
// registers per face (ot_hdc_v41x_kreg), so each can be placed at its own memory.  Compiler (lower_svc --svc-wstg):
// P_ARR + 1, KPV + 1, landing minima + 1 (ROWS), + 2 (WIN_LOAD), + 3 (SEL_IDS).
// OT_SVC_ATT_WSTG_MUT=n (bench negative controls): face n takes the LIVE data with the registered valid / address:
// 1 sw, 2 qmem, 3 pmem, 4 land PC ports, 5 fq, 6 sel_held, 7 pvq, 8 land ROWS.
`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5""")
rep("""    localparam integer D = 32, TD = 32, NL = 4, NT = NL * (D / TD), R = TD / H;
""", """    localparam integer D = 32, TD = 32, NL = 4, NT = NL * (D / TD), R = TD / H;
`ifdef OT_SVC_ATT_WSTG_MUT
    localparam integer WSM = `OT_SVC_ATT_WSTG_MUT;
`else
    localparam integer WSM = 0;
`endif
""")

# ---- (1) SEL queue
rep("""    always @(posedge clk) if (sel_pay) begin
`ifndef OT_SVC_ATT_MEM_MACRO
        sw[sw_w[4:0]] <= q_d;
`endif
        sw_base[sw_w[4:0]] <= sw_pay_b;
        sw_n[sw_w[4:0]] <= sw_pay_n;
    end
""", """    // SEL queue write bundle {valid, data, base, count}
    wire sel_wv; wire [511:0] sel_wd; wire [9:0] sel_wb; wire [4:0] sel_wn;
`ifdef OT_SVC_ATT_WSTG
    wire [511:0] sel_wd_q;
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_ws_sv (.clk(clk), .rst_n(rn_a), .d(sel_pay), .q(sel_wv));
    ot_hdc_v41x_kreg #(.W(512)) u_ws_sd (.clk(clk), .rst_n(rn_a), .d(q_d), .q(sel_wd_q));
    ot_hdc_v41x_kreg #(.W(15)) u_ws_sa (.clk(clk), .rst_n(rn_a), .d({sw_pay_b, sw_pay_n}), .q({sel_wb, sel_wn}));
    assign sel_wd = (WSM == 1) ? q_d : sel_wd_q;
`else
    assign sel_wv = sel_pay; assign sel_wd = q_d; assign sel_wb = sw_pay_b; assign sel_wn = sw_pay_n;
`endif
    always @(posedge clk) if (sel_wv) begin
`ifndef OT_SVC_ATT_MEM_MACRO
        sw[sw_w[4:0]] <= sel_wd;
`endif
        sw_base[sw_w[4:0]] <= sel_wb;
        sw_n[sw_w[4:0]] <= sel_wn;
    end
""")
rep("""            if (sel_pay) begin sw_w <= sw_w + 1'b1; if (sw_w - sw_r >= 6'd32) fc[5] <= 1'b1; end
""", """            if (sel_wv) begin sw_w <= sw_w + 1'b1; if (sw_w - sw_r >= 6'd32) fc[5] <= 1'b1; end
""")
rep(""".clk(clk), .rp(sw_r[4:0]), .adv(sw_adv), .we(sel_pay), .wa(sw_w[4:0]), .wd(q_d), .rd(swd));""",
    """.clk(clk), .rp(sw_r[4:0]), .adv(sw_adv), .we(sel_wv), .wa(sw_w[4:0]), .wd(sel_wd), .rd(swd));""")
rep(""".clk(clk), .rp(sw_r[4:0]), .we(sel_pay), .wa(sw_w[4:0]), .wd(q_d), .rd(swd));""",
    """.clk(clk), .rp(sw_r[4:0]), .we(sel_wv), .wa(sw_w[4:0]), .wd(sel_wd), .rd(swd));""")
rep("""    wire nb_h0 = sel_pay && sw_w[4:0] == sw_r[4:0], nb_h1 = sel_pay && sw_w[4:0] == sw_r1;""",
    """    wire nb_h0 = sel_wv && sw_w[4:0] == sw_r[4:0], nb_h1 = sel_wv && sw_w[4:0] == sw_r1;""")
rep("""begin sw_nh <= sw_pay_n; sw_bh <= sw_pay_b; end""", """begin sw_nh <= sel_wn; sw_bh <= sel_wb; end""")

# ---- (2) qmem, (3) pmem, (4) land / wsc / ROWS, (5) fq, (6) sel_held
rep("""    wire q_word = pay_mine && f_type == 4'd1 && f_idx[3:0] == qt;
""", """    wire q_word = pay_mine && f_type == 4'd1 && f_idx[3:0] == qt;
    wire p_word = pay_mine && f_type == 4'd5;
    // qmem / pmem / ROWS-landing write bundles
    wire qm_wv, pm_wv, rl_wv;
    wire [3:0] qm_wa;
    wire [D*16-1:0] qm_wd;
    wire [TD*16-1:0] pm_wd;
    wire [9:0] rl_wa;
    wire [143:0] rl_wd;
    // PC-response landing write bundles (land and wsc share the data register)
    wire [1:0] lw_v, ws_v;
    wire [9:0] lw_a [0:1];
    wire [255:0] lw_d [0:1];
    wire [1:0] ws_i [0:1];
    wire [1:0] lw_v0, ws_v0;
    wire [9:0] lw_a0 [0:1];
    wire [255:0] lw_d0 [0:1];
    wire [1:0] ws_i0 [0:1];
    for (genvar lp = 0; lp < 2; lp = lp + 1) begin : g_lw
        wire [16:0] tg = qr_tag[17*lp +: 17];
        wire [11:0] off = 12'(tg[13:10]) * 12'd144;
        wire [3:0] beat = qr_beat[4*lp +: 4];
        wire [255:0] data = qr_data[256*lp +: 256];
        wire [511:0] two = {data, hold[lp]};
        wire sel_ok = tg[16:15] == 2'd2 && ((32'(off[7:0]) + 144 <= 256 && beat == 4'd0) || beat == 4'd1);
        assign lw_v0[lp] = qrv[lp] && (tg[16:15] == 2'd0 || sel_ok);
        assign lw_a0[lp] = tg[16:15] == 2'd0 ? {2'd0, tg[7:0]} : 10'(wcount) + tg[9:0];
        assign lw_d0[lp] = tg[16:15] != 2'd2 ? data :
                           (32'(off[7:0]) + 144 <= 256 && beat == 4'd0) ? {112'd0, 144'(data >> off[7:0])} :
                                                                          {112'd0, 144'(two >> off[7:0])};
        assign ws_v0[lp] = qrv[lp] && tg[16:15] == 2'd1;
        assign ws_i0[lp] = {tg[1], tg[0]};
`ifdef OT_SVC_ATT_WSTG
        wire [255:0] d_q;
        ot_hdc_v41x_kreg #(.W(2), .R(1)) u_ws_lv (.clk(clk), .rst_n(rn_a), .d({ws_v0[lp], lw_v0[lp]}), .q({ws_v[lp], lw_v[lp]}));
        ot_hdc_v41x_kreg #(.W(12)) u_ws_la (.clk(clk), .rst_n(rn_a), .d({ws_i0[lp], lw_a0[lp]}), .q({ws_i[lp], lw_a[lp]}));
        ot_hdc_v41x_kreg #(.W(256)) u_ws_ld (.clk(clk), .rst_n(rn_a), .d(lw_d0[lp]), .q(d_q));
        assign lw_d[lp] = (WSM == 4) ? lw_d0[lp] : d_q;
`else
        assign lw_v[lp] = lw_v0[lp]; assign ws_v[lp] = ws_v0[lp]; assign lw_a[lp] = lw_a0[lp];
        assign lw_d[lp] = lw_d0[lp]; assign ws_i[lp] = ws_i0[lp];
`endif
    end
`ifdef OT_SVC_ATT_WSTG
    wire [D*16-1:0] qm_wd_q;
    wire [TD*16-1:0] pm_wd_q;
    wire [143:0] rl_wd_q;
    ot_hdc_v41x_kreg #(.W(3), .R(1)) u_ws_v (.clk(clk), .rst_n(rn_a), .d({q_word, p_word, rw_v}), .q({qm_wv, pm_wv, rl_wv}));
    ot_hdc_v41x_kreg #(.W(14)) u_ws_a (.clk(clk), .rst_n(rn_a), .d({f_hdr[448], f_idx[6:4], rw_slot}), .q({qm_wa, rl_wa}));
    ot_hdc_v41x_kreg #(.W(D*16)) u_ws_qd (.clk(clk), .rst_n(rn_a), .d(q_d), .q(qm_wd_q));
    ot_hdc_v41x_kreg #(.W(TD*16)) u_ws_pd (.clk(clk), .rst_n(rn_a), .d(q_d), .q(pm_wd_q));
    ot_hdc_v41x_kreg #(.W(144)) u_ws_rd (.clk(clk), .rst_n(rn_a), .d(rw_bits), .q(rl_wd_q));
    assign qm_wd = (WSM == 2) ? q_d : qm_wd_q;
    assign pm_wd = (WSM == 3) ? q_d : pm_wd_q;
    assign rl_wd = (WSM == 8) ? rw_bits : rl_wd_q;
`else
    assign qm_wv = q_word; assign pm_wv = p_word; assign rl_wv = rw_v;
    assign qm_wa = {f_hdr[448], f_idx[6:4]}; assign rl_wa = rw_slot;
    assign qm_wd = q_d; assign pm_wd = q_d; assign rl_wd = rw_bits;
`endif
    // fetch FIFO push / sel_held bundles
    wire fq_ps = sw_step && sw_i < sw_nc && g_own;
    wire sh_ps = sw_step && sw_i < sw_nc;
    wire xr_ps = RX && fq_ps && 32'(x_n) < XN;
    wire fqs_v, fqs_pc, sh_v, sh_held, sh_own, xr_v;
    wire [3:0] fqs_wa;
    wire [25:0] fqs_d;
    wire [9:0] sh_rank;
    wire [$clog2(XN)-1:0] xr_a;
    wire [4:0] fq_wc [0:1];                          // the write pointer as the reader sees it
`ifdef OT_SVC_ATT_WSTG
    wire [25:0] fqs_d_q;
    wire [9:0] sh_rank_q;
    reg [4:0] fq_wc_q [0:1];
    ot_hdc_v41x_kreg #(.W(3), .R(1)) u_ws_fv (.clk(clk), .rst_n(rn_a), .d({fq_ps, sh_ps, xr_ps}), .q({fqs_v, sh_v, xr_v}));
    ot_hdc_v41x_kreg #(.W(5)) u_ws_fa (.clk(clk), .rst_n(rn_a), .d({sid_g[8], fq_w[sid_g[8]][3:0]}), .q({fqs_pc, fqs_wa}));
    ot_hdc_v41x_kreg #(.W(26)) u_ws_fd (.clk(clk), .rst_n(rn_a), .d({sid_g[3:0], s_rank, sid_g[20:9]}), .q(fqs_d_q));
    ot_hdc_v41x_kreg #(.W(12)) u_ws_hd (.clk(clk), .rst_n(rn_a), .d({sid_g[7:6] == st_r, g_own, s_rank}), .q({sh_held, sh_own, sh_rank_q}));
    ot_hdc_v41x_kreg #(.W($clog2(XN))) u_ws_xa (.clk(clk), .rst_n(rn_a), .d(x_n[$clog2(XN)-1:0]), .q(xr_a));
    assign fqs_d = (WSM == 5) ? {sid_g[3:0], s_rank, sid_g[20:9]} : fqs_d_q;
    assign sh_rank = (WSM == 6) ? s_rank : sh_rank_q;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin fq_wc_q[0] <= 5'd0; fq_wc_q[1] <= 5'd0; end
        else begin fq_wc_q[0] <= fq_w[0]; fq_wc_q[1] <= fq_w[1]; end
    assign fq_wc[0] = fq_wc_q[0]; assign fq_wc[1] = fq_wc_q[1];
`else
    assign fqs_v = fq_ps; assign sh_v = sh_ps; assign xr_v = xr_ps;
    assign fqs_pc = sid_g[8]; assign fqs_wa = fq_w[sid_g[8]][3:0];
    assign fqs_d = {sid_g[3:0], s_rank, sid_g[20:9]};
    assign sh_held = sid_g[7:6] == st_r; assign sh_own = g_own; assign sh_rank = s_rank;
    assign xr_a = x_n[$clog2(XN)-1:0];
    assign fq_wc[0] = fq_w[0]; assign fq_wc[1] = fq_w[1];
`endif
""")
# flop-form writes
rep("""        if (q_word) qmem[P2 ? 4'(f_idx[6:4]) : {f_hdr[448], f_idx[6:4]}] <= q_d;""",
    """        if (qm_wv) qmem[P2 ? {1'b0, qm_wa[2:0]} : qm_wa] <= qm_wd;""")
rep("""        if (pay_mine && f_type == 4'd5) pmem[pw[PFW-1:0]] <= q_d;""",
    """        if (pm_wv) pmem[pw[PFW-1:0]] <= pm_wd;""")
i0 = s.index("""        // landing writes: PC responses, ROWS
        for (k = 0; k < 2; k = k + 1) if (qrv[k]) begin""")
i1 = s.index("""        if (rw_v) land[rw_slot] <= {112'd0, rw_bits};
""")
i2 = i1 + len("""        if (rw_v) land[rw_slot] <= {112'd0, rw_bits};
""")
old_land = s[i0:i2]
assert old_land.count("land[") == 4 and "hold[k] <= qr_data" in old_land, old_land
s = s[:i0] + """        // landing writes: PC responses, ROWS (face bundles lw / ws / rl; the response's first beat stays in hold)
        for (k = 0; k < 2; k = k + 1) begin
            if (lw_v[k]) land[lw_a[k]] <= lw_d[k];
            if (ws_v[k]) wsc[256 * ws_i[k] +: 256] <= lw_d[k];
            if (qrv[k] && qr_tag[17*k+15 +: 2] == 2'd2 && qr_beat[4*k +: 4] == 4'd0) hold[k] <= qr_data[256*k +: 256];
        end
        if (rl_wv) land[rl_wa] <= {112'd0, rl_wd};
""" + s[i2:]
rep("""        if (RX && sw_step && sw_i < sw_nc && g_own && 32'(x_n) < XN) x_rk[x_n[XW-1:0]] <= s_rank;""",
    """        if (xr_v) x_rk[xr_a] <= sh_rank;""")
rep("""        if (sw_step && sw_i < sw_nc && g_own)
            fq[sid_g[8]][fq_w[sid_g[8]][3:0]] <= {sid_g[3:0], s_rank, sid_g[20:9]};""",
    """        if (fqs_v) fq[fqs_pc][fqs_wa] <= fqs_d;""")
rep("""            if (fq_push && sid_g[8] == 1'(k) && fq_w[k] == fq_r[k] + 5'(nf[k]))
`endif
                fhd[k] <= {sid_g[3:0], s_rank, sid_g[20:9]};""",
    """            if (fqs_v && fqs_pc == 1'(k) && fq_wc[k] == fq_r[k] + 5'(nf[k]))
`endif
                fhd[k] <= fqs_d;""")
rep("""    wire fq_push = sw_step && sw_i < sw_nc && g_own;
`endif""", """`endif""")
rep("""else if (fq_w[p] != fq_r[p]) begin""", """else if (fq_wc[p] != fq_r[p]) begin""")
# response flags: pres / spres move with the write; the no-read response check stays at the port
i0 = s.index("""            // ---- responses
            for (k = 0; k < 2; k = k + 1) if (qrv[k]) begin""")
i1 = s.index("""            // ---- SEL words / scanner""")
s = s[:i0] + """            // ---- responses (pres / spres are set with the landing write)
            for (k = 0; k < 2; k = k + 1) begin
                if (lw_v[k]) pres[lw_a[k]] <= 1'b1;
                if (ws_v[k]) spres[ws_i[k]] <= 1'b1;
                if (qrv[k] && qr_tag[17*k+15 +: 2] == 2'd3) fc[4] <= 1'b1;     // a response to no read
            end
            if (rl_wv) pres[rl_wa] <= 1'b1;
`ifdef OT_SVC_ATT_WSTG
            // PK2 ingress duplicate check: a slot still in a face register counts as landed
            if (rk_v && ((rk_m0 && rk_m1) || rk_rank >= nsel || pres[rw_slot] || (rl_wv && rl_wa == rw_slot) ||
                         (lw_v[0] && lw_a[0] == rw_slot) || (lw_v[1] && lw_a[1] == rw_slot))) fc[29] <= 1'b1;
`else
            if (rk_v && ((rk_m0 && rk_m1) || rk_rank >= nsel || pres[rw_slot])) fc[29] <= 1'b1;   // PK2 ingress
`endif
""" + s[i1:]
rep("""                    sel_held[s_rank] <= sid_g[7:6] == st_r;
""", "")
rep("""                    if (RX) x_own[s_rank] <= g_own;                                   // RO held mask
""", "")
rep("""            // ---- job start (WIN_LOAD)
""", """            if (sh_v) begin
                sel_held[sh_rank] <= sh_held;
                if (RX) x_own[sh_rank] <= sh_own;                                     // RO held mask
            end
            // ---- job start (WIN_LOAD)
""")
rep("""            if (pay_mine && f_type == 4'd5) begin pw <= pw + 1'b1; if (pcnt >= (PFW+1)'(PFIFO)) fc[14] <= 1'b1; end""",
    """            if (pm_wv) begin pw <= pw + 1'b1; if (pcnt >= (PFW+1)'(PFIFO)) fc[14] <= 1'b1; end""")

# ---- (7) pvq
rep("""    always @(posedge clk) if (pv_v) pvq[pvw[PA-1:0]] <= {pv_c, pv_y, pv_f};
""", """    wire pq_wv; wire [PVB-1:0] pq_wd;
`ifdef OT_SVC_ATT_WSTG
    wire [PVB-1:0] pq_wd_q;
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_ws_ov (.clk(clk), .rst_n(rn_a), .d(pv_v), .q(pq_wv));
    ot_hdc_v41x_kreg #(.W(PVB)) u_ws_od (.clk(clk), .rst_n(rn_a), .d({pv_c, pv_y, pv_f}), .q(pq_wd_q));
    assign pq_wd = (WSM == 7) ? {pv_c, pv_y, pv_f} : pq_wd_q;
`else
    assign pq_wv = pv_v; assign pq_wd = {pv_c, pv_y, pv_f};
`endif
    always @(posedge clk) if (pq_wv) pvq[pvw[PA-1:0]] <= pq_wd;
""")
rep("""                if (pv_v) begin pvw <= pvw + 1'b1; if ((PA+1)'(pvw - pvr) >= (PA+1)'(PVQ)) fc[15] <= 1'b1; end""",
    """                if (pq_wv) begin pvw <= pvw + 1'b1; if ((PA+1)'(pvw - pvr) >= (PA+1)'(PVQ)) fc[15] <= 1'b1; end""")

# ---- macro-form writers
rep(""".clk(clk), .ra_n(qmem_addr), .we(q_word),
        .wa(QMEM_WAW'({f_hdr[448], f_idx[6:4]})), .wd(q_d),""", """.clk(clk), .ra_n(qmem_addr), .we(qm_wv),
        .wa(QMEM_WAW'(qm_wa)), .wd(qm_wd),""")
open(p, 'w').write(s)
left = [l for l in s.split('\n') if re.search(r'\bsel_pay\b', l)]
print('remaining sel_pay lines:', left)
