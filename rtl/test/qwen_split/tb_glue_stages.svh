// S81-RTL-MAIN 2026-12-25: lockstep of the QC system face WITH its pin registers, arm D (module names __old) against the staged form (OT_QC_GS_*).
// Included in a copy of tb_qfd_sys_face.sv by run_glue_stages.sh: the pair gets the real traffic of that bench (boot, BEGIN/AUTH, replay,
// witness, HOST context, token loop, embedding row, RESULT), plus head descriptors / head context slots, idle link words that name the
// installed image, error injection (+INJ=) and a reset in the middle of the token (+RST=).
// Checks: every data output equal in every cycle; fault class outputs (fault, tt_fab, admit_ready, result_cause[0]) equal except for at most
// FLAG cycles after a fault; every pre-decoded register equals its function of the registered word in every cycle.
localparam integer FLAG = 2;
integer INJ = 0, RST = 0, LATE = 0; reg p_rst_n = 0;
initial begin void'($value$plusargs("INJ=%d", INJ)); void'($value$plusargs("RST=%d", RST)); void'($value$plusargs("LATE=%d", LATE)); end
reg p_fe = 0; reg [31:0] fe_d = 0; always @(negedge ck) begin #0.05; fe_d = {fe_d[30:0], fwd_epoch}; p_fe = fe_d[`PAIR_SK]; end
// ---- stimulus of the pair: the bench's signals, sampled at the falling edge like its own drivers
reg [547:0] p_rx; reg p_rxv, p_auth, p_ctx, p_wit, p_emv, p_ems, p_hv, p_hs, p_hf, p_ab, p_obs, p_prov; reg [58:0] p_ht; reg [1:0] p_hg, p_hu;
reg [3:0] held = 0; integer pn = 0, u_i, n_desc = 0, n_send = 0, n_ctx = 0, n_auth = 0, n_emb = 0, n_img = 0, idle_k = 0; reg [31:0] rnd = 32'h1225;
integer wit_c = -1, cseq = 0, inj_done = 0, since_rst = 0;
always @(negedge ck) begin
    #0.05;
    rnd = {rnd[30:0], rnd[31] ^ rnd[21] ^ rnd[1] ^ rnd[0]};
    p_rst_n = rst_n && !(RST != 0 && t0 >= 0 && cyc >= t0 + RST && cyc < t0 + RST + 12);
    since_rst = p_rst_n ? since_rst + 1 : 0;
    p_rx = rx_payload; p_rxv = prog_rx_v; p_auth = prog_auth_slot; p_ctx = prog_context_slot; p_wit = prog_witness_slot;
    p_emv = emb_rx_v; p_ems = emb_rx_v; p_ab = 0; p_obs = 0; p_prov = prov_fault;
    if (p_auth || p_ctx) cseq = cseq + 1;
    // an idle link keeps showing a context record that names the installed image (so rx_img is exercised across the commit edge)
    if (!p_rxv && !p_emv) begin
        p_rx = c_rec; p_rx[141:62] = {digest, 16'h0b0b}; if (rnd[3:0] == 0) p_rx[62 + rnd[10:4] % 80] ^= 1'b1; if (rnd[12:11] == 0) p_rx = {18{rnd}};
    end
    // head contexts: descriptors of random users, one send per held user
    p_hv = 0; p_hs = 0; p_ht = {rnd[25:10], 6'd0, 18'(rnd[16:0]), rnd[30:18], 6'd0}; p_hg = rnd[5:4]; p_hu = rnd[9:8];
    if (p_wit) wit_c = cyc;
    if (since_rst < 60) held = 0;
    else if (u_new.u_ot_pr_core.rp_program_ready) begin
        if (rnd[7] && !held[p_ht[44:43]]) begin p_hv = 1; held[p_ht[44:43]] = 1; n_desc = n_desc + 1; end
        else if (rnd[6] && held[p_hu] && wit_c >= 0 && cyc > wit_c + 8) begin p_hs = 1; held[p_hu] = 0; n_send = n_send + 1; end
    end
    // injections: 1..8 one record field wrong / slot without word, 9 emb header, 10 emb token, 11 emb slot empty, 12 abort, 13 head, 14 obs, 15 provider,
    // 16 fault LATE cycles before the second token start
    case (INJ)
        1: if (p_auth && cseq == 1) p_rx[20] ^= 1;             2: if (p_auth && cseq == 2) p_rx[300] ^= 1;
        3: if (p_auth && cseq == 2) p_rxv = 0;                 4: if (p_auth && cseq == 2) p_rx[541] ^= 1;
        5: if (p_ctx) p_rx[100] ^= 1;                          6: if (p_ctx) p_rx[400] ^= 1;
        7: if (p_ctx) p_rx[533 - 1] ^= 1;                      8: if (p_ctx) p_rx[36:19] = 18'd151936;
        9: if (p_emv && n_emb == 0) p_rx[200] ^= 1;            10: if (p_emv && n_emb == 20) p_rx[540] ^= 1;
        11: if (p_emv && n_emb == 30) p_emv = 0;               12: p_ab = (t0 >= 0 && cyc == t0 + 500);
        13: if (p_hv && n_desc == 9) p_ht[2] = 1;              14: p_obs = (t0 >= 0 && cyc == t0 + 700);
        15: p_prov = (t0 >= 0 && cyc == t0 + 700);             16: p_obs = (t0 >= 0 && cyc == t0 + TOKEN_PERIOD - LATE);
        17: if (p_emv && n_emb == 40) p_rx[515] ^= 1;          default: ;
    endcase
    if (p_ems) n_emb = n_emb + 1;
    if (p_ctx) n_ctx = n_ctx + 1; if (p_auth) n_auth = n_auth + 1;
end
`define PAIR_IN .ck(ck), .rst_n(p_rst_n), .fwd_epoch(p_fe), .rx_payload(p_rx), .prog_rx_v(p_rxv), .prog_witness_slot(p_wit), .prog_auth_slot(p_auth), \
  .prog_context_slot(p_ctx), .prog_head_context_slot(p_hs), .prog_head_context_user(p_hu), .head_descriptor_v(p_hv), .head_descriptor_tag(p_ht), .head_descriptor_generation(p_hg), \
  .emb_rx_v(p_emv), .emb_rx_slot(p_ems), .d2d_fault(1'b0), .d2d_epoch_abort(p_ab), .seq_program_obs(seq_obs), .seq_descriptor_obs(dsc_obs), \
  .seq_cfg_image_ready(seq_rdy), .tt_program_obs(tt_obs), .tt_control_stores_ready(tt_rdy), .tt_layer_context_v(hc_v), .tt_command_stage(hc_st), .tt_native_tok(hc_tok), \
  .tt_native_pos(hc_pos), .native_fault(1'b0), .obs_fault(p_obs), .emb_prov_fault(p_prov), .io_cmd_free(1'b1), .io_fault(1'b0), .io_shared_fault(1'b0)
`define PAIR_OUT(s) .cfg_tx_we(s.a0), .cfg_rx_we(s.a1), .cfg_addr(s.a2), .cfg_data(s.a3), .cal_start(s.a4), .cal_seg(s.a5), .cal_start_rx(s.a6), .cal_seg_rx(s.a7), .cal_user_tx(s.a8), \
  .cal_user_rx(s.a9), .prog_tx_observed_v(s.b0), .prog_tx_record(s.b1), .status_epoch16(s.b2), .vm_drained(s.b3), .collective_drained(s.b4), .collective_busy(s.b5), .crom_fault(s.b6), \
  .execution_active(s.b7), .result_v(s.b8), .result_done(s.b9), .result_fault(s.c0), .result_tag(s.c1), .result_gen(s.c2), .result_token(s.c3), .result_value(s.c4), .result_cycles(s.c5), \
  .seq_dh(s.c6), .tt_pw(s.c7), .tt_kok(s.c8), .tt_kwd(s.c9), .host_epoch_valid(s.d0), .host_fused_capability(s.d1), .host_epoch(s.d2), .host_tag(s.d3), .host_generation(s.d4), .q_slot(s.d5), \
  .q_slot_beat(s.d6), .kv_word_slot(s.d7), .kv_word_index(s.d8), .visibility_slot(s.d9), .complete_slot(s.e0), .emb_word_v(s.e1), .emb_word_data(s.e2), .emb_word_token(s.e3), \
  .emb_word_index(s.e4), .emb_word_scale(s.e5), .emb_word_epoch(s.e6), .emb_expected_slot(s.e7), .emb_expected_token(s.e8), .emb_expected_word(s.e9), .emb_expected_scale(s.f0), \
  .emb_expected_epoch(s.f1), .emb_fill_begin(s.f2), .emb_fill_token(s.f3), .emb_fill_epoch(s.f4), .emb_core_epoch(s.f5), .f16_auth(s.f6)
typedef struct packed {
  logic a0, a1; logic [5:0] a2; logic [31:0] a3; logic a4, a5, a6, a7; logic [1:0] a8, a9; logic b0; logic [547:0] b1; logic [15:0] b2; logic b3, b4, b5, b6, b7, b8, b9, c0; logic [58:0] c1;
  logic [1:0] c2; logic [17:0] c3; logic [31:0] c4, c5; logic [186:0] c6; logic [74:0] c7; logic c8, c9, d0, d1; logic [15:0] d2; logic [58:0] d3; logic [1:0] d4; logic d5; logic [4:0] d6;
  logic d7; logic [1:0] d8; logic d9, e0, e1; logic [511:0] e2; logic [17:0] e3; logic [5:0] e4; logic e5; logic [15:0] e6; logic e7; logic [17:0] e8; logic [5:0] e9; logic f0; logic [15:0] f1;
  logic f2; logic [17:0] f3; logic [15:0] f4, f5; logic [82:0] f6; } po_t;
// +RES2: the run goes on to the RESULT of the second token.  seq_dc[51] is the sequencer's fault bit: qfd_tt_ctlm_dv_lpf_hp13_parts.sv sets it from
// the registered tt_fab.  FABD = that round trip (glue -> tt_ctlm -> glue, about 25 registers in the bind), taken larger here.  +NOFAB cuts it (red control).
localparam integer FABD = 64;
reg [FABD-1:0] fab_o = 0, fab_w = 0; wire tt_o, tt_w; wire res2 = $test$plusargs("RES2") != 0, nofab = $test$plusargs("NOFAB") != 0;
always @(posedge ck) begin fab_o <= {fab_o[FABD-2:0], tt_o}; fab_w <= {fab_w[FABD-2:0], tt_w}; end
wire [55:0] dc_o = {seq_dc[55:52], seq_dc[51] | (res2 && !nofab && fab_o[FABD-1]), seq_dc[50:0]}, dc_w = {seq_dc[55:52], seq_dc[51] | (res2 && !nofab && fab_w[FABD-1]), seq_dc[50:0]};
reg res2_done = 0; integer go2_c = -1;
po_t po, pw; wire [6:0] fo, fw;      // {fault, fab, !admit_ready, result_cause}
wire ado, adw; assign fo[4] = !ado; assign fw[4] = !adw;
`define PAIR_PAR .MU(1), .MU_HEAD(1), .ROPE(1), .GO_OFS(GO_OFS), .ROM_VIAMAP({IMG, "_pair/sys_face_cfg.viamap.hex"})
qfd_sys_face_lctx3_wrapped__old #(`PAIR_PAR) u_old (`PAIR_IN, .seq_dc(dc_o), `PAIR_OUT(po), .fault(fo[6]), .tt_fab(fo[5]), .admit_ready(ado), .result_cause(fo[3:0]));
qfd_sys_face_lctx3_wrapped #(`PAIR_PAR) u_new (`PAIR_IN, .seq_dc(dc_w), `PAIR_OUT(pw), .fault(fw[6]), .tt_fab(fw[5]), .admit_ready(adw), .result_cause(fw[3:0]));
// the mu observers' sticky fault (OT_QC_GS_MUF): two cycles later, nothing else
wire [128:0] cxo, cxw; wire [61:0] oco, ocw; wire mfo, mfw; reg [1:0] mfd = 0; wire [1:0] dqo, dqw; wire [46:0] oro, orw; wire dfo, dfw; reg [1:0] dfd = 0;
qfd_mu_ctx_rx_die_obs1__old u_cxo (.ck(ck), .rst_n(p_rst_n), .prog_context_slot(p_ctx), .prog_rx_v(p_rxv), .rx_payload(p_rx), .ctx_x(cxo), .obs_ctx(oco), .mu_fault(mfo));
qfd_mu_ctx_rx_die_obs1 u_cxw (.ck(ck), .rst_n(p_rst_n), .prog_context_slot(p_ctx), .prog_rx_v(p_rxv), .rx_payload(p_rx), .ctx_x(cxw), .obs_ctx(ocw), .mu_fault(mfw));
qfd_sys_face_mu_dhobs_obs1__old u_dho (.ck(ck), .rst_n(p_rst_n), .seq_dh(dh), .dh_user(dqo), .obs_res(oro), .mu_fault(dfo));
qfd_sys_face_mu_dhobs_obs1 u_dhw (.ck(ck), .rst_n(p_rst_n), .seq_dh(dh), .dh_user(dqw), .obs_res(orw), .mu_fault(dfw));
integer pair_err = 0, pair_n = 0, flt_c = -1, old_c = -1, n_go = 0, n_words = 0, k_i; reg blind = 0;
task perr(input [8*40-1:0] m); begin pair_err = pair_err + 1; if (pair_err <= 8) $display("PAIR_ERR @%0d (T+%0d) %0s", cyc, cyc - t0, m); end endtask
`define NC u_new.u_ot_pr_core
assign tt_o = fo[5]; assign tt_w = fw[5];
`define OC u_old.u_ot_pr_core
always @(posedge ck) begin
    if (!p_rst_n) begin mfd <= 0; dfd <= 0; end else begin mfd <= {mfd[0], mfo}; dfd <= {dfd[0], dfo}; end
    if (p_rst_n && since_rst > 20) begin
        pair_n = pair_n + 1;
        if (po !== pw && !blind) begin perr("data output"); for (k_i = 0; k_i < $bits(po_t); k_i = k_i + 1) if (po[k_i] !== pw[k_i] && pair_err <= 2) $display("   bit %0d old %b new %b", k_i, po[k_i], pw[k_i]); end
        if (cxo !== cxw || oco !== ocw || dqo !== dqw || oro !== orw) perr("mu observer data");
`ifdef OT_QC_GS_MUF
        if (mfw !== mfd[1] || dfw !== dfd[1]) perr("mu fault not 2 cycles later");
`else
        if (mfw !== mfo || dfw !== dfo) perr("mu fault");
`endif
        if (fo[6] && old_c < 0) begin old_c = cyc; $display("PAIR_FAULT_OLD @%0d boot %b prog %b cal %b emb %b prov %b rec %b head %b mux %b armed %b go %b ctx %b obs %b seq %b", cyc, `OC.boot_fault, `OC.prog_fault, `OC.cal_fault, `OC.emb_fault, `OC.prov_fault_q, `OC.rp_fault, `OC.head_tx_fault, `OC.head_mux_fault, `OC.armed_fault, `OC.go_fault, `OC.mu_hc_fault, `OC.obs_fault_q, `OC.cs_fault); end if (fw[6] && flt_c < 0) flt_c = cyc;
        if (fo !== fw && (fo[3:1] !== fw[3:1] || !(fo[6] || fo[5] || fo[4]) || (fw[6] && !fo[6]) || (old_c >= 0 && cyc > old_c + FLAG + 1 && fo[6:4] !== fw[6:4]) || (old_c < 0 && fo[6:4] !== fw[6:4]))) perr("fault class output");
        if (`NC.t_go && n_go == 1) go2_c = cyc;
        if (res2 && go2_c >= 0 && pw.b8 && cyc > go2_c + 4 && !res2_done) begin
            res2_done = 1; $display("PAIR_RESULT2 @start+%0d done %b fault %b cause %b token %0d; face fault seen %0d cycles after the start", cyc - go2_c, pw.b9, pw.c0, fw[3:0], pw.c3, flt_c - go2_c);
            if (!pw.c0 || !fw[0]) perr("token result without the fault");
        end
        if (`NC.t_go) n_go = n_go + 1; if (pw.e1) n_words = n_words + 1;
        // INJ 16: a token start inside the documented window (fault visible at the old start, one register too late at the new one)
        if (INJ == 16 && `NC.t_go !== u_old.u_ot_pr_core.t_go) begin blind = 1; $display("PAIR_START_DIFF fault %0d cycles before the start", LATE); if (LATE != 1) perr("token start differs outside the one-cycle window"); end
`ifdef OT_QC_GS_REC
        for (k_i = 0; k_i < 3; k_i = k_i + 1) begin
            if ({`NC.gs_pre[4], `NC.gs_pre[1 + k_i], `NC.gs_pre[0]} !== pre_ref[2:0]) perr("gs_pre");
            if (`NC.gs_img !== (`NC.rx_payload[141:62] == {`NC.rp_program_digest, `NC.rp_program_epoch})) perr("gs_img");
            if (`NC.gs_rxv[k_i] !== `NC.prog_rx_v) perr("gs_rxv"); end
        if (`NC.gs_img) n_img = n_img + 1;
        if (`NC.fsm_begin_v !== `NC.begin_v || `NC.fsm_auth_v !== `NC.rp_auth_v) perr("fsm copy");
`endif
`ifdef OT_QC_GS_HEAD
        for (k_i = 0; k_i < 12; k_i = k_i + 1) if (`NC.gs_desc_we[k_i] !== (`NC.head_descriptor_v && `NC.head_descriptor_tag[44:43] == k_i / 3)) perr("gs_desc_we");
`endif
`ifdef OT_QC_GS_EMB
        if (`NC.gs_emb !== pre_ref[4:3]) perr("gs_emb");
        for (k_i = 0; k_i < 10; k_i = k_i + 1) if (`NC.e_hdr_r[k_i] !== `NC.is_hdr) perr("e_hdr_r");
`endif
`ifdef OT_QC_GS_GO
        if (`NC.e_go_q !== (`NC.ewait && `NC.ecnt == 1)) perr("e_go_q");
        if (`NC.t_end_r !== {2{`NC.ev_end}}) perr("t_end_r");
`endif
    end
end
wire [4:0] pre_ref; qfd_sf_rx_pre__old u_pre_ref (.rx(`NC.rx_payload), .pre(pre_ref));
final begin
    $display("PAIR n=%0d errors=%0d desc=%0d send=%0d auth=%0d ctx=%0d emb=%0d starts=%0d words=%0d img=%0d head_tx=%0d fault old=%b new=%b seen old %0d new %0d (lag %0d) mu %b%b", pair_n, pair_err, n_desc, n_send, n_auth, n_ctx,
             n_emb, n_go, n_words, n_img, n_send, fo[6], fw[6], old_c, flt_c, flt_c - old_c, mfo, mfw);
    if (pair_err == 0 && pair_n > 1000 && (!res2 || res2_done)) $display("PAIR_PASS"); else $display("PAIR_FAIL");
end
