`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81-SLICE (stream 0cm, 2026-10-17): ot_s81sl_xs = the slice x streamer (1 per slice, centre leaf, own clock root).
//
// In the DV S81 die there is no central PQ: every slice streams the FULL x vector to its own 8 frames' x chains, in the
// production stream-ROM order, as the dsfd_pq_lx STATIC_X2 frame word {x2 536 | cc 15 | x1 266 | x0 283 | v} (1,101 b).
//
//   ring all-gather beats -> [pin flops] -> x buffer (24 SRAM macros, one write port per source)
//   issuer word is_d      -> [pin flop] -> fixed per-slice delay (ring-arrival offset) -> calendar ROM reader (2 ROMs),
//                                          GO / phase -> phase ROM 0, stream ROMs (4)
//   ot_s81sl_xs_ctl (the production static PQ stream path, pruned of VM/AQ/return counting) -> stream head + bc_hr
//   x buffer reads on the production QB / IX edges -> f_bus (the production 1,634-b broadcast) -> dsfd_pq_lx (verbatim,
//   DSFD_PQ_STATIC_X2) -> output relay register -> xw_d
//
// Static schedule.  No ready, no credit, no arbitration.  Every issue time is the calendar's, shifted by the slice's
// ring-arrival offset (config, loaded through is_d; the ROM images are identical in all 16 slices).  A buffer read of a
// beat that has not arrived, a second arrival of one beat, two sources writing one beat, a BF read bank conflict and every
// calendar-contract violation set the sticky fault; none of them moves an event.
//
// ---- is_d[159:0] (issuer word; the slice xr fans it out; is_v qualifies it) ------------------------------------------
//   [92:0]    f_iss, dsfd_sp_pq_n order {f_fault, fmt 2, ops 19, obase 19, xps 19, xbase 19, np 3, ph 10, go}.
//             fmt/ops/obase/xps/xbase configure the return write-back (ot_s81sl_cap): not used here.
//   [93]      calendar prime          [94] calendar stage start
//   [106:95]  calendar base (12)      [119:107] calendar length (13)
//   [120]     gather window open: [121] family (0 q, 1 BF16), [122] buffer parity.  Clears that (family, parity)'s
//             arrival table and directs the family's following arrivals to that parity.
//   [123]     load the ring-arrival offset [131:124] (applied at the pin, NOT delayed; only with the delay line empty)
//   [159:132] reserved, must be 0
// Every field except the offset load passes the fixed delay line: it acts OFF + 2 edges after the is_d pin edge.
//
// ---- gathered beats (up to three a cycle; each beat index arrives exactly once) --------------------------------------
//   source k = 0 own leaf, 1 from W, 2 from E: g_v[k], g_fam[k] (0 q, 1 BF16), g_idx[7k +: 7] (global beat, 64 elements),
//   g_d[1024k +: 1024]: q family {e1 10, q1 256, e0 10, q0 256} in [531:0] (blocks 2 idx, 2 idx + 1); BF16 family
//   element 64 idx + l at [16 l +: 16].
//
// ---- x buffer: 3 sources x 8 ot_sram_1r1w_128x256_m1_r2c2 (one write port per source; nothing is arbitrated) --------
//   Macro m of every source bank holds, for buffer parity p (row bit 6):
//     BF16 rows {p, u} (u < 40, 128-element unit): lanes L = 0..15 of the skewed column b = (m - u) mod 8, i.e.
//          elements 128 u + 8 L + b at [16 L +: 16]; beat 2u fills lanes 0..7 (low half), beat 2u+1 lanes 8..15.
//          One beat writes all 8 macros once (masked half rows).  A BF stream word reads unit u_k of group k from
//          macro (b + u_k) mod 8: four groups read four different macros when their units differ mod 8 (true for
//          every BF word of all 72 production stage images; a violation is a fault -- compiler rule).
//     q rows {p, 40 + 2 (beat >> 3) + beat[1]}: macro {beat[2], h, beat[0]} holds block 2 beat + h (256 b of FP8).
//          One beat writes 2 macros; q0 (beat[2] = 0) and q1 (beat[2] = 1) always read two different macros.
//   Block exponents: one flop array [2 x 192] x 10 (three write ports, two read ports, indexed by the production QB
//   index par * 192 + block).  Arrival tables (valid + source per family, parity, beat): flops.
//   Reads occur on the production QB / IX edges (stream head + 1: index registers; + 2: macro read; + 3: output
//   register), so the x fields join bc_hr exactly where the production QB / IX outputs join it.
// ---- latency (measured, tools/s81_slice/xs_bench.sh) ------------------------------------------------------------------
//   frame word = production lane word + OFF - 4 (issuer pin / delay / output edges +3, no die QB-align and bc relay
//   stages -8, output relay +1).  A gathered beat may arrive at the pins on the edge its first stream head loads; its
//   first frame word leaves xw_d 5 edges after the beat's pin edge (pin, SRAM write, read, output register, lx, relay).
// ---- physical structure -----------------------------------------------------------------------------------------------
//   Kept (ot_v41_kreg) copies of every wide select: the BF write rotation per macro and half, the q / BF read-mux selects
//   per 32 / 64-b slice; 8 reset-relay regions.  OT_S81SL_XS_WCOPY (opt-in): also the write data / mask family and
//   beat-half selects, per macro and half (no cycle change).  OT_S81SL_XS_GFLOCAL (opt-in, S81-SLICE-J9 + FAM-S81-DSDV-R1,
//   wins over WCOPY): per-macro family select, 4 kept data copies and 4 kept mask copies per macro (64-b groups).
//   Floorplan: tools/ref_tile/specs_s81slice/s81sl_xs.json.
// ---------------------------------------------------------------------------------------------------------------------
// XBPIPE (lane IQ-LEPW 12-24; opt-in, default off = the logic below unchanged): register stages around the 24 x-buffer
// macros, so that no wire between the ring router, the macros and the frame-word registers has to cross the macro array in
// one cycle.  Select with the bare define OT_S81SL_XS_XBPIPE1 / OT_S81SL_XS_XBPIPE2 (or OT_S81SL_XS_XBPIPE = 1 | 2) = A:
//   A = 1  one register per macro on EVERY port bit, write and read alike (u_xb_we / wa / wd / wm, u_xb_re / ra): a read
//          and a write that met at a macro on one edge still do, so every read sees the same contents.
//   A = 2  additionally one stage per source bank: the gather beat in front of the write mux (g_xa.u_xb_sv / sf / si /
//          sd / sp) and the read ports (g_xa.u_xb_sre / sra).  The buffer parity of a beat is taken on the original
//          edge and travels with the beat (u_xb_sp): a parity change never moves a beat that is already in flight.
//   both   read data: one register at each macro (u_xb_rl), an 8:1 mux per source bank with registered selects
//          (g_xm[bank].u_xb_mb / m0 / m1), then the 3-bank OR into the existing hq0 / hq1 / bt_d registers.
//   Frame bits, exponents, read selects and fault wait the same edges: xw_v / xw_d / fault = the default form A + 2 edges
//   later.  Gather / issuer acceptance, arrival tables, exponent table and all fault rules keep their edges (no
//   back-pressure exists; one stream word and three gather beats per edge as before).
//   Mutants (negative controls): OT_S81SL_XS_MUT_XBWD (write data of macro (1, 3) one stage short), _XBWPAR (A = 2: parity
//   taken on the late edge), _XBFRAME (frame bits one stage short), _XBRA (read port of macro (2, 5) one stage short).
// Longer wires (lane XS4-RTL 12-25): A = 1 .. 6 (OT_S81SL_XS_XBPIPE1 .. 6) and OT_S81SL_XS_RDHOP1 .. 6 = H, only with XBPIPE.
//   A >= 3  A - 2 further registers per macro on every port bit, between the write mux (and the bank read stage) and the
//           macro port register (u_xp_*): the wire mux -> macro has A - 1 registers.
//   H       H further registers per macro on the read data behind u_xb_rl (u_xp_rl).
//   xw_v / xw_d / fault = the default form A + 2 + H edges later.  ot_s81sl_xs4 reads the same defines: same count, same delay.
`ifndef OT_S81SL_XS_XBPIPE
`ifdef OT_S81SL_XS_XBPIPE6
`define OT_S81SL_XS_XBPIPE 6
`elsif OT_S81SL_XS_XBPIPE5
`define OT_S81SL_XS_XBPIPE 5
`elsif OT_S81SL_XS_XBPIPE4
`define OT_S81SL_XS_XBPIPE 4
`elsif OT_S81SL_XS_XBPIPE3
`define OT_S81SL_XS_XBPIPE 3
`elsif OT_S81SL_XS_XBPIPE2
`define OT_S81SL_XS_XBPIPE 2
`elsif OT_S81SL_XS_XBPIPE1
`define OT_S81SL_XS_XBPIPE 1
`endif
`endif
`ifndef OT_S81SL_XS_RDHOP
`ifdef OT_S81SL_XS_RDHOP6
`define OT_S81SL_XS_RDHOP 6
`elsif OT_S81SL_XS_RDHOP5
`define OT_S81SL_XS_RDHOP 5
`elsif OT_S81SL_XS_RDHOP4
`define OT_S81SL_XS_RDHOP 4
`elsif OT_S81SL_XS_RDHOP3
`define OT_S81SL_XS_RDHOP 3
`elsif OT_S81SL_XS_RDHOP2
`define OT_S81SL_XS_RDHOP 2
`elsif OT_S81SL_XS_RDHOP1
`define OT_S81SL_XS_RDHOP 1
`endif
`endif
`ifdef OT_S81SL_XS_XBPIPE
`define OT_XS_FAM x_fam
`define OT_XS_U   x_idx[3:1]
`define OT_XS_H   x_idx[0]
`define OT_XS_FQ  x_fq
`define OT_XS_PB  x_pb
`define OT_XS_PQ  x_pq
`else
`define OT_XS_FAM g_fam[gs]
`define OT_XS_U   g_idx[7*gs + 1 +: 3]
`define OT_XS_H   g_idx[7*gs]
`define OT_XS_FQ  gf_q[gs]
`define OT_XS_PB  wpar_b
`define OT_XS_PQ  wpar_q
`endif
// ROM image names (INSTANCE, read from +OT_ROM_DIR) exist only in simulation; the hard macro has no parameters.
`ifdef SYNTHESIS
`define OT_S81SL_XS_ROM(n) ot_rom_4096x72_m8
`else
`define OT_S81SL_XS_ROM(n) ot_rom_4096x72_m8 #(.INSTANCE(INSTANCE == "" ? n : {INSTANCE, ".", n}))
`endif
`ifdef OT_S81SL_XS_XBPIPE
// N kept register stages (N = 0: a wire); AR = 1: async reset (enables)
module ot_s81sl_xs_hop #(parameter integer W = 1, parameter integer N = 0, parameter integer AR = 0) (
    input  wire         clk,
    input  wire         arst_n,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    wire [W-1:0] c [0:N];
    assign c[0] = d;
    genvar i;
    generate for (i = 0; i < N; i = i + 1) begin : g_st
        ot_v41_kreg #(.W(W), .AR(AR)) u_r (.clk(clk), .arst_n(arst_n), .d(c[i]), .q(c[i+1]));
    end endgenerate
    assign q = c[N];
endmodule
`endif
module ot_s81sl_xs #(parameter INSTANCE = "") (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [2:0]    g_v,
    input  wire [2:0]    g_fam,
    input  wire [20:0]   g_idx,
    input  wire [3071:0] g_d,
    input  wire          is_v,
    input  wire [159:0]  is_d,
    output wire          xw_v,
    output wire [1100:0] xw_d,
    output reg           fault
);
`ifndef DSFD_PQ_STATIC_X2
    DSFD_PQ_STATIC_X2_required_for_the_dsfd_pq_lx_static_frame_word u_missing_define ();
`endif
`ifdef OT_S81SL_XS_XBPIPE
`ifdef OT_S81SL_XS_RDHOP
    localparam integer XB_H = `OT_S81SL_XS_RDHOP;                     // read-data stages behind the macro register
    generate if (XB_H < 1 || XB_H > 6) begin : g_xh_bad
        OT_S81SL_XS_RDHOP_must_be_1_to_6 u_bad_define ();
    end endgenerate
`else
    localparam integer XB_H = 0;
`endif
    localparam integer XB_A = `OT_S81SL_XS_XBPIPE, XB_N = XB_A + 2 + XB_H;   // port stages; output edges added
    localparam integer XB_P = XB_A > 2 ? XB_A - 2 : 0;                // further port stages per macro
    localparam integer XB_S = XB_A + 1 + XB_H;                        // shared stages of the read selects
    generate if (XB_A < 1 || XB_A > 6) begin : g_xb_bad
        OT_S81SL_XS_XBPIPE_must_be_1_to_6 u_bad_define ();
    end endgenerate
`elsif OT_S81SL_XS_RDHOP
    OT_S81SL_XS_RDHOP_needs_OT_S81SL_XS_XBPIPE u_bad_define ();
`endif
    // reset relay: one region per <= ~256 reset loads (issue / gates / fault + lane / 4 arrival tables / write state)
    wire [7:0] rsv;
    ot_rst_relay #(.REGIONS(8), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rr (.clk(clk), .rst_n_in(rst_n), .rst_n(rsv));
    wire rs_i = rsv[0], rs_g = rsv[1], rs_f = rsv[2], rs_w = rsv[7];
    wire [3:0] rs_t = rsv[6:3];

    // ================================================================== pin flops
    reg [2:0] gv_q; reg [2:0] gf_q; reg [20:0] gi_q; reg [3071:0] gd_q;
    reg isv_q; reg [159:0] isd_q;
    always @(posedge clk or negedge rs_g) if (!rs_g) gv_q <= 3'd0; else gv_q <= g_v;
    always @(posedge clk or negedge rs_i) if (!rs_i) isv_q <= 1'b0; else isv_q <= is_v;
    always @(posedge clk) begin gf_q <= g_fam; gi_q <= g_idx; gd_q <= g_d; isd_q <= is_d; end

    // ================================================================== issuer: fixed per-slice delay line
    // payload {gw_par, gw_fam, gw_v, length 13, base 12, start, prime, f_fault, np 3, ph 10, go} = 45 b
    localparam integer PW = 45, ND = 8;
    wire [PW-1:0] is_pay = {isd_q[122:93], isd_q[92], isd_q[13:0]};
    reg [7:0]  off;
    reg [15:0] cyc;
    reg [PW-1:0] dq_p [0:ND-1];
    reg [15:0] dq_t [0:ND-1];
    reg [2:0]  dq_w, dq_r;
    reg [3:0]  dq_n;
    wire       dq_pop = dq_n != 0 && dq_t[dq_r] == cyc;
    // delayed issuer outputs: pulses (go, prime, start, gw_v) for one edge; fields held until the next word
    reg        o_go, o_prime, o_start, o_gw, o_gw_fam, o_gw_par, o_ff;
    reg [9:0]  o_ph; reg [2:0] o_np; reg [11:0] o_base; reg [12:0] o_len;
    reg        is_fault;
`ifdef OT_S81SL_XS_MUT_OFF
    wire [15:0] due = cyc + 16'(off) + 16'(off == 8'd0);   // mutant: the offset delay one edge short
`else
    wire [15:0] due = cyc + 16'(off) + 16'd1;
`endif
    integer kq;
    always @(posedge clk) if (isv_q) dq_p[dq_w] <= is_pay;
    always @(posedge clk) if (isv_q) dq_t[dq_w] <= due;
    always @(posedge clk or negedge rs_i) begin
        if (!rs_i) begin
            off <= 8'd0; cyc <= 16'd0; dq_w <= 3'd0; dq_r <= 3'd0; dq_n <= 4'd0; is_fault <= 1'b0;
            o_go <= 1'b0; o_prime <= 1'b0; o_start <= 1'b0; o_gw <= 1'b0; o_ff <= 1'b0;
            o_gw_fam <= 1'b0; o_gw_par <= 1'b0; o_ph <= 10'd0; o_np <= 3'd0; o_base <= 12'd0; o_len <= 13'd0;
        end else begin
            cyc <= cyc + 16'd1;
            if (isv_q && isd_q[123]) begin
                off <= isd_q[131:124];
                if (dq_n != 0) is_fault <= 1'b1;                             // offset change with words in flight
            end
            if (isv_q && (|isd_q[159:132])) is_fault <= 1'b1;
            if (isv_q && dq_n == 4'(ND) && !dq_pop) is_fault <= 1'b1;       // delay line overrun
            if (isv_q) dq_w <= dq_w + 3'd1;
            if (dq_pop) dq_r <= dq_r + 3'd1;
            dq_n <= dq_n + 4'(isv_q) - 4'(dq_pop);
            o_go <= dq_pop && dq_p[dq_r][0];
            o_prime <= dq_pop && dq_p[dq_r][15];
            o_start <= dq_pop && dq_p[dq_r][16];
            o_gw <= dq_pop && dq_p[dq_r][42];
            // each held field changes only with the word that carries it (GO holds ph / np for the phase-ROM read)
            if (dq_pop && dq_p[dq_r][0]) begin o_ph <= dq_p[dq_r][10:1]; o_np <= dq_p[dq_r][13:11]; end
            if (dq_pop) o_ff <= dq_p[dq_r][14];
            if (dq_pop && (dq_p[dq_r][15] || dq_p[dq_r][16])) begin o_base <= dq_p[dq_r][28:17]; o_len <= dq_p[dq_r][41:29]; end
            if (dq_pop && dq_p[dq_r][42]) begin o_gw_fam <= dq_p[dq_r][43]; o_gw_par <= dq_p[dq_r][44]; end
        end
    end

    // ================================================================== ROMs (images identical in every slice)
    // the production paired calendar ROM (ot_s81_pq_calendar_rom's content, flattened here: its `parameter string`
    // image names do not parse in the synthesis front end): two ot_rom_4096x72_m8 + ot_s81_pq_calendar_reader (PINREG)
    wire [74:0] cal_action;
    wire cal_active, cal_primed, cal_fault;
    wire [11:0] cal_a; wire [71:0] cal_ra, cal_rt;
    `OT_S81SL_XS_ROM("pq_calendar_action") u_cal_action (.clk(clk), .ce_in(1'b1), .addr_in(cal_a), .rd_out(cal_ra));
    `OT_S81SL_XS_ROM("pq_calendar_time") u_cal_time (.clk(clk), .ce_in(1'b1), .addr_in(cal_a), .rd_out(cal_rt));
    ot_s81_pq_calendar_reader #(.ACTION_BITS(75), .PINREG(1)) u_cal_reader (
        .ck(clk), .rst_n(rst_n), .prime(o_prime), .stage_start(o_start), .base(o_base), .length(o_len),
        .rom_addr(cal_a), .rom_action(cal_ra), .rom_time(cal_rt),
        .action(cal_action), .active(cal_active), .primed(cal_primed), .fault(cal_fault));
    wire cal_v = cal_primed || cal_active || (|cal_action);
    wire [71:0] ph_rd;
    `OT_S81SL_XS_ROM("pq_phase0") u_phase0 (.clk(clk), .ce_in(1'b1), .addr_in({1'b0, o_ph, 1'b0}),
        .rd_out(ph_rd));
    wire [11:0] sa_a; wire [3:0] sa_ce; wire [71:0] st_rd [0:3]; wire [47:0] st_sq;
    ot_s81_pq_stream_rom4_sel u_rom4 (.clk(clk), .sa(cal_action[53:40]), .a(sa_a), .ce(sa_ce),
        .rd0(st_rd[0][47:0]), .rd1(st_rd[1][47:0]), .rd2(st_rd[2][47:0]), .rd3(st_rd[3][47:0]), .sq(st_sq));
    `OT_S81SL_XS_ROM("pq_stream0") u_stream0 (.clk(clk), .ce_in(sa_ce[0]), .addr_in(sa_a), .rd_out(st_rd[0]));
    `OT_S81SL_XS_ROM("pq_stream1") u_stream1 (.clk(clk), .ce_in(sa_ce[1]), .addr_in(sa_a), .rd_out(st_rd[1]));
    `OT_S81SL_XS_ROM("pq_stream2") u_stream2 (.clk(clk), .ce_in(sa_ce[2]), .addr_in(sa_a), .rd_out(st_rd[2]));
    `OT_S81SL_XS_ROM("pq_stream3") u_stream3 (.clk(clk), .ce_in(sa_ce[3]), .addr_in(sa_a), .rd_out(st_rd[3]));

    // ================================================================== production stream path
    wire q_consume, b_consume, ctl_fault;
    wire [47:0] hw; wire [35:0] h_hi; wire [15:0] h_b0, h_b1; wire [609:0] bc_hr;
    ot_s81sl_xs_ctl u_ctl (.clk(clk), .rst_n(rst_n), .calendar_v(cal_v), .calendar_action(cal_action), .go(o_go),
        .i_ph(o_ph), .i_np(o_np), .rom_gobf(ph_rd[0]), .rom_sq(st_sq), .q_consume(q_consume), .b_consume(b_consume),
        .hw_o(hw), .h_hi_o(h_hi), .h_b0_o(h_b0), .h_b1_o(h_b1), .bc_hr_o(bc_hr), .fault(ctl_fault));

    // ================================================================== x buffer
    // ---- write side (pin flops -> macro pins: written on the edge after the pin edge) ----
    reg wpar_q, wpar_b;                       // buffer parity each family writes
    reg [95:0] tq_v [0:1]; reg [1:0] tq_s [0:1][0:95];
    reg [79:0] tb_v [0:1]; reg [1:0] tb_s [0:1][0:79];
    reg [9:0]  ex [0:383];                    // block exponents, production QB index
    reg        wr_fault;
    wire [6:0] gi [0:2];
    genvar gs, gm;
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_src
        assign gi[gs] = gi_q[7*gs +: 7];
    end endgenerate
    // per source / macro write port
    wire [255:0] mw_d [0:2][0:7];
    wire [255:0] mw_m [0:2][0:7];
    wire [6:0]   mw_a [0:2][0:7];
    wire         mw_e [0:2][0:7];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_w
`ifdef OT_S81SL_XS_XBPIPE
        // v / g / d / x_fq / x_pb / x_pq = the beat in front of the write mux; x_fam / x_idx = its family and index one edge
        // earlier (the D inputs of the kept per-macro select copies)
        wire v, x_fq, x_pb, x_pq, x_fam; wire [6:0] g, x_idx; wire [1023:0] d;
        if (XB_A >= 2) begin : g_xa
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_sv (.clk(clk), .arst_n(rs_g), .d(gv_q[gs]), .q(v));
            ot_v41_kreg #(.W(1)) u_xb_sf (.clk(clk), .arst_n(1'b1), .d(gf_q[gs]), .q(x_fq));
            ot_v41_kreg #(.W(7)) u_xb_si (.clk(clk), .arst_n(1'b1), .d(gi[gs]), .q(g));
            ot_v41_kreg #(.W(1024)) u_xb_sd (.clk(clk), .arst_n(1'b1), .d(gd_q[1024*gs +: 1024]), .q(d));
`ifdef OT_S81SL_XS_MUT_XBWPAR
            assign {x_pb, x_pq} = {wpar_b, wpar_q};                       // mutant: parity of the late edge
`else
            ot_v41_kreg #(.W(2)) u_xb_sp (.clk(clk), .arst_n(1'b1), .d({wpar_b, wpar_q}), .q({x_pb, x_pq}));
`endif
            assign x_fam = gf_q[gs]; assign x_idx = gi[gs];
        end else begin : g_xa
            assign v = gv_q[gs]; assign x_fq = gf_q[gs]; assign g = gi[gs]; assign d = gd_q[1024*gs +: 1024];
            assign x_pb = wpar_b; assign x_pq = wpar_q; assign x_fam = g_fam[gs]; assign x_idx = g_idx[7*gs +: 7];
        end
`else
        wire       v = gv_q[gs];
        wire [6:0] g = gi[gs];
        wire [1023:0] d = gd_q[1024*gs +: 1024];
`endif
        // BF16 columns: col[b] lane j = element 8 j + b of the beat
        wire [127:0] col [0:7];
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_col
            genvar j;
            for (j = 0; j < 8; j = j + 1) begin : g_j
                assign col[gm][16*j +: 16] = d[16*(8*j + gm) +: 16];
            end
        end
        wire [5:0] u = g[6:1];
        wire [5:0] qrow = 6'd40 + {1'b0, g[6:3], g[1]};
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_m
            localparam [2:0] M = gm;                       // q macro {c, h, z}
            // BF macro m holds column (m - u) mod 8 of unit u.  The rotation select is a kept per-macro, per-half copy
            // of the unit's low bits, captured from the g_idx pins on the same edge as gi_q (no merge, <= ~256 loads)
            wire [2:0] ur0, ur1;
            ot_v41_kreg #(.W(3)) u_ur0 (.clk(clk), .arst_n(1'b1), .d(`OT_XS_U), .q(ur0));
            ot_v41_kreg #(.W(3)) u_ur1 (.clk(clk), .arst_n(1'b1), .d(`OT_XS_U), .q(ur1));
            wire [2:0] bsel0 = M - ur0, bsel1 = M - ur1;
            wire [127:0] cb = {col[bsel1][127:64], col[bsel0][63:0]};
            wire qh = M[1];
`ifdef OT_S81SL_XS_GFLOCAL
            // Replicate the family select on the existing capture edge. Each
            // kept data copy serves just a local 64-bit SRAM write-pin group.
            wire f;
            ot_v41_kreg u_gf_ctl (.clk(clk), .arst_n(1'b1), .d(`OT_XS_FAM), .q(f));
            wire [255:0] b_data = {cb, cb};
            wire [255:0] q_data = qh ? d[521:266] : d[255:0];
            genvar wd;
            for (wd = 0; wd < 4; wd = wd + 1) begin : g_wd
                wire f_data;
                ot_v41_kreg u_gf_data (.clk(clk), .arst_n(1'b1), .d(`OT_XS_FAM), .q(f_data));
                assign mw_d[gs][gm][64*wd +: 64] = f_data ? b_data[64*wd +: 64] : q_data[64*wd +: 64];
            end
`else
            wire f = `OT_XS_FQ;
`endif
            assign mw_e[gs][gm] = v && (f || (g[2] == M[2] && g[0] == M[0]));
            assign mw_a[gs][gm] = f ? {`OT_XS_PB, u} : {`OT_XS_PQ, qrow};
`ifdef OT_S81SL_XS_GFLOCAL
            // MASKLOCAL (IQC same-edge, FAM-S81-DSDV-R1): each SRAM mask quadrant from its own kept copy on the XG input edge.
            genvar wm;
            for (wm = 0; wm < 4; wm = wm + 1) begin : g_wmask
                localparam MASK_HI = (wm >= 2);
                wire mask_d = !`OT_XS_FAM || (`OT_XS_H == MASK_HI);
                wire mask_q;
                (* keep *) ot_v41_kreg u_mask (.clk(clk), .arst_n(1'b1), .d(mask_d), .q(mask_q));
                assign mw_m[gs][gm][64*wm +: 64] = {64{mask_q}};
            end
`elsif OT_S81SL_XS_WCOPY
            // S81-J6 (FABLE-CLOSURE-1930 lever 4, iq_C): the family / beat-half selects of the write data mux and mask are
            // kept per-macro, per-half copies of {g_fam, g_idx[0]}, captured from the pins on the same edge as gf_q / gi_q
            // (as u_ur0 / u_ur1).  Without it the one gf_q[gs] flop drives 8 x 512 mux / mask loads (iq_C t1 J5 place:
            // 53 buffers, -1,432 ps into u_mem w_mask_in).  Same values on every edge; no cycle moves.
            wire [1:0] fg0, fg1;                           // {fam, idx[0]} for the low / high 128-b half
            ot_v41_kreg #(.W(2)) u_wf0 (.clk(clk), .arst_n(1'b1), .d({`OT_XS_FAM, `OT_XS_H}), .q(fg0));
            ot_v41_kreg #(.W(2)) u_wf1 (.clk(clk), .arst_n(1'b1), .d({`OT_XS_FAM, `OT_XS_H}), .q(fg1));
            wire [255:0] dq = qh ? {d[521:266]} : d[255:0];
            assign mw_d[gs][gm] = {fg1[1] ? cb : dq[255:128], fg0[1] ? cb : dq[127:0]};
            assign mw_m[gs][gm] = {{128{!fg1[1] || fg1[0]}}, {128{!fg0[1] || !fg0[0]}}};
`else
            assign mw_d[gs][gm] = f ? {cb, cb} : (qh ? {d[521:266]} : d[255:0]);
            assign mw_m[gs][gm] = f ? (g[0] ? {{128{1'b1}}, 128'd0} : {128'd0, {128{1'b1}}}) : {256{1'b1}};
`endif
        end
    end endgenerate

    // ---- read side ----
    // stage 1 (stream head + 1): decoded read indices
    wire q_par0 = h_b0 >= 16'd192, q_par1 = h_b1 >= 16'd192;
    wire [7:0] q_blk0 = 8'(h_b0 - (q_par0 ? 16'd192 : 16'd0)), q_blk1 = 8'(h_b1 - (q_par1 ? 16'd192 : 16'd0));
    reg  [1:0] r1_qg;                          // gates & q_consume
    reg        r1_qpar;
    reg  [6:0] r1_qbeat0, r1_qbeat1;
    reg  [6:0] r1_qrow;
    reg  [2:0] r1_qm0, r1_qm1;
    reg  [8:0] r1_ei0, r1_ei1;
    reg        r1_qbad;
    reg  [3:0] r1_bg;                          // BF gates & b_consume
    reg  [3:0] r1_bpar;
    reg  [5:0] r1_bu [0:3];
    reg  [2:0] r1_bm [0:3];
    reg        r1_bbad;
    integer k, k2;
    always @(posedge clk or negedge rs_g) begin
        if (!rs_g) begin r1_qg <= 2'd0; r1_bg <= 4'd0; end
        else begin
            r1_qg <= hw[13:12] & {2{q_consume}};
            for (k = 0; k < 4; k = k + 1) r1_bg[k] <= hw[4+k] && b_consume;
        end
    end
    always @(posedge clk) begin
        r1_qpar <= q_par0;
        r1_qbeat0 <= q_blk0[7:1]; r1_qbeat1 <= q_blk1[7:1];
        r1_qrow <= {q_par0, 6'd40 + {1'b0, q_blk0[7:4], q_blk0[2]}};
        r1_qm0 <= {1'b0, q_blk0[0], q_blk0[1]};
        r1_qm1 <= {1'b1, q_blk1[0], q_blk1[1]};
        r1_ei0 <= 9'(h_b0); r1_ei1 <= 9'(h_b1);
        r1_qbad <= (q_consume && hw[12] && h_b0 >= 16'd384) || (q_consume && hw[13] && h_b1 >= 16'd384) ||
                   (q_consume && hw[12] && hw[13] && q_par0 != q_par1);
        r1_bbad <= 1'b0;
        for (k = 0; k < 4; k = k + 1) begin
            r1_bpar[k] <= h_hi[9*k +: 9] >= 9'd48;
            r1_bu[k] <= 6'(h_hi[9*k +: 9] - (h_hi[9*k +: 9] >= 9'd48 ? 9'd48 : 9'd0));
            r1_bm[k] <= 3'(hw[3:1] + 3'(h_hi[9*k +: 9] - (h_hi[9*k +: 9] >= 9'd48 ? 9'd48 : 9'd0)));
            if (b_consume && hw[4+k] && (h_hi[9*k +: 9] >= 9'd96 ||
                (h_hi[9*k +: 9] >= 9'd48 ? h_hi[9*k +: 9] - 9'd48 : h_hi[9*k +: 9]) >= 9'd40)) r1_bbad <= 1'b1;
        end
    end
    // macro read ports (sampled at stage 2 = stream head + 2)
    wire [6:0] mr_a [0:7];
    wire       mr_e [0:7];
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_r
        wire [3:0] hit;
        genvar kk;
        for (kk = 0; kk < 4; kk = kk + 1) begin : g_h
            assign hit[kk] = r1_bg[kk] && r1_bm[kk] == 3'(gm);
        end
        wire [6:0] brow = hit[0] ? {r1_bpar[0], r1_bu[0]} : hit[1] ? {r1_bpar[1], r1_bu[1]} :
                          hit[2] ? {r1_bpar[2], r1_bu[2]} : {r1_bpar[3], r1_bu[3]};
        wire qhit = (r1_qg[0] && r1_qm0 == 3'(gm)) || (r1_qg[1] && r1_qm1 == 3'(gm));
        assign mr_e[gm] = qhit || (|hit);
        assign mr_a[gm] = (|hit) ? brow : r1_qrow;
    end endgenerate
`ifdef OT_S81SL_XS_XBPIPE
    // the macros behind their port registers; rl = the read data register at each macro
    wire [255:0] rl [0:2][0:7];
    wire [7:0] mr_ev; wire [55:0] mr_av;
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_xrv
        assign mr_ev[gm] = mr_e[gm]; assign mr_av[7*gm +: 7] = mr_a[gm];
    end
    for (gs = 0; gs < 3; gs = gs + 1) begin : g_bank
        wire [7:0] s_re; wire [55:0] s_ra;
        if (XB_A >= 2) begin : g_xa
            ot_v41_kreg #(.W(8), .AR(1)) u_xb_sre (.clk(clk), .arst_n(rs_g), .d(mr_ev), .q(s_re));
            ot_v41_kreg #(.W(56)) u_xb_sra (.clk(clk), .arst_n(1'b1), .d(mr_av), .q(s_ra));
        end else begin : g_xa
            assign s_re = mr_ev; assign s_ra = mr_av;
        end
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_mac
            wire p_re, p_we; wire [6:0] p_ra, p_wa; wire [255:0] p_wd, p_rd, p_rl; wire [3:0] p_wm;
            wire [3:0] wm4 = {mw_m[gs][gm][192], mw_m[gs][gm][128], mw_m[gs][gm][64], mw_m[gs][gm][0]};   // one mask per 64 b
`ifdef OT_S81SL_XS_MUT_XBRA
            if (gs == 2 && gm == 5) begin : g_mra
                assign {p_re, p_ra} = {s_re[gm], s_ra[7*gm +: 7]};        // mutant: read port one stage short
            end else begin : g_mra
`endif
            wire h_re; wire [6:0] h_ra;
            ot_s81sl_xs_hop #(.W(1), .N(XB_P), .AR(1)) u_xp_re (.clk(clk), .arst_n(rs_g), .d(s_re[gm]), .q(h_re));
            ot_s81sl_xs_hop #(.W(7), .N(XB_P)) u_xp_ra (.clk(clk), .arst_n(1'b1), .d(s_ra[7*gm +: 7]), .q(h_ra));
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_re (.clk(clk), .arst_n(rs_g), .d(h_re), .q(p_re));
            ot_v41_kreg #(.W(7)) u_xb_ra (.clk(clk), .arst_n(1'b1), .d(h_ra), .q(p_ra));
`ifdef OT_S81SL_XS_MUT_XBRA
            end
`endif
            wire h_we; wire [6:0] h_wa; wire [3:0] h_wm; wire [255:0] h_wd;
            ot_s81sl_xs_hop #(.W(1), .N(XB_P), .AR(1)) u_xp_we (.clk(clk), .arst_n(rs_g), .d(mw_e[gs][gm]), .q(h_we));
            ot_s81sl_xs_hop #(.W(267), .N(XB_P)) u_xp_w (.clk(clk), .arst_n(1'b1), .d({mw_a[gs][gm], wm4, mw_d[gs][gm]}),
                .q({h_wa, h_wm, h_wd}));
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_we (.clk(clk), .arst_n(rs_g), .d(h_we), .q(p_we));
            ot_v41_kreg #(.W(7)) u_xb_wa (.clk(clk), .arst_n(1'b1), .d(h_wa), .q(p_wa));
            ot_v41_kreg #(.W(4)) u_xb_wm (.clk(clk), .arst_n(1'b1), .d(h_wm), .q(p_wm));
`ifdef OT_S81SL_XS_MUT_XBWD
            if (gs == 1 && gm == 3) begin : g_mwd
                assign p_wd = h_wd;                                       // mutant: write data one stage short
            end else begin : g_mwd
`endif
            ot_v41_kreg #(.W(256)) u_xb_wd (.clk(clk), .arst_n(1'b1), .d(h_wd), .q(p_wd));
`ifdef OT_S81SL_XS_MUT_XBWD
            end
`endif
            ot_sram_1r1w_128x256_m1_r2c2 u_mem (
                .clk(clk), .r_ce_in(p_re), .r_addr_in(p_ra), .rd_out(p_rd),
                .w_ce_in(p_we), .w_addr_in(p_wa), .wd_in(p_wd),
                .w_mask_in({{64{p_wm[3]}}, {64{p_wm[2]}}, {64{p_wm[1]}}, {64{p_wm[0]}}}),
                .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(16'b0));
            ot_v41_kreg #(.W(256)) u_xb_rl (.clk(clk), .arst_n(1'b1), .d(p_rd), .q(p_rl));
            ot_s81sl_xs_hop #(.W(256), .N(XB_H)) u_xp_rl (.clk(clk), .arst_n(1'b1), .d(p_rl), .q(rl[gs][gm]));
        end
    end endgenerate
`else
    // the macros
    wire [255:0] mrd [0:2][0:7];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_bank
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_mac
            ot_sram_1r1w_128x256_m1_r2c2 u_mem (
                .clk(clk), .r_ce_in(mr_e[gm]), .r_addr_in(mr_a[gm]), .rd_out(mrd[gs][gm]),
                .w_ce_in(mw_e[gs][gm]), .w_addr_in(mw_a[gs][gm]), .wd_in(mw_d[gs][gm]), .w_mask_in(mw_m[gs][gm]),
                .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(16'b0));
        end
    end endgenerate
`endif
    // stage 2: arrival-table lookups, exponents, selection state
    reg  [1:0] r2_qg; reg [9:0] r2_e0, r2_e1;
    reg  [3:0] r2_bg;
    reg        rd_fault;
    wire [1:0] q_s0 = tq_s[r1_qpar][r1_qbeat0], q_s1 = tq_s[r1_qpar][r1_qbeat1];
    wire       q_v0 = tq_v[r1_qpar][r1_qbeat0], q_v1 = tq_v[r1_qpar][r1_qbeat1];
    reg  [3:0] b_vlo, b_vhi; reg [1:0] b_slo [0:3]; reg [1:0] b_shi [0:3]; reg b_conf;
    always @* begin
        b_conf = 1'b0;
        for (k = 0; k < 4; k = k + 1) begin
            b_vlo[k] = tb_v[r1_bpar[k]][{r1_bu[k], 1'b0}]; b_slo[k] = tb_s[r1_bpar[k]][{r1_bu[k], 1'b0}];
            b_vhi[k] = tb_v[r1_bpar[k]][{r1_bu[k], 1'b1}]; b_shi[k] = tb_s[r1_bpar[k]][{r1_bu[k], 1'b1}];
            for (k2 = 0; k2 < k; k2 = k2 + 1)
                if (r1_bg[k] && r1_bg[k2] && r1_bm[k] == r1_bm[k2]) b_conf = 1'b1;
        end
    end
    always @(posedge clk or negedge rs_g) begin
        if (!rs_g) begin r2_qg <= 2'd0; r2_bg <= 4'd0; end
        else begin r2_qg <= r1_qg; r2_bg <= r1_bg; end
    end
`ifdef OT_S81SL_XS_MUT_BANK
    wire [1:0] q_s0m = q_s0 == 2'd2 ? 2'd0 : q_s0 + 2'd1;  // mutant: q0 read from the wrong source bank
`else
    wire [1:0] q_s0m = q_s0;
`endif
    always @(posedge clk) begin r2_e0 <= ex[r1_ei0]; r2_e1 <= ex[r1_ei1]; end
`ifdef OT_S81SL_XS_XBPIPE
    // read selects {gate, source, macro} of the ten streams (0 q0, 1 q1, 2 + 2 k + h = BF group k, lo / hi half): XB_S
    // shared stages, then kept {hit, macro} copies per source bank (one per 32-b q slice / 64-b BF slice)
    wire [9:0]  xg_c [0:XB_S]; wire [49:0] xs_c [0:XB_S];
    assign xg_c[0][1:0] = r1_qg;
    assign xs_c[0][4:0] = {q_s0m, r1_qm0}; assign xs_c[0][9:5] = {q_s1, r1_qm1};
    generate for (gs = 0; gs < 4; gs = gs + 1) begin : g_xsel
        assign xg_c[0][2 + 2*gs +: 2] = {2{r1_bg[gs]}};
        assign xs_c[0][5*(2 + 2*gs) +: 5] = {b_slo[gs], r1_bm[gs]};
        assign xs_c[0][5*(3 + 2*gs) +: 5] = {b_shi[gs], r1_bm[gs]};
    end
    for (gs = 0; gs < XB_S; gs = gs + 1) begin : g_xst
        ot_v41_kreg #(.W(10), .AR(1)) u_xb_cg (.clk(clk), .arst_n(rs_g), .d(xg_c[gs]), .q(xg_c[gs+1]));
        ot_v41_kreg #(.W(50)) u_xb_cs (.clk(clk), .arst_n(1'b1), .d(xs_c[gs]), .q(xs_c[gs+1]));
    end endgenerate
    wire [255:0] xm0 [0:2], xm1 [0:2]; wire [1023:0] xmb [0:2];
    genvar gx, gt;
    generate for (gx = 0; gx < 3; gx = gx + 1) begin : g_xm
        wire [9:0] hit;                                                   // this bank feeds stream t
        for (gt = 0; gt < 10; gt = gt + 1) begin : g_hit
            assign hit[gt] = xg_c[XB_S][gt] && xs_c[XB_S][5*gt + 3 +: 2] == 2'(gx);
        end
        wire [255:0] d0, d1; wire [1023:0] db;
        for (gt = 0; gt < 8; gt = gt + 1) begin : g_q
            wire h0, h1; wire [1:0] m0, m1;                               // q0 lives in macros 0-3, q1 in macros 4-7
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_h0 (.clk(clk), .arst_n(rs_g), .d(hit[0]), .q(h0));
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_h1 (.clk(clk), .arst_n(rs_g), .d(hit[1]), .q(h1));
            ot_v41_kreg #(.W(2)) u_xb_n0 (.clk(clk), .arst_n(1'b1), .d(xs_c[XB_S][1:0]), .q(m0));
            ot_v41_kreg #(.W(2)) u_xb_n1 (.clk(clk), .arst_n(1'b1), .d(xs_c[XB_S][6:5]), .q(m1));
            assign d0[32*gt +: 32] = h0 ? rl[gx][{1'b0, m0}][32*gt +: 32] : 32'd0;
            assign d1[32*gt +: 32] = h1 ? rl[gx][{1'b1, m1}][32*gt +: 32] : 32'd0;
        end
        for (gt = 0; gt < 16; gt = gt + 1) begin : g_b                    // slice gt % 4 of BF group gt / 4
            localparam integer T = 2 + 2 * (gt / 4) + (gt % 4) / 2;
            wire hb; wire [2:0] mb;
            ot_v41_kreg #(.W(1), .AR(1)) u_xb_hb (.clk(clk), .arst_n(rs_g), .d(hit[T]), .q(hb));
            ot_v41_kreg #(.W(3)) u_xb_nb (.clk(clk), .arst_n(1'b1), .d(xs_c[XB_S][5*T +: 3]), .q(mb));
            assign db[64*gt +: 64] = hb ? rl[gx][mb][64*(gt % 4) +: 64] : 64'd0;
        end
        ot_v41_kreg #(.W(256)) u_xb_m0 (.clk(clk), .arst_n(1'b1), .d(d0), .q(xm0[gx]));
        ot_v41_kreg #(.W(256)) u_xb_m1 (.clk(clk), .arst_n(1'b1), .d(d1), .q(xm1[gx]));
        ot_v41_kreg #(.W(1024)) u_xb_mb (.clk(clk), .arst_n(1'b1), .d(db), .q(xmb[gx]));
    end endgenerate
`else
    // read-mux selects {gate, source, macro}: kept copies, one per 32-b q slice / 64-b BF slice (<= ~256 loads each)
    wire [5:0] qsel0 [0:7], qsel1 [0:7], bsel [0:3][0:3];
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_qsel
        ot_v41_kreg #(.W(6), .AR(1)) u_q0 (.clk(clk), .arst_n(rs_g), .d({r1_qg[0], q_s0m, r1_qm0}), .q(qsel0[gm]));
        ot_v41_kreg #(.W(6), .AR(1)) u_q1 (.clk(clk), .arst_n(rs_g), .d({r1_qg[1], q_s1, r1_qm1}), .q(qsel1[gm]));
    end
    for (gs = 0; gs < 4; gs = gs + 1) begin : g_bsel
        for (gm = 0; gm < 4; gm = gm + 1) begin : g_sl
            ot_v41_kreg #(.W(6), .AR(1)) u_b (.clk(clk), .arst_n(rs_g),
                .d({r1_bg[gs], gm < 2 ? b_slo[gs] : b_shi[gs], r1_bm[gs]}), .q(bsel[gs][gm]));
        end
    end endgenerate
`endif
    always @(posedge clk or negedge rs_f) begin
        if (!rs_f) rd_fault <= 1'b0;
        else begin
            if ((r1_qg[0] && !q_v0) || (r1_qg[1] && !q_v1) || r1_qbad || r1_bbad || b_conf) rd_fault <= 1'b1;
            for (k = 0; k < 4; k = k + 1) if (r1_bg[k] && (!b_vlo[k] || !b_vhi[k])) rd_fault <= 1'b1;
        end
    end
    // stage 3: output registers (zero unless consumed and gated, as the production QB / IX outputs)
    reg [255:0] hq0, hq1; reg [9:0] he0, he1; reg [1023:0] bt_d;
    integer j;
`ifdef OT_S81SL_XS_XBPIPE
    always @(posedge clk) begin
        hq0 <= xm0[0] | xm0[1] | xm0[2];
        hq1 <= xm1[0] | xm1[1] | xm1[2];
        bt_d <= xmb[0] | xmb[1] | xmb[2];
        he0 <= r2_qg[0] ? r2_e0 : 10'd0;                                  // exponents wait in g_xf below
        he1 <= r2_qg[1] ? r2_e1 : 10'd0;
    end
`else
    always @(posedge clk) begin
        for (j = 0; j < 8; j = j + 1) begin
            hq0[32*j +: 32] <= qsel0[j][5] ? mrd[qsel0[j][4:3]][qsel0[j][2:0]][32*j +: 32] : 32'd0;
            hq1[32*j +: 32] <= qsel1[j][5] ? mrd[qsel1[j][4:3]][qsel1[j][2:0]][32*j +: 32] : 32'd0;
        end
        he0 <= r2_qg[0] ? r2_e0 : 10'd0;
        he1 <= r2_qg[1] ? r2_e1 : 10'd0;
        for (k = 0; k < 4; k = k + 1)
            for (j = 0; j < 4; j = j + 1)
                bt_d[256*k + 64*j +: 64] <= bsel[k][j][5] ? mrd[bsel[k][j][4:3]][bsel[k][j][2:0]][64*j +: 64] : 64'd0;
    end
`endif

    // ---- write-side state: arrival tables, exponents, parity windows, write faults ----
    integer s, b;
    always @(posedge clk or negedge rs_w) begin
        if (!rs_w) begin wpar_q <= 1'b0; wpar_b <= 1'b0; wr_fault <= 1'b0; end
        else begin
            if (o_gw) begin if (o_gw_fam) wpar_b <= o_gw_par; else wpar_q <= o_gw_par; end
            for (s = 0; s < 3; s = s + 1) if (gv_q[s]) begin
                if (gf_q[s] ? (gi[s] >= 7'd80 || tb_v[wpar_b][gi[s]]) : (gi[s] >= 7'd96 || tq_v[wpar_q][gi[s]]))
                    wr_fault <= 1'b1;
                for (b = 0; b < s; b = b + 1)
                    if (gv_q[b] && gf_q[b] == gf_q[s] && gi[b] == gi[s]) wr_fault <= 1'b1;
            end
        end
    end
    // arrival tables: valid (one reset region per family / parity) + source
    genvar gp;
    generate for (gp = 0; gp < 2; gp = gp + 1) begin : g_tv
        always @(posedge clk or negedge rs_t[gp]) begin
            if (!rs_t[gp]) tq_v[gp] <= '0;
            else begin
                if (o_gw && !o_gw_fam && o_gw_par == gp[0]) tq_v[gp] <= '0;
                for (s = 0; s < 3; s = s + 1)
                    if (gv_q[s] && !gf_q[s] && wpar_q == gp[0] && gi[s] < 7'd96 && !tq_v[gp][gi[s]]) tq_v[gp][gi[s]] <= 1'b1;
            end
        end
        always @(posedge clk or negedge rs_t[2 + gp]) begin
            if (!rs_t[2 + gp]) tb_v[gp] <= '0;
            else begin
                if (o_gw && o_gw_fam && o_gw_par == gp[0]) tb_v[gp] <= '0;
                for (s = 0; s < 3; s = s + 1)
                    if (gv_q[s] && gf_q[s] && wpar_b == gp[0] && gi[s] < 7'd80 && !tb_v[gp][gi[s]]) tb_v[gp][gi[s]] <= 1'b1;
            end
        end
    end endgenerate
    always @(posedge clk)
        for (s = 0; s < 3; s = s + 1) if (gv_q[s]) begin
            if (gf_q[s]) begin if (gi[s] < 7'd80 && !tb_v[wpar_b][gi[s]]) tb_s[wpar_b][gi[s]] <= 2'(s); end
            else if (gi[s] < 7'd96 && !tq_v[wpar_q][gi[s]]) tq_s[wpar_q][gi[s]] <= 2'(s);
        end
    always @(posedge clk)
        for (s = 0; s < 3; s = s + 1)
            if (gv_q[s] && !gf_q[s] && gi[s] < 7'd96) begin
                ex[(wpar_q ? 9'd192 : 9'd0) + {1'b0, gi[s], 1'b0}] <= gd_q[1024*s + 256 +: 10];
                ex[(wpar_q ? 9'd192 : 9'd0) + {1'b0, gi[s], 1'b1}] <= gd_q[1024*s + 522 +: 10];
            end

    // ================================================================== frame word: the production f_bus -> dsfd_pq_lx
    wire [1633:0] f_bus;
`ifdef OT_S81SL_XS_XBPIPE
    // frame bits, exponents, the program fault bit and the fault verdicts wait XB_N edges beside the read data; the frame
    // valid bits {cfg, go, bf2, qv, bf} (f_bus 1633 / 1619 / 1618 / 1615 / 1063) and the faults are reset
    localparam integer XB_FN =
`ifdef OT_S81SL_XS_MUT_XBFRAME
        XB_N - 1;                                                         // mutant: frame bits one stage short
`else
        XB_N;
`endif
    wire [97:0] xf_c [0:XB_FN]; wire [4:0] xv_c [0:XB_FN]; wire [1:0] xe_c [0:XB_N];
    assign xf_c[0] = {he0, he1, bc_hr[609:578], bc_hr[45:0]};
    assign xv_c[0] = {bc_hr[609], bc_hr[595], bc_hr[594], bc_hr[591], bc_hr[39]};
    assign xe_c[0] = {o_ff, is_fault | cal_fault | ctl_fault | wr_fault | rd_fault};
    generate for (gs = 0; gs < XB_FN; gs = gs + 1) begin : g_xf
        ot_v41_kreg #(.W(98)) u_xb_f (.clk(clk), .arst_n(1'b1), .d(xf_c[gs]), .q(xf_c[gs+1]));
        ot_v41_kreg #(.W(5), .AR(1)) u_xb_v (.clk(clk), .arst_n(rs_f), .d(xv_c[gs]), .q(xv_c[gs+1]));
    end
    for (gs = 0; gs < XB_N; gs = gs + 1) begin : g_xe
        ot_v41_kreg #(.W(2), .AR(1)) u_xb_e (.clk(clk), .arst_n(rs_f), .d(xe_c[gs]), .q(xe_c[gs+1]));
    end endgenerate
    wire [97:0] xf = xf_c[XB_FN]; wire [4:0] xv = xv_c[XB_FN];
    wire [31:0] xf_hi = {xv[4], xf[76:64], xv[3], xv[2], xf[61:60], xv[1], xf[58:46]};
    wire [45:0] xf_lo = {xf[45:40], xv[0], xf[38:0]};
`ifdef OT_S81SL_XS_MUT_QSWAP
    assign f_bus = {xf_hi, hq1, xf[97:88], hq0, xf[87:78], xf_lo, bt_d};
`else
    assign f_bus = {xf_hi, hq0, xf[97:88], hq1, xf[87:78], xf_lo, bt_d};
`endif
`define OT_XS_OFF xe_c[XB_N][1]
`else
`ifdef OT_S81SL_XS_MUT_QSWAP
    assign f_bus = {bc_hr[609:578], hq1, he0, hq0, he1, bc_hr[45:0], bt_d};   // mutant: q0 / q1 swapped
`else
    assign f_bus = {bc_hr[609:578], hq0, he0, hq1, he1, bc_hr[45:0], bt_d};
`endif
`define OT_XS_OFF o_ff
`endif
    wire lx_fault;
    wire [1100:0] xe_unused;
    // xws / xes are the legacy ready/overrun status inputs: with DSFD_PQ_STATIC_X2 they have no effect on data,
    // validity, faults or progress (dsfd_sp_pq_n header); the slice has no start-block status to give them.
    wire [1100:0] xw_l;
    dsfd_pq_lx u_lane (.ck(clk), .rst(rs_f), .f_bus(f_bus), .f_fault(`OT_XS_OFF), .xws(3'b000), .xes(3'b000),
        .xw(xw_l), .xe(xe_unused), .f_fault_c(lx_fault));
    // output relay: the frame-word pin flops spread over a full face while the lane register stays at the band
    reg [1100:0] xw_q;
    always @(posedge clk) xw_q <= xw_l;
    assign xw_d = xw_q;
    assign xw_v = xw_q[0];

    // ================================================================== sticky fault (registered output)
    always @(posedge clk or negedge rs_f)
        if (!rs_f) fault <= 1'b0;
`ifdef OT_S81SL_XS_XBPIPE
        else if (xe_c[XB_N][0] || lx_fault) fault <= 1'b1;
`else
        else if (is_fault || cal_fault || ctl_fault || wr_fault || rd_fault || lx_fault) fault <= 1'b1;
`endif
endmodule
`undef OT_S81SL_XS_ROM
`undef OT_XS_FAM
`undef OT_XS_U
`undef OT_XS_H
`undef OT_XS_FQ
`undef OT_XS_PB
`undef OT_XS_PQ
`undef OT_XS_OFF
