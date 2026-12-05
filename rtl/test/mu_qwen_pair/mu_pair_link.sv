`timescale 1ns/1ps
// COSIM-LINK 2026-12-05: the die-to-die link of the MU pair control-plane co-simulation (tb_mu_pair.sv, +define MU_PAIR_LINK).
// Real RTL: both die masters (qfd_d2d_static PR 1; qkd_d2d_static PR 1 NTX 3) with their calendar players, fixed
// producer capture delays (TXDP of EACH die's own bind), CRC / slot-SRAM link, epoch / link-reset recovery and the KV HOST
// link services; the pair of UCIe PHY simulation models (ot_qkvd_ucie_x64_phy_model, LAT 5 pin to pin: the compiled phy).
// Each master is driven ONLY by its own die's sequencer tuple, so a calendar, anchor or period that differs between the
// dies shows up as the slot link's own missing / unexpected / slot fault.
// Physical terms outside the master RTL, declared here and never read from either image:
//   compute face -> master relays (as bound, qfd_sysface_cseq_single header): cfg_addr / cfg_rx_we D4,
//     cfg_data / cfg_tx_we / cal_start D5, cal_seg D6 (the tuple lands on one edge, 8 edges after the sequencer);
//   KV sequencer tile -> KV master: direct (0 relays);
//   forwarded epoch strobe + link reset: compute pin = KV master pin + EPB edges, EPB 11 = package bump 3 (the KV
//     sequencer's EP_SKEW) + 8 (the die plan's anchor: KV cal_start 8 edges before compute at the masters).  +EPB= control.
// Producers: one shift register per TX port, length = that port's TXDP minus the master's pin flops (the die's seam relays
// + codec), carrying a tag {die, port, kind, beat} that the far consumer compares with ITS compiled kind / beat.  Payload
// content is not arithmetic data; the face's program records stay bench-encoded as in the unlinked vehicle.
module mu_link_dly #(parameter integer W = 1, parameter integer D = 0) (input wire ck, input wire [W-1:0] a, output wire [W-1:0] b);
    generate if (D == 0) begin : g0
        assign b = a;
    end else begin : gd
        reg [W-1:0] r [0:D-1];
        integer i;
        initial for (i = 0; i < D; i = i + 1) r[i] = {W{1'b0}};
        always @(posedge ck) begin r[0] <= a; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
        assign b = r[D-1];
    end endgenerate
endmodule

module mu_pair_link (
    input  wire        ck, rst_n,
    input  wire        boot_go,                                      // HOST boot: KV master emits the forwarded epoch strobe
    input  wire        f_cfg_tx_we, f_cfg_rx_we, input wire [5:0] f_cfg_addr, input wire [31:0] f_cfg_data,
    input  wire        f_cal_start, f_cal_seg,                       // compute face wrapper outputs
    input  wire        k_cfg_tx_we, k_cfg_rx_we, input wire [5:0] k_cfg_addr, input wire [31:0] k_cfg_data,
    input  wire        k_cal_start, k_cal_seg,                       // KV sequencer tile outputs
    output wire        k_epoch, c_epoch,                             // forwarded epoch strobe at each die
    output wire        c_abort, c_fault, k_abort, k_fault
);
    `include "mu_pair_link_cfg.svh"                                  // MU_LINK_TXDP_C / _K (each die's own bind)
    localparam integer FW = 548, PW = 583;
    localparam [15:0] EP16 = 16'h0400;
    localparam [58:0] KID = {EP16, 6'd1, 18'd0, 13'd0, 6'd0};
    localparam integer LC0 = MU_LINK_TXDP_C[7:0] - 2, LC1 = MU_LINK_TXDP_C[15:8] - 2, LC3 = MU_LINK_TXDP_C[31:24] - 3,
                       LK0 = MU_LINK_TXDP_K[7:0] - 2, LK1 = MU_LINK_TXDP_K[15:8] - 2, LK2 = MU_LINK_TXDP_K[23:16] - 2;
    function automatic [547:0] tag(input src, input [2:0] port, input [3:0] kind, input [4:0] beat);
        tag = {16'hD2D1, src, port, kind, beat, 519'd0};
    endfunction
    integer epb = DEFAULT_EPB, qcfdi = DEFAULT_QCFDI; integer cyc = 0;
    initial begin void'($value$plusargs("EPB=%d", epb)); void'($value$plusargs("QCFDI=%d", qcfdi)); end
    always @(posedge ck) cyc <= cyc + 1;
    // ---------------- forwarded epoch / link reset across the package
    wire k_fep, k_flr; reg [63:0] ep_sr = 64'd0, lr_sr = {64{1'b1}};
    always @(posedge ck) begin ep_sr <= {ep_sr[62:0], k_fep}; lr_sr <= {lr_sr[62:0], k_flr}; end
    assign k_epoch = k_fep;
    assign c_epoch = ep_sr[6'(epb - 1)];
    wire c_flr = lr_sr[6'(epb - 1)];
    // ---------------- compute face -> compute master relays
    wire m_txwe, m_rxwe, m_cs, m_sg; wire [5:0] m_a; wire [31:0] m_d;
    mu_link_dly #(1, 5)  d_txwe (.ck(ck), .a(f_cfg_tx_we), .b(m_txwe));
    mu_link_dly #(1, 4)  d_rxwe (.ck(ck), .a(f_cfg_rx_we), .b(m_rxwe));
    mu_link_dly #(6, 4)  d_addr (.ck(ck), .a(f_cfg_addr), .b(m_a));
    mu_link_dly #(32, 5) d_data (.ck(ck), .a(f_cfg_data), .b(m_d));
    mu_link_dly #(1, 5)  d_cs   (.ck(ck), .a(f_cal_start), .b(m_cs));
    mu_link_dly #(1, 6)  d_sg   (.ck(ck), .a(f_cal_seg), .b(m_sg));
    // ---------------- PHY pair
    wire c_ptx_v, k_ptx_v, c_prx_v, k_prx_v, c_up, k_up, c_lv, k_lv, c_prst, k_prst; wire [PW-1:0] c_ptx, k_ptx, c_prx, k_prx, c_lf, k_lf;
    // +QCFDI=1: the bound QC die's one glue station on each FDI crossing (u_bout_d2d_rom__fdi_tx_* / u_bin_d2d_rom__fdi_rx_*
    // between the compute master pins and the ucie_kv macro pins); 0 = the as-built direct connection the calendar assumes.
    reg bo_v = 0, bi_v = 0; reg [PW-1:0] bo_f = 0, bi_f = 0; wire phy_rx_v; wire [PW-1:0] phy_rx;
    always @(posedge ck) begin bo_v <= c_ptx_v; bo_f <= c_ptx; bi_v <= phy_rx_v; bi_f <= phy_rx; end
    assign c_prx_v = (qcfdi != 0) ? bi_v : phy_rx_v;
    assign c_prx = (qcfdi != 0) ? bi_f : phy_rx;
    ot_qkvd_ucie_x64_phy_model #(.LAT(5), .FW(PW)) u_cphy (.clk(ck), .rst_n(c_prst), .tx_up(c_up),
        .tx_v((qcfdi != 0) ? bo_v : c_ptx_v), .tx_flit((qcfdi != 0) ? bo_f : c_ptx), .rx_v(phy_rx_v), .rx_flit(phy_rx), .link_v(c_lv), .link_flit(c_lf), .far_v(k_lv), .far_flit(k_lf));
    ot_qkvd_ucie_x64_phy_model #(.LAT(5), .FW(PW)) u_kphy (.clk(ck), .rst_n(k_prst), .tx_up(k_up), .tx_v(k_ptx_v),
        .tx_flit(k_ptx), .rx_v(k_prx_v), .rx_flit(k_prx), .link_v(k_lv), .link_flit(k_lf), .far_v(c_lv), .far_flit(c_lf));
    // ---------------- compute master + producers
    wire c_txs0, c_rxe0, c_rxs0, c_wslot, c_auth, c_ctx, c_prxv, c_embv, c_embs, c_x3s; wire [3:0] c_tk, c_rk; wire [4:0] c_tb, c_rb;
    wire [FW-1:0] c_rxp; wire [7:0] c_tf;
    wire c_v0, c_v1, c_v3; wire [3:0] c_k0, c_k1, c_k3; wire [4:0] c_b0, c_b1, c_b3;
    mu_link_dly #(10, LC0) p_c0 (.ck(ck), .a({c_txs0, c_tk, c_tb}), .b({c_v0, c_k0, c_b0}));
    mu_link_dly #(10, LC1) p_c1 (.ck(ck), .a({c_wslot, c_tk, c_tb}), .b({c_v1, c_k1, c_b1}));
    mu_link_dly #(10, LC3) p_c3 (.ck(ck), .a({c_x3s, c_tk, c_tb}), .b({c_v3, c_k3, c_b3}));
    wire [523:0] x3 = c_v3 ? {1'b1, 3'd2, 8'(c_b3), 16'hD2D1, 1'b0, 3'd3, c_k3, c_b3, 483'd0} : 524'd0;
    qfd_d2d_static #(.MUT(0), .PR(1), .TXDP(MU_LINK_TXDP_C)) u_c (.ck(ck), .por_n(rst_n), .rst_n(rst_n),
        .cfg_tx_we(m_txwe), .cfg_rx_we(m_rxwe), .cfg_addr(m_a), .cfg_data(m_d), .cal_start(m_cs), .cal_seg(m_sg),
        .fwd_epoch(c_epoch), .fwd_link_rst_n(c_flr),
        .native_tx_slot(c_txs0), .native_tx_slot_kind(c_tk), .native_tx_slot_beat(c_tb), .native_tx_v(c_v0),
        .native_tx_payload(c_v0 ? tag(1'b0, 3'd0, c_k0, c_b0) : 548'd0), .rx_payload(c_rxp), .native_rx_v(c_rxe0),
        .native_rx_slot(c_rxs0), .native_rx_slot_kind(c_rk), .native_rx_slot_beat(c_rb),
        .prog_witness_slot(c_wslot), .prog_auth_slot(c_auth), .prog_context_slot(c_ctx), .prog_tx_observed_v(c_v1),
        .prog_tx_record(c_v1 ? tag(1'b0, 3'd1, c_k1, c_b1) : 548'd0), .prog_rx_v(c_prxv), .emb_rx_v(c_embv), .emb_rx_slot(c_embs),
        .kv_x3_slot(c_x3s), .x3(x3), .x3_identity(KID), .x3_generation(2'd0),
        .status_epoch16(EP16), .vm_drained(1'b1), .collective_drained(1'b1), .collective_busy(1'b0), .crom_fault(1'b0),
        .execution_active(1'b1), .admit_ready(1'b1), .result_v(1'b0), .result_done(1'b0), .result_fault(1'b0), .result_cause(4'd0),
        .result_tag(59'd0), .result_gen(2'd0), .result_token(18'd0), .result_value(32'd0), .result_cycles(32'd0),
        .fdi_tx_up(c_up), .fdi_tx_v(c_ptx_v), .fdi_tx_flit(c_ptx), .fdi_rx_v(c_prx_v), .fdi_rx_flit(c_prx),
        .phy_rst_n(c_prst), .epoch_abort(c_abort), .transport_fault(c_tf), .fault(c_fault));
    // ---------------- KV master + producers
    wire k_txs0, k_rxe0, k_rxs0, k_embs, k_wslot, k_rrxv, kw_v, kw_s; wire [3:0] k_tk, k_rk; wire [4:0] k_tb, k_rb; wire [1:0] k_sk, kw_i;
    wire [FW-1:0] k_rxp, k_rrx; wire [511:0] kw_d; wire [7:0] k_tf; wire [31:0] k_rcyc;
    wire k_v0, k_v1, k_v2; wire [3:0] k_k0, k_k1, k_k2; wire [4:0] k_b0, k_b1, k_b2;
    mu_link_dly #(10, LK0) p_k0 (.ck(ck), .a({k_txs0, k_tk, k_tb}), .b({k_v0, k_k0, k_b0}));
    mu_link_dly #(10, LK1) p_k1 (.ck(ck), .a({k_sk != 2'd0, k_tk, k_tb}), .b({k_v1, k_k1, k_b1}));
    mu_link_dly #(10, LK2) p_k2 (.ck(ck), .a({k_embs, k_tk, k_tb}), .b({k_v2, k_k2, k_b2}));
    qkd_d2d_static #(.MUT(0), .NL(2), .NTX(3), .PR(1), .TXDP(MU_LINK_TXDP_K)) u_k (.ck(ck), .por_n(rst_n), .rst_n(rst_n),
        .cfg_tx_we(k_cfg_tx_we), .cfg_rx_we(k_cfg_rx_we), .cfg_addr(k_cfg_addr), .cfg_data(k_cfg_data),
        .cal_start(k_cal_start), .cal_seg(k_cal_seg), .host_link_reset_req(1'b0), .host_recovery_clear(1'b0),
        .host_boot_begin(boot_go), .fwd_epoch(k_fep), .fwd_link_rst_n(k_flr),
        .att_tx_slot(k_txs0), .att_tx_kind(k_tk), .att_tx_beat(k_tb), .att_tx_v(k_v0),
        .att_tx_payload(k_v0 ? tag(1'b1, 3'd0, k_k0, k_b0) : 548'd0),
        .att_rx_v(k_rxe0), .att_rx_slot(k_rxs0), .att_rx_kind(k_rk), .att_rx_beat(k_rb), .rx_payload(k_rxp),
        .emb_tx_slot(k_embs), .emb_tx_v(k_v2), .emb_tx_payload(k_v2 ? tag(1'b1, 3'd2, k_k2, k_b2) : 548'd0),
        .record_tx_observed_v(k_v1), .record_tx(k_v1 ? tag(1'b1, 3'd1, k_k1, k_b1) : 548'd0), .record_send_kind(k_sk),
        .record_witness_slot(k_wslot), .record_rx_v(k_rrxv), .record_rx(k_rrx),
        .kvn_compiled_identity(KID), .kvn_compiled_generation(2'd0), .kvn_word_valid(kw_v), .kvn_word_tag(), .kvn_word_data(kw_d),
        .kvn_word_identity(), .kvn_word_generation(), .kvn_word_slot(kw_s), .kvn_word_index(kw_i),
        .status_epoch16(EP16), .serdes_up(1'b1), .kv_drained_local(1'b1), .kv_flush_local(1'b0), .host_drained_local(1'b1),
        .kv_active_local(1'b0), .link_up(), .transport_fault(k_tf), .native_links_drained(), .native_link_reset_seen(),
        .native_retrained(), .abort_drained(), .native_kv_drained(), .native_vm_drained(), .native_collective_drained(),
        .native_host_drained(), .native_collective_busy(), .native_kv_flush(), .native_admit_ready(), .crom_fault(),
        .execution_active(), .engine_result_v(), .engine_result_done(), .engine_result_fault(), .engine_result_cause(),
        .engine_result_tag(), .engine_result_gen(), .engine_result_token(), .engine_result_value(), .engine_result_cycles(),
        .fdi_tx_up(k_up), .fdi_tx_v(k_ptx_v), .fdi_tx_flit(k_ptx), .fdi_rx_v(k_prx_v), .fdi_rx_flit(k_prx),
        .phy_rst_n(k_prst), .epoch_abort(k_abort), .recovery_cycles(k_rcyc), .fault(k_fault));
    // ---------------- counters and consumer checks (read by tb_mu_pair at its log edge)
    integer c_sent = 0, k_sent = 0, c_got = 0, k_got = 0, c_chk = 0, k_chk = 0, c_bad = 0, k_bad = 0, k_st = 0;
    reg [31:0] c_hist = 0, k_hist = 0;                 // TX frames of the last 32 edges (in flight at the end of the run)
    reg [36:0] bad_first = 0;                          // {die, port[2:0], observed, got tag[28:0]..}: first consumer mismatch
    task automatic consume(input die, input [2:0] port, input slot, input v, input [28:0] got, input [28:0] want);
        if (slot || v) begin
            if (!(slot && v && got === want)) begin
                if (c_bad + k_bad == 0) bad_first = {die, port, slot, v, 2'd0, got};
                if (die) k_bad = k_bad + 1; else c_bad = c_bad + 1;
            end else begin if (die) k_chk = k_chk + 1; else c_chk = c_chk + 1; end
        end
    endtask
    always @(posedge ck) if (rst_n) begin
        c_hist <= {c_hist[30:0], c_ptx_v}; k_hist <= {k_hist[30:0], k_ptx_v};
        if (c_ptx_v) c_sent = c_sent + 1;
        if (k_ptx_v) k_sent = k_sent + 1;
        if (u_c.u_core.u_end.lrx_v) c_got = c_got + 1;
        if (u_k.u_core.u_end.lrx_v) k_got = k_got + 1;
        if (u_k.u_core.u_end.rx_event[2]) k_st = k_st + 1;
        // compute consumers: frames from the KV die
        consume(1'b0, 3'd0, c_rxs0, c_rxe0, c_rxp[547:519], {16'hD2D1, 1'b1, 3'd0, c_rk, c_rb});
        consume(1'b0, 3'd1, c_auth | c_ctx, c_prxv, c_rxp[547:519], {16'hD2D1, 1'b1, 3'd1, c_rk, c_rb});
        consume(1'b0, 3'd2, c_embs, c_embv, c_rxp[547:519], {16'hD2D1, 1'b1, 3'd2, c_rk, c_rb});
        // KV consumers: frames from the compute die (port 2 STATUS is checked by the KV master's own ot_qwen_d2d_status_rx)
        consume(1'b1, 3'd0, k_rxs0, k_rxe0, k_rxp[547:519], {16'hD2D1, 1'b0, 3'd0, k_rk, k_rb});
        // the HOST record port exposes a compiled slot for the kind-14 witness only; the recurring head context (kind 12,
        // C->S port 1) arrives as record_rx_v alone (its absence is the slot link's own missing-frame fault)
        consume(1'b1, 3'd1, k_wslot | (k_rrxv && k_rk == 4'd12), k_rrxv, k_rrx[547:519], {16'hD2D1, 1'b0, 3'd1, k_rk, k_rb});
        consume(1'b1, 3'd3, kw_s, kw_v, kw_d[511:483], {16'hD2D1, 1'b0, 3'd3, 4'd5, 3'd0, kw_i});
    end
endmodule
