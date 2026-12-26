`timescale 1ns/1ps
// DIE-S81-85 11-10: S81 svc copy of ot_hdc_v41x_attn_s (rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv at main, unchanged there),
// instantiated by dsdv_svc_att only under -DOT_SVC_MERGE_H4.  The only difference: under OT_SVC_MERGE_H4 the H8 merge
// is ot_s81_svc_merge_h8_split (two hard H4 providers u_m.g_h4[0..1].u_h4, zero added cycles; tb_svc_merge_h4).
// A build lists rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv as well (merge_x / merge_s / tr_x and the helpers stay there).
// SVC-BCAST-STAGE (rc16, 11-23, opt-in; -DOT_SVC_BCAST sets the default, else 0 = as built): see TREP below.
`ifndef OT_SVC_TREP_D
`ifdef OT_SVC_BCAST
`define OT_SVC_TREP_D 1
`else
`define OT_SVC_TREP_D 0
`endif
`endif
// OT_SVC_MERGE_PR (S81-SLICE / SVC-RTL 12-25; default 0 = as built): register cycles the HARD merge core has more than its
// source, e.g. 2 for a core hardened with OT_PIN_REGS (one register at every input, one at every output).  See MPR below.
`ifndef OT_SVC_MERGE_PR
`define OT_SVC_MERGE_PR 0
`endif
// OT_SVC_CORE_COPY (default off; ot_s81c_attn_h8_rt2.sv): the transposer bundle, iv and the load controls of every tile
// leave the relay trunk 1 + BD stages earlier (a_k - 1 - BD), the load word BD stages earlier (a_k - BD), BD = the number
// of digits of OT_SVC_CC_W; the stages taken away here stand inside the tile.  No cycle moves.
// OT_SVC_SRXB (default undefined): a second digit per tile (4 bits each, one plain integer like SRXA): a_k = SRXA digit
// (0 = SRX) + SRXB digit, so a tile's trunk can be longer than SRX, at most SRX + XSX.  Its outputs wait SRX + XSX - a_k
// stages as before; tags, scores, P.V and every handshake keep their cycle.  Stages above SRX are the tile's own.
// SRXMUT 9 (bench): the output wait ignores SRXB.
// OT_SVC_SRXO (default undefined; one plain integer, 4 bits per tile): OWN relay line of tile k from stage n = digit k on
// (1 .. 15); digit 0 = as without the define, tile k only taps the shared line.  The transposer bundle and the load word both
// follow it.  Every line carries the same bits on the same edges, so no cycle, port or handshake moves; it only decides which
// registers exist, like SRXT.  The own registers are kept-hierarchy (synthesis would fold equal lines into one again), end at
// the tile's tap and hold only the bits this tile reads (its q.k row, its dims of the fill rows, the controls).  For rows that place one line per tile: 0x1110 = tiles 1 .. 3 each their own line from the engine on.
`ifdef OT_SVC_CORE_COPY
`ifndef OT_SVC_CC_W
`define OT_SVC_CC_W 0
`endif
`define OT_SVC_CC_OP - 1 - CC_BD
`define OT_SVC_CC_LW - CC_BD
`else
`define OT_SVC_CC_OP
`define OT_SVC_CC_LW
`endif
`ifdef OT_SVC_SRXB
`define OT_SVC_AX(k) + SRXB[(k)*4 +: 4]
`define OT_SVC_AXO(k) + ((SRXMUT == 9) ? 0 : SRXB[(k)*4 +: 4])
`define OT_SVC_SX + SXX
`define OT_SVC_SCKN 31
`else
`define OT_SVC_AX(k)
`define OT_SVC_AXO(k)
`define OT_SVC_SX
`define OT_SVC_SCKN 15
`endif
module ot_s81_svc_attn_s #(
    parameter integer H = 16,          // heads per die
    parameter integer D = 512,         // head_dim
    parameter integer TD = 64,         // tile width (dims per q.k beat / rows per p.v block)
    parameter integer NL = 4,          // row lanes (rows per cycle)
    parameter integer TROWS = 640,     // staging buffer rows
    parameter integer SC_CRED = 64,     // score-beat credits; 0 = static scores (SVC-PV3): no credit, sc_cr ignored --
                                        //   the consumer takes every beat the cycle it is produced (valid-only)
    parameter integer PV_CRED = 64,    // pv-beat credits; 0 = static P.V (SVC-PV2): no credit, pv_cr ignored -- the
                                       //   consumer's buffer and drain are compiled and fault-checked there
    parameter bit SRAM_MACRO = 0,      // ASAP7 packed-row staging macro boundary
    parameter integer PWORDS = 1,      // probability words per p handshake (1 or 2)
    parameter integer ILV = 0,         // 1: position-interleaved verify mode (see the controller)
    parameter integer REPL = 0,        // 1 (needs ILV = 1): per-tile copies of the transposer read/write indices,
                                       //   the E-register q.k/p.v select and registered pad flags, and a 2-entry
                                       //   p-word input FIFO so q_ready/p_ready come from registers only;
                                       // 2: as 1, plus one register stage between every issue/fill decision and
                                       //   its per-tile copies and the staging read (q.k and p.v beats both enter
                                       //   the E register one cycle later; guards one cycle longer)
    parameter integer PHYS = 0,        // 1: physical characterisation only (transposers/merges stubbed)
    parameter integer NSTAGE = 1,      // 2 (needs ILV = 1): two staging buffers, the front job writes and reads
                                       //   one while the back job fills from the other (per-position row lists)
    parameter integer FPL = 3,         // binary32 add latency (7: 1.2 GHz streaming domain)
    parameter integer FML = 3,         // tile product latency
    parameter integer NBANKP = 0,      // stationary banks; 0 = as built (3 / 4 with PWORDS 2, +1 with ILV).  The
                                       // bank lifetime grows with the skew (6 FPL): at FPL 7 more banks keep p.v
                                       // at one beat per cycle (see the W11 stream record)
    parameter integer TILE_S = 0,      // 1: the head-group tile ot_hdc_v41x_attn_tile_s (same cycles; hardens
                                       //    hierarchically, rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv)
    parameter integer FPLX = 0,        // >0: FP32 add latency of the lane trees and block merges (default FPL)
    parameter integer F12 = 0,         // 1: every FP32 add is the 1.2 GHz f12 unit (LAT 4: ot_hdc_fp32_add_f12_l4,
                                       //    registered operands; LAT 5: ot_hdc_fp32_add_f12_l5x, operand mux in front)
    parameter integer TRX = 0,         // 1 (REPL >= 1): transposers with per-element one-hot read selects and per-row
                                       //    one-hot write enables (ot_hdc_v41x_attn_tr_x; same cycles)
    parameter integer MFAN = 0,        // 1: the block merges with per-head control copies (ot_hdc_v41x_attn_merge_x;
                                       //    +1 cycle on p.v results only)
    parameter integer NARROW = 0,      // 1: block counters (load / fill / issue / filled / count) BKW bits wide, not
                                       //    16 (values never exceed NBLKMAX; same values and cycles for T <= TROWS):
                                       //    shortens the controller's compare/increment loops for 1.2 GHz
    // SVC4 (LEAD2-S81, 10-19): landed engine.  TEXT 1 = the NT tiles are NOT instantiated here: tile t's input bundle
    // leaves on tx_i[t] and its output bundle returns on tx_o[t] (the landed parent dsdv_svc_attw_f_lp puts every tile
    // in its own clock region with LANDED crossings both ways).  TLX = edges the tile round trip takes beyond TLAT (the
    // compiler re-schedule: tags / lane trees wait TLX more); TXD = register stages on the returning bundle inside this
    // module (the flat lockstep reference of a landed parent: TXD = TLX; a landed build: TXD = 0).  Defaults = as built.
    parameter integer TEXT = 0,
    parameter integer TLX = 0,
    parameter integer TXD = 0,
    // ATTN1 (DRIVE-S81-ATTN1, 10-20, opt-in): NTP = PHYSICAL engine tiles (0 = NT = NL * D / TD, as built).  NTP < NT
    // (needs D = TD, i.e. S = 1, and NT % NTP == 0) time-multiplexes V = NT / NTP virtual tiles on each physical tile:
    // physical tile p runs virtual tiles p V + k in sub-beat k (k = 0 .. V - 1, consecutive cycles), so the controller
    // issues one beat (q.k or p.v) every V cycles, every stationary-bank guard grows by V (the sub-beats read up to V
    // cycles after the old E register), and the tile outputs are re-assembled into the NT-tile beat (lane values,
    // merges, sc_* / pv_* ABI and the merge order unchanged: bit-exact, only the cycles move).  Tile input +1 register
    // (the sub-beat shift chain), tile output re-assembly +V: tags wait TLAT + TLX + V + 1.
    parameter integer NTP = 0,
    parameter integer NMUT = 0,        // ATTN1 bench negative controls (V > 1 only): 1 = sub-beat re-assembly order
                                       //   reversed, 2 = issue slot free one cycle early (V - 1), 3 = no guard growth
    // S81-A1 (S81-ARCH-RTL 11-11, opt-in; 0 = as built): SRX relay register stages on EVERY tile input -- the
    // transposer fill / q.k / read-index / select inputs AND the tile load / issue inputs -- so the staging SRAM ->
    // transposer hop (one cycle over 2.15-2.89 mm in the S81 svc_rs types) becomes SRX + 1 register hops.  The tile
    // subsystem (transposers + tiles) then runs exactly SRX edges later with unchanged internal timing: the bank
    // guards, the fill / issue interlocks, the issue rate and the words of every job / q / kv / p handshake are unchanged (back-to-back NSTAGE 2
    // jobs: the staging double buffer couples the front end to the P.V drain, so later accepts slip; bench
    // svc_srx_lockstep.py measures it),
    // and sc_* / pv_* leave exactly SRX edges later (the output tags wait SRX more).  The compiler moves the p feed
    // (PIO) and the P.V drain (KPV) by SRX each: +SRX on scores, +2 SRX on P.V per pass.  Needs TRX 1, REPL 2,
    // NSTAGE 2, S 1, V 1, TEXT 0, PHYS 0.
    // SRXT = the relay TREE of the transposer bundle: 4 bits per (tile k, stage j = 1 .. SRX) at
    // [(k*16 + j - 1)*4 +: 4] = the tile whose stage-j register tile k uses (its leader; leader = k: own register).
    // All tiles carry the same bundle, so every SRXT is the same function; it only decides which registers exist
    // (physical sharing along a common route).  A register keeps only the bits that reach one of its tiles'
    // transposer pins (fill words trimmed to the tile's dims, raw q.k word of its lane).  0 = one shared chain.
    parameter integer SRX = 0,
    parameter [1023:0] SRXT = 1024'd0,
    // SVC-LO-STG (SVC-LO-RTL 12-22, opt-in; 0 = as built; needs SRX >= 2, TREP != 0, V 1, TEXT 0, BANDX 0): PER-TILE TAPS
    // of the relay tree.  4 bits per tile k at [k*4 +: 4] = a_k (1 .. SRX; 0 = SRX): tile k's subsystem (transposer,
    // tile, load / issue controls and load word) takes stage a_k of the tree instead of stage SRX, and its outputs
    // {ov, oy, oflt} wait SRX - a_k kept stages (g_v1.g_xsc[k].g_s[1 ..]) ahead of the merges and score lanes.  Each
    // tile is a function of its own inputs only, so every tile output lands on the same edge as with a_k = SRX: the
    // tags, the guards, sc_* / pv_* and every handshake are unchanged, cycle for cycle (bench svc_srx_lockstep.py
    // --srxa).  What moves is where the registers can sit: a tile near the staging SRAM taps an early stage and the
    // trunk register of stage j keeps only the bits of the tiles with a_k >= j, so no stage is a pure delay beside
    // the source.  With SRXA != 0 the load word rides the same tree (g_srx.g_lt.g_st[j].g_n[L].g_r, leader table
    // SRXT) instead of the one shared u_ld line.
    parameter [63:0] SRXA = 64'd0,
    // SVC-LO-PVX (SVC-LO-RTL 12-24, opt-in; 0 = as built): PVX (0 .. 15) extra kept stages between each tile's P.V merge
    // and the engine's P.V output register (g_pvx.g_k[k].g_s[1 .. PVX]), for merges placed far from the P.V buffer.
    // {oy, of} of every tile, the one valid and the beat index pv_c wait the same PVX edges: pv_* leave PVX edges later
    // with the same values, order and gaps; scores and every handshake are unchanged.  The compiler moves the P.V drain
    // (KPV) by PVX, die-wide like SRX.  Needs PV_CRED 0 (static P.V: nothing in the engine waits for pv_v).
    parameter integer PVX = 0,
    // SVC-LO-XSX (SVC-LO-RTL 12-24, opt-in; 0 = as built): XSX (0 .. 15) extra register stages on EVERY tile's outputs
    // (g_v1.g_xsc[k].g_s, behind the SRX - a_k stages of SRXA), for tiles far from the score lanes / merges.  The tags wait
    // the same XSX, so scores and P.V leave XSX edges later (compiler PIO + XSX, the P.V drain follows).  V = 1, no BANDX.
    parameter integer XSX = 0,
    // SVC-BCAST-STAGE (rc16, 11-23, opt-in; 0 = as built; V = 1, TEXT = 0 and BANDX = 0 only, else ignored): PER-TILE copies of
    // the broadcast tile controls.  The E1 load / issue controls {ld_v, iv} (reset) and {ld_mode, ld_w2v, ld_bank,
    // ibank, ld_grp} were ONE register each driving every tile (S81 svc: e_iv / e_ibank one driver to all 32 head
    // cores over 2.5 mm).  TREP 1: tile k takes its own copy, an ot_hdc_v41x_kreg (kept hierarchy: never merged, LEC
    // maps every copy as its own register) with the SAME D as the shared register (SRX 0: the E1 next-state; SRX > 0:
    // a per-tile copy of the SRX-stage control line from the E1 register), so every tile sees the same values on the
    // same edges (0 cycles).  Each tile also takes its own reset relay (one kept flop, async assert from rst_n,
    // release +1 edge) for its transposer, tile and p.v merge; no input of those reaches them in the first cycle
    // after release (every control is reset or idle), so the outputs are unchanged.
    parameter integer TREP = `OT_SVC_TREP_D,
    // SVC-MERGE-PR (12-25, opt-in; 0 = as built): valid, data and fault of a p.v merge pass through the core, its beat index
    // pv_c does not: it waits a fixed FX * MLEV + 1 (+ PVX) edges beside it.  A merge core hardened with pin registers
    // answers MPR edges later than its source, so pv_c waits MPR edges more; otherwise a burst of final beats carries the
    // index of the beat MPR later.  P.V words leave MPR edges later (the compiler moves the drain); no port, no core change.
    parameter integer MPR = `OT_SVC_MERGE_PR,
    parameter integer SRXMUT = 0,      // SRX bench negative controls: 1 = output tags not delayed, 2 = load / issue line one
                                       //   stage short, 3 = tile 0's fill rows one stage short (controls on time),
                                       //   4 = the last tile's output wait one stage off (SRXA), 5 = the last tile's
                                       //   transposer bundle tapped one stage off its controls (SRXA),
                                       //   6 = the last tile's P.V bundle one stage short (PVX), 7 = pv_c one stage
                                       //   short (PVX), 8 = the last tile's outputs one stage short (XSX)
    // S81 svc BAND (HARD-S81-SVC-1 11-13, COORD "svc option A", R-CAP-3 point 2; opt-in, 0 = as built): every tile's
    // transposer + head-group tile + p.v merge become ONE module ot_s81_svc_band (u_eng.g_tr[k].g_xb.u_band) with a
    // registered boundary both ways, so the die plan can cut the svc tile into band partitions.  The band captures the
    // SRX-stage bundle once more (+1) and registers its outputs (+1); the output tags wait 2 more: scores +2 and P.V +2
    // against the same p feed, the SRX signature with n = SRX + 2 (the compiler moves PIO / KPV by SRX + 2).
    // Needs SRX >= 1, TRX 1, REPL 2, TILE_S 1, MFAN 1, TD 32, H 8.  The as-built instance names do not move at 0.
    parameter integer BANDX = 0,       // v2: the band's input capture depth (1 = v1); scores +(BANDX + 1)
    parameter integer BANDT = 0,       // edges the band's tile leaves later than as built (OT_S81C_TILE_STAGE: 1): scores and P.V +BANDT
    parameter integer BANDM = 0,       // v2: 1 = merge inputs registered in the band; P.V +(BANDX + 1 + BANDM)
    parameter integer BANDMUT = 0,     // BANDX bench negative controls: 1 = output tags only +1, 2 = band 0's merge tags
                                       //   not captured (one edge early)
    // derived (do not override): tile bundle widths, same formulas as the NBANK / BW localparams below
    parameter integer TX_NB = (NBANKP > 0) ? NBANKP : (((PWORDS >= 2) ? 4 : 3) + ((ILV != 0) ? 1 : 0)),
    parameter integer TX_BW = (TX_NB > 4) ? $clog2(TX_NB) : 2,
    parameter integer TXI = 1 + 1 + TX_BW + 8 + PWORDS*TD*16 + 1 + 1 + TX_BW + TD*18,  // {ib, ibank, iv, ld_w2v, ld_w, ld_grp, ld_bank, ld_mode, ld_v}
    parameter integer TXO = 1 + H*32 + H,                                               // {oflt, oy, ov}
    parameter integer TX_NT = (NTP > 0) ? NTP : NL*(D/TD)                               // tile bundles (physical tiles)
) (
    input  wire                   clk,
    input  wire                   rst_n,
`ifdef OT_SVC_GDX
    input  wire                   cal_sync, cal_ph,     // set the RT2 load calendar's phase (engine idle; same edge as the slice's own calendar)
`endif
    // job
    input  wire                   job_v,
    input  wire [15:0]            job_t,
    output wire                   job_ready,
    // q
    input  wire                   q_v,
    input  wire [D*16-1:0]        q_w,
    output wire                   q_ready,
    // kv rows
    input  wire                   kv_v,
    input  wire [NL-1:0]          kv_m,
    input  wire [NL*(D/32)*265-1:0] kv_w,
    output wire                   kv_ready,
    // scores
    output reg                    sc_v,
    output reg  [15:0]            sc_row,
    output reg  [NL-1:0]          sc_m,
    output reg  [NL*H*32-1:0]     sc_y,
    output reg  [NL*H-1:0]        sc_f,
    input  wire                   sc_cr,
    // probabilities
    input  wire                   p_v,
    input  wire [PWORDS*TD*16-1:0] p_w,
    output wire                   p_ready,
    // pv
    output reg                    pv_v,
    output reg  [7:0]             pv_c,
    output reg  [NL*(D/TD)*H*32-1:0] pv_y,
    output reg  [NL*(D/TD)*H-1:0] pv_f,
    input  wire                   pv_cr,
    // bench visibility
    output wire                   qk_iss,
    output wire                   pv_iss,
    // SVC4 landed engine (TEXT 1): tile bundles; unused (tx_i 0, tx_o ignored) when TEXT 0
    output wire [TX_NT*TXI-1:0] tx_i,
    input  wire [TX_NT*TXO-1:0] tx_o
);
`ifdef OT_SVC_CORE_COPY
    function automatic integer cc_ndig(input integer x);
        cc_ndig = 0;
        for (integer i = 0; i < 9; i = i + 1) if (x > 0) begin cc_ndig = cc_ndig + 1; x = x / 10; end
    endfunction
    localparam integer CC_BD = cc_ndig(`OT_SVC_CC_W);
`endif
`ifdef OT_SVC_SRXB
    localparam [15:0] SRXB = 16'(`OT_SVC_SRXB);
    function automatic integer srxb_max(input integer dummy);
        srxb_max = 0;
        for (integer i = 0; i < 4; i = i + 1) begin
            automatic integer a = ((SRXA[i*4 +: 4] == 4'd0) ? SRX : SRXA[i*4 +: 4]) + SRXB[i*4 +: 4] - SRX;
            if (a > srxb_max) srxb_max = a;
        end
    endfunction
    localparam integer SXX = srxb_max(0);      // trunk stages above SRX
`endif
`ifdef OT_SVC_SRXO
    localparam [15:0] SRXO = 16'(`OT_SVC_SRXO);
    // the stage at which tile k takes the transposer bundle / the load word (as g_x and g_lt do), and whether its own line exists
    function automatic integer srxo_op(input integer k);
        srxo_op = ((SRXA[k*4 +: 4] == 4'd0) ? SRX : SRXA[k*4 +: 4]) `OT_SVC_CC_OP `OT_SVC_AX(k);
        if (SRXMUT == 5 && k == 3) srxo_op = (srxo_op < SRX) ? srxo_op + 1 : srxo_op - 1;
    endfunction
    function automatic integer srxo_lw(input integer k);
        srxo_lw = ((SRXA[k*4 +: 4] == 4'd0) ? SRX : SRXA[k*4 +: 4]) `OT_SVC_CC_LW `OT_SVC_AX(k);
        if (SRXMUT == 2) srxo_lw = (srxo_lw > 1) ? srxo_lw - 1 : srxo_lw + 1;
    endfunction
    function automatic bit srxo_own(input integer k, input integer tap);
        srxo_own = SRXO[k*4 +: 4] != 4'd0 && 32'(SRXO[k*4 +: 4]) <= tap;
    endfunction
`endif
    localparam integer S = D / TD;
    localparam integer NT = NL * S;
    localparam integer G = D / 32;
    localparam integer GW = 265;
    localparam integer ROWW = G * GW;
    localparam integer R = TD / H;
    localparam integer PB = H;                         // p words per full block
    localparam integer DPT = D / NT;
    localparam integer FILLC = TD / NL;                // fill beats per block
    localparam integer DEPTH = (TROWS + NL - 1) / NL;
    localparam integer AW = $clog2(DEPTH);
    localparam integer NBLKMAX = (TROWS + TD - 1) / TD;
    localparam integer MLEV = (NBLKMAX <= 1) ? 1 : $clog2(NBLKMAX);
    localparam integer BKW = (NARROW != 0) ? $clog2(NBLKMAX + 1) + 1 : 16;   // block counter width
    localparam integer NBANK = (NBANKP > 0) ? NBANKP : (((PWORDS >= 2) ? 4 : 3) + ((ILV != 0) ? 1 : 0));
    localparam integer BW = (NBANK > 4) ? $clog2(NBANK) : 2;
    localparam integer BD = (NBANK <= 4) ? 4 : (1 << $clog2(NBANK));   // block -> bank table entries
    localparam integer LA = (NBANKP == 0) ? 3 : NBANK - 1;           // p-load lookahead, blocks (3 as built)
    localparam integer LVT = $clog2(TD / 8);
    localparam integer FX = (FPLX > 0) ? FPLX : FPL;         // lane-tree / merge add latency
    localparam integer TLAT = 3 + FML + FPL * (7 + LVT);   // tile: input -> ov (27 + 3 LVT as built)
    // SVC-ENG-XS (FABLE-UNC-S81-SVC 11-23, OPUS-FIX-S81-SVC-R9 ruling (b); -DOT_SVC_ENG_XS, undefined = as built): two
    // kept plain register stages in this soft parent, between the hard cores, no hierarchy change:
    //   g_t[k].g_ts.g_xsi  one copy per tile of EVERY tile input (transposer operands eib -> ib with its issue line
    //                      iv / ibank, and the load line ld_* / ld_w, so load and issue keep their order): tile +1;
    //   g_v1.g_xso[k]      one copy per merge half (H/2 heads) of the tile outputs oy / oflt, ov per tile, ahead of the
    //                      H4 merges and the score lanes: +1.
    // The tags wait 2 more (XSD), exactly like TLX; nothing else moves.  Seen from outside this is the SRX signature
    // with n = SRX + 2: scores +2, the p feed +2 (compiler PIO), P.V +4.
`ifdef OT_SVC_ENG_XS
    localparam integer XSD = 2;
`else
    localparam integer XSD = 0;
`endif
    localparam integer LS = (S <= 1) ? 0 : $clog2(S);  // lane-tree levels
    localparam integer NTQ = (NTP > 0) ? NTP : NT;      // ATTN1: physical tiles
    localparam integer V = NT / NTQ;                    // virtual tiles per physical tile (1 = as built)
    localparam integer VX = (V > 1 && NMUT != 3) ? V : 0;            // bank-guard growth: sub-beat k reaches its tile 1 + k cycles late
    localparam integer VT = (V > 1) ? V + 1 : 0;        // tag growth: input shift chain 1 + re-assembly V

    // write-after-read guards (cycles from an issue decision to a load of the same bank)
    function automatic integer skew(input integer i);
        skew = (i == 0) ? 0 : FPL * (i - 1);
    endfunction
    function automatic integer guard_p(input integer dummy);
        integer g, j, m, best;
        begin
            best = 0;
            for (g = 0; g < PB; g = g + 1) begin
                m = 0;
                for (j = 0; j < R; j = j + 1)
                    if (skew((R * g + j) % 8) > m) m = skew((R * g + j) % 8);
                if (m - g / PWORDS > best) best = m - g / PWORDS;
            end
            guard_p = best + 1;
        end
    endfunction
    localparam integer GUARD_P = guard_p(0);
    // the last skewed read of a bank is skew(7) cycles after the first (+2: the
    // load's pipeline offset; 20 as built)
    localparam integer GUARD_Q = skew(7) + 2;
    localparam integer XD = (REPL >= 2) ? 1 : 0;      // REPL = 2: extra decision -> copy/read stage
    localparam integer CNTW = $clog2(GUARD_Q + 3 + VX);  // holds GUARD_Q + 1 + XD + VX (5 as built)
    generate
        if (NSTAGE != 1 && !(NSTAGE == 2 && ILV != 0) && !(NSTAGE == 3 && ILV != 0 && SRX > 0)) begin : g_bad_nstage
            initial $error("ot_hdc_v41x_attn: NSTAGE must be 1, 2 with ILV = 1, or 3 with ILV = 1 and SRX > 0");
        end
        if (REPL != 0 && ILV == 0) begin : g_bad_repl
            initial $error("ot_hdc_v41x_attn: REPL = 1 needs ILV = 1");
        end
        if (NTQ != NT && (S != 1 || (NT % NTQ) != 0 || V > 255)) begin : g_bad_ntp
            initial $error("ot_hdc_v41x_attn_s: NTP < NT needs D = TD (S = 1) and NT %% NTP == 0");
        end
        if (TX_NT != NTQ) begin : g_bad_txnt
            initial $error("ot_hdc_v41x_attn_s: TX_NT is a derived parameter, do not override it");
        end
        if (SRX != 0 && (SRX < 0 || SRX > 16 || TRX == 0 || REPL < 2 || NSTAGE < 2 || S != 1 || V != 1 || TEXT != 0 ||
                         PHYS != 0 || NT > 16)) begin : g_bad_srx
            initial $error("ot_hdc_v41x_attn_s: SRX 1..16 needs TRX 1, REPL 2, NSTAGE 2, S 1, V 1, TEXT 0, PHYS 0, NT <= 16");
        end
        if (XSX < 0 || XSX > 15 || (XSX > 0 && (V != 1 || BANDX != 0))) begin : g_bad_xsx
            initial $error("ot_s81_svc_attn_s: XSX must be 0 .. 15 and needs V = 1, BANDX 0");
        end
        if (PVX < 0 || PVX > 15 || (PVX > 0 && PV_CRED != 0)) begin : g_bad_pvx
            initial $error("ot_s81_svc_attn_s: PVX must be 0 .. 15 and needs PV_CRED 0");
        end
`ifdef OT_SVC_CORE_COPY
        if (SRXA == 64'd0) begin : g_bad_cc
            $error("ot_s81_svc_attn_s: OT_SVC_CORE_COPY needs SRXA (the taps move towards the source)");
        end
`ifndef OT_SVC_H8_REUSE_RT2
        begin : g_bad_cc_tile
            $error("ot_s81_svc_attn_s: OT_SVC_CORE_COPY needs the tile of OT_SVC_H8_REUSE_RT2");
        end
`endif
        for (genvar gc = 0; gc < NT; gc = gc + 1) begin : g_chk_cc
            if (((SRXA[gc*4 +: 4] == 4'd0) ? SRX : SRXA[gc*4 +: 4]) `OT_SVC_AX(gc) < 2 + CC_BD) begin : g_bad
                $error("ot_s81_svc_attn_s: OT_SVC_CORE_COPY needs every tap a_k >= 2 + the stages of OT_SVC_CC_W");
            end
        end
`endif
`ifdef OT_SVC_SRXB
        if (SRXA == 64'd0 || SXX > XSX || NT != 4) begin : g_bad_srxb
            $error("ot_s81_svc_attn_s: OT_SVC_SRXB needs SRXA, four tiles and a_k <= SRX + XSX");
        end
`endif
`ifdef OT_SVC_SRXO
        if (SRXA == 64'd0 || NT != 4 || S != 1 || G != 1 || SRXT != 1024'd0 || SRXO[3:0] != 4'd0) begin : g_bad_srxo
            $error("ot_s81_svc_attn_s: OT_SVC_SRXO needs SRXA, four tiles, no SRXT, and digit 0 for tile 0 (the shared line)");
        end
`endif
        if (SRXA != 64'd0 && (SRX < 2 || TREP == 0 || V != 1 || TEXT != 0 || BANDX != 0)) begin : g_bad_srxa
            initial $error("ot_s81_svc_attn_s: SRXA needs SRX >= 2, TREP != 0, V 1, TEXT 0, BANDX 0");
        end
        for (genvar gc = 0; gc < NT; gc = gc + 1) begin : g_chk_srxa   // own genvar: gk is declared further down (slang: use before declaration)
            if (SRXA != 64'd0 && SRXA[gc*4 +: 4] > SRX) begin : g_bad
                initial $error("ot_s81_svc_attn_s: SRXA tap must be 1 .. SRX (0 = SRX)");
            end
        end
        if (BANDX != 0 && (SRX < 1 || TRX == 0 || REPL < 2 || TILE_S == 0 || MFAN == 0 || TD != 32 || H != 8 ||
                           SRXMUT == 3)) begin : g_bad_band
            initial $error("ot_s81_svc_attn_s: BANDX needs SRX >= 1, TRX 1, REPL 2, TILE_S 1, MFAN 1, TD 32, H 8");
        end
        if (XSD != 0 && (BANDX != 0 || TEXT != 0 || TILE_S == 0 || PHYS != 0 || (H % 2) != 0 || NT != NTQ)) begin : g_bad_xs
            initial $error("ot_s81_svc_attn_s: OT_SVC_ENG_XS needs BANDX 0, TEXT 0, TILE_S 1, PHYS 0, even H, NTP 0");
        end
        if (!(PWORDS == 1 || (PWORDS == 2 && (PB % 2) == 0))) begin : g_bad_pwords
            initial $error("ot_hdc_v41x_attn: PWORDS must be 1, or 2 with an even word count per block");
        end
    endgenerate

    // ================= controller =================
    // ILV = 0: one job at a time (act, T, nblk, phase_pv).
    // ILV = 1: two job contexts.  The FRONT job (act, T, nblk, reuse_f, phase_pv = its q.k has issued) loads its
    // q set and KV rows and issues q.k; the BACK job (act_b, T_b, nblk_b) loads probability blocks, fills the
    // transposers and issues p.v.  A front job whose q.k has issued moves to the back when the back is free, and
    // the front then accepts the next job.  Shared resources, per cycle:
    //   tile issue slot  p.v first when ready, else q.k   (a p.v beat enters the E register one cycle after its
    //                    decision, like a q.k beat, so the two never meet there)
    //   buffer read port fill first when allowed (at most two blocks ahead of p.v), else q.k
    //   stationary load  p word first, else q word  (q_ready drops for a cycle a p word is accepted)
    //   stationary banks NBANK = 4 (PWORDS = 1) or 5 (PWORDS = 2): the p.v blocks' banks plus one q set; a new
    //                    set takes the lowest free bank whose write-after-read guard has expired.
    reg  [BKW-1:0] fill_blk_d;
    reg  [7:0]    fill_cnt_d;
    reg           rd_qk, rd_fill;
    wire          fill_wr = rd_fill;
    reg        act;
    reg [15:0] T;
    reg [BKW-1:0] nblk;
    reg        phase_pv;
    reg        reuse_f;               // ILV: the front job keeps the staged rows (job_t[15])
    reg        act_b;                 // ILV: back job
    reg        fbuf, bbuf;            // NSTAGE = 2: staging buffer of the front / back job
    // NSTAGE = 3 (S81-A1, SRX > 0 only; S81-ARCH-RTL-2 11-11): a third staging buffer and a MID job slot, so a front
    // job whose q.k is done hands to MID while the back job still drains its P.V; the next job is accepted at once.
    // This covers the SRX round-trip (scores out -> SU -> p in grows by SRX) that otherwise slips back-to-back jobs.
    // Buffers rotate 0 -> 1 -> 2 in job order: at most three jobs (front, mid, back) are in flight.
    reg        act_m;
    reg [15:0] T_m;
    reg [BKW-1:0] nblk_m;
    reg [1:0]  fb3, bb3, mb3;
    reg [15:0] T_b;
    reg [BKW-1:0] nblk_b;
    reg [15:0] wptr;                  // rows written
    reg [15:0] qk_row;                // next q.k row base
    reg [7:0]  q_cnt;                 // q words loaded
    reg [BW-1:0] q_bank;
    reg [BW-1:0] next_bank;
    reg [NBANK-1:0] held;
    reg [CNTW-1:0] bcnt [0:NBANK-1];
    reg [7:0]  sc_cred;
    reg [7:0]  pv_cred;
    // p loads
    reg [BKW-1:0] pl_blk;                // block being loaded
    reg [7:0]  pl_word;               // word within it
    reg [BW-1:0] pl_bank;
    reg [BW-1:0] blk_bank [0:BD-1];   // bank of block (index mod BD)
    // fills
    reg [BKW-1:0] fl_blk;
    reg [7:0]  fl_cnt;
    reg [BKW-1:0] filled_upto;           // blocks whose transposer fill is complete
    // p.v issue
    reg [BKW-1:0] iss_blk;
    reg [7:0]  iss_c;

    // the p side's job (ILV: the back job)
    wire [15:0] T_p = (ILV != 0) ? T_b : T;
    wire [BKW-1:0] nblk_p = (ILV != 0) ? nblk_b : nblk;
    wire        p_side = (ILV != 0) ? act_b : (act && (q_cnt == H));
    wire        pv_side = (ILV != 0) ? act_b : (act && phase_pv);
    wire [15:0] job_rows = (ILV != 0) ? {1'b0, job_t[14:0]} : job_t;

    wire [15:0] blk_rows0 = pl_blk * TD;                     // first row of the loading block
    wire [15:0] words_blk = ((T_p - blk_rows0) >= TD) ? PB : ((T_p - blk_rows0 + R - 1) / R);
    // bank allocation: ILV = 0 round robin (next_bank); ILV = 1 the lowest free bank
    localparam integer P_THR = GUARD_Q - GUARD_P + 1;
    reg [BW-1:0] q_alloc, p_alloc;
    reg          q_alloc_ok, p_alloc_ok;
    integer ab;
    always @* begin
        q_alloc = {BW{1'b0}}; p_alloc = {BW{1'b0}}; q_alloc_ok = 1'b0; p_alloc_ok = 1'b0;
        for (ab = NBANK - 1; ab >= 0; ab = ab - 1) begin
            if (!held[ab] && (bcnt[ab] == 0)) begin q_alloc = ab[BW-1:0]; q_alloc_ok = 1'b1; end
            if (!held[ab] && (bcnt[ab] <= P_THR)) begin p_alloc = ab[BW-1:0]; p_alloc_ok = 1'b1; end
        end
    end
    wire [BW-1:0] nb_q = (ILV != 0) ? q_alloc : next_bank;
    wire [BW-1:0] nb_p = (ILV != 0) ? p_alloc : next_bank;
    wire q_bank_ok = (ILV != 0) ? q_alloc_ok : (!held[next_bank] && (bcnt[next_bank] == 0));
    wire p_bank_ok = (ILV != 0) ? p_alloc_ok : (!held[next_bank] && (bcnt[next_bank] <= P_THR));

    assign job_ready = !act;
    wire job_go = job_v && job_ready;
    // p words: a new block needs a free bank and at most 3 blocks between the issuing and the loading one
    // Private static-calendar candidate; producer and compiler must select the same define.
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    // Native H8 reuse serializes a P packet into two H16-RT2 load cycles.
    // Every odd load phase is statically reserved for replay, whether or not
    // the preceding slot carried a P packet. Q loads use the same fixed slots.
    // This is a known II=2 resource calendar; the native programme must issue
    // on these slots. No new credit/queue or request-dependent issue rule.
    wire rt2_load_slot;
`ifdef OT_ATTN_HCORE
`ifdef OT_SVC_H8_REUSE_RT2
    generate if (H == 8) begin : g_rt2_load_calendar
        ot_s81_svc_rt2_load_calendar u_calendar (.clk(clk), .rst_n(rst_n),
`ifdef OT_SVC_GDX
            .sync(cal_sync), .sync_ph(cal_ph),
`endif
            .load_slot(rt2_load_slot));
    end else begin : g_rt2_load_calendar_other_h
        assign rt2_load_slot = 1'b1;
    end endgenerate
`else
    assign rt2_load_slot = 1'b1;
`endif
`else
    assign rt2_load_slot = 1'b1;
`endif
    wire p_ready_i = rt2_load_slot && p_side && (pl_blk < nblk_p) && ((pl_word != 0) || (p_bank_ok && (pl_blk < iss_blk + LA)));
`else
    wire p_ready_i = p_side && (pl_blk < nblk_p) && ((pl_word != 0) || (p_bank_ok && (pl_blk < iss_blk + LA)));
`endif
    // REPL: a 2-entry skid between the p port and the loader, so p_ready and q_ready come from registers
    // only (no p_v -> q_ready path); a p word reaches the loader one cycle after its handshake
    wire p_v_i;
    wire [PWORDS*TD*16-1:0] p_w_i;
    generate if (REPL != 0) begin : g_pskid
        // two fixed slots: a push writes slot wp, the loader reads slot rp; a pop only moves rp (no wide mux enable
        // behind the loader's accept logic)
        reg [1:0] sk_n;
        reg       wp, rp;
        reg [PWORDS*TD*16-1:0] sk0, sk1;
        wire push = p_v && p_ready, pop = p_v_i && p_ready_i;
        assign p_ready = (sk_n != 2'd2);
        assign p_v_i = (sk_n != 2'd0);
        assign p_w_i = rp ? sk1 : sk0;
        always @(posedge clk or negedge rst_n) begin
            if (!rst_n) begin sk_n <= 2'd0; wp <= 1'b0; rp <= 1'b0; end
            else begin
                sk_n <= sk_n + (push ? 2'd1 : 2'd0) - (pop ? 2'd1 : 2'd0);
                if (push) wp <= !wp;
                if (pop) rp <= !rp;
            end
        end
        always @(posedge clk) begin
            if (push && !wp) sk0 <= p_w;
            if (push && wp) sk1 <= p_w;
        end
    end else begin : g_pdirect
        assign p_ready = p_ready_i;
        assign p_v_i = p_v;
        assign p_w_i = p_w;
    end endgenerate
    wire p_go = p_v_i && p_ready_i;
    wire p_last_word = p_go && ((PWORDS == 1) ? (pl_word + 1 == words_blk) : ({8'd0, pl_word} + PWORDS >= words_blk));
    wire p_w2v = (PWORDS > 1) && ({8'd0, pl_word} + 1 < words_blk);   // second word of the pair is live
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    assign q_ready = rt2_load_slot && act && (q_cnt < H) && ((q_cnt != 0) || q_bank_ok) && !((ILV != 0) && p_go);
`else
    assign q_ready = act && (q_cnt < H) && ((q_cnt != 0) || q_bank_ok) && !((ILV != 0) && p_go);
`endif
    wire q_go = q_v && q_ready;
    // ILV: a job without the reuse flag rewrites the staging only once the back job's fills are done
    assign kv_ready = act && (wptr < T) && ((ILV == 0) || (NSTAGE >= 2) || reuse_f || !act_b || (fl_blk >= nblk_b));
    wire kv_go = kv_v && kv_ready;

    // p.v issue
    wire iss_loaded = (pl_blk > iss_blk) || (p_last_word && (pl_blk == iss_blk));
    wire iss_final = (iss_blk + 1 == nblk_p);
    // ATTN1 (V > 1): the tile issue slot is free once every V cycles (a beat occupies its physical tile V sub-beats)
    reg  [7:0] vbusy;
    wire       vfree = (V == 1) || (vbusy == 8'd0);
    wire pv_go_raw = pv_side && (iss_blk < nblk_p) && iss_loaded && (filled_upto > iss_blk) &&
                 (!iss_final || (PV_CRED == 0) || (pv_cred != 0)) && vfree;
    wire pv_go = pv_go_raw;
    wire fl_half_free = (fl_blk < iss_blk + 2) || ((fl_blk == iss_blk + 2) && pv_go_raw && (iss_c + 1 == DPT));
    wire fl_go = pv_side && (fl_blk < nblk_p) && fl_half_free;
    // q.k issue (ILV: after the fill and the p.v beat of the cycle)
    wire qk_rows_ok = (wptr >= T) || (qk_row + NL <= wptr);
    wire qk_go = act && !phase_pv && (q_cnt == H) && (qk_row < T) && qk_rows_ok && ((SC_CRED == 0) || (sc_cred != 0)) && vfree &&
                 !((ILV != 0) && (((NSTAGE == 1) && fl_go) || pv_go));
    wire [BW-1:0] iss_bank = (pl_blk == iss_blk) ? ((pl_word == 0) ? nb_p : pl_bank) : blk_bank[iss_blk % BD];
    assign qk_iss = qk_go;
    assign pv_iss = pv_go;
    // ILV: back takes the front job when the front's q.k has issued and the back is free
    wire hand = (ILV != 0) && act && phase_pv && !act_b && !((NSTAGE == 3) && act_m);
    wire mb = (NSTAGE == 3) && act_m && !act_b;                                  // NSTAGE 3: mid -> back
    wire fm = (NSTAGE == 3) && act && phase_pv && (act_b ? !act_m : act_m);      // NSTAGE 3: front -> mid
    wire [1:0] fb3_n = (fb3 == 2'd2) ? 2'd0 : fb3 + 2'd1;

    integer b;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            act <= 1'b0; T <= 16'd0; nblk <= 16'd0; phase_pv <= 1'b0; wptr <= 16'd0; qk_row <= 16'd0;
            q_cnt <= 8'd0; q_bank <= {BW{1'b0}}; next_bank <= {BW{1'b0}}; held <= {NBANK{1'b0}};
            for (b = 0; b < NBANK; b = b + 1) bcnt[b] <= {CNTW{1'b0}};
            sc_cred <= SC_CRED; pv_cred <= PV_CRED;
            pl_blk <= 16'd0; pl_word <= 8'd0; pl_bank <= {BW{1'b0}};
            fl_blk <= 16'd0; fl_cnt <= 8'd0; filled_upto <= 16'd0; iss_blk <= 16'd0; iss_c <= 8'd0;
            reuse_f <= 1'b0; act_b <= 1'b0; T_b <= 16'd0; nblk_b <= 16'd0; fbuf <= 1'b0; bbuf <= 1'b0;
            act_m <= 1'b0; T_m <= 16'd0; nblk_m <= '0; fb3 <= 2'd0; bb3 <= 2'd0; mb3 <= 2'd0;
            vbusy <= 8'd0;
        end else begin
            if (V > 1) vbusy <= (qk_go || pv_go) ? 8'(V - 1 - ((NMUT == 2) ? 1 : 0)) : ((vbusy != 8'd0) ? vbusy - 8'd1 : 8'd0);
            for (b = 0; b < NBANK; b = b + 1)
                if (bcnt[b] != 0) bcnt[b] <= bcnt[b] - 1'b1;
            if (job_go) begin
                act <= 1'b1; T <= job_rows; nblk <= (job_rows + TD - 1) / TD; phase_pv <= 1'b0;
                qk_row <= 16'd0; q_cnt <= 8'd0;
                if (ILV == 0) begin
                    wptr <= 16'd0;
                    pl_blk <= 16'd0; pl_word <= 8'd0; fl_blk <= 16'd0; fl_cnt <= 8'd0; filled_upto <= 16'd0;
                    iss_blk <= 16'd0; iss_c <= 8'd0;
                end else begin
                    reuse_f <= job_t[15] && (NSTAGE == 1);
                    if (!job_t[15] || (NSTAGE != 1)) wptr <= 16'd0;
                end
            end
            if (hand) begin
                act_b <= 1'b1; T_b <= T; nblk_b <= nblk; act <= 1'b0; phase_pv <= 1'b0;
                if (NSTAGE >= 2) begin bbuf <= fbuf; fbuf <= !fbuf; end
                if (NSTAGE == 3) begin bb3 <= fb3; fb3 <= fb3_n; end
                pl_blk <= 16'd0; pl_word <= 8'd0; fl_blk <= 16'd0; fl_cnt <= 8'd0; filled_upto <= 16'd0;
                iss_blk <= 16'd0; iss_c <= 8'd0;
            end
            if (mb) begin
                act_b <= 1'b1; T_b <= T_m; nblk_b <= nblk_m; bb3 <= mb3; act_m <= 1'b0;
                pl_blk <= 16'd0; pl_word <= 8'd0; fl_blk <= 16'd0; fl_cnt <= 8'd0; filled_upto <= 16'd0;
                iss_blk <= 16'd0; iss_c <= 8'd0;
            end
            if (fm) begin
                act_m <= 1'b1; T_m <= T; nblk_m <= nblk; mb3 <= fb3; fb3 <= fb3_n; act <= 1'b0; phase_pv <= 1'b0;
            end
            // q set
            if (q_go) begin
                if (q_cnt == 0) begin
                    q_bank <= nb_q;
                    held[nb_q] <= 1'b1;
                    next_bank <= (next_bank == NBANK - 1) ? {BW{1'b0}} : next_bank + 1'b1;
                end
                q_cnt <= q_cnt + 1'b1;
            end
            if (kv_go) wptr <= wptr + ((kv_m == {NL{1'b1}}) ? NL : count_ones(kv_m));
            if (qk_go) begin
                qk_row <= qk_row + NL;
                bcnt[q_bank] <= GUARD_Q + 1 + XD + VX;
                if (qk_row + NL >= T) begin
                    phase_pv <= 1'b1;
                    held[q_bank] <= 1'b0;
                end
            end
            if (SC_CRED != 0) begin
                if (sc_cr && !qk_go) sc_cred <= sc_cred + 1'b1;
                else if (!sc_cr && qk_go) sc_cred <= sc_cred - 1'b1;
            end
            // p words
            if (p_go) begin
                if (pl_word == 0) begin
                    pl_bank <= nb_p;
                    blk_bank[pl_blk % BD] <= nb_p;
                    held[nb_p] <= 1'b1;
                    next_bank <= (next_bank == NBANK - 1) ? {BW{1'b0}} : next_bank + 1'b1;
                end
                if (p_last_word) begin
                    pl_blk <= pl_blk + 1'b1;
                    pl_word <= 8'd0;
                end else begin
                    pl_word <= pl_word + PWORDS;
                end
            end
            // fills
            if (fl_go) begin
                if (fl_cnt + 1 == FILLC) begin
                    fl_cnt <= 8'd0;
                    fl_blk <= fl_blk + 1'b1;
                end else begin
                    fl_cnt <= fl_cnt + 1'b1;
                end
            end
            if (fill_wr && (fill_cnt_d + 1 == FILLC)) filled_upto <= fill_blk_d + 1'b1;
            // p.v issue (ILV: its operands are read one cycle later, so the bank's guard is one cycle longer)
            if (pv_go) begin
                bcnt[iss_bank] <= ((ILV != 0) ? GUARD_Q + 1 : GUARD_Q) + XD + VX;
                if (iss_c + 1 == DPT) begin
                    iss_c <= 8'd0;
                    iss_blk <= iss_blk + 1'b1;
                    held[iss_bank] <= 1'b0;
                    if (iss_final) begin
                        if (ILV == 0) act <= 1'b0;
                        else act_b <= 1'b0;
                    end
                end else begin
                    iss_c <= iss_c + 1'b1;
                end
            end
            if (PV_CRED != 0) begin
                if (pv_cr && !(pv_go && iss_final)) pv_cred <= pv_cred + 1'b1;
                else if (!pv_cr && pv_go && iss_final) pv_cred <= pv_cred - 1'b1;
            end
        end
    end

    // ILV: the p.v beat enters the E register one cycle after its decision
    reg              pv_go_d;
    reg [BW-1:0]     iss_bank_d;
    reg              iss_final_d;
    reg [BKW-1:0]    iss_blk_d;
    reg [7:0]        iss_c_d;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) pv_go_d <= 1'b0;
        else pv_go_d <= (ILV != 0) && pv_go;
    end
    always @(posedge clk) begin
        iss_bank_d <= iss_bank; iss_final_d <= iss_final; iss_blk_d <= iss_blk; iss_c_d <= iss_c;
    end
    // REPL = 2: a second stage
    reg              pv_go_dd;
    reg [BW-1:0]     iss_bank_dd;
    reg              iss_final_dd;
    reg [BKW-1:0]    iss_blk_dd;
    reg [7:0]        iss_c_dd;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) pv_go_dd <= 1'b0;
        else pv_go_dd <= (XD != 0) && pv_go_d;
    end
    always @(posedge clk) begin
        iss_bank_dd <= iss_bank_d; iss_final_dd <= iss_final_d; iss_blk_dd <= iss_blk_d; iss_c_dd <= iss_c_d;
    end
    wire             pv_e = (XD != 0) ? pv_go_dd : (ILV != 0) ? pv_go_d : pv_go;
    wire [BW-1:0]    e_iss_bank = (XD != 0) ? iss_bank_dd : (ILV != 0) ? iss_bank_d : iss_bank;
    wire             e_iss_final = (XD != 0) ? iss_final_dd : (ILV != 0) ? iss_final_d : iss_final;
    wire [BKW-1:0]   e_iss_blk = (XD != 0) ? iss_blk_dd : (ILV != 0) ? iss_blk_d : iss_blk;
    wire [7:0]       e_iss_c = (XD != 0) ? iss_c_dd : (ILV != 0) ? iss_c_d : iss_c;
    function automatic [15:0] count_ones(input [NL-1:0] m);
        integer i;
        begin
            count_ones = 16'd0;
            for (i = 0; i < NL; i = i + 1) count_ones = count_ones + m[i];
        end
    endfunction

    // ================= staging buffer =================
    genvar gl, gs, gk, gh;
    // one read per sub-bank per cycle: q.k rows or a fill beat
    wire [AW-1:0] rd_addr = qk_go ? AW'(qk_row / NL) : AW'(fl_blk * FILLC + fl_cnt);
    wire [15:0]   rd_row0 = qk_go ? qk_row : (fl_blk * TD + fl_cnt * NL);
    wire [NL*ROWW-1:0] rd_q;           // NSTAGE = 1: the one read port
    wire [NL*ROWW-1:0] rd_q_qk, rd_q_fl;   // q.k rows / fill rows (NSTAGE = 2: two buffers, read concurrently)
    wire [NL*ROWW-1:0] st_q0, st_q1;       // NSTAGE = 2: the two buffers' read data (TRX: muxed per tile)
    wire               st_fbuf_r, st_bbuf_r;
    wire [NL*ROWW-1:0] st_q2;              // NSTAGE = 3
    wire [1:0]         st_fb3_r, st_bb3_r;
    reg  [15:0]   rd_r0;
    reg  [AW-1:0] rd_addr_r;          // REPL = 2: the staging read one cycle after the decision
    reg           rd_qk2;
    reg  [BW-1:0] rd_bank2;
    reg  [15:0]   rd_r0_2, rq_r0_2;
    reg  [NL-1:0] fpad_d1;
    integer pi2;
    reg  [BW-1:0] rd_bank;
    // row index of the q.k read and of the fill read (NSTAGE = 1: the shared read's)
    wire [15:0]   row_qk_c = (NSTAGE >= 2) ? qk_row : rd_row0;
    wire [15:0]   row_fl_c = (NSTAGE >= 2) ? (fl_blk * TD + fl_cnt * NL) : rd_row0;
    reg  [15:0]   rq_r0, rf_r0;
    wire [15:0]   r0_qk = (NSTAGE >= 2) ? rq_r0 : rd_r0;
    wire [15:0]   r0_fl = (NSTAGE >= 2) ? rf_r0 : rd_r0;
    generate if (NSTAGE == 3) begin : g_stage3
        reg [1:0] fb_r, bb_r, fb_rr, bb_rr;
        wire [NL*ROWW-1:0] q0, q1, q2;
        wire [AW-1:0] qa_c = AW'(qk_row / NL), fa_c = AW'(fl_blk * FILLC + fl_cnt);
        reg  [AW-1:0] qa_r, fa_r;
        reg  [2:0]    sf_r;
        wire [2:0]    sf_c = {act_b && (bb3 == 2'd2), act_b && (bb3 == 2'd1), act_b && (bb3 == 2'd0)};
        always @(posedge clk) begin
            qa_r <= qa_c; fa_r <= fa_c; sf_r <= sf_c; fb_r <= fb3; bb_r <= bb3; fb_rr <= fb_r; bb_rr <= bb_r;
        end
        wire [AW-1:0] qa = (XD != 0) ? qa_r : qa_c, fa = (XD != 0) ? fa_r : fa_c;
        wire [2:0]    sf = (XD != 0) ? sf_r : sf_c;
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage0 (
            .clk(clk), .wr_en({NL{kv_go && (fb3 == 2'd0)}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr(sf[0] ? fa : qa), .rd_data(q0));
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage1 (
            .clk(clk), .wr_en({NL{kv_go && (fb3 == 2'd1)}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr(sf[1] ? fa : qa), .rd_data(q1));
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage2 (
            .clk(clk), .wr_en({NL{kv_go && (fb3 == 2'd2)}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr(sf[2] ? fa : qa), .rd_data(q2));
        wire [1:0] fsel = (XD != 0) ? fb_rr : fb_r, bsel = (XD != 0) ? bb_rr : bb_r;
        assign rd_q_qk = (fsel == 2'd2) ? q2 : (fsel == 2'd1) ? q1 : q0;
        assign rd_q_fl = (bsel == 2'd2) ? q2 : (bsel == 2'd1) ? q1 : q0;
        assign st_q0 = q0; assign st_q1 = q1; assign st_q2 = q2; assign st_fbuf_r = fb_r[0]; assign st_bbuf_r = bb_r[0];
        assign st_fb3_r = fb_r; assign st_bb3_r = bb_r;
        assign rd_q = rd_q_qk;
    end else if (NSTAGE >= 2) begin : g_stage2
        reg fbuf_r, bbuf_r;
        wire [NL*ROWW-1:0] q0, q1;
        wire [AW-1:0] qa_c = AW'(qk_row / NL), fa_c = AW'(fl_blk * FILLC + fl_cnt);
        reg  [AW-1:0] qa_r, fa_r;
        reg           s0f_r, s1f_r, fbuf_rr, bbuf_rr;
        always @(posedge clk) begin
            qa_r <= qa_c; fa_r <= fa_c; s0f_r <= act_b && !bbuf; s1f_r <= act_b && bbuf;
            fbuf_rr <= fbuf_r; bbuf_rr <= bbuf_r;
        end
        wire [AW-1:0] qa = (XD != 0) ? qa_r : qa_c, fa = (XD != 0) ? fa_r : fa_c;
        wire s0f = (XD != 0) ? s0f_r : (act_b && !bbuf), s1f = (XD != 0) ? s1f_r : (act_b && bbuf);
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage0 (
            .clk(clk), .wr_en({NL{kv_go && !fbuf}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr(s0f ? fa : qa), .rd_data(q0));
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage1 (
            .clk(clk), .wr_en({NL{kv_go && fbuf}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr(s1f ? fa : qa), .rd_data(q1));
        always @(posedge clk) begin fbuf_r <= fbuf; bbuf_r <= bbuf; end
        assign rd_q_qk = ((XD != 0) ? fbuf_rr : fbuf_r) ? q1 : q0;
        assign rd_q_fl = ((XD != 0) ? bbuf_rr : bbuf_r) ? q1 : q0;
        assign st_q0 = q0; assign st_q1 = q1; assign st_fbuf_r = fbuf_r; assign st_bbuf_r = bbuf_r;
        assign st_q2 = q0; assign st_fb3_r = {1'b0, fbuf_r}; assign st_bb3_r = {1'b0, bbuf_r};
        assign rd_q = rd_q_qk;
    end else begin : g_stage1
        ot_hdc_v41x_attn_staging #(.D(D), .NL(NL), .TROWS(TROWS), .SRAM_MACRO(SRAM_MACRO)) u_stage (
            .clk(clk), .wr_en({NL{kv_go}} & kv_m), .wr_addr(AW'(wptr / NL)), .wr_data(kv_w),
            .rd_addr((XD != 0) ? rd_addr_r : rd_addr), .rd_data(rd_q));
        assign rd_q_qk = rd_q;
        assign rd_q_fl = rd_q;
        assign st_q0 = rd_q; assign st_q1 = rd_q; assign st_fbuf_r = 1'b0; assign st_bbuf_r = 1'b0;
        assign st_q2 = rd_q; assign st_fb3_r = 2'd0; assign st_bb3_r = 2'd0;
    end endgenerate
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin rd_qk <= 1'b0; rd_fill <= 1'b0; end
        else begin rd_qk <= qk_go; rd_fill <= fl_go && ((NSTAGE >= 2) || !qk_go); end
    end
    always @(posedge clk) begin
        rd_r0 <= rd_row0; fill_blk_d <= fl_blk; fill_cnt_d <= fl_cnt; rd_bank <= q_bank;
        rq_r0 <= qk_row; rf_r0 <= fl_blk * TD + fl_cnt * NL;
        rd_addr_r <= rd_addr;
        rd_bank2 <= rd_bank; rd_r0_2 <= rd_r0; rq_r0_2 <= rq_r0;
        for (pi2 = 0; pi2 < NL; pi2 = pi2 + 1) fpad_d1[pi2] <= (row_fl_c + pi2) >= T_p;
    end
    // REPL = 2: the q.k read data and its tags arrive one cycle later (declarations above)
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) rd_qk2 <= 1'b0;
        else rd_qk2 <= (XD != 0) && rd_qk;
    end
    wire          rd_qk_s = (XD != 0) ? rd_qk2 : rd_qk;
    wire [BW-1:0] rd_bank_s = (XD != 0) ? rd_bank2 : rd_bank;
    wire [15:0]   r0_qk_s = (XD != 0) ? ((NSTAGE >= 2) ? rq_r0_2 : rd_r0_2) : r0_qk;

    // element of dim x (0..31) of a group word, {pad, fmt, code, scale}
    function automatic [17:0] elem(input [GW-1:0] gw, input integer x, input pad);
        begin
            if (gw[264]) elem = {pad, 1'b1, 4'd0, gw[4*x +: 4], gw[128 + 8*(x/16) +: 8]};
            else         elem = {pad, 1'b0, gw[8*x +: 8], gw[263:256]};
        end
    endfunction

    // ================= tile inputs (E1 register) =================
    reg              e_ld_v, e_ld_mode, e_ld_w2v;
    reg [BW-1:0]     e_ld_bank;
    reg [7:0]        e_ld_grp;
    reg [PWORDS*TD*16-1:0] e_p_w;
    reg [D*16-1:0]   e_q_w;
    reg              e_iv, e_pv;
    reg [BW-1:0]     e_ibank;
    reg [NT*TD*18-1:0] e_ib_c;         // REPL = 0: one E register for the issue operands
    wire [NT*TD*18-1:0] e_ib;          // REPL = 1: per-tile registers (g_tr[*].g_rx.e_ib_t)
    // tags carried to the outputs
    reg [15:0]       e_row0;
    reg [NL-1:0]     e_mask;
    reg              e_fin;
    reg [MLEV-1:0]   e_blk;
    reg [7:0]        e_c;

    // transposers (ot_hdc_v41x_attn_tr): per tile 2 halves x TD rows x DPT dims of 18-bit elements.
    // REPL = 1: every tile registers its own copy of the p.v read index (block half, dim), of the q.k/p.v
    // select, of the fill write index/enable and of the pad flags, from the controller's values on the same
    // edge as the shared _d copies (so no cycle moves), and holds its own E operand register.
    wire [NT*TD*18-1:0] tr_col;
    // BANDX: the band outputs (registered in ot_s81_svc_band) and the merge tags sent to the bands
    wire [NT-1:0]      bd_ov, bd_mov;
    wire [NT*H*32-1:0] bd_y, bd_my;
    wire [NT*H-1:0]    bd_f, bd_mf;
    wire               bt_pv, bt_fin;
    wire [MLEV-1:0]    bt_blk;
    function automatic integer bfpos(input integer b, input integer xo, input integer n);   // fused fill bits below b
        integer i;
        begin
            bfpos = 0;
            for (i = 0; i < b; i = i + 1)
                if (srx_fused(i, xo, n)) bfpos = bfpos + 1;
        end
    endfunction
    reg  [NL-1:0] qpad_r;              // REPL: (rd_r0 + r) >= T, registered with rd_r0
    reg  [NL-1:0] qpad_r2;
    always @(posedge clk) qpad_r2 <= qpad_r;
    wire [NL-1:0] qpad_s = (XD != 0) ? qpad_r2 : qpad_r;
    integer pi;
    always @(posedge clk) begin
        for (pi = 0; pi < NL; pi = pi + 1) begin
            qpad_r[pi] <= (row_qk_c + pi) >= T;
        end
    end
    // S81-A1 relay tree (SRX > 0): stage 0 = the transposer bundle as the tiles took it (REPL 2 controls, the pad
    // flags, the selected fill / q.k staging rows); stage j register of node L = stage j - 1 of node L.  The bundle
    // [1:0] (p.v select, fill write enable) is reset; the rest is data.
    localparam integer SRXW = 20 + 2*NL + 2*NL*ROWW;
    wire [((SRX > 0) ? (SRX `OT_SVC_SX + 1) * NT * SRXW : 1) - 1:0] srx_sv;
    function automatic bit srx_fused(input integer b, input integer xo, input integer n);   // fill bit b read by dims xo..
        integer x;
        begin
            srx_fused = (b >= 256);
            for (x = xo; x < xo + n; x = x + 1)
                if ((b >= 8*x && b < 8*x + 8) || (b >= 4*x && b < 4*x + 4) || (b >= 128 + 8*(x/16) && b < 136 + 8*(x/16)))
                    srx_fused = 1'b1;
        end
    endfunction
    // tile-side load / issue inputs (SRX = 0: the E1 register itself)
    wire              z_ld_v, z_ld_mode, z_ld_w2v, z_iv;
    wire [BW-1:0]     z_ld_bank, z_ibank;
    wire [7:0]        z_ld_grp;
    wire [PWORDS*TD*16-1:0] z_ldw;
    wire [NT*PWORDS*TD*16-1:0] zt_ldw;   // per-tile load word (SRXA 0: the shared z_ldw)
    // SVC-BCAST-STAGE: per-tile control copies and reset relays (TREP 0: the shared z_* / rst_n)
    localparam bit TR_ON = (TREP != 0) && (V == 1) && (TEXT == 0) && (BANDX == 0);
    wire [NT-1:0]    zt_ld_v, zt_ld_mode, zt_ld_w2v, zt_iv, zt_rn;
    wire [NT*BW-1:0] zt_ld_bank, zt_ibank;
    wire [NT*8-1:0]  zt_ld_grp;
    generate if (SRX > 0) begin : g_srx
        wire bsx, fsx;
        ot_hdc_v41x_kreg #(.W(2), .R(0)) u_sel (.clk(clk), .rst_n(rst_n), .d({st_bbuf_r, st_fbuf_r}), .q({bsx, fsx}));
        wire [NL*ROWW-1:0] qf0, qq0;
        if (NSTAGE == 3) begin : g_s3
            wire [1:0] bs3, fs3;
            ot_hdc_v41x_kreg #(.W(4), .R(0)) u_sel3 (.clk(clk), .rst_n(rst_n), .d({st_bb3_r, st_fb3_r}), .q({bs3, fs3}));
            assign qf0 = (bs3 == 2'd2) ? st_q2 : (bs3 == 2'd1) ? st_q1 : st_q0;
            assign qq0 = (fs3 == 2'd2) ? st_q2 : (fs3 == 2'd1) ? st_q1 : st_q0;
        end else begin : g_s2
            assign qf0 = bsx ? st_q1 : st_q0;
            assign qq0 = fsx ? st_q1 : st_q0;
        end
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_s0
            assign srx_sv[gk*SRXW +: SRXW] = {qq0, qf0, qpad_s, fpad_d1, iss_c_d, iss_blk_d[0], fill_cnt_d, fill_blk_d[0],
                                              fill_wr, pv_go_d};
        end
        for (gs = 1; gs <= SRX `OT_SVC_SX; gs = gs + 1) begin : g_st
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_n
`ifdef OT_SVC_SRXB
                localparam integer L = (gs > SRX) ? gk : SRXT[(gk*16 + gs - 1)*4 +: 4];
`else
                    localparam integer L = SRXT[(gk*16 + gs - 1)*4 +: 4];
`endif
`ifdef OT_SVC_SRXO
                if (srxo_own(gk, srxo_op(gk)) && gs >= SRXO[gk*4 +: 4]) begin : g_own
                    if (gs != srxo_op(gk)) begin : g_e              // read nowhere; the tap stage is driven by g_ol
                        assign srx_sv[(gs*NT + gk)*SRXW +: SRXW] = '0;
                    end
                end else begin : g_sh
`endif
                if (L >= NT || L > gk) begin : g_bad
                    initial $error("ot_hdc_v41x_attn_s: SRXT leader must be a tile <= its member");
                end
                if (L == gk) begin : g_r
                    localparam integer CW = 18 + 2*NL;
                    reg [SRXW-1:2] d;
                    reg [1:0]      v;
                    wire [CW-1:0]  c;
                    always @(posedge clk) d <= srx_sv[((gs - 1)*NT + gk)*SRXW + 2 +: SRXW - 2];
                    // stage set (XSX > 0): the controls and pad bits (low 20 + 2 NL) also reach a register of the source or of a tapped
                    // tile with the same value; kept-hierarchy registers, else synthesis folds the two and one flop serves both places
                    if (XSX > 0) begin : g_k
                        ot_hdc_v41x_kreg #(.W(CW)) u_c (.clk(clk), .rst_n(1'b1), .d(srx_sv[((gs - 1)*NT + gk)*SRXW + 2 +: CW]), .q(c));
                    end else begin : g_p
                        assign c = d[2 +: CW];
                    end
                    always @(posedge clk or negedge rst_n)
                        if (!rst_n) v <= 2'b00;
                        else v <= srx_sv[((gs - 1)*NT + gk)*SRXW +: 2];
                    assign srx_sv[(gs*NT + gk)*SRXW +: SRXW] = {d[SRXW-1:CW+2], c, v};
                end else begin : g_m
                    assign srx_sv[(gs*NT + gk)*SRXW +: SRXW] = srx_sv[(gs*NT + L)*SRXW +: SRXW];
                end
`ifdef OT_SVC_SRXO
                end
`endif
            end
        end
`ifdef OT_SVC_SRXO
        for (gk = 1; gk < NT; gk = gk + 1) begin : g_ol             // the own bundle line of tile k: stages SRXO digit .. tap
            if (srxo_own(gk, srxo_op(gk))) begin : g_k
                localparam integer F0 = SRXO[gk*4 +: 4];
                localparam integer AT = srxo_op(gk);
                localparam integer XO = (gk*DPT) % 32;
                localparam integer NF = bfpos(GW, XO, DPT);         // fill bits of one row this tile reads
                localparam integer OW = 20 + NL + 1 + NL*NF + GW;
                wire [SRXW-1:0] si = srx_sv[((F0 - 1)*NT + gk)*SRXW +: SRXW];
                wire [SRXW-1:0] so;
                wire [(AT - F0 + 2)*OW-1:0] pk;
                assign pk[0 +: 20 + NL] = si[0 +: 20 + NL];
                assign pk[20 + NL] = si[20 + NL + gk];
                assign pk[21 + NL + NL*NF +: GW] = si[20 + 2*NL + NL*ROWW + gk*ROWW +: GW];
                for (gs = F0; gs <= AT; gs = gs + 1) begin : g_s
                    ot_hdc_v41x_kreg #(.W(2), .R(1)) u_v (.clk(clk), .rst_n(rst_n), .d(pk[(gs - F0)*OW +: 2]), .q(pk[(gs - F0 + 1)*OW +: 2]));
                    ot_hdc_v41x_kreg #(.W(OW - 2)) u_d (.clk(clk), .rst_n(1'b1), .d(pk[(gs - F0)*OW + 2 +: OW - 2]), .q(pk[(gs - F0 + 1)*OW + 2 +: OW - 2]));
                end
                wire [OW-1:0] po = pk[(AT - F0 + 1)*OW +: OW];
                assign so[0 +: 20 + NL] = po[0 +: 20 + NL];
                for (gl = 0; gl < NL; gl = gl + 1) begin : g_g
                    assign so[20 + NL + gl] = (gl == gk) ? po[20 + NL] : 1'b0;
                    assign so[20 + 2*NL + NL*ROWW + gl*ROWW +: ROWW] = (gl == gk) ? po[21 + NL + NL*NF +: GW] : '0;
                    for (gs = 0; gs < GW; gs = gs + 1) begin : g_b
                        if (srx_fused(gs, XO, DPT)) begin : g_u
                            localparam integer PF = 21 + NL + gl*NF + bfpos(gs, XO, DPT);
                            assign pk[PF] = si[20 + 2*NL + gl*ROWW + gs];
                            assign so[20 + 2*NL + gl*ROWW + gs] = po[PF];
                        end else begin : g_z
                            assign so[20 + 2*NL + gl*ROWW + gs] = 1'b0;
                        end
                    end
                end
                assign srx_sv[(AT*NT + gk)*SRXW +: SRXW] = so;
            end
        end
`endif
        // the tile load / issue inputs: one shared SRX-stage line (S = 1: every tile takes the same load word)
        wire [PWORDS*TD*16-1:0] ldw_c = e_ld_mode ? e_p_w : (PWORDS*TD*16)'(e_q_w[0 +: TD*16]);
        localparam integer SRXL = (SRXMUT == 2) ? SRX - 1 : SRX;
        ot_hdc_v41x_vdly #(.D(SRXL)) u_lv (.clk(clk), .rst_n(rst_n), .d(e_ld_v), .q(z_ld_v));
        ot_hdc_v41x_vdly #(.D(SRX)) u_iv (.clk(clk), .rst_n(rst_n), .d(e_iv), .q(z_iv));
        // (SRXA != 0: the shared line carries nothing; the tiles take g_lt and their own g_trep copies)
        ot_hdc_v41x_dly #(.W(2 + 2*BW + 8 + PWORDS*TD*16), .D((SRXA != 64'd0) ? 0 : SRXL)) u_ld (.clk(clk),
            .d({e_ld_mode, e_ld_w2v, e_ld_bank, e_ibank, e_ld_grp, ldw_c}),
            .q({z_ld_mode, z_ld_w2v, z_ld_bank, z_ibank, z_ld_grp, z_ldw}));
        // SVC-LO-STG: the load word on the relay tree (same leader table as the transposer bundle), tapped per tile
        localparam integer LDW = PWORDS*TD*16;
        if (SRXA != 64'd0) begin : g_lt
            wire [(SRX `OT_SVC_SX + 1)*NT*LDW-1:0] lw;
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_s0
                assign lw[gk*LDW +: LDW] = ldw_c;
            end
            for (gs = 1; gs <= SRX `OT_SVC_SX; gs = gs + 1) begin : g_st
                for (gk = 0; gk < NT; gk = gk + 1) begin : g_n
    `ifdef OT_SVC_SRXB
                localparam integer L = (gs > SRX) ? gk : SRXT[(gk*16 + gs - 1)*4 +: 4];
`else
                    localparam integer L = SRXT[(gk*16 + gs - 1)*4 +: 4];
`endif
`ifdef OT_SVC_SRXO
                    if (srxo_own(gk, srxo_lw(gk)) && gs >= SRXO[gk*4 +: 4]) begin : g_own
                        if (gs <= srxo_lw(gk)) begin : g_r
                            ot_hdc_v41x_kreg #(.W(LDW)) u_w (.clk(clk), .rst_n(1'b1), .d(lw[((gs - 1)*NT + gk)*LDW +: LDW]),
                                                             .q(lw[(gs*NT + gk)*LDW +: LDW]));
                        end else begin : g_e                            // behind the tap: nothing reads it
                            assign lw[(gs*NT + gk)*LDW +: LDW] = '0;
                        end
                    end else
`endif
                    if (L == gk) begin : g_r
                        reg [LDW-1:0] w;
                        always @(posedge clk) w <= lw[((gs - 1)*NT + gk)*LDW +: LDW];
                        assign lw[(gs*NT + gk)*LDW +: LDW] = w;
                    end else begin : g_m
                        assign lw[(gs*NT + gk)*LDW +: LDW] = lw[(gs*NT + L)*LDW +: LDW];
                    end
                end
            end
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_tap
                localparam integer A = (SRXA[gk*4 +: 4] == 4'd0) ? SRX `OT_SVC_CC_LW `OT_SVC_AX(gk) : SRXA[gk*4 +: 4] `OT_SVC_CC_LW `OT_SVC_AX(gk);
                localparam integer AL = (SRXMUT == 2) ? ((A > 1) ? A - 1 : A + 1) : A;
                assign zt_ldw[gk*LDW +: LDW] = lw[(AL*NT + gk)*LDW +: LDW];
            end
        end else begin : g_lt0
            assign zt_ldw = {NT{z_ldw}};
        end
    end else begin : g_srx0
        assign srx_sv = 1'b0;
        assign zt_ldw = '0;
        assign z_ld_v = e_ld_v; assign z_ld_mode = e_ld_mode; assign z_ld_w2v = e_ld_w2v; assign z_iv = e_iv;
        assign z_ld_bank = e_ld_bank; assign z_ibank = e_ibank; assign z_ld_grp = e_ld_grp; assign z_ldw = '0;
    end endgenerate
    generate
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_tr
            wire [NL*GW-1:0] w_g;
            wire [NL-1:0]    w_pad;
            wire [TD*18-1:0] eib_t;
            for (gl = 0; gl < NL; gl = gl + 1) begin : g_g
                assign w_g[gl*GW +: GW] = rd_q_fl[gl*ROWW + ((gk*DPT) / 32) * GW +: GW];
                assign w_pad[gl] = (XD != 0) ? fpad_d1[gl] : (REPL != 0) ? ((row_fl_c + gl) >= T_p) : ((r0_fl + gl) >= T_p);
            end
            if (BANDX != 0) begin : g_xb
                // S81 svc BAND: this tile's transposer + tile + merge in one registered module (see BANDX)
                localparam integer XO = (gk*DPT) % 32;
                localparam integer NF = bfpos(GW, XO, DPT);
                wire [SRXW-1:0]    zo = srx_sv[(SRX*NT + gk)*SRXW +: SRXW];
                wire [NL*ROWW-1:0] zf = zo[20 + 2*NL +: NL*ROWW];
                wire [NL*ROWW-1:0] zq = zo[20 + 2*NL + NL*ROWW +: NL*ROWW];
                wire [NL-1:0]      zqp = zo[20 + NL +: NL];
                wire [NL*NF-1:0]   fw;
                for (gl = 0; gl < NL; gl = gl + 1) begin : g_g
                    for (gs = 0; gs < GW; gs = gs + 1) begin : g_b
                        if (srx_fused(gs, XO, DPT)) begin : g_u
                            assign fw[gl*NF + bfpos(gs, XO, DPT)] = zf[gl*ROWW + ((gk*DPT) / 32) * GW + gs];
                        end
                    end
                end
                ot_s81_svc_band #(.H(H), .TD(TD), .DPT(DPT), .NL(NL), .NBANK(NBANK), .BW(BW), .PWORDS(PWORDS), .FPL(FPL),
                                  .FML(FML), .F12(F12), .MLEV(MLEV), .FX(FX), .XOFF(XO), .NF(NF),
                                  .CAPD(BANDX), .MREG(BANDM), .TILEX(BANDT),
                                  .MUT((BANDMUT == 2 && gk == 0) ? 2 : 0)) u_band (
                    .clk(clk), .rst_n(rst_n),
                    .ctl_i(zo[19:0]), .wpad_i(zo[20 +: NL]), .fw_i(fw),
                    .q_i(zq[(gk / S)*ROWW +: GW]), .qpad_i(zqp[gk / S]),
                    .ld_v_i(z_ld_v), .ld_mode_i(z_ld_mode), .ld_w2v_i(z_ld_w2v), .ld_bank_i(z_ld_bank),
                    .ld_grp_i(z_ld_grp), .ld_w_i(z_ldw), .iv_i(z_iv), .ibank_i(z_ibank),
                    .t_pv_i(bt_pv), .t_fin_i(bt_fin), .t_blk_i(bt_blk),
                    .ov(bd_ov[gk]), .oy(bd_y[gk*H*32 +: H*32]), .oflt(bd_f[gk*H +: H]),
                    .m_ov(bd_mov[gk]), .m_y(bd_my[gk*H*32 +: H*32]), .m_f(bd_mf[gk*H +: H]));
                assign tr_col[gk*TD*18 +: TD*18] = {(TD*18){1'b0}};
                assign eib_t = {(TD*18){1'b0}};          // the operand register lives in the band
            end else if (PHYS == 0 && TRX != 0 && REPL != 0) begin : g_x
                // NSTAGE = 2: this tile's own copies of the front / back staging-buffer selects (the shared
                // fbuf_rr / bbuf_rr fanned out to every tile's fill and q.k operands)
                wire [NL*GW-1:0] w_gx;
                wire [TD*18-1:0] qk_x;
                wire [SRXW-1:0]  zo;               // SRX > 0: this tile's stage-SRX bundle
                if (SRX > 0) begin : g_bz
                    localparam integer A = (SRXA[gk*4 +: 4] == 4'd0) ? SRX `OT_SVC_CC_OP `OT_SVC_AX(gk) : SRXA[gk*4 +: 4] `OT_SVC_CC_OP `OT_SVC_AX(gk);   // SVC-LO-STG tap
                    localparam integer AZ = (SRXMUT == 5 && gk == NT - 1) ? ((A < SRX) ? A + 1 : A - 1) : A;
                    assign zo = srx_sv[(AZ*NT + gk)*SRXW +: SRXW];
                    wire [SRXW-1:0] zf_m = srx_sv[((A - 1)*NT + gk)*SRXW +: SRXW];   // SRXMUT 3 only
                    wire [NL*ROWW-1:0] zf = ((SRXMUT == 3) && (gk == 0)) ? zf_m[20 + 2*NL +: NL*ROWW] : zo[20 + 2*NL +: NL*ROWW];
                    wire [NL*ROWW-1:0] zq = zo[20 + 2*NL + NL*ROWW +: NL*ROWW];
                    wire [NL-1:0]      zqp = zo[20 + NL +: NL];
                    for (gl = 0; gl < NL; gl = gl + 1) begin : g_g
                        for (gs = 0; gs < GW; gs = gs + 1) begin : g_b
                            if (srx_fused(gs, (gk*DPT) % 32, DPT)) begin : g_u
                                assign w_gx[gl*GW + gs] = zf[gl*ROWW + ((gk*DPT) / 32) * GW + gs];
                            end else begin : g_z
                                assign w_gx[gl*GW + gs] = 1'b0;
                            end
                        end
                    end
                    for (gs = 0; gs < TD; gs = gs + 1) begin : g_e
                        assign qk_x[gs*18 +: 18] = elem(zq[(gk / S)*ROWW + (((gk % S)*TD + gs) / 32) * GW +: GW],
                                                        ((gk % S)*TD + gs) % 32, zqp[gk / S]);
                    end
                end else if (NSTAGE >= 2) begin : g_bs
                    assign zo = '0;
                    wire bs, fs;
                    ot_hdc_v41x_kreg #(.W(2), .R(0)) u_sel (.clk(clk), .rst_n(rst_n),
                        .d((XD != 0) ? {st_bbuf_r, st_fbuf_r} : {bbuf, fbuf}), .q({bs, fs}));
                    wire [NL*ROWW-1:0] qf = bs ? st_q1 : st_q0;
                    wire [NL*ROWW-1:0] qq = fs ? st_q1 : st_q0;
                    for (gl = 0; gl < NL; gl = gl + 1) begin : g_g
                        assign w_gx[gl*GW +: GW] = qf[gl*ROWW + ((gk*DPT) / 32) * GW +: GW];
                    end
                    for (gs = 0; gs < TD; gs = gs + 1) begin : g_e
                        assign qk_x[gs*18 +: 18] = elem(qq[(gk / S)*ROWW + (((gk % S)*TD + gs) / 32) * GW +: GW],
                                                        ((gk % S)*TD + gs) % 32, qpad_s[gk / S]);
                    end
                end else begin : g_bs1
                    assign zo = '0;
                    assign w_gx = w_g;
                    assign qk_x = qk_ib[gk*TD*18 +: TD*18];
                end
                ot_hdc_v41x_attn_tr_x #(.TD(TD), .DPT(DPT), .NL(NL), .XOFF((gk*DPT) % 32)) u_tr (
                    .clk(clk), .rst_n(zt_rn[gk]),
                    .w_en_i((SRX > 0) ? zo[1] : (XD != 0) ? fill_wr : (fl_go && ((NSTAGE >= 2) || !qk_go))),
                    .w_half_i((SRX > 0) ? zo[2] : (XD != 0) ? fill_blk_d[0] : fl_blk[0]),
                    .w_cnt_i((SRX > 0) ? zo[10:3] : (XD != 0) ? fill_cnt_d : fl_cnt),
                    .w_pad_i((SRX > 0) ? zo[20 +: NL] : w_pad), .w_g(w_gx),
                    .r_half_i((SRX > 0) ? zo[11] : (XD != 0) ? iss_blk_d[0] : iss_blk[0]),
                    .r_c_i((SRX > 0) ? zo[19:12] : (XD != 0) ? iss_c_d : iss_c),
                    .sel_i((SRX > 0) ? zo[0] : (XD != 0) ? pv_go_d : pv_go), .qk_ib(qk_x),
                    .col(tr_col[gk*TD*18 +: TD*18]), .eib(eib_t));
            end else if (PHYS == 0) begin : g_real
                ot_hdc_v41x_attn_tr #(.TD(TD), .DPT(DPT), .NL(NL), .XOFF((gk*DPT) % 32), .REPL(REPL)) u_tr (
                    .clk(clk), .rst_n(zt_rn[gk]),
                    .w_en_i((XD != 0) ? fill_wr : (REPL != 0) ? (fl_go && ((NSTAGE >= 2) || !qk_go)) : fill_wr),
                    .w_half_i((XD != 0) ? fill_blk_d[0] : (REPL != 0) ? fl_blk[0] : fill_blk_d[0]),
                    .w_cnt_i((XD != 0) ? fill_cnt_d : (REPL != 0) ? fl_cnt : fill_cnt_d),
                    .w_pad_i(w_pad), .w_g(w_g),
                    .r_half_i((XD != 0) ? iss_blk_d[0] : (REPL != 0) ? iss_blk[0] : e_iss_blk[0]),
                    .r_c_i((XD != 0) ? iss_c_d : (REPL != 0) ? iss_c : e_iss_c),
                    .sel_i((XD != 0) ? pv_go_d : pv_go), .qk_ib(qk_ib[gk*TD*18 +: TD*18]),
                    .col(tr_col[gk*TD*18 +: TD*18]), .eib(eib_t));
            end else begin : g_phs
                ot_hdc_v41x_attn_tr_phs #(.TD(TD), .DPT(DPT), .NL(NL), .XOFF((gk*DPT) % 32), .REPL(REPL)) u_tr (
                    .clk(clk), .rst_n(zt_rn[gk]),
                    .w_en_i((XD != 0) ? fill_wr : (REPL != 0) ? (fl_go && ((NSTAGE >= 2) || !qk_go)) : fill_wr),
                    .w_half_i((XD != 0) ? fill_blk_d[0] : (REPL != 0) ? fl_blk[0] : fill_blk_d[0]),
                    .w_cnt_i((XD != 0) ? fill_cnt_d : (REPL != 0) ? fl_cnt : fill_cnt_d),
                    .w_pad_i(w_pad), .w_g(w_g),
                    .r_half_i((XD != 0) ? iss_blk_d[0] : (REPL != 0) ? iss_blk[0] : e_iss_blk[0]),
                    .r_c_i((XD != 0) ? iss_c_d : (REPL != 0) ? iss_c : e_iss_c),
                    .sel_i((XD != 0) ? pv_go_d : pv_go), .qk_ib(qk_ib[gk*TD*18 +: TD*18]),
                    .col(tr_col[gk*TD*18 +: TD*18]), .eib(eib_t));
            end
            assign e_ib[gk*TD*18 +: TD*18] = (REPL != 0) ? eib_t : e_ib_c[gk*TD*18 +: TD*18];
        end
    endgenerate

    // q.k beat elements from the buffer read
    wire [NT*TD*18-1:0] qk_ib;
    generate
        for (gl = 0; gl < NL; gl = gl + 1) begin : g_qkl
            for (gs = 0; gs < S; gs = gs + 1) begin : g_qks
                for (gk = 0; gk < TD; gk = gk + 1) begin : g_qke
                    assign qk_ib[((gl*S + gs)*TD + gk)*18 +: 18] =
                        elem(rd_q_qk[gl*ROWW + ((gs*TD + gk) / 32) * GW +: GW], (gs*TD + gk) % 32,
                             (REPL != 0) ? qpad_s[gl] : ((r0_qk + gl) >= T));
                end
            end
        end
    endgenerate

    // E1 next-state of the tile load / issue controls (also the D of the SVC-BCAST-STAGE per-tile copies)
    wire          n_ld_v = q_go || p_go;
    wire          n_iv = rd_qk_s || pv_e;
    wire          n_ld_mode = p_go;
    wire          n_ld_w2v = p_go && p_w2v;
    wire [BW-1:0] n_ld_bank = p_go ? ((pl_word == 0) ? nb_p : pl_bank) : ((q_cnt == 0) ? nb_q : q_bank);
    wire [7:0]    n_ld_grp = p_go ? pl_word : q_cnt;
    wire [BW-1:0] n_ibank = pv_e ? e_iss_bank : rd_bank_s;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin e_ld_v <= 1'b0; e_iv <= 1'b0; e_pv <= 1'b0; end
        else begin
            e_ld_v <= n_ld_v;
            e_iv <= n_iv;
            e_pv <= pv_e;
        end
    end
    integer li;
    always @(posedge clk) begin
        e_ld_mode <= n_ld_mode;
        e_ld_w2v <= n_ld_w2v;
        e_ld_bank <= n_ld_bank;
        e_ld_grp <= n_ld_grp;
        e_p_w <= p_w_i;
        e_q_w <= q_w;
        e_ibank <= n_ibank;
        e_ib_c <= pv_e ? tr_col : qk_ib;
        e_row0 <= r0_qk_s;
        for (li = 0; li < NL; li = li + 1) e_mask[li] <= (r0_qk_s + li) < T;
        e_fin <= e_iss_final;
        e_blk <= e_iss_blk[MLEV-1:0];
        e_c <= e_iss_c;
    end

    // SVC-BCAST-STAGE per-tile copies (TREP; header).  SRX 0: one kept register per tile with the E1 next-state as D
    // (same value, same edge as e_*).  SRX > 0: one kept SRX-stage line per tile from the E1 register (same edges as
    // the shared u_lv / u_iv / u_ld controls; SRXMUT 2 shortens the load controls as there).
    localparam integer TRC = 2 + 2*BW + 8;
    generate
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_trep
            if (TR_ON) begin : g_on
                wire [TRC-1:0] cq;
                if (SRX == 0) begin : g_e1
                    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_lv (.clk(clk), .rst_n(rst_n), .d(n_ld_v), .q(zt_ld_v[gk]));
`ifdef OT_SVC_TREP_MUT
                    // bench negative control only: tile 0's issue-valid copy one edge late (D = the E1 register)
                    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_iv (.clk(clk), .rst_n(rst_n), .d((gk == 0) ? e_iv : n_iv), .q(zt_iv[gk]));
`else
                    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_iv (.clk(clk), .rst_n(rst_n), .d(n_iv), .q(zt_iv[gk]));
`endif
                    ot_hdc_v41x_kreg #(.W(TRC), .R(0)) u_c (.clk(clk), .rst_n(rst_n),
                        .d({n_ld_mode, n_ld_w2v, n_ld_bank, n_ibank, n_ld_grp}), .q(cq));
                end else begin : g_sx
                    localparam integer A = (SRXA[gk*4 +: 4] == 4'd0) ? SRX `OT_SVC_CC_OP `OT_SVC_AX(gk) : SRXA[gk*4 +: 4] `OT_SVC_CC_OP `OT_SVC_AX(gk);   // SVC-LO-STG tap (0: SRX)
                    localparam integer SRXL_T = (SRXMUT == 2) ? ((SRXA != 64'd0 && A == 1) ? A + 1 : A - 1) : A;
                    // stage set (XSX > 0): the valid lines of all tiles start from one register each and carry equal values, so
                    // synthesis folds them into one chain unless every stage is a kept-hierarchy register
                    if (XSX > 0) begin : g_kv
                        wire [SRXL_T:0] lk; wire [A:0] ik;
                        assign lk[0] = e_ld_v; assign ik[0] = e_iv;
                        for (gs = 1; gs <= SRXL_T; gs = gs + 1) begin : g_l
                            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_lv (.clk(clk), .rst_n(rst_n), .d(lk[gs-1]), .q(lk[gs]));
                        end
                        for (gs = 1; gs <= A; gs = gs + 1) begin : g_i
                            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_iv (.clk(clk), .rst_n(rst_n), .d(ik[gs-1]), .q(ik[gs]));
                        end
                        assign zt_ld_v[gk] = lk[SRXL_T]; assign zt_iv[gk] = ik[A];
                    end else begin : g_pv
                    ot_hdc_v41x_vdly #(.D(SRXL_T)) u_lv (.clk(clk), .rst_n(rst_n), .d(e_ld_v), .q(zt_ld_v[gk]));
`ifdef OT_SVC_TREP_MUT
                    // bench negative control only: tile 0's issue-valid line one stage long
                    ot_hdc_v41x_vdly #(.D(A + ((gk == 0) ? 1 : 0))) u_iv (.clk(clk), .rst_n(rst_n), .d(e_iv), .q(zt_iv[gk]));
`else
                    ot_hdc_v41x_vdly #(.D(A)) u_iv (.clk(clk), .rst_n(rst_n), .d(e_iv), .q(zt_iv[gk]));
`endif
                    end
                    wire [TRC-1:0] cs [0:SRXL_T];
                    assign cs[0] = {e_ld_mode, e_ld_w2v, e_ld_bank, e_ibank, e_ld_grp};
                    for (gs = 1; gs <= SRXL_T; gs = gs + 1) begin : g_s
                        ot_hdc_v41x_kreg #(.W(TRC), .R(0)) u_c (.clk(clk), .rst_n(rst_n), .d(cs[gs-1]), .q(cs[gs]));
                    end
                    assign cq = cs[SRXL_T];
                end
                assign {zt_ld_mode[gk], zt_ld_w2v[gk], zt_ld_bank[gk*BW +: BW], zt_ibank[gk*BW +: BW],
                        zt_ld_grp[gk*8 +: 8]} = cq;
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn (.clk(clk), .rst_n(rst_n), .d(1'b1), .q(zt_rn[gk]));
            end else begin : g_off
                assign zt_ld_v[gk] = z_ld_v; assign zt_iv[gk] = z_iv; assign zt_ld_mode[gk] = z_ld_mode;
                assign zt_ld_w2v[gk] = z_ld_w2v; assign zt_ld_bank[gk*BW +: BW] = z_ld_bank;
                assign zt_ibank[gk*BW +: BW] = z_ibank; assign zt_ld_grp[gk*8 +: 8] = z_ld_grp;
                assign zt_rn[gk] = rst_n;
            end
        end
    endgenerate

`ifdef OT_ATTN_SETCHECK
    // ================= stationary-set checker (simulation only) =================
    // Every q set and p block gets a set id when its bank is allocated; every load carries its id and every beat
    // the id it means to read.  A shadow of tile 0's stationary operand replays the tile's timing (a load in the
    // E register at cycle n is visible from n + 2; a beat in the E register at cycle n reads chunk position k at
    // n + 2 + skew(k % 8), the old value on a same-edge write) and compares the id every non-pad read sees with
    // the beat's: a mismatch is a write-after-read or read-before-write violation of the bank guards.
    integer sck_ctr = 0, sck_qset = 0, sck_plset = 0, sck_reads = 0, sck_errors = 0, sck_ld = 0;
    wire ck_ld_v, ck_ld_w2v, ck_ld_mode, ck_iv;
    wire [7:0] ck_ld_grp;
    wire [BW-1:0] ck_ld_bank, ck_ibank;
    wire [TD*18-1:0] ck_eib;
    generate if (BANDX != 0) begin : g_ckb
        assign ck_ld_v = g_tr[0].g_xb.u_band.l_v;       assign ck_ld_w2v = g_tr[0].g_xb.u_band.l_w2v;
        assign ck_ld_mode = g_tr[0].g_xb.u_band.l_mode; assign ck_ld_grp = g_tr[0].g_xb.u_band.l_grp;
        assign ck_ld_bank = g_tr[0].g_xb.u_band.l_bank; assign ck_iv = g_tr[0].g_xb.u_band.i_v;
        assign ck_ibank = g_tr[0].g_xb.u_band.i_bank;   assign ck_eib = g_tr[0].g_xb.u_band.eib;
    end else begin : g_ck0
        if (SRXA != 64'd0) begin : g_a     // SVC-LO-STG: tile 0's own lines (the shared z_* carry nothing)
            assign ck_ld_v = zt_ld_v[0]; assign ck_ld_w2v = zt_ld_w2v[0]; assign ck_ld_mode = zt_ld_mode[0];
            assign ck_ld_grp = zt_ld_grp[7:0]; assign ck_ld_bank = zt_ld_bank[BW-1:0]; assign ck_iv = zt_iv[0];
            assign ck_ibank = zt_ibank[BW-1:0];
        end else begin : g_z
            assign ck_ld_v = z_ld_v; assign ck_ld_w2v = z_ld_w2v; assign ck_ld_mode = z_ld_mode; assign ck_ld_grp = z_ld_grp;
            assign ck_ld_bank = z_ld_bank; assign ck_iv = z_iv; assign ck_ibank = z_ibank;
        end
        assign ck_eib = e_ib[TD*18-1:0];
    end endgenerate
    integer sck_blkset [0:BD-1];
    integer sck_rdset, sck_rdset2, sck_issset, sck_issset_d, sck_issset_dd, e_ld_set, e_iset;
    integer sck_sh [0:NBANK*H*TD-1];
    integer sck_wset [0:63];
    reg [BW+10:0] sck_w [0:63];            // {valid, w2v, mode, grp[7:0], bank}
    integer sck_iset [0:63];
    reg [BW:0] sck_ib [0:63];              // {valid, bank}
    reg [TD-1:0] sck_ipad [0:63];
    integer sck_n = 0, sck_i, sck_h, sck_k, sck_d, sck_c, sck_g;
    integer sck_lq [0:`OT_SVC_SCKN], sck_iq [0:`OT_SVC_SCKN];
    localparam integer SCK_A = (SRXA[3:0] == 4'd0) ? SRX `OT_SVC_CC_OP `OT_SVC_AX(0) : SRXA[3:0] `OT_SVC_CC_OP `OT_SVC_AX(0);   // tile 0's tap (SRXA 0: SRX)
    integer sck_q;
    always @(posedge clk) begin
        for (sck_q = `OT_SVC_SCKN; sck_q > 0; sck_q = sck_q - 1) begin sck_lq[sck_q] <= sck_lq[sck_q - 1]; sck_iq[sck_q] <= sck_iq[sck_q - 1]; end
        sck_lq[0] <= e_ld_set; sck_iq[0] <= e_iset;
    end
    initial begin
        for (sck_i = 0; sck_i < NBANK*H*TD; sck_i = sck_i + 1) sck_sh[sck_i] = -1;
        for (sck_i = 0; sck_i < 64; sck_i = sck_i + 1) begin sck_w[sck_i] = 0; sck_ib[sck_i] = 0; end
    end
    always @(posedge clk) begin
        // ids of the sets allocated / read this cycle (the controller's pre-edge values)
        sck_issset = (pl_blk == iss_blk) ? ((pl_word == 0) ? sck_ctr + 1 : sck_plset) : sck_blkset[iss_blk % BD];
        e_ld_set <= p_go ? ((pl_word == 0) ? sck_ctr + 1 : sck_plset) : ((q_cnt == 0) ? sck_ctr + 1 : sck_qset);
        sck_rdset <= sck_qset;
        sck_rdset2 <= sck_rdset;
        sck_issset_d <= sck_issset;
        sck_issset_dd <= sck_issset_d;
        e_iset <= pv_e ? ((XD != 0) ? sck_issset_dd : (ILV != 0) ? sck_issset_d : sck_issset)
                       : ((XD != 0) ? sck_rdset2 : sck_rdset);
        if (rst_n && q_go && q_cnt == 0) begin sck_ctr = sck_ctr + 1; sck_qset = sck_ctr; end
        if (rst_n && p_go && pl_word == 0) begin sck_ctr = sck_ctr + 1; sck_plset = sck_ctr; sck_blkset[pl_blk % BD] = sck_ctr; end
        // the E register of this cycle (sck_n)
        // (SRX: the tile side, SRX edges after the E1 register; the set ids ride the same delay)
        // (BANDX: the band's own time base, one edge after the SRX stage -- its captured load / issue line and operand)
        sck_w[(sck_n + 2) % 64] = {ck_ld_v, ck_ld_w2v, ck_ld_mode, ck_ld_grp, ck_ld_bank};
        sck_wset[(sck_n + 2) % 64] = (SRX > 0) ? sck_lq[SCK_A - 1 + BANDX] : e_ld_set;
        sck_ib[sck_n % 64] = {ck_iv, ck_ibank};
        sck_iset[sck_n % 64] = (SRX > 0) ? sck_iq[SCK_A - 1 + BANDX] : e_iset;
        for (sck_k = 0; sck_k < TD; sck_k = sck_k + 1) sck_ipad[sck_n % 64][sck_k] = ck_eib[sck_k*18 + 17];
        // writes visible from this cycle
        if (sck_w[sck_n % 64][BW+10]) begin
            sck_ld = sck_ld + 1;
            for (sck_h = 0; sck_h < H; sck_h = sck_h + 1)
                for (sck_k = 0; sck_k < TD; sck_k = sck_k + 1) begin
                    sck_g = sck_w[sck_n % 64][BW +: 8];
                    if (sck_w[sck_n % 64][BW+8] ? ((sck_k / R) == sck_g || (sck_w[sck_n % 64][BW+9] && (sck_k / R) == sck_g + 1))
                                                : (sck_h == sck_g))
                        sck_sh[(sck_w[sck_n % 64][BW-1:0] * H + sck_h) * TD + sck_k] = sck_wset[sck_n % 64];
                end
            sck_w[sck_n % 64] = 0;
        end
        // reads of this cycle: the beat in E at sck_n - 2 - skew
        for (sck_k = 0; sck_k < TD; sck_k = sck_k + 1) begin
            sck_d = ((sck_k % 8) == 0) ? 0 : skew(sck_k % 8);
            sck_c = sck_n - 2 - sck_d;
            if (sck_c >= 0 && sck_ib[sck_c % 64][BW] && !sck_ipad[sck_c % 64][sck_k])
                for (sck_h = 0; sck_h < H; sck_h = sck_h + 1) begin
                    sck_reads = sck_reads + 1;
                    if (sck_sh[(sck_ib[sck_c % 64][BW-1:0] * H + sck_h) * TD + sck_k] != sck_iset[sck_c % 64]) begin
                        sck_errors = sck_errors + 1;
                        if (sck_errors <= 8)
                            $display("SETCHK cycle %0d bank %0d head %0d pos %0d saw set %0d, beat of cycle %0d wants %0d",
                                     sck_n, sck_ib[sck_c % 64][BW-1:0], sck_h, sck_k,
                                     sck_sh[(sck_ib[sck_c % 64][BW-1:0] * H + sck_h) * TD + sck_k], sck_c, sck_iset[sck_c % 64]);
                    end
                end
        end
        // retire the beat whose last position has been read
        sck_c = sck_n - 2 - 18;
        if (sck_c >= 0) sck_ib[sck_c % 64] = 0;
        sck_n = sck_n + 1;
    end
`endif

    // ================= tiles =================
    // t_ov / t_y / t_f: the NT (virtual) tiles' outputs, one beat for all of them.  V = 1: the tiles themselves.
    // V > 1 (ATTN1): physical tile p takes virtual tile p V + k's operands in sub-beat k from a shift chain loaded with
    // the beat's E register (a registered stage: +1), and its V outputs are re-assembled from a free-running V-deep
    // output shift register (+V) -- the tags wait VT = V + 1 more.  Loads go to every physical tile unchanged (S = 1:
    // all virtual tiles share the stationary operand).
    wire [15:0] t_row0;
    wire [NL-1:0] t_mask;
    wire t_pv, t_fin, t_vv;
    wire [MLEV-1:0] t_blk;
    wire [7:0] t_c;
    wire [NT-1:0]      t_ov;
    wire [NT*H*32-1:0] t_y;
    wire [NT*H-1:0]    t_f;
    wire [NTQ-1:0]      p_ov;              // physical tile outputs
    wire [NTQ*H*32-1:0] p_y;
    wire [NTQ*H-1:0]    p_f;
    wire [NTQ-1:0]      p_iv;              // physical tile issue inputs
    wire [NTQ*BW-1:0]   p_ibank;
    wire [NTQ*TD*18-1:0] p_ib;
    generate
        if (TX_BW != BW) begin : g_bad_txbw
            initial $error("ot_hdc_v41x_attn_s: TX_BW / TX_NB are derived parameters, do not override them");
        end
        if (TEXT == 0 && TXD != 0) begin : g_bad_txd
            initial $error("ot_hdc_v41x_attn_s: TXD needs TEXT 1");
        end
        if (V == 1) begin : g_v1
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_p
                assign p_iv[gk] = zt_iv[gk];
                assign p_ibank[gk*BW +: BW] = zt_ibank[gk*BW +: BW];
                assign p_ib[gk*TD*18 +: TD*18] = e_ib[gk*TD*18 +: TD*18];
            end
            // SVC-LO-STG: tile k's outputs wait SRX - a_k stages (SRXA 0: none, c_* = p_*)
            wire [NT-1:0]      c_ov;
            wire [NT*H*32-1:0] c_y;
            wire [NT*H-1:0]    c_f;
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_xsc
                localparam integer A = (SRX == 0 || SRXA[gk*4 +: 4] == 4'd0) ? SRX `OT_SVC_AXO(gk) : SRXA[gk*4 +: 4] `OT_SVC_AXO(gk);
                localparam integer C0 = SRX - A + XSX;
                localparam integer C = ((SRXMUT == 4 || (SRXMUT == 8 && XSX > 0)) && gk == NT - 1) ? ((C0 > 0) ? C0 - 1 : 1) : C0;
                wire [(C + 1)*(H*32 + H)-1:0] cy;
                wire [C:0] cv;
                assign cy[0 +: H*32 + H] = {p_f[gk*H +: H], p_y[gk*H*32 +: H*32]};
                assign cv[0] = p_ov[gk];
                for (gs = 1; gs <= C; gs = gs + 1) begin : g_s
                    reg [H*32+H-1:0] y;
                    reg              v;
                    always @(posedge clk) y <= cy[(gs - 1)*(H*32 + H) +: H*32 + H];
                    always @(posedge clk or negedge rst_n)
                        if (!rst_n) v <= 1'b0;
                        else v <= cv[gs - 1];
                    assign cy[gs*(H*32 + H) +: H*32 + H] = y;
                    assign cv[gs] = v;
                end
                assign {c_f[gk*H +: H], c_y[gk*H*32 +: H*32]} = cy[C*(H*32 + H) +: H*32 + H];
                assign c_ov[gk] = cv[C];
            end
`ifdef OT_SVC_ENG_XS
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_xso
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v (.clk(clk), .rst_n(rst_n), .d(c_ov[gk]), .q(t_ov[gk]));
                for (gh = 0; gh < 2; gh = gh + 1) begin : g_h
                    ot_hdc_v41x_kreg #(.W((H/2)*32 + H/2), .R(0)) u_y (.clk(clk), .rst_n(rst_n),
                        .d({c_f[gk*H + gh*(H/2) +: H/2], c_y[(gk*H + gh*(H/2))*32 +: (H/2)*32]}),
                        .q({t_f[gk*H + gh*(H/2) +: H/2], t_y[(gk*H + gh*(H/2))*32 +: (H/2)*32]}));
                end
            end
`else
            assign t_ov = c_ov; assign t_y = c_y; assign t_f = c_f;
`endif
        end else begin : g_vm
            // sub-beat sequencer: e_iv starts V sub-beats (beats are >= V cycles apart: vbusy)
            reg [7:0] sb_n;                       // sub-beats still to send after this cycle's
            reg       sb_iv;
            reg [BW-1:0] sb_bank;
            always @(posedge clk or negedge rst_n) begin
                if (!rst_n) begin sb_n <= 8'd0; sb_iv <= 1'b0; end
                else begin
                    sb_iv <= e_iv || (sb_n != 8'd0);
                    sb_n <= e_iv ? 8'(V - 1) : ((sb_n != 8'd0) ? sb_n - 8'd1 : 8'd0);
                end
            end
            always @(posedge clk) if (e_iv) sb_bank <= e_ibank;
            // e_iv one cycle early, for the per-element kept copies of the chain's load select (no single high-fanout
            // select over the V x TD x 18 chain bits)
            wire e_iv_c = rd_qk_s || pv_e;
            for (gk = 0; gk < NTQ; gk = gk + 1) begin : g_p
                // chain stage k holds the operand of sub-beat k; stage 0 drives the physical tile
                wire [V*TD*18-1:0] ch;
                for (gs = 0; gs < TD; gs = gs + 1) begin : g_e
                    wire ld;
                    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_ld (.clk(clk), .rst_n(rst_n), .d(e_iv_c), .q(ld));
                    for (gl = 0; gl < V; gl = gl + 1) begin : g_k
                        reg [17:0] c;
                        wire [17:0] nx;
                        if (gl == V - 1) begin : g_end
                            assign nx = 18'd0;
                        end else begin : g_mid
                            assign nx = ch[((gl + 1)*TD + gs)*18 +: 18];
                        end
                        always @(posedge clk) c <= ld ? e_ib[((gk*V + gl)*TD + gs)*18 +: 18] : nx;
                        assign ch[(gl*TD + gs)*18 +: 18] = c;
                    end
                end
                assign p_iv[gk] = sb_iv;
                assign p_ibank[gk*BW +: BW] = sb_bank;
                assign p_ib[gk*TD*18 +: TD*18] = ch[0 +: TD*18];
                // re-assembly: or[k] = the physical output k cycles ago; at the beat's tag cycle or[V-1-k] = sub-beat k
                reg [H*32+H-1:0] orr [0:V-1];
                integer oi;
                always @(posedge clk) begin
                    orr[0] <= {p_f[gk*H +: H], p_y[gk*H*32 +: H*32]};
                    for (oi = 1; oi < V; oi = oi + 1) orr[oi] <= orr[oi-1];
                end
                for (gl = 0; gl < V; gl = gl + 1) begin : g_o
                    localparam integer SLOT = (NMUT == 1) ? gl : V - 1 - gl;   // NMUT 1: sub-beat order reversed
                    assign t_y[(gk*V + gl)*H*32 +: H*32] = orr[SLOT][H*32-1:0];
                    assign t_f[(gk*V + gl)*H +: H] = orr[SLOT][H*32 +: H];
                end
            end
            // the re-assembled beat's valid: the tag line (u_tag below, VT longer) carries it
            for (gk = 0; gk < NT; gk = gk + 1) begin : g_v
                assign t_ov[gk] = t_vv;
            end
        end
        for (gk = 0; gk < NTQ; gk = gk + 1) begin : g_t
            localparam integer SL = gk % S;
            wire [PWORDS*TD*16-1:0] ldw = (SRX > 0) ? zt_ldw[(gk % NT)*PWORDS*TD*16 +: PWORDS*TD*16] : (TR_ON ? zt_ld_mode[gk] : e_ld_mode) ? e_p_w :
                                                (PWORDS*TD*16)'(e_q_w[SL*TD*16 +: TD*16]);
            wire          b_ov;
            wire [H*32-1:0] b_y;
            wire [H-1:0]  b_f;
            if (BANDX != 0) begin : g_bd
                assign tx_i[gk*TXI +: TXI] = {TXI{1'b0}};
                assign b_ov = bd_ov[gk];
                assign b_y = bd_y[gk*H*32 +: H*32];
                assign b_f = bd_f[gk*H +: H];
            end else if (TEXT != 0) begin : g_tx
                assign tx_i[gk*TXI +: TXI] = {p_ib[gk*TD*18 +: TD*18], p_ibank[gk*BW +: BW], p_iv[gk], e_ld_w2v, ldw,
                                              e_ld_grp, e_ld_bank, e_ld_mode, e_ld_v};
                wire [TXO-1:0] r;
                ot_hdc_v41x_dly #(.W(TXO - 1), .D(TXD)) u_xd (.clk(clk), .d(tx_o[gk*TXO + 1 +: TXO - 1]), .q(r[TXO-1:1]));
                if (TXD > 0) begin : g_xv
                    ot_hdc_v41x_vdly #(.D(TXD)) u_xv (.clk(clk), .rst_n(rst_n), .d(tx_o[gk*TXO]), .q(r[0]));
                end else begin : g_xw
                    assign r[0] = tx_o[gk*TXO];
                end
                assign {b_f, b_y, b_ov} = r;
            end else if (TILE_S != 0) begin : g_ts
                assign tx_i[gk*TXI +: TXI] = {TXI{1'b0}};
`ifdef OT_SVC_ENG_XS
                wire x_ld_v, x_iv, x_ld_mode, x_ld_w2v;
                wire [BW-1:0] x_ld_bank, x_ibank;
                wire [7:0] x_ld_grp;
                wire [PWORDS*TD*16-1:0] x_ldw;
                wire [TD*18-1:0] x_ib;
                begin : g_xsi
                    ot_hdc_v41x_kreg #(.W(2), .R(1)) u_v (.clk(clk), .rst_n(rst_n), .d({zt_ld_v[gk], p_iv[gk]}), .q({x_ld_v, x_iv}));
                    ot_hdc_v41x_kreg #(.W(2 + 2*BW + 8 + PWORDS*TD*16), .R(0)) u_l (.clk(clk), .rst_n(rst_n),
                        .d({zt_ld_mode[gk], zt_ld_w2v[gk], zt_ld_bank[gk*BW +: BW], p_ibank[gk*BW +: BW], zt_ld_grp[gk*8 +: 8], ldw}),
                        .q({x_ld_mode, x_ld_w2v, x_ld_bank, x_ibank, x_ld_grp, x_ldw}));
                    ot_hdc_v41x_kreg #(.W(TD*18), .R(0)) u_ib (.clk(clk), .rst_n(rst_n), .d(p_ib[gk*TD*18 +: TD*18]), .q(x_ib));
                end
                ot_hdc_v41x_attn_tile_s #(.H(H), .TD(TD), .NBANK(NBANK), .BW(BW), .PWORDS(PWORDS), .FPL(FPL), .FML(FML), .F12(F12)) u_t (
                    .clk(clk), .rst_n(zt_rn[gk]), .ld_v(x_ld_v), .ld_mode(x_ld_mode), .ld_bank(x_ld_bank),
                    .ld_grp(x_ld_grp), .ld_w(x_ldw), .ld_w2v(x_ld_w2v), .iv(x_iv), .ibank(x_ibank),
                    .ib(x_ib), .ov(b_ov), .oy(b_y), .oflt(b_f));
`else
                ot_hdc_v41x_attn_tile_s #(.H(H), .TD(TD), .NBANK(NBANK), .BW(BW), .PWORDS(PWORDS), .FPL(FPL), .FML(FML), .F12(F12)) u_t (
                    .clk(clk), .rst_n(zt_rn[gk]), .ld_v(zt_ld_v[gk]), .ld_mode(zt_ld_mode[gk]),
                    .ld_bank(zt_ld_bank[gk*BW +: BW]), .ld_grp(zt_ld_grp[gk*8 +: 8]), .ld_w(ldw), .ld_w2v(zt_ld_w2v[gk]), .iv(p_iv[gk]), .ibank(p_ibank[gk*BW +: BW]),
                    .ib(p_ib[gk*TD*18 +: TD*18]), .ov(b_ov), .oy(b_y), .oflt(b_f));
`endif
            end else begin : g_tl
                assign tx_i[gk*TXI +: TXI] = {TXI{1'b0}};
                ot_hdc_v41x_attn_tile_l #(.H(H), .TD(TD), .NBANK(NBANK), .BW(BW), .PWORDS(PWORDS), .FPL(FPL), .FML(FML)) u_t (
                    .clk(clk), .rst_n(zt_rn[gk]), .ld_v(zt_ld_v[gk]), .ld_mode(zt_ld_mode[gk]),
                    .ld_bank(zt_ld_bank[gk*BW +: BW]), .ld_grp(zt_ld_grp[gk*8 +: 8]), .ld_w(ldw), .ld_w2v(zt_ld_w2v[gk]), .iv(p_iv[gk]), .ibank(p_ibank[gk*BW +: BW]),
                    .ib(p_ib[gk*TD*18 +: TD*18]), .ov(b_ov), .oy(b_y), .oflt(b_f));
            end
            assign p_ov[gk] = b_ov;
            assign p_y[gk*H*32 +: H*32] = b_y;
            assign p_f[gk*H +: H] = b_f;
        end
    endgenerate

    // tags to the tile outputs (TLX: the landed round trip, compiler re-schedule; VT: ATTN1 sub-beats)
    localparam integer BXT = (BANDX != 0) ? ((BANDMUT == 1) ? BANDX : BANDX + 1) + BANDT : 0;   // band capture stages + output register
    // The direct H8 RT2 tile's distributed input stages also delay its valid.
    // The band extension and external tile round trip are already priced by BANDT/TLX.
    localparam integer LOCAL_TILE_RELAY =
`ifdef OT_ATTN_HCORE
`ifdef OT_SVC_H8
`ifdef OT_SVC_H8_REUSE_RT2
`ifdef OT_S81C_TILE_REACH
        5;
`elsif OT_S81C_TILE_STAGE
        1;
`else
        0;
`endif
`else
        0;
`endif
`else
        0;
`endif
`else
        0;
`endif
    localparam integer LOCAL_TILE_TAG_DELAY = (BANDX == 0 && TEXT == 0 && TILE_S != 0) ? LOCAL_TILE_RELAY : 0;
    generate if (BANDX == 0) begin : g_bd0
        assign bd_ov = {NT{1'b0}}; assign bd_mov = {NT{1'b0}};
        assign bd_y = {(NT*H*32){1'b0}}; assign bd_my = {(NT*H*32){1'b0}};
        assign bd_f = {(NT*H){1'b0}}; assign bd_mf = {(NT*H){1'b0}};
    end endgenerate
    generate if (BANDX != 0) begin : g_btag
        // merge tags for the bands: one edge before the tile's own output there (captured in the band)
        ot_hdc_v41x_dly #(.W(2 + MLEV), .D(TLAT + SRX)) u_bt (.clk(clk), .d({e_pv, e_fin, e_blk}), .q({bt_pv, bt_fin, bt_blk}));
    end else begin : g_btag0
        assign bt_pv = 1'b0; assign bt_fin = 1'b0; assign bt_blk = {MLEV{1'b0}};
    end endgenerate
    ot_hdc_v41x_dly #(.W(16 + NL + 2 + MLEV + 8), .D(TLAT + TLX + VT + ((SRXMUT == 1) ? 0 : SRX) + BXT + XSD + XSX + LOCAL_TILE_TAG_DELAY)) u_tag (.clk(clk),
        .d({e_row0, e_mask, e_pv, e_fin, e_blk, e_c}), .q({t_row0, t_mask, t_pv, t_fin, t_blk, t_c}));
    // SVC-BCAST-STAGE (rc16, 11-23, FABLE-UNC t4_att): the merge tags {pv, fin, blk} reach every tile's merge (8 H4
    // providers = 24 pin ends over 4 tiles) from the one u_tag line.  With TR_ON each tile gets its own kept copy of the
    // line's LAST stage (same D, same total delay, 0 cycles): the shared line ends in 4 loads, one copy beside each merge.
    localparam integer TAGD = TLAT + TLX + VT + ((SRXMUT == 1) ? 0 : SRX) + BXT + XSD + XSX + LOCAL_TILE_TAG_DELAY;   // = the u_tag depth
    wire [NT-1:0]      zt_pv, zt_fin;
    wire [NT*MLEV-1:0] zt_blk;
    generate if (TR_ON && TAGD >= 2) begin : g_ttag
        wire mpv, mfin;
        wire [MLEV-1:0] mblk;
        ot_hdc_v41x_dly #(.W(2 + MLEV), .D(TAGD - 1)) u_tagm (.clk(clk), .d({e_pv, e_fin, e_blk}), .q({mpv, mfin, mblk}));
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_k
            ot_hdc_v41x_kreg #(.W(2 + MLEV), .R(0)) u_t (.clk(clk), .rst_n(rst_n), .d({mpv, mfin, mblk}),
                                                       .q({zt_pv[gk], zt_fin[gk], zt_blk[gk*MLEV +: MLEV]}));
        end
    end else begin : g_ttag0
        assign zt_pv = {NT{t_pv}}; assign zt_fin = {NT{t_fin}}; assign zt_blk = {NT{t_blk}};
    end endgenerate
    generate if (V > 1) begin : g_tv
        ot_hdc_v41x_vdly #(.D(TLAT + TLX + VT + LOCAL_TILE_TAG_DELAY)) u_tv (.clk(clk), .rst_n(rst_n), .d(e_iv), .q(t_vv));
    end else begin : g_tv1
        assign t_vv = 1'b0;
    end endgenerate

    // ================= q.k lane trees =================
    wire [NL*H*32-1:0] ln_y;
    wire [NL*H-1:0]    ln_f;
    generate
        for (gl = 0; gl < NL; gl = gl + 1) begin : g_ln
            for (gh = 0; gh < H; gh = gh + 1) begin : g_lh
                wire [(2*S-1)*32-1:0] tn;
                wire [2*S-2:0] tf;
                for (gs = 0; gs < S; gs = gs + 1) begin : g_leaf
                    assign tn[(S-1+gs)*32 +: 32] = t_y[((gl*S + gs)*H + gh)*32 +: 32];
                    assign tf[S-1+gs] = t_f[(gl*S + gs)*H + gh];
                end
                for (gs = 0; gs < S - 1; gs = gs + 1) begin : g_node
                    wire [31:0] y;
                    wire f;
                    ot_hdc_v41x_qaddf #(.LAT(FX), .F12(F12)) u_a (.clk(clk), .rst_n(rst_n), .v(1'b1), .a(tn[(2*gs+1)*32 +: 32]),
                                     .b(tn[(2*gs+2)*32 +: 32]), .y(y), .fault(f));
                    wire fdq;
                    ot_hdc_v41x_dly #(.W(1), .D(FX)) u_fd (.clk(clk), .d(tf[2*gs+1] | tf[2*gs+2]), .q(fdq));
                    assign tn[gs*32 +: 32] = y;
                    assign tf[gs] = fdq | f;
                end
                assign ln_y[(gl*H + gh)*32 +: 32] = tn[31:0];
                assign ln_f[gl*H + gh] = tf[0];
            end
        end
    endgenerate
    wire ln_v, ln_pv;
    wire [15:0] ln_row0;
    wire [NL-1:0] ln_mask;
    ot_hdc_v41x_vdly #(.D(FX * LS + 1)) u_lnv (.clk(clk), .rst_n(rst_n), .d(t_ov[0] && !t_pv), .q(ln_v));
    ot_hdc_v41x_dly #(.W(16 + NL), .D(FX * LS + 1)) u_lnt (.clk(clk), .d({t_row0, t_mask}), .q({ln_row0, ln_mask}));
    // (the +1 above aligns with the register below; ln_y is FPL*LS after t_y)
    reg [NL*H*32-1:0] ln_yr;
    reg [NL*H-1:0]    ln_fr;
    always @(posedge clk) begin ln_yr <= ln_y; ln_fr <= ln_f; end
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) sc_v <= 1'b0;
        else sc_v <= ln_v;
    end
    always @(posedge clk) begin
        sc_row <= ln_row0; sc_m <= ln_mask; sc_y <= ln_yr; sc_f <= ln_fr;
    end

    // ================= p.v merges =================
    wire [NT-1:0]      m_ov;
    wire [NT*H*32-1:0] m_y;
    wire [NT*H-1:0]    m_f;
    generate
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_m
            if (BANDX != 0) begin : g_bd
                assign m_ov[gk] = bd_mov[gk];
                assign m_y[gk*H*32 +: H*32] = bd_my[gk*H*32 +: H*32];
                assign m_f[gk*H +: H] = bd_mf[gk*H +: H];
            end else if (PHYS == 0) begin : g_real
            if (MFAN != 0) begin : g_x
`ifdef OT_SVC_MERGE_H4
            // DIE-S81-85 form A (11-09): the H8 merge as two hard H4 providers (u_m.g_h4[0..1].u_h4,
            // ot_s81_svc_merge_h4), zero added cycles; equal to merge_x H=8 (tb_svc_merge_h4).
            if (H != 8) begin : g_h4_bad
                $error("OT_SVC_MERGE_H4 needs H == 8");
            end
            ot_s81_svc_merge_h8_split #(.DPT(DPT), .MLEV(MLEV), .FPL(FX), .F12(F12)) u_m (
                .clk(clk), .rst_n(zt_rn[gk]), .iv(t_ov[gk] && zt_pv[gk]), .ifin(zt_fin[gk]), .iblk(zt_blk[gk*MLEV +: MLEV]),
                .iy(t_y[gk*H*32 +: H*32]), .if_(t_f[gk*H +: H]), .ov(m_ov[gk]), .oy(m_y[gk*H*32 +: H*32]),
                .of_(m_f[gk*H +: H]));
`else
            ot_hdc_v41x_attn_merge_x #(.H(H), .DPT(DPT), .MLEV(MLEV), .FPL(FX), .F12(F12)) u_m (
                .clk(clk), .rst_n(zt_rn[gk]), .iv(t_ov[gk] && zt_pv[gk]), .ifin(zt_fin[gk]), .iblk(zt_blk[gk*MLEV +: MLEV]),
                .iy(t_y[gk*H*32 +: H*32]), .if_(t_f[gk*H +: H]), .ov(m_ov[gk]), .oy(m_y[gk*H*32 +: H*32]),
                .of_(m_f[gk*H +: H]));
`endif
            end else begin : g_s
            ot_hdc_v41x_attn_merge_s #(.H(H), .DPT(DPT), .MLEV(MLEV), .FPL(FX)) u_m (
                .clk(clk), .rst_n(zt_rn[gk]), .iv(t_ov[gk] && zt_pv[gk]), .ifin(zt_fin[gk]), .iblk(zt_blk[gk*MLEV +: MLEV]),
                .iy(t_y[gk*H*32 +: H*32]), .if_(t_f[gk*H +: H]), .ov(m_ov[gk]), .oy(m_y[gk*H*32 +: H*32]),
                .of_(m_f[gk*H +: H]));
            end
            end else begin : g_phs
            ot_hdc_v41x_attn_merge_phs #(.H(H), .DPT(DPT), .MLEV(MLEV)) u_m (
                .clk(clk), .rst_n(zt_rn[gk]), .iv(t_ov[gk] && zt_pv[gk]), .ifin(zt_fin[gk]), .iblk(zt_blk[gk*MLEV +: MLEV]),
                .iy(t_y[gk*H*32 +: H*32]), .if_(t_f[gk*H +: H]), .ov(m_ov[gk]), .oy(m_y[gk*H*32 +: H*32]),
                .of_(m_f[gk*H +: H]));
            end
        end
    endgenerate
    // SVC-LO-PVX: the merged P.V on its way to the output register (PVX 0: the merge outputs themselves)
    wire               x_ov;
    wire [NT*H*32-1:0] x_y;
    wire [NT*H-1:0]    x_f;
    generate if (PVX > 0) begin : g_pvx
        reg [PVX-1:0] v;
        always @(posedge clk or negedge rst_n)
            if (!rst_n) v <= {PVX{1'b0}};
            else v <= PVX'({v, m_ov[0]});
        assign x_ov = v[PVX-1];
        for (gk = 0; gk < NT; gk = gk + 1) begin : g_k
            localparam integer N = (SRXMUT == 6 && gk == NT - 1) ? PVX - 1 : PVX;
            wire [(PVX + 1)*(H*32 + H)-1:0] sy;
            assign sy[0 +: H*32 + H] = {m_f[gk*H +: H], m_y[gk*H*32 +: H*32]};
            for (gs = 1; gs <= PVX; gs = gs + 1) begin : g_s
                reg [H*32+H-1:0] y;
                always @(posedge clk) y <= sy[(gs - 1)*(H*32 + H) +: H*32 + H];
                assign sy[gs*(H*32 + H) +: H*32 + H] = y;
            end
            assign {x_f[gk*H +: H], x_y[gk*H*32 +: H*32]} = sy[N*(H*32 + H) +: H*32 + H];
        end
    end else begin : g_pvx0
        assign x_ov = m_ov[0]; assign x_y = m_y; assign x_f = m_f;
    end endgenerate
    localparam integer PVXC = (SRXMUT == 7 && PVX > 0) ? PVX - 1 : PVX;
    wire [7:0] m_c;
    ot_hdc_v41x_dly #(.W(8), .D(FX * MLEV + ((MFAN != 0) ? 1 : 0) + ((BANDX != 0) ? BANDM : 0) + PVXC + MPR)) u_mc (.clk(clk), .d(t_c), .q(m_c));
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) pv_v <= 1'b0;
        else pv_v <= x_ov;
    end
    always @(posedge clk) begin
        pv_c <= m_c; pv_y <= x_y; pv_f <= x_f;
    end
endmodule

// Fixed native H8 load calendar. Phase zero is the first active clock edge
// after local reset release; phase one is always reserved for RT2 replay.
// The phase never depends on a request, acceptance, ready signal or credit.
// OT_SVC_GDX: sync sets the phase (once, while the engine is idle): slices whose local resets release on different edges
// otherwise run the calendar on different phases, and the P start rounds up by one clock in some of them only.
module ot_s81_svc_rt2_load_calendar (
    input wire clk,
    input wire rst_n,
`ifdef OT_SVC_GDX
    input wire sync, sync_ph,
`endif
    output wire load_slot
);
    reg phase;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) phase <= 1'b0;
`ifdef OT_SVC_GDX
        else if (sync) phase <= sync_ph;
`endif
        else phase <= !phase;
    end
    assign load_slot = !phase;
endmodule
