// Structural intermediate: one-hot calendar readers; reset/control publication still requires closure.
// Unclosed source successor. L_CONTEXTS=0 preserves the fault1 calendar behavior.
// L_CONTEXTS=1 selects the existing segment-1 base for STAGE 2..36; STAGE 1 selects segment 0.
// Compiler images must fit the combined 32-entry L table and configure its segment-1 base.
// No execution edge is added. MARK-L lacks a layer identity and is refused in this mode.
// DIE-QC-59Q 2026-11-01 (COORD 05:0x ruling, MU single-seq form on BOTH dies): u_cseq is the image-driven
// ot_qwen_d2d_cal_seq on the QC+KV pair image the KV die boots (d2d_cal_image_qc_pair.svh, C half; ADM 1, AUTO 1),
// as tools/qwen_layerbench/kv_dieslice/kvs_compute_end.sv proves against the KV die.  The 10-21 OVL list ROMs
// (qfd_d2d_cal_seq_ovl_rope, ovl_release_rope) are retired from the QC die.  The OVL master keeps its ports:
// cal_start_rx / cal_seg_rx carry the single start (both directions start together, as the non-OVL end and as the
// OVL sequencer's own admission start), cal_user_tx / cal_user_rx are declared constant 0 (user 0).
// LANDING: the as-built die relays u_sys_face -> u_d2d_rom land this tuple on different edges (glue ot_dp_dly
// cfg_addr / cfg_rx_we D4, cfg_data / cfg_tx_we / cal_start D5, cal_seg / cal_start_rx D6, cal_seg_rx / users D7);
// CTL_PAD pads each output so the whole tuple lands on one edge (D7) at the master pins.  CS_EP_SKEW moves the
// sequencer anchor earlier by the face path the pair image does not see: wrapper fwd_epoch capture 1 + wrapper output
// register 1 + landing 7 = 9 edges after the master's own fwd_epoch pin (EP_SKEW -9; ADM / FIRST_OFS unchanged).
// OVL_ROM_DIR stays declared for the wrapper ABI and is unused.
`timescale 1ns/1ps
// =====================================================================================================================
// qfd_sys_face -- Qwen3-8B TP8 split COMPUTE-die system face (Q-NETLIST, 2026-10-16).  Die master under its die name.
//
// Why: the strict die port-bind of the compute die (r2b2, 10-15) left 69 functional inputs with no producer on the die:
// the static D2D end's configuration / calendar start / STATUS+RESULT / program-record ports, the native59 service's HOST
// context and compiled slots, the embedding provider's row words, the sequencer's dh face and the TT's pw / kok / kwd /
// fab.  Every one of them is produced here by real hardware from real sources; nothing is tied and no reference data is
// injected.  Static cycle schedule (owner 10-14 18:59): every production event comes from a compiler image played by a
// fixed calendar; observations only fault, they never choose or stretch a cycle.  Run anchor: the forwarded epoch strobe
// (KV-die bump); the first token starts a compiled number of edges after it, later tokens back-to-back at the compiled
// token period, so both dies' sequencers stay aligned without any per-token handshake (Q-NETLIST/Q-LINK 10-16).
//
// Blocks (all synchronous to ck, one root):
//   * CONFIG ROM: one ot_rom_4096x72_m8 mask ROM (38.0 x 62.9 um), the compiler image tools/qwen_split/sys_face_image.py:
//       rows 0..1031       the installed program image, one 64-b word per row: PW0..1023 then DW0..7 ([71:64] = 0)
//       rows 2048..4095    boot records {target4 [71:68], addr8 [67:60], 28'd0, data32 [31:0]}; target
//                          3 token calendar T, 4 layer calendar L, 5 embedding calendar E, 6 first-token offset (edges
//                          after the epoch strobe), 15 END; addr8 = {seg1-base flag, entry7}.  The D2D calendars are the
//                          constants of qfd_d2d_cal_seq (Q-LINK), instantiated here as their only producer.  Any other target or a nonzero reserved
//                          field faults.
//   * BOOT (initialisation mode, explicit): after reset the boot records are replayed one per edge into the three face
//     calendars and the first-token offset, until END -> boot_done.
//   * PROGRAM REPLAY (initialisation mode): a HOST kind-13 BEGIN then AUTH accepted by the record port replays rows
//     0..1031 one per edge: PW i -> TT pw and the sequencer dh pw field (the TT and SU program copies, observed by their
//     own consumed-write ledgers in the record port), DW j -> dh dw field.  The HOST AUTH digest must match what the two
//     ledgers actually observed; the kind-14 witness reports it (qfd_program_record_port, existing RTL, unchanged).
//   * CALENDARS: three ot_qwen_d2d_cal engines (the Q-LINK calendar RTL, unchanged): T (NE 64, per token), L (NE 32,
//     per decode layer, started by T), E (NE 16, embedding row, started by T).  Event {port3 = class, kind4|beat5 = arg9}:
//       class 0 STAGE   T only: h_start pulse, stage = arg[5:0]; arg[6] L-calendar start (a decode layer; layers 2..36
//                       must coincide with qfd_d2d_cal_seq's cal_start seg 0, layer 1 = L0 rides the token run);
//                       arg[7] token run (E start; must coincide with cal_start seg 1); arg[8] RESULT capture (result_v from the
//                       sequencer's dc at this edge; s_done must be high)
//       class 5 MARK    T only: arg[6] / arg[7] as STAGE, without an h_start (e.g. the token-run start: the embedding
//                       stage's h_start follows once the row has landed)
//       class 1 LEVEL   kok = arg[0], kwd = arg[1] (compiled KV-ok / KV-write-drained levels), arg[2] token END (T)
//       class 2 QSLOT   native q_slot, q_slot_beat = arg[4:0] (bursts)
//       class 3 KVSLOT  native kv_word_slot, kv_word_index = arg[1:0]
//       class 4 VIS     native visibility_slot (arg[0] = 0) / complete_slot (arg[0] = 1)
//       class 6 EMBW    embedding expected word slot, word = arg[5:0]; arg[6] = the scale slot
//       class 7 FILL    embedding fill_begin
//     Two calendars driving one class on one edge, a class outside its calendar, or a nonzero unused arg bit fault.
//   * TOKEN LOOP: T (and the D2D sequencer, same go) starts first_ofs edges after the epoch strobe, then on its own END
//     event (back-to-back compiled token period); a go without boot / cal_ready / installed program faults, it never
//     waits.  The HOST context (kind 12) arrives in every token run before stage 0.  The token register takes the HOST
//     context's token / position on a context receive and the sequencer's argmax result (dc ntok, pos + 1) at the RESULT
//     capture; dh tp_token / tp_pos and the embedding fill / expected token come from it.
//   * EMBEDDING ROW RX (D2D port 2, kinds 6/7 code words, kind 8 row header): record layout (defined here, the KV-die
//     embedding provider owes the same): code word = {token18 [547:530], word6 [529:524], 12'd0, code512}; header =
//     {token18, 6'd0, 12'd0, 464'd0, epoch16 [47:32], 16'd0, scale16 [15:0]}.  The header arrives first; its actual token
//     / epoch identify the row; every code word's actual token must equal it.  One register edge.
//   * STATUS / RESULT (D2D kind 15): real sources only -- the sequencer dc {rom_fault, kv_write_flush, coll_busy,
//     core_fault, s_fault, s_done, ntok, nval}, the collective's cmd_free, the constant-ROM groups' fault codes, the
//     calendar state.  fab = registered OR of the die's open fault outputs (collective, D2D, native59, this face).
// DV RE-PORT (Q-CTLM 2026-10-17, gap G8): the DV die has no qfd_seq_su_static, no qfd_crom_g groups and no result
// trains.  seq_dh now feeds qfd_tt_ctlm_dv `dh` (token start / stage / token / position + its calendar program copy);
// seq_dc / seq_program_obs / seq_descriptor_obs / seq_cfg_image_ready come from qfd_tt_ctlm_dv (dc, cal_program_obs,
// cal_descriptor_obs, cal_image_ready; tt_ctlm sees the W5 ss5 / ag5 status).  crom_fault_code is DROPPED (rule c: the 8
// constant-ROM groups are gone; the CROM lives in each slice's qfd_dv_vm, its fault reaches seq_dc[55] through ag5 vm);
// res_issue_fault is DROPPED (rule c: qfd_res_train_issue_b2 is gone).  Port names seq_* are kept; function otherwise
// unchanged.
// Added cycles: boot / program replay are initialisation; a calendar event of compiled cycle c reaches its consumer pin
// c edges after the edge that samples the calendar start (dt edges + the face output register; sys_face_image.py
// CAL_OUT_EDGES = 1).  EMB words: +1 edge (decode register) on the D2D emb_rx_v edge.
// REGIONAL RESET (Q-SYSFACE 2026-10-16, die standard item "regional reset"; structural fix of the rq1 native pin audit
// FAIL rst_n capture 461.9 ps > 190, the port's async clear fanned straight out to 2,118 flops): the rst_n port drives
// only the ot_rst_relay structure, in line (2 synchroniser flops + one kept relay flop per region, assert asynchronous,
// release synchronous); every region resets from its own relay flop, placed with its loads.  Regions: 0 boot / ROM
// replay, 1 program record port, 2 T calendar, 3 L + E calendars, 4 D2D sequencer + token loop, 5 event outputs /
// embedding RX / STATUS.  Release is 3 edges after the port, the same edge in every region (initialisation only; the
// boot replay and every production event are anchored to boot_done / the epoch strobe, never to the reset edge).
// rs1 (Q-SYSFACE 2026-10-17, rr1 gate textbook lint: rst_rec drove 1,153 flops, rst_out 303, rst_boot 278 > 256): 14
// regions, every relay flop <= 256 loads.  Boot splits into control (FSM / issue / fault) and the PW / DW payload
// registers; the record port resets per sub-block (qfd_sys_face_record_port: auth + obs delay, 2 receipts, join,
// context RX, witness TX); outputs split into calendar events, embedding RX and STATUS / RESULT.  Same release edge in
// every region, logic unchanged: bit-identical.
// ROM output register (2026-10-16): boot replay and program replay decode one edge later (+1 edge each, initialisation
// only; the admission replay stays inside the compiled ADM_REPLAY window); no token-path edge.
// MUT (bench only): 1 = T events one edge late, 2 = embedding word index off by one, 3 = PW replay skips row 7.
// MU_HEAD (MU-DQ-BOOTCTX 2026-10-19; opt-in, 0 = unchanged on every edge): on the Qwen multi-user die the ctlm's
// layer context also carries the fillers' native contexts (user on tt_native_pos[17:16], qfd_tt_ctlm_dv FCTX); the HOST
// context receiver checks user-0 contexts only (qfd_host_native_context_rx MU_HEAD).  Re-close: MU-DQ-SYSFACE.
// =====================================================================================================================
module qfd_sys_face_lctx3_core #(
    parameter integer L_CONTEXTS = 0,       // opt-in segmented L0/L1 playback; selected only with a qualified compiler image
    parameter integer MUT = 0,
    parameter OVL_ROM_DIR = "rtl/qwen_sys/d2d_static_20261015/ovl_release_rope",
    parameter integer MU = 0,                  // MU-DQ-SYSFACE 10-19: 1 = Qwen ROM 4-user release (filler head contexts, see below)
    parameter integer GO_OFS = 3,              // qfd_d2d_cal_seq go-path edges = the T image's token-run cycle (sys_face_image.GO_OFS)
    parameter [20*36-1:0] START_ADJ = '0,
    parameter ROM_VIAMAP = "",
    parameter ROM_INSTANCE = "sys_face_cfg",
    parameter integer ROPE = 0,                // tagged eight-word RoPE row follows the embedding
    parameter integer MU_HEAD = 0,             // 1: filler head contexts (tt_native_pos[17:16] != 0) not checked here
    parameter integer DQ_COPIES = 0,           // QC-PIPE-RTL 12-22: 1 = same-D keep copies of dq_idx for the program-row writers (0 cycles); 0 = unchanged netlist
    // DIE-QC-59Q: u_cseq landing pad (edges), byte k: 0 cfg_tx_we 1 cfg_rx_we 2 cfg_addr 3 cfg_data 4 cal_start
    // 5 cal_seg 6 cal_start_rx 7 cal_seg_rx (QC die as built: the tuple lands on D7; see qfd_sysface_cseq_single)
    parameter [8*8-1:0] CTL_PAD = {8'd0, 8'd1, 8'd1, 8'd2, 8'd2, 8'd3, 8'd3, 8'd2},
    parameter integer CS_EP_SKEW = -9          // sequencer anchor vs the master's fwd_epoch pin (see header)
) (
    input  wire          ck,
    input  wire          rst_n,
    input wire [44:0] input_source_copies,
    // ---------------- static D2D end (qfd_d2d_static) ----------------
    output wire          cfg_tx_we,
    output wire          cfg_rx_we,
    output wire [5:0]    cfg_addr,
    output wire [31:0]   cfg_data,
    output wire          cal_start,
    output wire          cal_seg,
    output wire          cal_start_rx,
    output wire          cal_seg_rx,
    output wire [1:0]    cal_user_tx,
    output wire [1:0]    cal_user_rx,
    input  wire          fwd_epoch,            // forwarded epoch strobe (package bump from the KV die): the run anchor
    input  wire [547:0]  rx_payload,
    input  wire          prog_rx_v,
    input  wire          prog_witness_slot,
    input  wire          prog_auth_slot,
    input  wire          prog_context_slot,
    output wire          prog_tx_observed_v,
    output wire [547:0]  prog_tx_record,
    input wire prog_head_context_slot,input wire[1:0]prog_head_context_user,
    input wire head_descriptor_v,input wire[58:0]head_descriptor_tag,input wire[1:0]head_descriptor_generation,
    input  wire          emb_rx_v,
    input  wire          emb_rx_slot,
    input  wire          d2d_fault,
    input  wire          d2d_epoch_abort,
    output reg  [15:0]   status_epoch16,
    output reg           vm_drained,
    output reg           collective_drained,
    output reg           collective_busy,
    output reg           crom_fault,
    output reg           execution_active,
    output reg           admit_ready,
    output reg           result_v,
    output reg           result_done,
    output reg           result_fault,
    output reg  [3:0]    result_cause,
    output reg  [58:0]   result_tag,
    output reg  [1:0]    result_gen,
    output reg  [17:0]   result_token,
    output reg  [31:0]   result_value,
    output reg  [31:0]   result_cycles,
    // ---------------- DV control element (qfd_tt_ctlm_dv; was the ROM sequencer qfd_seq_su_static) ----------------
    input  wire [55:0]   seq_dc,
    input  wire [75:0]   seq_program_obs,
    input  wire [68:0]   seq_descriptor_obs,
    input  wire          seq_cfg_image_ready,
    output reg  [186:0]  seq_dh,
    // ---------------- ME controller (qfd_tt_ctlm_static_s) ----------------
    input  wire [75:0]   tt_program_obs,
    input  wire          tt_control_stores_ready,
    input  wire          tt_layer_context_v,
    input  wire [5:0]    tt_command_stage,
    input  wire [17:0]   tt_native_tok,
    input  wire [17:0]   tt_native_pos,
    output reg  [74:0]   tt_pw,
    output reg           tt_kok,
    output reg           tt_kwd,
    output reg           tt_fab,
    // ---------------- native59 service ----------------
    output wire          host_epoch_valid,
    output wire          host_fused_capability,
    output wire [15:0]   host_epoch,
    output wire [58:0]   host_tag,
    output wire [1:0]    host_generation,
    output reg           q_slot,
    output reg  [4:0]    q_slot_beat,
    output reg           kv_word_slot,
    output reg  [1:0]    kv_word_index,
    output reg           visibility_slot,
    output reg           complete_slot,
    input  wire          native_fault,
    // ---------------- embedding provider (qfd_embedding_word_provider) ----------------
    output reg           emb_word_v,
    output reg  [511:0]  emb_word_data,
    output reg  [17:0]   emb_word_token,
    output reg  [5:0]    emb_word_index,
    output reg           emb_word_scale,
    output reg  [15:0]   emb_word_epoch,
    output reg           emb_expected_slot,
    output reg  [17:0]   emb_expected_token,
    output reg  [5:0]    emb_expected_word,
    output reg           emb_expected_scale,
    output reg  [15:0]   emb_expected_epoch,
    output reg           emb_fill_begin,
    output reg  [17:0]   emb_fill_token,
    output reg  [15:0]   emb_fill_epoch,
    output reg  [15:0]   emb_core_epoch,
    input  wire          obs_fault,          // actual registered die fault root; no event/epoch clear
    input  wire          emb_prov_fault,       // Q-STUB 10-17: qfd_embedding_word_provider.fault (preload | store), was open
    // ---------------- fault / status sources ----------------
    input  wire          io_cmd_free,
    input  wire          io_fault,
    input  wire          io_shared_fault,
    output wire          fault,
    output wire [82:0]   f16_auth
);
    // ================================================================ regional reset relay (ot_rst_relay, in line)
    wire [159:0] rst_forest;
    qfd_sysface_reset_same3 #(.LEAVES(160)) u_reset_local(.ck(ck),.rst_n(rst_n),.leaf_n(rst_forest));
    wire [14:0] rr_q=rst_forest[14:0];
    wire rst_boot = rr_q[0], rst_calt = rr_q[2], rst_calle = rr_q[3], rst_loop = rr_q[4], rst_out = rr_q[5];
    wire rst_bpay = rr_q[6], rst_emb = rr_q[7], rst_st = rr_q[8];
    wire rst_obs = rr_q[14]; // same reset age as rst_emb; own local control reset load
    wire [5:0] rst_rec = {rr_q[13:9], rr_q[1]};

    // ================================================================ config ROM
    localparam [11:0] BOOT_BASE = 12'd2048;
    localparam integer PW_ROWS = 1024, IMG_ROWS = 1032;
    reg  [11:0] rom_a;
    reg         rom_ce;
    wire [71:0] rom_q;
    // The hard macro's netlist cell carries no parameters (the image is its via map, layout content-independent;
    // OpenROAD's netlist reader rejects instance parameters): synthesis binds the blackbox view, simulation the model.
`ifdef SYNTHESIS
    ot_rom_4096x72_m8 u_rom (.clk(ck), .ce_in(rom_ce), .addr_in(rom_a), .rd_out(rom_q));
`else
    ot_rom_4096x72_m8 #(.VIAMAP(ROM_VIAMAP), .INSTANCE(ROM_INSTANCE)) u_rom (.clk(ck), .ce_in(rom_ce), .addr_in(rom_a), .rd_out(rom_q));
`endif

    // ================================================================ boot / program replay
    // Read pipeline: issue registers (rom_ce / rom_a + iss_*) at edge k, the macro samples at k+1, rom_q is CAPTURED
    // unchanged into rom_qr at k+2 (rd_*), and decoded from rom_qr at k+3 (dq_*).  One row per edge.
    // ROM OUTPUT REGISTER (Q-SYSFACE 2026-10-16, structural fix of qfd_sys_face-ec1-0b09167d6 NEEDS_RTL TT -57.85 ps):
    // the macro's clk->q (~520 ps of the 833 ps cycle) used to feed the boot decode / fault trees (|rom_q[59:32], the
    // target / address compares, boot_fault / prog_fault enables, the next-row issue) in the same cycle.  rom_q now
    // reaches only the D pins of 72 plain capture flops; every decode starts from a register.  Cost: +1 edge on the
    // power-on boot replay and +1 edge on the admission program replay (initialisation only; inside the compiled
    // ADM_REPLAY 1,056-edge window of tools/qwen_split/d2d_link_calendar.py); 0 edges on the token path.
    localparam [2:0] S_RST = 3'd0, S_BOOT = 3'd1, S_IDLE = 3'd2, S_PROG = 3'd3, S_ARM = 3'd4;
    reg  [2:0]  st;
    reg         boot_done;
    reg         iss_boot, iss_prog, rd_boot, rd_prog, dq_boot, dq_prog;
    reg  [10:0] iss_idx, rd_idx, dq_idx, pidx;
    // DQ_COPIES: dq_idx fans out to the 143 program-row writer flops (tt_pw_a / dh_prog_a) spread over 360 um (SIGN-QC-REST glue: 25
    // repeaters, -499 ps).  The copies take exactly the D and reset of dq_idx (a pure register replica, never merged: keep), one per
    // reader group: compare, TT program-word writer, DH program writer.  Cycle-exact with dq_idx.
    wire [10:0] dq_cmp, dq_ttw, dq_dhw;
    if (DQ_COPIES != 0) begin : g_dqc
        (* keep="true", dont_touch="true" *) reg [10:0] c_cmp;
        (* keep="true", dont_touch="true" *) reg [10:0] c_ttw;
        (* keep="true", dont_touch="true" *) reg [10:0] c_dhw;
        always @(posedge ck or negedge rst_boot)
            if (!rst_boot) begin c_cmp <= 11'd0; c_ttw <= 11'd0; c_dhw <= 11'd0; end
            else begin c_cmp <= rd_idx; c_ttw <= rd_idx; c_dhw <= rd_idx; end
        assign dq_cmp = c_cmp; assign dq_ttw = c_ttw; assign dq_dhw = c_dhw;
    end else begin : g_dq0
        assign dq_cmp = dq_idx; assign dq_ttw = dq_idx; assign dq_dhw = dq_idx;
    end
    reg         boot_iss_last;                 // boot row 0x7ff (ROM row 4095) has been issued: nothing left to stream
    reg  [71:0] rom_qr;                        // ROM output register (no reset / enable: the macro output is its only D)
    always @(posedge ck) rom_qr <= rom_q;
    reg         boot_fault, prog_fault;
    wire        begin_v, rp_auth_v;
    wire [3:0]  b_tgt  = rom_qr[71:68];
    wire [7:0]  b_addr = rom_qr[67:60];
    wire        b_res  = |rom_qr[59:32];
    reg         t_we, l_we, e_we;
    reg  [7:0]  c_addr;
    reg  [31:0] c_data;
    // Captures exactly the original c_data D/enable edge, with independent reset publications.
    wire cal_copy_we=(st==S_BOOT) && boot_row && b_tgt!=4'd15;
    wire [31:0] cd_t0;
    qfd_sysface_cfg_copy #(.W(32),.ID(38)) u_cd_t0(.ck(ck),.rst_n(rst_forest[38]),.we(cal_copy_we),.d(rom_qr[31:0]),.q(cd_t0));
    wire [31:0] cd_t1;
    qfd_sysface_cfg_copy #(.W(32),.ID(39)) u_cd_t1(.ck(ck),.rst_n(rst_forest[39]),.we(cal_copy_we),.d(rom_qr[31:0]),.q(cd_t1));
    wire [5:0] cs_t0;
    qfd_sysface_cfg_copy #(.W(6),.ID(40)) u_cs_t0(.ck(ck),.rst_n(rst_forest[40]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t0));
    wire [5:0] cs_t1;
    qfd_sysface_cfg_copy #(.W(6),.ID(41)) u_cs_t1(.ck(ck),.rst_n(rst_forest[41]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t1));
    wire [5:0] cs_t2;
    qfd_sysface_cfg_copy #(.W(6),.ID(42)) u_cs_t2(.ck(ck),.rst_n(rst_forest[42]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t2));
    wire [5:0] cs_t3;
    qfd_sysface_cfg_copy #(.W(6),.ID(43)) u_cs_t3(.ck(ck),.rst_n(rst_forest[43]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t3));
    wire [5:0] cs_t4;
    qfd_sysface_cfg_copy #(.W(6),.ID(44)) u_cs_t4(.ck(ck),.rst_n(rst_forest[44]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t4));
    wire [5:0] cs_t5;
    qfd_sysface_cfg_copy #(.W(6),.ID(45)) u_cs_t5(.ck(ck),.rst_n(rst_forest[45]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t5));
    wire [5:0] cs_t6;
    qfd_sysface_cfg_copy #(.W(6),.ID(46)) u_cs_t6(.ck(ck),.rst_n(rst_forest[46]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t6));
    wire [5:0] cs_t7;
    qfd_sysface_cfg_copy #(.W(6),.ID(47)) u_cs_t7(.ck(ck),.rst_n(rst_forest[47]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t7));
    wire [5:0] cs_t8;
    qfd_sysface_cfg_copy #(.W(6),.ID(48)) u_cs_t8(.ck(ck),.rst_n(rst_forest[48]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t8));
    wire [5:0] cs_t9;
    qfd_sysface_cfg_copy #(.W(6),.ID(49)) u_cs_t9(.ck(ck),.rst_n(rst_forest[49]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t9));
    wire [5:0] cs_t10;
    qfd_sysface_cfg_copy #(.W(6),.ID(50)) u_cs_t10(.ck(ck),.rst_n(rst_forest[50]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t10));
    wire [5:0] cs_t11;
    qfd_sysface_cfg_copy #(.W(6),.ID(51)) u_cs_t11(.ck(ck),.rst_n(rst_forest[51]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t11));
    wire [5:0] cs_t12;
    qfd_sysface_cfg_copy #(.W(6),.ID(52)) u_cs_t12(.ck(ck),.rst_n(rst_forest[52]),.we(cal_copy_we),.d(rom_qr[5:0]),.q(cs_t12));
    wire [31:0] cd_l0;
    qfd_sysface_cfg_copy #(.W(32),.ID(53)) u_cd_l0(.ck(ck),.rst_n(rst_forest[53]),.we(cal_copy_we),.d(rom_qr[31:0]),.q(cd_l0));
    wire [4:0] cs_l0;
    qfd_sysface_cfg_copy #(.W(5),.ID(54)) u_cs_l0(.ck(ck),.rst_n(rst_forest[54]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l0));
    wire [4:0] cs_l1;
    qfd_sysface_cfg_copy #(.W(5),.ID(55)) u_cs_l1(.ck(ck),.rst_n(rst_forest[55]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l1));
    wire [4:0] cs_l2;
    qfd_sysface_cfg_copy #(.W(5),.ID(56)) u_cs_l2(.ck(ck),.rst_n(rst_forest[56]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l2));
    wire [4:0] cs_l3;
    qfd_sysface_cfg_copy #(.W(5),.ID(57)) u_cs_l3(.ck(ck),.rst_n(rst_forest[57]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l3));
    wire [4:0] cs_l4;
    qfd_sysface_cfg_copy #(.W(5),.ID(58)) u_cs_l4(.ck(ck),.rst_n(rst_forest[58]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l4));
    wire [4:0] cs_l5;
    qfd_sysface_cfg_copy #(.W(5),.ID(59)) u_cs_l5(.ck(ck),.rst_n(rst_forest[59]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l5));
    wire [4:0] cs_l6;
    qfd_sysface_cfg_copy #(.W(5),.ID(60)) u_cs_l6(.ck(ck),.rst_n(rst_forest[60]),.we(cal_copy_we),.d(rom_qr[4:0]),.q(cs_l6));
    wire [31:0] cd_e0;
    qfd_sysface_cfg_copy #(.W(32),.ID(61)) u_cd_e0(.ck(ck),.rst_n(rst_forest[61]),.we(cal_copy_we),.d(rom_qr[31:0]),.q(cd_e0));
    wire [3:0] cs_e0;
    qfd_sysface_cfg_copy #(.W(4),.ID(62)) u_cs_e0(.ck(ck),.rst_n(rst_forest[62]),.we(cal_copy_we),.d(rom_qr[3:0]),.q(cs_e0));
    wire [3:0] cs_e1;
    qfd_sysface_cfg_copy #(.W(4),.ID(63)) u_cs_e1(.ck(ck),.rst_n(rst_forest[63]),.we(cal_copy_we),.d(rom_qr[3:0]),.q(cs_e1));
    wire [3:0] cs_e2;
    qfd_sysface_cfg_copy #(.W(4),.ID(64)) u_cs_e2(.ck(ck),.rst_n(rst_forest[64]),.we(cal_copy_we),.d(rom_qr[3:0]),.q(cs_e2));
    wire [3:0] cs_e3;
    qfd_sysface_cfg_copy #(.W(4),.ID(65)) u_cs_e3(.ck(ck),.rst_n(rst_forest[65]),.we(cal_copy_we),.d(rom_qr[3:0]),.q(cs_e3));

    reg  [31:0] first_ofs;                     // compiled edges from the epoch strobe to the first token start
    reg  [142:0] dh_prog;                      // {dw_v, dw_addr3, dw_data64, pw_v, pw_addr10, pw_data64}
    reg  [43:0]  dh_run;                       // {kv_write_drained, h_start, stage6, tp_token18, tp_pos18}
    always @* seq_dh = {dh_prog, dh_run};
    // FABLE-FIX-S81-GLUE 11-19 RELAY FORM (r713; opt-in define OT_QC_SF_PROG_RELAY, undefined = the core is unchanged):
    // +1 cycle on the program rows.  The row decode registers tt_pw_a / dh_prog_a stay at the ROM side and tt_pw / dh_prog
    // are a plain relay toward the pin registers (QC glue: ROM at y 450, pins at y 1463, one 1.1 mm hop at TT -130 ps).
    // Only the three valid bits are reset (rst_bpay keeps its 218-flop region).  seq_dh[43:0] (dh_run) is not relayed, so
    // the die lanes glue__tt_pw_pw / glue__seq_dh_dh keep their cycles.  Proof for both settings:
    // tools/qwen_split/sysface32/prove_relay.sh (off: equals the old core; on: the old core + a one-cycle relay on
    // tt_pw and seq_dh[186:44] only).
`ifdef OT_QC_SF_PROG_RELAY
    reg  [74:0]  tt_pw_a;
    reg  [142:0] dh_prog_a;
    always @(posedge ck or negedge rst_bpay)
        if (!rst_bpay) begin tt_pw[74] <= 1'b0; dh_prog[142] <= 1'b0; dh_prog[74] <= 1'b0; end
        else begin tt_pw[74] <= tt_pw_a[74]; dh_prog[142] <= dh_prog_a[142]; dh_prog[74] <= dh_prog_a[74]; end
    always @(posedge ck) begin tt_pw[73:0] <= tt_pw_a[73:0]; dh_prog[141:75] <= dh_prog_a[141:75]; dh_prog[73:0] <= dh_prog_a[73:0]; end
`define QFD_SF_TTPW tt_pw_a
`define QFD_SF_DHP dh_prog_a
`else
`define QFD_SF_TTPW tt_pw
`define QFD_SF_DHP dh_prog
`endif
    wire        any_running;
    wire        boot_row = dq_boot && st == S_BOOT;
    always @(posedge ck or negedge rst_boot) begin
        if (!rst_boot) begin
            st <= S_RST; rom_ce <= 1'b0; rom_a <= 12'd0; iss_boot <= 1'b0; iss_prog <= 1'b0; rd_boot <= 1'b0; rd_prog <= 1'b0;
            dq_boot <= 1'b0; dq_prog <= 1'b0; dq_idx <= 11'd0; boot_iss_last <= 1'b0;
            iss_idx <= 11'd0; rd_idx <= 11'd0; pidx <= 11'd0; boot_done <= 1'b0; boot_fault <= 1'b0; prog_fault <= 1'b0;
            first_ofs <= 32'd0;
            t_we <= 1'b0; l_we <= 1'b0; e_we <= 1'b0; c_addr <= 8'd0; c_data <= 32'd0;
        end else begin
            rd_boot <= iss_boot; rd_prog <= iss_prog; rd_idx <= iss_idx;
            dq_boot <= rd_boot; dq_prog <= rd_prog; dq_idx <= rd_idx;
            iss_boot <= 1'b0; iss_prog <= 1'b0; rom_ce <= 1'b0;
            t_we <= 1'b0; l_we <= 1'b0; e_we <= 1'b0;
            case (st)
                S_RST:  begin st <= S_BOOT; pidx <= 11'd0; boot_iss_last <= 1'b0; end
                S_BOOT: begin
                    // stream the boot rows from BOOT_BASE until the END row is decoded (the rows already in flight
                    // behind END are dropped: they decode in S_IDLE)
                    if ((!boot_row || b_tgt != 4'd15) && !boot_iss_last) begin
                        rom_ce <= 1'b1; rom_a <= BOOT_BASE + {1'b0, pidx}; iss_boot <= 1'b1; iss_idx <= pidx; pidx <= pidx + 11'd1;
                        if (pidx == 11'h7ff) boot_iss_last <= 1'b1;
                    end
                    if (boot_row) begin
                        if (b_tgt != 4'd15 && dq_idx == 11'h7ff) boot_fault <= 1'b1;   // the table runs off the ROM without END
                        if (b_tgt == 4'd15) begin
                            st <= S_IDLE; boot_done <= 1'b1; pidx <= 11'd0;
                            if (b_res || b_addr != 8'd0 || rom_qr[31:0] != 32'd0) boot_fault <= 1'b1;
                        end else begin
                            if (b_res) boot_fault <= 1'b1;
                            c_addr <= b_addr; c_data <= rom_qr[31:0];
                            case (b_tgt)
                                // D2D calendars: written by qfd_d2d_cal_seq (single producer), not by this ROM
                                4'd6: begin first_ofs <= rom_qr[31:0]; if (b_addr != 8'd0 || rom_qr[31:0] == 32'd0) boot_fault <= 1'b1; end
                                4'd3: begin t_we <= 1'b1; if (b_addr[6]) boot_fault <= 1'b1; end
                                4'd4: begin l_we <= 1'b1; if (b_addr[6:5] != 2'd0) boot_fault <= 1'b1; end
                                4'd5: begin e_we <= 1'b1; if (b_addr[6:4] != 3'd0) boot_fault <= 1'b1; end
                                default: boot_fault <= 1'b1;
                            endcase
                        end
                    end
                end
                S_IDLE: begin
                    if (begin_v) begin
                        st <= S_ARM; pidx <= 11'd0;
                        if (any_running) prog_fault <= 1'b1;               // BEGIN while a token runs
                    end
                    if (rp_auth_v) prog_fault <= 1'b1;                      // AUTH without BEGIN
                end
                S_ARM: begin                                                // the ledgers take writes only after AUTH
                    if (begin_v) prog_fault <= 1'b1;
                    if (rp_auth_v) st <= S_PROG;
                end
                S_PROG: begin
                    if (begin_v || rp_auth_v) prog_fault <= 1'b1;           // second BEGIN / AUTH during the replay
                    if (pidx != IMG_ROWS[10:0]) begin
                        rom_ce <= 1'b1; iss_prog <= 1'b1; iss_idx <= pidx;
                        rom_a <= {1'b0, (MUT == 3 && pidx == 11'd7) ? pidx + 11'd1 : pidx};
                        pidx <= pidx + 11'd1;
                    end else if (!iss_prog && !rd_prog && !dq_prog) st <= S_IDLE;
                end
            endcase
            if (begin_v && (st == S_BOOT || st == S_RST)) prog_fault <= 1'b1;
            if (dq_prog && rom_qr[71:64] != 8'd0) prog_fault <= 1'b1;
        end
    end
    wire [5:0] dq_sel_pw; wire [2:0] dq_sel_dw;
    genvar gq;
    generate for (gq = 0; gq < 6; gq = gq + 1) begin : g_dqsel_pw
        ot_qc_dq_sel u (.ck(ck), .rst_n(rst_boot), .d(rd_prog && !rd_idx[10]), .q(dq_sel_pw[gq]));
    end endgenerate
    generate for (gq = 0; gq < 3; gq = gq + 1) begin : g_dqsel_dw
        ot_qc_dq_sel u (.ck(ck), .rst_n(rst_boot), .d(rd_prog && rd_idx[10]), .q(dq_sel_dw[gq]));
    end endgenerate
    // program row decode payload (rs1: own reset region rst_bpay, 218 flops; same logic as before the split):
    // PW i -> TT pw + dh pw (both program copies), DW j -> dh dw
    always @(posedge ck or negedge rst_bpay) begin
        if (!rst_bpay) begin
            `QFD_SF_TTPW <= 75'd0; `QFD_SF_DHP <= 143'd0;
        end else begin
            `QFD_SF_TTPW[74] <= 1'b0; `QFD_SF_DHP[142] <= 1'b0; `QFD_SF_DHP[74] <= 1'b0;
            // QC-PIPE-RTL 12-23: dq_sel_pw[g] == dq_prog && dq_idx < PW_ROWS, dq_sel_dw[g] == dq_prog && dq_idx >= PW_ROWS, one registered copy per
            // slice of the 218 row-decode flops (ot_qc_dq_sel: same D as dq_prog / dq_idx[10], same reset, keep_hierarchy); same cycle.
            if (dq_sel_pw[0]) begin `QFD_SF_TTPW[74] <= 1'b1; `QFD_SF_TTPW[73:64] <= dq_ttw[9:0]; end
            if (dq_sel_pw[1]) `QFD_SF_TTPW[63:32] <= rom_qr[63:32];
            if (dq_sel_pw[2]) `QFD_SF_TTPW[31:0] <= rom_qr[31:0];
            if (dq_sel_pw[3]) begin `QFD_SF_DHP[74] <= 1'b1; `QFD_SF_DHP[73:64] <= dq_dhw[9:0]; end
            if (dq_sel_pw[4]) `QFD_SF_DHP[63:32] <= rom_qr[63:32];
            if (dq_sel_pw[5]) `QFD_SF_DHP[31:0] <= rom_qr[31:0];
            if (dq_sel_dw[0]) begin `QFD_SF_DHP[142] <= 1'b1; `QFD_SF_DHP[141:139] <= dq_dhw[2:0]; end
            if (dq_sel_dw[1]) `QFD_SF_DHP[138:107] <= rom_qr[63:32];
            if (dq_sel_dw[2]) `QFD_SF_DHP[106:75] <= rom_qr[31:0];
        end
    end
`undef QFD_SF_TTPW
`undef QFD_SF_DHP
    wire prog_busy = (st == S_PROG) || (st == S_ARM) || iss_prog || rd_prog || dq_prog;

    // ================================================================ MU head contexts (MU-DQ-SYSFACE 2026-10-19)
    // MU 1: qfd_tt_ctlm_dv carries the user of the head start on tt_native_pos[17:16] (MU-DQ-D2DUSER hu; user 0 = 2'b00, so
    // user 0's word is the NU 1 word).  The HOST context register holds USER 0's kind-12 TAG (MU-KV-CTX: the face ends every
    // slot pair on user 0), so only user-0 head contexts are checked against it, exactly as before (token, position < 8192,
    // host epoch valid + fused capability).  A filler (user 1..3) head context -- its token / position come from its own
    // initial context (KV kind-12 MU slot -> qfd_mu_ctx_rx -> ctlm loader) and its own argmax chain, which the face does not
    // hold -- is checked for what the face does know: a valid installed host epoch with the fused capability, position
    // < 8192 (pos[15:13] = 0) and token < 151936; else mu_hc_fault (sticky, joins face_fault).  MU 0: hc_v_u0 =
    // tt_layer_context_v and mu_hc_fault = 0 (constant), the closed face's logic.  MUT 6 (MU 1 only): filler contexts are
    // checked against the HOST tag as in MU 0 (the closed face's behaviour) -> a filler context faults.
    wire hc_user0 = (MU == 0) || (MUT == 6) || tt_native_pos[17:16] == 2'd0;
    wire hc_v_u0 = tt_layer_context_v && hc_user0;
    // ================================================================ program record port (existing RTL)
    wire        rp_program_ready, rp_fault;
    wire rp_tx_observed_v;wire[547:0]rp_tx_record;
    wire head_tx_v,head_tx_fault;wire[547:0]head_tx_record;
    reg head_mux_fault;
    always @(posedge ck or negedge rst_rec[0])
      if(!rst_rec[0])head_mux_fault<=0;
      else if(head_tx_v&&rp_tx_observed_v)head_mux_fault<=1;
    wire        rp_commit_v, rp_cap;
    wire [15:0] rp_begin_epoch, rp_auth_epoch, rp_program_epoch;
    wire [10:0] rp_expected_pw; wire [3:0] rp_expected_dw; wire [63:0] rp_auth_digest, rp_program_digest;
    assign f16_auth = {begin_v, rp_program_ready, rp_cap, rp_program_digest, rp_program_epoch};
    wire        rp_tx_v;
    reg         t_running_q;
    wire[4:0] l_run_rep;   // replicas of l_run (qfd_syscal_lctx3_rr): the execution_active copies of u_record
    wire[38:0]record_copies;
    assign record_copies[0]=l_run_rep[0];
    assign record_copies[36]=l_run_rep[1];
    assign record_copies[37]=l_run_rep[2];
    assign record_copies[38]=l_run_rep[3];
    assign record_copies[1]=input_source_copies[0];
    assign record_copies[2]=input_source_copies[1];
    assign record_copies[3]=input_source_copies[2];
    assign record_copies[4]=input_source_copies[3];
    assign record_copies[5]=input_source_copies[4];
    assign record_copies[6]=input_source_copies[5];
    assign record_copies[7]=input_source_copies[6];
    assign record_copies[8]=input_source_copies[7];
    assign record_copies[9]=input_source_copies[8];
    assign record_copies[10]=input_source_copies[9];
    assign record_copies[11]=input_source_copies[10];
    assign record_copies[12]=input_source_copies[11];
    assign record_copies[13]=input_source_copies[12];
    assign record_copies[14]=input_source_copies[13];
    assign record_copies[15]=input_source_copies[14];
    assign record_copies[16]=input_source_copies[15];
    assign record_copies[17]=input_source_copies[16];
    assign record_copies[18]=input_source_copies[17];
    assign record_copies[19]=input_source_copies[18];
    assign record_copies[20]=input_source_copies[19];
    assign record_copies[21]=input_source_copies[20];
    assign record_copies[22]=input_source_copies[21];
    assign record_copies[23]=input_source_copies[22];
    assign record_copies[24]=input_source_copies[23];
    assign record_copies[25]=input_source_copies[24];
    assign record_copies[26]=input_source_copies[25];
    assign record_copies[27]=input_source_copies[26];
    assign record_copies[28]=input_source_copies[27];
    assign record_copies[29]=input_source_copies[28];
    assign record_copies[30]=input_source_copies[29];
    assign record_copies[31]=input_source_copies[30];
    assign record_copies[32]=input_source_copies[31];
    assign record_copies[33]=input_source_copies[32];
    assign record_copies[34]=input_source_copies[33];
    assign record_copies[35]=input_source_copies[34];
    qfd_sys_face_record_port_n32 u_record (
        .ck(ck), .rst_leaf(rst_forest[66+:54]), .source_copies(record_copies), .auth_slot(prog_auth_slot), .context_slot(prog_context_slot), .witness_slot(prog_witness_slot),
        .rx_v(prog_rx_v), .rx_record(rx_payload), .execution_active(l_run_rep[4]),
        .program_obs2({seq_program_obs, tt_program_obs}), .descriptor_obs(seq_descriptor_obs),
        .cfg_image_ready({seq_cfg_image_ready, tt_control_stores_ready}),
        .head_context_v(hc_v_u0), .head_stage(tt_command_stage), .head_token(tt_native_tok), .head_position(tt_native_pos),
        .begin_v(begin_v), .auth_v(rp_auth_v), .begin_epoch(rp_begin_epoch), .auth_epoch(rp_auth_epoch),
        .expected_pw(rp_expected_pw), .expected_dw(rp_expected_dw), .auth_digest(rp_auth_digest),
        .program_ready(rp_program_ready), .installed_fusedcap(rp_cap), .commit_v(rp_commit_v),
        .program_epoch(rp_program_epoch), .program_digest(rp_program_digest),
        .host_epoch_valid(host_epoch_valid), .host_epoch(host_epoch), .host_tag(host_tag), .host_gen(host_generation),
        .tx_v(rp_tx_v), .tx_observed_v(rp_tx_observed_v), .tx_record(rp_tx_record), .fault(rp_fault));
    wire[5:0]head_copies;
    wire[22:0]head_tx_pub;
    assign head_copies[0]=input_source_copies[35];
    assign head_copies[1]=input_source_copies[36];
    assign head_copies[2]=input_source_copies[37];
    assign head_copies[3]=input_source_copies[38];
    assign head_copies[4]=input_source_copies[39];
    assign head_copies[5]=input_source_copies[40];
    qfd_mu_head_context_tx_lctx32 u_head_tx(.source_copies(head_copies),.rst_leaf(rst_forest[120+:40]),.tx_v_pub(head_tx_pub),
      .ck(ck),.descriptor_v(head_descriptor_v),.descriptor_tag(head_descriptor_tag),
      .descriptor_generation(head_descriptor_generation),.send_slot(prog_head_context_slot),.send_user(prog_head_context_user),
      .program_ready(rp_program_ready),.installed_fusedcap(rp_cap),.program_epoch(rp_program_epoch),.program_digest(rp_program_digest),
      .tx_v(head_tx_v),.tx_record(head_tx_record),.fault(head_tx_fault));
    assign prog_tx_observed_v=rp_tx_observed_v|head_tx_v;
    // Independent tx_v publications: the same source D/edge, at most24 mux bits each.
    qfd_sysface_select_local #(.W(24),.ID(0)) u_txrec_mux0(.s(head_tx_pub[0]),.a(rp_tx_record[0+:24]),.b(head_tx_record[0+:24]),.y(prog_tx_record[0+:24]));
    qfd_sysface_select_local #(.W(24),.ID(1)) u_txrec_mux1(.s(head_tx_pub[1]),.a(rp_tx_record[24+:24]),.b(head_tx_record[24+:24]),.y(prog_tx_record[24+:24]));
    qfd_sysface_select_local #(.W(24),.ID(2)) u_txrec_mux2(.s(head_tx_pub[2]),.a(rp_tx_record[48+:24]),.b(head_tx_record[48+:24]),.y(prog_tx_record[48+:24]));
    qfd_sysface_select_local #(.W(24),.ID(3)) u_txrec_mux3(.s(head_tx_pub[3]),.a(rp_tx_record[72+:24]),.b(head_tx_record[72+:24]),.y(prog_tx_record[72+:24]));
    qfd_sysface_select_local #(.W(24),.ID(4)) u_txrec_mux4(.s(head_tx_pub[4]),.a(rp_tx_record[96+:24]),.b(head_tx_record[96+:24]),.y(prog_tx_record[96+:24]));
    qfd_sysface_select_local #(.W(24),.ID(5)) u_txrec_mux5(.s(head_tx_pub[5]),.a(rp_tx_record[120+:24]),.b(head_tx_record[120+:24]),.y(prog_tx_record[120+:24]));
    qfd_sysface_select_local #(.W(24),.ID(6)) u_txrec_mux6(.s(head_tx_pub[6]),.a(rp_tx_record[144+:24]),.b(head_tx_record[144+:24]),.y(prog_tx_record[144+:24]));
    qfd_sysface_select_local #(.W(24),.ID(7)) u_txrec_mux7(.s(head_tx_pub[7]),.a(rp_tx_record[168+:24]),.b(head_tx_record[168+:24]),.y(prog_tx_record[168+:24]));
    qfd_sysface_select_local #(.W(24),.ID(8)) u_txrec_mux8(.s(head_tx_pub[8]),.a(rp_tx_record[192+:24]),.b(head_tx_record[192+:24]),.y(prog_tx_record[192+:24]));
    qfd_sysface_select_local #(.W(24),.ID(9)) u_txrec_mux9(.s(head_tx_pub[9]),.a(rp_tx_record[216+:24]),.b(head_tx_record[216+:24]),.y(prog_tx_record[216+:24]));
    qfd_sysface_select_local #(.W(24),.ID(10)) u_txrec_mux10(.s(head_tx_pub[10]),.a(rp_tx_record[240+:24]),.b(head_tx_record[240+:24]),.y(prog_tx_record[240+:24]));
    qfd_sysface_select_local #(.W(24),.ID(11)) u_txrec_mux11(.s(head_tx_pub[11]),.a(rp_tx_record[264+:24]),.b(head_tx_record[264+:24]),.y(prog_tx_record[264+:24]));
    qfd_sysface_select_local #(.W(24),.ID(12)) u_txrec_mux12(.s(head_tx_pub[12]),.a(rp_tx_record[288+:24]),.b(head_tx_record[288+:24]),.y(prog_tx_record[288+:24]));
    qfd_sysface_select_local #(.W(24),.ID(13)) u_txrec_mux13(.s(head_tx_pub[13]),.a(rp_tx_record[312+:24]),.b(head_tx_record[312+:24]),.y(prog_tx_record[312+:24]));
    qfd_sysface_select_local #(.W(24),.ID(14)) u_txrec_mux14(.s(head_tx_pub[14]),.a(rp_tx_record[336+:24]),.b(head_tx_record[336+:24]),.y(prog_tx_record[336+:24]));
    qfd_sysface_select_local #(.W(24),.ID(15)) u_txrec_mux15(.s(head_tx_pub[15]),.a(rp_tx_record[360+:24]),.b(head_tx_record[360+:24]),.y(prog_tx_record[360+:24]));
    qfd_sysface_select_local #(.W(24),.ID(16)) u_txrec_mux16(.s(head_tx_pub[16]),.a(rp_tx_record[384+:24]),.b(head_tx_record[384+:24]),.y(prog_tx_record[384+:24]));
    qfd_sysface_select_local #(.W(24),.ID(17)) u_txrec_mux17(.s(head_tx_pub[17]),.a(rp_tx_record[408+:24]),.b(head_tx_record[408+:24]),.y(prog_tx_record[408+:24]));
    qfd_sysface_select_local #(.W(24),.ID(18)) u_txrec_mux18(.s(head_tx_pub[18]),.a(rp_tx_record[432+:24]),.b(head_tx_record[432+:24]),.y(prog_tx_record[432+:24]));
    qfd_sysface_select_local #(.W(24),.ID(19)) u_txrec_mux19(.s(head_tx_pub[19]),.a(rp_tx_record[456+:24]),.b(head_tx_record[456+:24]),.y(prog_tx_record[456+:24]));
    qfd_sysface_select_local #(.W(24),.ID(20)) u_txrec_mux20(.s(head_tx_pub[20]),.a(rp_tx_record[480+:24]),.b(head_tx_record[480+:24]),.y(prog_tx_record[480+:24]));
    qfd_sysface_select_local #(.W(24),.ID(21)) u_txrec_mux21(.s(head_tx_pub[21]),.a(rp_tx_record[504+:24]),.b(head_tx_record[504+:24]),.y(prog_tx_record[504+:24]));
    qfd_sysface_select_local #(.W(20),.ID(22)) u_txrec_mux22(.s(head_tx_pub[22]),.a(rp_tx_record[528+:20]),.b(head_tx_record[528+:20]),.y(prog_tx_record[528+:20]));

    assign host_fused_capability = rp_cap;
    // MU filler head-context check (see "MU head contexts" above)
    wire mu_hc_fault;
    if (MU != 0) begin : g_mu_hc
        reg q;
        always @(posedge ck or negedge rst_rec[4])
            if (!rst_rec[4]) q <= 1'b0;
            else if (tt_layer_context_v && !hc_user0 && tt_command_stage >= 6'd1 && tt_command_stage <= 6'd36 &&
                     (!host_epoch_valid || !rp_cap || tt_native_pos[15:13] != 3'd0 || tt_native_tok >= 18'd151936))
                q <= 1'b1;
        assign mu_hc_fault = q;
    end else begin : g_nu1_hc
        assign mu_hc_fault = 1'b0;
    end

    // ================================================================ calendars
    wire halt = d2d_epoch_abort;
    wire        t_go, l_go, ecal_go;
    wire l_context_seg, l_context_bad;
    wire        t_ev, l_ev, e_ev, t_run, l_run, e_run, t_cf, l_cf, e_cf;
    wire [2:0]  t_p, l_p, e_p; wire [3:0] t_k, l_k, e_k; wire [4:0] t_b, l_b, e_b;
    qfd_syscal_lctx3 #(.NE(64)) u_cal_t (.ck(ck), .rst_n(rst_forest[15+:11]), .cfg_we(t_we), .cfg_addr({c_addr[7], c_addr[5:0]}), .cfg_data_k({cd_t1,cd_t0}), .cfg_seg_k({cs_t12,cs_t11,cs_t10,cs_t9,cs_t8,cs_t7,cs_t6,cs_t5,cs_t4,cs_t3,cs_t2,cs_t1,cs_t0}),
        .start(t_go), .start_seg(1'b0), .halt(input_source_copies[41]), .ev_v(t_ev), .ev_port(t_p), .ev_kind(t_k), .ev_beat(t_b), .running(t_run), .fault(t_cf));
    qfd_syscal_lctx3_rr #(.NE(32)) u_cal_l (.ck(ck), .rst_n(rst_forest[26+:7]), .cfg_we(l_we), .cfg_addr({c_addr[7], c_addr[4:0]}), .cfg_data_k({cd_l0}), .cfg_seg_k({cs_l6,cs_l5,cs_l4,cs_l3,cs_l2,cs_l1,cs_l0}),
        .start(l_go), .start_seg(l_context_seg), .halt(input_source_copies[42]), .ev_v(l_ev), .ev_port(l_p), .ev_kind(l_k), .ev_beat(l_b), .running(l_run), .fault(l_cf), .running_rep(l_run_rep));
    qfd_syscal_lctx3 #(.NE(16)) u_cal_e (.ck(ck), .rst_n(rst_forest[33+:5]), .cfg_we(e_we), .cfg_addr({c_addr[7], c_addr[3:0]}), .cfg_data_k({cd_e0}), .cfg_seg_k({cs_e3,cs_e2,cs_e1,cs_e0}),
        .start(ecal_go), .start_seg(1'b0), .halt(input_source_copies[43]), .ev_v(e_ev), .ev_port(e_p), .ev_kind(e_k), .ev_beat(e_b), .running(e_run), .fault(e_cf));
    assign any_running = t_run | l_run | e_run | t_running_q;
    // D2D link calendars: the Q-LINK sequencer (compiler images as constants) is the ONLY producer of the link end's
    // cfg_* / cal_start / cal_seg; its token start is this face's t_go; reload = the first epoch strobe after an epoch
    // abort (the HOST's recovery: the images are re-written before the new epoch's first token, first_ofs > 2 NE + 2).
    wire cal_ready, cs_running, cs_fault, cs_adm_done; wire [5:0] cs_layer;   // r2: admission run once per epoch (D2D_ADM_OFS after fwd_epoch)
    // DIE-QC-59Q: the single image-driven sequencer on the pair image (C half), as kvs_compute_end; one start drives
    // both directions of the master; users declared constant 0; the tuple padded to one landing edge (CTL_PAD).
    wire cs_start, cs_seg;
    qfd_sysface_cseq_single #(.CTL_PAD(CTL_PAD), .CS_EP_SKEW(CS_EP_SKEW)) u_cseq (
        .ck(ck), .rst_n(rst_loop), .reload(fwd_epoch && !fe_q && aborted),
        .epoch_go(fwd_epoch), .halt(input_source_copies[44]), .cfg_tx_we(cfg_tx_we), .cfg_rx_we(cfg_rx_we),
        .cfg_addr(cfg_addr), .cfg_data(cfg_data), .cal_start(cal_start), .cal_seg(cal_seg),
        .cal_start_rx(cal_start_rx), .cal_seg_rx(cal_seg_rx), .cal_user_tx(cal_user_tx), .cal_user_rx(cal_user_rx),
        .cal_ready(cal_ready), .running(cs_running), .layer(cs_layer), .adm_done(cs_adm_done), .seq_start(cs_start), .seq_seg(cs_seg),
        .fault(cs_fault));
    // bench mutant 1: T events one edge late
    reg t_ev_d; reg [2:0] t_p_d; reg [3:0] t_k_d; reg [4:0] t_b_d;
    always @(posedge ck) begin t_ev_d <= t_ev; t_p_d <= t_p; t_k_d <= t_k; t_b_d <= t_b; end
    wire       te = (MUT == 1) ? t_ev_d : t_ev;
    wire [2:0] tp = (MUT == 1) ? t_p_d : t_p;
    wire [8:0] ta = (MUT == 1) ? {t_k_d, t_b_d} : {t_k, t_b};
    wire [8:0] la = {l_k, l_b}, ea = {e_k, e_b};
    // decoded events (combinational from the calendar registers; registered at the outputs)
    wire ev_stage = te && tp == 3'd0;
    wire ev_mark  = te && tp == 3'd5;            // run start without an h_start
    wire ev_lay   = (ev_stage | ev_mark) && ta[6];  // L calendar start (layer 1 = L0 inside the token run)
    wire ev_tok   = (ev_stage | ev_mark) && ta[7];
    wire ev_res   = ev_stage && ta[8];
    wire ev_tlev  = te && tp == 3'd1;
    wire ev_llev  = l_ev && l_p == 3'd1;
    wire ev_end   = ev_tlev && ta[2];
    wire ev_q     = l_ev && l_p == 3'd2;
    wire ev_kv    = l_ev && l_p == 3'd3;
    wire ev_vis   = l_ev && l_p == 3'd4;
    wire ev_embw  = e_ev && e_p == 3'd6;
    wire ev_fill  = e_ev && e_p == 3'd7;
    // Context comes only from the actual static STAGE event, never from prior state or an observation.
    // A MARK carries no stage identity, so it cannot choose an L context.
    assign l_context_seg = (L_CONTEXTS != 0) && ev_stage && ta[5:0] >= 6'd2 && ta[5:0] <= 6'd36;
    assign l_context_bad = (L_CONTEXTS != 0) && ev_lay &&
                           (!ev_stage || ta[5:0] < 6'd1 || ta[5:0] > 6'd36);
    assign l_go = ev_lay && !l_context_bad;
    assign ecal_go = ev_tok;
    // class placement / argument checks
    wire t_bad = l_context_bad || (te && ((tp >= 3'd2 && tp != 3'd5) || ((tp == 3'd0 || tp == 3'd5) && ta[6] && ta[7]) ||
                        (tp == 3'd1 && ta[8:3] != 0) || (tp == 3'd5 && (ta[8] || ta[5:0] != 0 || !(ta[6] || ta[7])))));
    reg  cal_exp, seg_exp;
    wire l_bad = l_ev && (l_p == 3'd0 || l_p >= 3'd5 || (l_p == 3'd1 && la[8:2] != 0) || (l_p == 3'd2 && la[8:5] != 0) ||
                          (l_p == 3'd3 && la[8:2] != 0) || (l_p == 3'd4 && la[8:1] != 0));
    wire e_bad = e_ev && (e_p < 3'd6 || (e_p == 3'd6 && ea[8:7] != 0) || (e_p == 3'd6 && ea[6] && ea[5:0] != 0) ||
                          (e_p == 3'd7 && ea != 0));
    wire lev_clash = ev_tlev && ev_llev;

    // ================================================================ token loop
    reg  [17:0] tok, pos;
    reg  [31:0] tcyc;
    wire        face_fault_go_e, face_fault_go_l;
    (* keep *) wire [31:0] tcyc_hold, tcyc_go0;
    wire [31:0] tcyc_d;
    // FABLE-FIX-S81-GLUE 11-19: tcyc + 1 and pos + 1 with the byte all-ones terms and the byte carries on kept nets.
    // The mapped QC glue netlist rippled the whole 32-bit carry behind the run enable (11 OR gates + XOR, TT -92 ps on
    // tcyc[31:27], -24 ps on pos[17:16]); a kept net is a mapping boundary, so the longest carry is now one byte.
    // Same value: the carry into byte k is every lower byte all ones (tools/qwen_split/sysface32/prove_inc_bytes.sh).
    (* keep *) wire [2:0] tcyc_b1 = {&tcyc[23:16], &tcyc[15:8], &tcyc[7:0]};
    (* keep *) wire [3:1] tcyc_c  = {&tcyc_b1[2:0], &tcyc_b1[1:0], tcyc_b1[0]};
    wire [31:0] tcyc_inc = {tcyc[31:24] + {7'd0, tcyc_c[3]}, tcyc[23:16] + {7'd0, tcyc_c[2]},
                            tcyc[15:8] + {7'd0, tcyc_c[1]}, tcyc[7:0] + 8'd1};
    (* keep *) wire [1:0] pos_b1 = {&pos[15:8], &pos[7:0]};
    (* keep *) wire [2:1] pos_c  = {&pos_b1, pos_b1[0]};
    wire [17:0] pos_inc = {pos[17:16] + {1'b0, pos_c[2]}, pos[15:8] + {7'd0, pos_c[1]}, pos[7:0] + 8'd1};
    reg         armed_fault;
    wire        face_fault;
    // QC-CBGLUE-1116: the token go's own copy of the face fault (face_fault_go == face_fault every cycle; see cal_fault_go)
    wire        face_fault_go;
    // Anchor: the first token starts first_ofs edges after the forwarded epoch strobe (both dies count from the same
    // strobe, so their token starts align without a per-token handshake); every later token starts on the edge of the
    // token calendar's END (the compiled token period).  A go that finds the program not installed faults (no wait).
    reg  [31:0] ecnt; reg ewait, fe_q;
    wire        e_go = ewait && ecnt == 32'd1;
    wire        loop_go = ev_end && !halt;
    assign t_go = (e_go || loop_go) && !face_fault_go;
    reg         go_fault, aborted;
    always @(posedge ck or negedge rst_loop)
        if (!rst_loop) aborted <= 1'b0; else if (halt) aborted <= 1'b1; else if (fwd_epoch && !fe_q) aborted <= 1'b0;
    reg ctx_slot_q; reg [1:0] tstart_q;
    always @(posedge ck or negedge rst_loop) begin
        if (!rst_loop) begin
            t_running_q <= 1'b0; tok <= 18'd0; pos <= 18'd0; tcyc <= 32'd0; ctx_slot_q <= 1'b0; armed_fault <= 1'b0; tstart_q <= 2'd0;
            ecnt <= 32'd0; ewait <= 1'b0; fe_q <= 1'b0; go_fault <= 1'b0;
        end else begin
            ctx_slot_q <= prog_context_slot;
            tstart_q <= {tstart_q[0], t_go};
            fe_q <= fwd_epoch;
            if (fwd_epoch && !fe_q) begin                            // epoch strobe: (re)arm the first-token count
                ewait <= 1'b1; ecnt <= first_ofs;
                if (!boot_done || first_ofs == 32'd0) go_fault <= 1'b1;
            end else if (ewait) begin ecnt <= ecnt - 32'd1; if (ecnt == 32'd1) ewait <= 1'b0; end
            if (t_go && (!boot_done || !cal_ready || !rp_program_ready || prog_busy)) go_fault <= 1'b1;
            if (e_go && t_running_q) go_fault <= 1'b1;
            if (t_go) t_running_q <= 1'b1; else if (ev_end || halt) t_running_q <= 1'b0;
            tcyc <= tcyc_d;      // == t_go ? 0 : (t_running_q ? tcyc_inc : tcyc), the record fault outputs one mux from D
            if (ev_end && t_run) armed_fault <= 1'b1;                // END must be the token calendar's last entry
            if (t_running_q && !t_run && !ev_end && !t_go && !halt && tstart_q == 2'd0) armed_fault <= 1'b1;   // T stopped without END
            // context receive (record port registers it one edge after the slot): HOST token / position
            if (ctx_slot_q && host_epoch_valid) begin tok <= host_tag[36:19]; pos <= {5'd0, host_tag[18:6]}; end
            else if (ev_res) begin tok <= seq_dc[49:32]; pos <= pos_inc; end
        end
    end

    // ================================================================ event outputs (registered)
    always @(posedge ck or negedge rst_out) begin
        if (!rst_out) begin
            cal_exp <= 1'b0; seg_exp <= 1'b0; dh_run <= 44'd0; tt_kok <= 1'b0; tt_kwd <= 1'b0;
            q_slot <= 1'b0; q_slot_beat <= 5'd0; kv_word_slot <= 1'b0; kv_word_index <= 2'd0;
            visibility_slot <= 1'b0; complete_slot <= 1'b0;
            emb_expected_slot <= 1'b0; emb_expected_word <= 6'd0; emb_expected_scale <= 1'b0; emb_expected_token <= 18'd0;
            emb_expected_epoch <= 16'd0; emb_fill_begin <= 1'b0; emb_fill_token <= 18'd0; emb_fill_epoch <= 16'd0;
            emb_core_epoch <= 16'd0;
        end else begin
            // the D2D sequencer's start must coincide with this calendar's layer / token-run flag (layer 1 = L0 rides the
            // token run): the two compiler images cannot drift apart unnoticed
            cal_exp <= ev_tok | (ev_lay && ta[5:0] != 6'd1); seg_exp <= ev_tok;
            dh_run[42] <= ev_stage; dh_run[41:36] <= ev_stage ? ta[5:0] : dh_run[41:36];
            dh_run[35:18] <= tok; dh_run[17:0] <= pos;
            if (ev_tlev) begin tt_kok <= ta[0]; tt_kwd <= ta[1]; end
            else if (ev_llev) begin tt_kok <= la[0]; tt_kwd <= la[1]; end
            dh_run[43] <= ev_tlev ? ta[1] : ev_llev ? la[1] : tt_kwd;
            q_slot <= ev_q; q_slot_beat <= ev_q ? la[4:0] : 5'd0;
            kv_word_slot <= ev_kv; kv_word_index <= ev_kv ? la[1:0] : 2'd0;
            visibility_slot <= ev_vis && !la[0]; complete_slot <= ev_vis && la[0];
            emb_expected_slot <= ev_embw; emb_expected_scale <= ev_embw && ea[6];
            emb_expected_word <= ev_embw ? ea[5:0] : 6'd0;
            emb_expected_token <= tok; emb_expected_epoch <= host_epoch;
            emb_fill_begin <= ev_fill; emb_fill_token <= tok; emb_fill_epoch <= host_epoch;
            emb_core_epoch <= host_epoch;
        end
    end

    // ================================================================ embedding row RX (D2D port 2, kinds 6/7/8)
    reg         row_v; reg [17:0] row_tok; reg [15:0] row_ep; reg emb_fault;
    wire [17:0] r_tok  = rx_payload[547:530];
    wire [5:0]  r_word = rx_payload[529:524];
    wire        r_hdr  = rx_payload[511:48] == 464'd0 && rx_payload[31:16] == 16'd0 && r_word == 6'd0;
    // the D2D end presents the compiled kind of the RX slot with the record; port 2 carries only EMB rows and the
    // compute die's own STATUS is TX-only, so the header is told apart from code words by the compiled E slot
    wire        is_hdr = ev_embw && ea[6] && (!ROPE || ea[5:0] == 0);
    wire        is_rope = ROPE && rx_payload[512];
    always @(posedge ck or negedge rst_emb) begin
        if (!rst_emb) begin
            emb_word_v <= 1'b0; emb_word_scale <= 1'b0; emb_word_index <= 6'd0; emb_word_token <= 18'd0; emb_word_epoch <= 16'd0;
            row_v <= 1'b0; row_tok <= 18'd0; row_ep <= 16'd0; emb_fault <= 1'b0;
        end else begin
            emb_word_v <= emb_rx_v;
            if (emb_rx_v !== emb_rx_slot) emb_fault <= 1'b1;
            if (emb_rx_v) begin
                if (rx_payload[523:513] != 11'd0 || (!ROPE && rx_payload[512])) emb_fault <= 1'b1;
                if (is_hdr) begin
                    if (is_rope) emb_fault <= 1'b1;
                    if (!r_hdr) emb_fault <= 1'b1;
                    row_v <= 1'b1; row_tok <= r_tok; row_ep <= rx_payload[47:32];
                    emb_word_scale <= 1'b1; emb_word_index <= 6'd0; emb_word_token <= r_tok; emb_word_epoch <= rx_payload[47:32];
                end else begin
                    if (!row_v || r_tok != row_tok) emb_fault <= 1'b1;
                    if (is_rope && r_word >= 8) emb_fault <= 1'b1;
                    emb_word_scale <= is_rope;
                    emb_word_index <= is_rope ? r_word + 6'd1 : ((MUT == 2) ? r_word + 6'd1 : r_word);
                    emb_word_token <= r_tok; emb_word_epoch <= row_ep;
                end
            end
            if (emb_fill_begin) row_v <= 1'b0;
        end
    end
    always @(posedge ck) emb_word_data <= is_hdr ? {496'd0, rx_payload[15:0]} : rx_payload[511:0];

    // ================================================================ STATUS / RESULT (D2D kind 15) + fab
    reg cal_fault;
    wire cal_fault_set;
    // the sequencer's per-epoch ADMISSION start (layer 63, D2D_ADM_OFS after fwd_epoch) is not a T-calendar event;
    // every token / layer start must still coincide with the T image
    // DIE-QC-59Q: the sequencer's own start (cs_start, same edge as cs_layer), not the landing-padded output
    wire cal_adm = cs_start && cs_layer == 6'h3f, cal_tok = cs_start && cs_layer != 6'h3f;
    always @(posedge ck or negedge rst_st) begin
        if (!rst_st) begin
            status_epoch16 <= 16'd0; vm_drained <= 1'b0; collective_drained <= 1'b0; collective_busy <= 1'b0; crom_fault <= 1'b0;
            execution_active <= 1'b0; admit_ready <= 1'b0; result_v <= 1'b0; result_done <= 1'b0; result_fault <= 1'b0;
            result_cause <= 4'd0; result_tag <= 59'd0; result_gen <= 2'd0; result_token <= 18'd0; result_value <= 32'd0;
            result_cycles <= 32'd0; tt_fab <= 1'b0; cal_fault <= 1'b0;
        end else begin
            status_epoch16 <= host_epoch;
            execution_active <= t_running_q;
            vm_drained <= !t_running_q;
            collective_busy <= seq_dc[53];
            collective_drained <= !seq_dc[53] && io_cmd_free;
            crom_fault <= seq_dc[55];                             // DV: the slice CROM fault (ag5 vm) via tt_ctlm dc[55]
            admit_ready <= boot_done && rp_program_ready && !t_running_q && !face_fault;
            result_v <= ev_res;
            if (ev_res) begin
                result_done <= seq_dc[50]; result_fault <= seq_dc[51] | seq_dc[52];
                result_cause <= {io_fault | io_shared_fault, native_fault, d2d_fault, face_fault};
                result_tag <= host_tag; result_gen <= host_generation; result_token <= seq_dc[49:32];
                result_value <= seq_dc[31:0]; result_cycles <= tcyc;
            end
            if (cal_fault_set)
                cal_fault <= 1'b1;
            tt_fab <= io_fault | io_shared_fault | d2d_fault | native_fault | face_fault;
        end
    end
    // embedding provider fault (preload row / store read): registered here (the provider sits one relay hop away), sticky
    // until reset; it joins the face class (result_cause[0], fab, admission and go gating) beside the row-RX emb_fault
    reg prov_fault_q;
    always @(posedge ck or negedge rst_emb)
        if (!rst_emb) prov_fault_q <= 1'b0;
        else if (emb_prov_fault) prov_fault_q <= 1'b1;
    // Die fault root is already registered on the source clock. GEN must
    // deliver it to this input on the sys_face domain (land any crossing).
    // One local capture edge, sticky through epoch/host changes until reset,
    // exactly as emb_prov_fault; existing face-fault consumers report it.
    reg obs_fault_q;
    always @(posedge ck or negedge rst_obs)
        if (!rst_obs) obs_fault_q <= 1'b0;
        else if (obs_fault) obs_fault_q <= 1'b1;
    // KV-PERIOD 2026-12-03 (hard fault, no parameter): every token / layer start of the D2D sequencer must coincide with
    // this face's T calendar flag (cal_exp / seg_exp), as the legacy qfd_sys_face checks.  The AUTO sequencer counts its
    // own period from the epoch strobe while T is replayed per token go, so two images compiled to different token
    // periods (or first-token offsets, or START tables) drift apart silently without it (KV-COSIM 12-03: face / link
    // 293,376 vs frame 293,439, user 0 served 36/360, no face fault).  The sequencer runs CS_EP_SKEW edges off the
    // master's anchor (the landing, see header) and cal_exp is one output register after the T event, so its own start
    // (cs_start, cs_seg) is compared CS_CHK_DLY = 1 - CS_EP_SKEW edges later; the mismatch is registered once before
    // it joins cal_fault_set (the fault is sticky; the go / calendar timing cone of QC-CBGLUE-1116 gains one OR input).
    localparam integer CS_CHK_DLY = 1 - CS_EP_SKEW;      // 10 as bound; the delay line needs CS_EP_SKEW <= -1
    reg [CS_CHK_DLY-1:0] cs_tok_d, cs_seg_d;
    reg cal_chk_q;
    wire cs_tok_x = cs_tok_d[CS_CHK_DLY-1], cs_seg_x = cs_seg_d[CS_CHK_DLY-1];
    always @(posedge ck or negedge rst_st) begin
        if (!rst_st) begin cs_tok_d <= {CS_CHK_DLY{1'b0}}; cs_seg_d <= {CS_CHK_DLY{1'b0}}; cal_chk_q <= 1'b0; end
        else begin
            cs_tok_d <= {cs_tok_d[CS_CHK_DLY-2:0], cal_tok};
            cs_seg_d <= {cs_seg_d[CS_CHK_DLY-2:0], cal_tok & cs_seg};
            cal_chk_q <= (cs_tok_x != cal_exp) || (cs_tok_x && cs_seg_x != seg_exp);
        end
    end
    assign cal_fault_set = t_bad || l_bad || e_bad || lev_clash || (ev_res && !seq_dc[50]) || t_cf || l_cf || e_cf ||
                           (ev_lay && l_run) || (ev_tok && e_run) || (t_go && !boot_done) || cs_fault ||
                           (cal_adm && t_running_q) || cal_chk_q;
    // QC-CBGLUE-1116 (2026-11-16): duplicate of the sticky cal_fault for the token go only.  Measured on glue (post-CTS
    // TT GRT RC): cal_fault -> face_fault -> t_go -> u_cal_t start / calendar state, ~170 endpoints, worst -436 ps,
    // ~450 ps of buffering: the one cal_fault flop sits with its status consumers, far from the calendars.  Same D, same
    // reset, same edge as cal_fault, so cal_fault_go == cal_fault and face_fault_go == face_fault in every cycle
    // (0 added cycles); the copy is free to sit beside the go / calendar logic.
    (* keep *) reg cal_fault_go;
    always @(posedge ck or negedge rst_st)
        if (!rst_st) cal_fault_go <= 1'b0;
        else if (cal_fault_set) cal_fault_go <= 1'b1;
    // QC-PIPE-RTL 12-23: face_fault_go split into the flop terms (early) and the two record port outputs (late: u_record cone, TT -329 ps
    // on tcyc[26]); t_go ? 0 : hold  ==  late ? hold : (pre && !early ? 0 : hold)  (tools/qwen_split/record32/prove_glue_lookahead.sh)
    assign face_fault_go_e = boot_fault | prog_fault | cal_fault_go | emb_fault | prov_fault_q | head_mux_fault | armed_fault | go_fault | mu_hc_fault | obs_fault_q;
    assign face_fault_go_l = rp_fault | head_tx_fault;
    assign face_fault_go = face_fault_go_e | face_fault_go_l;
    assign tcyc_hold = t_running_q ? tcyc_inc : tcyc;
    assign tcyc_go0  = ((e_go || loop_go) && !face_fault_go_e) ? 32'd0 : tcyc_hold;
    assign tcyc_d    = face_fault_go_l ? tcyc_hold : tcyc_go0;
    assign face_fault = boot_fault | prog_fault | cal_fault | emb_fault | prov_fault_q | rp_fault | head_tx_fault | head_mux_fault | armed_fault | go_fault | mu_hc_fault | obs_fault_q;
    assign fault = face_fault;
endmodule
