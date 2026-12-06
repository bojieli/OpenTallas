`timescale 1ns/1ps
// KV-COSIM-P 2026-12-03: control-plane PAIR co-simulation of the Qwen ROM 4-user frame of record. One clock, one epoch
// strobe.  RTL: qfd_sys_face_lctx3_wrapped (MU 1, L_CONTEXTS 1, ROPE 1, MU_HEAD 1; its u_cseq as bound),
// qfd_tt_ctlm_dv NU/OPSEG driven by the face's seq_dh / tt_pw, the KV-end ot_qwen_d2d_cal_seq on the record's pair image
// (K half), the KV control DUT qkd_kvs_ctl (_mu) in tb_mu_pair_kv (derived from tb_mu_kv_boot by mk_kv_tb.py), and the
// KV-side program AUTH / HOST context encoders.  Bench: no arithmetic datapath, no D2D flit path, no result records, the
// face's tt_layer_context_v tied 0.
// `MU_PAIR_KBOUND (run mode rec): the KV end is the tile the KV die binds, qkd_d2d_cal_seq_pin_bc4 (all parameters at
// their RTL defaults) with its calendar-profile ROM content `MU_PAIR_KVIAMAP; +T11=<record target11.hex> = the 66 boot
// words of the link calendar, presented on bcfg_* as qkd_static_kv_boot_dispatch LINKCFG does.
// `MU_PAIR_LINK (COSIM-LINK 2026-12-05, needs KBOUND): the die-to-die link (mu_pair_link.sv): both die masters and the
// PHY pair between the two dies' own sequencer tuples; the KV master emits the forwarded epoch strobe, the compute die sees
// it across the package; each master's abort / fault drives its own die (face d2d_epoch_abort / d2d_fault, KV tile halt).
// +INJ_L=<edge> force one L-calendar start (segment 1) into the face; +INJ_CS=<edge> force one D2D sequencer start.
module tb_mu_pair;
    parameter integer NU = 4, OPSEG = 1;
    reg ck = 1'b0; always #0.5 ck = ~ck;
    integer cyc = 0; always @(posedge ck) cyc <= cyc + 1;
    reg rst_n = 1'b0, fwd_epoch = 1'b0;
    integer lg, ncyc, ep_at, inj_l = -1, inj_cs = -1, inj_run = 0; reg [1023:0] lgf;
    wire fe_face, fe_kv, lk_cfault, lk_cabort, lk_kabort, lk_kfault;
`ifndef MU_PAIR_LINK
    assign fe_face = fwd_epoch; assign fe_kv = fwd_epoch; assign lk_cfault = 1'b0; assign lk_cabort = 1'b0; assign lk_kabort = 1'b0;
`endif
    // ---------------- face <-> ctlm ----------------
    reg [75:0] tt_obs = 0, seq_obs = 0; reg [68:0] dsc_obs = 0; reg obs_rdy = 0;
    wire [186:0] dh; wire [74:0] tt_pw; wire [55:0] dc; wire [75:0] pobs, cobs; wire [68:0] dobs; wire csr, cir;
    wire cfg_tx_we, cfg_rx_we, cal_start, cal_seg, cal_start_rx, cal_seg_rx; wire [1:0] cutx, curx;
    wire [5:0] cfg_addr; wire [31:0] cfg_data;
    reg [547:0] rx_payload; reg prog_rx_v, prog_auth_slot, prog_context_slot; reg prog_witness_slot = 1'b0;
    wire prog_tx_ov; wire [547:0] prog_tx_rec;
    wire qs, kvs, vis, cpl, ex_s, fb, face_fault, hev; wire [4:0] qb; wire [1:0] kvi; wire rv;
    qfd_sys_face_lctx3_wrapped #(.L_CONTEXTS(1), .MU(1), .ROPE(1), .MU_HEAD(1)) u_face (
        .ck(ck), .rst_n(rst_n), .cfg_tx_we(cfg_tx_we), .cfg_rx_we(cfg_rx_we), .cfg_addr(cfg_addr), .cfg_data(cfg_data),
        .cal_start(cal_start), .cal_seg(cal_seg), .cal_start_rx(cal_start_rx), .cal_seg_rx(cal_seg_rx),
        .cal_user_tx(cutx), .cal_user_rx(curx), .fwd_epoch(fe_face), .rx_payload(rx_payload), .prog_rx_v(prog_rx_v),
        .prog_witness_slot(prog_witness_slot), .prog_auth_slot(prog_auth_slot), .prog_context_slot(prog_context_slot),
        .prog_tx_observed_v(prog_tx_ov), .prog_tx_record(prog_tx_rec), .prog_head_context_slot(1'b0),
        .prog_head_context_user(2'd0), .head_descriptor_v(1'b0), .head_descriptor_tag(59'd0),
        .head_descriptor_generation(2'd0), .emb_rx_v(1'b0), .emb_rx_slot(1'b0), .d2d_fault(lk_cfault), .d2d_epoch_abort(lk_cabort),
        .result_v(rv), .seq_dc(dc), .seq_program_obs(seq_obs), .seq_descriptor_obs(dsc_obs), .seq_cfg_image_ready(obs_rdy), .seq_dh(dh),
        .tt_program_obs(tt_obs), .tt_control_stores_ready(obs_rdy), .tt_layer_context_v(1'b0), .tt_command_stage(6'd0),
        .tt_native_tok(18'd0), .tt_native_pos(18'd0), .tt_pw(tt_pw), .host_epoch_valid(hev), .q_slot(qs), .q_slot_beat(qb),
        .kv_word_slot(kvs), .kv_word_index(kvi), .visibility_slot(vis), .complete_slot(cpl), .native_fault(1'b0),
        .emb_expected_slot(ex_s), .emb_fill_begin(fb), .obs_fault(1'b0), .emb_prov_fault(1'b0), .io_cmd_free(1'b1),
        .io_fault(1'b0), .io_shared_fault(1'b0), .fault(face_fault));
    wire [452:0] hr; wire [115:0] cmd; wire emb_start; wire [17:0] emb_token; wire cf; wire lcv; wire [17:0] ntk, nps;
    wire [5:0] cst; wire [379:0] ncmd;
    qfd_tt_ctlm_dv #(.XPF_TRANSPORT_EDGES(1), .NU(NU), .STAGE_ME(1), .OPSEG(OPSEG), .CTX_SRC(OPSEG), .FCTX(OPSEG)) u_ctlm (
        .ck(ck), .rst_n(rst_n), .pw(tt_pw), .dh(dh), .dh_user(2'd0), .ctx_x(129'd0), .kok(1'b0), .kwd(1'b1), .fab(1'b0),
        .program_obs(pobs), .control_stores_ready(csr), .layer_context_v(lcv), .native_tok(ntk), .native_pos(nps),
        .command_stage(cst), .cal_program_obs(cobs), .cal_descriptor_obs(dobs), .cal_image_ready(cir), .dc(dc),
        .native_cmd(ncmd), .native_ret(95'd0), .hr(hr), .cmd(cmd), .ss5(107'd0), .ag5(10'd0), .emb_start(emb_start),
        .emb_token(emb_token), .cf(cf));
    // ---------------- KV-side record encoders (as tb_qfd_sys_face) ----------------
    reg [63:0] prog [0:1031]; reg [63:0] digest;
    reg a_begin = 0, a_auth = 0, a_send = 0; reg [1:0] a_type = 0; wire a_tv, a_ov, a_f; wire [547:0] a_rec;
    qkd_program_auth_tx u_atx (.ck(ck), .rst_n(rst_n), .send_slot(a_send), .send_type(a_type), .begin_v(a_begin),
        .begin_epoch(16'h0b0b), .expected_pw(11'd1024), .expected_dw(4'd8), .auth_v(a_auth), .auth_epoch(16'h0b0b),
        .auth_digest(digest), .tx_v(a_tv), .tx_observed_v(a_ov), .tx_record(a_rec), .fault(a_f));
    reg c_req = 0, c_send = 0; wire c_tv, c_ov, c_f; wire [547:0] c_rec;
    localparam [17:0] TOK0 = 18'h1100, POS0 = 18'd100; localparam [15:0] TEP = 16'h0c0c;
    qkd_host_native_context_tx u_ctx (.ck(ck), .rst_n(rst_n), .send_slot(c_send), .request_v(c_req),
        .request_tag({TEP, 6'd0, TOK0, POS0[12:0], 6'd0}), .request_gen(2'd1), .request_token(TOK0), .request_position(POS0),
        .token_epoch_valid(1'b1), .token_epoch(TEP), .program_ready(1'b1), .installed_fusedcap(1'b1),
        .program_epoch(16'h0b0b), .program_digest(digest), .tx_v(c_tv), .tx_observed_v(c_ov), .tx_record(c_rec), .fault(c_f));
    always @* begin
        prog_rx_v = a_ov | c_ov; prog_auth_slot = a_tv; prog_context_slot = c_tv;
        rx_payload = a_tv ? a_rec : c_tv ? c_rec : 548'd0;
    end
    // ---------------- KV-end D2D sequencer (K half of the record's pair image; AUTO 1) ----------------
    wire k_cs, k_sg, k_fault, k_ready; wire [5:0] k_layer;
`ifdef MU_PAIR_KBOUND
    reg bc_tx = 0, bc_rx = 0; reg [5:0] bc_a = 0; reg [31:0] bc_d = 0;
    wire kc_tx, kc_rx, k_run, k_adm, k_ts; wire [5:0] kc_a; wire [31:0] kc_d;
    qkd_d2d_cal_seq_pin_bc4 #(.VIAMAP(`MU_PAIR_KVIAMAP), .INSTANCE("")) u_kseq (.ck(ck), .rst_n(rst_n), .reload(1'b0),
        .epoch_go(fe_kv), .halt(lk_kabort), .bcfg_tx_we(bc_tx), .bcfg_rx_we(bc_rx), .bcfg_addr(bc_a), .bcfg_data(bc_d),
        .cfg_tx_we(kc_tx), .cfg_rx_we(kc_rx), .cfg_addr(kc_a), .cfg_data(kc_d), .cal_start(k_cs), .cal_seg(k_sg),
        .cal_ready(k_ready), .running(k_run), .layer(k_layer), .adm_done(k_adm), .tok_start(k_ts), .fault(k_fault));
    reg [63:0] t11 [0:65]; reg [1023:0] t11f; integer bi;
    initial begin
        if (!$value$plusargs("T11=%s", t11f)) $fatal(1, "+T11");
        $readmemh(t11f, t11);
        wait (rst_n); repeat (200) @(negedge ck);
        for (bi = 0; bi < 66; bi = bi + 1) begin
            bc_d = t11[bi][31:0];
            if (bi < 64) begin bc_a = 6'(bi >> 1); bc_tx = !bi[0]; bc_rx = bi[0]; end
            else begin bc_a = 6'b100000; bc_tx = (bi == 64); bc_rx = (bi == 65); end
            @(negedge ck); bc_tx = 0; bc_rx = 0;
        end
    end
`else
    mu_pair_kseq u_kseq (.ck(ck), .rst_n(rst_n), .epoch_go(fwd_epoch), .cal_start(k_cs), .cal_seg(k_sg), .layer(k_layer),
        .cal_ready(k_ready), .fault(k_fault));
`endif
`ifdef MU_PAIR_LINK
    mu_pair_link u_link (.ck(ck), .rst_n(rst_n), .boot_go(fwd_epoch),
        .f_cfg_tx_we(cfg_tx_we), .f_cfg_rx_we(cfg_rx_we), .f_cfg_addr(cfg_addr), .f_cfg_data(cfg_data),
        .f_cal_start(cal_start), .f_cal_seg(cal_seg),
        .k_cfg_tx_we(kc_tx), .k_cfg_rx_we(kc_rx), .k_cfg_addr(kc_a), .k_cfg_data(kc_d), .k_cal_start(k_cs), .k_cal_seg(k_sg),
        .k_epoch(fe_kv), .c_epoch(fe_face), .c_abort(lk_cabort), .c_fault(lk_cfault), .k_abort(lk_kabort), .k_fault(lk_kfault));
    reg lcf_l = 0, lkf_l = 0, ltg_l = 0;
    always @(negedge ck) if (rst_n) begin
        if (u_link.m_cs && u_link.m_sg) $fdisplay(lg, "%0d MCS C", cyc);
        if (k_cs && k_sg) $fdisplay(lg, "%0d MCS K", cyc);
        if ((lk_cfault || lk_cabort) && !lcf_l) begin lcf_l = 1;
            $fdisplay(lg, "%0d LF C fault %0d abort %0d endf %0d cause %b", cyc, lk_cfault, lk_cabort, u_link.u_c.u_core.endf,
                      u_link.u_c.u_core.fc); end
        if ((lk_kfault || lk_kabort) && !lkf_l) begin lkf_l = 1;
            $fdisplay(lg, "%0d LF K fault %0d abort %0d endf %0d cause %b", cyc, lk_kfault, lk_kabort, u_link.u_k.u_core.endf,
                      u_link.u_k.u_core.fc); end
        if (u_link.c_bad + u_link.k_bad != 0 && !ltg_l) begin ltg_l = 1;
            $fdisplay(lg, "%0d LTAG %h", cyc, u_link.bad_first); end
    end
    task link_summary;
        $fdisplay(lg, "%0d LSUM %0d %0d %0d %0d %0d %0d %0d %0d %0d %0d %0d %0d %h %h", cyc, u_link.c_sent, u_link.k_sent,
                  u_link.c_got, u_link.k_got, u_link.c_chk, u_link.k_chk, u_link.c_bad, u_link.k_bad, $countones(u_link.c_hist),
                  $countones(u_link.k_hist), u_link.k_st, u_link.epb, u_link.MU_LINK_TXDP_C, u_link.MU_LINK_TXDP_K);
    endtask
`endif
    // ---------------- KV control half ----------------
    reg kv_go = 0; integer kv_base = 0; wire kv_done;
    tb_mu_pair_kv u_kv (.ck(ck), .go_v(kv_go), .frame_base(kv_base), .done(kv_done));
    always @(posedge ck) if (k_cs && k_layer != 6'h3f && !kv_go) begin kv_base <= cyc + 16; kv_go <= 1'b1; end
    // ---------------- stimulus ----------------
    integer i, dwn = 0;
    // program-store consumed-write observers (bench vehicle, as tb_qfd_sys_face: the actual pw / dw pins one edge later)
    always @(posedge ck) begin
        tt_obs <= {tt_pw[74], 1'b1, tt_pw[73:0]}; seq_obs <= {dh[118], 1'b1, dh[117:44]}; dsc_obs <= {dh[186], 1'b1, dh[185:119]};
        if (dh[186]) begin dwn = dwn + 1; if (dwn == 8) obs_rdy <= 1'b1; end
    end
    initial begin
        if (!$value$plusargs("LOG=%s", lgf)) $fatal(1, "+LOG");
        if (!$value$plusargs("NCYC=%d", ncyc)) $fatal(1, "+NCYC");
        if (!$value$plusargs("PROG=%s", lgf)) $fatal(1, "+PROG");
        $readmemh(lgf, prog);
        if (!$value$plusargs("LOG=%s", lgf)) $fatal(1, "+LOG");
        void'($value$plusargs("INJ_L=%d", inj_l)); void'($value$plusargs("INJ_CS=%d", inj_cs));
        void'($value$plusargs("INJ_RUN=%d", inj_run));
        lg = $fopen(lgf, "w");
        digest = 64'h51484f5354505247;
        for (i = 0; i < 1032; i = i + 1)
            digest = {digest[56:0], digest[63:57]} ^ prog[i] ^ (i < 1024 ? 64'(i) : (64'd1 << 10) | 64'(i - 1024));
        repeat (4) @(negedge ck); rst_n = 1;
        wait (u_face.u_ot_pr_core.boot_done); repeat (8) @(negedge ck);
        a_begin = 1; @(negedge ck); a_begin = 0; a_auth = 1; @(negedge ck); a_auth = 0;
        a_type = 1; a_send = 1; @(negedge ck); a_send = 0; repeat (3) @(negedge ck);
        a_type = 2; a_send = 1; @(negedge ck); a_send = 0;
        wait (dwn == 8); repeat (32) @(negedge ck);
        $fdisplay(lg, "%0d PROG ready %0d", cyc, u_face.u_ot_pr_core.rp_program_ready);
        prog_witness_slot = 1; @(negedge ck); prog_witness_slot = 0; repeat (8) @(negedge ck);
        c_req = 1; @(negedge ck); c_req = 0; repeat (2) @(negedge ck);
        c_send = 1; @(negedge ck); c_send = 0; repeat (8) @(negedge ck);
        $fdisplay(lg, "%0d HOST valid %0d", cyc, hev);
        while (cyc < 4000) @(negedge ck);
        $fdisplay(lg, "%0d EPOCH", cyc);
        fwd_epoch = 1; repeat (2) @(negedge ck); fwd_epoch = 0;
    end
    // ---------------- injections (control C4): held from just after posedge (cyc == N) to just after the next one ----
    initial begin
        if (inj_l >= 0) begin
            wait (cyc == inj_l); #0.1;
            force u_face.u_ot_pr_core.l_context_seg = 1'b1; force u_face.u_ot_pr_core.l_go = 1'b1;
            $fdisplay(lg, "%0d INJL", cyc);
            @(posedge ck); #0.1; release u_face.u_ot_pr_core.l_go; release u_face.u_ot_pr_core.l_context_seg;
        end
    end
    initial begin
        if (inj_cs >= 0) begin
            wait (cyc == inj_cs); #0.1;
            force u_face.u_ot_pr_core.u_cseq.s_cs = 1'b1; force u_face.u_ot_pr_core.cs_layer = 6'(inj_run);
            $fdisplay(lg, "%0d INJCS %0d", cyc, inj_run);
            @(posedge ck); #0.1; release u_face.u_ot_pr_core.u_cseq.s_cs; release u_face.u_ot_pr_core.cs_layer;
        end
    end
    // ---------------- log (label = cyc seen at the negedge) ----------------
    wire [13:0] fbits = {u_face.u_ot_pr_core.boot_fault, u_face.u_ot_pr_core.prog_fault, u_face.u_ot_pr_core.cal_fault,
        u_face.u_ot_pr_core.emb_fault, u_face.u_ot_pr_core.prov_fault_q, u_face.u_ot_pr_core.rp_fault,
        u_face.u_ot_pr_core.head_tx_fault, u_face.u_ot_pr_core.head_mux_fault, u_face.u_ot_pr_core.armed_fault,
        u_face.u_ot_pr_core.go_fault, u_face.u_ot_pr_core.mu_hc_fault, u_face.u_ot_pr_core.obs_fault_q,
        u_face.u_ot_pr_core.cs_fault, face_fault};
    reg [13:0] fb_l = 0; reg opf_l = 0, flt_l = 0, kf_l = 0; reg [3:0] lfc_l = 0; reg [1:0] su_l = 0, eu_l = 0;
    always @(negedge ck) if (rst_n) begin
        if (qs) $fdisplay(lg, "%0d Q %0d", cyc, qb);
        if (kvs) $fdisplay(lg, "%0d KVW %0d", cyc, kvi);
        if (vis) $fdisplay(lg, "%0d VIS", cyc);
        if (cpl) $fdisplay(lg, "%0d CPL", cyc);
        if (fb) $fdisplay(lg, "%0d FILL", cyc);
        if (dh[42]) $fdisplay(lg, "%0d H %0d", cyc, dh[41:36]);
        if (u_face.u_ot_pr_core.t_go) $fdisplay(lg, "%0d TGO", cyc);
        if (u_face.u_ot_pr_core.l_go) $fdisplay(lg, "%0d LGO %0d", cyc, u_face.u_ot_pr_core.l_context_seg);
        if (u_face.u_ot_pr_core.cs_start) $fdisplay(lg, "%0d SCS %0d", cyc, u_face.u_ot_pr_core.cs_layer);
        if (cal_start) $fdisplay(lg, "%0d CS %0d %0d %0d", cyc, cal_seg, cutx, curx);
        if (fbits !== fb_l) $fdisplay(lg, "%0d FF %b", cyc, fbits);
        if (u_ctlm.st_h && u_ctlm.st_base != 12'd0) $fdisplay(lg, "%0d SEG %0d %0d", cyc, su_l, u_ctlm.st_base);
        if (u_ctlm.st_h && u_ctlm.st_base == 12'd0) $fdisplay(lg, "%0d MES", cyc);
        if (emb_start) $fdisplay(lg, "%0d EMB %0d", cyc, eu_l);
        if (u_ctlm.u_start) $fdisplay(lg, "%0d STA %0d %0d", cyc, u_ctlm.u_user, u_ctlm.u_stage);
        if (u_ctlm.u_cal.fault && !flt_l) $fdisplay(lg, "%0d CALF %b", cyc, u_ctlm.u_cal.fault_code);
        if ((u_ctlm.op_fault && !opf_l) || u_ctlm.l_fcode != lfc_l) $fdisplay(lg, "%0d OPF %0d %b", cyc, u_ctlm.op_fault, u_ctlm.l_fcode);
        if (k_cs) $fdisplay(lg, "%0d KCS %0d %0d", cyc, k_sg, k_layer);
        if (k_fault && !kf_l) $fdisplay(lg, "%0d KSEQF", cyc);
        if (u_kv.m_mu != 10'd0) $fdisplay(lg, "%0d KVE %0d %0d %0d", cyc, u_kv.dut.w_lprg__epoch[1:0], u_kv.dut.w_lprg__stage, u_kv.m_mu);
        if (u_kv.st) $fdisplay(lg, "%0d KST %0d %0d", cyc, u_kv.cht[44:43], u_kv.cht[50:45]);
        fb_l = fbits; flt_l = u_ctlm.u_cal.fault; opf_l = u_ctlm.op_fault; lfc_l = u_ctlm.l_fcode; kf_l = k_fault;
        if (u_ctlm.c_emb) eu_l = u_ctlm.c_user;
        if (u_ctlm.c_seg) su_l = u_ctlm.c_user;
        if (cyc >= ncyc) begin
`ifdef MU_PAIR_LINK
            link_summary;
`endif
            $fdisplay(lg, "%0d END kvdone %0d kvbase %0d", cyc, kv_done, kv_base); $fclose(lg); $finish; end
    end
endmodule

`ifndef MU_PAIR_KBOUND
module mu_pair_kseq (input wire ck, input wire rst_n, input wire epoch_go, output wire cal_start, output wire cal_seg,
                     output wire [5:0] layer, output wire cal_ready, output wire fault);
    `include "mu_pair_kimg.svh"
    wire a, b, run, ad, ts; wire [5:0] ca; wire [31:0] cd;
    ot_qwen_d2d_cal_seq #(.TX_IMG(D2D_CAL_K_TX_IMG), .RX_IMG(D2D_CAL_K_RX_IMG), .TX_SEG1(D2D_CAL_K_TX_SEG1),
        .RX_SEG1(D2D_CAL_K_RX_SEG1), .START(D2D_CAL_START), .ADM(1), .TX_SEG2(D2D_CAL_K_TX_SEG2), .RX_SEG2(D2D_CAL_K_RX_SEG2),
        .ADM_OFS(D2D_ADM_OFS), .ADM_LEN(D2D_ADM_LEN), .AUTO(1), .FIRST_OFS(D2D_FIRST_TOKEN), .PERIOD(D2D_TOKEN_PERIOD),
        .EP_SKEW(0)) u_seq (.ck(ck), .rst_n(rst_n), .reload(1'b0), .tok_go(1'b0), .epoch_go(epoch_go), .halt(1'b0),
        .cfg_tx_we(a), .cfg_rx_we(b), .cfg_addr(ca), .cfg_data(cd), .cal_start(cal_start), .cal_seg(cal_seg),
        .cal_ready(cal_ready), .running(run), .layer(layer), .adm_done(ad), .tok_start(ts), .fault(fault));
endmodule
`endif
