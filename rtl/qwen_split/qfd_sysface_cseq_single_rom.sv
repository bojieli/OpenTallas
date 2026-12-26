`timescale 1ns/1ps
// qfd_sysface_cseq_single_rom -- qfd_sysface_cseq_single with the whole pair-image content in ONE via-programmed ROM
// (ot_rom_64x64_m2; layout, LEF and timing do not depend on the content).  Opt-in: nothing instantiates it until
// tools/qwen_static_kv/qc_dcal_rom/install_single.py selects it for a bind.  Ports, parameters and every output edge are
// those of qfd_sysface_cseq_single; a new service pad, layer calendar, token period or first-token offset is ROM content.
//
// ROM rows (tools/mem_compiler/qc_dcal_single_profile.py):
//   0..31   {RX entry i, TX entry i}             32..49  {START[2k+1], START[2k]}
//   50 {TX_SEG1, PERIOD}   51 {TX_SEG2, RX_SEG1}   52 {ADM_OFS, RX_SEG2}   53 {FIRST_OFS, ADM_LEN}   54..63 zero
//
// Sequencer = ot_qwen_d2d_cal_seq_rom64_core (the KV end's profile core).  It writes no image content itself: its init
// stream names entry i on cfg_addr, that address reads row i, and the word reaches cfg_data one edge later.  This uses one
// of the CTL_PAD edges of cfg_data (byte 3), which must therefore be >= 1.  TX and RX entry i are named on consecutive edges
// and share row i: the row is read on the TX edge, RX is held, and the RX edge reads one scalar row (all four are in after
// 8 edges; SEG2 is needed at edge 64).  Outside the init stream the ROM reads the START of the next layer.  The scalars
// reset to 0, so before they are loaded no anchor compare can match (EP_SKEW < 0 or > 2).
module qfd_sysface_cseq_single_rom #(
    parameter IMAGE_VIAMAP = "",
    parameter IMAGE_INSTANCE = "qc_dcal_single",
    parameter [8*8-1:0] CTL_PAD = {8'd0, 8'd1, 8'd1, 8'd2, 8'd2, 8'd3, 8'd3, 8'd2},
    parameter integer   CS_EP_SKEW = -9,
    parameter integer   EPOCH_HOLD = 0
) (
    input  wire        ck, rst_n, reload, epoch_go, halt,
    output wire        cfg_tx_we, cfg_rx_we,
    output wire [5:0]  cfg_addr,
    output wire [31:0] cfg_data,
    output wire        cal_start, cal_seg, cal_start_rx, cal_seg_rx,
    output wire [1:0]  cal_user_tx, cal_user_rx,
    output wire        cal_ready, running,
    output wire [5:0]  layer,
    output wire        adm_done, seq_start, seq_seg, fault
);
    localparam integer DPAD = CTL_PAD[3*8 +: 8];
    initial if (DPAD < 1 || (CS_EP_SKEW >= 0 && CS_EP_SKEW < 3)) $fatal(1, "qfd_sysface_cseq_single_rom: CTL_PAD[3] / CS_EP_SKEW");
    // EPOCH_HOLD > 0 (version 3): after an abort the link end still shows halt when the next epoch's strobe arrives, and halt wins, so the
    // calendar stayed stopped until a second strobe or a reset.  halt is ignored on the strobe edge and for EPOCH_HOLD edges after it.  The
    // abort is a level that lasts until the next epoch begins, so a new one in that window still stops the calendar at its end, and the first
    // start of an epoch comes later than the window (ADM_OFS).  0 = as before.
    reg [5:0] hold_n; reg hold_eq;
    wire hold_go = epoch_go && !hold_eq;
    wire halt_e = halt && !((EPOCH_HOLD != 0) && (hold_go || hold_n != 0));
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin hold_n <= 0; hold_eq <= 0; end
        else begin hold_eq <= epoch_go; if (hold_go) hold_n <= EPOCH_HOLD[5:0]; else if (hold_n != 0) hold_n <= hold_n - 6'd1; end
    wire s_tx, s_rx, s_cs, s_sg, s_ts; wire [5:0] s_a, li; wire [31:0] s_d;
    // ---- ROM address: image row on a TX image edge, scalar row on an RX image edge, else the next layer's START
    wire        img = (s_tx || s_rx) && !s_a[5];
    reg  [2:0]  sc;                                       // next scalar row (4 = all read)
    wire        sc_rd = img && s_rx && !sc[2];
    wire [5:0]  ra = (img && s_tx) ? s_a : sc_rd ? {4'b1100, sc[1:0]} + 6'd2 : {1'b1, li[5:1]};
    wire [63:0] rq;
    ot_rom_64x64_m2 #(.VIAMAP(IMAGE_VIAMAP), .INSTANCE(IMAGE_INSTANCE)) u_image (
        .clk(ck), .ce_in(1'b1), .addr_in(ra), .rd_out(rq));
    reg         tx_q, rx_q, sc_q, st_q, li0_q;            // what the word on rq is
    reg  [1:0]  sc_row_q;
    reg  [31:0] rx_hold, sd_q;
    reg  [31:0] r_txs1, r_rxs1, r_txs2, r_rxs2, r_adm, r_adl, r_first, r_per;
    reg  [19:0] r_start;
    always @(posedge ck or negedge rst_n) begin
        if (!rst_n) begin
            sc <= 3'd0; tx_q <= 1'b0; rx_q <= 1'b0; sc_q <= 1'b0; st_q <= 1'b0;
            r_txs1 <= 32'd0; r_rxs1 <= 32'd0; r_txs2 <= 32'd0; r_rxs2 <= 32'd0;
            r_adm <= 32'd0; r_adl <= 32'd0; r_first <= 32'd0; r_per <= 32'd0;
        end else begin
            tx_q <= img && s_tx; rx_q <= img && s_rx; sc_q <= sc_rd; st_q <= !img;
            if (sc_rd) sc <= sc + 3'd1;
            if (sc_q) case (sc_row_q)
                2'd0: {r_txs1, r_per}   <= rq;
                2'd1: {r_txs2, r_rxs1}  <= rq;
                2'd2: {r_adm, r_rxs2}   <= rq;
                default: {r_first, r_adl} <= rq;
            endcase
        end
    end
    always @(posedge ck) begin
        sc_row_q <= sc[1:0]; li0_q <= li[0]; sd_q <= s_d;
        if (tx_q) rx_hold <= rq[63:32];
        if (st_q) r_start <= li0_q ? rq[51:32] : rq[19:0];
    end
    wire [31:0] cd = tx_q ? rq[31:0] : rx_q ? rx_hold : sd_q;   // cfg_data, one edge after s_d
    ot_qwen_d2d_cal_seq_rom64_core #(.ADM(1), .AUTO(1), .EP_SKEW(CS_EP_SKEW)) u_seq (
        .ck(ck), .rst_bank_n({16{rst_n}}), .rom_tx_seg1(r_txs1), .rom_rx_seg1(r_rxs1), .rom_tx_seg2(r_txs2),
        .rom_rx_seg2(r_rxs2), .rom_adm_ofs(r_adm), .rom_adm_len(r_adl), .rom_first_ofs(r_first), .rom_period(r_per),
        .rom_start(r_start), .profile_li(li), .reload(reload), .tok_go(1'b0), .epoch_go(epoch_go),
        .halt(halt_e), .cfg_tx_we(s_tx), .cfg_rx_we(s_rx), .cfg_addr(s_a), .cfg_data(s_d), .cal_start(s_cs), .cal_seg(s_sg),
        .cal_ready(cal_ready), .running(running), .layer(layer), .adm_done(adm_done), .tok_start(s_ts), .fault(fault));
    assign seq_start = s_cs;
    assign seq_seg = s_sg;     // KV-PERIOD 12-03: the segment of the sequencer's own start, for the face's start check
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[0*8 +: 8]), .R(1)) u_lp_txwe (.ck(ck), .rst_n(rst_n), .d(s_tx), .q(cfg_tx_we));
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[1*8 +: 8]), .R(1)) u_lp_rxwe (.ck(ck), .rst_n(rst_n), .d(s_rx), .q(cfg_rx_we));
    qfd_sysface_land_pad #(.W(6),  .D(CTL_PAD[2*8 +: 8]), .R(0)) u_lp_addr (.ck(ck), .rst_n(rst_n), .d(s_a),  .q(cfg_addr));
    qfd_sysface_land_pad #(.W(32), .D(DPAD - 1), .R(0)) u_lp_data (.ck(ck), .rst_n(rst_n), .d(cd),  .q(cfg_data));
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[4*8 +: 8]), .R(1)) u_lp_cs   (.ck(ck), .rst_n(rst_n), .d(s_cs), .q(cal_start));
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[5*8 +: 8]), .R(1)) u_lp_sg   (.ck(ck), .rst_n(rst_n), .d(s_sg), .q(cal_seg));
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[6*8 +: 8]), .R(1)) u_lp_csrx (.ck(ck), .rst_n(rst_n), .d(s_cs), .q(cal_start_rx));
    qfd_sysface_land_pad #(.W(1),  .D(CTL_PAD[7*8 +: 8]), .R(1)) u_lp_sgrx (.ck(ck), .rst_n(rst_n), .d(s_sg), .q(cal_seg_rx));
    assign cal_user_tx = 2'd0;
    assign cal_user_rx = 2'd0;
endmodule
