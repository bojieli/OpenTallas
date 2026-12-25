`timescale 1ns/1ps
// TWO-CLOCK version of tb_qwen_d2d_elastic.sv: the ROM (compute, C) end runs on ckc = the KV clock ckk behind a drifting phase, the
// strobe and the link reset cross through ot_pair_ctl_cdc.sv, the data crosses in a phase FIFO inside the PHY pair, and EACH DIE
// STARTS ITS CALENDAR FROM ITS OWN epoch_begin, so a strobe that comes one cycle off moves one calendar against the other as on silicon.
//   PH0, DRIFT  phase of ckc at the start / drift over the run, in periods      JIT  +-ps random jitter of the strobe on the package
//   PKG         package edges of the strobe beyond the compiled 3               KN   KV link stations beyond the compiled KN0
// The two dies are compiled SKEW = tx stages 5 + package 3 + rx stages 5 edges apart.
module tb_qwen_d2d_elastic_2ck;
    parameter integer MUT = 0, TXL = 6, PHY = 5, P = 160, NLAY = 6, BAD_LAYER = 4;
    parameter integer PHYM = 5, KN0 = 0, KN = 0, PKG = 0, EMUT = 0, JIT = 40, SEED = 1;
    parameter real PH0 = 0.0, DRIFT = 0.0;
    localparam real T = 0.8334; localparam integer SKEW = 13, OFS = 60, PITCH = P + 60;
    localparam integer KST = KN0 + KN, EPB = 3 + PKG;
`ifdef OT_PAIR_ELASTIC
    localparam integer LANDV = `OT_PAIR_ELASTIC_DEPTH;   // landing-store entries (define of ot_qwen_slot_land.sv)
`else
    localparam integer LANDV = 0;                        // fixed-date receive
`endif
    parameter CALDIR = "cal";
    localparam integer FW = 548, PW = 583;
    reg ckk = 0, ckc = 0; always #0.4167 ckk = ~ckk; real ph = PH0; always @(ckk) ckc <= #(ph * T) ckk;
    integer sd = SEED; always @(posedge ckk) ph = PH0 + DRIFT * $realtime / 2200.0;
    reg por_n = 0, rst_n = 0;
    integer cyc = 0, cyc_c = 0; always @(posedge ckk) cyc <= cyc + 1; always @(posedge ckc) cyc_c <= cyc_c + 1;

    // ---------------- calendars (compiler images) ----------------
    reg [31:0] img_ct [0:31], img_cr [0:31], img_kt [0:31], img_kr [0:31];
    reg cfg_c_tx = 0, cfg_c_rx = 0, cfg_k_tx = 0, cfg_k_rx = 0; reg [4:0] cfg_a = 0; reg [31:0] cfg_dc = 0, cfg_dk = 0;

    // ---------------- PHY pair (behavioural) ----------------
    wire c_ptx_v, k_ptx_v, c_prx_v, k_prx_v, c_up, k_up; wire [PW-1:0] c_ptx, k_ptx, c_prx, k_prx;
    wire c_lv, k_lv; wire [PW-1:0] c_lf, k_lf;
    reg corrupt = 0;
    integer bad_armed = 0;   // set by the sequence for the exceptional layer only
    wire c_phy_rst_n, k_phy_rst_n;
    wire kx_v, cx_v; wire [PW-1:0] kx_f, cx_f;
    initial if (PHYM != 5) $error("PHY pair of this bench is 5 edges");
    ot_qkvd_ucie_x64_phy_model #(.LAT(2), .FW(PW)) u_cphy (.clk(ckc), .rst_n(c_phy_rst_n), .tx_up(c_up),
        .tx_v(c_ptx_v), .tx_flit(c_ptx), .rx_v(c_prx_v), .rx_flit(c_prx), .link_v(c_lv), .link_flit(c_lf),
        .far_v(kx_v), .far_flit(kx_f));
    tb_phase_fifo #(PW+1) u_xkc (.wck(ckk), .rck(ckc), .rst_n(c_phy_rst_n), .d({k_lv, k_lf}), .q({kx_v, kx_f}));
    // line mutants (C -> K): the frame is rebuilt with a VALID CRC for the header mutants
    reg m_stale = 0, m_slot = 0, m_drop = 0, m_dup = 0; reg [PW-1:0] dup_f = 0;
    wire [7:0] m_ep = c_lf[FW+17 -: 8] - 8'd1, m_sl = c_lf[FW+7:FW] + 8'd1;
    wire [FW+18:0] m_body = m_stale ? {c_lf[FW+18], m_ep, c_lf[FW+9:0]} :
                            m_slot  ? {c_lf[FW+18:FW+8], m_sl, c_lf[FW-1:0]} : c_lf[FW+18:0];
    wire [15:0] m_crc; ot_qwen_crc_parallel #(.DW(FW+19), .CW(16)) u_mcrc (.d(m_body), .q(m_crc));
    wire [PW-1:0] line_f = m_dup ? dup_f : (m_stale | m_slot) ? {m_crc, m_body} :
                           c_lf ^ (corrupt ? {{(PW-77){1'b0}}, 1'b1, 76'd0} : {PW{1'b0}});
    wire line_v = m_dup ? 1'b1 : c_lv & ~m_drop;
    // KV-side register stations as built (KST per direction) between the KV master and its PHY macro
    wire kph_tx_v, kph_rx_v; wire [PW-1:0] kph_tx, kph_rx;
    generate if (KST == 0) begin : g_kst0
        assign kph_tx_v = k_ptx_v; assign kph_tx = k_ptx; assign k_prx_v = kph_rx_v; assign k_prx = kph_rx;
    end else begin : g_kst
        reg [KST-1:0] tv = 0, rv = 0; reg [PW-1:0] tf [0:KST-1]; reg [PW-1:0] rf [0:KST-1]; integer q;
        always @(posedge ckk) begin
            tv <= {tv, k_ptx_v}; rv <= {rv, kph_rx_v}; tf[0] <= k_ptx; rf[0] <= kph_rx;
            for (q = 1; q < KST; q = q + 1) begin tf[q] <= tf[q-1]; rf[q] <= rf[q-1]; end
        end
        assign kph_tx_v = tv[KST-1]; assign kph_tx = tf[KST-1]; assign k_prx_v = rv[KST-1]; assign k_prx = rf[KST-1];
    end endgenerate
    tb_phase_fifo #(PW+1) u_xck (.wck(ckc), .rck(ckk), .rst_n(k_phy_rst_n), .d({line_v, line_f}), .q({cx_v, cx_f}));
    ot_qkvd_ucie_x64_phy_model #(.LAT(2), .FW(PW)) u_kphy (.clk(ckk), .rst_n(k_phy_rst_n), .tx_up(k_up),
        .tx_v(kph_tx_v), .tx_flit(kph_tx), .rx_v(kph_rx_v), .rx_flit(kph_rx), .link_v(k_lv), .link_flit(k_lf),
        .far_v(cx_v), .far_flit(cx_f));

    // ---------------- recovery + epoch (KV = master, compute = follower) ----------------
    reg host_reset_req = 0, host_clear = 0, host_boot = 0;
    wire k_eb, c_eb; wire [7:0] k_ep, c_ep; wire k_abort, c_abort, k_endf, c_endf; wire [7:0] k_fc, c_fc;
    wire fwd_ep, fwd_lrst_n, k_lu, c_lu, k_dr, k_seen, k_rt, k_rec, c_rec; wire [7:0] k_tf, c_tf;
    wire [31:0] k_rcyc, c_rcyc;
    // KV pad side, package wire of 3 + PKG edges with jitter, ROM pad side (ot_pair_ctl_cdc.sv)
    wire ep_pad, ep_c, lr_c; reg [4:0] lr_k = 5'h1f; reg ep_w = 0, lr_w = 1;
    ot_pair_strobe_tx #(.D(5), .HOLD(4)) u_eptx (.clk(ckk), .d(fwd_ep), .q(ep_pad));
    always @(posedge ckk) lr_k <= {lr_k, fwd_lrst_n};
    always @(ep_pad) ep_w <= #(EPB*T + 0.05 + $dist_uniform(sd, -JIT, JIT) / 1000.0) ep_pad;
    always @(lr_k[4]) lr_w <= #(EPB*T) lr_k[4];
    ot_pair_strobe_rx #(.D(5)) u_eprx (.clk(ckc), .d(ep_w), .q(ep_c));
    ot_pair_rst_rx    #(.D(5)) u_lrrx (.clk(ckc), .d(lr_w), .q(lr_c));
    wire c_lrst_n;
    ot_qwen_d2d_recovery #(.MASTER(1), .BUMP(3)) u_krec (.ck(ckk), .por_n(por_n), .rst_n(rst_n),
        .abort(k_abort | k_endf), .fault_cause(k_fc), .end_fault(k_endf), .p_tx_up(k_up), .p_tx_v(k_ptx_v),
        .p_rx_v(k_prx_v), .reset_req(host_reset_req), .recovery_clear(host_clear), .boot_begin(host_boot),
        .fwd_epoch_i(1'b0), .fwd_epoch_o(fwd_ep), .fwd_link_rst_n(fwd_lrst_n), .phy_rst_n(k_phy_rst_n),
        .epoch_begin(k_eb), .epoch(k_ep), .link_up(k_lu), .links_drained(k_dr), .link_reset_seen(k_seen),
        .retrained(k_rt), .transport_fault(k_tf), .recovering(k_rec), .recovery_cycles(k_rcyc));
    wire c_phy_own;
    ot_qwen_d2d_recovery #(.MASTER(0), .BUMP(3)) u_crec (.ck(ckc), .por_n(por_n), .rst_n(rst_n),
        .abort(c_abort | c_endf), .fault_cause(c_fc), .end_fault(c_endf), .p_tx_up(c_up), .p_tx_v(c_ptx_v),
        .p_rx_v(c_prx_v), .reset_req(1'b0), .recovery_clear(1'b0), .boot_begin(1'b0),
        .fwd_epoch_i(ep_c), .fwd_epoch_o(), .fwd_link_rst_n(), .phy_rst_n(c_phy_own),
        .epoch_begin(c_eb), .epoch(c_ep), .link_up(c_lu), .links_drained(), .link_reset_seen(),
        .retrained(), .transport_fault(c_tf), .recovering(c_rec), .recovery_cycles(c_rcyc));
    assign c_phy_rst_n = c_phy_own & lr_c;

    // ---------------- layer starts (compiled: fixed offset after each epoch_begin) ----------------
    integer lay = -1, lstart_c = 0, lstart_k = 0, ep_cyc = 0;
    // each die starts its calendar on its own anchor: KV PKG edges earlier than compiled against compute
    wire cstart_c = lay >= 0 && cyc_c + 1 == lstart_c, cstart_k = lay >= 0 && cyc + 1 == lstart_k;
    integer eb_k = 0, eb_c = 0, nl = 0; always @(posedge ckk) if (k_eb) eb_k <= cyc; always @(posedge ckc) if (c_eb) eb_c <= cyc_c;
    // ---------------- link ends ----------------
    wire [3:0] c_txs, k_txs; wire [3:0] c_tk, k_tk; wire [4:0] c_tb, k_tb;
    wire [3:0] c_rxe, c_rxs, k_rxe, k_rxs; wire [3:0] c_rk, k_rk; wire [4:0] c_rb, k_rb; wire [FW-1:0] c_rxp, k_rxp;
    wire [3:0] c_tv, k_tv; wire [4*FW-1:0] c_tp, k_tp;
    ot_qwen_d2d_static_end #(.NT(4), .NR(4), .TXD({8'd1, 8'd1, 8'd1, 8'd1}), .MUT(MUT == 1 ? 1 : 0)) u_cend (
        .ck({5{ckc}}), .rst_n(rst_n), .cfg_tx_we(cfg_c_tx), .cfg_rx_we(cfg_c_rx), .cfg_addr({1'b0, cfg_a}), .cfg_data(cfg_dc),
        .epoch_begin(c_eb), .epoch(c_ep), .cal_start(cstart_c), .cal_seg(1'b0),
        .tx_slot(c_txs), .tx_kind(c_tk), .tx_beat(c_tb), .tx_valid(c_tv), .tx_payload(c_tp),
        .rx_event(c_rxe), .rx_slot(c_rxs), .rx_kind(c_rk), .rx_beat(c_rb), .rx_payload(c_rxp),
        .p_tx_up(c_up), .p_tx_v(c_ptx_v), .p_tx_flit(c_ptx), .p_rx_v(c_prx_v), .p_rx_flit(c_prx),
        .epoch_abort(c_abort), .fault_cause(c_fc), .end_fault(c_endf), .cal_running());
    ot_qwen_d2d_static_end #(.NT(4), .NR(4), .TXD({8'd1, 8'd1, 8'd1, 8'd1}), .MUT(MUT == 2 ? 2 : 0)) u_kend (
        .ck({5{ckk}}), .rst_n(rst_n), .cfg_tx_we(cfg_k_tx), .cfg_rx_we(cfg_k_rx), .cfg_addr({1'b0, cfg_a}), .cfg_data(cfg_dk),
        .epoch_begin(k_eb), .epoch(k_ep), .cal_start(cstart_k), .cal_seg(1'b0),
        .tx_slot(k_txs), .tx_kind(k_tk), .tx_beat(k_tb), .tx_valid(k_tv), .tx_payload(k_tp),
        .rx_event(k_rxe), .rx_slot(k_rxs), .rx_kind(k_rk), .rx_beat(k_rb), .rx_payload(k_rxp),
        .p_tx_up(k_up), .p_tx_v(k_ptx_v), .p_tx_flit(k_ptx), .p_rx_v(k_prx_v), .p_rx_flit(k_prx),
        .epoch_abort(k_abort), .fault_cause(k_fc), .end_fault(k_endf), .cal_running());

    // ---------------- producers (stimulus schedule = the compiled send cycles of the bench layer profile) ----------
    function automatic [511:0] word(input integer l, input integer k, input integer b);
        integer i; begin for (i = 0; i < 16; i = i + 1) word[i*32 +: 32] = 32'h9e3779b9 * (l * 997 + k * 131 + b * 17 + i + 1); end
    endfunction
    integer rel_c, rel_k; always @* begin rel_c = cyc_c - lstart_c; rel_k = cyc - lstart_k; end
    wire [15:0] op_epoch = 16'h0400 + lay[15:0];
    wire [5:0]  op_layer = 6'(lay % 36);
    wire shift = (MUT == 3);
    wire [31:0] crel = rel_c - (shift ? 1 : 0);
    wire c_q_ev = lay >= 0 && (crel == 2 || (crel >= 3 && crel < 35));
    wire [3:0] c_q_kind = crel == 2 ? 4'd1 : 4'd2;
    wire [4:0] c_q_beat = crel == 2 ? 5'd0 : 5'(crel - 3);
    wire [511:0] c_q_data = crel == 2 ? {493'd0, 5'd0, 13'(lay * 7 + 5), 1'b1} : word(lay, 2, crel - 3);
    wire k_r_ev = lay >= 0 && (rel_k >= 50 && rel_k < 82 || rel_k == 83);
    wire [3:0] k_r_kind = rel_k == 83 ? 4'd4 : 4'd3;
    wire [4:0] k_r_beat = rel_k == 83 ? 5'd0 : 5'(rel_k - 50);
    wire [511:0] k_r_data = rel_k == 83 ? {507'd0, 5'b01001} : word(lay, 3, rel_k - 50);
    wire ca_rv, ka_rv, ca_f, ka_f; wire [3:0] ca_rk, ka_rk, ca_fc, ka_fc; wire [15:0] ca_re, ka_re; wire [5:0] ca_rl, ka_rl;
    wire [4:0] ca_rb, ka_rb; wire [511:0] ca_rd, ka_rd;
    qkd_native_attention_record #(.KV_SIDE(0)) u_ca (.ck(ckc), .rst_n(rst_n & ~c_eb),
        .tx_event(c_q_ev), .tx_expected(c_txs[0]), .tx_kind(c_q_kind), .tx_expected_kind(c_tk),
        .tx_epoch(op_epoch), .tx_expected_epoch(op_epoch), .tx_layer(op_layer), .tx_expected_layer(op_layer),
        .tx_beat(c_q_beat), .tx_expected_beat(c_tb), .tx_data(c_q_data), .tx_valid(c_tv[0]), .tx_payload(c_tp[0 +: FW]),
        .rx_event(c_rxe[0]), .rx_expected(c_rxs[0]), .rx_payload(c_rxp), .rx_expected_kind(c_rk),
        .rx_expected_epoch(op_epoch), .rx_expected_layer(op_layer), .rx_expected_beat(c_rb),
        .rx_valid(ca_rv), .rx_kind(ca_rk), .rx_epoch(ca_re), .rx_layer(ca_rl), .rx_beat(ca_rb), .rx_data(ca_rd),
        .fault(ca_f), .fault_cause(ca_fc));
    qkd_native_attention_record #(.KV_SIDE(1)) u_ka (.ck(ckk), .rst_n(rst_n & ~k_eb),
        .tx_event(k_r_ev), .tx_expected(k_txs[0]), .tx_kind(k_r_kind), .tx_expected_kind(k_tk),
        .tx_epoch(op_epoch), .tx_expected_epoch(op_epoch), .tx_layer(op_layer), .tx_expected_layer(op_layer),
        .tx_beat(k_r_beat), .tx_expected_beat(k_tb), .tx_data(k_r_data), .tx_valid(k_tv[0]), .tx_payload(k_tp[0 +: FW]),
        .rx_event(k_rxe[0]), .rx_expected(k_rxs[0]), .rx_payload(k_rxp), .rx_expected_kind(k_rk),
        .rx_expected_epoch(op_epoch), .rx_expected_layer(op_layer), .rx_expected_beat(k_rb),
        .rx_valid(ka_rv), .rx_kind(ka_rk), .rx_epoch(ka_re), .rx_layer(ka_rl), .rx_beat(ka_rb), .rx_data(ka_rd),
        .fault(ka_f), .fault_cause(ka_fc));
    // kind-15 status: compute levels/result (stimulus), compute encoder (port 2) -> KV decoder (port 2)
    wire st_res = lay >= 0 && rel_c == 20;
    wire cs_f, ks_f, s_vm, s_co, s_cb, s_cf, s_ea, s_ar, s_fr, s_rv, s_rd, s_rf; wire [3:0] s_rc; wire [58:0] s_rt;
    wire [1:0] s_rg; wire [17:0] s_rtok; wire [31:0] s_rval, s_rcyc;
    assign c_tv[1] = 1'b0; assign c_tp[FW +: FW] = 0; assign c_tv[3] = 1'b0; assign c_tp[3*FW +: FW] = 0;
    assign k_tv[3:1] = 3'b0; assign k_tp[4*FW-1:FW] = 0;
    ot_qwen_d2d_status_tx u_cst (.ck(ckc), .rst_n(rst_n & ~c_eb), .epoch16(op_epoch),
        .vm_drained(lay[0]), .collective_drained(~lay[0]), .collective_busy(lay[1]), .crom_fault(1'b0),
        .execution_active(1'b1), .admit_ready(lay[0] ^ lay[1]),
        .result_v(st_res), .result_done(1'b1), .result_fault(1'b0), .result_cause(4'd0), .result_tag(59'(lay * 4093 + 11)),
        .result_gen(2'(lay)), .result_token(18'(lay * 1001)), .result_value(32'(lay * 77)), .result_cycles(32'(lay * 1052)),
        .tx_slot(c_txs[2]), .tx_kind(c_tk), .tx_valid(c_tv[2]), .tx_payload(c_tp[2*FW +: FW]), .fault(cs_f));
    ot_qwen_d2d_status_rx u_kst (.ck(ckk), .rst_n(rst_n), .epoch16(op_epoch), .rx_event(k_rxe[2]), .rx_slot(k_rxs[2]),
        .rx_payload(k_rxp), .vm_drained(s_vm), .collective_drained(s_co), .collective_busy(s_cb), .crom_fault(s_cf),
        .execution_active(s_ea), .admit_ready(s_ar), .status_fresh(s_fr), .result_v(s_rv), .result_done(s_rd),
        .result_fault(s_rf), .result_cause(s_rc), .result_tag(s_rt), .result_gen(s_rg), .result_token(s_rtok),
        .result_value(s_rval), .result_cycles(s_rcyc), .epoch_begin(k_eb), .fault(ks_f));
    // HOST link services (KV die)
    wire [1:0] h_lu; wire [7:0] h_tf; wire h_ld, h_ls, h_rt; wire [3:0] h_ad;
    wire h_kvd, h_vmd, h_cod, h_hd, h_cb, h_kf, h_ar, h_cf, h_ea, h_wv, h_rxv; wire [1:0] h_sk; wire [547:0] h_rx;
    qkd_host_link_services #(.NL(2)) u_hls (.ck(ckk), .rst_n(rst_n),
        .d2d_link_up(k_lu), .serdes_up(1'b1), .d2d_transport_fault(k_tf), .d2d_links_drained(k_dr),
        .d2d_link_reset_seen(k_seen), .d2d_retrained(k_rt),
        .rec_tx_slot(k_txs[1]), .rec_tx_kind(k_tk), .rec_tx_beat(k_tb), .rec_rx_event(k_rxe[1]), .rec_rx_slot(k_rxs[1]),
        .rx_payload(k_rxp), .c_vm_drained(s_vm), .c_collective_drained(s_co), .c_collective_busy(s_cb),
        .c_crom_fault(s_cf), .c_execution_active(s_ea), .c_admit_ready(s_ar), .c_status_fresh(MUT == 5 ? 1'b1 : s_fr),
        .kv_drained_local(1'b1), .kv_flush_local(1'b0), .host_drained_local(1'b1), .kv_active_local(1'b0),
        .link_up(h_lu), .transport_fault(h_tf), .native_links_drained(h_ld), .native_link_reset_seen(h_ls),
        .native_retrained(h_rt), .abort_drained(h_ad), .native_kv_drained(h_kvd), .native_vm_drained(h_vmd),
        .native_collective_drained(h_cod), .native_host_drained(h_hd), .native_collective_busy(h_cb),
        .native_kv_flush(h_kf), .native_admit_ready(h_ar), .crom_fault(h_cf), .execution_active(h_ea),
        .record_send_kind(h_sk), .record_witness_slot(h_wv), .record_rx_v(h_rxv), .record_rx(h_rx));

    wire m_at = lay == 2 && rel_c == 3 + 7 + TXL;       // Q beat 7 of layer 2 on the line
    always @(negedge ckc) begin
        corrupt <= (bad_armed && lay >= 0 && rel_c == 3 + 7 + TXL) || (EMUT == 9 && m_at);
        m_stale <= EMUT == 6 && m_at; m_slot <= EMUT == 7 && m_at; m_drop <= EMUT == 8 && m_at;
        if (m_stale | m_slot | m_drop | corrupt | (EMUT == 10 && lay == 2 && rel_c == 3 + 7 + TXL + 1)) dup_f <= c_lf;
        m_dup <= EMUT == 10 && lay == 2 && rel_c == 3 + 34 + TXL;   // first idle line cycle after the Q burst
    end
    reg [7:0] k_fc1 = 0, c_fc1 = 0; integer k_fat = -1, c_fat = -1;   // first fault cause of the bench run per die
    always @(posedge ckc) if (c_fc1 == 0 && c_fc != 0 && rst_n) begin c_fc1 <= c_fc; c_fat <= rel_c; end
    always @(posedge ckk) begin
        if (k_fc1 == 0 && k_fc != 0 && rst_n) begin k_fc1 <= k_fc; k_fat <= rel_k; end
    end
    // ---------------- exact-cycle checks ----------------
    integer errs = 0, frames_ck = 0, frames_kc = 0, statuses = 0, results = 0, normal_aborts = 0;
    integer aborted_layer = -1;
    reg first_after_eb = 0;
    always @(posedge ckc) if (lay >= 0 && rst_n) begin
        // compute codec output at arrival + 3 (end rx at +2, codec register +1): RESULT beats + STATUS
        if (ca_rv) begin
            if (!((rel_c - 3 - TXL - PHY >= 50 && rel_c - 3 - TXL - PHY < 82) || rel_c - 3 - TXL - PHY == 83)) begin
                errs = errs + 1; $display("ERR compute rx at unplanned rel_c %0d", rel_c); end
            else if (ca_rd !== (rel_c - 3 - TXL - PHY == 83 ? {507'd0, 5'b01001} : word(lay, 3, rel_c - 3 - TXL - PHY - 50))) begin
                errs = errs + 1; $display("ERR compute rx data rel_c %0d", rel_c); end
            else if (aborted_layer != lay) frames_kc = frames_kc + 1;
        end
        if (aborted_layer != lay && (ca_f || cs_f || c_abort || c_endf)) normal_aborts = normal_aborts + 1;
    end
    always @(posedge ckk) if (lay >= 0 && rst_n) begin
        if (ka_rv) begin
            if (!(rel_k - 3 - TXL - PHY >= 2 && rel_k - 3 - TXL - PHY < 35)) begin errs = errs + 1; $display("ERR kv rx unplanned rel_k %0d", rel_k); end
            else if (ka_rd !== (rel_k - 3 - TXL - PHY == 2 ? {493'd0, 5'd0, 13'(lay * 7 + 5), 1'b1} : word(lay, 2, rel_k - 3 - TXL - PHY - 3))) begin
                errs = errs + 1; $display("ERR kv rx data rel_k %0d", rel_k); end
            else if (aborted_layer != lay) frames_ck = frames_ck + 1;
        end
        if (s_rv) begin
            if (rel_k != 40 + TXL + PHY + 3 || s_rtok !== 18'(lay * 1001) || s_rval !== 32'(lay * 77) ||
                s_rcyc !== 32'(lay * 1052) || s_rt !== 59'(lay * 4093 + 11) || s_rg !== 2'(lay) || !s_rd) begin
                errs = errs + 1; $display("ERR status result rel_k %0d tok %0d", rel_k, s_rtok); end
            else if (aborted_layer != lay) results = results + 1;
        end
        if (rel_k == P - 2 && aborted_layer != lay) begin
            if (h_vmd !== lay[0] || h_cod !== ~lay[0] || h_cb !== lay[1] || h_ar !== (lay[0] ^ lay[1]) || !h_ea ||
                h_ad !== {1'b1, ~lay[0], lay[0], 1'b1} || h_lu !== 2'b11 || h_tf !== 0) begin
                errs = errs + 1; $display("ERR host services lay %0d vm%b co%b cb%b ar%b ad%b lu%b", lay, h_vmd, h_cod, h_cb, h_ar, h_ad, h_lu); end
            else statuses = statuses + 1;
        end
        // right after an epoch begin, the collector must not report stale compute drains as drained
        if (rel_k == 5 && first_after_eb && (h_vmd || h_cod || h_ar)) begin errs = errs + 1; $display("ERR stale status reported drained lay %0d", lay); end
        if (aborted_layer != lay && (ka_f || ks_f || k_abort || k_endf)) begin
            normal_aborts = normal_aborts + 1;
            if (normal_aborts < 4) $display("ERR fault in normal epoch lay %0d rel %0d ca%0d ka%0d cs%0d ks%0d cab%0d/%h kab%0d/%h endf %0d%0d",
                lay, rel_k, ca_f, ka_f, cs_f, ks_f, c_abort, c_fc, k_abort, k_fc, c_endf, k_endf);
        end
    end

    // ---------------- sequence ----------------
    integer l, i, t0, rec_kv = 0, rec_c = 0, tbad = -1;
    task tick(input integer n); repeat (n) @(negedge ckk); endtask
    task run_layer(input integer L);
        begin
            $display("layer %0d start cyc %0d epoch %0d/%0d", L, cyc + 1, c_ep, k_ep);
            // both starts count from the die's OWN epoch_begin; KV waits SKEW edges more, the compiled distance of the two epoch_begin
            nl = nl + 1; lstart_c = eb_c + OFS + nl * PITCH; lstart_k = eb_k + SKEW + OFS + nl * PITCH;
            while (cyc < lstart_k - 24) tick(1);
            lay = L;
            first_after_eb = (L == 0) || (aborted_layer == 99 && L == BAD_LAYER); tick(P + 48);
        end
    endtask
    initial begin
        $readmemh({CALDIR, "/cal_C_tx.memh"}, img_ct); $readmemh({CALDIR, "/cal_C_rx.memh"}, img_cr);
        $readmemh({CALDIR, "/cal_K_tx.memh"}, img_kt); $readmemh({CALDIR, "/cal_K_rx.memh"}, img_kr);
        tick(3); por_n = 1; tick(3); rst_n = 1; tick(2);
        // init mode: calendar images through the cfg port (both dies' control-image loaders)
        for (i = 0; i < 32; i = i + 1) begin
            cfg_a = i; cfg_dc = img_ct[i]; cfg_dk = img_kt[i]; tick(2); cfg_c_tx = 1; cfg_k_tx = 1; tick(2);
            cfg_c_tx = 0; cfg_k_tx = 0; tick(2); cfg_dc = img_cr[i]; cfg_dk = img_kr[i]; tick(2); cfg_c_rx = 1; cfg_k_rx = 1; tick(2);
            cfg_c_rx = 0; cfg_k_rx = 0; tick(2);
        end
        wait (k_up && c_up); tick(2);
        host_boot = 1; tick(1); host_boot = 0; wait (k_eb); tick(40); nl = -1;
        if (!(c_ep == k_ep && c_ep == 1)) begin errs = errs + 1; $display("ERR boot epochs %0d %0d", c_ep, k_ep); end
        for (l = 0; l < NLAY; l = l + 1) begin
            if (l == BAD_LAYER && aborted_layer < 0) begin
                // exceptional episode: one corrupted bit on C->S Q beat 7 of this layer
                aborted_layer = l; bad_armed = 1;
                run_layer(l);
                if (!(k_abort && c_abort && k_tf[0] && c_tf[2])) begin errs = errs + 1;
                    $display("ERR expected KV crc abort + compute missing abort: k%0d/%h c%0d/%h", k_abort, k_tf, c_abort, c_tf); end
                bad_armed = 0; t0 = cyc;
                $display("abort at cyc %0d", cyc);
                wait (h_ld); $display("drained %0d", cyc); host_reset_req = 1; wait (h_ls); host_reset_req = 0;
                $display("reset seen %0d", cyc); wait (h_rt); $display("retrained %0d", cyc); tick(2);
                if (h_lu[0]) begin errs = errs + 1; $display("ERR link_up during recovery"); end
                host_clear = 1; tick(1); host_clear = 0; wait (k_eb); tick(40); nl = -1;
                rec_kv = k_rcyc; rec_c = c_rcyc;
                if (!(c_ep == k_ep && k_ep == 2) || h_tf !== 0 || !h_lu[0]) begin errs = errs + 1;
                    $display("ERR after recovery epochs %0d %0d tf %h lu %b", c_ep, k_ep, h_tf, h_lu); end
                $display("RECOVERY abort->epoch_begin KV %0d cycles, compute %0d cycles; HOST-visible %0d cycles", rec_kv, rec_c, cyc - t0);
                l = l - 1;   // HOST replays the aborted layer
                aborted_layer = 99;
            end else run_layer(l);
        end
        lay = -1; tick(20);
        $display("frames C->S %0d S->C %0d results %0d host-checks %0d normal-epoch faults %0d errors %0d",
            frames_ck, frames_kc, results, statuses, normal_aborts, errs);
        $display("ELASTIC2CK land %0d phy_compiled %0d phy_macro %0d kv_stations %0d pkg %0d emut %0d : window C->K %0d K->C %0d : first fault K %02h at rel %0d, C %02h at rel %0d",
            LANDV, PHY, PHYM, KST, PKG, EMUT, PHY - PHYM - KST - PKG, PHY - PHYM - KST + PKG, k_fc1, k_fat, c_fc1, c_fat);
        if (errs == 0 && normal_aborts == 0 && frames_ck == 33 * NLAY && frames_kc == 33 * NLAY && results == NLAY)
            $display("D2D_ELASTIC2CK_PASS");
        else $display("D2D_ELASTIC2CK_FAIL");
        $finish;
    end
    initial begin #90000; $display("D2D_ELASTIC2CK_FAIL timeout"); $finish; end
endmodule

// data path between the two PHY macros: written by the sender's clock, read by the receiver's, distance fixed when the link starts
module tb_phase_fifo #(parameter integer W = 8) (input wire wck, rck, rst_n, input wire [W-1:0] d, output reg [W-1:0] q);
    reg [W-1:0] m [0:7]; reg [2:0] wp = 0, rp = 0; reg [3:0] n = 0; integer i;
    initial begin q = 0; for (i = 0; i < 8; i = i + 1) m[i] = 0; end
    always @(posedge wck) begin m[wp] <= d; wp <= wp + 3'd1; end
    always @(posedge rck or negedge rst_n)
        if (!rst_n) begin n <= 0; q <= 0; end
        else if (n < 10) begin n <= n + 1; rp <= wp - 3'd1; q <= 0; end     // 10 edges flush what was sent before the reset
        else begin q <= m[rp]; rp <= rp + 3'd1; end
endmodule
