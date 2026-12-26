`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81U-SVC (2026-10-17, S81-DV p4h regional service slice dsdv_svc_rs x16): dsdv_svc_att, the slice's ATTENTION SHARE
// and its 2-PC HBM service.  Successor of one quarter of dsfd_svc_c (ot_s81_svch_attq + 8 x dsfd_svch_pcs + the home's
// window source / owned-row fetch / G router), generalised from quarter QID (D = 128) to one TD = 32 head-dim TILE.
//
// Data layout (compiler, dim-sliced): the slice of tile t holds dims 32 t .. 32 t + 31 of every KV row in its OWN two
// pseudo-channels (PC-local sector addresses, PC p = 0 / 1 of the slice):
//   window ring (user u, slot s = pos mod 128, base WB from CFG):
//     codes   sector WB + 68 u + s[6:1]        on PC s[0]      (32 E4M3 codes = 256 b, the OWN_ROW block t as written)
//     scales  sector WB + 68 u + 64 + s[6]     on PC s[5]      byte s[4:0] (UE8M0 of the tile; 32 slots a sector)
//   compressed rows owned by this die / stack (gid g, region base SB = WIN_LOAD rbase): 16-row block g >> 8 of
//     9 sectors on PC g[8] at SB + 9 (g >> 9); row k = g[3:0] at bits 144 k .. 144 k + 143 of the block
//     ({E4M3 scales 16, E2M1 nibbles 128}; capacity-exact, a row read is 1 or 2 sectors).  Only owned rows are read
//     here (about 1/16 of the selection); the others arrive on ROWS frames, so the dim slicing costs no HBM bandwidth.
// No window-beat / fetched-row / G lanes: each slice reads only its own 2 PCs.  The window source, owned-row fetch and
// result routing of the svc_c home are replicated per slice on the shared q stream (lockstep by data); the G router and
// the a0 / od result emitter disappear (scores go to the score exchange and the slice's SM head, P.V leaves the 4 owner
// slices on the half's P.V return tree to the p4j entry slice, in compiled windows).
//
// q frames (SVC FRAME PROTOCOL v1.1 header; payload as svc_c unless stated):
//   12 CFG      [29:0] WB (window ring base); TOK-S81-GAPS/SVCP (10-19, G10): [32] ST valid, [31:30] ST = the die's HBM
//               stack position (P.V quarter / held-row stack); [32] = 0 keeps the parameter ST (legacy frames)
//               RTLGAP-SO (10-21, -DOT_SVC_ALLQ only): [54] ALLQ = every slice is a P.V owner (all 4 quarters on THIS
//               die: the slice's tile P.V is a per-dim sum over rows inside the tile, its window rows are in its own 2 PCs
//               and its p store holds the job's P, so no other die is needed); every selected row is then needed by
//               every tile (ROWS for all pairs), and the drain slot pvs is the 10-b all-owner slot (rs_pvslot_all)
//    3 OWN_ROW  [479:459] pos, [458:449] user; payload block b = {scale 8, codes 256}: block t is written (2 writes)
//    2 WIN_LOAD as svc_c ([29:0] SB, [88:81] wcount, [98:89] nsel, [119:99] first window pos, [458:449] user, tag)
//    7 SEL_IDS  as svc_c; the slice records per rank whether the row is this stack's (held) and fetches its own rows
//    1 ATTN_Q   as svc_c; word r = head 8 b + r / 16, dims 32 (r % 16) .. : the slice keeps r % 16 == t
//    6 ROWS     as svc_c; the slice keeps pair t / 2, half t % 2
//    5 PV       as svc_c (stored by every slice, used by the 4 slices of quarter ST, which emit P.V)
//   13 GO       (new, len 0) the compiled start: the engine share starts gd cycles after GO reaches this slice;
//               [15:0] PO = the p-feed start, [31:16] PVO = the P.V drain base, both in cycles after the share's start;
//               TOK-S81-GAPS/SVCP (10-19): [47:32] PIO = the on-die P injection start (dsdv_svc_rs_c P path: the SM's e
//               rows enter the score exchange as P beats from PIO, the fold root packs the PV frame and the entries
//               put it on the dn stream); PIO = 0 = legacy (the PV frame comes from the host q stream)
//    9 SMJ      (new) SM head job / rows: [0] start, [4:1] kind, [12:5] jid, [13] operand rows (else parameter rows,
//               r_j = payload index), [29:14] head mask (operand rows only)
//   14 SOT      (S81-SMWIRE 10-19, len 2) the SO target config of the job: parsed by dsdv_svc_sot beside this share
//               (tools/s81_dv/sm_target/dsdv_sm_wire.sv); a legal frame type here, no state in the attention share
//   15 IK_ROW   (S81/H23 10-24, attn.idx.newkey, len 1) append ONE index-key row to the HBM index-key region that the
//               paired reader dsdv_idx_rg3 scans / gathers.  Header: [29:0] KB = the region base (PC-local sector, the
//               rg3 job header's KB of that layer / user), [63:32] the key's 4 UE8M0 scales, [479:459] pos p (key
//               position), [458:449] user (provenance only, not in the address).  Payload word = the 128 E2M1 codes.
//               Layout = rg3's (tb_dsdv_idx_rg3 preload, dsdv_idx_rg3 walker / gather issue): j = p >> 4, i = p[3:0],
//               region rg = i ^ j[3:0] ^ j[7:4] ^ j[11:8] ^ j[15:12] (= the svc slice sid owning the two PCs), PC
//               p[8], n = p >> 9, c = p[7:4], a = KB + 34 n: codes[255:0] at a + 2c, codes[511:256] at a + 2c + 1,
//               scales at sector a + 32 + c[3], bytes 4 c[2:0] .. 4 c[2:0] + 3 (strobe 4 bytes).  Exactly ONE slice
//               (sid == rg) pushes the 3 writes (code lo / code hi on the payload beat, scales one edge later, all on
//               PC p[8]) into the OWN_ROW write FIFOs; every other slice drops the frame.  Writes before reads per PC
//               (the issue order below); the compiler keeps the writes out of the controller's rg3 reader slots and
//               before the next scan / gather of that layer (static schedule, no new pins).
//
// Static schedule (owner rule; no credit / ready on the on-die production path): from GO + gd the engine share runs a
// fixed program: job at cycle 0, q heads at 1 .. 16, row beats c at 1 + c (4 rows a beat, the job's row order: window
// oldest first, then the selected ranks).  Every row is CHECKED landed at its release cycle (fault, never a stall); rows
// another stack holds are fed as zero to the 12 tiles outside quarter ST (svc_c: those quarters' pairs as zero).
// The HBM boundary is elastic (owner 10-15): per-PC DQ request credits from the controller, reads into slot-addressed
// landing (no overflow possible), writes before reads per PC.  The closed engine's local valid / ready never stalls
// on this program; any refusal is a fault.
// Score beats go straight to the score exchange leaf (no FIFO, valid-only).  SVC-PV3 (10-18, owner rule): the score
// credit is REMOVED -- the engine runs with SC_CRED 0 (q.k issue never waits on a credit, no sc_cr); the exchange takes
// every beat the cycle it is produced, and a beat outside an active job is still fault 18.
// P.V (S81U-SVC4, owner rule): the p feed is COMPILED -- from cycle PO of the share it offers one step (2 p words) every
// cycle, never looking at the engine's p_ready; a step whose words have not landed (fault 20) or that the engine does
// not take (fault 21) is a sticky fault.  The 4 owner slices drain their 8 P.V beats (5 words each) in 40 consecutive
// cycles from PVO + pvs (rs_pvslot: owner k's window on the half's P.V return tree); a beat not produced by its slot is
// fault 19.  pvs puts the 4 owners of a quarter in disjoint windows at the entry's pv pins (no arbitration).
// SVC-PV (10-18): the P.V buffer pvq holds ALL 8 beats of a job (PVQ 8 = 8 beats x PVB bits).  The engine emits
// the 8 final-block beats as one 8-cycle burst; with 4 entries its pv_cr credit loop (~45 cycles) left a gap inside
// the 40-cycle drain window (fault 19, then the pointer wrap gave fault 15) and no p-feed offset can fix that
// (tb_dsdv_svc_pvdrain: depth 4 fails at every drain distance and T).  With 8 entries the credit never binds (the same
// probe passes with pv_cr never returned): the drain is purely static.  Compiler rule (tb_dsdv_svc_rs build_frames):
// PVO >= PO + 8 ceil(T / 32) + 55 (probe minimum 53 + 8 ceil(T / 32), every owner's slot pvs >= 0 on top).
// SVC-PV2 (10-18, owner rule: no runtime credit on ROM production paths): the P.V credit is REMOVED.  The engine runs
// with PV_CRED 0 (final-block p.v issue never waits on a credit, no pv_cr); pvq (PVQ 8) is sized by the compiler for
// one job's 8 beats and only the static checks remain: fault 15 = pvq overflow (a 9th beat before the drain popped),
// fault 19 = underflow (the drain slot finds no beat).
// S81-ROWX (2026-10-26, COORD TOK-DS-3 option (a); spec lanes/S81-ROWX.md): HELD-ROW EXPORT + tile-tagged ROWS
// ingress, built only with ROWX = 1 (ROWX = 0 is the pre-ROWX share, unchanged).  No new port: the export leaves on
// pv_ov / pv_od (the slice's P.V return-tree output) and the ingress arrives on q, like every other row.
//   HELD LIST   the SEL_IDS scanner appends the rank of every row this die / stack holds (g_own, the rows it fetches
//               itself) to x_rk[0 .. XN-1] in rank order (fault 24 if more than XN).
//   11 ROWX     (new, len 0, ALLQ jobs only, before GO) the export job: [15:0] XO, [21:16] NXW (words, 5 .. 40, a
//               multiple of 5), [28:22] XB (first list entry of this pass), [29] LAST (the final pass of the job).
//               From ROWX + gd (the slice-aligned start, as GO) the slice emits NXW words on pv_od, word i in share
//               cycle XO + pvs + 1 + i (pvs = the compiled all-owner P.V drain slot: the 8 tiles of a half sit in
//               disjoint 40-cycle windows at the entry pins, exactly as their P.V drain).  Word i carries list entries
//               XB + 2 i (half 0) and XB + 2 i + 1 (half 1); pv_od[512] (the P.V head flag) = (i mod 5 == 0), so the
//               export is a P.V-shaped drain for the entry and dsfd_dvland_pvrd (the compiler keeps the half's word
//               count a multiple of the pvrd nw strap).  Rows are read from the landing store (land[wcount + rank],
//               the held-row fetch result: no extra HBM read) through the engine's row read ports 0 / 1 (shared;
//               the engine program is not running before GO).  Static: no ready / credit; faults (sticky) 25 a ROWX
//               without an open ALLQ job / bad NXW / while armed, running or after GO, 26 LAST pass and the list
//               holds more than XB + 2 NXW rows (budget overflow), 27 an exported row not landed at its cycle,
//               28 an export word in the same cycle as a P.V drain word.
//   S81-ROWX2 (2026-10-26, OWNER 18:4x: rank-order slots APPROVED, B = 80 the temporary fallback): ROWX header [30] RO
//               selects the RANK-ORDER SLOT export (no per-owner budget, cannot overflow); RO = 0 is the held-list export
//               above (the B = 2 NXW fallback; compiler fallback config B = 80 = one pass NXW 40, LAST).  RO = 1 fields:
//               [15:0] XO, [21:16] NXW (as above), [34:31] NP - 1 (passes), [46:35] XP (pass period, cycles > NXW;
//               on the die = the half's 8-tile window span 8 x 40 = 320).  Word i of pass p (i < NXW, p < NP) leaves
//               pv_od in share cycle XO + pvs + 1 + p XP + i and carries RANKS 2 (p NXW + i) (half 0) and + 1 (half 1):
//               a half is valid iff its rank < nsel and the scanner marked it HELD by this die / stack (x_own, 1 b per
//               rank, written for every scanned rank like sel_held).  Every rank thus has one fixed slot on every die,
//               whichever die holds it: the slot schedule is data-independent and no count can overflow it.  Fault 26
//               (RO) = the passes do not cover the selection (2 NP NXW < nsel: a static frame error, no data
//               dependence); faults 25 / 27 / 28 as above.  Fault 24 = a held-list (RO = 0) export after the list
//               overflowed XN (RO exports never read the list).  Transport (TOK-DS compiler, not this RTL): the 15 peer
//               dies' RO streams are slot-aligned and disjoint (one holder per rank), so the peer ingress is their
//               slot-wise OR merge re-paired into PK2 words in rank order: 512 ranks x 8 tiles / 2 = 2,048 words + 1
//               header per half, independent of the selection.  The receiver's own export must not be merged into its
//               own ingress (its held ranks are already landed: fault 29).
//   12 CFG      (ROWX = 1) [57] DP valid, [56:55] DP = the die's TP position (the held-row owner test g[5:4] == DP for
//               the fetch and the export; DP valid 0 keeps the parameter DIE_ID).
//   ROW HALF    (256 b, both the export word halves and the PK2 ingress word halves; bits [128:120] stay 0: on head
//               words they are the dsdv_pv_den_stamp field): [0] v, [4:1] tile, [14:5] rank, [30:15] the row's 2 E4M3
//               scales (land [143:128]), [119:31] nibbles [88:0], [167:129] nibbles [127:89], [255:168] 0.
//    6 ROWS PK2 (header spec [0] = 1, ROWX = 1 only): payload word = 2 ROW HALVES of two DIFFERENT tiles (the slice
//               transport re-pairs the 256-b halves: one row pair each); the slice of tile t lands the half with v and
//               tile == t at land[wcount + rank] through the ROWS write port.  Fault 29: both halves for this tile, a
//               rank >= nsel, or a slot already landed.  Spec [0] = 0 = the pair ROWS word above, unchanged.
// MUT (bench negative controls): 1 = window scale byte of the neighbouring slot, 2 = ROWS half of the other tile of
// the pair, 3 = q chunk of the neighbouring tile, 4 = IK_ROW region hash without the j[15:12] term (wrong owner slice
// for p >= 2^16), 5 = IK_ROW scale bytes of the neighbouring key c ^ 1, 6 = ROWX export rank field rank ^ 1,
// 7 = PK2 ingress lands the half of the OTHER tile, 8 = RO export valid bit from sel_held (stack only, not die).
// ---------------------------------------------------------------------------------------------------------------------
`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5
`define OT_SVC_LX_L6
`define OT_SVC_LX_L12
`endif
`ifdef OT_SVC_LX_L5
`define OT_SVC_LX_ANY
`endif
`ifdef OT_SVC_LX_L6
`define OT_SVC_LX_ANY
`endif
`ifdef OT_SVC_LX_L12
`define OT_SVC_LX_ANY
`endif
`ifdef OT_SVC_GDX
`define SVC_ATT_PVS pvs_e   // drain slot + the slice's pad (see SVC-GDX)
`define SVC_ATT_GDM 9       // start delay counter: gd + gdx <= 33 + 511
`else
`define SVC_ATT_PVS pvs     // as built: the preprocessed text is unchanged
`define SVC_ATT_GDM 7
`endif
module dsdv_svc_att #(
    parameter integer MUT = 0,
    parameter integer DIE_ID = 0,
    parameter integer ST = 0,
    parameter integer PFIFO = 512,
    parameter integer PVQ = 8,                    // P.V buffer = the beats of one job (static drain, no credit)
    parameter integer DQ = 8,
    parameter bit SRAM_MACRO = 0,
    parameter integer PV_IDENTITY = 0,
    parameter integer ROWX = 0,                   // S81-ROWX held-row export + PK2 ingress (0 = pre-ROWX share)
    parameter integer XN = 128,                   // held-row list capacity (ranks of this die / stack per job)
    // S81-SVCRS R5 (11-08): heads per engine pass.  16 = today's slice (byte-identical).  8 = the half-width slice: one
    // 16-head attention op = ONE landing (WIN_LOAD / SEL_IDS / ROWS once) + TWO passes; pass j = heads 8 j .. 8 j + 7.
    //   ATTN_Q (type 1)  one frame per pass, spec[448] = j (latched as the pass head base hb); word r = local head r / 16
    //   GO (type 13)     spec[48] MORE: 1 = another pass follows on the same landing (job stays open, done not raised)
    //   SMJ SE (kind 4) follows ATTN_Q: only slices with tile[3] == hb_h take it; final SO broadcasts to all heads
    // Faults: 9 = fewer than H q words at a pass's GO.  Everything else (p feed, P.V drain, pvs windows) per pass as today.
    parameter integer H = 16
) (
    input  wire                 clk,
    input  wire                 rst_n,
    input  wire [3:0]           sid,
    input  wire [3:0]           tile,
    input  wire [7:0]           gd,
`ifdef OT_SVC_ALLQ
    input  wire [9:0]           pvs,               // compiled P.V drain slot after the job's PVO (ALLQ: rs_pvslot_all)
`else
    input  wire [7:0]           pvs,               // compiled P.V drain slot after the job's PVO (255: not an owner)
`endif
    input  wire                 root,
    // the slice's copy of the broadcast stream (centre register)
    input  wire                 q_v,
    input  wire [511:0]         q_d,
    input  wire                 hw_v,
    input  wire [290:0]         hw_d,
    // the slice's two PC faces (dsfd_svc_pc N faces)
`ifdef OT_S81_SVC_WQ_RDREG
    output wire [2*341-1:0]     qrq,
`else
    output reg  [2*341-1:0]     qrq,
`endif
    input  wire [1:0]           qrk,
    input  wire [1:0]           qwd,
    input  wire [1:0]           qrv,
    input  wire [2*256-1:0]     qr_data,
    input  wire [2*17-1:0]      qr_tag,
    input  wire [2*4-1:0]       qr_beat,
    // score beat -> score exchange leaf
    output wire                 l_v,
    output wire [H*132+19:0]    l_d,              // {row 16, mask 4, NL x H FP32 scores, NL x H flags}
    // P.V words (owner slices): word 0 {1, 0, pv_c 8, flags 64}, words 1..4 tile j's 16 heads x FP32
    output reg                  pv_ov,
`ifdef OT_SVC_ATT_LAND_SRAM
    output wire [512:0]         pv_od,
`else
    output reg  [512:0]         pv_od,
`endif
    // SM head (SMJ frames)
    output reg                  sm_st,
    output reg  [3:0]           sm_kind,
    output reg  [7:0]           sm_jid,
    output reg                  sm_rv,
    output reg                  sm_rp,
    output reg  [2:0]           sm_rj,
    output reg  [511:0]         sm_rd,
    // job
    output reg                  go_o,
    output reg  [9:0]           tjob_o,
    output reg                  done,
    output reg  [7:0]           tagj,
    // host-write status: credits returned (words issued to a PC / root markers), completed sector writes
    output reg  [1:0]           hcr,
    output reg  [1:0]           hack,
    output wire                 fault,
    output wire [31:0]          fault_code,
    // TOK-S81-GAPS/SVCP (10-19): the compiled P path offsets of the job (GO frame), the share's cycle counter and the
    // stack position (CFG) for the slice's P path / P.V slot
    output wire [15:0]          pio_o,
    output wire [15:0]          pvo_o,
    output wire [15:0]          jc_o,
    output wire [1:0]           st_o
`ifdef OT_SVC_ALLQ
    , output wire               allq_o             // CFG [54] (RTLGAP-SO): all-quarter P.V ownership of the job
`endif
    , output wire               hb_o               // R5 (H < 16): the pass head base (ATTN_Q spec[448]); 0 at H = 16
);
    // SVC-BCAST-STAGE (rc16, 11-23, -DOT_SVC_BCAST, opt-in; else rn_a = rn_e = rst_n, as built): the slice reset enters
    // this share on ONE net (split hi4 form: one landing flop at the cut face, 1,796 loads over 3.5 mm).  Two kept
    // regional relays (ot_hdc_v41x_kreg: async assert from rst_n, release +1 edge; never merged, LEC maps each) reset
    // the share's own logic (rn_a) and the engine (rn_e); each is placed by its loads.  Every stream into the share is
    // idle (valid bits reset) in the first cycle after release, so no frame and no output moves.
`ifdef OT_SVC_BCAST
    wire rn_a, rn_e;
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn_a (.clk(clk), .rst_n(rst_n), .d(1'b1), .q(rn_a));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn_e (.clk(clk), .rst_n(rst_n), .d(1'b1), .q(rn_e));
`else
    wire rn_a = rst_n, rn_e = rst_n;
`endif
    localparam integer D = 32, TD = 32, NL = 4, NT = NL * (D / TD), R = TD / H;
    localparam bit P2 = H < 16;                    // R5 two-pass build
    // Private static-calendar candidate; producer and compiler must select the same define.
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    // Native S81 H8 RT2: one fixed load slot and one reserved replay slot.
    // No other engine/profile, including H16, changes its source programme.
`ifdef OT_SVC_MERGE_H4
`ifdef OT_ATTN_HCORE
`ifdef OT_SVC_H8_REUSE_RT2
    localparam bit NATIVE_RT2_LOAD_CAL = H == 8;
`else
    localparam bit NATIVE_RT2_LOAD_CAL = 1'b0;
`endif
`else
    localparam bit NATIVE_RT2_LOAD_CAL = 1'b0;
`endif
`else
    localparam bit NATIVE_RT2_LOAD_CAL = 1'b0;
`endif
`endif
    localparam integer PFW = $clog2(PFIFO);
    localparam integer TR = 640;
    localparam bit RX = ROWX != 0;                 // S81-ROWX build
    reg [31:0] fc;
`ifdef OT_SVC_LX_ANY
    // S10 UATT-LOOP bench controls: +LXMUT=n selects the mutant of loop n (OT_SVC_LX_MUTSEL builds only); constant 0 otherwise
`ifdef OT_SVC_LX_MUTSEL
    integer lx_mut;
    initial if (!$value$plusargs("LXMUT=%d", lx_mut)) lx_mut = 0;
`else
    localparam integer lx_mut = 0;
`endif
`endif
    assign fault_code = fc;
    assign pio_o = pio; assign pvo_o = pvo; assign jc_o = jc; assign st_o = st_r;
    assign fault = |fc;

    // ------------------------------------------------------------------ frame parser (as ot_s81_svch_attq)
    reg in_frame; reg [11:0] left; reg [3:0] f_type; reg f_mine; reg [511:0] f_hdr; reg [11:0] f_idx;
    wire [3:0]  h_type = q_d[511:508];
    wire [3:0]  h_mask = q_d[506:503];
    wire [11:0] h_len  = q_d[491:480];
    wire is_hdr = q_v && !in_frame;
    wire is_pay = q_v && in_frame;
    always @(posedge clk or negedge rn_a) begin
        if (!rn_a) begin in_frame <= 0; left <= 0; f_type <= 0; f_mine <= 0; f_idx <= 0; end
        else if (is_hdr) begin
            f_type <= h_type; f_mine <= h_mask[0]; f_idx <= 0; left <= h_len; in_frame <= h_len != 0;
        end else if (is_pay) begin
            f_idx <= f_idx + 1'b1; left <= left - 1'b1; if (left == 12'd1) in_frame <= 1'b0;
        end
    end
    always @(posedge clk) if (is_hdr) f_hdr <= q_d;
    wire hdr_mine = is_hdr && h_mask[0];
    wire pay_mine = is_pay && f_mine;

    // ------------------------------------------------------------------ CFG / job state
    reg [29:0] wb, sb;
    reg [1:0] st_r;                                 // stack position: CFG [31:30] when [32], else the parameter ST
`ifdef OT_SVC_ALLQ
    reg allq_r;                                     // RTLGAP-SO: CFG [54], all 16 slices own their tile's P.V
    always @(posedge clk or negedge rn_a)
        if (!rn_a) allq_r <= 1'b0;
        else if (hdr_mine && h_type == 4'd12) allq_r <= q_d[54];
    assign allq_o = allq_r;
`endif
    reg [7:0] wcount; reg [9:0] nsel; reg [20:0] wfirst,wposition; reg [9:0] wuser;
`ifdef OT_SVC_ALLQ
    wire [1:0] pv_owner_quarter=allq_r?tile[3:2]:st_r;
`else
    wire [1:0] pv_owner_quarter=st_r;
`endif
    wire [439:0] pv_provenance;wire pv_identity_bad;
    dsdv_pv_source_identity #(.ENABLE(PV_IDENTITY)) u_pv_identity (
      .clk(clk),.rst_n(rn_a),.cfg_v(hdr_mine && h_type==4'd12),.cfg_owner(q_d[52:33]),.cfg_valid(q_d[53]),
      .launch(go),.launch_ok(job_open && !job_active && !run && !ea_busy && !dr_arm && !dr_on),.user_id(wuser),.tag_id(tagj),.quarter(pv_owner_quarter),.tile(tile),.position(wposition),
      .provenance(pv_provenance),.bad(pv_identity_bad));
    reg job_open, job_active;                       // job_open: WIN_LOAD seen, engine program not yet done
    wire start = hdr_mine && h_type == 4'd2;
    wire [9:0] tjob = 10'(wcount) + nsel;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin wb <= 0; sb <= 0; wcount <= 0; nsel <= 0; wfirst <= 0; wposition <= 0; wuser <= 0; tagj <= 0; st_r <= 2'(ST); end
        else begin
            if (hdr_mine && h_type == 4'd12) begin wb <= q_d[29:0]; if (q_d[32]) st_r <= q_d[31:30]; end
            if (start && !job_open) begin
                sb <= q_d[29:0]; wcount <= q_d[88:81]; nsel <= q_d[98:89]; wfirst <= q_d[119:99];
                wuser <= q_d[458:449]; tagj <= q_d[502:495];wposition<=q_d[479:459];
            end
        end
    always @(posedge clk) tjob_o <= tjob;

    // ------------------------------------------------------------------ PC request words
    function automatic [340:0] rd_req(input [29:0] a, input [3:0] len, input [16:0] tg);
        rd_req = {256'd0, 32'd0, tg, len, a, 1'b0, 1'b1};
    endfunction
    function automatic [340:0] wr_req(input [29:0] a, input [31:0] strb, input [255:0] d, input [16:0] tg);
        wr_req = {d, strb, tg, 4'd1, a, 1'b1, 1'b1};
    endfunction
    function automatic [4:0] pcmap(input [29:0] s);
        reg [29:0] x; x = (s >> 2) ^ (s >> 7) ^ (s >> 12); pcmap = x[4:0];
    endfunction
`ifdef OT_SVC_ATT_RDPIPE
    // the window ring base as a flop, computed from the D inputs of wb / wuser (cycle-exact: ring_r == wb + 68 * wuser
    // at every edge after the reset); the qrq window / scale requests start at a flop (was wuser -> 68 x + add -> qrq).
    // The three sums are formed in parallel and the load decode only picks one (a CFG word and a WIN_LOAD start are
    // different header types, never the same edge).
    wire ld_wb = hdr_mine && h_type == 4'd12, ld_wu = start && !job_open;
    wire [29:0] rs_keep = wb + 30'(wuser) * 30'd68;
    wire [29:0] rs_wb = q_d[29:0] + 30'(wuser) * 30'd68;
    wire [29:0] rs_wu = wb + 30'(q_d[458:449]) * 30'd68;
    reg [29:0] ring_r;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) ring_r <= 30'd0;
        else ring_r <= ld_wb ? rs_wb : ld_wu ? rs_wu : rs_keep;
    wire [29:0] ring = ring_r;
`else
    wire [29:0] ring = wb + 30'(wuser) * 30'd68;
`endif

`ifndef OT_SVC_ATT_MEM_MACRO
`ifdef OT_S81_SVC_WQ_RDREG
    initial $fatal(1, "OT_S81_SVC_WQ_RDREG requires OT_SVC_ATT_MEM_MACRO");
`endif
`ifdef OT_S81_SVC_QMEM_RDREG
    initial $fatal(1, "OT_S81_SVC_QMEM_RDREG requires OT_SVC_ATT_MEM_MACRO");
`endif
`endif
    // ------------------------------------------------------------------ write FIFOs per PC: OWN_ROW codes / scales, host
    // depth 8 each (OWN_ROW: 1 code + 1 scale write per 17-word frame; host: <= 8 words in flight on the 8 host credits)
`ifdef OT_SVC_ATT_MEM_MACRO
`ifdef OT_S81_SVC_WQ_RDREG
    localparam integer WQ_RDREG = 1;
`else
    localparam integer WQ_RDREG = 0;
`endif
    wire [340:0] wq_hd [0:2][0:1];                   // FIFO heads: g_wqm[c].g_pc[p].u_wq_mem
`else
    reg [340:0] wq [0:2][0:1][0:7];
`endif
    reg [3:0] wq_w [0:2][0:1], wq_r [0:2][0:1];
    reg [2:0] wpush; reg [340:0] wpush_d [0:2]; reg [2:0] wpush_pc;   // registered pushes (one per FIFO class)
    reg [6:0] ow_slot; reg [9:0] ow_user;
    always @(posedge clk) if (hdr_mine && h_type == 4'd3) begin ow_slot <= q_d[465:459]; ow_user <= q_d[458:449]; end
    wire [29:0] ow_ring = wb + 30'(ow_user) * 30'd68;
    wire ow_blk = pay_mine && f_type == 4'd3 && f_idx[3:0] == tile;
    wire [4:0] ow_by = (MUT == 1) ? ow_slot[4:0] + 5'd1 : ow_slot[4:0];
    // host words
    wire hw_mark = hw_d[287:256] == 32'hffffffff;
    wire hw_sec = hw_d[288] && hw_d[290:289] < 2'd2 && !hw_mark;
    wire [4:0] hw_pc = pcmap(hw_d[285:256]);
    wire hw_mine = hw_v && hw_sec && hw_pc[4:1] == sid;
    // IK_ROW (type 15): owner decode + region base at the header (registered), 3 writes from the payload beat
    function automatic [3:0] ik_rg(input [20:0] p);                       // rg3 key region of position p
        ik_rg = p[3:0] ^ p[7:4] ^ p[11:8] ^ p[15:12] ^ ((MUT == 4) ? 4'd0 : 4'(p[19:16]));
    endfunction
    wire        ik_hdr = hdr_mine && h_type == 4'd15;
    reg  [29:0] ik_base;                                                   // KB + 34 n (n = p >> 9)
    reg  [3:0]  ik_c;                                                      // key word c = p[7:4]
    reg         ik_pc, ik_own;
    reg  [31:0] ik_sc;
    always @(posedge clk) if (ik_hdr) begin
        ik_base <= q_d[29:0] + 30'({q_d[479:468], 5'd0}) + 30'({q_d[479:468], 1'b0});
        ik_c <= q_d[466:463]; ik_pc <= q_d[467]; ik_sc <= q_d[63:32];
    end
    always @(posedge clk or negedge rn_a)
        if (!rn_a) ik_own <= 1'b0;
        else if (ik_hdr) ik_own <= ik_rg(q_d[479:459]) == sid;
    wire        ik_pay = pay_mine && f_type == 4'd15 && f_idx == 12'd0 && ik_own;
    reg         ik_scl;                                                    // scale write: the edge after the payload
    always @(posedge clk or negedge rn_a) if (!rn_a) ik_scl <= 1'b0; else ik_scl <= ik_pay;
    wire [2:0]  ik_by = (MUT == 5) ? ik_c[2:0] ^ 3'd1 : ik_c[2:0];
    always @(posedge clk or negedge rn_a)
        if (!rn_a) wpush <= 0;
        else wpush <= {hw_mine, ow_blk | ik_pay | ik_scl, ow_blk | ik_pay};
    always @(posedge clk) begin
        // class 0: OWN_ROW codes | IK_ROW codes[255:0]; class 1: OWN_ROW scale | IK_ROW codes[511:256], then its scales
        // (an IK payload beat and its scale edge can never meet an OWN_ROW push: one q word a cycle, a following frame's
        // first payload beat is >= 2 edges after this payload beat)
        wpush_d[0] <= ik_pay ? wr_req(ik_base + 30'({ik_c, 1'b0}), 32'hffffffff, q_d[255:0], 17'h1fffe)
                             : wr_req(ow_ring + 30'(ow_slot[6:1]), 32'hffffffff, q_d[255:0], 17'h1fffe);
        wpush_pc[0] <= ik_pay ? ik_pc : ow_slot[0];
        wpush_d[1] <= ik_pay ? wr_req(ik_base + 30'({ik_c, 1'b1}), 32'hffffffff, q_d[511:256], 17'h1fffe)
                    : ik_scl ? wr_req(ik_base + 30'd32 + 30'(ik_c[3]), 32'hf << (4 * ik_by), 256'(ik_sc) << (32 * ik_by), 17'h1fffe)
                    : wr_req(ow_ring + 30'd64 + 30'(ow_slot[6]), 32'd1 << ow_by, 256'(q_d[263:256]) << (8 * ow_by), 17'h1fffe);
        wpush_pc[1] <= (ik_pay || ik_scl) ? ik_pc : ow_slot[5];
        wpush_d[2] <= wr_req(hw_d[285:256], 32'hffffffff, hw_d[255:0], 17'h1ffff);
        wpush_pc[2] <= hw_pc[0];
    end

    // ------------------------------------------------------------------ SEL_IDS -> per-rank stack table + own-row fetch
    reg [9:0] s_first; reg [9:0] s_cnt;
`ifndef OT_SVC_ATT_MEM_MACRO
    reg [511:0] sw [0:31];
`endif
    reg [9:0] sw_base [0:31]; reg [4:0] sw_n [0:31];
    reg [5:0] sw_w, sw_r; reg [4:0] sw_i;
    wire [4:0] sw_nc; wire [9:0] sw_bc;              // the current scanner entry's count / base (RDPIPE: registered)
    always @(posedge clk) if (hdr_mine && h_type == 4'd7) begin s_first <= q_d[9:0]; s_cnt <= q_d[19:10]; end
    // SVC-LO-SELX (SVC-LO-RTL 12-24, -DOT_SVC_SELX=N, undefined = as built): the SEL_IDS write (enable, word, count, base)
    // waits N kept stages in front of the sw memory AND of its write pointer, so the macro, its bypass registers and the
    // scanner (which starts on the pointer) keep their order; only the scan starts N edges later (compiler SEL_SCAN + N).
`ifdef OT_SVC_SELX
    localparam integer SELX = `OT_SVC_SELX;
`else
    localparam integer SELX = 0;
`endif
    wire sel_pay0 = pay_mine && f_type == 4'd7;
    wire sel_pay; wire [511:0] sel_d; wire [9:0] sw_pay_b; wire [4:0] sw_pay_n;
`ifdef OT_SVC_SEL_PENDING
    wire [511:0] sel_held;
`else
    reg [511:0] sel_held;                            // rank -> the row is this stack's (all 16 tiles arrive)
`endif
    reg [511:0] x_own;                               // S81-ROWX2: rank -> the row is held by this die / stack (RO export)
    // fetch FIFOs per PC {k 4, rank 10, block 12}
    reg [25:0] fq [0:1][0:15]; reg [4:0] fq_w [0:1], fq_r [0:1];
`ifdef OT_SVC_ATT_MEM_MACRO
    wire [511:0] swd;                                // u_sw_mem below (DIE-S81-85 form A (3))
`else
    wire [511:0] swd = sw[sw_r[4:0]];
`endif
    wire [31:0] sid_g = swd[32*sw_i +: 32];
    wire [9:0] s_rank = sw_bc + 10'(sw_i);
    wire sw_have = sw_w != sw_r;
    // S81-ROWX: the die position is a CFG field (ROWX = 1: CFG [57] valid, [56:55] position; else the parameter DIE_ID)
    // -- one die type serves every TP position, so a parameter cannot tell the dies apart
    // SVC-DIEPOS (SVC-RTL 12-25, -DOT_SVC_DIEPOS; undefined = as before): the same CFG field also with ROWX = 0.  Without it every
    // die takes the selected rows of position 0 as its own.  No port, no stage.  A SEL_IDS frame before any CFG with a valid
    // position is the sticky fault 25 (free with ROWX = 0) instead of a silent position 0.
`ifdef OT_SVC_DIEPOS
    localparam bit DPX = 1'b1;
    reg dp_v;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) dp_v <= 1'b0; else if (hdr_mine && h_type == 4'd12 && q_d[57]) dp_v <= 1'b1;
`else
    localparam bit DPX = RX;
`endif
    reg [1:0] dp_r;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) dp_r <= 2'(DIE_ID);
        else if (DPX && hdr_mine && h_type == 4'd12 && q_d[57]) dp_r <= q_d[56:55];
    wire g_own = sid_g[5:4] == (DPX ? dp_r : 2'(DIE_ID)) && sid_g[7:6] == st_r;
`ifdef OT_SVC_SCANX
`elsif OT_SVC_ATT_RDPIPE
    // both PCs' full flags from the pointer flops, then the sid select (was the select in front of the subtract)
    wire [1:0] f_full2 = {(fq_w[1] - fq_r[1]) >= 5'd16, (fq_w[0] - fq_r[0]) >= 5'd16};
    wire f_full = f_full2[sid_g[8]];
`else
    wire f_full = (fq_w[sid_g[8]] - fq_r[sid_g[8]]) >= 5'd16;
`endif
`ifndef OT_SVC_SCANX
    wire sw_step = sw_have && !(g_own && f_full);    // the fetch side waits on the elastic HBM boundary only
`else
    // SVC-SCANX (SVC-RTL 12-25, -DOT_SVC_SCANX; undefined = as built; needs OT_SVC_ATT_RDPIPE and OT_SVC_ATT_MEM_MACRO): the scanner of the
    // selected rows as a pipeline.  As built the word read decides on the step (id select 16:1, owner compare, full flag), some 40 gates in
    // one loop.  Here the step depends on registers only: an entry is loaded (sh_v) and both fetch FIFOs have room for everything under way
    // (sx_room).  The macro's word goes into the entry register sh (dsdv_svc_mem_sx), then
    //   s1 = the id and its rank, s2 = + owner / stack compare, s3 = + decoded rank, then sel_held / x_own / fetch FIFO / held list.
    // Rows leave in the same order.  17 cycles per entry of 16 rows (as built 16), at least 2 per entry, 5 more at the start: 512 rows take at
    // most 37 cycles more, the compiler's SEL_SCAN must grow with this define.  A share start (go) while a selected row is still under way is
    // the sticky fault 5: the release would take sel_held too early and silently write zero rows.
    // Bench negative controls OT_SVC_SCANX_MUT: 1 = the rank one stage short of its row,
    // 2 = no margin for the rows under way in the FIFO room, 3 = no fault at an early start.
`ifdef OT_SVC_SCANX_MUT
    localparam integer SCM = `OT_SVC_SCANX_MUT;
`else
    localparam integer SCM = 0;
`endif
`ifdef OT_SVC_SEL_PENDING
    if (1) begin : g_bad_scx $error("OT_SVC_SCANX and OT_SVC_SEL_PENDING exclude each other"); end
`endif
`ifndef OT_SVC_ATT_RDPIPE
    if (1) begin : g_bad_scx1 $error("OT_SVC_SCANX needs OT_SVC_ATT_RDPIPE"); end
`endif
`ifndef OT_SVC_ATT_MEM_MACRO
    if (1) begin : g_bad_scx2 $error("OT_SVC_SCANX needs OT_SVC_ATT_MEM_MACRO"); end
`endif
    reg sh_v, sw_rv, sx_room, sx_busy; reg [4:0] sw_nq; reg [9:0] sw_bq; reg [3:0] sh_l; reg sh_nz; reg [9:0] sh_b;
    reg s1_v, s2_v, s3_v; reg [20:0] s1_id; reg [9:0] s1_rk, s2_rk, s3_rk; reg [12:0] s2_ps; reg [15:0] s3_ps;
    reg s2_ow, s2_st, s2_pc, s3_ow; reg [1:0] s3_push;
    (* keep *) reg [15:0] s3_hi; (* keep *) reg [31:0] s3_lo; (* keep *) reg [7:0] s3_st;
    wire sel_fly;                                    // a SEL_IDS word in the SELX stages
    wire sx_step = sh_v && sx_room;
    wire sx_last = sw_i[3:0] == sh_l;
    wire sx_ld = sw_rv && !sh_v;                     // the macro's word -> sh; the pointer goes on at the same edge
    // occupancy of the two FIFOs as registered; rows not counted in it: s1, s2, s3 and the ones of the two compare edges (at most 5)
    wire [4:0] sx_occ0 = fq_w[0] - fq_r[0], sx_occ1 = fq_w[1] - fq_r[1];
    localparam [4:0] SX_LIM = (SCM == 2) ? 5'd16 : 5'd11;
    always @(posedge clk) begin
        sw_nq <= sw_n[sw_r[4:0]]; sw_bq <= sw_base[sw_r[4:0]];             // at the macro's read edge
        if (sx_ld) begin sh_l <= (sw_nq == 5'd0) ? 4'd0 : 4'(sw_nq - 5'd1); sh_nz <= sw_nq != 5'd0; sh_b <= sw_bq; end
        s1_id <= swd[32*sw_i[3:0] +: 21]; s1_rk <= sh_b + 10'(sw_i[3:0]);
        s2_rk <= s1_rk; s2_ps <= {s1_id[8], s1_id[20:9]}; s2_pc <= s1_id[8];
        s2_ow <= s1_id[5:4] == (DPX ? dp_r : 2'(DIE_ID)) && s1_id[7:6] == st_r; s2_st <= s1_id[7:6] == st_r;
        s3_rk <= (SCM == 1) ? s1_rk : s2_rk; s3_ow <= s2_ow; s3_st <= {8{s2_st}};
    end
    reg [3:0] s2_k; always @(posedge clk) begin s2_k <= s1_id[3:0]; s3_ps <= {s2_k, s2_ps[11:0]}; end
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin
            sh_v <= 1'b0; sw_rv <= 1'b0; sx_room <= 1'b0; sx_busy <= 1'b0; s1_v <= 1'b0; s2_v <= 1'b0; s3_v <= 1'b0; s3_push <= 2'd0;
            s3_hi <= 16'd0; s3_lo <= 32'd0;
        end else begin
            sw_rv <= sw_have && !sx_ld;
            if (sx_ld) sh_v <= 1'b1; else if (sx_step && sx_last) sh_v <= 1'b0;
            sx_room <= sx_occ0 < SX_LIM && sx_occ1 < SX_LIM;
            s1_v <= sx_step && sh_nz; s2_v <= s1_v; s3_v <= s2_v;
            s3_push <= {s2_v && s2_ow && s2_pc, s2_v && s2_ow && !s2_pc};
            for (int d = 0; d < 16; d = d + 1) s3_hi[d] <= s2_v && s2_rk[9:5] == 5'(d);
            for (int d = 0; d < 32; d = d + 1) s3_lo[d] <= s2_rk[4:0] == 5'(d);
            sx_busy <= sel_fly || sel_pay || sw_have || sw_rv || sh_v || s1_v || s2_v || s3_v;
        end
`endif
`ifdef OT_SVC_SEL_PENDING
    dsdv_svc_sel_mask u_sel_mask (
        .clk(clk), .rst_n(rn_a), .accept(sw_step && sw_i < sw_nc),
        .rank(s_rank), .owned(sid_g[7:6] == st_r), .visible(sel_held));
`endif
`ifdef OT_SVC_ATT_RDPIPE
    // DIE-S81-85 read-data retime (11-09): a head register per PC holds the head entry fq[p][fq_r[p]] (raw
    // {k, rank, block}), so the issue path starts at a flop (was fq_r -> 16:1 entry mux -> 9 x / 144 x / add -> qrq,
    // TT pre-route -179 ps).  The arithmetic stays at the issue (at the push it put the 16:1 sid mux of the sw word in
    // front of it, TT -200 ps).  Cycle-exact: the head is fq[p][fq_r[p]] whenever the FIFO is non-empty.
    reg [25:0] fhd [0:1];                            // {k[3:0], rank[9:0], block[11:0]}
`ifndef OT_SVC_SCANX
    wire fq_push = sw_step && sw_i < sw_nc && g_own;
`endif
`endif
    wire [9:0] sw_pay_b0 = 10'(s_first) + 10'(f_idx[5:0]) * 10'd16;
    wire [4:0] sw_pay_n0 = (32'(s_cnt) - 32'(f_idx) * 16 >= 16) ? 5'd16 : 5'(32'(s_cnt) - 32'(f_idx) * 16);
    generate if (SELX > 0) begin : g_selx
        reg [SELX-1:0] v;
        always @(posedge clk or negedge rn_a)
            if (!rn_a) v <= {SELX{1'b0}};
            else v <= SELX'({v, sel_pay0});
        assign sel_pay = v[SELX-1];
`ifdef OT_SVC_SCANX
        assign sel_fly = |v;
`endif
`ifdef OT_SVC_SELX_MUT
        localparam integer SELXD = SELX - 1;              // bench negative control: the word one stage short
`else
        localparam integer SELXD = SELX;
`endif
        ot_hdc_v41x_dly #(.W(512), .D(SELXD)) u_d (.clk(clk), .d(q_d), .q(sel_d));
        ot_hdc_v41x_dly #(.W(15), .D(SELX)) u_n (.clk(clk), .d({sw_pay_b0, sw_pay_n0}), .q({sw_pay_b, sw_pay_n}));
    end else begin : g_selx0
`ifdef OT_SVC_SCANX
        assign sel_fly = 1'b0;
`endif
        assign sel_pay = sel_pay0; assign sel_d = q_d; assign sw_pay_b = sw_pay_b0; assign sw_pay_n = sw_pay_n0;
    end endgenerate
    always @(posedge clk) if (sel_pay) begin
`ifndef OT_SVC_ATT_MEM_MACRO
        sw[sw_w[4:0]] <= sel_d;
`endif
        sw_base[sw_w[4:0]] <= sw_pay_b;
        sw_n[sw_w[4:0]] <= sw_pay_n;
    end

    // ------------------------------------------------------------------ window read generators (per PC), scale reads
    reg [7:0] wr_r [0:1]; reg wr_on [0:1]; reg [1:0] sc_n [0:1];

    // ------------------------------------------------------------------ PC issue (per PC): writes before reads
    reg [3:0] cr [0:1];
    reg [15:0] wk [0:1]; reg [4:0] wk_w [0:1], wk_r [0:1];   // write-kind FIFO (1 = host) for the wd pulses
    reg [1:0] iss_host;
    // SVC-WQNE (SVC-RTL 12-25, -DOT_SVC_WQ_NE; undefined = as built): "queue q of PC p holds a request" as a register, with exactly the value
    // of wq_w != wq_r at every edge, so the choice of the request starts at one flop per queue instead of a 4-bit compare.  0 cycles.
`ifdef OT_SVC_WQ_NE
    reg [1:0] wq_ne [0:2];
`endif
    integer p, c3;
    reg [340:0] nreq [0:1]; reg [1:0] nv; reg [2:0] npop [0:1]; reg [1:0] nwin, nsc, nf;
    reg [25:0] e; reg [11:0] o144;
    always @(*) begin
        e = '0; o144 = '0;
        for (p = 0; p < 2; p = p + 1) begin
            nreq[p] = '0; nv[p] = 1'b0; npop[p] = 3'd7; nwin[p] = 1'b0; nsc[p] = 1'b0; nf[p] = 1'b0;
            if (cr[p] != 0) begin
`ifdef OT_SVC_ATT_MEM_MACRO
`ifdef OT_SVC_WQ_NE
                if (wq_ne[2][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[2][p]; npop[p] = 3'd2; end
                else if (wq_ne[0][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[0][p]; npop[p] = 3'd0; end
                else if (wq_ne[1][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[1][p]; npop[p] = 3'd1; end
`else
                if (wq_w[2][p] != wq_r[2][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[2][p]; npop[p] = 3'd2; end
                else if (wq_w[0][p] != wq_r[0][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[0][p]; npop[p] = 3'd0; end
                else if (wq_w[1][p] != wq_r[1][p]) begin nv[p] = 1; nreq[p] = WQ_RDREG ? '0 : wq_hd[1][p]; npop[p] = 3'd1; end
`endif
`else
`ifdef OT_SVC_WQ_NE
                if (wq_ne[2][p]) begin nv[p] = 1; nreq[p] = wq[2][p][wq_r[2][p][2:0]]; npop[p] = 3'd2; end
                else if (wq_ne[0][p]) begin nv[p] = 1; nreq[p] = wq[0][p][wq_r[0][p][2:0]]; npop[p] = 3'd0; end
                else if (wq_ne[1][p]) begin nv[p] = 1; nreq[p] = wq[1][p][wq_r[1][p][2:0]]; npop[p] = 3'd1; end
`else
                if (wq_w[2][p] != wq_r[2][p]) begin nv[p] = 1; nreq[p] = wq[2][p][wq_r[2][p][2:0]]; npop[p] = 3'd2; end
                else if (wq_w[0][p] != wq_r[0][p]) begin nv[p] = 1; nreq[p] = wq[0][p][wq_r[0][p][2:0]]; npop[p] = 3'd0; end
                else if (wq_w[1][p] != wq_r[1][p]) begin nv[p] = 1; nreq[p] = wq[1][p][wq_r[1][p][2:0]]; npop[p] = 3'd1; end
`endif
`endif
                else if (wr_on[p]) begin
                    nv[p] = 1; nwin[p] = 1;
                    nreq[p] = rd_req(ring + 30'(7'(wfirst[6:0] + 7'(wr_r[p])) >> 1), 4'd1, {2'd0, 7'd0, wr_r[p]});
                end else if (sc_n[p] != 0) begin
                    nv[p] = 1; nsc[p] = 1;
                    nreq[p] = rd_req(ring + 30'd64 + 30'(sc_n[p] == 2'd2 ? 1'b0 : 1'b1), 4'd1,
                                     {2'd1, 13'd0, (sc_n[p] == 2'd2) ? 1'b0 : 1'b1, 1'(p)});
                end else if (fq_w[p] != fq_r[p]) begin
`ifdef OT_SVC_ATT_RDPIPE
                    e = fhd[p];
`else
                    e = fq[p][fq_r[p][3:0]];
`endif
                    o144 = 12'(e[25:22]) * 12'd144;
                    nv[p] = 1; nf[p] = 1;
                    nreq[p] = rd_req(sb + 30'd9 * 30'(e[11:0]) + 30'(o144[11:8]),
                                     (32'(o144[7:0]) + 144 > 256) ? 4'd2 : 4'd1, {2'd2, 1'b0, e[25:22], e[21:12]});
                end
            end
        end
    end

`ifdef OT_SVC_WQ_NE
    // next state of each bit from the pointers' flops, selected by push and pop: the pointers move exactly as in the clocked block below
    for (genvar gwq = 0; gwq < 3; gwq = gwq + 1) begin : g_wqne
        for (genvar gwp = 0; gwp < 2; gwp = gwp + 1) begin : g_p
            wire psh = wpush[gwq] && wpush_pc[gwq] == 1'(gwp);
            wire pop = nv[gwp] && npop[gwp] == 3'(gwq);
            wire [3:0] w0 = wq_w[gwq][gwp], w1 = w0 + 4'd1, r0 = wq_r[gwq][gwp], r1 = r0 + 4'd1;
            wire n_keep = psh ? w1 != r0 : w0 != r0, n_pop = psh ? w1 != r1 : w0 != r1;
            always @(posedge clk or negedge rn_a)
                if (!rn_a) wq_ne[gwq][gwp] <= 1'b0;
`ifdef OT_SVC_WQ_NE_MUT
                else wq_ne[gwq][gwp] <= n_keep;                                      // bench negative control: a pop does not empty the queue
`else
                else wq_ne[gwq][gwp] <= pop ? n_pop : n_keep;
`endif
        end
    end
`endif

    // ------------------------------------------------------------------ landing (slot-addressed: no overflow)
`ifndef OT_SVC_ATT_LAND_SRAM
    reg [255:0] land [0:TR-1];
`endif
    reg [TR-1:0] pres;
    reg [1023:0] wsc;                                // window scales, 128 slots x 8
    reg [3:0] spres;
    reg [255:0] hold [0:1];
    // ROWS
    wire rows_pk = RX && f_hdr[0];                   // S81-ROWX: PK2 (tile-tagged halves) ROWS frame
    wire rows_mine = pay_mine && f_type == 4'd6 && !rows_pk && q_d[33:31] == tile[3:1];
    wire rh = (MUT == 2) ? ~tile[0] : tile[0];
    wire [143:0] rows_bits = {q_d[290 + 16*rh +: 16], q_d[34 + 128*rh +: 128]};
    // S81-ROWX PK2 ingress: the half (v, tile == this tile) of a 2-half word
    wire [3:0] rk_t0 = q_d[4:1], rk_t1 = q_d[256 + 4:256 + 1];
    wire [3:0] rk_my = (MUT == 7) ? tile ^ 4'd1 : tile;
    wire rk_m0 = q_d[0] && rk_t0 == rk_my, rk_m1 = q_d[256] && rk_t1 == rk_my;
    wire rk_pay = RX && pay_mine && f_type == 4'd6 && rows_pk;
    wire rk_v = rk_pay && (rk_m0 || rk_m1);
    wire rk_h = !rk_m0;                              // the matching half (both matching = fault 29, half 0 lands)
    wire [255:0] rk_hw = rk_h ? q_d[511:256] : q_d[255:0];
    wire [9:0] rk_rank = rk_hw[14:5];
    wire [143:0] rk_bits = {rk_hw[30:15], rk_hw[167:129], rk_hw[119:31]};
    // the one ROWS landing write port: pair word or PK2 half
    wire rw_v = rows_mine || rk_v;
    wire [9:0] rw_slot = 10'(wcount) + (rk_v ? rk_rank : q_d[9:0]);
    wire [143:0] rw_bits = rk_v ? rk_bits : rows_bits;

    // ------------------------------------------------------------------ q store
`ifndef OT_SVC_ATT_MEM_MACRO
    reg [D*16-1:0] qmem [0:H-1];
`endif
    reg [4:0] q_have;
    wire [3:0] qt = (MUT == 3) ? tile + 4'd1 : tile;
    wire q_word = pay_mine && f_type == 4'd1 && f_idx[3:0] == qt;

    // SVC-MWX (SVC-RTL 12-24, -DOT_SVC_MWX=N, undefined = as built): N kept stages in front of the write ports of the q store, the
    // p store and the landing (PC responses incl. scales, ROWS), one branch per memory group.  Everything that counts or checks
    // a landed word (q_have, pw / pcnt, pres, spres, hold, faults 4, 14, 20, 29) takes the delayed write, so a word is visible
    // exactly when it is readable, N edges later (compiler: last write -> GO, WIN / SEL / ROWS slack and P_ARR + N).
`ifdef OT_SVC_MWX
    localparam integer MWX = `OT_SVC_MWX;
`else
    localparam integer MWX = 0;
`endif
    localparam integer MWQ = 4 + 512, MWP = 512, MWR = 2*(256 + 17 + 4), MWS = 10 + 144 + 2;
    wire p_word = pay_mine && f_type == 4'd5;
    wire m_qv, m_pv, m_rwv, m_rkv, m_rk2, m_rkr; wire [1:0] m_rv;
    wire [3:0] m_qa; wire [511:0] m_qd, m_pd; wire [511:0] m_rd; wire [33:0] m_rt; wire [7:0] m_rb;
    wire [9:0] m_rws; wire [143:0] m_rwb;
    wire [5:0] mw_v0 = {q_word, p_word, qrv, rw_v, rk_v};
    wire [MWQ-1:0] mw_q0 = {f_hdr[448], f_idx[6:4], q_d};
    wire [MWP-1:0] mw_p0 = q_d;
    wire [MWR-1:0] mw_r0 = {qr_data, qr_tag, qr_beat};
    wire [MWS-1:0] mw_s0 = {rw_slot, rw_bits, rk_m0 && rk_m1, rk_rank >= nsel};
    // SVC-LANDX (SVC-RTL 12-25, -DOT_SVC_LANDX=K, 1 <= K < MWX, landing SRAM form only; undefined = as built): the landing write of a
    // PC response (slot adder, 144-bit row shift, enable) is computed K stages in front of the end of MWX and travels finished
    // through its own K kept stages to the memory, instead of adder + shift + the whole way in one cycle.  Same edge, 0 cycles.
    // wcount is read K edges earlier: it moves only at a WIN_LOAD outside a job, and no response of a job is on its way then.
`ifdef OT_SVC_LANDX
    localparam integer LANDX = `OT_SVC_LANDX;
    // -DOT_SVC_LANDX_BANK (needs LANDX; undefined = one register set per PC): the last stage exists once per memory bank (g_x[LANDX].g_b[b]
    // u_e / u_w, kept registers), each copy drives only the write pins of its bank (dsdv_svc_land_mem_b).  Same edge, 0 cycles.
    generate if (LANDX < 1 || LANDX >= MWX) begin : g_bad_landx
        $error("dsdv_svc_att: OT_SVC_LANDX must be 1 .. OT_SVC_MWX - 1");
    end endgenerate
    wire [1:0] y_rv; wire [511:0] y_rd; wire [33:0] y_rt; wire [7:0] y_rb;       // the response K stages before the end
`endif
    generate if (MWX > 0) begin : g_mwx
        wire [6*(MWX+1)-1:0] cv; wire [MWQ*(MWX+1)-1:0] cq; wire [MWP*(MWX+1)-1:0] cp; wire [MWR*(MWX+1)-1:0] cr_; wire [MWS*(MWX+1)-1:0] cs_;
        assign cv[5:0] = mw_v0; assign cq[MWQ-1:0] = mw_q0; assign cp[MWP-1:0] = mw_p0; assign cr_[MWR-1:0] = mw_r0; assign cs_[MWS-1:0] = mw_s0;
        for (genvar gl = 1; gl <= MWX; gl = gl + 1) begin : g_s
            // q, p and s carry the same q word on separate routes (and SELX a fourth time): kept-hierarchy registers, because
            // yosys opt_merge folds equal flops inside one module whatever their wire keep attribute says
            reg [5:0] v; wire [MWQ-1:0] q; wire [MWP-1:0] p; wire [MWR-1:0] r; wire [MWS-1:0] s;
            always @(posedge clk or negedge rn_a) if (!rn_a) v <= 6'd0; else v <= cv[6*(gl-1) +: 6];
            ot_hdc_v41x_kreg #(.W(MWQ)) u_q (.clk(clk), .rst_n(1'b1), .d(cq[MWQ*(gl-1) +: MWQ]), .q(q));
            ot_hdc_v41x_kreg #(.W(MWP)) u_p (.clk(clk), .rst_n(1'b1), .d(cp[MWP*(gl-1) +: MWP]), .q(p));
            ot_hdc_v41x_kreg #(.W(MWR)) u_r (.clk(clk), .rst_n(1'b1), .d(cr_[MWR*(gl-1) +: MWR]), .q(r));
            ot_hdc_v41x_kreg #(.W(MWS)) u_s (.clk(clk), .rst_n(1'b1), .d(cs_[MWS*(gl-1) +: MWS]), .q(s));
            assign cv[6*gl +: 6] = v; assign cq[MWQ*gl +: MWQ] = q; assign cp[MWP*gl +: MWP] = p; assign cr_[MWR*gl +: MWR] = r; assign cs_[MWS*gl +: MWS] = s;
        end
        assign {m_qv, m_pv, m_rv, m_rwv, m_rkv} = cv[6*MWX +: 6];
        assign {m_qa, m_qd} = cq[MWQ*MWX +: MWQ]; assign m_pd = cp[MWP*MWX +: MWP];
`ifdef OT_SVC_MWX_MUT
        assign {m_rd, m_rt, m_rb} = cr_[MWR*(MWX-1) +: MWR];                          // bench negative control: the response word one stage short
`else
        assign {m_rd, m_rt, m_rb} = cr_[MWR*MWX +: MWR];
`endif
        assign {m_rws, m_rwb, m_rk2, m_rkr} = cs_[MWS*MWX +: MWS];
`ifdef OT_SVC_LANDX
        assign y_rv = cv[6*(MWX - LANDX) + 2 +: 2];
        assign {y_rd, y_rt, y_rb} = cr_[MWR*(MWX - LANDX) +: MWR];
`endif
    end else begin : g_mwx0
        assign {m_qv, m_pv, m_rv, m_rwv, m_rkv} = mw_v0; assign {m_qa, m_qd} = mw_q0; assign m_pd = mw_p0;
        assign {m_rd, m_rt, m_rb} = mw_r0; assign {m_rws, m_rwb, m_rk2, m_rkr} = mw_s0;
    end endgenerate

    // SVC-GDX (SVC-RTL 12-25, -DOT_SVC_GDX; undefined = as built): the slice's start delay is the role table's gd + gdx.  A CFG frame
    // with [58] = 1 loads gdx = [59 + 9 tile +: 9] and sets the phase of the RT2 load calendar (own and engine's); other CFG frames
    // change neither (reset: gdx 0, phase from the local reset release, as built).  Two reasons, both for the score-exchange nodes,
    // whose two operands must meet on one edge: where the slice's own operand is the early one no lane can delay it alone, only its
    // start; and the free-running phase rounds the P start up by 0 or 1 clock, by the edge on which this slice's reset released.  The
    // phase set here is the parity of gd + gdx, counted from the CFG frame.  CFG and GO reach a slice over the same path, so for one GO
    // the rounding is the same in every slice and for every gdx.  Send it once, with the engine idle and before the first GO.
    // It is an ordinary CFG frame otherwise: wb, stack, allq and the P.V owner load from it too, so it must carry their real values
    // (compiler: boot_cfg).  A frame during a job is not caught here; the compiler sends it only at boot.  gd <= 33 in both role
    // tables and gdx <= 511, so the 10-bit sum cannot wrap.  (The first draft had 7 bits a value; plan T28h needs up to 196 and a pad of 124.)
    // The same frame loads pvd = [203 + 9 tile +: 9]: the slice's P.V drain window starts pvd cycles later (pvs_e = pvs + pvd).  The
    // return paths of a half differ once the lanes between the slices differ; pvd levels them, so the windows stay disjoint at the entry
    // pins (tools/die_plan/svc_arrival_check.py: pv_pad).  Only the read side of the P.V buffer moves; it holds all 8 beats of a job.
    // reset: pvd 0 = as built.  pvs <= 1023 only outside a job (reset value, never an ALLQ owner's slot), slots end below 512.
`ifdef OT_SVC_GDX
    reg [8:0] gdx_r, pvd_r; reg [9:0] gd_s; reg [10:0] pvs_e; reg cal_sync, cal_ph;
    wire gdx_ld = hdr_mine && h_type == 4'd12 && q_d[58];
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin gdx_r <= 9'd0; pvd_r <= 9'd0; cal_sync <= 1'b0; end
        else begin
            cal_sync <= gdx_ld;
            if (gdx_ld) gdx_r <= q_d[59 + 9*tile +: 9];
            if (gdx_ld) pvd_r <= q_d[203 + 9*tile +: 9];
        end
    always @(posedge clk) begin pvs_e <= 11'(pvs) + 11'(pvd_r); gd_s <= 10'(gd) + 10'(gdx_r); cal_ph <= gd[0] ^ q_d[59 + 9*tile]; end
`else
    wire [7:0] gd_s = gd;
`endif
    // ------------------------------------------------------------------ static program (GO + gd)
    reg [`SVC_ATT_GDM:0] go_cnt; reg go_arm; reg go;
    reg [15:0] po, pvo, pio, jc;                    // compiled p-feed start / P.V drain base / P injection start; cycles since the share's start
    reg dr_arm, dr_on; reg [2:0] dbeat;
    reg [9:0] rc; reg run;                           // program cycle
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    reg [4:0] q_launch_count;                       // native Q head index, independent of the KV row clock
    wire native_load_slot;
    generate if(NATIVE_RT2_LOAD_CAL) begin:g_native_load_calendar
        ot_s81_svc_rt2_load_calendar u_calendar(.clk(clk),.rst_n(rn_a),
`ifdef OT_SVC_GDX
            .sync(cal_sync),.sync_ph(cal_ph),
`endif
            .load_slot(native_load_slot));
    end else begin:g_legacy_load_calendar
        assign native_load_slot=1'b1;
    end endgenerate
    // eq_v and qmem data are registered here: launch on phase1, consumed by
    // the engine on the following phase0. No index or launch depends on ready.
    wire native_q_launch = run && q_launch_count < 5'(H) && !native_load_slot;
    wire [3:0] qmem_read_index = NATIVE_RT2_LOAD_CAL ? 4'(q_launch_count) : 4'(rc - 10'd1);
`endif
    wire [9:0] nbeat = (tjob + 10'd3) >> 2;
    // ------------------------------------------------------------------ R5 pass state (H < 16 only; constant at H = 16)
    // more_h / hb_h: GO spec[48] / ATTN_Q spec[448] as they arrive; more_p / hb_p: the values of the running pass,
    // taken at its start (go), so a later pass's frames may arrive while this pass still runs.
    reg more_h, more_p, hb_h, hb_p;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin more_h <= 1'b0; more_p <= 1'b0; hb_h <= 1'b0; hb_p <= 1'b0; end
        else if (P2) begin
            if (hdr_mine && h_type == 4'd13) more_h <= q_d[48];
            if (hdr_mine && h_type == 4'd1) hb_h <= q_d[448];
            if (go) begin more_p <= more_h; hb_p <= hb_h; end
        end
    assign hb_o = P2 ? hb_p : 1'b0;

    // SVC-EIX (SVC-RTL 12-24, -DOT_SVC_EIX=N, N even, >= 4; undefined = as built): the engine program (job, q launch, row release, p
    // feed) reaches the engine N edges later: EIXA = 3 N / 8 stages between the program counters and the memory read ports (index per
    // row lane, q index, p step), EIXB = N - EIXA stages between the memory outputs and the engine inputs.  The counters, job_active, jc and p_left
    // stay at the issue side; checks 10 / 20 stand at the memory read, 11 / 12 / 13 / 21 at the engine.  Scores and P.V leave
    // N edges later against jc (compiler PIO + N, KPV + N).  N even keeps the native RT2 load phase.  EIXA + EIXB = N.
`ifdef OT_SVC_EIX
    localparam integer EIX = `OT_SVC_EIX;
`else
    localparam integer EIX = 0;
`endif
    localparam integer EIXA = (EIX * 3) / 8, EIXB = EIX - EIXA;
    initial if (EIX != 0 && (EIX < 4 || EIX % 2 != 0)) $error("dsdv_svc_att: OT_SVC_EIX must be even and >= 4");
    localparam integer EAW = 5 + 2 + 4 + 10*NL;
    wire ec_run = run && !go;                        // the program step of this cycle (go has priority)
    wire ep_i;                                       // p feed step at its compiled cycle (issue side)
    wire [1:0] pstep_i;
    wire ea_j, ea_q, ea_k, ea_c, ep_v, ea_busy;      // at the memory read: job / q / row valids (registered forms), row check, p step
    wire [1:0] pstep; wire [3:0] ea_qa; wire [10*NL-1:0] ea_rc;
    wire [3:0] ea_qa0, qmem_addr_i;
    // engine ports
    reg ej_v; reg eq_v;
`ifdef OT_SVC_ATT_MEM_MACRO
    wire [D*16-1:0] eq_w;                            // u_qmem_mem (SYNC: = eq_w <= qmem[rc - 1])
`else
    reg [D*16-1:0] eq_w;
`endif
    reg ekv_v; reg [NL-1:0] ekv_m, kc_m; reg [NL*265-1:0] ekv_w;
`ifndef OT_SVC_ATT_LAND_SRAM
    reg [NL*265-1:0] kc_w;
`endif
    wire ej_ready, eq_ready, kv_ready;
    reg [NL-1:0] rel_bad;
`ifndef OT_SVC_ATT_LAND_SRAM
    // row word at release
    function automatic [264:0] rowword(input integer row, input [255:0] l, input [1023:0] sc, input [7:0] wc,
                                       input [20:0] wf, input need);
        reg [6:0] sl;
        if (row < wc) begin
            sl = 7'(wf[6:0] + 7'(row));
            rowword = {1'b0, sc[8*sl +: 8], l};
        end else rowword = need ? {1'b1, 120'd0, l[143:0]} : {1'b1, 264'd0};
    endfunction
`endif
    // ------------------------------------------------------------------ S81-ROWX held-row list + export job state
    localparam integer XW = $clog2(XN);
    reg [9:0] x_rk [0:XN-1];                         // ranks of the rows this die / stack holds, rank order
    reg [XW:0] x_n;
    reg x_arm, x_on, x_em; reg [`SVC_ATT_GDM:0] x_gc; reg [15:0] xo, xc; reg [5:0] nxw, xi; reg [6:0] xb; reg x_last; reg [2:0] x5;
    // S81-ROWX2 rank-order slots: x_ro mode, x_np passes left after this one, x_xp pass period, x_t the next word-0
    // cycle (- 1), x_wb = p NXW (the pass's first word index), x_ovf the held list overflowed (RO = 0 exports: fault 24)
    reg x_ro, x_ovf; reg [3:0] x_np; reg [11:0] x_xp; reg [15:0] x_t; reg [9:0] x_wb;
    wire [7:0] x_k0 = 8'(xb) + {1'b0, xi, 1'b0}, x_k1 = x_k0 + 8'd1;  // list entries of export word xi
    wire [9:0] x_word = x_wb + {4'd0, xi}; // explicitly truncate before the RO address concatenation
    wire [10:0] x_o0 = {x_word, 1'b0}, x_o1 = x_o0 + 11'd1;     // RO: the ranks of export word xi of the pass
    wire [511:0] x_hm = (MUT == 8) ? sel_held : x_own;
    wire x_ov0 = x_o0 < 11'(nsel) && x_hm[x_o0[8:0]], x_ov1 = x_o1 < 11'(nsel) && x_hm[x_o1[8:0]];
    wire x_v0 = RX && x_em && (x_ro ? x_ov0 : 9'(x_k0) < 9'(x_n)), x_v1 = RX && x_em && (x_ro ? x_ov1 : 9'(x_k1) < 9'(x_n));
    wire [9:0] x_r0 = x_ro ? x_o0[9:0] : x_rk[x_k0[XW-1:0]], x_r1 = x_ro ? x_o1[9:0] : x_rk[x_k1[XW-1:0]];
    wire [9:0] x_s0 = 10'(wcount) + x_r0, x_s1 = 10'(wcount) + x_r1;
    // Read ports 0 / 1 are shared with the export; simultaneous engine
    // and export schedules still raise faults 25 / 27.
`ifdef OT_SVC_ATT_LAND_SRAM
    wire [2:0] land_we;
    wire [29:0] land_wa;
`ifdef OT_SVC_LANDX
    wire [19:0] y_slot;                              // slot of the SEL row that lands now, per PC (= wcount + tag)
`ifdef OT_SVC_LANDX_BANK
    wire [11:0] land_bwe; wire [119:0] land_bwa; wire [3071:0] land_bwd;             // per bank b and writer w: index 3 b + w
    for (genvar b = 0; b < 4; b = b + 1) begin : g_land_rows                         // the ROWS writer has no copies
        assign land_bwe[3*b + 2] = m_rwv; assign land_bwa[10*(3*b + 2) +: 10] = m_rws;
        assign land_bwd[256*(3*b + 2) +: 256] = {112'd0, m_rwb};
    end
`endif
`endif
    wire [767:0] land_wd;
    wire [NL*12-1:0] land_ra;
    wire [NL*256-1:0] lrd;
    for (genvar pc = 0; pc < 2; pc = pc + 1) begin : g_land_pc
`ifdef OT_SVC_LANDX
        reg [255:0] yhold;                           // hold[pc] as it is K edges earlier
        wire [16:0] tg = y_rt[17*pc +: 17];
        wire [3:0] beat = y_rb[4*pc +: 4];
        wire [255:0] data = y_rd[256*pc +: 256];
        wire [511:0] pair_data = {data, yhold};
        wire rv = y_rv[pc];
        wire [11:0] offset = 12'(tg[13:10]) * 12'd144;
        wire is_win = tg[16:15] == 2'd0;
        wire is_sel = tg[16:15] == 2'd2;
        always @(posedge clk) if (y_rv[pc] && is_sel && beat == 4'd0) yhold <= data;
        wire w_we = rv && (is_win || (is_sel && ((beat == 4'd0 &&
                                   32'(offset[7:0]) + 144 <= 256) || beat == 4'd1)));
        wire [9:0] w_wa = is_win ? {2'd0, tg[7:0]} : 10'(wcount) + tg[9:0];
        wire [143:0] sel_data = beat == 4'd0 ? 144'(data >> offset[7:0]) :
                                144'(pair_data >> offset[7:0]);
        wire [255:0] w_wd = is_win ? data : {112'd0, sel_data};
        wire [LANDX:0] ce; wire [(LANDX + 1)*276-1:0] cw;
        assign ce[0] = w_we; assign cw[275:0] = {w_wa, w_wa, w_wd};      // the slot twice: memory address and pres index
`ifdef OT_SVC_LANDX_BANK
        wire [1023:0] bwd;                           // the word at the copy of each bank
`endif
        for (genvar gl = 1; gl <= LANDX; gl = gl + 1) begin : g_x
`ifdef OT_SVC_LANDX_BANK
            if (gl != LANDX) begin : g_s
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_e (.clk(clk), .rst_n(rn_a), .d(ce[gl-1]), .q(ce[gl]));
                ot_hdc_v41x_kreg #(.W(266)) u_w (.clk(clk), .rst_n(1'b1), .d(cw[276*(gl-1) +: 266]), .q(cw[276*gl +: 266]));
            end
            for (genvar b = 0; b < (gl == LANDX ? 4 : 0); b = b + 1) begin : g_b
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_e (.clk(clk), .rst_n(rn_a), .d(ce[gl-1]), .q(land_bwe[3*b + pc]));
`ifdef OT_SVC_LANDX_BANK_MUT                         // bench negative control: bank 2's copy takes the word one stage early
                ot_hdc_v41x_kreg #(.W(266)) u_w (.clk(clk), .rst_n(1'b1), .d(cw[276*(b == 2 ? gl-2 : gl-1) +: 266]), .q({land_bwa[10*(3*b + pc) +: 10], bwd[256*b +: 256]}));
`else
                ot_hdc_v41x_kreg #(.W(266)) u_w (.clk(clk), .rst_n(1'b1), .d(cw[276*(gl-1) +: 266]), .q({land_bwa[10*(3*b + pc) +: 10], bwd[256*b +: 256]}));
`endif
            end
`else
            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_e (.clk(clk), .rst_n(rn_a), .d(ce[gl-1]), .q(ce[gl]));
            ot_hdc_v41x_kreg #(.W(266)) u_w (.clk(clk), .rst_n(1'b1), .d(cw[276*(gl-1) +: 266]), .q(cw[276*gl +: 266]));
`endif
            ot_hdc_v41x_kreg #(.W(10)) u_p (.clk(clk), .rst_n(1'b1), .d(cw[276*(gl-1) + 266 +: 10]), .q(cw[276*gl + 266 +: 10]));
        end
`ifdef OT_SVC_LANDX_BANK
        for (genvar b = 0; b < 4; b = b + 1) begin : g_bw
`ifdef OT_SVC_LANDX_MUT
            assign land_bwd[256*(3*b + pc) +: 256] = cw[276*(LANDX-1) +: 256];       // bench negative control: the row one stage short
`else
            assign land_bwd[256*(3*b + pc) +: 256] = bwd[256*b +: 256];
`endif
        end
        assign land_we[pc] = land_bwe[pc]; assign land_wa[10*pc +: 10] = land_bwa[10*pc +: 10];      // bank 0's copy, read by the bench only
        assign land_wd[256*pc +: 256] = land_bwd[256*pc +: 256];
`else
`ifdef OT_SVC_LANDX_MUT
        assign land_wd[256*pc +: 256] = cw[276*(LANDX-1) +: 256];                    // bench negative control: the row one stage short
`else
        assign land_wd[256*pc +: 256] = cw[276*LANDX +: 256];
`endif
        assign land_we[pc] = ce[LANDX]; assign land_wa[10*pc +: 10] = cw[276*LANDX + 256 +: 10];
`endif
        assign y_slot[10*pc +: 10] = cw[276*LANDX + 266 +: 10];
`else
        wire [16:0] tg = m_rt[17*pc +: 17];
        wire [11:0] offset = 12'(tg[13:10]) * 12'd144;
        wire [3:0] beat = m_rb[4*pc +: 4];
        wire is_win = tg[16:15] == 2'd0;
        wire is_sel = tg[16:15] == 2'd2;
        wire [255:0] data = m_rd[256*pc +: 256];
        wire [511:0] pair_data = {data, hold[pc]};
        assign land_we[pc] = m_rv[pc] && (is_win || (is_sel && ((beat == 4'd0 &&
                                   32'(offset[7:0]) + 144 <= 256) || beat == 4'd1)));
        assign land_wa[10*pc +: 10] = is_win ? {2'd0, tg[7:0]} : 10'(wcount) + tg[9:0];
        wire [143:0] sel_data = beat == 4'd0 ? 144'(data >> offset[7:0]) :
                                144'(pair_data >> offset[7:0]);
        assign land_wd[256*pc +: 256] = is_win ? data : {112'd0, sel_data};
`endif
    end
    assign land_we[2] = m_rwv;
    assign land_wa[20 +: 10] = m_rws;
    assign land_wd[512 +: 256] = {112'd0, m_rwb};

    reg [NL-1:0] land_window, land_need;
    reg [NL*8-1:0] land_scale;
    reg [NL-1:0] land_window_q, land_need_q;
    reg [NL*8-1:0] land_scale_q;
    always @(posedge clk) begin
        land_window_q <= land_window;
        land_need_q <= land_need;
        land_scale_q <= land_scale;
    end
    for (genvar r = 0; r < NL; r = r + 1) begin : g_land_row
        wire [11:0] eng_row = (12'(ea_rc[10*r +: 10]) - 12'd1) * 12'd4 + 12'(r);
        assign land_ra[12*r +: 12] = (RX && x_em && r == 0) ? {2'b00, x_s0} :
                                     (RX && x_em && r == 1) ? {2'b00, x_s1} : eng_row;
        // The macro's registered read replaces the old data capture.
        // Word-format qualifiers are registered on that same edge.
        assign ekv_w[265*r +: 265] = !ekv_m[r] ? 265'd0 :
            land_window_q[r] ? {1'b0, land_scale_q[8*r +: 8], lrd[256*r +: 256]} :
            land_need_q[r] ? {1'b1, 120'd0, lrd[256*r +: 144]} : {1'b1, 264'd0};
    end
`ifdef OT_SVC_ATT_LAND_SRAM_MUT
    localparam bit LAND_MUT = 1'b1;
`else
    localparam bit LAND_MUT = 1'b0;
`endif
`ifdef OT_SVC_LANDX_BANK
`ifndef OT_SVC_LANDX
    if (1) begin : g_bad_landx_bank $error("dsdv_svc_att: OT_SVC_LANDX_BANK needs OT_SVC_LANDX"); end
`endif
    dsdv_svc_land_mem_b #(.ROWX(RX), .MUT(LAND_MUT)) u_land_mem (
        .clk(clk), .we(land_bwe), .wa(land_bwa), .wd(land_bwd), .ra(land_ra), .rd(lrd));
`else
    dsdv_svc_land_mem #(.ROWX(RX), .MUT(LAND_MUT)) u_land_mem (
        .clk(clk), .we(land_we), .wa(land_wa), .wd(land_wd), .ra(land_ra), .rd(lrd));
`endif
`else
    reg [255:0] lrd [0:NL-1];
`endif
    integer j;
    integer row; reg need, ok;
`ifdef OT_SVC_ATT_LAND_SRAM
`ifdef OT_SVC_LX_ANY
    initial $error("dsdv_svc_att: OT_SVC_ATT_LAND_SRAM and the LOOPX forms are not combined");
`endif
`endif
`ifdef OT_SVC_LX_L6
    // L6 (S10 UATT-LOOP-DESIGN): the window-scale slot of release row j, sl = (wfirst + 4 (rc - 1) + j) mod 128, as a flop.  The D side
    // is the next-state value of wfirst (load gate start && !job_open) and rc (go: 1, run: +1), so the flop equals the old adder at
    // every edge (cycle-exact, no dates); the 128:1 wsc mux and the spres select start at the flop, not at wfirst / rc + adder.
    reg [6:0] lx_slot [0:NL-1];
    wire [9:0] lx_rc_n = go ? 10'd1 : run ? rc + 10'd1 : rc;
    wire [6:0] lx_wf_n = (start && !job_open) ? q_d[105:99] : wfirst[6:0];
    integer lj;
    wire [5*NL-1:0] ea_rn;                           // next row index at the read (EIXA stages, one per lane)
    always @(posedge clk or negedge rn_a)
        if (!rn_a) for (lj = 0; lj < NL; lj = lj + 1) lx_slot[lj] <= 7'(lj) - 7'd4;
        else for (lj = 0; lj < NL; lj = lj + 1)
            lx_slot[lj] <= lx_wf_n + {ea_rn[5*lj +: 5], 2'b00} + 7'(lj) - 7'd4 + ((lx_mut == 6) ? 7'd1 : 7'd0);
    function automatic [264:0] rowword_x(input integer row, input [255:0] l, input [7:0] scb, input [7:0] wc, input need);
        if (row < wc) rowword_x = {1'b0, scb, l};
        else rowword_x = need ? {1'b1, 120'd0, l[143:0]} : {1'b1, 264'd0};
    endfunction
`ifdef OT_SVC_LX_CHK
`ifndef SYNTHESIS
    integer lc;
    always @(posedge clk) if (rn_a) for (lc = 0; lc < NL; lc = lc + 1)
        if (lx_slot[lc] !== 7'(wfirst[6:0] + 7'(4 * (32'(ea_rc[10*lc +: 10]) - 1) + lc)))
            begin $display("LXCHK_L6 %m t=%0t j=%0d slot=%0d expect=%0d", $time, lc, lx_slot[lc], 7'(wfirst[6:0] + 7'(4 * (32'(ea_rc[10*lc +: 10]) - 1) + lc))); if (lx_mut == 0) $fatal(1, "LXCHK"); end
`endif
`endif
    generate if (EIX > 0) begin : g_eixn
        wire [5*(EIXA+1)-1:0] c [0:NL-1];
        for (genvar gn = 0; gn < NL; gn = gn + 1) begin : g_n
            assign c[gn][4:0] = lx_rc_n[4:0]; assign ea_rn[5*gn +: 5] = c[gn][5*EIXA +: 5];
            for (genvar gl = 1; gl <= EIXA; gl = gl + 1) begin : g_a
                wire [4:0] r;
                ot_hdc_v41x_kreg #(.W(5), .R(1)) u_rn (.clk(clk), .rst_n(rn_a), .d(c[gn][5*(gl-1) +: 5]), .q(r));
                assign c[gn][5*gl +: 5] = r;
            end
        end
    end else begin : g_eixn0
        assign ea_rn = {NL{lx_rc_n[4:0]}};
    end endgenerate
`endif
    always @(*) begin
        kc_m = '0; rel_bad = '0; row = 0; need = 1'b0; ok = 1'b0;
`ifdef OT_SVC_ATT_LAND_SRAM
        land_window = '0; land_need = '0; land_scale = '0;
`else
        kc_w = '0;
        for (j = 0; j < NL; j = j + 1) begin
            row = 4 * (32'(ea_rc[10*j +: 10]) - 1) + j;
            lrd[j] = land[(RX && x_em && j == 0) ? 32'(x_s0) : (RX && x_em && j == 1) ? 32'(x_s1) : row];
        end
`endif
        for (j = 0; j < NL; j = j + 1) begin
            row = 4 * (32'(ea_rc[10*j +: 10]) - 1) + j; need = 1'b0; ok = 1'b0;
            if (row < 32'(tjob)) begin
                kc_m[j] = 1'b1;
`ifdef OT_SVC_ALLQ
                need = (row < 32'(wcount)) || sel_held[row - 32'(wcount)] || tile[3:2] == st_r || allq_r;
`else
                need = (row < 32'(wcount)) || sel_held[row - 32'(wcount)] || tile[3:2] == st_r;
`endif
`ifdef OT_SVC_LX_L6
                ok = pres[row] && (row >= 32'(wcount) || spres[lx_slot[j][6:5]]);
                kc_w[265*j +: 265] = rowword_x(row, lrd[j], wsc[8*lx_slot[j] +: 8], wcount, need);
`else
                ok = pres[row] && (row >= 32'(wcount) || spres[7'(wfirst[6:0] + 7'(row)) >> 5]);
`ifdef OT_SVC_ATT_LAND_SRAM
                land_window[j] = row < 32'(wcount);
                land_need[j] = need;
                land_scale[8*j +: 8] = wsc[8*7'(wfirst[6:0] + 7'(row)) +: 8];
`else
                kc_w[265*j +: 265] = rowword(row, lrd[j], wsc, wcount, wfirst, need);
`endif
`endif
                rel_bad[j] = need && !ok;
            end
        end
    end

    // ------------------------------------------------------------------ p FIFO (stored in all; used by quarter ST)
    reg [TD*16-1:0] pmem [0:PFIFO-1];
    reg [PFW:0] pw, pr;
    wire [PFW:0] pcnt = pw - pr;
    reg [15:0] p_left;
`ifdef OT_SVC_LX_L12
    // L1 + L2 (S10 UATT-LOOP-DESIGN): the P-feed credit loop (jc compare, p_left, step) runs LX_PE_N cycles AHEAD of the engine: the
    // enable lx_ep_e is taken when jc >= po - LX_PE_N (po - LX_PE_N registered at the GO header; the compiler rule is PO >= LX_PE_N + 1),
    // and {enable, step} walk LX_PE_N flop stages to the old consumers (engine p_v, pr, faults 20 / 21, the ep_w read), so every
    // far-side value equals the old value at every edge (cycle-exact, no dates).  p_left now counts at the issue side.
    // L2: the issue side no longer reads job_active (engine -> pvq -> job_active loop); lx_fopen = set at go, cleared when the last
    // step is issued; fault 30 if job_active falls while the feed is still open (the old design silently stopped feeding then).
`ifdef OT_SVC_LX_PE_N
    localparam integer LX_PE_N = `OT_SVC_LX_PE_N;
`else
    localparam integer LX_PE_N = 3;
`endif
    reg [15:0] lx_po_n; reg lx_fopen;
    wire [1:0] lx_pstep_e = (p_left >= 16'd2) ? 2'd2 : 2'(p_left);
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    // native H8 load calendar: native_load_slot = !phase, phase a free-running toggle (ot_s81_svc_rt2_load_calendar), so its value
    // LX_PE_N cycles ahead is the present value xor (LX_PE_N odd): !native_load_slot(t + N) = !native_load_slot(t) ^ (N odd)
    wire lx_slot_e = NATIVE_RT2_LOAD_CAL ? (1'b1 ^ native_load_slot ^ 1'(LX_PE_N % 2)) : (!P2 || jc[0] == lx_po_n[0]);
    wire lx_ep_e = lx_fopen && p_left != 0 && jc >= lx_po_n && lx_slot_e;
`else
    wire lx_ep_e = lx_fopen && p_left != 0 && jc >= lx_po_n && (!P2 || jc[0] == lx_po_n[0]);
`endif
    reg [LX_PE_N-1:0] lx_v_sh; reg [2*LX_PE_N-1:0] lx_ps_sh;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin lx_v_sh <= '0; lx_ps_sh <= '0; lx_fopen <= 1'b0; end
        else begin
            lx_v_sh <= {lx_v_sh, lx_ep_e}; lx_ps_sh <= {lx_ps_sh, lx_pstep_e};
            if (go) lx_fopen <= 1'b1;
            else if (lx_ep_e && 16'(lx_pstep_e) == p_left) lx_fopen <= 1'b0;
        end
    wire lx_v_f = lx_v_sh[LX_PE_N - 1 - ((lx_mut == 1) ? 1 : 0)];
    wire [1:0] lx_ps_f = lx_ps_sh[2 * (LX_PE_N - 1 - ((lx_mut == 1) ? 1 : 0)) +: 2];
    assign pstep_i = lx_ps_f;
`ifdef OT_SVC_LX_CHK
`ifndef SYNTHESIS
    // exactness witness: the old enable, formed from the old (far-side) state, is rebuilt in a shadow counter
    reg [15:0] lx_pl_o; reg lx_ja_o;
    always @(posedge clk) if (rn_a) begin
        if (go) lx_pl_o <= (16'(tjob) + 16'(R) - 1) / 16'(R);
        else if (lx_v_f) lx_pl_o <= lx_pl_o - 16'(lx_ps_f);
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
        if (lx_v_f !== (job_active && lx_pl_o != 0 && jc >= po && (NATIVE_RT2_LOAD_CAL ? !native_load_slot : (!P2 || jc[0] == po[0]))))
`else
        if (lx_v_f !== (job_active && lx_pl_o != 0 && jc >= po && (!P2 || jc[0] == po[0])))
`endif
            begin $display("LXCHK_L1 %m t=%0t ep_v=%b job_active=%b pl_o=%0d jc=%0d po=%0d", $time, lx_v_f, job_active, lx_pl_o, jc, po); if (lx_mut == 0) $fatal(1, "LXCHK"); end
    end
`endif
`endif
`else
    assign pstep_i = (p_left >= 16'd2) ? 2'd2 : 2'(p_left);
`endif
`ifdef OT_SVC_ALLQ
    wire pvown = tile[3:2] == st_r || allq_r;
`else
    wire pvown = tile[3:2] == st_r;
`endif
    // H8 packs 4 rows/word: two PWORDS load one 32-row block in 4 steps,
    // while its fixed issue schedule takes DPT=8 cycles. Alternate-cycle feed
    // preserves the bounded-ahead bank/skid budget without runtime backpressure.
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    // The native engine already owns a two-slot P skid. A fixed phase1
    // producer push reaches its phase0 pop one edge later. First PO eligibility
    // rounds up by zero or one clock from the known reset/GO phase, never ready.
`ifdef OT_SVC_LX_L12
    assign ep_i = lx_v_f;
`else
    assign ep_i = job_active && p_left != 0 && jc >= po &&
                (NATIVE_RT2_LOAD_CAL ? !native_load_slot : (!P2 || jc[0] == po[0]));
`endif
`else
`ifdef OT_SVC_LX_L12
    assign ep_i = lx_v_f;
`else
    assign ep_i = job_active && p_left != 0 && jc >= po && (!P2 || jc[0] == po[0]);
`endif
`endif
    wire ep_ready;
`ifdef RTLGAP_MUT_ALLQ_NOP
    // RTL MUTANT (bench only): ALLQ drains every slice, but P stays gated to quarter ST -> 12 tiles of zero P.V
    wire [2*TD*16-1:0] ep_w = (tile[3:2] == st_r) ? {(pstep == 2'd2) ? pmem[pr[PFW-1:0] + 1'b1] : {TD*16{1'b1}}, pmem[pr[PFW-1:0]]} : '0;
`else
    wire [2*TD*16-1:0] ep_w = pvown ? {(pstep == 2'd2) ? pmem[pr[PFW-1:0] + 1'b1] : {TD*16{1'b1}}, pmem[pr[PFW-1:0]]} : '0;
`endif

    // SVC-EIX stages (see above): g_eix.g_a[j] in front of the memory reads, g_eix.g_b[j] behind them
`ifdef OT_SVC_ATT_MEM_MACRO
    assign ea_qa0 = qmem_addr_i;
`else
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    assign ea_qa0 = qmem_read_index;
`else
    assign ea_qa0 = 4'(rc - 10'd1);
`endif
`endif
    wire ec_chk = ec_run && rc <= nbeat;
    localparam integer EBV = 4, EBW = D*16 + NL + NL*265 + 2*TD*16;
    wire ee_j, ee_q, ee_k, ee_p; wire [D*16-1:0] ee_qw; wire [NL-1:0] ee_km; wire [NL*265-1:0] ee_kw; wire [2*TD*16-1:0] ee_pw;
    generate if (EIX > 0) begin : g_eix
        wire [EAW*(EIXA+1)-1:0] ca; wire [EBV*(EIXB+1)-1:0] cv; wire [EBW*(EIXB+1)-1:0] cd; wire [EIXA:0] bz;
        assign ca[EAW-1:0] = {ej_v, eq_v, ekv_v, ec_chk, ep_i, pstep_i, ea_qa0, {NL{rc}}};
        assign bz[0] = 1'b0;
        for (genvar gl = 1; gl <= EIXA; gl = gl + 1) begin : g_a
            // the row index travels once per lane: kept-hierarchy registers, equal copies in one module would be folded
            wire [EAW-1:0] r; reg [EAW-10*NL-1:0] c;
            always @(posedge clk or negedge rn_a) if (!rn_a) c <= '0; else c <= ca[EAW*(gl-1) + 10*NL +: EAW - 10*NL];
            assign r[EAW-1 -: EAW - 10*NL] = c;
            for (genvar gn = 0; gn < NL; gn = gn + 1) begin : g_n
                ot_hdc_v41x_kreg #(.W(10), .R(1)) u_rc (.clk(clk), .rst_n(rn_a), .d(ca[EAW*(gl-1) + 10*gn +: 10]), .q(r[10*gn +: 10]));
            end
            assign ca[EAW*gl +: EAW] = r; assign bz[gl] = |r[EAW-1 -: 5];
        end
        assign {ea_j, ea_q, ea_k, ea_c, ep_v, pstep, ea_qa, ea_rc} = ca[EAW*EIXA +: EAW];
        assign ea_busy = |bz;
        assign cv[EBV-1:0] = {ea_j, ea_q, ea_k, ep_v}; assign cd[EBW-1:0] = {eq_w, ekv_m, ekv_w, ep_w};
        for (genvar gl = 1; gl <= EIXB; gl = gl + 1) begin : g_b
            (* keep = "true" *) reg [EBV-1:0] v; (* keep = "true" *) reg [EBW-1:0] d;
            always @(posedge clk or negedge rn_a) if (!rn_a) v <= '0; else v <= cv[EBV*(gl-1) +: EBV];
            always @(posedge clk) d <= cd[EBW*(gl-1) +: EBW];
            assign cv[EBV*gl +: EBV] = v; assign cd[EBW*gl +: EBW] = d;
        end
        assign {ee_j, ee_q, ee_k, ee_p} = cv[EBV*EIXB +: EBV];
`ifdef OT_SVC_EIX_MUT
        assign {ee_qw, ee_km, ee_kw, ee_pw} = cd[EBW*(EIXB-1) +: EBW];                // bench negative control: the words one stage short
`else
        assign {ee_qw, ee_km, ee_kw, ee_pw} = cd[EBW*EIXB +: EBW];
`endif
    end else begin : g_eix0
        assign {ea_j, ea_q, ea_k, ea_c, ep_v, pstep, ea_qa, ea_rc} = {ej_v, eq_v, ekv_v, ec_chk, ep_i, pstep_i, ea_qa0, {NL{rc}}};
        assign ea_busy = 1'b0;
        assign {ee_j, ee_q, ee_k, ee_p} = {ea_j, ea_q, ea_k, ep_v}; assign {ee_qw, ee_km, ee_kw, ee_pw} = {eq_w, ekv_m, ekv_w, ep_w};
    end endgenerate

    // ------------------------------------------------------------------ engine (unchanged, D = 32: S = 1, LS = 0)
    wire sc_v; wire [15:0] sc_row; wire [NL-1:0] sc_m; wire [NL*H*32-1:0] sc_y; wire [NL*H-1:0] sc_f;
    wire pv_v; wire [7:0] pv_c; wire [NT*H*32-1:0] pv_y; wire [NT*H-1:0] pv_f;
`ifdef SVCQ_ENG_FG3
    localparam integer E_FPL = 3, E_FML = 3, E_TS = 0, E_NAR = 0, E_MF = 0, E_TRX = 0, E_F12 = 0, E_FX = 0;
`else
    localparam integer E_FPL = 4, E_FML = 6, E_TS = 1, E_NAR = 1, E_MF = 1, E_TRX = 1, E_F12 = 1, E_FX = 5;
`endif
    // S81-A1 (S81-ARCH-RTL 11-11): SRX relay stages on every engine tile input (ot_hdc_v41x_attn_s SRX / SRXT).  One
    // compiled schedule serves every slice, so SRX is die-wide (-DOT_SVC_SRX=<n>; undefined = 0, as built) and the
    // compiler moves PIO and KPV by SRX (scores +SRX, P.V +2 SRX a pass).  -DOT_SVC_SRXT=<1024-bit leader table> is the
    // type's relay tree (its plan internal stations); undefined = one shared chain.
`ifdef OT_SVC_SRX
    localparam integer E_SRX = `OT_SVC_SRX;
`else
    localparam integer E_SRX = 0;
`endif
// -DOT_SVC_NSTAGE=3 (SRX > 0 only): third staging buffer + mid job slot, covers the SRX round trip on back-to-back
// jobs (S81-ARCH-RTL-2 11-11, COORD ruling); undefined = 2, as built.
`ifdef OT_SVC_NSTAGE
    localparam integer E_NSTAGE = `OT_SVC_NSTAGE;
`else
    localparam integer E_NSTAGE = 2;
`endif
`ifdef OT_SVC_SRXT
    localparam [1023:0] E_SRXT = `OT_SVC_SRXT;
`else
    localparam [1023:0] E_SRXT = 1024'd0;
`endif
`ifdef OT_SVC_MERGE_H4
    ot_s81_svc_attn_s
`else
    ot_hdc_v41x_attn_s
`endif
                       #(.H(H), .D(D), .TD(TD), .NL(NL), .TROWS(TR), .SRAM_MACRO(SRAM_MACRO), .PWORDS(2),
                         .ILV(1), .REPL(2), .NSTAGE(E_NSTAGE), .FPL(E_FPL), .FML(E_FML), .NBANKP(0), .TILE_S(E_TS),
                         .NARROW(E_NAR), .MFAN(E_MF), .TRX(E_TRX), .F12(E_F12), .FPLX(E_FX),
                         .SC_CRED(0), .PV_CRED(0), .SRX(E_SRX), .SRXT(E_SRXT)
`ifdef OT_SVC_SRXA
                         // SVC-LO-STG (SVC-LO-RTL 12-22, opt-in; needs -DOT_SVC_MERGE_H4, -DOT_SVC_BCAST, OT_SVC_SRX >= 2):
                         // per-tile taps of the relay tree, 4 bits per tile as ONE plain integer (no quote for the kit
                         // define line), e.g. 4951 = 16'h1357: tile 0 stage 7, tile 1 stage 5, tile 2 stage 3, tile 3
                         // stage 1.  Zero added cycles: no compiler move beyond OT_SVC_SRX.
                         , .SRXA(`OT_SVC_SRXA)
`endif
`ifdef OT_SVC_PVX
                         // SVC-LO-PVX (SVC-LO-RTL 12-24, opt-in; needs -DOT_SVC_MERGE_H4): kept stages between the P.V merges
                         // and the engine's P.V output register, die-wide; the compiler moves KPV by the same number.
                         , .PVX(`OT_SVC_PVX)
`endif
`ifdef OT_SVC_XSX
                         // SVC-LO-XSX (SVC-LO-RTL 12-24, opt-in): register stages on every tile output, die-wide (PIO + XSX)
                         , .XSX(`OT_SVC_XSX)
`endif
`ifdef OT_SVC_BAND
                         // HARD-S81-SVC-1 11-13 (COORD svc option A): each engine lane band = one registered module
                         // ot_s81_svc_band (needs -DOT_SVC_MERGE_H4 and -DOT_SVC_SRX >= 1): scores +2, P.V +2 more.
                         // v2: capture depth 2 + registered merge inputs: scores +3, P.V +4 on top of SRX
                         , .BANDX(2), .BANDM(1)
`ifdef OT_S81C_TILE_REACH
                         , .BANDT(5)            // distributed per-core input relay chain
`elsif OT_S81C_TILE_STAGE
                         , .BANDT(1)            // the tile's per-core input stage: scores and P.V +1 more
`endif
`endif
                         ) u_eng (
        .clk(clk), .rst_n(rn_e),
`ifdef OT_SVC_GDX
        .cal_sync(cal_sync), .cal_ph(cal_ph),
`endif
        .job_v(ee_j), .job_t({6'd0, tjob}), .job_ready(ej_ready),
        .q_v(ee_q), .q_w(ee_qw), .q_ready(eq_ready),
        .kv_v(ee_k), .kv_m(ee_km), .kv_w(ee_kw), .kv_ready(kv_ready),
        .sc_v(sc_v), .sc_row(sc_row), .sc_m(sc_m), .sc_y(sc_y), .sc_f(sc_f), .sc_cr(1'b0),
        .p_v(ee_p), .p_w(ee_pw), .p_ready(ep_ready),
        .pv_v(pv_v), .pv_c(pv_c), .pv_y(pv_y), .pv_f(pv_f), .pv_cr(1'b0),
        .qk_iss(), .pv_iss());
    assign l_v = sc_v;
    assign l_d = {sc_row, sc_m, sc_y, sc_f};

    // ------------------------------------------------------------------ P.V words (owner slices)
    localparam integer PVB = 8 + NT*H*32 + NT*H;
    localparam integer PA = $clog2(PVQ);
`ifdef OT_SVC_PVQ_WR
    wire pw_we;                                          // a beat of this owner is written into the buffer at this edge
`ifdef OT_SVC_PVQ_MACRO
    // no such module = compile error in every tool ($fatal is only a warning under -Wno-fatal)
    OT_SVC_PVQ_WR_excludes_OT_SVC_PVQ_MACRO u_bad_macro ();
`endif
`elsif OT_SVC_PVQ_MACRO
`else
    reg [PVB-1:0] pvq [0:PVQ-1];
`endif
    reg [PA:0] pvw, pvr;
    reg [2:0] p_i;
    reg [3:0] pv_n;
`ifdef OT_SVC_PVQ_MACRO
    // SVC-LO-PVQ (SVC-LO-RTL 12-22, opt-in; undefined = as built): the P.V buffer (PVQ x PVB flops and a PVQ:1 read mux of
    // PVB bits; 8 x 1,064 on the H8 kits) as generated 1R1W macros, cycle-exact (dsdv_svc_mem_ar, SYNC 0): the D input of
    // the read pointer addresses the macro, and a write of the cycle before to that row is bypassed, so pb is the
    // combinational flop-array read at every cycle.  Zero added cycles; same depth, order and faults 15 / 19.  pvr moves
    // only at the last word of a drained beat (below); both pointers reset to 0 with the wrapper (rn_a).
    // Bench negative controls: OT_SVC_PVQ_MACRO_MUT = macro read one cycle late, OT_SVC_PVQ_MACRO_MUT1 = no write bypass.
`ifdef OT_SVC_PVQ_MACRO_MUT
    localparam integer PVQ_MUT = 2;
`elsif OT_SVC_PVQ_MACRO_MUT1
    localparam integer PVQ_MUT = 1;
`else
    localparam integer PVQ_MUT = 0;
`endif
    wire [PA:0] pvr_n = (pvown && dr_on && p_i == 3'd4) ? pvr + 1'b1 : pvr;
    wire [PVB-1:0] pb;
    dsdv_svc_mem_ar #(.W(PVB), .DEPTH(PVQ), .AW(PA), .MUT(PVQ_MUT)) u_pvq_mem (
        .clk(clk), .ra_n(pvr_n[PA-1:0]), .we(pv_v), .wa(pvw[PA-1:0]), .wd({pv_c, pv_y, pv_f}), .rd(pb));
`elsif OT_SVC_PVQ_WR
    // SVC-RTL 12-25 (opt-in; undefined = as built): OT_SVC_PVQ_WR = 1 .. 4 register stages between the engine's P.V output and the
    // P.V buffer, for a buffer placed far from it.  As built, pv_v and pvw drive the enables of all PVQ x PVB flops (8 x 1,064
    // on H8).  Here the buffer is cut into groups that follow the P.V merges (ot_s81_svc_merge_h4: 4 heads of one tile, 128
    // bits): 2 groups of 64 bits a merge, and per head half one group with its flags (the lower half also holds pv_c).  Every
    // group has its own data stages, its own valid stages, its own one-hot row pointer and a registered row enable, so an
    // enable drives the bits of one group in one row and no group spans two merges.
    // Dates: every beat is written OT_SVC_PVQ_WR cycles later; the drain slot does not move, so the compiled PVO must leave that
    // many cycles between the first beat and its slot.  pvw counts the delayed writes: a beat not yet written at its slot
    // is fault 19 and a write into a full buffer is fault 15, as today.
    // The registers sit in kept hierarchies: the flat synthesis merges equal registers of one module.
    // Bench negative controls (OT_SVC_PVQ_WR_MUT): 1 = group 3 writes the wrong row, 2 = every write one more cycle late,
    // 3 = group 3 is never written.
`ifdef OT_SVC_PVQ_WR_MUT
    localparam integer PWM = `OT_SVC_PVQ_WR_MUT;
`else
    localparam integer PWM = 0;
`endif
    localparam integer PWN = `OT_SVC_PVQ_WR + ((PWM == 2) ? 1 : 0);
    localparam integer PWY = NT*H/2;                     // word groups of 64 bits
    localparam integer PWH = H/4;                        // flag groups, one per head half (H8)
    if (`OT_SVC_PVQ_WR < 1 || `OT_SVC_PVQ_WR > 4 || PVQ != 2**PA || H % 4 != 0) begin : g_pw_bad
        OT_SVC_PVQ_WR_must_be_1_to_4 u_bad ();
    end
    wire [PVB-1:0] pvd = {pv_c, pv_y, pv_f};
    wire [PVB-1:0] pb;
    wire [PWN:0] pw_c;
    assign pw_c[0] = pv_v && pvown;
    assign pw_we = pw_c[PWN];
    for (genvar gn = 1; gn <= PWN; gn = gn + 1) begin : g_pwc
        ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v (.clk(clk), .rst_n(rn_a), .d(pw_c[gn-1]), .q(pw_c[gn]));
    end
    for (genvar gq = 0; gq < PWY + PWH; gq = gq + 1) begin : g_pvq
        localparam integer HH = (gq < PWY) ? 0 : gq - PWY;
        localparam integer W = (gq < PWY) ? 64 : (HH == 0) ? NT*4 + 8 : NT*4;
        wire [W*(PWN+1)-1:0] dc;                         // data, stage by stage
        wire [PWN-1:0] vc;                               // valid, one stage ahead of the data
        wire [W-1:0] rd;
        if (gq < PWY) begin : g_y
            assign dc[0 +: W] = pvd[NT*H + 64*gq +: 64];
            assign pb[NT*H + 64*gq +: 64] = rd;
        end else begin : g_f
            for (genvar gt = 0; gt < NT; gt = gt + 1) begin : g_t
                assign dc[4*gt +: 4] = pvd[H*gt + 4*HH +: 4];
                assign pb[H*gt + 4*HH +: 4] = rd[4*gt +: 4];
            end
            if (HH == 0) begin : g_c
                assign dc[NT*4 +: 8] = pvd[PVB-1 -: 8];
                assign pb[PVB-1 -: 8] = rd[NT*4 +: 8];
            end
        end
        assign vc[0] = pw_c[0];
        for (genvar gn = 1; gn <= PWN; gn = gn + 1) begin : g_s
            if (gn < PWN) begin : g_v
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v (.clk(clk), .rst_n(rn_a), .d(vc[gn-1]), .q(vc[gn]));
            end
            ot_hdc_v41x_kreg #(.W(W), .R(0)) u_d (.clk(clk), .rst_n(1'b1), .d(dc[W*(gn-1) +: W]), .q(dc[W*gn +: W]));
        end
        // row of the next beat, one-hot; bit 0 is stored inverted, so the reset to 0 selects row 0
        wire [PVQ-1:0] rq, rw, re;
        assign rw = rq ^ PVQ'(1);
        ot_hdc_v41x_kreg #(.W(PVQ), .R(1)) u_rw (.clk(clk), .rst_n(rn_a),
            .d((vc[PWN-1] ? {rw[PVQ-2:0], rw[PVQ-1]} : rw) ^ PVQ'(1)), .q(rq));
        wire [PVQ-1:0] rn = (PWM == 1 && gq == 3) ? {rw[PVQ-2:0], rw[PVQ-1]} : (PWM == 3 && gq == 3) ? {PVQ{1'b0}} : rw;
        ot_hdc_v41x_kreg #(.W(PVQ), .R(1)) u_re (.clk(clk), .rst_n(rn_a), .d({PVQ{vc[PWN-1]}} & rn), .q(re));
        reg [W-1:0] m [0:PVQ-1];
        for (genvar gw = 0; gw < PVQ; gw = gw + 1) begin : g_w
            always @(posedge clk) if (re[gw]) m[gw] <= dc[W*PWN +: W];
        end
`ifdef OT_SVC_PVQ_HEAD
        // Head word of this group as a register (OT_SVC_PVQ_HEAD, see below), fed by the delayed write.  The advance of the read
        // row (p_i 4) is known at p_i 0, because a drain never pauses: it comes through 4 registers per group, and every group
        // has its own one-hot read row.
        wire [4:0] ha;
        wire [PVQ-1:0] hq, hr, hx;
        assign ha[0] = pvown && dr_on && p_i == 3'd0;
        for (genvar gn = 1; gn <= 4; gn = gn + 1) begin : g_ha
            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_a (.clk(clk), .rst_n(rn_a), .d(ha[gn-1]), .q(ha[gn]));
        end
        assign hr = hq ^ PVQ'(1);
        assign hx = ha[4] ? {hr[PVQ-2:0], hr[PVQ-1]} : hr;   // the head row after this edge
        ot_hdc_v41x_kreg #(.W(PVQ), .R(1)) u_hr (.clk(clk), .rst_n(rn_a), .d(hx ^ PVQ'(1)), .q(hq));
        wire [W*(PVQ+1)-1:0] hs;
        assign hs[0 +: W] = {W{1'b0}};
        for (genvar gw = 0; gw < PVQ; gw = gw + 1) begin : g_h
            assign hs[W*(gw+1) +: W] = hs[W*gw +: W] | (m[gw] & {W{hr[(gw + PVQ - 1) % PVQ]}});   // the row behind the head
        end
`ifdef OT_SVC_PVQ_HEAD_MUT
        wire hh = 1'b0;
`else
        wire hh = |(re & hx);
`endif
        reg [W-1:0] h;
        always @(posedge clk)
            if (hh) h <= dc[W*PWN +: W];
            else if (ha[4]) h <= hs[W*PVQ +: W];
        assign rd = h;
`ifdef OT_SVC_MEM_COV
        if (gq == 0) begin : g_cov
            integer hcv_w = 0, hcv_adv = 0, hcv_hit0 = 0, hcv_hit1 = 0, hcv_rd = 0, hcv_bad = 0;
            always @(posedge clk) if (rn_a) begin
                if (|re) hcv_w <= hcv_w + 1;
                if (ha[4]) hcv_adv <= hcv_adv + 1;
                if (hh && !ha[4]) hcv_hit0 <= hcv_hit0 + 1;
                if (hh && ha[4]) hcv_hit1 <= hcv_hit1 + 1;
                if (dr_on && pvr != pvw) begin
                    hcv_rd <= hcv_rd + 1;
                    if (h !== m[pvr[PA-1:0]]) hcv_bad <= hcv_bad + 1;
                end
            end
            final $display("PVH_COV %m writes=%0d advances=%0d write_into_head=%0d write_at_advance=%0d reads=%0d reads_wrong=%0d",
                           hcv_w, hcv_adv, hcv_hit0, hcv_hit1, hcv_rd, hcv_bad);
        end
`endif
`else
        assign rd = m[pvr[PA-1:0]];
`endif
    end
`else
    always @(posedge clk) if (pv_v) pvq[pvw[PA-1:0]] <= {pv_c, pv_y, pv_f};
`ifdef OT_SVC_PVQ_HEAD
    // SVC-RTL 12-25 (opt-in; undefined = as built): the P.V head entry as a register in front of the p_i word select (was
    // pvr -> PVQ:1 mux of PVB bits -> p_i select -> drain word).  pvh is the flop-array word pvq[pvr] in every cycle in which
    // that entry has been written since the reset: on the advance it takes entry pvr + 1 (pvr1, a pointer flop of its own),
    // and a write that hits the entry which is the head after this edge goes into pvh as well.  Zero added cycles.  Only an
    // underflowing drain after a warm reset (fault 19, the entry was never written) can show another stale word than the array.
    // Bench negative control: OT_SVC_PVQ_HEAD_MUT = the write into the head entry is not captured.
    reg  [PVB-1:0] pvh;
    reg  [PA-1:0]  pvr1;
    wire pvh_adv = pvown && dr_on && p_i == 3'd4;
`ifdef OT_SVC_PVQ_HEAD_MUT
    wire pvh_hit = 1'b0;
`else
    wire pvh_hit = pv_v && (pvh_adv ? pvw[PA-1:0] == pvr1 : pvw[PA-1:0] == pvr[PA-1:0]);
`endif
    always @(posedge clk or negedge rn_a)
        if (!rn_a) pvr1 <= PA'(1);
        else if (pvh_adv) pvr1 <= pvr1 + 1'b1;
    always @(posedge clk)
        if (pvh_hit) pvh <= {pv_c, pv_y, pv_f};
        else if (pvh_adv) pvh <= pvq[pvr1];
    wire [PVB-1:0] pb = pvh;
`ifdef OT_SVC_MEM_COV
    integer hcv_w = 0, hcv_adv = 0, hcv_hit0 = 0, hcv_hit1 = 0, hcv_rd = 0, hcv_bad = 0;
    always @(posedge clk) if (rn_a) begin
        if (pv_v) hcv_w <= hcv_w + 1;
        if (pvh_adv) hcv_adv <= hcv_adv + 1;
        if (pvh_hit && !pvh_adv) hcv_hit0 <= hcv_hit0 + 1;
        if (pvh_hit && pvh_adv) hcv_hit1 <= hcv_hit1 + 1;
        if (dr_on && pvr != pvw) begin
            hcv_rd <= hcv_rd + 1;
            if (pvh !== pvq[pvr[PA-1:0]]) hcv_bad <= hcv_bad + 1;
        end
    end
    final $display("PVH_COV %m writes=%0d advances=%0d write_into_head=%0d write_at_advance=%0d reads=%0d reads_wrong=%0d",
                   hcv_w, hcv_adv, hcv_hit0, hcv_hit1, hcv_rd, hcv_bad);
`endif
`else
    wire [PVB-1:0] pb = pvq[pvr[PA-1:0]];
`endif
`endif
`ifdef OT_SVC_PVQ_HEAD
`ifdef OT_SVC_PVQ_MACRO
    if (1) begin : g_bad_pvq
        $error("OT_SVC_PVQ_HEAD and OT_SVC_PVQ_MACRO exclude each other: the macro form has no flop array to read the next entry from");
    end
`endif
`endif
    // S81-ROWX export word: 2 ROW HALVES (list entries x_k0 / x_k1), head flag on word 0 of every 5
    function automatic [255:0] xhalf(input v, input [3:0] t, input [9:0] r, input [143:0] b);
        xhalf = v ? {88'd0, b[127:89], 9'd0, b[88:0], b[143:128], r, t, 1'b1} : 256'd0;
    endfunction
    wire [9:0] x_q0 = (MUT == 6) ? x_r0 ^ 10'd1 : x_r0, x_q1 = (MUT == 6) ? x_r1 ^ 10'd1 : x_r1;
    // H8 native collector identity: bit32 is pass head base; 63:33 stay zero.
    // H16 retains all64 logical flag bits and its original header bytes.
    wire [63:0] pv_header_flags = P2 ? {31'd0, hb_p, 32'(pb[NT*H-1:0])} : 64'(pb[NT*H-1:0]);
`ifdef OT_SVC_ATT_LAND_SRAM
    reg export_word_q, export_head_q;
    reg [3:0] export_tile_q;
    reg [1:0] export_valid_q;
    reg [9:0] export_rank0_q, export_rank1_q;
    reg [512:0] pv_saved;
    wire [512:0] pv_export = {export_head_q,
        xhalf(export_valid_q[1], export_tile_q, export_rank1_q, lrd[256 +: 144]),
        xhalf(export_valid_q[0], export_tile_q, export_rank0_q, lrd[0 +: 144])};
    assign pv_od = export_word_q ? pv_export : pv_saved;
    always @(posedge clk) begin
        export_word_q <= !dr_on && RX && x_em;
        if (!dr_on && RX && x_em) begin
            export_head_q <= x5 == 3'd0;
            export_tile_q <= tile;
            export_valid_q <= {x_v1, x_v0};
            export_rank0_q <= x_q0;
            export_rank1_q <= x_q1;
        end
        if (dr_on)
            pv_saved <= (p_i == 0) ? {1'b1, pv_provenance, pb[PVB-1 -: 8], pv_header_flags} :
                {1'b0, 512'(pb[NT*H + 32'(p_i - 1)*H*32 +: H*32])};
        else if (export_word_q)
            pv_saved <= pv_export; // retain the last export across idle cycles
    end
`else
`ifdef OT_SVC_LX_L5
    // L5 (S10 UATT-LOOP-DESIGN): the drain-start compare (jc == pvo + pvs, 16 b) is taken one cycle early into a flop lx_hit_q (exactly
    // the old condition at every edge: the D side forms it from the next-state values of go, dr_arm, jc, pvo, st_r, allq_r), and
    // LX_NC local copies of {dr_on, p_i} start from that flop.  Each copy drives its own slice of the 513 b pv_od mux (5:1 x 512).
    // The original dr_on / p_i stay for the low-fan-out users (faults 19, 28, the beat counter, pv_ov).  Cycle-exact: no dates.
    localparam integer LX_NC = 3;
    localparam integer LX_SW = 171;                  // 513 / LX_NC
    wire lx_hdr13 = hdr_mine && h_type == 4'd13;
    wire lx_go_n = !lx_hdr13 && go_arm && go_cnt == 0;
    wire [15:0] lx_jc_n = go ? 16'd1 : (jc == 16'hffff ? jc : jc + 1'b1);
    wire [15:0] lx_pvo_n = lx_hdr13 ? q_d[31:16] : pvo;
    reg lx_hit_q;
    wire lx_dr_arm_n = go ? pvown : (lx_hit_q ? 1'b0 : dr_arm);
`ifdef OT_SVC_ALLQ
    wire lx_pvown_n = (tile[3:2] == ((hdr_mine && h_type == 4'd12 && q_d[32]) ? q_d[31:30] : st_r)) || ((hdr_mine && h_type == 4'd12) ? q_d[54] : allq_r);
`else
    wire lx_pvown_n = tile[3:2] == ((hdr_mine && h_type == 4'd12 && q_d[32]) ? q_d[31:30] : st_r);
`endif
    wire lx_hit_n = lx_pvown_n && lx_dr_arm_n && !lx_go_n && lx_jc_n == lx_pvo_n + 16'(`SVC_ATT_PVS);
    always @(posedge clk or negedge rn_a)
        if (!rn_a) lx_hit_q <= 1'b0; else lx_hit_q <= lx_hit_n;
    (* keep *) reg [LX_NC-1:0] lx_dr_on;
    (* keep *) reg [2:0] lx_pi [0:LX_NC-1];
    integer lk;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) for (lk = 0; lk < LX_NC; lk = lk + 1) begin lx_dr_on[lk] <= 1'b0; lx_pi[lk] <= 3'd0; end
        else if (pvown) for (lk = 0; lk < LX_NC; lk = lk + 1) begin
            if (lx_hit_q && !(lx_mut == 5 && lk == 1)) begin lx_dr_on[lk] <= 1'b1; lx_pi[lk] <= 3'd0; end
            if (lx_dr_on[lk]) begin
                lx_pi[lk] <= (lx_pi[lk] == 3'd4) ? 3'd0 : lx_pi[lk] + 1'b1;
                if (lx_pi[lk] == 3'd4 && dbeat == 3'd7) lx_dr_on[lk] <= 1'b0;
            end
        end
    wire [512:0] lx_xw = {x5 == 3'd0, xhalf(x_v1, tile, x_q1, lrd[1][143:0]), xhalf(x_v0, tile, x_q0, lrd[0][143:0])};
    wire [512:0] lx_dw [0:LX_NC-1];
    for (genvar gk = 0; gk < LX_NC; gk = gk + 1) begin : g_lxpv
        assign lx_dw[gk] = (lx_pi[gk] == 0) ? {1'b1, pv_provenance, pb[PVB-1 -: 8], pv_header_flags} : {1'b0, 512'(pb[NT*H + 32'(lx_pi[gk] - 1)*H*32 +: H*32])};
        always @(posedge clk) begin
            if (lx_dr_on[gk]) pv_od[LX_SW*gk +: LX_SW] <= lx_dw[gk][LX_SW*gk +: LX_SW];
            else if (RX && x_em) pv_od[LX_SW*gk +: LX_SW] <= lx_xw[LX_SW*gk +: LX_SW];
        end
    end
`ifdef OT_SVC_LX_CHK
`ifndef SYNTHESIS
    integer lcc;
    always @(posedge clk) if (rn_a) begin
        if (lx_hit_q !== (pvown && dr_arm && !go && jc == pvo + 16'(`SVC_ATT_PVS))) begin $display("LXCHK_L5 %m t=%0t hit_q=%b", $time, lx_hit_q); if (lx_mut == 0) $fatal(1, "LXCHK"); end
        for (lcc = 0; lcc < LX_NC; lcc = lcc + 1)
            if (lx_dr_on[lcc] !== dr_on || lx_pi[lcc] !== p_i) begin $display("LXCHK_L5 %m t=%0t copy=%0d dr_on=%b/%b p_i=%0d/%0d", $time, lcc, lx_dr_on[lcc], dr_on, lx_pi[lcc], p_i); if (lx_mut == 0) $fatal(1, "LXCHK"); end
    end
`endif
`endif
`else
    always @(posedge clk) if (dr_on)
        pv_od <= (p_i == 0) ? {1'b1, pv_provenance, pb[PVB-1 -: 8], pv_header_flags} : {1'b0, 512'(pb[NT*H + 32'(p_i - 1)*H*32 +: H*32])};
        else if (RX && x_em)
        pv_od <= {x5 == 3'd0, xhalf(x_v1, tile, x_q1, lrd[1][143:0]), xhalf(x_v0, tile, x_q0, lrd[0][143:0])};
`endif
`endif

`ifdef OT_SVC_ATT_MEM_MACRO
    // ------------------------------------------------------------------ DIE-S81-85 form A (3) (11-09): sw / wq / qmem as
    // generated 1R1W macros (ot_sram_1r1w_32x128_m1_r0c0), cycle-exact (dsdv_svc_mem_ar / _la; tb_svc_mem_ar + svc_rs lock-step):
    // each read pointer's D input addresses the macro, so the combinational flop-array reads keep their cycles (0 delta).
    // No reset term in the address cones: every pointer enable is false while the async-reset state is held (sw_have,
    // cr / wq_w, dr_on, pio = 0), so the D input already equals the reset pointer (keeps the reset tree off the address).
`ifdef OT_SVC_ATT_MEM_MACRO_MUT
    localparam integer MEM_MUT = 2;                  // bench negative control: macro read one cycle late
`else
    localparam integer MEM_MUT = 0;
`endif
    // sw: the scanner advance depends on the word read (g_own / f_full -> sw_step), so the two-bank lookahead form
    // (dsdv_svc_mem_la: macro address from the sw_r flop only; TT pre-route of the ar form was -107 ps at 833 ps)
`ifdef OT_SVC_SCANX
    // the current entry's word: macro read -> bank select -> the entry register (ids only, 16 x 21 bits are used)
    dsdv_svc_mem_sx #(.W(512), .AW(5)) u_sw_mem (
        .clk(clk), .rp(sw_r[4:0]), .ld(sx_ld), .we(sel_pay), .wa(sw_w[4:0]), .wd(sel_d), .rd(swd));
    assign sw_nc = 5'd0; assign sw_bc = 10'd0;       // as-built scanner only
`ifdef OT_SVC_MEM_COV
    integer scv_st = 0, scv_ld = 0, scv_p0 = 0, scv_p1 = 0, scv_full = 0, scv_one = 0, scv_onew = 0, scv_n1 = 0, scv_n16 = 0, scv_mx0 = 0, scv_mx1 = 0, scv_hit = 0;
    always @(posedge clk) if (rn_a) begin
        if (sx_step) scv_st <= scv_st + 1;
        if (sx_ld) begin scv_ld <= scv_ld + 1; if (sw_nq == 5'd1) scv_n1 <= scv_n1 + 1; if (sw_nq == 5'd16) scv_n16 <= scv_n16 + 1; end
        if (s3_push[0]) scv_p0 <= scv_p0 + 1;
        if (s3_push[1]) scv_p1 <= scv_p1 + 1;
        if (sh_v && !sx_room) scv_full <= scv_full + 1;
        if (sel_pay && 6'(sw_w - sw_r) == 6'd1) scv_one <= scv_one + 1;             // exactly one entry waits, a new one is written
        if (sel_pay && 6'(sw_w - sw_r) == 6'd1 && sx_ld) scv_onew <= scv_onew + 1;  // ... and it is taken at this very edge
        if (sel_pay && sw_w == sw_r) scv_hit <= scv_hit + 1;                         // written into the empty queue
        if (32'(sx_occ0) > scv_mx0) scv_mx0 <= 32'(sx_occ0);
        if (32'(sx_occ1) > scv_mx1) scv_mx1 <= 32'(sx_occ1);
    end
    final $display("SCX_COV %m steps=%0d entries=%0d entries_of_1=%0d entries_of_16=%0d push0=%0d push1=%0d stalls=%0d write_empty=%0d write_at_one=%0d write_at_one_and_load=%0d max_fifo=%0d,%0d",
                   scv_st, scv_ld, scv_n1, scv_n16, scv_p0, scv_p1, scv_full, scv_hit, scv_one, scv_onew, scv_mx0, scv_mx1);
`endif
`elsif OT_SVC_ATT_RDPIPE
    // read-data retime (11-09): the word is a flop (dsdv_svc_mem_lr), so the scanner decision starts at a flop, not
    // at the macro clk->q; the load select is the advance (sw_adv), the macro address the sw_r flop + 1 / 2.
`ifdef OT_SVC_ATT_RDPIPE_MUT1
    localparam integer LR_MUT = 1;                   // negative control: the write into the held entry is not captured
`else
    localparam integer LR_MUT = MEM_MUT;
`endif
    wire sw_adv = sw_step && (sw_i == 5'd15 || sw_i + 1'b1 >= sw_nc);
    dsdv_svc_mem_lr #(.W(512), .AW(5), .MUT(LR_MUT)) u_sw_mem (
        .clk(clk), .rp(sw_r[4:0]), .adv(sw_adv), .we(sel_pay), .wa(sw_w[4:0]), .wd(sel_d), .rd(swd));
    // the current entry's count / base as flops, loaded like the word H (the 32:1 sw_n / sw_base mux at the sw_r flop
    // was in front of sw_adv -> the H load enables, TT -173 ps): write into entry sw_r + sw_adv -> the written value, else on
    // an advance the entry sw_r + 1 (read from the flop arrays at the sw_r flop); the write-hit tests are from flops.
    reg [4:0] sw_nh; reg [9:0] sw_bh;
    wire [4:0] sw_r1 = sw_r[4:0] + 5'd1;
    wire nb_h0 = sel_pay && sw_w[4:0] == sw_r[4:0], nb_h1 = sel_pay && sw_w[4:0] == sw_r1;
    always @(posedge clk)
        if (LR_MUT != 1 && (sw_adv ? nb_h1 : nb_h0)) begin sw_nh <= sw_pay_n; sw_bh <= sw_pay_b; end
        else if (sw_adv) begin sw_nh <= sw_n[sw_r1]; sw_bh <= sw_base[sw_r1]; end
    assign sw_nc = sw_nh; assign sw_bc = sw_bh;
`ifdef OT_SVC_MEM_COV
    integer rcv_step = 0, rcv_adv = 0, rcv_psh = 0, rcv_emp = 0, rcv_ref = 0, rcv_full = 0, rcv_ring = 0;
    always @(posedge clk) if (rn_a) begin
        if (sw_step) rcv_step <= rcv_step + 1;
        if (sw_adv) rcv_adv <= rcv_adv + 1;
        if (fq_push) rcv_psh <= rcv_psh + 1;
        if (fq_push && fq_w[sid_g[8]] == fq_r[sid_g[8]] + 5'(nf[sid_g[8]])) rcv_emp <= rcv_emp + 1;
        if (nf != 0) rcv_ref <= rcv_ref + 1;
        if (sw_have && g_own && f_full) rcv_full <= rcv_full + 1;
        if ((nwin != 0 || nsc != 0) && ring != 0) rcv_ring <= rcv_ring + 1;
    end
    final $display("RDP_COV %m scan_steps=%0d scan_entries_done=%0d fifo_pushes=%0d push_into_empty_head=%0d fifo_pops=%0d full_stalls=%0d ring_requests=%0d",
                   rcv_step, rcv_adv, rcv_psh, rcv_emp, rcv_ref, rcv_full, rcv_ring);
`endif
`else
    assign sw_nc = sw_n[sw_r[4:0]]; assign sw_bc = sw_base[sw_r[4:0]];
    dsdv_svc_mem_la #(.W(512), .AW(5), .MUT(MEM_MUT)) u_sw_mem (
        .clk(clk), .rp(sw_r[4:0]), .we(sel_pay), .wa(sw_w[4:0]), .wd(sel_d), .rd(swd));
`endif
    genvar gwc, gwp;
    for (gwc = 0; gwc < 3; gwc = gwc + 1) begin : g_wqm
        for (gwp = 0; gwp < 2; gwp = gwp + 1) begin : g_pc
            wire [2:0] ra_n = (nv[gwp] && npop[gwp] == 3'(gwc)) ? wq_r[gwc][gwp][2:0] + 3'd1 : wq_r[gwc][gwp][2:0];
            dsdv_svc_mem_ar #(.W(341), .DEPTH(8), .AW(3), .MUT(MEM_MUT)) u_wq_mem (
                .clk(clk), .ra_n(ra_n), .we(wpush[gwc] && wpush_pc[gwc] == 1'(gwp)), .wa(wq_w[gwc][gwp][2:0]),
                .wd(wpush_d[gwc]), .rd(wq_hd[gwc][gwp]));
        end
    end
    if (WQ_RDREG) begin : g_wq_capture
        // Capture the heads locally, before request selection. The issue
        // decision and non-write request are registered at the same edge.
        for (genvar port = 0; port < 2; port++) begin : g_port
            dsdv_svc_wq_capture u_capture (
                .clk(clk), .head_0(wq_hd[0][port]), .head_1(wq_hd[1][port]),
                .head_2(wq_hd[2][port]), .valid(nv[port]), .source(npop[port]),
                .read_req(nreq[port]), .request(qrq[341*port +: 341]));
        end
    end
    // pvq is not converted in this block: -DOT_SVC_PVQ_MACRO converts it where it is declared (u_pvq_mem above); without that
    // define it stays a flop array here (some bound flows map it to 32x128 macros themselves: ot_t7_pvq_capture_v2).
`ifdef OT_S81_SVC_QMEM_RDREG
    // Read one edge before eq_v is launched. The prior-edge write bypass
    // makes the prefetched value read-first at the original launch edge.
    // Native RT2 launches only on phase 1; its index is stable in phase 0.
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    assign qmem_addr_i = go ? 4'd0 : NATIVE_RT2_LOAD_CAL ? 4'(q_launch_count) : 4'(rc);
`else
    assign qmem_addr_i = go ? 4'd0 : 4'(rc);
`endif
    localparam integer QMEM_SYNC = 0;
    wire [D*16-1:0] qmem_prefetch;
    reg [D*16-1:0] qmem_capture;
    always @(posedge clk) qmem_capture <= qmem_prefetch;
    assign eq_w = qmem_capture;
`else
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
    assign qmem_addr_i = qmem_read_index;
`else
    assign qmem_addr_i = 4'(rc - 10'd1);
`endif
    localparam integer QMEM_SYNC = 1;
`endif
    // P2 only writes rows 0 through 7. Keep the four-bit read address for rc=0.
    localparam integer QMEM_WAW = P2 ? 3 : 4;
    dsdv_svc_mem_ar #(.W(D*16), .DEPTH(H), .AW(4), .SYNC(QMEM_SYNC), .WAW(QMEM_WAW)) u_qmem_mem (
        .clk(clk), .ra_n(ea_qa), .we(m_qv),
        .wa(QMEM_WAW'(m_qa)), .wd(m_qd),
`ifdef OT_S81_SVC_QMEM_RDREG
        .rd(qmem_prefetch));
`else
        .rd(eq_w));
`endif
`ifndef SYNTHESIS
    // bench visibility (warm-reset lock-step): the read pointers of the last edge before reset assertion
    reg [5:0] tb_sw_r, tb_sw_w; reg [23:0] tb_wq_r; reg [9:0] tb_rc;
    always @(posedge clk) if (rn_a) begin
        tb_sw_r <= sw_r; tb_sw_w <= sw_w; tb_rc <= rc;
        tb_wq_r <= {wq_r[2][1], wq_r[2][0], wq_r[1][1], wq_r[1][0], wq_r[0][1], wq_r[0][0]};
    end
    always @(negedge rn_a) if ($time > 10)
        $display("SVC_ATT_WRST %m t=%0t sw_r=%0d sw_w=%0d wq_r=%06h rc=%0d", $time, tb_sw_r, tb_sw_w, tb_wq_r, tb_rc);
`endif
`endif
`ifndef OT_SVC_ATT_MEM_MACRO
    assign sw_nc = sw_n[sw_r[4:0]]; assign sw_bc = sw_base[sw_r[4:0]];   // flop form of the scanner entry's count / base
`endif
    // ------------------------------------------------------------------ sequential
    integer k;
    always @(posedge clk) begin
        // write FIFO pushes
`ifndef OT_SVC_ATT_MEM_MACRO
        for (k = 0; k < 3; k = k + 1) if (wpush[k]) wq[k][wpush_pc[k]][wq_w[k][wpush_pc[k]][2:0]] <= wpush_d[k];
`endif
        // q store
`ifndef OT_SVC_ATT_MEM_MACRO
        if (m_qv) qmem[P2 ? 4'(m_qa[2:0]) : m_qa] <= m_qd;
`endif
        // p store
        if (m_pv) pmem[pw[PFW-1:0]] <= m_pd;
        // landing writes: PC responses, ROWS
        for (k = 0; k < 2; k = k + 1) if (m_rv[k]) begin
            reg [16:0] tg; reg [11:0] o144; reg [511:0] two; reg [9:0] slot;
            tg = m_rt[17*k +: 17];
            case (tg[16:15])
`ifndef OT_SVC_ATT_LAND_SRAM
                2'd0: land[tg[7:0]] <= m_rd[256*k +: 256];
`endif
                2'd1: wsc[256 * {tg[1], tg[0]} +: 256] <= m_rd[256*k +: 256];
                2'd2: begin
                    o144 = 12'(tg[13:10]) * 12'd144;
                    two = {m_rd[256*k +: 256], hold[k]};
                    slot = 10'(wcount) + tg[9:0];
`ifndef OT_SVC_ATT_LAND_SRAM
                    if (32'(o144[7:0]) + 144 <= 256 && m_rb[4*k +: 4] == 4'd0)
                        land[slot] <= {112'd0, 144'(m_rd[256*k +: 256] >> o144[7:0])};
                    else if (m_rb[4*k +: 4] == 4'd1)
                        land[slot] <= {112'd0, 144'(two >> o144[7:0])};
`endif
                    if (m_rb[4*k +: 4] == 4'd0) hold[k] <= m_rd[256*k +: 256];
                end
                default: ;
            endcase
        end
`ifndef OT_SVC_ATT_LAND_SRAM
        if (m_rwv) land[m_rws] <= {112'd0, m_rwb};
`endif
        // S81-ROWX held list: every row this die / stack holds, in the scanner's rank order
`ifdef OT_SVC_SCANX
        if (RX && s3_v && s3_ow && 32'(x_n) < XN) x_rk[x_n[XW-1:0]] <= s3_rk;
        for (k = 0; k < 2; k = k + 1) if (s3_push[k]) fq[k][fq_w[k][3:0]] <= {s3_ps[15:12], s3_rk, s3_ps[11:0]};
`else
        if (RX && sw_step && sw_i < sw_nc && g_own && 32'(x_n) < XN) x_rk[x_n[XW-1:0]] <= s_rank;
        // fetch FIFO push
        if (sw_step && sw_i < sw_nc && g_own)
            fq[sid_g[8]][fq_w[sid_g[8]][3:0]] <= {sid_g[3:0], s_rank, sid_g[20:9]};
`endif
`ifdef OT_SVC_ATT_RDPIPE
        for (k = 0; k < 2; k = k + 1) begin
`ifdef OT_SVC_SCANX
            if (s3_push[k] && fq_w[k] == fq_r[k] + 5'(nf[k])) fhd[k] <= {s3_ps[15:12], s3_rk, s3_ps[11:0]};
`else
`ifdef OT_SVC_ATT_RDPIPE_MUT2
            if (1'b0)                                // negative control: the push into an empty head is not captured
`else
            if (fq_push && sid_g[8] == 1'(k) && fq_w[k] == fq_r[k] + 5'(nf[k]))
`endif
                fhd[k] <= {sid_g[3:0], s_rank, sid_g[20:9]};
`endif
            else if (nf[k])
                fhd[k] <= fq[k][4'(fq_r[k][3:0] + 4'd1)];
        end
`endif
        // SEL words
        // engine program inputs
`ifndef OT_SVC_ATT_MEM_MACRO
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
        eq_w <= qmem[ea_qa];
`else
        eq_w <= qmem[ea_qa];
`endif
`endif
`ifndef OT_SVC_ATT_LAND_SRAM
        ekv_w <= kc_w;
`endif
        ekv_m <= kc_m;
        // PC request flops
`ifndef OT_S81_SVC_WQ_RDREG
        for (k = 0; k < 2; k = k + 1) qrq[341*k +: 341] <= nv[k] ? nreq[k] : '0;
`endif
    end

    always @(posedge clk or negedge rn_a) begin
        if (!rn_a) begin
            for (k = 0; k < 3; k = k + 1) begin wq_w[k][0] <= 0; wq_w[k][1] <= 0; wq_r[k][0] <= 0; wq_r[k][1] <= 0; end
            for (k = 0; k < 2; k = k + 1) begin
                cr[k] <= 4'(DQ); wk_w[k] <= 0; wk_r[k] <= 0; wr_on[k] <= 0; wr_r[k] <= 0; sc_n[k] <= 0;
                fq_w[k] <= 0; fq_r[k] <= 0;
            end
            sw_w <= 0; sw_r <= 0; sw_i <= 0;
`ifndef OT_SVC_SEL_PENDING
            sel_held <= 0;
`endif
            pres <= 0; spres <= 0; q_have <= 0;
            x_n <= 0; x_arm <= 0; x_on <= 0; x_em <= 0; x_gc <= 0; xo <= 0; xc <= 0; nxw <= 0; xi <= 0; xb <= 0;
            x_last <= 0; x5 <= 0; x_ro <= 0; x_ovf <= 0; x_np <= 0; x_xp <= 0; x_t <= 0; x_wb <= 0; x_own <= 0;
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
            job_open <= 0; job_active <= 0; go_arm <= 0; go_cnt <= 0; go <= 0; run <= 0; rc <= 0; q_launch_count <= 0;
`else
            job_open <= 0; job_active <= 0; go_arm <= 0; go_cnt <= 0; go <= 0; run <= 0; rc <= 0;
`endif
            po <= 0; pvo <= 0; pio <= 0; jc <= 0; dr_arm <= 0; dr_on <= 0; dbeat <= 0;
            ej_v <= 0; eq_v <= 0; ekv_v <= 0; pw <= 0; pr <= 0; p_left <= 0;
            pvw <= 0; pvr <= 0; p_i <= 0; pv_n <= 0; pv_ov <= 0; done <= 0; go_o <= 0;
            hcr <= 0; hack <= 0; iss_host <= 0; fc <= 0;
            sm_st <= 0; sm_rv <= 0; sm_rp <= 0; sm_rj <= 0; sm_kind <= 0; sm_jid <= 0; sm_rd <= 0;
        end else begin
            // ---- write FIFO pointers
            for (k = 0; k < 3; k = k + 1) if (wpush[k]) begin
                wq_w[k][wpush_pc[k]] <= wq_w[k][wpush_pc[k]] + 1'b1;
                if (wq_w[k][wpush_pc[k]] - wq_r[k][wpush_pc[k]] >= 4'd8) fc[0] <= 1'b1;
            end
            // ---- issue
            iss_host <= 0;
            for (k = 0; k < 2; k = k + 1) begin
                cr[k] <= cr[k] - 4'(nv[k]) + 4'(qrk[k]);
                if (nv[k] && npop[k] != 3'd7) begin
                    wq_r[npop[k]][k] <= wq_r[npop[k]][k] + 1'b1;
                    wk[k][wk_w[k][3:0]] <= npop[k] == 3'd2;
                    wk_w[k] <= wk_w[k] + 1'b1;
                end
                if (qwd[k]) begin
                    wk_r[k] <= wk_r[k] + 1'b1;
                    if (wk_w[k] == wk_r[k]) fc[1] <= 1'b1;            // a write done with no write outstanding
                end
                if (nwin[k]) begin
                    if (32'(wr_r[k]) + 2 >= 32'(wcount)) wr_on[k] <= 1'b0;
                    wr_r[k] <= wr_r[k] + 8'd2;
                end
                if (nsc[k]) sc_n[k] <= sc_n[k] - 2'd1;
                if (nf[k]) fq_r[k] <= fq_r[k] + 1'b1;
                if (qrk[k] && cr[k] == 4'(DQ) && !nv[k]) fc[2] <= 1'b1;      // credit overflow
            end
            iss_host <= {nv[1] && npop[1] == 3'd2, nv[0] && npop[0] == 3'd2};
            hcr <= 2'(iss_host[0]) + 2'(iss_host[1]) + 2'(root && hw_v && hw_mark);
            hack <= 2'(qwd[0] && wk[0][wk_r[0][3:0]]) + 2'(qwd[1] && wk[1][wk_r[1][3:0]]);
            if (root && hw_v && !hw_sec && !(hw_mark && hw_d[288] && hw_d[290:289] < 2'd2)) fc[3] <= 1'b1;
            // ---- responses
            for (k = 0; k < 2; k = k + 1) if (m_rv[k]) begin
                reg [16:0] tg; reg [11:0] o144;
                tg = m_rt[17*k +: 17];
                o144 = 12'(tg[13:10]) * 12'd144;
                case (tg[16:15])
                    2'd0: pres[tg[7:0]] <= 1'b1;
                    2'd1: spres[{tg[1], tg[0]}] <= 1'b1;
                    2'd2: if ((32'(o144[7:0]) + 144 <= 256 && m_rb[4*k +: 4] == 4'd0) || m_rb[4*k +: 4] == 4'd1)
`ifdef OT_SVC_LANDX
`ifdef OT_SVC_ATT_LAND_SRAM
                              pres[y_slot[10*k +: 10]] <= 1'b1;
`else
                              pres[10'(wcount) + tg[9:0]] <= 1'b1;
`endif
`else
                              pres[10'(wcount) + tg[9:0]] <= 1'b1;
`endif
                    default: fc[4] <= 1'b1;                                   // a response to no read
                endcase
            end
            if (m_rwv) pres[m_rws] <= 1'b1;
            if (m_rkv && (m_rk2 || m_rkr || pres[m_rws])) fc[29] <= 1'b1;   // PK2 ingress
            // ---- SEL words / scanner
            if (sel_pay) begin sw_w <= sw_w + 1'b1; if (sw_w - sw_r >= 6'd32) fc[5] <= 1'b1; end
`ifdef OT_SVC_SCANX
            if (sx_ld) sw_r <= sw_r + 1'b1;
            if (sx_step) sw_i <= sx_last ? 5'd0 : sw_i + 1'b1;
            for (int d = 0; d < 512; d = d + 1) if (s3_hi[d / 32] && s3_lo[d % 32]) begin
                sel_held[d] <= s3_st[d / 64];
                if (RX) x_own[d] <= s3_ow;
            end
            for (k = 0; k < 2; k = k + 1) if (s3_push[k]) fq_w[k] <= fq_w[k] + 1'b1;
            if (RX && s3_v && s3_ow) begin
                if (32'(x_n) < XN) x_n <= x_n + 1'b1; else x_ovf <= 1'b1;
            end
            if (go && sx_busy && SCM != 3) fc[5] <= 1'b1;                 // the share starts before the scan has ended
`else
            if (sw_step) begin
                if (sw_i < sw_nc) begin
`ifndef OT_SVC_SEL_PENDING
                    sel_held[s_rank] <= sid_g[7:6] == st_r;
`endif
                    if (g_own) fq_w[sid_g[8]] <= fq_w[sid_g[8]] + 1'b1;
                    if (RX) x_own[s_rank] <= g_own;                                   // RO held mask
                    if (RX && g_own) begin
                        if (32'(x_n) < XN) x_n <= x_n + 1'b1; else x_ovf <= 1'b1;        // held list overflow
                    end
                end
                if (sw_i == 5'd15 || sw_i + 1'b1 >= sw_nc) begin sw_i <= 0; sw_r <= sw_r + 1'b1; end
                else sw_i <= sw_i + 1'b1;
            end
`endif
            // ---- job start (WIN_LOAD)
            if (start) begin
                if (job_open) fc[6] <= 1'b1;                                  // a job while one is open
                if (h_len != 0 || q_d[88:81] > 8'd128 || q_d[98:89] > 10'd512) fc[7] <= 1'b1;
                job_open <= 1'b1; done <= 1'b0; pres <= 0; spres <= 0; q_have <= 0;
                if (RX) begin x_n <= 0; x_ovf <= 1'b0; if (x_arm || x_on) fc[25] <= 1'b1; end
                wr_r[0] <= 8'(q_d[99] ^ 1'b0); wr_r[1] <= 8'(q_d[99] ^ 1'b1);
                wr_on[0] <= 32'(q_d[99]) < 32'(q_d[88:81]); wr_on[1] <= 32'(!q_d[99]) < 32'(q_d[88:81]);
                sc_n[0] <= 2'd2; sc_n[1] <= 2'd2;
            end
            if (m_qv && !start) q_have <= q_have + 1'b1;
            if (P2 && go) q_have <= 5'd0;                                     // R5: the next pass loads its own q
            // ---- S81-ROWX export job (type 11): ROWX + gd = share-aligned start, words at XO + pvs + 1 + i
            if (RX) begin
                if (hdr_mine && h_type == 4'd11) begin
`ifdef OT_SVC_ALLQ
                    if (!job_open || !allq_r || x_arm || x_on || go_arm || run || ea_busy || job_active || h_len != 0 ||
                        q_d[21:16] == 6'd0 || q_d[21:16] > 6'd40 || (q_d[21:16] % 6'd5) != 6'd0) fc[25] <= 1'b1;
`else
                    fc[25] <= 1'b1;                                                  // export needs the ALLQ share
`endif
                    if (q_d[30] && q_d[34:31] != 0 && 12'(q_d[46:35]) <= 12'(q_d[21:16])) fc[25] <= 1'b1;   // RO XP <= NXW
                    if (q_d[30] && 32'(q_d[34:31]) * 32'(q_d[21:16]) * 2 + 2 * 32'(q_d[21:16]) < 32'(nsel))
                        fc[26] <= 1'b1;                              // RO: the NP passes do not cover nsel (static)
                    if (!q_d[30] && x_ovf) fc[24] <= 1'b1;           // held-list export after the list overflowed XN
                    x_arm <= 1'b1; x_gc <= gd_s; xo <= q_d[15:0]; nxw <= q_d[21:16]; xb <= q_d[28:22]; x_last <= q_d[29];
                    x_ro <= q_d[30]; x_np <= q_d[30] ? q_d[34:31] : 4'd0; x_xp <= q_d[46:35]; x_wb <= 0;
                    x_t <= q_d[15:0] + 16'(`SVC_ATT_PVS);
                end else if (x_arm) begin
                    if (x_gc == 0) begin x_arm <= 1'b0; x_on <= 1'b1; xc <= 16'd1; end
                    else x_gc <= x_gc - 1'b1;
                end else if (x_on) begin
                    xc <= xc + 1'b1;
                    if (!x_em && xc == x_t) begin
                        x_em <= 1'b1; xi <= 0; x5 <= 0;
                        if (!x_ro && x_last && 32'(x_n) > 32'(xb) + 2 * 32'(nxw)) fc[26] <= 1'b1;   // budget overflow
                    end
                    if (x_em) begin
                        xi <= xi + 1'b1; x5 <= (x5 == 3'd4) ? 3'd0 : x5 + 1'b1;
                        if (xi + 1'b1 == nxw) begin
                            x_em <= 1'b0;
                            if (x_np == 0) x_on <= 1'b0;
                            else begin x_np <= x_np - 1'b1; x_wb <= x_wb + 10'(nxw); x_t <= x_t + 16'(x_xp); end
                        end
                    end
                end
                if (x_em && ((x_v0 && !pres[x_s0]) || (x_v1 && !pres[x_s1]) || go || run || ea_busy)) fc[27] <= 1'b1;
                if (x_em && dr_on) fc[28] <= 1'b1;
                if (hdr_mine && h_type == 4'd13 && (x_arm || x_on)) fc[25] <= 1'b1;   // GO while the export runs
            end
            // ---- GO
            go <= 1'b0; go_o <= 1'b0;
            if (hdr_mine && h_type == 4'd13) begin
                if (!job_open || go_arm || run || ea_busy) fc[8] <= 1'b1;
`ifdef OT_SVC_LX_L12
                go_arm <= 1'b1; go_cnt <= gd_s; po <= q_d[15:0]; pvo <= q_d[31:16]; pio <= q_d[47:32];
                lx_po_n <= q_d[15:0] - 16'(LX_PE_N);
                if (q_d[15:0] < 16'(LX_PE_N + 1)) fc[31] <= 1'b1;             // compiler rule PO >= LX_PE_N + 1
`else
                go_arm <= 1'b1; go_cnt <= gd_s; po <= q_d[15:0]; pvo <= q_d[31:16]; pio <= q_d[47:32];
`endif
            end else if (go_arm) begin
                if (go_cnt == 0) begin go_arm <= 1'b0; go <= 1'b1; go_o <= 1'b1; end
                else go_cnt <= go_cnt - 1'b1;
            end
            // ---- the static program
            ej_v <= 1'b0; eq_v <= 1'b0; ekv_v <= 1'b0;
            if (go) begin
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
                run <= 1'b1; rc <= 10'd1; ej_v <= 1'b1; job_active <= 1'b1; pv_n <= 0; q_launch_count <= 0;
`else
                run <= 1'b1; rc <= 10'd1; ej_v <= 1'b1; job_active <= 1'b1; pv_n <= 0;
`endif
                if (dr_arm || dr_on) fc[22] <= 1'b1;                          // a start while P.V of the last job drains
                dr_arm <= pvown;
                if(pv_identity_bad) fc[23]<=1'b1;
                p_left <= (16'(tjob) + 16'(R) - 1) / 16'(R);
                if (q_have != 5'(H)) fc[9] <= 1'b1;                           // q not loaded at the compiled start
            end else if (run) begin
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
                if(NATIVE_RT2_LOAD_CAL) begin
                    eq_v <= native_q_launch;
                    if(native_q_launch) q_launch_count <= q_launch_count + 5'd1;
                    // The last registered Q word is consumed one edge after
                    // this launch. KV keeps its original one-beat-per-clock rc.
                    if(q_launch_count + 5'(native_q_launch) >= 5'(H) && rc >= nbeat) run <= 1'b0;
                end else begin
                    eq_v <= rc <= 10'(H);
                    if (rc >= 10'(H) && rc >= nbeat) run <= 1'b0;
                end
`else
                eq_v <= rc <= 10'(H);
`endif
                ekv_v <= rc <= nbeat;
`ifndef OT_SVC_EIX
                if (rc <= nbeat && |rel_bad) fc[10] <= 1'b1;                  // a row not landed at its release cycle
`endif
`ifdef OT_SVC_NATIVE_RT2_CALENDAR
`else
                if (rc >= 10'(H) && rc >= nbeat) run <= 1'b0;
`endif
                rc <= rc + 1'b1;
            end
`ifdef OT_SVC_EIX
            if (ea_c && |rel_bad) fc[10] <= 1'b1;                     // (row check at the memory read)
`endif
            if (ee_j && !ej_ready) fc[11] <= 1'b1;
            if (ee_q && !eq_ready) fc[12] <= 1'b1;
            if (ee_k && !kv_ready) fc[13] <= 1'b1;
            // ---- p feed (local: P.V is not cross-slice aligned)
            if (m_pv) begin pw <= pw + 1'b1; if (pcnt >= (PFW+1)'(PFIFO)) fc[14] <= 1'b1; end
            // ---- static p feed: the step is taken at its compiled cycle whatever the engine says; a refusal is a fault
`ifdef OT_SVC_LX_L12
            jc <= go ? 16'd1 : (jc == 16'hffff ? jc : jc + 1'b1);
            if (lx_ep_e) p_left <= p_left - 16'(lx_pstep_e);
            if (lx_fopen && !job_active) fc[30] <= 1'b1;                     // L2: job_active fell while the P feed was still open
`else
            jc <= go ? 16'd1 : (jc == 16'hffff ? jc : jc + 1'b1);
`endif
`ifndef OT_SVC_LX_L12
            if (ep_i) p_left <= p_left - 16'(pstep_i);
`endif
            if (ee_p && !ep_ready) fc[21] <= 1'b1;                        // the engine did not take the compiled step
            if (ep_v) begin
`ifdef OT_SVC_LX_L12
                pr <= pr + (PFW+1)'(pstep);
`else
                pr <= pr + (PFW+1)'(pstep); 
`endif
                if (pcnt < (PFW+1)'(pstep)) fc[20] <= 1'b1;                   // p words not landed at the step's cycle
                                                // the engine did not take the compiled step
            end
            // ---- scores: straight to the score exchange (valid-only, no credit)
            // ---- P.V words: owner slices emit 5 words a beat (valid-only, never stalled)
            pv_ov <= 1'b0;
            if (RX && x_em) pv_ov <= 1'b1;
            if (pv_v) begin
                pv_n <= pv_n + 1'b1;
                if (pv_n == 4'd7) begin job_active <= 1'b0; job_open <= more_p; done <= !pvown && !more_p; end   // owners: at drain end
            end
`ifdef OT_SVC_PVQ_WR
            // the owner is asked when the beat enters the stages; from there it is written and counted whatever the owner is
            if (pw_we) begin pvw <= pvw + 1'b1; if ((PA+1)'(pvw - pvr) >= (PA+1)'(PVQ)) fc[15] <= 1'b1; end
`ifdef OT_SVC_PVQ_HEAD
            // the head rows moved without the read pointer or the reverse (only if the owner changes inside a drain)
            if (g_pvq[0].ha[4] != (pvown && dr_on && p_i == 3'd4)) fc[19] <= 1'b1;
`endif
`endif
            if (pvown) begin
`ifndef OT_SVC_PVQ_WR
                if (pv_v) begin pvw <= pvw + 1'b1; if ((PA+1)'(pvw - pvr) >= (PA+1)'(PVQ)) fc[15] <= 1'b1; end
`endif
                // compiled drain window: 8 beats x 5 words from PVO + pvs, back to back
`ifdef OT_SVC_LX_L5
                if (lx_hit_q) begin dr_arm <= 1'b0; dr_on <= 1'b1; p_i <= 0; dbeat <= 0; end
`else
                if (dr_arm && !go && jc == pvo + 16'(`SVC_ATT_PVS)) begin dr_arm <= 1'b0; dr_on <= 1'b1; p_i <= 0; dbeat <= 0; end
`endif
                if (dr_on) begin
                    pv_ov <= 1'b1;
                    if (p_i == 3'd0 && pvw == pvr) fc[19] <= 1'b1;            // the beat is not produced at its slot
                    p_i <= (p_i == 3'd4) ? 3'd0 : p_i + 1'b1;
                    if (p_i == 3'd4) begin
                        pvr <= pvr + 1'b1; dbeat <= dbeat + 1'b1;
                        if (dbeat == 3'd7) begin dr_on <= 1'b0; done <= !more_p; end
                    end
                end
            end
            // ---- SMJ frames -> SM head
            sm_st <= 1'b0; sm_rv <= 1'b0;
            if (hdr_mine && h_type == 4'd9 && (!P2 || q_d[4:1] != 4'd4 || hb_h == tile[3])) begin
                sm_st <= q_d[0]; sm_kind <= q_d[4:1]; sm_jid <= q_d[12:5];
            end
            if (pay_mine && f_type == 4'd9 && (!P2 || f_hdr[4:1] != 4'd4 || hb_h == tile[3])) begin
                sm_rv <= !f_hdr[13] || f_hdr[14 + tile];
                sm_rp <= !f_hdr[13]; sm_rj <= 3'(f_idx); sm_rd <= q_d;
            end
            // ---- other frame checks
            if (hdr_mine && !(h_type == 4'd1 || h_type == 4'd2 || h_type == 4'd3 || h_type == 4'd5 || h_type == 4'd6 || h_type == 4'd7 || h_type == 4'd9 || h_type == 4'd12 || h_type == 4'd13 || h_type == 4'd14 || h_type == 4'd15) &&
                !(RX && h_type == 4'd11)) fc[16] <= 1'b1;
            if (hdr_mine && h_type == 4'd1 && h_len != 12'd128) fc[16] <= 1'b1;
`ifdef OT_SVC_DIEPOS
            if (hdr_mine && h_type == 4'd7 && !dp_v) fc[25] <= 1'b1;             // selected rows without a die position
`endif
            if (hdr_mine && h_type == 4'd3 && h_len != 12'd16) fc[16] <= 1'b1;
            if (hdr_mine && h_type == 4'd15 && h_len != 12'd1) fc[16] <= 1'b1;            // IK_ROW: exactly 1 payload word
            if (hdr_mine && (h_type == 4'd1 || h_type == 4'd5 || h_type == 4'd6 || h_type == 4'd7) && !job_open) fc[17] <= 1'b1;
            if (sc_v && !job_active) fc[18] <= 1'b1;
        end
    end
endmodule
// Exact source-owned identity used by the real ATT header above. Keeping launch
// context separate from CFG prevents later configuration from relabelling an old
// P.V drain. No numerical payload enters this block.
module dsdv_pv_source_identity #(parameter integer ENABLE=0)(
 input wire clk,rst_n,cfg_v,input wire[19:0]cfg_owner,input wire cfg_valid,
 input wire launch,launch_ok,input wire[9:0]user_id,input wire[7:0]tag_id,
 input wire[1:0]quarter,input wire[3:0]tile,input wire[20:0]position,
 output wire[439:0]provenance,output wire bad
);
 generate if(ENABLE==0)begin:g_disabled assign provenance=440'd0;assign bad=1'b0;end
 else begin:g_enabled
  reg[19:0]pending,owner;reg valid,live;reg[1:0]q;reg[3:0]t;reg[20:0]pos;
  always @(posedge clk or negedge rst_n)if(!rst_n)begin pending<=0;owner<=0;valid<=0;live<=0;q<=0;t<=0;pos<=0;end
  else begin
   if(cfg_v)begin pending<=cfg_owner;valid<=cfg_valid;end
   if(launch)begin owner<=pending;live<=launch_ok && valid && pending[17:0]=={user_id,tag_id};q<=quarter;t<=tile;pos<=position;end
  end
  assign provenance={392'd0,pos,live,t,q,owner};
  assign bad=launch && (!launch_ok || !valid || pending[17:0]!={user_id,tag_id});
 end endgenerate
endmodule

`ifdef OT_SVC_SEL_PENDING
// Cross the scanner-to-mask channel with a write command. The latest command
// overlays the committed table for all consumers, including the full-mask read.
// At the next edge it commits while the following command takes its place.
// The command payload is irrelevant whenever reset has cleared pending.
module dsdv_svc_sel_mask (
    input wire clk, rst_n, accept,
    input wire [9:0] rank,
    input wire owned,
    output reg [511:0] visible
);
    reg [511:0] committed;
    reg pending;
    reg [9:0] pending_rank;
    reg pending_owned;
    always @(posedge clk) begin
        pending_rank <= rank;
        pending_owned <= owned;
    end
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            committed <= 0;
            pending <= 0;
        end else begin
            if (pending) committed[pending_rank] <= pending_owned;
            pending <= accept;
        end
    end
    always @* begin
        visible = committed;
        if (pending) visible[pending_rank] = pending_owned;
    end
endmodule
`endif

`ifdef OT_SVC_LANDX_BANK
// dsdv_svc_land_mem (dsdv_svc_mem_ar.sv) with write enable, address and word per bank: index 3 b + w for bank b and writer w.
module dsdv_svc_land_mem_b #(
    parameter bit ROWX = 1,
    parameter bit MUT = 0
)(
    input  wire                clk,
    input  wire [11:0]         we,
    input  wire [119:0]        wa,
    input  wire [3071:0]       wd,
    input  wire [47:0]         ra,
    output wire [1023:0]       rd
);
    localparam integer ROWS_PER_BANK = 160;
    localparam integer WORDS = 4 * ROWS_PER_BANK;

    wire [255:0] bank_rd [0:3][0:3];
    for (genvar b = 0; b < 4; b = b + 1) begin : g_bank
        reg [1:0] writer [0:ROWS_PER_BANK-1];
        wire [2:0] bank_we;
        for (genvar w = 0; w < 3; w = w + 1) begin : g_wsel
            assign bank_we[w] = we[3*b + w] && 32'(wa[10*(3*b + w) +: 10]) < WORDS && wa[10*(3*b + w) +: 2] == 2'(b);
        end
        always @(posedge clk) begin
            // Match nonblocking write order in the flop reference: ROWS,
            // then PC1, then PC0 in descending priority on the same row.
            for (integer i = 0; i < 3; i = i + 1) begin
                integer w;
                w = MUT ? (2 - i) : i;
                if (bank_we[w])
                    writer[wa[10*(3*b + w) + 2 +: 8]] <= 2'(w);
            end
        end
        for (genvar r = 0; r < 4; r = r + 1) begin : g_read
            if ((ROWX && r < 2) || r == b) begin : g_replica
                wire bank_re = 32'(ra[12*r +: 12]) < WORDS && ra[12*r +: 2] == 2'(b);
                wire [7:0] ra_row = ra[12*r + 2 +: 8];
                reg [1:0] rd_writer;
                reg rd_valid;
                wire [255:0] src_rd [0:2];
                always @(posedge clk) begin
                    rd_valid <= bank_re;
                    if (bank_re)
                        rd_writer <= writer[ra_row];
                end
                for (genvar w = 0; w < 3; w = w + 1) begin : g_writer
                    ot_sram_1r1w_160x256_m1_r0c0 u_mem (
                        .clk(clk), .r_ce_in(bank_re), .r_addr_in(ra_row), .rd_out(src_rd[w]),
                        .w_ce_in(bank_we[w]), .w_addr_in(wa[10*(3*b + w) + 2 +: 8]), .wd_in(wd[256*(3*b + w) +: 256]),
                        .w_mask_in({256{1'b1}}));
                end
                assign bank_rd[r][b] = rd_valid ? src_rd[rd_writer] : 256'd0;
            end else begin : g_absent
                assign bank_rd[r][b] = 256'd0;
            end
        end
    end
    // Each selected bank drives one captured word. The remaining banks
    // supply zero; no extra capture or hold edge is introduced.
    for (genvar r = 0; r < 4; r = r + 1) begin : g_res
        assign rd[256*r +: 256] = bank_rd[r][0] | bank_rd[r][1] | bank_rd[r][2] | bank_rd[r][3];
    end
endmodule
`endif
