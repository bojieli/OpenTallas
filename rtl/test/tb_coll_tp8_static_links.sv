`timescale 1ns/1ps
`define C_CMD(m) cmdv[m][159:128]
`define C_OUT(m) cmdv[m][127:96]
`define C_PB(m) cmdv[m][95:64]
`define C_SB(m) cmdv[m][63:32]
`define C_W(m) cmdv[m][31:16]
`define C_MODE(m) cmdv[m][0]
`ifdef OT_TP8S_QFD
`define C_ISS(m) (`C_CMD(m)-1)
`else
`define C_ISS(m) `C_CMD(m)
`endif
// ---------------------------------------------------------------------------
// qwen-coll-io r5 2026-10-14: COMPOSED 8-die bench of the static TP8 collective on the REAL static link RTL.
// Per die (4 packages x 2 dies, die r = 2 * package + die, every die the same masters ranked by straps):
//   ot_coll_cmd_issue        compiler commands, loaded over the program-write face, issued by ot_qwen_fixed_issue
//   ot_coll_tp8_static       the collective (or the die-name master qfd_io_collective_static, +define+OT_TP8S_QFD)
//   ot_coll_static_linkcal   the IO calendar (every CDC / codec slot from the collective's compiled tokens)
//   qfd_io_xfifo_static      10 static CDC channels (up / ur / sx0-2 core -> link, dp / dr / sr0-2 link -> core)
//   qfd_io_ucie_static       UCIe P (546) + R (514) static codecs, CRC32
//   qfd_io_serdes_static x3  board SerDes static codecs, CRC32
// Only the PHYs are modelled: fixed-latency register pipes of the codec frames (UCIe PU + XU, SerDes PS + XS link
// cycles; XU / XS are negative controls = a PHY longer than compiled).  Link roots are mesochronous with the core
// root: PHI 0 = the same edge, PHI 1 = the link edge after the core edge (harness).
// Stimulus at the declared boundary: the program words (pw.hex = the compiler output, as the program receiver would
// write them), the stage start, and the producers' words at their compiled slots.  Checked: every collective output
// word at EXACTLY its compiled cycle with the exact value (tools/hdc_golden), last and rank; every die's issuer
// command at its compiled cycle; zero faults anywhere (collective, issuer, 10 CDC channels x w/r, 5 codecs).
// Fault cases (+DROP: die 5's producer omits a word; +CORRUPT: one SerDes frame bit flipped in the PHY;
// XU / XS) must raise their fault on the named dies.
// ---------------------------------------------------------------------------
module tb_coll_tp8_static_links #(
    parameter integer LATU = 37, LATS = 362,     // collective LU / LS (compiled, = the calendar's)
    parameter integer PU = 14, PS = 339,         // PHY latencies the calendar compiles
    parameter integer KC = 4, KW = 2,
    parameter integer RU=0,RS0=0,RS1=0,RS2=0,SHARED=0,SIXFIVE=0,
    parameter integer XU = 0, XS = 0,            // extra PHY cycles vs compiled (negative control)
    // TOKEN-XDIE-QTP8 10-18: die-level lanes between io_collective and io_serdes_j (dv2f14 fwd_lanes E, core cycles):
    // ETj on port j's TX frame, ERj on port j's RX frame, EV2 = extra cycles of port 2's TX VALID lane only (the die
    // gave serdes2_txv E 6 vs serdes2_tx E 5); LXj = the calendar's absorbed lane cycles (parent opt-in); TOKREG = face form
    parameter integer ET0 = 0, ET1 = 0, ET2 = 0, ER0 = 0, ER1 = 0, ER2 = 0, EV2 = 0,
    parameter integer TOKREG = 0, LX0 = 0, LX1 = 0, LX2 = 0,
    parameter integer ISSUE_DEPTH = 8,            // MU-QWEN 10-18: stage-program rows of the bench issuer (<= 31)
    // Q-COLLCAL 10-18 (+define+OT_TP8S_REAL_LANES): the die lanes are the REAL forwarded half-cycle lanes + landings
    // (rtl/qwen_split/qfd_fwd_lane.sv: ot_qfd_lane_st hop 0 + half-cycle stations, ot_qfd_land ring D 4 read at rc - K)
    // with the frame counts N and K straps of the die GEN (case/coll_lane_latency.json): per SerDes port j the TX data /
    // valid lanes (io_collective -> io_serdes_j) and the RX data / valid lanes (io_serdes_j -> io_collective)
    parameter integer NT0 = 0, NT1 = 0, NT2 = 0, NTV0 = 0, NTV1 = 0, NTV2 = 0, NR0 = 0, NR1 = 0, NR2 = 0, NRV0 = 0, NRV1 = 0, NRV2 = 0,
    parameter integer KT0 = 0, KT1 = 0, KT2 = 0, KTV0 = 0, KTV1 = 0, KTV2 = 0, KR0 = 0, KR1 = 0, KR2 = 0, KRV0 = 0, KRV1 = 0, KRV2 = 0
) (input wire clk, input wire lck,input wire fdi_ck,input wire blk_ck);
    localparam integer ND = 8, LANES = 16, FW = 512, TAGW = 32, PW = FW + 2 + TAGW, RW = FW + 2, MAXW = 1 << 16;
    localparam integer FP = 546 + 19 + 32, FR = 514 + 19 + 32;       // codec frames 597 / 565
    reg [FW-1:0] part [0:MAXW-1];
    reg [FW-1:0] sum  [0:MAXW-1];
    reg [159:0]  cmdv [0:4095];
    reg [73:0]   pwv  [0:255];        // {addr 10, data 64}
    integer NMSG, NPW, START, DROP, CORRUPT, MAXCYC, PW0;
`ifdef OT_TP8S_WAVEFRONT
    // QC-TOK 10-25 (owner decision 13, opt-in): WAVEFRONT reset.  Die g's rst_n deasserts at WF_D0 + skew(g) (dies have
    // independent rst_n; skew(g) = ((5g+3) mod 8) * WF_SKEW); each die partition of the collective path releases its
    // flops a PUBLISHED number of clocks after its die's rst_n (bind_reset.json parts[].release, plusargs below; the
    // bench maps them).  The schedule starts on the explicit START broadcast (+START, one cycle on every die), never on
    // a reset edge.  Partition -> tb instance (bind_names.json of the r3 wavefront bind):
    //   WF_CORE coll_core: u_io.u_collective (collective + IO calendar), u_io.g_face[0..1] (UCIe P / R faces)
    //   WF_N    coll_n   : u_io.g_face[2] (SerDes face 0)      WF_S coll_s: u_io.g_face[3..4] (SerDes faces 1, 2)
    //   WF_UCIE coll_ucie: u_io.u_shared + u_io.g_six_five.u_gearbox + the UCIe PHY model (io_ucie)
    //   WF_FT   coll_f0..f5 (feedthrough transport stages) -> the SerDes faces' paid relay rows (latest coll_f release)
    //   WF_SERj io_serdes{,_1,_2}: SerDes PHY model of port j        WF_ISS: the issuer (cmd source sl_W5_fw)
    integer WF_D0, WF_SPIN, WF_SKEW, WF_ISS, WF_CORE, WF_N, WF_S, WF_UCIE, WF_FT, WF_SER0, WF_SER1, WF_SER2;
`endif
`ifdef OT_TP8S_SEQSU
    // sequencer stage identity carried in every command/producer tag: {token, position, message}
    localparam [17:0] TOKEN = 18'h2A5C3;
    localparam [7:0]  POSN  = 8'h9B;
    localparam [31:0] TAGBASE = {TOKEN, POSN, 6'd0};
    integer TAGBAD, TOKMUT;
`else
    localparam [31:0] TAGBASE = 32'd0;
`endif
    string dir;
    reg [3:0] rcnt = 0;
    wire rst_n = (rcnt == 4'hF);
    always @(posedge clk) if (!rst_n) rcnt <= rcnt + 1'b1;
    reg [31:0] cyc = 0;
    always @(posedge clk) cyc <= cyc + 1;

    // program write (all dies receive the same compiled stage program) and the stage start
    integer pi = 0;
    wire pw_go = rst_n && cyc >= PW0 && pi < NPW;   // PW0 = 20 unless +PW0 (wavefront: after the issuer release)
    wire [9:0]  pw_a = pwv[pi][73:64];
    wire [63:0] pw_d = pwv[pi][63:0];
    always @(posedge clk) if (pw_go) pi <= pi + 1;
    wire stage_start = rst_n && cyc == START;

    wire [ND-1:0] iv, ov, ol, oe, flt, upv, urv, ups, urps, cfree, icv, imode, ifl, iact, idone;
    wire [ND*16-1:0] iwords;
    wire [ND*TAGW-1:0] itag;
    wire [ND*FW-1:0] id, od;
    wire [ND-1:0] il, im;
    wire [ND*TAGW-1:0] it;
    wire [ND*3-1:0] orank, sxps;
    wire [ND*5-1:0] fc;
    wire [ND*PW-1:0] uprec, dprec;
    wire [ND*RW-1:0] urrec, drrec;
    wire [ND*3-1:0] sxv, srv;
    wire [ND*3*PW-1:0] sxrec, srrec;
    wire [ND-1:0] dpv, drv;
    // PHY frames (link domain): UCIe P / R, SerDes ports
    wire [ND-1:0] ptxv, rtxv; wire [ND*FP-1:0] ptx; wire [ND*FR-1:0] rtx;
    wire [ND-1:0] prxv, rrxv; wire [ND*FP-1:0] prx; wire [ND*FR-1:0] rrx;
    wire [ND*3-1:0] stxv, srxv; wire [ND*3*FP-1:0] stx, srx;
    wire [ND*12-1:0] lflt;          // Q-COLLCAL real die lanes: landing faults, die*12 + port*4 + {tx, txv, rx, rxv}
`ifndef OT_TP8S_REAL_LANES
    assign lflt = 0;
`endif
    wire[ND-1:0]shareflt;wire[ND-1:0]sharetxv,sharerxv;wire[ND*1043-1:0]sharetx,sharerx;
    wire [ND*20-1:0] xflt;            // 10 CDC channels x {w, r}
    wire [ND*5-1:0]  cabort;          // codec aborts: P, R, S0, S1, S2
    wire [ND*40-1:0] ccause;

    integer bad = 0, words_out = 0, errs = 0, done_n = 0, extra = 0, total_out = 0, endc = 0, mi, cmd_bad = 0;
    integer pr_overlap = 0;           // cycles with UCIe P and R frames on the same die at once (PHY capacity note)
    integer first_up = -1, first_dp = -1, first_sx = -1, first_sr = -1;
    genvar g, j;
    generate
        for (g = 0; g < ND; g = g + 1) begin : g_die
            localparam integer P = g / 2, D = g % 2;
`ifdef OT_TP8S_WAVEFRONT
            // die g rst_n deasserts at WF_D0 + skew; with the decision-13c die START pin (+WF_SPIN = its cycle, 0 = tied high =
            // plain wavefront) the run relays ride the reset relay sites, so every partition releases at max(rst, S) + offset
            wire [31:0] wf_rst = WF_D0 + ((5 * g + 3) % 8) * WF_SKEW;
            wire [31:0] wf_t0 = (wf_rst > WF_SPIN) ? wf_rst : WF_SPIN;
            // registered taps (the bind's ot_dp_rrelay reset relays): each goes high on the edge that makes cyc = t0 + release
            reg wf_iss = 0, wf_core = 0, wf_n = 0, wf_s = 0, wf_ucie = 0, wf_ft = 0; reg [2:0] wf_ser = 0;
            always @(posedge clk) begin
                wf_iss <= cyc + 1 >= wf_t0 + WF_ISS; wf_core <= cyc + 1 >= wf_t0 + WF_CORE; wf_n <= cyc + 1 >= wf_t0 + WF_N;
                wf_s <= cyc + 1 >= wf_t0 + WF_S; wf_ucie <= cyc + 1 >= wf_t0 + WF_UCIE; wf_ft <= cyc + 1 >= wf_t0 + WF_FT;
                // hard SerDes PHY parts have no start pin: raw reset only (CLOCK-RESET hard_parts_raw_reset)
                wf_ser <= {cyc + 1 >= wf_rst + WF_SER2, cyc + 1 >= wf_rst + WF_SER1, cyc + 1 >= wf_rst + WF_SER0};
            end
`else
            wire wf_iss = rst_n, wf_ucie = rst_n;
            wire [2:0] wf_ser = {3{rst_n}};
`endif
            // ---------------- issuer ----------------
`ifdef OT_TP8S_SEQSU
            // Actual sequencer collective face (qfd_seq_su_collective_calendar, as instantiated by qfd_seq_su_static /
            // _gateway): the stage program arrives on the sequencer's decoded host word dh (PW window 944..960, start,
            // token, position) and the die binds coll_cmd exactly as qfd_native_compute_join: v=[49], tag=[48:17]
            // ({token 18, position 8, tag 6}), mode=[16], words=[15:0].  dh is the declared boundary stimulus.
            wire [186:0] dh;
            wire [49:0]  scmd;
            assign dh = {68'd0, pw_go, (10'd944 + pw_a), ((TAGBAD && pw_a == 10'd1) ? 64'd3 : pw_d), 1'b0, stage_start,
                         6'd0, (TOKMUT ? (TOKEN ^ 18'd1) : TOKEN), 10'd0, POSN};
            qfd_seq_su_collective_calendar u_seqc (.ck(clk), .rsi(wf_iss), .dh(dh), .cmd_free(cfree[g]), .cmd(scmd),
                .cfg_ready(iact[g]), .fault(ifl[g]));
            assign icv[g] = scmd[49]; assign itag[g*TAGW +: TAGW] = scmd[48:17];
            assign imode[g] = scmd[16]; assign iwords[g*16 +: 16] = scmd[15:0];
            assign idone[g] = 1'b0;
`else
            ot_coll_cmd_issue #(.DEPTH(ISSUE_DEPTH), .BASE(0)) u_iss (.clk(clk), .rst_n(wf_iss), .pw_v(pw_go), .pw_addr(pw_a),
                .pw_data(pw_d), .start(stage_start), .cmd_free(cfree[g]), .cmd_v(icv[g]), .cmd_mode(imode[g]),
                .cmd_words(iwords[g*16 +: 16]), .cmd_tag(itag[g*TAGW +: TAGW]), .active(iact[g]), .done(idone[g]),
                .fault(ifl[g]));
`endif
`ifdef OT_TP8S_PARENT
`ifdef OT_RANK_BUMP
            wire [2:0] rk_q; wire [2:0] rk_pad={D[0],P[1:0]};   // package level at the die's rank pads
            tb_rank_bumps u_rank(.clk(clk),.pad(rk_pad),.rank_q(rk_q));
`endif
            wire[54:0]fck;
            for(genvar cf=0;cf<5;cf=cf+1)begin:g_faceclocks
              assign fck[cf*11+:11]={{5{lck}},clk,lck,lck,clk,lck,clk};
            end
            wire[5*597-1:0]prpack,ptpack;
            wire[4:0]prv,ptv;
            assign prv={srxv[g*3+:3],rrxv[g],prxv[g]};
            assign prpack={srx[g*3*FP+:3*FP],32'd0,rrx[g*FR+:FR],prx[g*FP+:FP]};
            assign {stxv[g*3+:3],rtxv[g],ptxv[g]}=ptv;
            assign stx[g*3*FP+:3*FP]=ptpack[2*597+:3*597];
            assign rtx[g*FR+:FR]=ptpack[597+:FR];assign ptx[g*FP+:FP]=ptpack[0+:FP];
`ifdef OT_TP8S_PRODUCTION_WRAPPER
            assign ptv[1:0]=u_parent.u_io.phy_tx_valid[1:0];
            assign ptpack[0+:1194]=u_parent.u_io.phy_tx[0+:1194];
            qfd_collective_static_io_production #(.PU(PU),.PS(PS),.LU(LATU),.LS(LATS),.RU(RU),.RS0(RS0),.RS1(RS1),.RS2(RS2),.TOK_REG(TOKREG),.LX0(LX0),.LX1(LX1),.LX2(LX2))u_parent(
`else
            qfd_collective_static_io #(.PU(PU),.PS(PS),.LU(LATU),.LS(LATS),.RU(RU),.RS0(RS0),.RS1(RS1),.RS2(RS2),.SHARED_UCIE(SHARED),.SIX_FIVE(SIXFIVE),.TOK_REG(TOKREG),.LX0(LX0),.LX1(LX1),.LX2(LX2))u_parent(
`endif
              .clk(clk),.clk_pfold0(clk),.clk_pfold1(clk),.clk_pfold2(clk),.clk_pfold3(clk),
              .clk_xfold0(clk),.clk_xfold1(clk),.clk_xfold2(clk),.clk_xfold3(clk),
              .clk_pring0(clk),.clk_pring1(clk),.clk_sring0(clk),.clk_sring1(clk),.clk_sring2(clk),.clk_sring3(clk),.clk_sring4(clk),.clk_rring0(clk),.clk_rring1(clk),
              .rst_n(rst_n),
`ifdef OT_RANK_BUMP
              .pkg_s(rk_q[1:0]),.die_ps(rk_q[2]),
`else
              .pkg_s(P[1:0]),.die_ps(D[0]),
`endif
              .cmd_v(icv[g]),.cmd_mode(imode[g]),.cmd_words(iwords[g*16+:16]),.cmd_tag(itag[g*TAGW+:TAGW]),
              .in_valid(iv[g]),.in_data(id[g*FW+:FW]),.in_last(il[g]),.in_mode(im[g]),.in_tag(it[g*TAGW+:TAGW]),
              .out_valid(ov[g]),.out_data(od[g*FW+:FW]),.out_last(ol[g]),.out_rank(orank[g*3+:3]),.out_err(oe[g]),
              .fault(flt[g]),.fault_code(fc[g*5+:5]),.cmd_free(cfree[g]),
              .face_ck(fck),.relay_ck({((2*(2*RU+RS0+RS1+RS2)>0)?2*(2*RU+RS0+RS1+RS2):1){clk}}),
`ifdef OT_TP8S_PRODUCTION_WRAPPER
              .ucie_up(1'b1),.serdes_up(3'b111),.serdes_rx_valid(prv[4:2]),.serdes_rx(prpack[2*597+:3*597]),
              .serdes_tx_valid(ptv[4:2]),.serdes_tx(ptpack[2*597+:3*597]),
`else
              .phy_up(5'b11111),.phy_rx_valid(prv),.phy_rx(prpack),.phy_tx_valid(ptv),.phy_tx(ptpack),
`endif
              .gearbox_core_ck(clk),.fdi_rx_ck(fdi_ck),.blk_ck({2{blk_ck}}),.fdi_ck(fdi_ck),.shared_rx_valid(sharerxv[g]),.shared_rx(sharerx[g*1043+:1043]),.shared_tx_valid(sharetxv[g]),.shared_tx(sharetx[g*1043+:1043]),.shared_fault(shareflt[g]),
              .transport_cdc_fault(xflt[g*20+:20]),.transport_abort(cabort[g*5+:5]),.transport_fault_cause(ccause[g*40+:40]));
            // Read-only source observations used by the existing latency meter.
`ifdef OT_TP8S_PRODUCTION_WRAPPER
            assign upv[g]=u_parent.u_io.up_valid;assign dpv[g]=u_parent.u_io.dp_valid;
`ifdef OT_TP8S_WAVEFRONT
            // per-partition reset of the production parent's leaves (the parent has one rst_n port; the bound top gives
            // each partition its own wavefront tap).  The parent's rst_n has no other load (u_io's five face kinds,
            // relays, share, gearbox and the collective are all re-driven here).
            initial begin
                force u_parent.u_io.u_collective.rst_n = wf_core;
                force u_parent.u_io.g_face[0].u_face.rst_n = wf_core;
                force u_parent.u_io.g_face[1].u_face.rst_n = wf_core;
                force u_parent.u_io.g_face[2].u_face.rst_n = wf_n;
                force u_parent.u_io.g_face[3].u_face.rst_n = wf_s;
                force u_parent.u_io.g_face[4].u_face.rst_n = wf_s;
                force u_parent.u_io.u_shared.rst_n = wf_ucie;
                force u_parent.u_io.g_six_five.u_gearbox.rst_n = wf_ucie;
            end
            if (RS0 > 0) begin : g_wf_r0
                initial begin force u_parent.u_io.g_face[2].g_relay.u_txrelay.rst_n = wf_ft;
                               force u_parent.u_io.g_face[2].g_relay.u_rxrelay.rst_n = wf_ft; end
            end
            if (RS1 > 0) begin : g_wf_r1
                initial begin force u_parent.u_io.g_face[3].g_relay.u_txrelay.rst_n = wf_ft;
                               force u_parent.u_io.g_face[3].g_relay.u_rxrelay.rst_n = wf_ft; end
            end
            if (RS2 > 0) begin : g_wf_r2
                initial begin force u_parent.u_io.g_face[4].g_relay.u_txrelay.rst_n = wf_ft;
                               force u_parent.u_io.g_face[4].g_relay.u_rxrelay.rst_n = wf_ft; end
            end
            if (RU > 0) begin : g_wf_ru
                initial $fatal(1, "OT_TP8S_WAVEFRONT: UCIe relays (RU>0) have no partition map");
            end
            // release witness: the cycle each FORCED leaf reset port is first seen high (sampled at posedge, = t0 + release
            // when the leaf is held through its published release); any other value is WF_BAD
            integer wr_core = -1, wr_f0 = -1, wr_f1 = -1, wr_n = -1, wr_f3 = -1, wr_s = -1, wr_sh = -1, wr_gb = -1, wr_ft = -1, wr_iss = -1;
            always @(posedge clk) begin
                if (wr_core < 0 && u_parent.u_io.u_collective.rst_n) wr_core = cyc;
                if (wr_f0 < 0 && u_parent.u_io.g_face[0].u_face.rst_n) wr_f0 = cyc;
                if (wr_f1 < 0 && u_parent.u_io.g_face[1].u_face.rst_n) wr_f1 = cyc;
                if (wr_n < 0 && u_parent.u_io.g_face[2].u_face.rst_n) wr_n = cyc;
                if (wr_f3 < 0 && u_parent.u_io.g_face[3].u_face.rst_n) wr_f3 = cyc;
                if (wr_s < 0 && u_parent.u_io.g_face[4].u_face.rst_n) wr_s = cyc;
                if (wr_sh < 0 && u_parent.u_io.u_shared.rst_n) wr_sh = cyc;
                if (wr_gb < 0 && u_parent.u_io.g_six_five.u_gearbox.rst_n) wr_gb = cyc;
                if (wr_ft < 0 && u_parent.u_io.g_face[4].g_relay.u_rxrelay.rst_n) wr_ft = cyc;
                if (wr_iss < 0 && wf_iss) wr_iss = cyc;
                if (cyc == START && !(wf_core && wf_n && wf_s && wf_ucie && wf_ft && (&wf_ser) && wf_iss))
                    $display("WF_START_BEFORE_RELEASE die=%0d start=%0d t0=%0d", g, START, wf_t0);
                if (rst_n && cyc == endc) begin
                    $display("WF_RISE die=%0d t0=%0d core=%0d f0=%0d f1=%0d n=%0d f3=%0d s=%0d share=%0d gearbox=%0d ft=%0d iss=%0d (rel to t0)",
                             g, wf_t0, wr_core - wf_t0, wr_f0 - wf_t0, wr_f1 - wf_t0, wr_n - wf_t0, wr_f3 - wf_t0, wr_s - wf_t0,
                             wr_sh - wf_t0, wr_gb - wf_t0, wr_ft - wf_t0, wr_iss - wf_t0);
                    if (wr_core != wf_t0 + WF_CORE || wr_f0 != wr_core || wr_f1 != wr_core || wr_n != wf_t0 + WF_N ||
                        wr_f3 != wf_t0 + WF_S || wr_s != wf_t0 + WF_S || wr_sh != wf_t0 + WF_UCIE || wr_gb != wf_t0 + WF_UCIE ||
                        wr_ft != wf_t0 + WF_FT || wr_iss != wf_t0 + WF_ISS)
                        $display("WF_BAD die=%0d forced reset ports did not release at the published cycles", g);
                end
            end
`endif
            assign sxv[g*3+:3]={u_parent.u_io.sx2_valid,u_parent.u_io.sx1_valid,u_parent.u_io.sx0_valid};
            assign srv[g*3+:3]={u_parent.u_io.sr2_valid,u_parent.u_io.sr1_valid,u_parent.u_io.sr0_valid};
`else
            assign upv[g]=u_parent.up_valid;assign dpv[g]=u_parent.dp_valid;
            assign sxv[g*3+:3]={u_parent.sx2_valid,u_parent.sx1_valid,u_parent.sx0_valid};
            assign srv[g*3+:3]={u_parent.sr2_valid,u_parent.sr1_valid,u_parent.sr0_valid};
`endif
`else
`ifdef OT_TP8S_WAVEFRONT
            initial $fatal(1, "OT_TP8S_WAVEFRONT needs the production parent (--six-five)");
`endif
            assign shareflt[g]=0;
            // ---------------- collective ----------------
`ifdef OT_TP8S_QFD
            qfd_io_collective_static u_die (       // the die-name master (LU / LS by +define)
                .clk(clk), .clk_pfold0(clk), .clk_pfold1(clk), .clk_pfold2(clk), .clk_pfold3(clk),
                .clk_xfold0(clk), .clk_xfold1(clk), .clk_xfold2(clk), .clk_xfold3(clk),
                .clk_pring0(clk),.clk_pring1(clk),.clk_sring0(clk),.clk_sring1(clk),.clk_sring2(clk),.clk_sring3(clk),.clk_sring4(clk),.clk_rring0(clk),.clk_rring1(clk),
                .rst_n(rst_n), .rst_pfold0(rst_n), .rst_pfold1(rst_n), .rst_pfold2(rst_n), .rst_pfold3(rst_n), .rst_xfold0(rst_n), .rst_xfold1(rst_n), .rst_xfold2(rst_n), .rst_xfold3(rst_n), .pkg_s(P[1:0]), .die_ps(D[0]),
                .cmd_v(icv[g]), .cmd_mode(imode[g]), .cmd_words(iwords[g*16 +: 16]), .cmd_tag(itag[g*TAGW +: TAGW]),
                .in_valid(iv[g]), .in_data(id[g*FW +: FW]), .in_last(il[g]), .in_mode(im[g]), .in_tag(it[g*TAGW +: TAGW]),
                .up_valid(upv[g]), .up_rec(uprec[g*PW +: PW]), .dp_valid(dpv[g]), .dp_rec(dprec[g*PW +: PW]),
                .ur_valid(urv[g]), .ur_rec(urrec[g*RW +: RW]), .dr_valid(drv[g]), .dr_rec(drrec[g*RW +: RW]),
                .sx0_valid(sxv[g*3]), .sx1_valid(sxv[g*3 + 1]), .sx2_valid(sxv[g*3 + 2]),
                .sx0_rec(sxrec[(g*3)*PW +: PW]), .sx1_rec(sxrec[(g*3 + 1)*PW +: PW]), .sx2_rec(sxrec[(g*3 + 2)*PW +: PW]),
                .sr0_valid(srv[g*3]), .sr1_valid(srv[g*3 + 1]), .sr2_valid(srv[g*3 + 2]),
                .sr0_rec(srrec[(g*3)*PW +: PW]), .sr1_rec(srrec[(g*3 + 1)*PW +: PW]), .sr2_rec(srrec[(g*3 + 2)*PW +: PW]),
                .out_valid(ov[g]), .out_data(od[g*FW +: FW]), .out_last(ol[g]), .out_rank(orank[g*3 +: 3]),
                .out_err(oe[g]), .fault(flt[g]), .fault_code(fc[g*5 +: 5]),
                .up_slot(ups[g]), .ur_peer_slot(urps[g]), .cmd_free(cfree[g]),
                .sx0_peer_slot(sxps[g*3]), .sx1_peer_slot(sxps[g*3 + 1]), .sx2_peer_slot(sxps[g*3 + 2]));
`else
            ot_coll_tp8_static #(.LU(LATU), .LS(LATS)) u_die (
                .clk_mem({9{clk}}),.clk(clk), .clk_pfold({4{clk}}), .clk_xfold({4{clk}}),
                .rst_n(rst_n), .pkg_s(P[1:0]), .die_ps(D[0]),
                .cmd_v(icv[g]), .cmd_mode(imode[g]), .cmd_words(iwords[g*16 +: 16]), .cmd_tag(itag[g*TAGW +: TAGW]),
                .in_valid(iv[g]), .in_data(id[g*FW +: FW]), .in_last(il[g]), .in_mode(im[g]), .in_tag(it[g*TAGW +: TAGW]),
                .up_valid(upv[g]), .up_rec(uprec[g*PW +: PW]), .dp_valid(dpv[g]), .dp_rec(dprec[g*PW +: PW]),
                .ur_valid(urv[g]), .ur_rec(urrec[g*RW +: RW]), .dr_valid(drv[g]), .dr_rec(drrec[g*RW +: RW]),
                .sx_valid(sxv[g*3 +: 3]), .sx_rec(sxrec[g*3*PW +: 3*PW]), .sr_valid(srv[g*3 +: 3]),
                .sr_rec(srrec[g*3*PW +: 3*PW]),
                .out_valid(ov[g]), .out_data(od[g*FW +: FW]), .out_last(ol[g]), .out_rank(orank[g*3 +: 3]),
                .out_err(oe[g]), .fault(flt[g]), .fault_code(fc[g*5 +: 5]),
                .up_slot(ups[g]), .ur_peer_slot(urps[g]), .cmd_free(cfree[g]),
                .sx_peer_slot(sxps[g*3 +: 3]));
`endif
            // Production transport parent, five independent physical channels.
            for(j=0;j<5;j=j+1)begin:g_face
                localparam integer W=(j==1)?514:546;
                localparam integer PYW=W+51;
                wire ts=(j==0)?ups[g]:(j==1)?urv[g]:sxv[g*3];
                wire ps=(j==0)?ups[g]:(j==1)?urps[g]:sxps[g*3+j-2];
                wire tv=(j==0)?upv[g]:(j==1)?urv[g]:sxv[g*3+j-2];
                wire[W-1:0]td;wire[W-1:0]rd;wire rv;
                wire pv,ptv;wire[PYW-1:0]pr,pt;
                if(j==0)begin
                    assign td=uprec[g*PW+:PW];assign pv=prxv[g];assign pr=prx[g*FP+:FP];
                    assign ptxv[g]=ptv;assign ptx[g*FP+:FP]=pt;
                    assign dpv[g]=rv;assign dprec[g*PW+:PW]=rd;
                end else if(j==1)begin
                    assign td=urrec[g*RW+:RW];assign pv=rrxv[g];assign pr=rrx[g*FR+:FR];
                    assign rtxv[g]=ptv;assign rtx[g*FR+:FR]=pt;
                    assign drv[g]=rv;assign drrec[g*RW+:RW]=rd;
                end else begin
                    assign td=sxrec[(g*3+j-2)*PW+:PW];assign pv=srxv[g*3+j-2];assign pr=srx[(g*3+j-2)*FP+:FP];
                    assign stxv[g*3+j-2]=ptv;assign stx[(g*3+j-2)*FP+:FP]=pt;
                    assign srv[g*3+j-2]=rv;assign srrec[(g*3+j-2)*PW+:PW]=rd;
                end
                qfd_coll_static_face #(.FW(W),.PHY(j<2?PU:PS),.L(j<2?LATU:LATS),.KC(KC),.KW(KW))u_face(
                    .cal_ck(clk),.cal_lck(lck),.tx_wck(clk),.tx_rck(lck),.rx_wck(lck),.rx_rck(clk),.codec_ck({5{lck}}),
                    .rst_n(rst_n),.tx_slot(ts),.peer_slot(ps),.tx_valid(tv),.tx_data(td),.rx_valid(rv),.rx_data(rd),
                    .phy_up(1'b1),.phy_rx_valid(pv),.phy_rx(pr),.phy_tx_valid(ptv),.phy_tx(pt),
                    .cdc_fault(xflt[g*20+j*4+:4]),.epoch_abort(cabort[g*5+j]),.fault_cause(ccause[g*40+j*8+:8]));
            end
`endif
            // ---------------- PHY models (link domain, fixed latency) ----------------
            if(SHARED)begin:g_one_ucie
            tb_phy_pipe #(.W(1043),.L((SIXFIVE?4:PU)+XU))u_phy(.clk(SIXFIVE?fdi_ck:lck),.rst_n(wf_ucie),.v_in(sharetxv[g]),.d_in(sharetx[g*1043+:1043]),.flip(1'b0),.v_out(sharerxv[g^1]),.d_out(sharerx[(g^1)*1043+:1043]));
            assign prxv[g]=0;assign rrxv[g]=0;assign prx[g*FP+:FP]=0;assign rrx[g*FR+:FR]=0;
            end else begin:g_dual_diagnostic
            tb_phy_pipe #(.W(FP), .L(PU + XU)) u_pp (.clk(lck), .rst_n(rst_n), .v_in(ptxv[g]), .d_in(ptx[g*FP +: FP]),
                .flip(1'b0), .v_out(prxv[g ^ 1]), .d_out(prx[(g ^ 1)*FP +: FP]));
            tb_phy_pipe #(.W(FR), .L(PU + XU)) u_rp (.clk(lck), .rst_n(rst_n), .v_in(rtxv[g]), .d_in(rtx[g*FR +: FR]),
                .flip(1'b0), .v_out(rrxv[g ^ 1]), .d_out(rrx[(g ^ 1)*FR +: FR]));
            end
            for (j = 0; j < 3; j = j + 1) begin : g_sp
                localparam integer Q = (P + 1 + j) % 4, R2 = 2 * Q + D, J2 = (P - Q + 7) % 4;
                // CORRUPT: flip one bit of die 6's port-0 frame number CORRUPT (a CRC must catch it)
                integer nf = 0;
                always @(posedge lck) if (stxv[g*3 + j]) nf <= nf + 1;
                localparam integer ETJ = (j == 0) ? ET0 : (j == 1) ? ET1 : ET2;
                localparam integer ERJ = (J2 == 0) ? ER0 : (J2 == 1) ? ER1 : ER2;
`ifdef OT_TP8S_REAL_LANES
                localparam integer NTJ = (j == 0) ? NT0 : (j == 1) ? NT1 : NT2, NTVJ = (j == 0) ? NTV0 : (j == 1) ? NTV1 : NTV2;
                localparam integer KTJ = (j == 0) ? KT0 : (j == 1) ? KT1 : KT2, KTVJ = (j == 0) ? KTV0 : (j == 1) ? KTV1 : KTV2;
                localparam integer NRJ = (J2 == 0) ? NR0 : (J2 == 1) ? NR1 : NR2, NRVJ = (J2 == 0) ? NRV0 : (J2 == 1) ? NRV1 : NRV2;
                localparam integer KRJ = (J2 == 0) ? KR0 : (J2 == 1) ? KR1 : KR2, KRVJ = (J2 == 0) ? KRV0 : (J2 == 1) ? KRV1 : KRV2;
                wire [FP-1:0] ltd, lrd; wire ltv, lrv;
                // TX lanes on die g (io_collective root clk -> io_serdes_j root lck); RX lanes on die R2 (lck -> clk)
                tb_fwd_lane #(.W(FP), .N(NTJ), .K(KTJ)) u_ltd (.cks(clk), .ens(rst_n), .ckd(lck), .rsd(rst_n),
                    .i(stx[(g*3 + j)*FP +: FP]), .o(ltd), .fault(lflt[g*12 + j*4 + 0]));
                tb_fwd_lane #(.W(1), .N(NTVJ), .K(KTVJ)) u_ltv (.cks(clk), .ens(rst_n), .ckd(lck), .rsd(rst_n),
                    .i(stxv[g*3 + j]), .o(ltv), .fault(lflt[g*12 + j*4 + 1]));
                wire [FP-1:0] pd; wire pv_;
                tb_phy_pipe #(.W(FP), .L(PS + XS)) u_sp (.clk(lck), .rst_n(rst_n), .v_in(ltv),
                    .d_in(ltd), .flip(g == 6 && j == 0 && CORRUPT >= 0 && nf == CORRUPT), .v_out(pv_), .d_out(pd));
                tb_fwd_lane #(.W(FP), .N(NRJ), .K(KRJ)) u_lrd (.cks(lck), .ens(rst_n), .ckd(clk), .rsd(rst_n),
                    .i(pd), .o(srx[(R2*3 + J2)*FP +: FP]), .fault(lflt[R2*12 + J2*4 + 2]));
                tb_fwd_lane #(.W(1), .N(NRVJ), .K(KRVJ)) u_lrv (.cks(lck), .ens(rst_n), .ckd(clk), .rsd(rst_n),
                    .i(pv_), .o(srxv[R2*3 + J2]), .fault(lflt[R2*12 + J2*4 + 3]));
                // measured lane latency (die 0 only): first valid frame in -> out, TX and RX
                integer c_ti = -1, c_to = -1, c_ri = -1, c_ro = -1;
                always @(posedge clk) begin
                    if (c_ti < 0 && stxv[g*3 + j]) c_ti = cyc;
                    if (c_to < 0 && ltv) c_to = cyc;
                    if (c_ri < 0 && pv_) c_ri = cyc;
                    if (c_ro < 0 && srxv[R2*3 + J2]) c_ro = cyc;
                end
                if (g == 0) begin : g_meas
                    always @(posedge clk) if (rst_n && cyc == endc)
                        $display("TP8SL_LANE die0 port%0d tx N %0d/%0d K %0d/%0d meas %0d | rx(die%0d port%0d) N %0d/%0d K %0d/%0d meas %0d",
                                 j, NTJ, NTVJ, KTJ, KTVJ, c_to - c_ti, R2, J2, NRJ, NRVJ, KRJ, KRVJ, c_ro - c_ri);
                end
`else
                tb_phy_pipe #(.W(FP), .L(PS + XS + ETJ + ERJ), .LV((j == 2) ? EV2 : 0)) u_sp (.clk(lck), .rst_n(wf_ser[j]), .v_in(stxv[g*3 + j]),
                    .d_in(stx[(g*3 + j)*FP +: FP]), .flip(g == 6 && j == 0 && CORRUPT >= 0 && nf == CORRUPT),
                    .v_out(srxv[R2*3 + J2]), .d_out(srx[(R2*3 + J2)*FP +: FP]));
`endif
            end
            always @(posedge lck) if (ptxv[g] && rtxv[g]) pr_overlap = pr_overlap + 1;
            // ---------------- producer at its compiled slots ----------------
            integer pm = 0, pw = 0;
            reg [31:0] slot_c;
            always @(*) slot_c = `C_CMD(pm) + 1 + (`C_MODE(pm) ? 8 * pw : pw);
            wire fire = rst_n && pm < NMSG && cyc == slot_c;
            always @(posedge clk) if (fire) begin
                if (pw == `C_W(pm) - 1) begin pw <= 0; pm <= pm + 1; end else pw <= pw + 1;
            end
            assign iv[g] = fire && !(DROP == pm && g == 5 && pw == 1);
            assign id[g*FW +: FW] = part[`C_PB(pm) + g*`C_W(pm) + pw];
            assign il[g] = (pw == `C_W(pm) - 1);
            assign im[g] = `C_MODE(pm);
            assign it[g*TAGW +: TAGW] = TAGBASE | pm;
            // ---------------- issuer timing check: command at its compiled cycle with the compiled fields ----------
            integer cm = 0;
            always @(posedge clk) if (rst_n) begin
                if (icv[g]) begin
                    if (cm >= NMSG || cyc != `C_ISS(cm) || imode[g] != `C_MODE(cm) || iwords[g*16 +: 16] != `C_W(cm) ||
                        itag[g*TAGW +: TAGW] != (TAGBASE | cm)) begin
                        cmd_bad = cmd_bad + 1;
                        if (cmd_bad < 5) $display("CMD die=%0d cyc=%0d msg=%0d", g, cyc, cm);
                    end
                    cm <= cm + 1;
                end else if (cm < NMSG && cyc == `C_ISS(cm)) begin
                    cmd_bad = cmd_bad + 1;
                    if (cmd_bad < 5) $display("CMD_MISSING die=%0d cyc=%0d msg=%0d", g, cyc, cm);
                end
            end
            // ---------------- output checker (exact compiled cycle) ----------------
            integer rm, rk, per, rg, mm, nout = 0;
            reg [FW-1:0] exp;
            always @(posedge clk) if (ov[g]) begin
                rm = -1;
                for (mm = 0; mm < NMSG; mm = mm + 1) begin
                    per = `C_MODE(mm) ? ND * `C_W(mm) : `C_W(mm);
                    if (cyc >= `C_OUT(mm) && cyc < `C_OUT(mm) + per) rm = mm;
                end
                if (rm < 0) begin
                    extra = extra + 1;
                    if (extra < 5) $display("EXTRA die=%0d cyc=%0d", g, cyc);
                end else begin
                    per = `C_MODE(rm) ? ND * `C_W(rm) : `C_W(rm);
                    rk = cyc - `C_OUT(rm);
                    if (oe[g]) errs = errs + 1;
                    if (`C_MODE(rm)) begin
                        rg = rk % ND;
                        exp = part[`C_PB(rm) + (2 * (rg % 4) + rg / 4)*`C_W(rm) + rk / ND];
                        if (orank[g*3 +: 3] != rg) bad = bad + 1;
                    end else exp = sum[`C_SB(rm) + rk];
                    if (od[g*FW +: FW] !== exp) begin
                        bad = bad + 1;
                        if (bad < 5) $display("MISMATCH die=%0d msg=%0d word=%0d", g, rm, rk);
                    end
                    if (ol[g] != (rk == per - 1)) bad = bad + 1;
                    words_out = words_out + 1;
                    nout = nout + 1;
                    if (nout == total_out) done_n = done_n + 1;
                end
            end
        end
    endgenerate
    // measured link latencies (die 0 -> die 1 P; die 0 SerDes -> die 2)
    always @(posedge clk) begin
        if (first_up < 0 && upv[0]) first_up = cyc;
        if (first_dp < 0 && dpv[1]) first_dp = cyc;
        if (first_sx < 0 && sxv[0]) first_sx = cyc;
        if (first_sr < 0 && |srv[8:6]) first_sr = cyc;      // die 2 = package 1 die 0 (die 0's SerDes peer)
    end

    initial begin
        if (!$value$plusargs("VEC=%s", dir)) dir = ".";
        if (!$value$plusargs("NMSG=%d", NMSG)) NMSG = 1;
        if (!$value$plusargs("NPW=%d", NPW)) NPW = 0;
        if (!$value$plusargs("START=%d", START)) START = 40;
        if (!$value$plusargs("PW0=%d", PW0)) PW0 = 20;
`ifdef OT_TP8S_WAVEFRONT
        WF_D0 = 15;   // = the cycle the tb's rst_n (rcnt == F) deasserts
        if (!$value$plusargs("WF_SKEW=%d", WF_SKEW)) WF_SKEW = 0;
        if (!$value$plusargs("WF_SPIN=%d", WF_SPIN)) WF_SPIN = 0;
        if (!$value$plusargs("WF_ISS=%d", WF_ISS)) WF_ISS = 0;
        if (!$value$plusargs("WF_CORE=%d", WF_CORE)) WF_CORE = 0;
        if (!$value$plusargs("WF_N=%d", WF_N)) WF_N = 0;
        if (!$value$plusargs("WF_S=%d", WF_S)) WF_S = 0;
        if (!$value$plusargs("WF_UCIE=%d", WF_UCIE)) WF_UCIE = 0;
        if (!$value$plusargs("WF_FT=%d", WF_FT)) WF_FT = 0;
        if (!$value$plusargs("WF_SER0=%d", WF_SER0)) WF_SER0 = 0;
        if (!$value$plusargs("WF_SER1=%d", WF_SER1)) WF_SER1 = 0;
        if (!$value$plusargs("WF_SER2=%d", WF_SER2)) WF_SER2 = 0;
        $display("TP8SL_WF spin=%0d d0=%0d skew=%0d iss=%0d core=%0d n=%0d s=%0d ucie=%0d ft=%0d ser=%0d/%0d/%0d pw0=%0d start=%0d",
                 WF_SPIN, WF_D0, WF_SKEW, WF_ISS, WF_CORE, WF_N, WF_S, WF_UCIE, WF_FT, WF_SER0, WF_SER1, WF_SER2, PW0, START);
`endif
        if (!$value$plusargs("DROP=%d", DROP)) DROP = -1;
        if (!$value$plusargs("CORRUPT=%d", CORRUPT)) CORRUPT = -1;
        if (!$value$plusargs("MAXCYC=%d", MAXCYC)) MAXCYC = 400000;
`ifdef OT_TP8S_SEQSU
        if (!$value$plusargs("TAGBAD=%d", TAGBAD)) TAGBAD = 0;
        if (!$value$plusargs("TOKMUT=%d", TOKMUT)) TOKMUT = 0;
`endif
        $readmemh({dir, "/part.hex"}, part);
        $readmemh({dir, "/sum.hex"}, sum);
        $readmemh({dir, "/cmd.hex"}, cmdv);
        $readmemh({dir, "/pw.hex"}, pwv);
        for (mi = 0; mi < NMSG; mi = mi + 1) begin
            total_out = total_out + (`C_MODE(mi) ? ND * `C_W(mi) : `C_W(mi));
            if (`C_OUT(mi) + (`C_MODE(mi) ? ND * `C_W(mi) : `C_W(mi)) + 64 > endc)
                endc = `C_OUT(mi) + (`C_MODE(mi) ? ND * `C_W(mi) : `C_W(mi)) + 64;
        end
    end
    integer t; reg [7:0] need; reg [7:0] dief;
    always @(posedge clk) begin
        if (rst_n && cyc == endc) begin
            for (t = 0; t < ND; t = t + 1)
                dief[t] = (SHARED && shareflt[t]) | flt[t] | ifl[t] | (|xflt[t*20 +: 20]) | (|cabort[t*5 +: 5]) | (|lflt[t*12 +: 12]);
            $display("TP8SL dies=8 latu=%0d lats=%0d pu=%0d ps=%0d xu=%0d xs=%0d msgs=%0d drop=%0d corrupt=%0d mismatches=%0d extra=%0d out_err=%0d cmd_bad=%0d coll_fault=%b issuer_fault=%b die_fault=%b words_out=%0d meas_lu=%0d meas_ls=%0d pr_overlap=%0d issuer_done=%b",
                     LATU, LATS, PU, PS, XU, XS, NMSG, DROP, CORRUPT, bad, extra, errs, cmd_bad, flt, ifl, dief, words_out,
                     first_dp - first_up, first_sr - first_sx, pr_overlap, idone);
            for (t = 0; t < ND; t = t + 1)
                $display("DIE %0d code=%b cdc=%b abort=%b cause=%h", t, fc[t*5 +: 5], xflt[t*20 +: 20], cabort[t*5 +: 5],
                         ccause[t*40 +: 40]);
            if (DROP >= 0) begin               // die 5's missing producer word: two independent detectors on die 5 --
                // the collective's producer-slot fault and the up CDC channel's write fault (compiled slot, no observed
                // word).  NOTE: the static CDC publishes the compiled slot unconditionally and the codec's observed-valid
                // input is fed the CDC's compiled o_valid, so the peer die does not see the miss (die 5's sticky fault
                // invalidates the epoch); carrying the observation across the CDC is an open item for its owner.
                if (fc[5*5 + 2] && xflt[5*20 + 0]) $display("PASS"); else $display("FAIL");
            end else if (CORRUPT >= 0) begin   // the receiving die's SerDes codec aborts (CRC), its collective faults
                if (|dief) $display("PASS"); else $display("FAIL");
            end else if (XU != 0 || XS != 0) begin
                if (&dief) $display("PASS"); else $display("FAIL");
            end else begin
                if (bad == 0 && extra == 0 && errs == 0 && cmd_bad == 0 && dief == 0 && done_n == ND) $display("PASS");
                else $display("FAIL");
            end
            $finish;
        end
        if (cyc > MAXCYC) begin $display("TIMEOUT"); $finish; end
    end
endmodule

// PHY model: fixed-latency register pipe of the codec frame, reset like the endpoints (off-chip, modelled)
module tb_phy_pipe #(parameter integer W = 597, parameter integer L = 14, parameter integer LV = 0) (
    input wire clk, input wire rst_n, input wire v_in, input wire [W-1:0] d_in, input wire flip,
    output wire v_out, output wire [W-1:0] d_out);
    reg [L+LV-1:0] vp;
    reg [W-1:0] dm [0:L-1];          // ring: entry wp was written L edges ago
    integer wp = 0;
    always @(posedge clk) begin
        if (!rst_n) vp <= 0; else vp <= {vp[L+LV-2:0], v_in};
        dm[wp] <= d_in ^ (flip ? {{(W-1){1'b0}}, 1'b1} : {W{1'b0}});
        wp <= (wp == L - 1) ? 0 : wp + 1;
    end
    assign v_out = vp[L+LV-1];   // LV > 0: the valid lane lands LV cycles after its data (die lane skew)
    assign d_out = dm[wp];
endmodule

// Q-COLLCAL 10-18: one die lane exactly as the GEN builds it (OT_SPLIT_FWD_LANES=1, gen_relay_rtl wrappers of the same
// modules): N = 0 a wire; N = 1 the landing carries the hop-0 gate; N >= 2 hop-0 station on the source root, N - 2
// half-cycle stations on the forwarded clock, the landing (ring D 4, read on the receiving root at rc - K).  ens = the
// source's released reset (gate enable + lane epoch), rsd = the receiver's regional reset.  Zero wire delay (the window
// is the die STA's job, LANDING-CONTRACT L5); the latency is K + 1 + (R0 - G) whatever the delay inside the window.
module tb_fwd_lane #(parameter integer W = 1, parameter integer N = 0, parameter integer K = 0) (
    input wire cks, input wire ens, input wire ckd, input wire rsd, input wire [W-1:0] i, output wire [W-1:0] o, output wire fault);
    generate if (N == 0) begin : g_wire
        assign o = i; assign fault = 1'b0;
    end else if (N == 1) begin : g_one
        ot_qfd_land #(.W(W), .D(4), .FIRST(1)) u_land (.ckf(cks), .ea(ens), .i(i), .ck(ckd), .rs(rsd), .k(K[2:0]), .o(o), .fault(fault));
    end else begin : g_lane
        wire [W-1:0] b [0:N-2]; wire e [0:N-2]; wire c [0:N-2];
        ot_qfd_lane_st #(.W(W), .FIRST(1)) u_s0 (.ck(cks), .en(ens), .a(i), .b(b[0]), .eb(e[0]), .ck_o(c[0]));
        genvar s;
        for (s = 1; s < N - 1; s = s + 1) begin : g_st
            ot_qfd_lane_st #(.W(W), .FIRST(0)) u_s (.ck(c[s-1]), .en(e[s-1]), .a(b[s-1]), .b(b[s]), .eb(e[s]), .ck_o(c[s]));
        end
        ot_qfd_land #(.W(W), .D(4), .FIRST(0)) u_land (.ckf(c[N-2]), .ea(e[N-2]), .i(b[N-2]), .ck(ckd), .rs(rsd), .k(K[2:0]), .o(o), .fault(fault));
    end endgenerate
endmodule

`ifdef OT_RANK_BUMP
// coll_core rank path as bound: bump cell, five registers, collective.  Both bump modules are the source modules of qfd_link_slots.sv.
module tb_rank_bumps(input wire clk, input wire [2:0] pad, output wire [2:0] rank_q);
    wire [2:0] real_o, const_o; reg [2:0] r [0:4]; reg [7:0] mask; integer i;
    initial begin mask=8'd0; if(!$value$plusargs("RKCONST=%d",mask)) mask=8'd0; $display("RANKBUMP pad %0d constant_model %0d",pad,mask[pad]); end
    for(genvar k=0;k<3;k=k+1) begin : g
        qfd_sigbump_input u_real(.o(real_o[k]),.pad_i(pad[k]));
        qfd_sigbump u_const(.o(const_o[k]));
    end
    always @(posedge clk) begin r[0] <= mask[pad] ? const_o : real_o; for(i=1;i<5;i=i+1) r[i]<=r[i-1]; end
    assign rank_q=r[4];
endmodule
`endif
