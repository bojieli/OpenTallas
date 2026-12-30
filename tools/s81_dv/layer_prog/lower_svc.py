#!/usr/bin/env python3
"""LB2-S81/CC-svc (10-18): lowering of the attention pass onto the 16 regional service slices dsdv_svc_rs (die.v
u_rsv_00 .. u_rsv_15; entries u_rsv_05 W / u_rsv_11 E) -- the svc ATTENTION-JOB ABI.

One svc job per layer = one seq_host calendar row of engine 4 + one q-frame stream on both entry q pins + the HBM
window image.  Every field is the decode of the BUILT RTL (main f93fea12a+, credit-free svc_rs):

  job word (seq_host engine 4 -> s_j -> entry j pin), rtl/dsrom_sys/s81_ctrl/ot_s81_svc_job.sv:4-17, 91-93:
      j = {v, arg 24, tag 8};  arg[4:0] = END sources (1: source 0 = the entry's synthetic END word,
      dsdv_svc_rs.sv:294-295), arg[14:7] = q-frame count, arg[6:5] = arg[23:15] = 0 (else fault);
      tag = {issuer context slot, calendar row index} (rtl/dsrom_sys/s81_dv/unit/dsdv_seq_host.sv:222,
      ot_dsdv_fixed_issue.sv:170 OP_BASE 0): every q-frame header must carry the job's tag (ot_s81_svc_job.sv:45).
  q-frame header (512-b word, SVC FRAME PROTOCOL v1.1; dsdv_svc_att.sv:125-138, ot_s81_svc_job.sv:7-9):
      [511:508] type, [507] END (the job's last frame), [506:503] mask (bit 0 = this die's slices), [502:495] tag,
      [491:480] len (payload words), [479:459] pos / 21-b field, [458:449] user, [448:0] spec.
  frames (dsdv_svc_att.sv:17-31 + decode lines):
      12 CFG      spec[29:0] WB (window ring base), [32] ST valid, [31:30] ST (G10: the die's stack position)
       3 OWN_ROW  [465:459] slot = pos mod 128, [458:449] user; 16 words {scale 8, codes 256} (word t -> tile t):
                  codes -> sector WB + 68 u + slot[6:1] on PC slot[0]; scale byte slot[4:0] of sector
                  WB + 68 u + 64 + slot[6] on PC slot[5]                            dsdv_svc_att.sv:177-193
       2 WIN_LOAD spec[29:0] SB, [88:81] wcount, [98:89] nsel, [119:99] first window pos, [458:449] user, tag
                                                                                     dsdv_svc_att.sv:152-153, 239
       1 ATTN_Q   spec[448] = half b; 128 words, word r = head 8 b + r / 16, dims 32 (r % 16) .. +31 (BF16)
       9 SMJ      spec[0] start, [4:1] kind (4 = SE), [12:5] jid; 2 parameter rows: row 0 {[13:0] obase, [64 +: 7]
                  nv = ceil(T / 16), [96 +: 32] scale, [128 +: 3] lt = log2(nv)}, row 1 sinks [32 h +: 32]
                                                                       rtl/dsrom_sys/s81_dv/su_sm/ot_s81_su_smq.sv:12-13, 95
      13 GO       len 0, spec[15:0] PO (p-feed start), [31:16] PVO (P.V drain base), [47:32] PIO (on-die P injection
                  start; TOK-S81-GAPS/SVCP 10-19), cycles after the share start
       5 PV       p words: word w = rows 2 w, 2 w + 1, head h at bits 16 (j 16 + h) (BF16) -- ON-DIE since SVCP
                  (PPATH): the SM e rows -> BF16 -> score-exchange P beats -> fold root rsv_09 packs this frame -> both
                  entries put it on their dn stream (dsdv_svc_rs.sv P PATH); the host sends no PV frame.  PPATH False =
                  the legacy host PV frame (bench reference only)
  static rules (no credit / ready; dsdv_svc_att.sv:33-58, tb_dsdv_svc_rs.sv build_frames):
      PV send >= GO + ceil(5 T / 4) + 150 (after the last fold score); PO = PVS + ceil(n / 2) + ceil(n / 250) + 4,
      n = ceil(T / 2); PVO = PO + 8 ceil(T / 32) + 55; the quarter-ST P.V leaves the entry of half PVH (ST < 2: E)
      as 160 words in 4 x 40-cycle windows from GO + PVO + 56 (fixed: SVC-PV3 logs, every T and seed); the jobs'
      done pulse at the P.V entry's jd one edge after the last P.V word, at the other entry pv_first - 6 (measured).
  HBM (elastic boundary, owner 10-15): the window ring of the 127 rows before this position is the compiler's image
  in each slice's own 2 PCs (tile t = dims 32 t .. 32 t + 31; rs_role tile map, dsdv_svc_rs_roles.svh); the own row
  is written by the job's OWN_ROW frame; GO waits W_SLACK edges after WIN_LOAD (64 sector reads a PC at DQ 8 credits).

Status (L0, sliding window, TP4 rank 0 = heads 0..15):
  attn.own_row_write / window_load / scores: LOWERED with the committed slice-set bench
      (results/rtl/s81_layer_tput_1018/compiler/bench_svc: the 16 real dsdv_svc_rs, the images and cycles emitted here,
      bit-exact vs the L0 fixtures).
  attn.max / exp: LOWERED (TOK-S81-GAPS/SVCP 10-19, PPATH): the SE job's e rows feed the on-die P path (SM -> BF16
      pbuf -> score-exchange P beats -> fold root PV frame -> entries' dn stream -> owners' p feed); bench_svc_p checks
      every P word at the root and on both entries' dn streams = bf16(fixture attn.exp) and the P.V bit-exact.
  attn.den / sink: PARTIAL -- computed by SE; the SO input programme is not emitted.
  attn.normalize: GAP in the input lowering: current SMWIRE consumes w_* internally in dsdv_sm_so_target,
      returns gather words through dsdv_sm_gw / the P.V tree and stamps pv_x. The compiler still emits no SO kind-5
      parameters / operands or SOT type-14 booking. All-quarter P.V transpose, cos/sin ownership and the real
      slice-band producer are required; fixture attn.pv is never substituted for that missing on-chip producer.
  attn.pv: PARTIAL -- the P.V words of quarter ST are bit-exact; ST is now the CFG field (G10 strap part fixed), but
      the other 3 quarters of the rank's 512 dims reach wo_a only through an unpriced cross-die exchange (G10).
  The q words reach the entry q pins from u_s_3S (W) / u_s_4S (E) ot_s81sl_xr band bo (pk[511:0], same cycle on both
  sides); producing those rows (header rows + q / own-row payload) is the slice families' send programme.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
for p in (ROOT / 'tools', ROOT / 'tools/s81_dv', ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.append(str(Path(__file__).resolve().parent))
import svc_cycles  # noqa: E402

OPS = [r'^attn\.(own_row_write|window_load|rows_allgather|gather|scores|max|exp|den|sink|pv|normalize)$']
BENCH = 'results/rtl/s81_layer_tput_1018/compiler/bench_svc'
BENCH_P = 'results/rtl/s81_layer_tput_1018/compiler/bench_svc_p'   # TOK-S81-GAPS/SVCP: on-die P path (PPATH)
BENCH_ALLQ = 'results/rtl/s81_rtlgap_so_1021/bench_allq'           # RTLGAP-SO: all-quarter P.V on one die (-DOT_SVC_ALLQ)
BENCH_SO = 'results/rtl/s81_rtlgap_so_1021/bench_so'               # RTLGAP-SO: SO programme on the 16 real SM shares
BENCH_H8 = 'results/rtl/s81_r5_h8_1108/bench_h8'  # H8 needs its own two-pass numerical receipt, never the H16 bench
BENCH_CMP = 'results/rtl/s81_l14_cmp_1026/bench_cmp'               # TOK-DS-CMP: L14 T640 (128 window + 512 selected rows)
UNIT = 'svc_rs x16 (u_rsv_00..15; entries u_rsv_05 W / u_rsv_11 E) + seq_host engine 4'
INSTS = [f'u_rsv_{i:02d}' for i in range(16)] + ['u_seqhost']

H, D, TD, WIN = 16, 512, 32, 128
WB, SB, USER = 0x100, 0x1000, 3
ST = 0                       # the die's stack position, sent in the CFG frame ([32] valid, [31:30]) -- G10
PVS0, KPV, PV_LAT = 150, 55, 56
PPATH = True                 # TOK-S81-GAPS/SVCP: P is produced on-die (GO PIO != 0); False = legacy host PV frame
# RTLGAP-SO (10-21): ALLQ = CFG [54]: every one of the 16 slices owns its tile's P.V (die built with -DOT_SVC_ALLQ):
# the rank's 512 dims leave THIS die -- E entry tiles 0..7 (quarters 0, 1), W entry tiles 8..15 (quarters 2, 3), 320
# words each from the same pv_first (rs_pvslot_all: window k = tile % 8).  No cross-die G10 exchange exists or is needed.
ALLQ = os.environ.get('OT_SVC_ALLQ', '0') == '1'
NPVQ = 160                   # P.V words of one quarter at one entry (4 tiles x 8 beats x 5 words)
# RTLGAP-SUKV (10-22) G-NORMALIZE-SO: the die's slices are built SMT = 1 (S81-SMWIRE: dsdv_svc_sot + dsdv_sm_so_target +
# dsdv_sm_gw in every dsdv_svc_rs_c, dsdv_sm_gx at both entries).  Every SM write then needs an installed SOT config
# (dsdv_sm_so_target bad[4]); the legacy SE / P.V-only programme faults all 16 slices (allq_failed receipt, unit 407762).
# ALLQ + SMT: the job emits SOT (type 14, right after WIN_LOAD, booked from this static schedule) AND the SO programme
# (SMJ kind 5 + 16 operand frames, so_frames) after the P.V drain; the slices' targets gather the o rows on the P.V
# return tree inside the booked entry window (pv_x stamp); the half's done waits for the booked retires (so_pend).
SMT = os.environ.get('OT_SVC_SMT', '1') == '1'
SO_GAP = 16                  # last P.V word at the entry pins -> SMJ_SO header on q (edges)
SOT_W_LAT = 53               # q edge of operand row r - q edge of SOT payload word 1 + SOT_W_LAT = target-relative edge of
                             # its o-row write (tb_so_sot: row + 56 - (pw1 + 3); att and dsdv_svc_sot both decode cs)
SOT_SLACK = 4                # booked write window margin each side (static; bad[9] outside)
SOT_INST = 6                 # entry q pin edge of SOT pw1 -> entry target install edge (qp, r1, cs + sot cfg_v + cp_v + 1)
DN_HOP = UP_HOP = RT_HOP = 5 # dn / up / return tree hop ages (dsdv_svc_rs: p0 p1 cs/rm o0 o1)
GW_ARR = 9                   # read edge -> first gather word at the entry pv pins, + RT_HOP per depth (target 6, gw, rm, pv)
GW_SP = 48                   # entry arrival spacing of consecutive heads of a half (a head's 24 words span 31 edges)
GW_MARGIN = 16               # booked entry stamp window margin each side
SO_RETIRE = 40               # read -> retire (dsdv_sm_so_target: 8th beat at read + 34)
SO_WT = 0                    # stages in front of the whole target (WTX): actual retire later, booked retire unchanged
JD_SO = 6                    # last booked retire (+ up tree) -> entry jd done pulse (bench_sot cal: 8 gave +2)
SO_ORDER = [g for k in range(8) for g in (k, k + 8)]   # operand frames E / W interleaved (see Job._frames)
# on-die P path constants (share cycles; measured by tb_svc_lower, results/rtl/s81_layer_tput_1018/compiler/bench_svc_p):
#   PIO = PIO0 + 5 ceil(T / 4) / 4 ... see p_sched(); PO = PIO + P_ARR + ceil(n / 2) + P_PO_M; PVO = PO + 8 ceil(T / 32) + KPV
# measured 10-19 (bench_svc_p sweep, out_p1 build src 85340f61a, T 128, GO 1555): SM e rows land GO+283..GO+305; the
# P beats read pbuf from PIO+75 (2 edges/beat) -> PIO0 270 FAIL (P read before the first e row), 285 PASS; the PV frame
# reaches the owners PIO+90 (W) / +85 (E) -> P_ARR 60 FAIL (PO before the frame: fault 00104000), 70 PASS.  Tight = 285 / 70.
PIO0, P_ARR, P_PO_M, PIO_EARLY = 285, 70, 8, 150
# S10-SVC / S81-SVC-J9 (12-01) uniform attention-cut depth K (rtl `OT_SVC_ATT_K on EVERY svc slice; K = 1 + KA + KR makes a plain
# slice equal to a hi4 cut slice).  K extra relay edges on each way of u_att: the P frame returns on the dn stream (out K + in K
# in share time): P_ARR + 2K; the P.V leaves GO / the pv lane K late again: PV_LAT + 2K; the SOT write window follows the operand
# rows q -> att -> sm_r*: SOT_W_LAT + 2K.  PIO and KPV do not move (jcs / pio_o / scores are out-lanes delayed together).  Default
# K = 0 = unchanged; composes additively with every SERVICE_TIMING profile.  Env OT_SVC_ATT_K or lower_svc --svc-cut-k N.
SVC_ATT_K = 0
def set_att_k(k):
    """move P_ARR / PV_LAT / SOT_W_LAT to cut depth k (idempotent: relative to the depth already applied)"""
    global SVC_ATT_K, P_ARR, PV_LAT, SOT_W_LAT
    d = 2 * (int(k) - SVC_ATT_K)
    P_ARR += d; PV_LAT += d; SOT_W_LAT += d; SVC_ATT_K = int(k)
set_att_k(int(os.environ.get('OT_SVC_ATT_K', '0')))
# S10-SVC (12-02) SE-tap / P-tap stages (rtl `OT_SVC_SETAP_D / `OT_SVC_PTAP_D, dsdv_svc_rs g_setap / g_ptap, uniform on all slices).
# P-tap D: the P word path (rt_d -> pbeat -> phold -> pp_v) leaves D edges later, so the P frame reaches the owners D later: P_ARR + D
# (P_ARR is tight: 60 FAIL / 70 PASS).  SE-tap D: se_v / the SM e rows leave D edges later; the P read (pfire at jcs == pio + 2 pk) only
# needs the beat's e row in pbuf (p_f otherwise), and the closing profiles carry PIO 297 against the tight 285, so no PIO move is
# applied by default (PIO_SE_MOVE, default 0, is the knob if a profile has less margin).  Env OT_SVC_SETAP_D / OT_SVC_PTAP_D / OT_SVC_PIO_SE_MOVE.
SVC_SETAP_D = SVC_PTAP_D = 0
PIO_TAP = 0
def set_tap_dates(se_d, p_d, pio_se_move=0):
    """move P_ARR with the P-tap depth (and PIO by pio_se_move per SE-tap edge); idempotent relative to what is applied"""
    global SVC_SETAP_D, SVC_PTAP_D, P_ARR, PIO_TAP
    P_ARR += int(p_d) - SVC_PTAP_D
    PIO_TAP = int(pio_se_move) * int(se_d)
    SVC_SETAP_D, SVC_PTAP_D = int(se_d), int(p_d)
set_tap_dates(int(os.environ.get('OT_SVC_SETAP_D', '0')), int(os.environ.get('OT_SVC_PTAP_D', '0')), int(os.environ.get('OT_SVC_PIO_SE_MOVE', '0')))
# AUTOLOOP (12-03): the schedule reads the depths the bound die was built with.  --svc-asbuilt FILE (or env OT_SVC_ASBUILT)
# names the as-built manifest whose defines carry OT_SVC_ATT_K / OT_SVC_SETAP_D / OT_SVC_PTAP_D; unset = nothing changes.
def depths_from_asbuilt(path):
    """-> {'ATT_K', 'SETAP_D', 'PTAP_D'} of an as-built manifest's define list (0 where absent)"""
    have = dict(str(d).partition('=')[::2] for d in json.loads(Path(path).read_text()).get('defines', []))
    return {k: int(have.get('OT_SVC_' + k) or 0) for k in ('ATT_K', 'SETAP_D', 'PTAP_D')}
def apply_asbuilt_dates(path):
    d = depths_from_asbuilt(path)
    set_att_k(d['ATT_K'])
    set_tap_dates(d['SETAP_D'], d['PTAP_D'], int(os.environ.get('OT_SVC_PIO_SE_MOVE', '0')))
    return d
# SVC-STAGES (SVC-RTL 12-24): the common register-stage set of all 16 slices (hub evidence ZERO-NARROW/SVC-STAGES-SET.json; rtl
# `OT_SVC_<name>=n, every one 0 / undefined = as built).  All or nothing: one compiled schedule serves every slice, so a partial set
# has no dates.  STAGE_SET is the frozen set; stage_moves() is the only place where a stage becomes a date.
#   engine   scores leave SRX + 2 (ENG_XS) + XSX + EIX edges later, the P.V a further SRX + 2 + XSX + PVX + EIX after the p feed
#   P path   scores -> LSX -> exchange -> SETAP -> SM (SRL: e rows 4 edges per stage above 2) -> PBX -> pbuf -> P beat -> LSX ->
#            exchange -> PTAP -> P frame -> dn -> MWX -> p store -> engine
#   SO       operand rows -> SM (o rows 2 edges per SRL stage) -> WTX -> target (configuration waits the same WTX) -> TGX -> gather
#   landing  ROWS / q / window words wait MWX in front of their memories, SEL_IDS waits SELX
#   T29.1    (SVC-RTL 12-26) set 2 = the frozen set plus STAGE_T291.  P.V leaves PVQ_WR 4 + MERGE_PR 2 edges later while the engine
#            starts as before, so PVO moves and PO does not; the HBM words of a load reach their memories LANDX 3 edges later.
#            SOX_10 / SOX_12 delay the EARLY bits of two slice-to-slice lanes to the length of the late ones: the word keeps the
#            arrival the lane table has, so no date moves, but the lanes must be built one stage shorter (plan check).
STAGE_SET = dict(SRX=16, XSX=12, PVX=13, SRL=16, WTX=12, TGX=10, LSX=15, SETAP_D=18, PTAP_D=14, SELX=15, PBX=15, MWX=13, EIX=24)
STAGE_T291 = {'PVQ_WR': 4, 'MERGE_PR': 2, 'LANDX': 3, 'LANDX_BANK': 1, 'SOX_10': 18, 'SOX_12': 1033}
# The two SOX switches move no date (stage_extra has no term for them): one more register on the n low scatter bits that slice 10
# sends east / slice 12 sends west, for a plan whose lanes are one stage shorter on exactly those bits, so the word keeps its
# arrival (comment in dsdv_svc_sx.sv; the plan's lanes are checked by tools/die_plan/svc_arrival_check.py, not here).  A die may
# therefore be built with them and no stage set (release t291e, asbuilt_t291e.json).
DATE_NEUTRAL = ('OT_SVC_SOX_10', 'OT_SVC_SOX_12')
# Every other service switch that may stand next to a stage set, with the values that have dates.  None of them moves a date:
# 'as built' = in the RTL the unmoved dates were measured on; the rest were run in lockstep against the same unit without them:
# #1407 (load copies, own stage lines), #1465 (WQ_NE, with LANDX), #1466 (PBRA / PBWA), #1544 (PVQ_HEAD, with PVQ_WR), hub evidence
# SVC-RTL/srlo-tgx-1225 (SRLO).  A switch or a value that is not here stops.
# WQ_NE and PVQ_HEAD were run with the T29.1 stages LANDX and PVQ_WR only (SWITCH_NEEDS): without them they stop.
SWITCH_NEEDS = {'OT_SVC_WQ_NE': 'OT_SVC_LANDX', 'OT_SVC_PVQ_HEAD': 'OT_SVC_PVQ_WR'}
# Stage lines and load copies: (SRXA, SRXB, SRXO) -> the lists CC_W and the mask CC_MASK run on it, each also without the copies.
SVC_COPY_FORMS = {
    (0xBD00, 2, 0x1110): ((44442, 240),), (0xBDF0, 0, 0x1110): ((44411, 240),), (0xABDF, 0, 0x1110): ((4441, 240),),
    (0x8BD0, 0, 0x1110): ((444, 240),), (0x8BDF, 0, 0x1110): ((444, 240),), (0x89CE, 0, 0x1110): ((444, 240),),
    (0xCA86, 0, 0): ((4, 204), (44, 204)), (0xA976, 0, 0): ((44, 204),), (0x8C6F, 0, 0): ((4, 204),), (0xDB97, 0, 0): ((4, 204),),
    (0x7B5E, 0, 0): ((4, 204),)}
COPY_KEYS = tuple('OT_SVC_' + k for k in ('SRXA', 'SRXB', 'SRXO', 'CC_W', 'CC_MASK', 'CORE_COPY'))
SVC_SWITCHES = {
    **{f'OT_SVC_{k}': ('1',) for k in ('ALLQ', 'ATT_LAND_SRAM', 'ATT_MEM_MACRO', 'BCAST', 'ENG_XS', 'H8', 'H8_REUSE_RT2', 'MERGE_H4',
                                       'NATIVE_RT2_CALENDAR', 'SMT')},                       # as built
    'OT_SVC_GP': ('1076',),                                                                  # as built: width of the exchange word
    'OT_SVC_GDX': ('1',), 'OT_SVC_DIEPOS': ('1',),                                           # start offsets / CFG frame: bound_inputs
    'OT_S81C_TILE_SELCOPY': ('1',), 'OT_S81C_TILE_PAIR': ('1',), 'OT_S81C_TILE_CORE': ('1',),
    'OT_SVC_SRLO': ('2', '7'),                                                               # how many of the SRL stages sit at the core
    'OT_SVC_PBRA': tuple(str(n) for n in range(3, 11)),                                      # early P buffer addresses: the values built
    'OT_SVC_PBWA': ('2', '3', '6', '7', '9', '10', '11'),
    'OT_SVC_PVQ_HEAD': ('1',), 'OT_SVC_WQ_NE': ('1',),
}
SVC_STAGES = 0
# RD-SVC-LO-RS (rtl OT_RD_SLICE + OT_SVC_DN_SL = N of the dn q / hw streams, OT_SVC_RO_SL = K of the P.V return tree; 1 =
# as built).  q words leave the host endpoint >= N apart; P beats are paced 2 N apart (2 K when only the return tree is
# sliced), so the fold root's PV frame words are further apart; P.V drain words are exactly K apart.  The added P-frame
# dates are computed from the RTL pacing, not yet calibrated by a 16-slice bench run.
SVC_DN_N = SVC_RO_N = 1
def set_link_slicing(dn=1, ro=1):
    global SVC_DN_N, SVC_RO_N
    dn, ro = int(dn or 1), int(ro or 1)
    if not (1 <= dn <= 8 and 1 <= ro <= 8):
        raise ValueError(f'link slicing N = {dn} / {ro}: 1 (as built) .. 8')
    if dn > 1 and ro > dn:
        raise ValueError(f'return tree N {ro} > dn N {dn}: the P path paces at 2 x dn N (SVC_PPER), too fast for the return link')
    SVC_DN_N, SVC_RO_N = dn, ro
set_link_slicing(os.environ.get('OT_SVC_DN_SL'), os.environ.get('OT_SVC_RO_SL'))
def p_link_extra(nwords, hs):
    """edges added to PIO -> PO: the last PV-frame word arrives this much later (H8 one word a P beat, H16 two), and each
    sliced tree adds N + 2 edges end to end"""
    n = SVC_DN_N if SVC_DN_N > 1 else SVC_RO_N
    if n == 1:
        return 0
    gap, base = (2 * n, 2) if hs == 8 else (n, 1)
    return (gap - base) * (nwords - 1) + (SVC_DN_N + 2 if SVC_DN_N > 1 else 0) + (SVC_RO_N + 2 if SVC_RO_N > 1 else 0)
def gw_dates():
    """SO gather dates -> (GW_ARR, SO_RETIRE, head spacing, last word - first word).  OT_SVC_RO_SL = K > 1: the target reads a
    row every RST = ceil(3 K / 4) cycles and dsdv_sm_gw sends a beat's 3 words K apart (the return link takes one per K)"""
    k = SVC_RO_N
    if k == 1:
        return GW_ARR, SO_RETIRE, GW_SP, 31
    rst = (3 * k + 3) // 4
    return GW_ARR + 3 * (rst - 1), SO_RETIRE + 31 * (rst - 1), max(GW_SP, 32 * rst), 28 * rst + 2 * k + 1
def pv_span(npv):
    """edges from the first to the last P.V word of a drain"""
    return (npv - 1) * SVC_RO_N
def stage_extra(on):
    """-> added edges per date of set `on` against set 1"""
    if on != 2:
        return {}
    x = STAGE_T291
    return dict(KPV=x['PVQ_WR'] + x['MERGE_PR'], W_SLACK=x['LANDX'], ROWS_SLACK=x['LANDX'], SEL_SCAN=x['LANDX'])
def stage_moves(s=STAGE_SET):
    """-> added edges per date against the closing_allq engine without stages (SETAP_D / PTAP_D included, set_tap_dates not used)"""
    eng = s['SRX'] + 2 + s['XSX'] + s['EIX']
    pio = eng + s['LSX'] + s['SETAP_D'] + 4 * (s['SRL'] - 2) + s['PBX']
    return dict(PIO=pio + pio % 2,                       # the p feed keeps its II = 2 slot (native RT2 load calendar)
                P_ARR=s['LSX'] + s['PTAP_D'] + s['MWX'], KPV=eng + s['PVX'],
                SOT_W_LAT=2 * (s['SRL'] - 2), SO_LAT=2 * (s['SRL'] - 2), SE_LAT=4 * (s['SRL'] - 2), DEN_LAT0=2 * (s['SRL'] - 2),   # measured, SRL 2 / 3 / 16: e +4, den +6, o +2 a stage
                # WTX moves the whole target in time (configuration, operation, rows), so the gather words arrive WTX later but the
                # booked retire inside the target stays; TGX lies behind the banks and moves both (bench SVC-RTL-WLME, 12-24)
                GW_ARR=s['WTX'] + s['TGX'], SO_RETIRE=s['TGX'], SO_WT=s['WTX'],
                SEL_SCAN=s['SELX'], ROWS_SLACK=s['MWX'], W_SLACK=s['MWX'])
def copy_form_fault(have):
    """-> why the stage lines / load copies of a define list are not a form that was run, or None.  No SRXA = one line with equal taps"""
    v = {k[7:]: int(str(have[k]), 0) for k in COPY_KEYS if k in have}
    if not v:
        return None
    line, cc = tuple(v.get(k, 0) for k in ('SRXA', 'SRXB', 'SRXO')), tuple(v.get(k) for k in ('CC_W', 'CC_MASK'))
    if line in SVC_COPY_FORMS and (cc in SVC_COPY_FORMS[line] and v.get('CORE_COPY') == 1 or cc == (None, None) and 'CORE_COPY' not in v):
        return None
    return 'stage lines / load copies not run in this combination: ' + ', '.join(f'{k}={have[k]}' for k in COPY_KEYS if k in have)
def set_stage_dates(on):
    """apply the moves of set 1 (T29) or 2 (T29.1), or remove them (0); idempotent.  PIO / KPV sit in the service timing profile"""
    global SVC_STAGES
    on = int(on)
    if on not in (0, 1, 2):
        raise ValueError('svc stages: 0 (as built), 1 (the frozen set) or 2 (the frozen set with the T29.1 stages)')
    if on and (SVC_SETAP_D or SVC_PTAP_D):
        raise ValueError('svc stages: SETAP_D / PTAP_D belong to the set, do not give them separately')
    have, want = ({k: bool(n) * v + stage_extra(n).get(k, 0) for k, v in stage_moves().items()} for n in (SVC_STAGES, on))
    for k in want:
        if k not in ('PIO', 'KPV'):
            globals()[k] += want[k] - have[k]
    SVC_STAGES = on
# SVC-CORES (SVC-RTL 12-25): the hard softmax and merge cores have pin registers their source does not (svc_core_cycles.py, from the core
# list of the bound plan).  Softmax cores: the e rows pass three of them (sml, smr, sml), the o rows one, the denominator follows 5 edges
# later still; merge core: the P.V words, so the drain waits.  OT_SVC_PVQ_WR stages in front of the P.V buffer delay the drain as well.
# All 0 (as built from source) without a bound plan.
SVC_CORES = (0, 0)
PIO_CORE = KPV_CORE = 0
def set_core_dates(sm, merge, pvq_wr=0):
    """apply the dates of cores with sm / merge extra register cycles and of pvq_wr buffer stages; idempotent (relative to what is applied)"""
    global SVC_CORES, PIO_CORE, KPV_CORE, SE_LAT, DEN_LAT0, SO_LAT, SOT_W_LAT
    if sm not in (0, 2) or merge not in (0, 2):
        raise ValueError(f'service cores with {sm} / {merge} extra cycles have no measured dates (0 or 2)')
    if pvq_wr not in range(5):
        raise ValueError(f'OT_SVC_PVQ_WR {pvq_wr} has no dates (0..4)')
    d = sm - SVC_CORES[0]
    SE_LAT += 3 * d; DEN_LAT0 += 5 * d // 2; SO_LAT += d; SOT_W_LAT += d
    SVC_CORES, PIO_CORE, KPV_CORE = (sm, merge), 3 * sm, merge + pvq_wr
def stages_of_defines(defines):
    """0 = no stage define, 1 = exactly the frozen set, 2 = exactly the frozen set and the T29.1 stages; anything else is refused by
    name: a partial set, a set value without dates, and next to a set any service switch SVC_SWITCHES does not know"""
    given = {}
    for k, _, v in (str(d).partition('=') for d in defines):
        given.setdefault(k, []).append(v or '1')
    have = {k: v[-1] for k, v in given.items()}
    svc = {k: v for k, v in have.items() if k.startswith(('OT_SVC_', 'OT_S81C_TILE_'))}
    names, extra = ({'OT_SVC_' + k: str(v) for k, v in x.items()} for x in (STAGE_SET, STAGE_T291))
    twice = [f'{k}={" / ".join(given[k])}' for k in sorted(svc) if len(set(given[k])) > 1]
    if twice:
        raise ValueError('svc stages: given twice with different values: ' + ', '.join(twice))
    old = {'OT_SVC_SRX', 'OT_SVC_SETAP_D', 'OT_SVC_PTAP_D'}      # existed before the set and keep their own dates
    scan = sorted(k for k in svc if k.startswith('OT_SVC_SCANX'))
    if scan:
        raise ValueError('svc stages: no dates for the select-scan stages: ' + ', '.join(scan))
    if not svc.keys() & (names.keys() - old | extra.keys() - set(DATE_NEUTRAL)):
        # the date-neutral pair may stand without any stage set, but only both and only with the values that were run
        if svc.keys() & set(DATE_NEUTRAL):
            bad = [f'{k}={svc.get(k, "missing")} (set: {extra[k]})' for k in DATE_NEUTRAL if svc.get(k) != extra[k]]
            if bad:
                raise ValueError('svc stages: not the T29.1 stages: ' + ', '.join(bad))
        return 0
    bad = [f'{k}={svc.get(k, "missing")} (set: {v})' for k, v in names.items() if svc.get(k) != v]
    if bad:
        raise ValueError('svc stages: not the frozen common set: ' + ', '.join(bad))
    two = bool(svc.keys() & extra.keys())
    bad = [f'{k}={svc.get(k, "missing")} (set: {v})' for k, v in extra.items() if svc.get(k) != v] if two else []
    if bad:
        raise ValueError('svc stages: not the T29.1 stages: ' + ', '.join(bad))
    rest = {k: v for k, v in svc.items() if k not in names and k not in extra}
    bad = [f'{k}={v}' for k, v in sorted(rest.items()) if k not in COPY_KEYS and v not in SVC_SWITCHES.get(k, ())]
    if bad:
        raise ValueError('svc stages: no dates known for ' + ', '.join(bad))
    bad = [f'{k} without {n}' for k, n in SWITCH_NEEDS.items() if k in svc and n not in svc]
    if bad:
        raise ValueError('svc stages: run only with the stage it belongs to: ' + ', '.join(bad))
    if why := copy_form_fault(svc):
        raise ValueError('svc stages: ' + why)
    return 1 + two
# S10-SVC UATT-LOOP (12-02) attention loop relief (rtl `OT_SVC_ATT_LOOPX, dsdv_svc_att).  L1: the P-feed enable is issued LX_PE_N
# cycles ahead and relayed, so the GO word needs PO >= LX_PE_N + 1 (rtl fault 31).  L5 / L6 / L1 / L2 move no date.  Off by
# default (SVC_LX_PE_N = 0: no rule).  Env OT_SVC_ATT_LOOPX=1 (OT_SVC_LX_PE_N, default 3) or lower_svc --svc-loopx.
SVC_LX_PE_N = 0
def set_loopx(pe_n):
    """pe_n = the rtl LX_PE_N of a LOOPX build, 0 = LOOPX off"""
    global SVC_LX_PE_N
    if int(pe_n) != 0 and int(pe_n) < 2:
        raise ValueError('OT_SVC_LX_PE_N must be >= 2')
    SVC_LX_PE_N = int(pe_n)
def check_loopx_po(po):
    if SVC_LX_PE_N and po < SVC_LX_PE_N + 1:
        raise ValueError(f'LOOPX: GO PO {po} < PE_N + 1 = {SVC_LX_PE_N + 1}')
    return po
set_loopx(int(os.environ.get('OT_SVC_LX_PE_N', '3')) if os.environ.get('OT_SVC_ATT_LOOPX', '0') == '1' else 0)
LT_MAX = 6                   # ot_s81_su_smq row 0 [128 +: 3]: the softmax root (su_smr) is built for levels 0 to 6; T 640 = 40 vectors = 6
def tree_level(nv):
    """level of the softmax adder tree that sums nv vectors"""
    lt = max(0, (int(nv) - 1).bit_length())
    if lt > LT_MAX:
        raise ValueError(f'softmax: {nv} vectors need tree level {lt}, the root is built for 0 to {LT_MAX}')
    return lt
# Profiles select compiler dates, never arithmetic. The closing profile is
# calibrated on the complete H16/D512/T128 ALLQ+SMT service programme.
SERVICE_TIMING = {
    'legacy_fg3': dict(pio=285, kpv=55, engine_profile='legacy_fg3'),
    'closing_allq': dict(pio=297, kpv=78, engine_profile='closing'),
    # S81-A1 (S81-ARCH-RTL-2 11-11): the svc_rs engine built with -DOT_SVC_SRX=7 (ot_hdc_v41x_attn_s / ot_s81_svc_attn_s
    # SRX 7: 7 relay stages on every tile input).  A job's scores land 7 edges later and its P.V 14 (bench
    # svc_srx_lockstep.py: values bit-identical; back-to-back jobs also slip, +44 edges over 10 jobs), so the dates move: PIO +7 (the SM e rows follow the
    # scores), and KPV +7 on top of PO (which already follows PIO): P.V drain +14 a pass.  Same arithmetic, new dates.
    'legacy_fg3_srx7': dict(pio=285 + 7, kpv=55 + 7, engine_profile='legacy_fg3', srx=7),
    'closing_allq_srx7': dict(pio=297 + 7, kpv=78 + 7, engine_profile='closing', srx=7),
    # S81-SVC-J9 (11-23): -DOT_SVC_SRX=7 with -DOT_SVC_ENG_XS (two kept engine stages in ot_s81_svc_attn_s: tile input and
    # tile output) and the static H8 RT2 load calendar -DOT_SVC_NATIVE_RT2_CALENDAR (die-wide with the row; without it the
    # H8 RT2 load order is timing-dependent and every shifted hcore arm is data-unequal, the as-built reference included).
    # n = 7 + 2: scores +9; the calendar puts the p feed on its next II=2 slot, +10; P.V +19 (svc_srx_lockstep.py --hcore
    # --rt2-calendar --eng-xs: data-equal at exactly those shifts, mutants caught).  So PIO +10 (P after the SM e rows, on
    # the slot), KPV +9 on top of PO.
    'closing_allq_srx7_xs': dict(pio=297 + 10, kpv=78 + 9, engine_profile='closing', srx=7, eng_xs=2),
    # SVC-STAGES (SVC-RTL 12-24): the frozen common stage set, needs set_stage_dates(1).
    'closing_allq_stages1': dict(pio=297 + stage_moves()['PIO'], kpv=78 + stage_moves()['KPV'], engine_profile='closing',
                                 srx=STAGE_SET['SRX'], eng_xs=2, stages=1),
    # T29.1 (SVC-RTL 12-26): the frozen set with the later P.V, needs set_stage_dates(2)
    'closing_allq_stages2': dict(pio=297 + stage_moves()['PIO'], kpv=78 + stage_moves()['KPV'] + stage_extra(2)['KPV'],
                                 engine_profile='closing', srx=STAGE_SET['SRX'], eng_xs=2, stages=2),
}

# TOK-DS-CMP (10-26): compressed-row (DSA) layers -- 128 window rows + the indexer's nsel selected compressed rows,
# T = 128 + nsel <= 640 (dsdv_svc_att TR 640 landing rows, WIN_LOAD fault 7 above wcount 128 / nsel 512, pbuf 40 e rows,
# PFIFO 512 p words).  Selected-row ids are the golden's compressed-cache positions g (tools/v41_selection_global_ids.py:
# die g[5:4], stack g[7:6]); dsdv_svc_att's SEL_IDS id word is g itself ([3:0] row in block, [5:4] die, [7:6] stack,
# [8] PC, [20:9] 16-row block).  Rows of this die / stack are HELD: each slice reads its tile from its own 2 PCs at
# SB + 9 (g >> 9) (dsdv_svc_att.sv:325-331).  Every other row arrives as ROWS (type 6) words on q, one 512-b word per
# (row, tile pair) because ALLQ needs every row in every tile (dsdv_svc_att.sv:381-382, 466-476).
DIE_ID = 0                   # bench die position (run_svc_bench.sh -GDIE_ID=0)
NSEL_MAX, TR = 512, 640
ROWS_SLACK = 64              # last ROWS / SEL word on q -> GO (dn-tree hops <= 4 x 5 edges + landing)
SEL_SCAN = 512 + 200         # SEL_IDS start -> GO: the scanner walks one id an edge (512 ids) + held-row HBM fetch
ROWS_PRODUCER_GAP = ('ROWS words (selected rows another die / stack holds) reach the entry q pins as the rank\'s '
                     'attn.rows_allgather result; that cross-die transport (xs fork / end-slice lep) is not lowered, so '
                     'the bench drives them at the compiled q cycles (producer gap, the attention arithmetic is on-die)')
SEL_PRODUCER_GAP = ('SEL_IDS words: on the 877 die dsdv_bk_sel_vmtx -> dsdv_bk_selids -> seq_host dsdv_sh_selr -> '
                    'dsdv_svc_selq build them from the bk_sel egress; attn.idx.topk_* lowering does not yet emit that '
                    'path, so the bench drives the fixture attn.idx.topk_final ids at the compiled q cycles')


def pio_for(base, T):
    """P injection start for a T-row job: the T128 closing value + the extra score beats (T / 4 one an edge) + 4 edges
    per extra SE e row (nv = ceil(T / 16)) + a 32-edge margin (T > 128).  UNCALIBRATED beyond T128 until a bench run
    measures the SM e-row edges (results in the TOK-DS-CMP bench receipt)."""
    if T == 128:
        return base
    nv = -(-T // 16)
    return base + -(-(T - 128) // 4) + 4 * (nv - 8) + 32


W_SLACK = 560                # WIN_LOAD -> GO without a bound plan (<= 56 edges a round assumed); a bound plan: svc_window_wait.py
Q_ARM = 4                    # j pin -> first q header (job pin flop + table push, ot_s81_svc_job.sv:31-32, 91-92)
JD_LAT = 1                   # last P.V word at the pv pin -> jd done pulse (SVC-PV3 logs: end = pv_last + 1)
JD_NOPV = -6                 # the half without the quarter's P.V: jd done = pv_first - 6 (bench_svc run1, both seeds)

# S81-SVCC-1 (11-08) R5 (COORD 01:58 "R5 FORM"; interface S81-SVCRS-3 02:06 v1 + S81-SVCC-1 ACK): the svc slice head
# width.  16 = today's H16 slice: ONE pass, every path below is the pre-R5 code, byte-identical.  8 = the R5 H8 slice:
# ONE svc job = one landing (CFG / OWN_ROW / WIN_LOAD / SEL_IDS / ROWS / IK_ROW once) + TWO head passes; pass j = global
# heads 8 j .. 8 j + 7 (local head h = g - 8 j); its ATTN_Q is today's ATTN_Q{j} (spec[448] = j = the pass head base,
# same 128 words); the SM / SO head of slice t stays g = tile t, so pass j runs SE / SO only on the 8 slices with
# tile[3] == j (pass 0 = half E u_rsv_08..15 = tiles 0..7, pass 1 = half W u_rsv_00..07 = tiles 8..15).  GO spec[48]
# MORE = 1 on every pass but the last (the job stays open, no done).  Pass j + 1 starts after pass j's P.V drain
# (serial passes, v1: no stream of two passes shares a cycle; overlap is a later, measured step); today's SO
# programme (one SOT, 16 operand frames) follows the last pass.
SVC_H = int(os.environ.get('OT_SVC_H', '16'))
GO_MORE = 48                 # GO spec bit: another pass follows on the same landing (S81-SVCRS-3 interface v1 (3))
H8_P_ROWS = 4                # H8 fold root PV frame: 4 rows a 512-b word (R = TD / H), local head h at bits 16 (8 r + h)
H8_P_WORD_INTERVAL = 2      # H8 fold emits one 512-bit word every two P-beat cycles
H8_P_WORDS_PER_CYCLE = 2    # engine P buffer consumes two words per P-feed step
H8_FEED_INTERVAL = 2        # four H8 loads per DPT8 issue block; fixed cadence prevents bounded-ahead overrun
PASS_GAP = 16                # previous pass's last P.V word -> next pass's ATTN_Q / GO (margin)
# H8 engine / P-path latencies: PLACEHOLDERS = the H16 values until the S81-SVCRS-3 H8 lock-step bench measures
# PIO0 / P_ARR / P_PO_M / KPV / PV_LAT / GW_ARR / SOT_W_LAT at H8 (interface v1: "until then use the H16 values").
H8_CALIBRATED = False
# Explicit opt-in RECORD ONLY for the new native S81 RT2 load calendar. This
# does not select new measured PIO/PVO constants or silently alter emitted GO.
H8_NATIVE_RT2_PROSPECTIVE = os.environ.get('OT_SVC_NATIVE_RT2_CALENDAR', '0') == '1'


def h8_native_rt2_calendar_record(po, go_phase, rows):
    """Prospective clock-derived dates relative to the outer static-program GO edge.

    go_phase is the phase *before* that edge (0=engine load slot, 1=replay).
    Both outer and engine calendars use the same clock/reset. Q launch is
    registered for the next edge; P pushes the existing two-slot skid. Bank/skid
    readiness is checked as a fault by RTL, never used to move these dates.
    No scalar numerical/engine/P-path latency is asserted by this record.
    """
    if go_phase not in (0, 1) or not 1 <= int(rows) <= TR or int(po) < 1:
        raise ValueError('native RT2 calendar needs phase0/1, rows1..640 and PO>=1')
    q_first = 2 + go_phase
    push = int(po) + ((int(po) & 1) ^ (1 ^ go_phase))
    return dict(status='PROSPECTIVE_UNCALIBRATED', h8_calibrated=False,
                build_defines=['OT_SVC_MERGE_H4', 'OT_ATTN_HCORE', 'OT_SVC_H8_REUSE_RT2', 'OT_SVC_NATIVE_RT2_CALENDAR'],
                relative_to='outer static-program GO edge', go_phase=go_phase,
                load_interval=2, engine_load_phase=0, q_launch_phase=1, p_push_phase=1,
                q_launch_cycles=[q_first - 1 + 2*h for h in range(8)],
                q_accept_cycles=[q_first + 2*h for h in range(8)],
                kv_accept_first=2, kv_interval=1, kv_beats=-(-int(rows)//4),
                requested_po=int(po), first_p_push=push, first_p_engine_slot=push+1,
                p_round_up=push-int(po), existing_p_skid_slots=2,
                runtime_ready_driven_issue=False, new_elastic_storage=False,
                emitted_pio_pvo_unchanged=True, requires_full_programme_calibration=True)



def h8_p_feed_lag(npw):
    # Body word j arrives at 2*j from the first word and is read at
    # 2*floor(j/2) from feed start. Static H8 feed cadence matches four loads
    # per eight compute issue cycles and avoids overrunning the bounded lookahead.
    # Transport/first-word offsets remain P_ARR + P_PO_M, separately calibrated.
    if npw <= 0:
        raise ValueError('P frame needs at least one body word')
    return max(H8_P_WORD_INTERVAL * j - H8_FEED_INTERVAL * (j // H8_P_WORDS_PER_CYCLE)
               for j in range(npw))


def pass_heads(j, hs=8):
    return list(range(hs * j, hs * j + hs))

ROLE = {0: 0x01990c, 1: 0x04124d, 2: 0x04110f, 3: 0x040ace, 4: 0x040908, 5: 0x0400e9, 6: 0x01910b, 7: 0x040c4a,
        8: 0x055102, 9: 0x054a43, 10: 0x054900, 11: 0x0540e4, 12: 0x055101, 13: 0x054c65, 14: 0x02d906, 15: 0x02d447}


QF_PRODUCER_GAP = ('the q words reach the entry q pins from u_s_3S (W) / u_s_4S (E) ot_s81sl_xr band bo; the slice send '
                   'programme of the svc q stream (frame header rows + q / own-row payload rows) is not compiled, so a '
                   'cut holding the producer slice cannot be checked for these words (a cut holding the svc entry is '
                   'driven with them)')


SO_INPUT_GAP = dict(
    module='lower_svc SO input programme / all-quarter P.V transpose',
    port='SMJ type 9 kind 5 + SOT type 14 on entry q; output pv_v/pv_d/pv_x',
    missing='Current SMWIRE output is wired internally (SM -> dsdv_sm_so_target -> dsdv_sm_gw -> return tree -> '
            'pv/pv_x); w_* are observation ports. Missing: source-owned all-four-quarter P.V transpose to '
            '32 FP32 operand rows/head, five SO parameter rows (obase, cos lo/hi, sin lo/hi), and '
            'SOT owner/read/retire booking. Job._frames emits SE kind 4 only. Do not replace the missing '
            'on-chip producer with fixture attn.pv or claim SO completion from the raw P.V END.')


SO_ALLQ_GAP = dict(
    module='entry PVSO ingress + on-die half exchange (RTLGAP-SO, ALLQ die)',
    port='entry pv words (E tiles 0..7 / W tiles 8..15) -> per-half transpose -> SMJ kind 5 + 16 operand frames on q',
    missing='G10 cross-die exchange is NOT needed (ALLQ: all 512 dims on this die, bench_allq). Remaining HW: (1) bind '
            'the transposer/serializer (codex/s81-pv-so-assembly-1021 dsdv_pv_so_ingress) at BOTH entries, each for its '
            'half\'s 8 heads; (2) the half exchange XH of the other half\'s 8-head 256-b record halves on existing lanes '
            '(W->E: tq_05_07 dn, fc_07_09 score gather, tr_09_11 return; E->W: tq_11_09, pr_09_07 P-path lane, tr_07_05), '
            '320 records each way, concurrent with the drain; (3) SOT14 booking dates + deferred END. The programme '
            '(so_frames: SMJ kind 5 + 16 operand frames, 534 words; per half 6 + 8 x 33 = 270) is lowered and '
            'bench-proven on the 16 real SM shares with the RTL P.V (bench_so).')


def so_source_contract(die=None):
    """Expose the selected source ABI without claiming an un-emitted programme."""
    paths = ['rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs.sv',
             'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv',
             'rtl/dsrom_sys/s81_dv/sm_target/dsdv_sm_wire.sv',
             'rtl/dsrom_sys/s81_dv/sm_target/dsdv_sm_so_target.sv',
             'tools/s81_dv/sm_target/smwire_cal.py']
    pins = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            for name in paths if (ROOT / name).is_file()}
    return dict(schema='opentallas.s81.svc_so_contract.v1', source_sha256=pins,
                status='INPUT_PROGRAMME_MISSING', output_path=['ot_s81_su_sms', 'dsdv_sm_so_target',
                    'dsdv_sm_gw', 'P.V return tree', 'entry pv_v/pv_d/pv_x'],
                current_frames=['CFG', 'OWN_ROW', 'WIN_LOAD', 'ATTN_Q0', 'ATTN_Q1', 'SMJ(SE4)', 'GO'],
                required_frames=dict(target='SOT14 len2; owner={epoch2,user10,tag8} matches WIN_LOAD',
                    parameters='SMJ9 kind5 start1, len5: obase, cos_lo, cos_hi, sin_lo, sin_hi',
                    operands='SMJ9 operand bit13=1, headmask[29:14], len32 FP32 P.V rows/head'),
                required_sources=['four P.V quarters with transaction identity',
                    'head transpose and SMJ serializer', 'position-owned cos/sin rows',
                    'allocation-owned epoch and booked write/read/retire edges'],
                emitted_so_frames=0, fixture_substitution=False, full_normalize_qualified=False,
                gap=SO_INPUT_GAP)


def tile_of(sid):
    return ROLE[sid] & 15


def hdr(typ, ln, tag, spec=0, pos=777, user=USER, end=False, mask=1):
    """q-frame header word (tb_dsdv_svc_rs.sv hdr(); field decode dsdv_svc_att.sv:125-138)"""
    w = (typ & 15) << 508 | int(end) << 507 | (mask & 15) << 503 | (tag & 255) << 495 | (ln & 4095) << 480
    return w | (pos & ((1 << 21) - 1)) << 459 | (user & 1023) << 449 | (spec & ((1 << 449) - 1))


def cfg_spec(wb=WB, stack=ST, owner=None, tag=0, user=USER, allq=False, die_pos=None, gdx=None, pvd=None):
    """Optional source launch identity, disjoint from legacy CFG bits [32:0]; [54] = ALLQ (RTLGAP-SO, dsdv_svc_att
    -DOT_SVC_ALLQ: allq_r <= q_d[54] on every CFG header).
    die_pos = the die's position 0 .. 3 (id bits g[5:4]): [57] valid, [56:55] position (dsdv_svc_att -DOT_SVC_DIEPOS).  None = not sent:
    such a slice raises fault 25 at the first SEL_IDS frame, and a slice without the define takes position 0's rows on every die.
    gdx (dsdv_svc_att -DOT_SVC_GDX): the 16 start offsets by tile, [59 + 9 tile +: 9], with [58] = 1: the slice loads its offset and sets
    its RT2 load phase.  Only for boot_cfg: a job's own CFG frame may arrive while the previous job still runs, and moving the phase then
    would hit a replay slot.
    pvd (same define, same load): the 16 P.V drain pads by tile, [203 + 9 tile +: 9]; svc_cycles.level() gives them by slice id"""
    if not 0 <= wb < 2**30 or stack not in range(4):
        raise ValueError('CFG window base or stack outside source field')
    spec = wb | (1 << 32) | (stack << 30) | (int(bool(allq)) << 54)
    if die_pos is not None:
        if type(die_pos) is not int or die_pos not in range(4):
            raise ValueError('CFG die position outside 0 .. 3')
        spec |= (1 << 57) | (die_pos << 55)
    if owner is not None:
        if type(owner) is not int or not 0 <= owner < 2**20:
            raise ValueError('SO source owner must be epoch2/user10/tag8')
        if owner & 255 != tag or (owner >> 8) & 1023 != user:
            raise ValueError('Source owner differs from the actual job tag/user')
        spec |= (owner << 33) | (1 << 53)
    if gdx is not None:
        if len(gdx) != 16 or any(type(g) is not int or not 0 <= g < 512 for g in gdx):
            raise ValueError('GDX needs 16 start offsets of 0..511 cycles')
        spec |= (1 << 58) | sum(g << (59 + 9 * t) for t, g in enumerate(gdx))
    if pvd is not None:
        if gdx is None:
            raise ValueError('the P.V pads load only together with the start offsets')
        if len(pvd) != 16 or any(type(g) is not int or not 0 <= g < 512 for g in pvd):
            raise ValueError('PVD needs 16 P.V pads of 0..511 cycles')
        spec |= sum(g << (203 + 9 * t) for t, g in enumerate(pvd))
    return spec


def boot_cfg(gdx, wb=WB, stack=ST, pvd=(0,) * 16):
    """The one CFG frame that loads the start offsets, the P.V pads and the load phase (-DOT_SVC_GDX): once after reset, before the first job, to every slice
    over the q stream.  Both halves of the die need the same parity of (first GO - this frame), else the root node sees a P start rounded on
    one side only."""
    return ('CFG.boot', [hdr(12, 0, 0, spec=cfg_spec(wb=wb, stack=stack, gdx=gdx, pvd=pvd))])


BOOT_SCHEMA = 'opentallas.s81.svc_boot_cfg.v1'


# Finding a wrong tap start (start_offsets).  A start one clock late raises a fault line (SF, UPF, EF) and an entry fault bit, but often in a
# NEIGHBOUR of the faulty slice; scores (TAP) and P words (PLAND) are wrong in all 16 slices.  The fault bit only says that some start is wrong.
# To find the slice, compare the dates in the simulation log with those of the passing run: GO, AGO, PFIRE and PFEED move by the error in exactly
# the faulty slice.  Do not use PV and PVH: their dates move in slices 5 or 11, where the results leave.
# Seen in the joint 16-slice simulation (T29 lanes, even start) with +1 clock in slice 0, 4, 5 or 11; slice 7 the same, run not finished.
# Other slices and -1 were not run.  This needs the simulation log; whether the chip can read these dates out is not known.
def boot_record(res, provisional=False):
    """the boot CFG frame of one bind from its arrival check (svc_cycles.level): {frame: 512-bit hex, the values by slice id and by tile}"""
    v = svc_cycles.level(res, provisional, SVC_RO_N)
    tile = {tile_of(s): f'{s:02d}' for s in range(16)}
    gdx, pvd = ([v[k][tile[t]] for t in range(16)] for k in ('start_offsets', 'pv_pad'))
    (_, (w,)) = boot_cfg(gdx, pvd=pvd)
    rec = dict(schema=BOOT_SCHEMA, bind=res.get('bind'), frame=f'{w:0128x}', gdx_by_tile=gdx, pvd_by_tile=pvd,
               **{k: v[k] for k in ('start_offsets', 'pv_pad', 'pv_lat_add', 'e_minus_w', 'torn', 'provisional')})
    check_boot(rec['frame'], res, provisional)
    return rec


def boot_values(frame):
    """what the slices load from a CFG frame (dsdv_svc_att.sv -DOT_SVC_GDX) -> {slice: (start offset, P.V pad)}"""
    w = int(frame, 16) if isinstance(frame, str) else frame
    if w >> 508 & 15 != 12 or not w >> 58 & 1:
        raise ValueError('svc boot: this frame loads no start offsets (no CFG header, or bit 58 is 0)')
    return {f'{s:02d}': (w >> (59 + 9 * tile_of(s)) & 511, w >> (203 + 9 * tile_of(s)) & 511) for s in range(16)}


def check_boot(frame, res, provisional=False, cycles=None):
    """stop when the frame does not load exactly the values the bind needs.  cycles = the cycles table (dict) the programme was dated with:
    its start offsets have to be the frame's too"""
    have, v = boot_values(frame), svc_cycles.level(res, provisional, SVC_RO_N)
    bad = [f'slice {s}: frame {n} {h}, bind needs {k[s]}' for s in svc_cycles.SIDS
           for n, h, k in zip(('start offset', 'P.V pad'), have[s], (v['start_offsets'], v['pv_pad'])) if h != k[s]]
    if cycles is not None:
        for s in svc_cycles.SIDS:
            p = (cycles.get('paths') or {}).get(s) or {}
            bad += [f'slice {s}: cycles table {k} {p.get(k)}, bind {v["so_paths"][s][k]}' for k in svc_cycles.PATH if p.get(k) != v['so_paths'][s][k]]
    if bad:
        raise ValueError('svc boot: ' + '; '.join(bad))
    return v


def bound_inputs(out, defines, cycles=None, arrival=None, plan=None, bind_plan_sha=None, bind_dir=None, diagnostic=False):
    """what a compile of a placed die needs beyond the nominal lanes -> ctx['svc_cycles'] for lower(), or None.
    cycles = lane cycles table (svc_cycles.py), arrival = res.json of svc_arrival_check.py --go-offset 0 on the same bind.  A die with
    -DOT_SVC_GDX needs both: its slices start with offset 0 until the boot CFG frame has loaded the bind's values, and the frame, the bind
    and the table have to name the same ones.  Writes prog/svc_boot_cfg.json.  A bound die (bind_dir) without the define needs the table too.
    A bind with registers between the halves of a slice needs both, and the arrival check has to count exactly those registers."""
    gdx, out = 'OT_SVC_GDX' in {str(d).partition('=')[0] for d in defines}, Path(out)
    if gdx and (cycles is None or arrival is None):
        why = ('SVC_BOOT_MISSING: the die has start offsets (OT_SVC_GDX); needed: '
               + ' and '.join(n for n, v in (('the lane cycles table (--svc-cycles)', cycles), ('the arrival check of the bind (--svc-arrival)', arrival)) if v is None))
        out.mkdir(parents=True, exist_ok=True)
        (out / 'svc_boot_missing.json').write_text(json.dumps(dict(code='SVC_BOOT_MISSING', why=why, bind=str(bind_dir)), indent=1) + '\n')
        if not diagnostic:
            raise ValueError(why)
    if arrival is not None and not gdx:
        raise ValueError('svc boot: an arrival check is given, but the die has no start offsets (no OT_SVC_GDX)')
    seams = {} if bind_dir is None or diagnostic and cycles is None else svc_cycles.bind_seams(bind_dir)
    if any(map(any, seams.values())) and (cycles is None or arrival is None or not gdx):
        raise ValueError('SVC_SEAMS_UNDATED: slices ' + ', '.join(sorted(seams)) + ' have registers between their halves; the programme has their dates '
                         'only with OT_SVC_GDX, the lane cycles table and the arrival check of this bind')
    if cycles is None:
        if not gdx and bind_dir is not None:                               # the slices' lanes have cycles whether or not they have offsets
            why = ('SVC_CYCLES_MISSING: service programme of a bound die without its lane cycles table: P.V and gather words would be dated for '
                   'nominal lanes, and a gather word beside its date raises no fault; needed: --svc-cycles, the table made with layer_prog/svc_cycles.py '
                   '(tokfunc/compile_layers.sh: OT_SVC_CYCLES)')
            out.mkdir(parents=True, exist_ok=True)
            (out / 'svc_cycles_missing.json').write_text(json.dumps(dict(code='SVC_CYCLES_MISSING', why=why, bind=str(bind_dir)), indent=1) + '\n')
            if not diagnostic:
                raise ValueError(why)
        return None
    raw = hashlib.sha256(Path(plan).read_bytes()).hexdigest()              # bind.py records the plan file as given, maybe a .gz
    if bind_plan_sha not in (svc_cycles.plan_sha(plan), raw):
        raise ValueError(f'svc cycles: the bind was made from plan {bind_plan_sha}, but {plan} is {svc_cycles.plan_sha(plan)}')
    if svc_cycles.load(cycles, plan)['provisional'] and not diagnostic:
        raise ValueError(f'svc cycles table {cycles} is provisional')
    if arrival is not None:
        res = json.loads(Path(arrival).read_text())
        if Path(res.get('bind') or '').resolve() != Path(bind_dir).resolve():
            raise ValueError(f'svc boot: the arrival check is for bind {res.get("bind")}, this compile uses {bind_dir}')
        svc_cycles.check_seams(seams, res)
        rec = boot_record(res, provisional=diagnostic)
        table = json.loads(Path(cycles).read_text())
        check_boot(rec['frame'], res, diagnostic, table)
        svc_cycles.check_p_path(table['adds'], res)
        rec['seams'] = {s: list(v) for s, v in seams.items()}
        rec['check_sha256'] = hashlib.sha256(Path(arrival).read_bytes()).hexdigest()
        (out / 'prog').mkdir(parents=True, exist_ok=True)
        (out / 'prog/svc_boot_cfg.json').write_text(json.dumps(rec, indent=1) + '\n')
    return dict(table=str(cycles), plan=str(plan))


def job_word(nframes, tag):
    """s_j / entry j = {v, arg 24, tag 8}: arg[4:0] = 1 (END source 0), arg[14:7] = q frames (ot_s81_svc_job.sv:91-93)"""
    assert 0 < nframes < 256
    arg = (nframes << 7) | 1
    return arg, (1 << 32) | (arg << 8) | (tag & 255)


def f32bits(x):
    return np.asarray(x, dtype=np.float32).view(np.uint32).astype(np.int64)


def sliding_window_residency(job):
    """An actual source job with no selected rows aliases its already-qualified local window read."""
    if job.compressed or job.meta['kind'] != 'sliding' or job.T != WIN or len(job.sel):
        raise ValueError('selected/compressed rows require their actual cross-die producer')
    if any(n in ('SEL_IDS', 'ROWS') for n, _ in job.frames):
        raise ValueError('sliding-only alias contains selected-row traffic')
    return dict(schema='opentallas.s81.sliding_window_residency.v1', kind=job.meta['kind'],
                window_rows=WIN, selected_rows=0, alias_of='attn.window_load',
                golden_window_and_attended_rows_bit_exact=True,
                existing_frames=[n for n, _ in job.frames], extra_q_words=0, extra_link_beats=0,
                added_rtl_cycles=0,
                qualification='service/window component only; native OWN_ROW producer, resident state and die replay remain separate')


def _half_windows(first, npv):
    return dict(pv_first_half=dict(first), pv_last_half={h: c + pv_span(npv) for h, c in first.items()})


def entry_pv_first(rec, entry):
    """first P.V word of a schedule / pass record at one entry (one cycle for both without a per-plan cycles table)"""
    return rec['pv_first_half'][svc_cycles.ENTRY_HALF[entry]] if 'pv_first_half' in rec else rec['pv_first']


class Job:
    """the layer's svc attention job, built once per (layer, fixtures, tag, mutant)"""
    die_pos = None                                   # the die's position 0 .. 3 for the CFG frame; None = not sent
    window_wait = None
    w_slack = None                                   # WIN_LOAD -> GO; build() sets it from the lanes of the bound plan; None = W_SLACK

    def __init__(self, fx, tag=0, mutant=None, owner_epoch=None, allq=None, timing_profile="legacy_fg3", pio_extra=0,
                 heads=None, so_input_profile="legacy", die_pos=None):
        if so_input_profile not in ('legacy', 'bridge6'):
            raise ValueError('unknown SO input profile')
        self.so_input_profile = so_input_profile
        self.pio_extra = int(pio_extra)
        self.hs = SVC_H if heads is None else int(heads)          # S81-SVCC-1: slice head width (16 = pre-R5)
        if self.hs not in (16, 8):
            raise ValueError(f'svc slice head width {self.hs}: only 16 (H16) and 8 (R5 H8) exist')
        if self.hs != 8 and SERVICE_TIMING.get(timing_profile, {}).get('stages'):
            raise ValueError(f'service timing profile {timing_profile}: the stage dates are proven only for 8-head slices (OT_SVC_H8), not {self.hs}')
        self.npass = H // self.hs
        self.native_rt2_prospective = H8_NATIVE_RT2_PROSPECTIVE
        if self.native_rt2_prospective and self.hs != 8:
            raise ValueError('native S81 RT2 calendar record applies only to H8')
        if self.npass > 1 and not PPATH:
            raise ValueError('the H8 two-pass job needs the on-die P path (PPATH); the legacy host PV frame is H16 only')
        if timing_profile not in SERVICE_TIMING:
            raise ValueError(f'unknown service timing profile {timing_profile!r}')
        self.timing_profile = timing_profile
        self.timing = SERVICE_TIMING[timing_profile]
        if self.timing.get('stages', 0) != SVC_STAGES:       # PIO / KPV of one stage set with the other dates of another
            raise ValueError(f'service timing profile {timing_profile} needs set_stage_dates({self.timing.get("stages", 0)}), active: {SVC_STAGES}')
        import rtl_hdc_v41x_attn_campaign as C
        self.C, V = C, C.V
        fx = Path(fx)
        self.meta = json.loads((fx / 'meta.json').read_text())
        # 'rank' = the fixture's tensor rank, no default: rank r is the die that owns the rows with g[5:4] = r (the native owner RTL binds
        # DIE_ID to RANK, rtl/dsrom_sys/wavefront_parent/native/ot_chip_v41x_die_owner_safe_c8.sv; tools/v41_selection_global_ids.py)
        self.die_pos = die_pos = self.meta['rank'] if die_pos == 'rank' else die_pos
        if die_pos is not None and (type(die_pos) is not int or die_pos not in range(4)):
            raise ValueError(f'die position {die_pos!r}: not 0 .. 3')
        files = json.loads((fx / 'files.json').read_text())
        ops = json.loads((fx / 'ops.json').read_text())

        def ld(rel, info):
            a = np.fromfile(fx / rel, dtype=np.dtype(info['dtype']))
            assert hashlib.sha256((fx / rel).read_bytes()).hexdigest() == info['sha256'], rel
            return a.reshape(info['shape'])

        def op(n):
            return ld(f'ops/{n}.bin', ops[n])
        kind = self.meta['kind']
        self.compressed = kind != 'sliding'
        if self.compressed:
            assert 'indexer' in kind and 'attn.idx.topk_final' in ops and 'attn.rows_allgather' in ops, \
                'compressed layer without an indexer selection (attend-all compressed layers not lowered here)'
        h0, h1 = self.meta['tp_split']['heads'][self.meta['rank']]
        assert h1 - h0 == H
        self.h0 = h0
        pos = int(self.meta['position'])
        self.pos, self.wfirst = pos, pos - (WIN - 1)
        codes = ld('state/kv.window.codes.bin', files['state/kv.window.codes.bin']).astype(np.int64)   # [127, 512]
        e8 = ld('state/kv.window.scale.bin', files['state/kv.window.scale.bin']).astype(np.int64)       # [127, 16]
        own = op('attn.own_row_write')
        oc, os16 = C.fp8_row_codes(own)
        self.codes = np.vstack([codes, oc[None]])
        self.e8 = np.vstack([e8, os16[0::2][None]])                                                   # [128, 16]
        q = op('attn.q_rope')[h0:h1]
        e = op('attn.exp')[h0:h1]
        fmt, codes_all, sc_all = np.zeros(WIN, np.int64), self.codes, np.repeat(self.e8, 2, axis=1)
        self.sel, self.held = np.zeros(0, np.int64), np.zeros(0, bool)
        if self.compressed:
            sel = op('attn.idx.topk_final').astype(np.int64)
            assert 0 < len(sel) <= NSEL_MAX and np.all(np.diff(sel) > 0) and sel.min() >= 0 and sel.max() < 1 << 21, \
                'selection ids outside the SEL_IDS ABI'
            li = self.meta['layer_index']
            ck_all = ld(f'state/kv.ckv{li}.codes.bin', files[f'state/kv.ckv{li}.codes.bin'])
            cs_all = ld(f'state/kv.ckv{li}.scale.bin', files[f'state/kv.ckv{li}.scale.bin'])
            n_state = len(ck_all)
            if sel.max() >= n_state:
                # TOK-DS-7 (10-27): the stored rows entering attention are the state rows + the compressed row this
                # token appends (attn.cmp.row_qdq; same writer/packing as dv_layer_fixtures.state_images, cf.
                # toksim_gl24_attnfix "1,048,575 rows + the row L20 appends this token").  At ratio 1 (L20) the
                # indexer selects that row (id n_state); it is written to the ckv region before the held-row fetch.
                assert sel.max() == n_state and 'attn.cmp.row_qdq' in ops, 'selection beyond the appended row'
                import rtl_v41_fullshape_layer_campaign as LC
                onib, osc = LC.pack_fp4_e4m3(op('attn.cmp.row_qdq')[None])
                ck_all = np.vstack([ck_all, np.asarray(onib).reshape(1, -1).astype(ck_all.dtype)])
                cs_all = np.vstack([cs_all, np.asarray(osc).reshape(1, -1).astype(cs_all.dtype)])
            ck = ck_all[sel].astype(np.int64)
            cs = cs_all[sel].astype(np.int64)
            nib = np.stack([ck & 15, ck >> 4], axis=2).reshape(len(sel), D)      # E2M1 packed low nibble first
            fmt = np.concatenate([fmt, np.ones(len(sel), np.int64)])
            codes_all, sc_all = np.vstack([codes_all, nib]), np.vstack([sc_all, cs])
            self.sel = sel
            self.held = (((sel >> 4) & 3) == (DIE_ID if die_pos is None else die_pos)) & (((sel >> 6) & 3) == ST)
        T = len(fmt)
        assert T <= TR
        self.fmt, self.codes_all, self.sc_all = fmt, codes_all, sc_all
        job = C.Job(q, fmt, codes_all, sc_all, V.to_bf16(e), f'{self.meta["layer"]} svc')
        kvm = job.kvm()
        # anchors: the job's stored rows are the fixture's window (+ gathered) rows; the engine products scaled = the ops
        assert np.array_equal(V.bits(kvm[:WIN]), V.bits(op('attn.window_load'))), 'window rows'
        if self.compressed:
            assert np.array_equal(V.bits(kvm[WIN:]), V.bits(op('attn.gather'))), 'gathered compressed rows'
        assert np.array_equal(V.bits(kvm), V.bits(op('attn.rows_allgather'))), 'attended rows'
        sc, pv = job.expected()
        scale = np.float32(self.meta.get('attn_scale', D ** -0.5))
        self.anchor = dict(
            scores=bool(np.array_equal(V.bits(V.mul(sc, scale)), V.bits(op('attn.scores')[h0:h1]))),
            pv=bool(np.array_equal(V.bits(pv), V.bits(op('attn.pv')[h0:h1]))),
            window=True, q_bf16=bool(np.all((C.u32(q) & 0xFFFF) == 0)))
        assert all(self.anchor.values()), self.anchor
        self.T, self.q, self.p, self.sc, self.pv, self.scale = T, q, V.to_bf16(e), sc, op('attn.pv')[h0:h1], scale
        self.sink = op('attn.sink')  # (den + exp(sink - max)); the raw sink weights are the SMJ row 1
        sw = np.fromfile(fx / 'weights/attn_sink.bin', dtype=np.float32)
        assert files['weights/attn_sink.bin']['rows'] == [h0, h1]
        self.sinkw = sw
        self.tag, self.mutant = tag, mutant
        self.allq = ALLQ if allq is None else bool(allq)
        self.fx = fx
        self.so = self.allq and SMT                    # SOT + SO programme (RTLGAP-SUKV G-NORMALIZE-SO)
        if self.so_input_profile == 'bridge6' and not (self.hs == 16 and self.so):
            raise ValueError('bridge6 requires actual H16 ALLQ SO consumer')
        if owner_epoch is not None and owner_epoch not in range(4):
            raise ValueError('Static allocation epoch outside two bits')
        self.owner = None if owner_epoch is None else (owner_epoch << 18) | (USER << 8) | tag
        # TOK-DS-4 (10-26): attn.idx.newkey -- the IK_ROW frame (type 15) of this position's index key, ONLY on the
        # rank whose key quarter holds it (lower_idx.quarter; L14: rank 3); a frame of THIS job (ot_s81_svc_job gate)
        self.ik, self.t_ik = None, 0
        if self.compressed and 'attn.idx.newkey' in ops and os.environ.get('OT_IDX_IK', '1') == '1':
            import lower_idx
            self.ik = lower_idx.ik_frame(fx, tag, mutant='ik_kb' if mutant == 'ik_kb' else None)
        self.frames = self._frames()

    # ------------------------------------------------------------------ q frames
    def _frames(self):
        if self.npass > 1:
            return self._frames_passes()
        C, T, tag, mut = self.C, self.T, self.tag, self.mutant
        fr = []
        # MUTANT 'allq_off': the ALLQ bit dropped from CFG (only quarter ST drains; the bench expects all 512 dims)
        fr.append(('CFG', [hdr(12, 0, tag, spec=cfg_spec(owner=self.owner, tag=tag, die_pos=self.die_pos,
                                                         allq=self.allq and mut != 'allq_off'))]))
        ow = []
        pos = self.pos - 1 if mut == 'slot' else self.pos             # MUTANT 'slot': wrong OWN_ROW pos field
        ow.append(hdr(3, 16, tag, pos=pos))
        for b in range(16):
            cw = sum(int(self.codes[WIN - 1, 32 * b + x]) << (8 * x) for x in range(32))
            ow.append(cw | int(self.e8[WIN - 1, b]) << 256)
        fr.append(('OWN_ROW', ow))
        nsel = len(self.sel)
        fr.append(('WIN_LOAD', [hdr(2, 0, tag, spec=SB | (WIN << 81) | (nsel << 89) | (self.wfirst << 99),
                                      pos=self.pos if self.owner is not None else 777)]))
        if self.so and mut != 'no_sot':              # MUTANT 'no_sot': the predecessor programme (no SOT, SMT = 1 die)
            fr.append(('SOT', [0, 0, 0]))            # booked by build() from this job's schedule (same 3 words)
        if nsel:
            fr += self._sel_frames()
        qb = C.bf16_bits(self.q)                                                                       # [16, 512]
        for b in range(2):
            ws = [hdr(1, 128, tag, spec=b << 448)]
            for r in range(128):
                h, c = 8 * b + r // 16, r % 16
                ws.append(sum(int(qb[h, 32 * c + k]) << (16 * k) for k in range(32)))
            fr.append((f'ATTN_Q{b}', ws))
        nv = -(-T // 16)
        r0 = (0 & 0x3FFF) | (nv << 64) | (int(f32bits(self.scale)) << 96) | (tree_level(nv) << 128)
        r1 = sum(int(f32bits(self.sinkw[h])) << (32 * h) for h in range(H))
        fr.append(('SMJ', [hdr(9, 2, tag, spec=1 | (4 << 1) | (0x21 << 5)), r0, r1]))
        fr.append(('GO', None))                                                                        # filled by schedule
        pb = C.bf16_bits(self.p)                                                                       # [16, T]
        self.p_bits = pb
        n = -(-T // 2)
        pw = []
        for w in range(n):
            word = 0
            for jj in range(2):
                t = 2 * w + jj
                if t < T:
                    for h in range(H):
                        word |= int(pb[h, t]) << (16 * (jj * H + h))
            pw.append(word)
        assert n <= TR // 2
        self.p_words = [hdr(5, n, tag, pos=0, user=0)] + pw    # the PV frame as the fold root packs it (on-die)
        if not PPATH:
            fr.append(('PV', [hdr(5, n, tag, end=True)] + pw))
        if self.so:
            # SO programme: operand payload = this rank's P.V (FP32 bits, bit-identical to the on-die ALLQ P.V words the
            # same bench checks); on the die these 534 words are the entry PVSO ingress' output (dsdv_pv_so_ingress)
            cos, sin = rope_cs_u32(self.fx)
            pvu = np.asarray(self.pv, np.float32).view(np.uint32)
            self.so_pv_u32 = pvu
            # heads interleaved E (0..7) / W (8..15): both halves' last o rows land at the end of the programme, so
            # neither entry's done (booked retires) can precede the job's last q frame (ot_s81_svc_job: a done
            # before the job's q frames passed is a fault -- measured bench_sot cal run, E done 2962 < last q 3001)
            fr += so_frames(tag, cos, sin, pvu, mutant='hm_shift' if mut == 'so_hm_shift' else None,
                            order=(list(range(H)) if getattr(self, 'so_input_profile', 'legacy') == 'bridge6' else SO_ORDER))
        if self.ik is not None:                       # TOK-DS-4: last frame, placed at >= attn.idx.newkey start
            fr.append(('IK_ROW', list(self.ik)))
        return fr

    # ------------------------------------------------------------------ R5 H8: one landing + two head passes
    def _frames_passes(self):
        """S81-SVCC-1: the H8 slice's job = one landing + two SE / P.V passes + ONE SO programme.
        Landing once: CFG, OWN_ROW, WIN_LOAD, SOT (SMT; today's booking of all 16 heads), SEL_IDS, ROWS.  Pass j: ATTN_Q{j}
        (today's words, spec[448] = j = head base), SMJ{.j} (SE kind 4, today's 3 words: row 1 keeps all 16 sinks at
        [32 g +: 32], slice t reads g = t; slices with tile[3] != j ignore it), GO{.j} (MORE = 1 but on the last pass).
        Then today's SO programme (SMJ_SO + 16 operand frames, E / W interleaved, same words) after the last pass's P.V
        drain: each slice's SM holds its SE den from its own pass (slice t's SM runs only in pass t // 8), both entries'
        done wait for their booked retires after the job's last q frame (the H16 rule, ot_s81_svc_job done-before-q
        fault), and no SO gather word shares the return lane with a P.V drain.  Pass j > 0 frames carry the suffix '.j'.
        Compiler mutants (the lock-step bench must catch each): 'hb_swap' ATTN_Q spec[448] of the two passes exchanged;
        'pass_drop' every pass-1 frame dropped (the job's frame count with it); 'pass_swap' pass 1 issued first;
        'more_off' GO MORE = 0 on pass 0 (the job closes after pass 0)."""
        C, T, tag, mut = self.C, self.T, self.tag, self.mutant
        fr = []
        self.fpass = {}
        fr.append(('CFG', [hdr(12, 0, tag, spec=cfg_spec(owner=self.owner, tag=tag, die_pos=self.die_pos,
                                                         allq=self.allq and mut != 'allq_off'))]))
        ow = []
        pos = self.pos - 1 if mut == 'slot' else self.pos
        ow.append(hdr(3, 16, tag, pos=pos))
        for b in range(16):
            cw = sum(int(self.codes[WIN - 1, 32 * b + x]) << (8 * x) for x in range(32))
            ow.append(cw | int(self.e8[WIN - 1, b]) << 256)
        fr.append(('OWN_ROW', ow))
        nsel = len(self.sel)
        fr.append(('WIN_LOAD', [hdr(2, 0, tag, spec=SB | (WIN << 81) | (nsel << 89) | (self.wfirst << 99),
                                      pos=self.pos if self.owner is not None else 777)]))
        if self.so and mut != 'no_sot':
            fr.append(('SOT', [0, 0, 0]))            # booked by finish() from this job's schedule (today's booking)
        if nsel:
            fr += self._sel_frames()
        qb = C.bf16_bits(self.q)                                                                       # [16, 512]
        nv = -(-T // 16)
        r0 = (0 & 0x3FFF) | (nv << 64) | (int(f32bits(self.scale)) << 96) | (tree_level(nv) << 128)
        r1 = sum(int(f32bits(self.sinkw[h])) << (32 * h) for h in range(H))
        pb = C.bf16_bits(self.p)                                                                       # [16, T]
        self.p_bits = pb
        # H16 reference frame (the fold root of an H16 slice; kept for the lock-step comparison)
        n = -(-T // 2)
        pw = []
        for w in range(n):
            word = 0
            for jj in range(2):
                t = 2 * w + jj
                if t < T:
                    for h in range(H):
                        word |= int(pb[h, t]) << (16 * (jj * H + h))
            pw.append(word)
        self.p_words = [hdr(5, n, tag, pos=0, user=0)] + pw
        self.p_words_pass = []
        npw = -(-T // H8_P_ROWS)
        assert npw <= TR // H8_P_ROWS
        for j in range(self.npass):
            hb = self.hs * j
            ws = []
            for w in range(npw):
                word = 0
                for r in range(H8_P_ROWS):
                    t = H8_P_ROWS * w + r
                    if t < T:
                        for h in range(self.hs):
                            word |= int(pb[hb + h, t]) << (16 * (self.hs * r + h))
                ws.append(word)
            self.p_words_pass.append([hdr(5, npw, tag, pos=0, user=0)] + ws)
        order = list(range(self.npass))
        if mut == 'pass_swap':
            order = order[::-1]
        if mut == 'pass_drop':
            order = order[:1]
        for k, j in enumerate(order):
            sfx = '' if k == 0 else f'.{k}'
            pf = []
            b = (1 - j) if mut == 'hb_swap' else j
            ws = [hdr(1, 128, tag, spec=b << 448)]
            for r in range(128):
                h, c = 8 * j + r // 16, r % 16
                ws.append(sum(int(qb[h, 32 * c + x]) << (16 * x) for x in range(32)))
            pf.append((f'ATTN_Q{j}', ws))
            pf.append(('SMJ' + sfx, [hdr(9, 2, tag, spec=1 | (4 << 1) | (0x21 << 5)), r0, r1]))
            pf.append(('GO' + sfx, None))
            for nm, _ in pf:
                self.fpass[nm] = (k, j)
            fr += pf
        if self.so:
            cos, sin = rope_cs_u32(self.fx)
            pvu = np.asarray(self.pv, np.float32).view(np.uint32)
            self.so_pv_u32 = pvu
            fr += so_frames(tag, cos, sin, pvu, mutant='hm_shift' if mut == 'so_hm_shift' else None, order=(list(range(H)) if getattr(self, 'so_input_profile', 'legacy') == 'bridge6' else SO_ORDER))
        if self.ik is not None:
            fr.append(('IK_ROW', list(self.ik)))
        return fr

    # ------------------------------------------------------------------ compressed rows: SEL_IDS + ROWS frames
    def tile_row(self, r, t):
        """144-b tile row {E4M3 scale hi 8, lo 8, E2M1 nibbles 128} of attended row r (= rowword FP4 l[143:0],
        rtl_hdc_v41x_attn_campaign.row_word group word without the fmt bit)"""
        c, s = self.codes_all[r], self.sc_all[r]
        return sum((int(c[32 * t + x]) & 15) << (4 * x) for x in range(32)) | int(s[2 * t]) << 128 | int(s[2 * t + 1]) << 136

    def _sel_frames(self):
        """SEL_IDS (type 7: header [9:0] first rank, [19:10] count; 16 x 32-b ids a word) and one ROWS frame (type 6:
        word = {scales 2 x 16 at [290 +: 32], nibbles 2 x 128 at [34 +: 256], pair [33:31], rank [9:0]}) for every
        (non-held row, tile pair).  MUTANT 'sel_id': the first held id -> its block neighbour g ^ 1 (wrong HBM row
        gathered); 'rows_pair': every ROWS word's pair field p -> p ^ 1 (rows land in the wrong tiles)."""
        tag, mut, n = self.tag, self.mutant, len(self.sel)
        ids = [int(g) for g in self.sel]
        if mut == 'sel_id':
            k = int(np.flatnonzero(self.held)[0])
            ids[k] ^= 1
        nw = -(-n // 16)
        sw = [hdr(7, nw, tag, spec=0 | (n << 10))]
        for w in range(nw):
            sw.append(sum(ids[16 * w + i] << (32 * i) for i in range(min(16, n - 16 * w))))
        fr = [('SEL_IDS', sw)]
        rw = []
        for k in np.flatnonzero(~self.held):
            r = WIN + int(k)
            for p in range(8):
                lo, hi = self.tile_row(r, 2 * p), self.tile_row(r, 2 * p + 1)
                pf = p ^ 1 if mut == 'rows_pair' else p
                rw.append(int(k) | pf << 31 | (lo & ((1 << 128) - 1)) << 34 | (hi & ((1 << 128) - 1)) << 162 |
                          (lo >> 128) << 290 | (hi >> 128) << 306)
        if rw:
            assert len(rw) < 4096
            fr.append(('ROWS', [hdr(6, len(rw), tag)] + rw))
        return fr

    def _scan_go(self, at, words):
        """earliest GO after the id scan by the lanes of the bound plan (svc_window_wait.py); 0 without them"""
        from svc_window_wait import scan_wait, scanned
        w = self.window_wait or {}
        return at['WIN_LOAD'] + scan_wait(w, w['need'], scanned(at, words)) if w.get('selected') and 'need' in w else 0

    # ------------------------------------------------------------------ static schedule (cycles at the entry q pins)
    cycles = None                # svc_cycles.load() record of the bound plan's lane cycles; None = nominal lanes

    def _cyc(self, name):
        return svc_cycles.add(self.cycles, name)

    def _pv_first(self, nominal):
        """{half: cycle of the first P.V word at that half's entry}"""
        return svc_cycles.half_first(self.cycles, nominal + (SVC_RO_N + 2 if SVC_RO_N > 1 else 0))

    def schedule(self, t_q0, t_q, t_exp, j_age_w, j_age_e):
        """t_q0: the CFG word's cycle (own row ready), t_q: q_rope done, t_exp: P (exp) ready -- all at the q pins.
        Returns {frame: first word cycle} and the job's derived cycles."""
        T = self.T
        if self.timing_profile.startswith('closing_allq') and not ((T == 128 or self.compressed) and self.allq and self.so and PPATH):
            raise ValueError('closing_allq timing requires the H16/D512 ALLQ+SMT on-die-P programme (T128, or T128+nsel '
                             'compressed with the T-scaled PIO)')
        if self.npass > 1:
            return self._schedule_passes(t_q0, t_q, t_exp, j_age_w, j_age_e)
        n = -(-T // 2)
        t = t_q0
        at, words, fw = {}, [], {}
        go_min = None
        for name, ws in self.frames:
            if name.startswith('ATTN_Q') and name.endswith('0'):
                t = max(t, t_q)
            if name == 'GO':
                go = max(t, go_min)
                pio = 0
                if PPATH:
                    # on-die P: PIO after the SM's last e row (measured), the PV frame reaches the owners P_ARR after
                    # PIO, one word a cycle.  MUTANT 'pio_early': the GO frame's PIO PIO_EARLY cycles early, PO / PVO
                    # unchanged (the first P beats find no e row in pbuf: sticky slice fault)
                    pio = pio_for(self.timing["pio"], T) + self.pio_extra + PIO_TAP + PIO_CORE + self._cyc('PIO')
                    pvs = pio
                    po = pio + P_ARR + self._cyc('P_ARR') + -(-n // 2) + P_PO_M + p_link_extra(n + 1, 16)
                    if self.mutant == 'pio_early':
                        pio -= PIO_EARLY
                else:
                    pvs = max(-(-5 * T // 4) + PVS0, t_exp - go)
                    po = pvs + -(-n // 2) + -(-n // 250) + 4
                check_loopx_po(po)
                pvo = po + 8 * -(-T // 32) + self.timing["kpv"] + KPV_CORE
                ws = [hdr(13, 0, self.tag, spec=(po & 0xFFFF) | ((pvo & 0xFFFF) << 16) | ((pio & 0xFFFF) << 32))]
                self.pio = pio
                t = go
                self.go, self.pvs, self.po, self.pvo = go, pvs, po, pvo
            if name == 'PV':
                t = self.go + self.pvs + (40 if self.mutant == 'late' else 0)   # MUTANT 'late': PV frame 40 edges late
            if name == 'SMJ_SO':                       # after the last P.V word (both entries) + SO_GAP
                t = max(t, max(self._pv_first(self.go + self.pvo + PV_LAT).values()) + pv_span(2 * NPVQ if self.allq else NPVQ) + SO_GAP)
            if name.startswith('SMJ_OP') and not any(k.startswith('SMJ_OP') for k in at):   # first operand frame:
                t = max(t, at['SMJ_SO'] + (6 if getattr(self, 'so_input_profile', 'legacy') == 'bridge6' else 6 + SO_CS_LEAD - 1))
            if name == 'IK_ROW':
                t = max(t, self.t_ik)
            at[name] = t
            fw[name] = [(t + k * SVC_DN_N, w) for k, w in enumerate(ws)]
            words.extend(fw[name])
            if name == 'WIN_LOAD':
                go_min = t + (W_SLACK if self.w_slack is None else self.w_slack)
            if name == 'SEL_IDS':
                go_min = max(go_min, t + SEL_SCAN, self._scan_go(at, len(ws)))
            if name in ('SEL_IDS', 'ROWS'):
                go_min = max(go_min, t + 1 + (len(ws) - 1) * SVC_DN_N + ROWS_SLACK)
            t += 1 + (len(ws) - 1) * SVC_DN_N + SVC_DN_N - 1
        j_pin = t_q0 - Q_ARM
        s_j = j_pin - max(j_age_w, j_age_e)
        first = self._pv_first(self.go + self.pvo + PV_LAT)
        npv = 2 * NPVQ if self.allq else NPVQ           # ALLQ: 8 tiles a half, both entries in parallel
        half = _half_windows(first, npv) if self.cycles else {}
        pv_first, last_first = min(first.values()), max(first.values())
        return dict(at=at, words=words, frame_words=fw, s_j=s_j, j_w=s_j + j_age_w, j_e=s_j + j_age_e, go=self.go, pvs=self.pvs,
                    po=self.po, pvo=self.pvo, pv_first=pv_first, pv_last=last_first + pv_span(npv), npv=npv, allq=self.allq,
                    done=last_first + pv_span(npv) + JD_LAT, done_nopv=pv_first + JD_NOPV, nframes=len(self.frames), **half)

    def pass_go(self, k, go):
        """GO word + derived cycles of pass k (H8).  P: PIO as H16 (PLACEHOLDER until the H8 bench); the fold root PV
        frame is npw = ceil(T / 4) words. The actual H8 fold emits one word every two cycles while the engine reads
        two words every two cycles, so start after the largest arrival-minus-consumption offset (32 edges for T128),
        not the old zero-lag placeholder. P_ARR and engine KPV still need end-to-end H8 calibration.
        P.V: 8 ceil(T / 32) feed steps + KPV as H16; MORE = 1 but on the last pass."""
        T = self.T
        npw = -(-T // H8_P_ROWS)
        pio = pio_for(self.timing["pio"], T) + self.pio_extra + PIO_TAP + PIO_CORE + self._cyc('PIO')
        pvs = pio
        lag = h8_p_feed_lag(npw)
        po = check_loopx_po(pio + P_ARR + self._cyc('P_ARR') + lag + P_PO_M + p_link_extra(npw + 1, 8))
        if self.mutant == 'pio_early':
            pio -= PIO_EARLY
        pvo = po + 8 * -(-T // 32) + self.timing["kpv"] + KPV_CORE
        more = int(k < self.npass - 1 and not (self.mutant == 'more_off' and k == 0) and
                   not (self.mutant == 'pass_drop'))
        w = hdr(13, 0, self.tag, spec=(po & 0xFFFF) | ((pvo & 0xFFFF) << 16) | ((pio & 0xFFFF) << 32) | (more << GO_MORE))
        npv = 2 * NPVQ if self.allq else NPVQ
        first = self._pv_first(go + pvo + PV_LAT)
        rec = dict(k=k, go=go, pio=pio, pvs=pvs, po=po, pvo=pvo, npw=npw, more=more, pv_first=min(first.values()),
                   pv_last=max(first.values()) + pv_span(npv), npv=npv, feed_interval=H8_FEED_INTERVAL)
        if self.cycles:
            rec.update(_half_windows(first, npv))
        if getattr(self, 'native_rt2_prospective', False):
            rec['native_rt2_calendar'] = [h8_native_rt2_calendar_record(po, phase, T) for phase in (0, 1)]
        return w, rec

    def _schedule_passes(self, t_q0, t_q, t_exp, j_age_w, j_age_e):
        """S81-SVCC-1: the static schedule of the H8 job.  Pass 0 = today's rules (GO >= WIN_LOAD + W_SLACK, SEL / ROWS
        minima, ATTN_Q0 after q_rope).  Pass k > 0: its ATTN_Q (which replaces the slice's 8-head q memory) waits until
        pass k - 1's last P.V word + JD_LAT + PASS_GAP, and its GO until pass k - 1's drain end + PASS_GAP (S81-SVCRS-3
        fault 22 rule), so no stream (q, P, P.V) of two passes shares a cycle.  The SO programme follows the last pass's
        drain with today's rules (SMJ_SO >= last P.V word + SO_GAP; first operand row after the cos / sin lead)."""
        at, words, fw = {}, [], {}
        t = t_q0
        go_min = None
        self.passes = []
        for name, ws in self.frames:
            k = self.fpass.get(name, (None, None))[0]
            if name.startswith('ATTN_Q') and k == 0:
                t = max(t, t_q)
            elif name.startswith('ATTN_Q'):
                t = max(t, self.passes[k - 1]['pv_last'] + JD_LAT + PASS_GAP)
            if name.split('.')[0] == 'GO':
                go = max(t, go_min)
                if k > 0:
                    go = max(go, self.passes[k - 1]['pv_last'] + PASS_GAP)
                w, rec = self.pass_go(k, go)
                rec['heads'] = pass_heads(self.fpass[name][1], self.hs)
                self.passes.append(rec)
                ws = [w]
                t = go
                if k == 0:
                    self.pio, self.go, self.pvs, self.po, self.pvo = rec['pio'], go, rec['pvs'], rec['po'], rec['pvo']
            if name == 'SMJ_SO':
                pl = self.passes[-1]
                t = max(t, pl['pv_last'] + SO_GAP)
            if name.startswith('SMJ_OP') and not any(k_.startswith('SMJ_OP') for k_ in at):
                t = max(t, at['SMJ_SO'] + (6 if getattr(self, 'so_input_profile', 'legacy') == 'bridge6' else 6 + SO_CS_LEAD - 1))
            if name == 'IK_ROW':
                t = max(t, self.t_ik)
            at[name] = t
            # The folded SM accepts one SO operand row every two cycles.
            # Header stays at t; payload row r is at t+1+2*r (valid bubbles).
            stride = max(2 if name.startswith('SMJ_OP') else 1, SVC_DN_N)
            edges = [t] + [t + SVC_DN_N + stride * (i - 1) for i in range(1, len(ws))]
            fw[name] = list(zip(edges, ws))
            words.extend(fw[name])
            if name == 'WIN_LOAD':
                go_min = t + (W_SLACK if self.w_slack is None else self.w_slack)
            if name == 'SEL_IDS':
                go_min = max(go_min, t + SEL_SCAN, self._scan_go(at, len(ws)))
            if name in ('SEL_IDS', 'ROWS'):
                go_min = max(go_min, t + 1 + (len(ws) - 1) * SVC_DN_N + ROWS_SLACK)
            t += 1 + stride * (len(ws) - 1) + SVC_DN_N - 1
        j_pin = t_q0 - Q_ARM
        s_j = j_pin - max(j_age_w, j_age_e)
        p0, pl = self.passes[0], self.passes[-1]
        return dict(at=at, words=words, frame_words=fw, s_j=s_j, j_w=s_j + j_age_w, j_e=s_j + j_age_e, go=p0['go'],
                    pvs=p0['pvs'], po=p0['po'], pvo=p0['pvo'], pv_first=p0['pv_first'], pv_last=pl['pv_last'],
                    npv=pl['npv'], allq=self.allq, done=pl['pv_last'] + JD_LAT, done_nopv=pl['pv_first'] + JD_NOPV,
                    nframes=len(self.frames), passes=[dict(p) for p in self.passes], slice_heads=self.hs,
                    h8_calibrated=H8_CALIBRATED,
                    **({f: pl[f] for f in ('pv_first_half', 'pv_last_half')} if self.cycles else {}))

    # ------------------------------------------------------------------ HBM window image (the 127 rows before pos)
    def hbm_image(self):
        img = {}
        ring = WB + 68 * USER
        for r in range(WIN - 1):                      # the 127 window rows before pos
            slot = (self.wfirst + r) & 127
            for sd in range(16):
                t = tile_of(sd)
                cw = sum(int(self.codes[r, 32 * t + x]) << (8 * x) for x in range(32))
                img[((2 * sd + (slot & 1)) << 32) | (ring + (slot >> 1))] = cw
                k = ((2 * sd + ((slot >> 5) & 1)) << 32) | (ring + 64 + (slot >> 6))
                img[k] = img.get(k, 0) | int(self.e8[r, t]) << (8 * (slot & 31))
        # held compressed rows: 16-row block g >> 4 = 9 sectors (2304 b) at SB + 9 (g >> 9) on PC g[8]; row g[3:0] at
        # bits 144 g[3:0] (dsdv_svc_att.sv:325-331 fetch, :466-472 landing)
        for k in np.flatnonzero(self.held):
            g, r = int(self.sel[k]), WIN + int(k)
            for sd in range(16):
                bits = self.tile_row(r, tile_of(sd)) << (144 * (g & 15))
                for sec in range(9):
                    v = (bits >> (256 * sec)) & ((1 << 256) - 1)
                    if v:
                        key = ((2 * sd + ((g >> 8) & 1)) << 32) | (SB + 9 * (g >> 9) + sec)
                        img[key] = img.get(key, 0) | v
        return img

    def expected_hex(self):
        C = self.C
        sc = [C.pack_vals(self.sc[:, t]) for t in range(self.T)]
        pv = [C.pack_vals(self.pv[:, d]) for d in range(D)]
        return sc, pv


def pv_words(job, s, entry=None, pass_k=None):
    """the quarter-ST P.V stream at the P.V entry's {pv_d 513, pv_v} pins: 160 words back to back from pv_first (the
    register set at edge pv_first - 1): per tile t (4 ST + w // 40) 8 beats of 5 words; word 0 = header {1, 440'd0,
    pv_c 8, flags 64} (dsdv_svc_att.sv:349-350), words 1..4 = {0, 16 heads x 32 b} of dims 32 t + 8 (wi - 1) + pv_c
    (tb_svc_lower decode).  Values: pv_c = the beat index (engine column order -- tb_svc_lower READS pv_c, it does not
    assert it, so pv_c and the data are masked in the check; the value is what a consumer cut is driven with)"""
    C = job.C
    pv = job.pv                                                     # [16 heads, 512 dims] FP32 (fixture attn.pv)
    vals = C.u32(pv) if hasattr(C, 'u32') else np.asarray(pv, np.float32).view(np.uint32)
    if pass_k is not None:
        return _pv_words_pass(job, s, entry, pass_k, vals)
    out, e0 = [], entry_pv_first(s, entry) - 1
    hm = 1 | (1 << 513) | (((1 << 441) - 1) << 73)                 # v, pv_d[512], pv_d[511:72]
    dm = 1 | (1 << 513)
    n = s.get('npv', NPVQ)
    t0 = (8 if entry == 'u_rsv_05' else 0) if s.get('allq') else 4 * ST   # ALLQ: E entry tiles 0..7, W entry 8..15
    for w in range(n):
        t, b, wi = t0 + w // 40, (w % 40) // 5, w % 5
        if wi == 0:
            d = (1 << 512) | (b << 64)
            if job.owner is not None:
                # Opt-in identity stamped by the actual ATT producer at GO.
                d |= (job.owner << 72) | (((t // 4) if job.allq else ST) << 92) | (t << 94) | (1 << 98) | (job.pos << 99)
            m = hm
        else:
            d = 0
            for h in range(H):
                d |= int(vals[h, 32 * t + 8 * (wi - 1) + b]) << (32 * h)
            m = dm
        out.append([e0 + w * SVC_RO_N, f'{(d << 1) | 1:x}', f'{m:x}'])
        if SVC_RO_N > 1 and w < n - 1:
            out.append([e0 + w * SVC_RO_N + 1, '0', '1'])
    out.append([e0 + pv_span(n) + 1, '0', '1'])                     # valid low after the last word
    return out


def _pv_words_pass(job, s, entry, k, vals):
    """S81-SVCC-1: H8 pass k's P.V stream at an entry (interface v1 (c), 5-word beats + 40-cycle windows kept): word 0
    = the H16 header with 8 active flags and pass id in bit32; each data word wi=1..4 holds dim 8*(wi-1)+b in bits [255:0],
    the pass's 8 heads x 32 b (local head h at [32 h +: 32]); bits [511:256] are zero (SVCRS-3 02:10 correction)."""
    pp = s['passes'][k]
    hs = pp['heads']
    out, e0 = [], entry_pv_first(pp, entry) - 1
    hm = 1 | (1 << 513) | (1 << 33) | (((1 << 441) - 1) << 73)
    dm = 1 | (1 << 513)
    n = pp['npv']
    t0 = (8 if entry == 'u_rsv_05' else 0) if s.get('allq') else 4 * ST
    for w in range(n):
        t, b, wi = t0 + w // 40, (w % 40) // 5, w % 5
        if wi == 0:
            d = (1 << 512) | (b << 64) | (k << 32)
            if job.owner is not None:
                d |= (job.owner << 72) | (((t // 4) if job.allq else ST) << 92) | (t << 94) | (1 << 98) | (job.pos << 99)
            m = hm
        else:
            d = 0
            dim = 32 * t + 8 * (wi - 1) + b
            for h, g in enumerate(hs):
                d |= int(vals[g, dim]) << (32 * h)
            m = dm
        out.append([e0 + w * SVC_RO_N, f'{(d << 1) | 1:x}', f'{m:x}'])
        if SVC_RO_N > 1 and w < n - 1:
            out.append([e0 + w * SVC_RO_N + 1, '0', '1'])
    out.append([e0 + pv_span(n) + 1, '0', '1'])
    return out


# ---------------------------------------------------------------------------------------------------------------------
# RTLGAP-SO (10-21): the normalised-SO (SM kind 5) INPUT PROGRAMME of the layer -- every field is the decode of the built RTL:
#   SMJ frame (svc type 9; dsdv_svc_att.sv SMJ block): header [0] start, [4:1] kind, [12:5] jid, [13] operand rows,
#   [29:14] head mask (operand rows only: the slice of tile g takes the row iff [14 + g]); payload word i -> sm_rj = i.
#   SO job (ot_s81_su_smq.sv K_SO = 5, np = 5): parameter rows r_j 0..4 = {row0 [13:0] obase}, cos lo, cos hi, sin lo,
#   sin hi with cos / sin pair k (0..31) = {row2, row1}[32 k +: 32] / {row4, row3}[32 k +: 32] (smq cosw / sinw); the
#   tap streams the 32 pairs for 32 cycles after the last parameter row (SO_CS_LEAD = 40 edges before the first operand
#   row, tb_s81_su_sms); operand row r (0..31) of head g = P.V dims 16 r .. 16 r + 15 as FP32 lanes [32 i +: 32]; the
#   o row k = SO_LAT 54 edges after operand row k at the share's pins, written at obase + 8 k + g / 2, mask 00FF (g even)
#   / FF00 (g odd), data = 16 BF16 = bf16(pv / den) with the inverse RoPE on the last 64 dims (adjacent pairs = rows
#   28..31; hdc_golden_v41.rope_tail), den = the SE job's (den + exp(sink - max), held by the SM, smd).
#   Frame order (534 q words, = the codex PVSO serializer's): SMJ kind 5 header + 5 rows, then 16 operand frames (head
#   g = frame g: header + 32 rows, head mask 1 << g).  The operand payload is NOT a compiler constant: it is the on-die
#   P.V (ALLQ: all 512 dims on this die) transposed by the entry PVSO ingress (dsdv_pv_so_ingress); the compiler emits
#   the headers / parameters / cycles and, for benches, the expected payload derived from the RTL P.V words.
#   cos / sin are the token position's rows (same runtime source as attn.q_rope's QR rows, lower_vs.rope_rows).
SO_JID, SO_OBASE = 0x22, 0x0200
SO_CS_LEAD, SO_LAT, SO_DEN_MARGIN = 40, 54, 16
SE_LAT, DEN_LAT0, DEN_LAT_LT = 106, 46, 5            # tb_s81_su_sms published constants (lanes/S81U-2.md)


def rope_cs_u32(fx):
    """(cos[32], sin[32]) u32 of the fixture token position (the attend() rope: yarn iff compressed layer)"""
    import lower_vs as LV
    rows = LV.rope_rows(fx)               # [{c, s, c', s'} x 16] = pairs 2 i, 2 i + 1
    cos, sin = [0] * 32, [0] * 32
    for i, w in enumerate(rows):
        cos[2 * i], sin[2 * i] = w & 0xFFFFFFFF, (w >> 32) & 0xFFFFFFFF
        cos[2 * i + 1], sin[2 * i + 1] = (w >> 64) & 0xFFFFFFFF, (w >> 96) & 0xFFFFFFFF
    return cos, sin


def so_param_rows(cos, sin, obase=SO_OBASE, mutant=None):
    if mutant == 'cs_swap':                            # MUTANT: cos / sin rows exchanged
        cos, sin = sin, cos
    r0 = obase & 0x3FFF
    row = lambda v, lo: sum(int(v[lo + k]) << (32 * k) for k in range(16))
    return [r0, row(cos, 0), row(cos, 16), row(sin, 0), row(sin, 16)]


def so_operand_rows(pv_u32):
    """pv_u32 [16 heads, 512 dims] FP32 bits -> rows[g][r] (512-b) = dims 16 r .. 16 r + 15 of head g"""
    return [[sum(int(pv_u32[g, 16 * r + i]) << (32 * i) for i in range(16)) for r in range(32)] for g in range(H)]


def so_frames(tag, cos, sin, pv_u32, jid=SO_JID, obase=SO_OBASE, mutant=None, order=None):
    """[(name, [512-b words])]: SMJ kind 5 (header + 5 parameter rows) then 16 operand frames (header + 32 rows);
    order = the heads' operand-frame order (default 0..15; the frame of head g is SMJ_OP<g> whatever its position)"""
    fr = [('SMJ_SO', [hdr(9, 5, tag, spec=1 | (5 << 1) | ((jid & 255) << 5))] +
           so_param_rows(cos, sin, obase, mutant))]
    ops = so_operand_rows(pv_u32)
    for g in (order or range(H)):
        gm = (g + 1) % H if mutant == 'hm_shift' else g   # MUTANT: head mask one head off
        fr.append((f'SMJ_OP{g}', [hdr(9, 32, tag, spec=(1 << 13) | (1 << (14 + gm)))] + ops[g]))
    return fr


def so_schedule(t_se_last_row, nv, nframes_words=534):
    """static cycles at the SM share pins: SO start after the SE den (+ margin); operand rows after the cos / sin
    stream; o row k = operand row k + SO_LAT.  Returns dict(start, first_op, last_op, last_o, den)"""
    lt = tree_level(nv)
    den = t_se_last_row + SE_LAT + (nv - 1) + DEN_LAT0 + DEN_LAT_LT * lt
    start = den + SO_DEN_MARGIN
    first_op = start + 6 + SO_CS_LEAD
    last_op = first_op + 16 * 33 - 1
    return dict(den=den, start=start, first_op=first_op, last_op=last_op, last_o=last_op + SO_LAT, lt=lt,
                edges_after_den=last_op + SO_LAT - den)


BOUND_SVC_ROUTES = {('u_seqhost', 's_j', 'u_rsv_05', 'j'): 'j_w', ('u_seqhost', 's_j', 'u_rsv_11', 'j'): 'j_e',
                    ('u_rsv_05', 'jd', 'u_seqhost', 's_jd_w'): 'jd_w', ('u_rsv_11', 'jd', 'u_seqhost', 's_jd_e'): 'jd_e',
                    ('u_s_3S', 'bo', 'u_rsv_05', 'q'): 'q_w', ('u_s_4S', 'bo', 'u_rsv_11', 'q'): 'q_e'}


def bound_ages(path):
    """TOK-DS-CMP: the svc job / done / q transport ages of the strict-bound die (bound_die.py --routes receipt, every
    bit's exact source identity and stage count).  Every key must be PASS; pv ages are not in the receipt (the pv
    return lands on the slice bi subword) and stay out of the returned dict."""
    rec = json.loads(Path(path).read_text())
    out = dict(die_sha256=rec['die_sha256'], source=str(path))
    for r in rec['routes']:
        k = BOUND_SVC_ROUTES.get((r.get('source'), r.get('source_port'), r.get('target'), r.get('target_port')))
        if k and r['status'] == 'PASS':
            out[k] = int(r['age_edges'])
    miss = [k for k in BOUND_SVC_ROUTES.values() if k not in out]
    if miss:
        raise ValueError(f'bound svc route receipt lacks PASS ages {miss}')
    return out


def _ages(die, bound=None):
    lk = getattr(die, 'links', {}) if die is not None else {}
    g = lambda k, d: (lk.get(k) or {}).get('age_edges', d)
    ag = dict(j_w=g('jw_W_l0', 34), j_e=g('jw_E_l0', 24), jd_w=g('jd_W', 32), jd_e=g('jd_E', 25),
              q_w=g('q_W_l0', 4), q_e=g('q_E_l0', 4), pv_w=g('pv_W', 4), pv_e=g('pv_E', 4), basis='legacy die tree')
    if bound:                                      # the bound 877 die's exact ages replace every legacy one it has
        b = bound_ages(bound)
        ag.update({k: b[k] for k in BOUND_SVC_ROUTES.values()}, basis=f'bound die {b["die_sha256"][:12]} (pv legacy)')
    return ag


def _op_t(sched, name, key):
    for o in (sched or {}).get('ops', []):
        if o['op'] == name:
            return o[key]
    return None


def so_depth():
    """slice -> (head tile, tree depth, half) from the role ROM (smwire_cal.ROLE, cross-checked with tile_of)"""
    sys.path.insert(0, str(ROOT / 'tools/s81_dv/sm_target'))
    import smwire_cal as SW
    out = {}
    for sd, (t, d) in SW.ROLE.items():
        assert tile_of(sd) == t, (sd, t, tile_of(sd))
        out[sd] = (t, d, 'W' if sd < 8 else 'E')
    return out


def sot_booking_for(job, s):
    """the SOT booking of this job's own static schedule (all cycles = entry q-pin edges of the bench / layer):
    per head: SO write window from its operand frame, read / retire from the half's gather order (GW_SP apart at the entry,
    back-computed through dn + return depth), one entry stamp window covering both halves, the halves' done edges."""
    from sot_program import booking
    at = s['at']
    pw1 = at['SOT'] + 2 * SVC_DN_N                 # payload word 1 is the third SOT link word, words N apart
    depth = so_depth()
    owner = job.owner if job.owner is not None else (USER << 8) | job.tag
    wr = {}
    gw_arr, so_retire, gw_sp, gw_len = gw_dates()
    # a placed die's added lane cycles per head (svc_cycles.so_path; all 0 without a table)
    cyc = {t: svc_cycles.so_path(getattr(job, 'cycles', None), sd) for sd, (t, _, _) in depth.items()}
    for g in range(H):
        r0 = at[f'SMJ_OP{g}'] + max(1, SVC_DN_N)          # first operand row: one link word after the header
        stride = max(2 if getattr(job, 'hs', 16) == 8 else 1, SVC_DN_N)     # operand rows leave the host N apart
        w_lat = SOT_W_LAT + cyc[g]['write']
        wr[g] = (r0 - pw1 + w_lat - SOT_SLACK, r0 + 31 * stride - pw1 + w_lat + SOT_SLACK)
    # Optional source-owned lifetime fence for externally generated q frames.
    # Move actual read/retire reservations, never clamp the reported done pulse.
    # Absent key preserves the historical booking.
    last_q = s.get('job_last_q_edge')
    if last_q is not None:
        if type(last_q) is not int or last_q < 0:
            raise ValueError('job_last_q_edge must be a nonnegative integer edge')
        if last_q < max((c for c, _ in s.get('words', [])), default=0):
            raise ValueError('job_last_q_edge precedes an actual source q word')
    lifetime = {}
    heads, arr, done = {}, {}, {}
    for half in ('W', 'E'):
        hs = sorted(((t, d) for sd, (t, d, hf) in depth.items() if hf == half), key=lambda x: (wr[x[0]][1], x[0]))
        # arrival (entry pv pins) of head k's first word = pw1 + SOT_INST + DN_HOP d + read + GW_ARR + RT_HOP d
        lead = lambda t, d: SOT_INST + gw_arr + (DN_HOP + RT_HOP) * d + cyc[t]['dn'] + cyc[t]['rt']
        a0 = max(pw1 + wr[t][1] + 2 + lead(t, d) - gw_sp * k for k, (t, d) in enumerate(hs))
        if last_q is not None:
            # Real completion: gather arrival, return, retire, up-tree and JD.
            done_offset = max(gw_sp * k - gw_arr - RT_HOP * d - cyc[t]['rt'] +
                              so_retire + SO_WT + UP_HOP * d + cyc[t]['up'] for k, (t, d) in enumerate(hs)) + JD_SO
            old_done = a0 + done_offset
            # The source edge is followed by the entry pin and A0 q sample.
            # A0 may retire with its final q word at that sample, and the
            # external JD pulse follows one edge later.
            shift = max(0, last_q + 3 - old_done)
            a0 += shift
            lifetime[half] = dict(read_retire_delay_edges=shift,
                                  done_before=old_done, done_after=a0 + done_offset)
        last = 0
        for k, (t, d) in enumerate(hs):
            a = a0 + gw_sp * k
            rd = a - pw1 - lead(t, d)
            heads[t] = dict(first=pw1 + SOT_INST + wr[t][0], last=pw1 + SOT_INST + wr[t][1],
                            read=pw1 + SOT_INST + rd, retire=pw1 + SOT_INST + rd + so_retire)
            arr[t] = (a, a + gw_len, d, half)
            last = max(last, pw1 + SOT_INST + DN_HOP * d + cyc[t]['dn'] + rd + so_retire + SO_WT + UP_HOP * d + cyc[t]['up'])
        done[half] = last + JD_SO
    install = pw1 + SOT_INST
    gx0 = install - 1                                  # dsdv_sm_gx counts from the sot cfg_v edge (one before install)
    gf = min(a for a, _, _, _ in arr.values()) - gx0 - GW_MARGIN
    gl = max(b for _, b, _, _ in arr.values()) - gx0 + GW_MARGIN
    if job.mutant == 'so_win_short':                   # MUTANT: head 0's booked SO-write window closes 8 edges early
        heads[0]['last'] -= 8 + 2 * SOT_SLACK
    rec = booking(owner, 0x21, SO_JID, SO_OBASE, 1, install, heads, install + gf, install + gl)
    rec.update(arrival=arr, done=done, pw1=pw1, gx_zero=gx0, entry_window=(gx0 + gf, gx0 + gl))
    if last_q is not None:
        rec['lifetime_fence'] = dict(job_last_q_edge=last_q, halves=lifetime,
                                      added_state_bits=0, added_data_edges=0)
    return rec


def build(fx, sched=None, die=None, tag=0, mutant=None, owner_epoch=None, sot_booking=None, allq=None, timing_profile="legacy_fg3",
          pio_extra=0, bound_routes=None, heads=None, so_input_profile="legacy", die_pos=None, cycles=None, window=None):
    """the job + its static schedule at the layer's cycles (layer entry = 0)"""
    job = Job(fx, tag=tag, mutant=mutant, owner_epoch=owner_epoch, allq=allq, timing_profile=timing_profile,
              pio_extra=pio_extra, heads=heads, so_input_profile=so_input_profile, die_pos=die_pos)
    set_core_dates(0, 0)
    if cycles is not None:                           # {'table': file, 'plan': the bound plan file}
        if sot_booking is not None or not (job.hs == 8 and job.allq and job.so and PPATH):
            raise ValueError('svc cycles table: only the H8 ALLQ on-die-P programme with its own SOT booking has dates')
        job.cycles_table, job.cycles = cycles['table'], svc_cycles.load(cycles['table'], cycles['plan'])
        from slice_source import bind_defines
        from svc_core_cycles import of_plan
        cores = job.cycles['cores'] = of_plan(cycles['plan'], bind_defines())
        pv = cores['merge'], cores['pvq_wr']
        if SVC_STAGES == 2:                          # KPV of set 2 has both already: they must be the ones of the set, and count once
            if pv != (STAGE_T291['MERGE_PR'], STAGE_T291['PVQ_WR']):
                raise ValueError(f'svc stages: set 2 has dates for MERGE_PR / PVQ_WR 2 / 4, the bound plan and its defines have {pv[0]} / {pv[1]}')
            pv = 0, 0
        set_core_dates(cores['sm'], *pv)
    from svc_window_wait import check_go, window_wait
    job.w_slack, job.window_wait = window_wait(W_SLACK, T=job.T, wb=WB, ids=[int(g) for g in getattr(job, 'sel', ())], **(window or {}))
    if sot_booking is not None:
        from sot_program import attach_to_job
        attach_to_job(job, sot_booking)
    ag = _ages(die, bound_routes or os.environ.get('OT_SVC_BOUND_ROUTES') or None)
    t_own = int(np.ceil(_op_t(sched, 'attn.own_row_write', 'start') or 1805))
    job.t_ik = int(np.ceil(_op_t(sched, 'attn.idx.newkey', 'start') or 0))
    t_q = int(np.ceil(_op_t(sched, 'attn.q_rope', 'end') or 3001))
    t_exp = int(np.ceil(_op_t(sched, 'attn.exp', 'end') or 3763))
    s = dated_schedule(job, t_own, t_q, t_exp, ag['j_w'], ag['j_e'])
    from dv_layer_compile import SEQ
    s['issue'] = s['s_j'] - SEQ['svc_to_sj']
    s = finish(job, s, ag)
    check_go(s, job.w_slack, job.window_wait)
    return job, s


def dated_schedule(job, *a):
    """job.schedule; with a cycles table the result is compared with the same job's schedule at nominal lanes"""
    if job.cycles is None:
        return job.schedule(*a)
    cyc, job.cycles = job.cycles, None
    try:
        ref = job.schedule(*a)
        for p in ref.get('passes') or [ref]:
            # p['pv_first'] is already a _pv_first() result (link-slicing stretch included): without a table both halves
            # start there.  Calling _pv_first again added RO + 2 twice and the check refused every dated RO programme.
            p.update(_half_windows({h: p['pv_first'] for h in svc_cycles.HALVES}, ref['npv']))
    finally:
        job.cycles = cyc
    s = job.schedule(*a)
    svc_cycles.check_schedule(job.cycles_table, svc_cycles.pass_dates(ref), svc_cycles.pass_dates(s))
    s['svc_cycles'] = cyc
    return s


def finish(job, s, ag):
    """the job's SOT booking + entry done edges + span from its schedule (build's tail; S81-SVCC-1: a function so the
    fixture-free tests drive the same code)"""
    dw, de = (s['done_nopv'], s['done']) if ST < 2 else (s['done'], s['done_nopv'])
    if job.allq:                                     # both entries drain 320 words from the same pv_first
        dw = de = s['done']
    if job.so and 'SOT' in s['at']:                  # SMT: book the SOT from this schedule (same 3 q words, same cycles)
        if getattr(job, 'so_input_profile', 'legacy') == 'bridge6':
            s['job_last_q_edge'] = max(c for c, _ in s['words'])
        rec = sot_booking_for(job, s)
        i = [k for k, (n_, _) in enumerate(job.frames) if n_ == 'SOT'][0]
        job.frames[i] = ('SOT', list(rec['words']))
        c0 = s['at']['SOT']
        s['frame_words']['SOT'] = [(c0 + k * SVC_DN_N, w) for k, w in enumerate(rec['words'])]
        pos = {c: k for k, (c, _) in enumerate(s['words'])}
        for k, w in enumerate(rec['words']):
            s['words'][pos[c0 + k * SVC_DN_N]] = (c0 + k * SVC_DN_N, w)
        s['sot'] = rec
        dw, de = rec['done']['W'], rec['done']['E']    # the halves' done wait for their booked retires (so_pend)
        assert min(dw, de) > s['words'][-1][0] + 1, 'an entry done would precede the job\'s last q frame (job gate fault)'
    s['done_w'], s['done_e'] = dw, de
    s['ls'] = max(dw + ag['jd_w'], de + ag['jd_e']) - s['s_j']
    s['ages'] = ag
    return s


def cycles_record(rec, off=0):
    """the per-half P.V windows (and the table's identity) of a schedule / pass record; {} without a cycles table"""
    out = {f: {h: c + off for h, c in rec[f].items()} for f in ('pv_first_half', 'pv_last_half') if f in rec}
    if 'svc_cycles' in rec:
        out['svc_cycles'] = rec['svc_cycles']
    return out


def bench_image(job, s, out, base=60):
    """the bench kit: images at tb cycles (tb cycle = layer cycle - s_j + base; the tb drives a value at cycle c, the
    pin holds it from the next edge -- the tb_dsdv_svc_rs convention the SVC-PV3 constants were measured in)"""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    off = base - s['s_j']
    w = s['words']
    arg, jw = job_word(s['nframes'], job.tag)
    pv_c = s['at']['PV'] + off if 'PV' in s['at'] else s['go'] + job.pio + off      # PPATH: nominal P start (GO + PIO)
    meta = [len(w), job.T, s['j_w'] + off, s['j_e'] + off, jw & 0xFFFFFFFF, jw >> 32, 0, s['pv_first'] + off,
            s['done_e'] + off, s['go'] + off, pv_c, ST, s['done_w'] + off, int(PPATH), len(job.p_words), int(job.allq)]
    img = job.hbm_image()
    meta[6] = len(img)
    sc, pv = job.expected_hex()
    hx = lambda ws, bits: ''.join(f'{x:0{-(-bits // 4)}x}\n' for x in ws)
    so_files = {}
    if job.so:
        # SO o rows the targets must write / gather: fixture attn.normalize.unrope (BF16), [g * 32 + k] 256 b
        fx = Path(job.fx)
        ops = json.loads((fx / 'ops.json').read_text())
        un = np.fromfile(fx / 'ops/attn.normalize.unrope.bin', dtype=np.dtype(ops['attn.normalize.unrope']['dtype']))
        un = np.asarray(un.reshape(ops['attn.normalize.unrope']['shape'])[job.h0:job.h0 + H], np.float32).view(np.uint32)
        assert not (un & 0xFFFF).any(), 'attn.normalize.unrope not BF16'
        ub = un >> 16
        so_files['oexp.hex'] = hx([sum(int(ub[g, 16 * k + i]) << (16 * i) for i in range(16))
                                   for g in range(H) for k in range(32)], 256)
    meta += [int(job.so), SO_OBASE, (USER << 8) | job.tag if job.owner is None else job.owner]
    files = {'meta.hex': hx(meta + [0] * (32 - len(meta)), 32),
             'qcyc.hex': hx([c + off for c, _ in w], 32), 'qwd.hex': hx([x for _, x in w], 512),
             'hkey.hex': hx(sorted(img), 64), 'hdat.hex': hx([img[k] for k in sorted(img)], 256),
             'sc.hex': hx(sc, 33 * H), 'pv.hex': hx(pv, 33 * H), 'pexp.hex': hx(job.p_words, 512), **so_files}
    if job.npass > 1:      # S81-SVCC-1: the H8 fold root PV frame of each pass (pexp.hex = the H16 reference frame)
        for k, pw in enumerate(job.p_words_pass):
            files[f'pexp_p{k}.hex'] = hx(pw, 512)
    for k, v in files.items():
        (out / k).write_text(v)
    rec = dict(schema='opentallas.s81_dv.svc_bench_image.v1', tb_offset=off, mutant=job.mutant, tag=job.tag,
               timing_profile=job.timing_profile, engine_profile=job.timing['engine_profile'],
               j_arg=arg, j_word=f'{jw:09x}', frames={k: v + off for k, v in s['at'].items()},
               go=s['go'] + off, pvs=s['pvs'], po=s['po'], pvo=s['pvo'], pio=job.pio, ppath=PPATH, pv_first=s['pv_first'] + off, window_wait=job.window_wait,
               pv_last=s['pv_last'] + off, done_w=s['done_w'] + off, done_e=s['done_e'] + off, anchors=job.anchor, T=job.T, heads=[job.h0, job.h0 + H],
               st=ST, allq=job.allq, npv=s['npv'], so=job.so, **cycles_record(s, off),
               **(dict(so_input_profile='bridge6', so_op0_header_delta=6,
                        sot_lifetime_fence=s['sot']['lifetime_fence'])
                  if getattr(job, 'so_input_profile', 'legacy') == 'bridge6' else {}),
               **({} if job.npass == 1 else dict(slice_heads=job.hs, h8_calibrated=H8_CALIBRATED, passes=[
                   dict(k=p['k'], heads=p['heads'], more=p['more'], feed_interval=p['feed_interval'], go=p['go'] + off, pio=p['pio'], po=p['po'], pvo=p['pvo'],
                        npw=p['npw'], pv_first=p['pv_first'] + off, pv_last=p['pv_last'] + off, **cycles_record(p, off),
                        ) for p in s['passes']])),
               sot=None if 'sot' not in s else dict(
                   install=s['sot']['install_edge'] + off, pw1=s['sot']['pw1'] + off, heads=s['sot']['heads'],
                   gather_first=s['sot']['gather_first'], gather_last=s['sot']['gather_last'],
                   entry_window=[x + off for x in s['sot']['entry_window']],
                   arrival={t: [a + off, b + off, d, hf] for t, (a, b, d, hf) in s['sot']['arrival'].items()},
                   done={k: v + off for k, v in s['sot']['done'].items()}, words=[f'{w:0128x}' for w in s['sot']['words']]),
               sha256={k: hashlib.sha256(v.encode()).hexdigest() for k, v in files.items()})
    (out / 'image.json').write_text(json.dumps(rec, indent=1) + '\n')
    return rec


_CACHE = {}


def hbm_readers(job, s):
    """when this job is on the memory channels, for eng_window.py: the own row, window rows and selected rows from the first frame on, all
    landed before GO; the new index key (three writes) after its frame"""
    from lower_idx import IK_GUARD
    from svc_window_wait import OPEN
    at, cyc = s['at'], getattr(job, 'cycles', None)
    out = [dict(name=f'attention job {job.tag:#04x} rows', first=min(at[k] for k in ('OWN_ROW', 'WIN_LOAD') if k in at), last=s['go'], done=s['go'], open=None, limit=2 * OPEN, writes=True)]   # a row = 1 or 2 words
    if 'IK_ROW' in at:
        end = max(c for c, _ in s['frame_words']['IK_ROW']) + IK_GUARD + max((p['dn'] + p['in'] for p in (cyc or {}).get('paths', {}).values()), default=0)
        out.append(dict(name=f'attention job {job.tag:#04x} new key', first=at['IK_ROW'], last=end, done=None, open=3, limit=3, writes=True))
    return out


def lower(die, op, ctx):
    name = op['op']
    fx = ctx.get('fixtures')
    base = dict(unit=UNIT, insts=INSTS, bench=BENCH, rows=[], templates=[], gunit_rows=[], svc_jobs=[], files={},
                events=[])
    if fx is None:
        return dict(base, status='GAP', gap=dict(module='lower_svc', port='fixtures',
                                                 missing='no fixture dir (--fixtures): q / P / own row are runtime data'))
    if ctx.get('svc_timing_profile') is None:
        raise ValueError('service programme requires an explicit svc_timing_profile')
    key = (str(fx), ctx.get('layer'), ctx.get('svc_tag', 0), ctx.get('svc_owner_epoch'),
           json.dumps(ctx.get('svc_sot_booking'), sort_keys=True), ctx.get('svc_timing_profile', 'legacy_fg3'), ctx.get('svc_allq'),
           ctx.get('svc_heads'), ctx.get('svc_so_input_profile', 'legacy'), ctx.get('svc_die_pos', 'rank'),
           json.dumps(ctx.get('svc_cycles'), sort_keys=True, default=str),
           json.dumps(ctx.get('svc_window'), sort_keys=True))
    if key not in _CACHE:
        try:
            _CACHE[key] = build(fx, ctx.get('sched'), die, tag=ctx.get('svc_tag', 0),
                                owner_epoch=ctx.get('svc_owner_epoch'), sot_booking=ctx.get('svc_sot_booking'),
                                timing_profile=ctx.get('svc_timing_profile', 'legacy_fg3'), allq=ctx.get('svc_allq'),
                                heads=ctx.get('svc_heads'), so_input_profile=ctx.get('svc_so_input_profile', 'legacy'),
                                die_pos=ctx.get('svc_die_pos', 'rank'),
                                cycles=ctx.get('svc_cycles'), window=ctx.get('svc_window'))
        except AssertionError as e:
            _CACHE[key] = (None, str(e))
    job, s = _CACHE[key]
    if job is None:
        return dict(base, status='GAP', gap=dict(module='lower_svc', port='fixtures', missing=s))
    r = dict(base)
    if job.compressed:
        # TOK-DS-CMP: every compressed-layer claim rests on the T = 128 + nsel bench of the same 16 real slices
        r['bench'] = BENCH_CMP
    if name == 'attn.own_row_write':        # the job is issued with the first svc op of the layer
        from dv_layer_compile import ENG, SEQ
        arg, jw = job_word(s['nframes'], job.tag)
        r['rows'] = [dict(eng=ENG['SVC'], issue=s['issue'], done=s['issue'] + SEQ['done_v'] + s['ls'], arg=arg,
                          raw_arg=True, what=f'svc attention job ({s["nframes"]} q frames, T {job.T}, tag {job.tag:#04x})')]
        r['svc_jobs'] = [dict(layer=ctx.get('layer'), tag=job.tag, timing_profile=job.timing_profile,
                              engine_profile=job.timing['engine_profile'], arg=arg, j_word=f'{jw:09x}', s_j=s['s_j'],
                              j_pin=dict(u_rsv_05=s['j_w'], u_rsv_11=s['j_e']),
                              ages=s['ages'], source_owner=job.owner, source_owner_field='CFG[52:33], valid[53]; latch before GO',
                              source_owner_qualification='SOURCE ABI ONLY; stamp/transpose consumer binding pending', frames=s['at'], go=s['go'],
                              pvs=s['pvs'], po=s['po'], pvo=s['pvo'], pv_first=s['pv_first'], pv_last=s['pv_last'],
                              done_pin=dict(u_rsv_05=s['done_w'], u_rsv_11=s['done_e']), ls=s['ls'], hbm_sectors=len(job.hbm_image()), window_wait=job.window_wait,
                              q_words=len(s['words']), q_image=f'prog/svc/{ctx.get("layer")}/qwd.hex',
                              **cycles_record(s),
                              **({} if job.npass == 1 else dict(
                                  slice_heads=job.hs, h8_calibrated=H8_CALIBRATED,
                                  passes=[dict(k=p['k'], heads=p['heads'], more=p['more'], feed_interval=p['feed_interval'], go=p['go'], pio=p['pio'],
                                               po=p['po'], pvo=p['pvo'], pv_first=p['pv_first'], pv_last=p['pv_last'], **cycles_record(p))
                                        for p in s['passes']])),
                              tag_rule='q headers carry {issuer slot, calendar row index}: re-emit with the final row '
                                       'index / per-slot header rows')]
        ev = [dict(cycle=s['j_w'], inst='u_rsv_05', port='j', dir='in', kind='SVCJ', tag='attn.job', payload=f'{jw:09x}'),
              dict(cycle=s['j_e'], inst='u_rsv_11', port='j', dir='in', kind='SVCJ', tag='attn.job', payload=f'{jw:09x}')]
        # LB2-S81/EVENTS: every boundary event carries its words [[edge, value hex, mask hex], ...] on its ports
        # (LSB-first concatenation of `ports`).  'in' words: the edge the consumer pin's landed register takes the value
        # (tb_svc_lower: the tb drives at cycle c, the pin holds it from edge c); 'out' words: the edge the PRODUCER's
        # output register takes it (tb_svc_lower samples pv_v / jd at cycle c = the register set at edge c - 1).
        for fname, t in s['at'].items():
            ws = [[c, f'{(w << 1) | 1:x}', f'{(1 << 515) - 1:x}'] for c, w in s['frame_words'][fname]]
            pg = dict(ROWS=ROWS_PRODUCER_GAP, SEL_IDS=SEL_PRODUCER_GAP).get(fname, QF_PRODUCER_GAP)
            for inst in ('u_rsv_05', 'u_rsv_11'):
                ev.append(dict(cycle=t, inst=inst, port='q', ports=['q'], dir='in', kind='QF', tag=f'attn.{fname}',
                               payload=f'frame {fname}: {len(ws)} q words {{2\'d0, d 512, v}} (producer u_s_3S / u_s_4S '
                                       f'xr band bo)', words=ws, valid_bit=0, producer_gap=pg))
        pvhs = ['u_rsv_11', 'u_rsv_05'] if s.get('allq') else ['u_rsv_11' if ST < 2 else 'u_rsv_05']
        for pvh, pk in [(x, k) for x in pvhs for k in (range(job.npass) if job.npass > 1 else (None,))]:
            what = (f'{s["npv"]} words (ALLQ: tiles {"0..7" if pvh == "u_rsv_11" else "8..15"}, 8 x 40-cycle windows)'
                    if s.get('allq') else f'160 words (quarter {ST}: 4 x 40-cycle windows)')
            if pk is not None:
                what = f'H8 pass {pk} (heads {s["passes"][pk]["heads"][0]}..{s["passes"][pk]["heads"][-1]}): ' + what
            ev.append(dict(cycle=entry_pv_first(s if pk is None else s['passes'][pk], pvh), inst=pvh,
                         port='pv_v / pv_d', ports=['pv_v', 'pv_d'], dir='out', kind='PV',
                         tag='attn.pv', payload=f'{what} to '
                         f'u_s_{"4" if pvh == "u_rsv_11" else "3"}S bi', words=pv_words(job, s, pvh, pass_k=pk), valid_bit=0,
                         data_masked='P.V values + header flags / pv_c (engine data, bit-exact in bench_svc; the cut '
                                     'bench has no HBM window image): checked = valid, the header marker pv_d[512] '
                                     'and the header zero field pv_d[511:72] on every compiled edge'))
        for inst, t in (('u_rsv_05', s['done_w']), ('u_rsv_11', s['done_e'])):
            ev.append(dict(cycle=t, inst=inst, port='jd', ports=['jd'], dir='out', kind='SVCDONE', tag='attn.job',
                           payload='done {fault, done} = 01 one edge', words=[[t - 1, '1', '3'], [t, '0', '3']]))
        r['events'] = ev
        r['hbm_readers'] = hbm_readers(job, s)
        # the lanes' valid bits (a data lane may hold stale bits while v = 0: dsdv_svc_rs.sv:264 pv_d <= rm_d every edge)
        r['port_valid'] = [dict(inst=i, ports=pp, bit=0) for i in ('u_rsv_05', 'u_rsv_11') for pp in (['q'], ['pv_v', 'pv_d'])]
        im = job.hbm_image()
        layer = ctx.get('layer')
        r['files'] = {f'prog/svc/{layer}/so_contract.json': json.dumps(so_source_contract(die), indent=2) + '\n',
                      f'prog/svc/{layer}/hbm_window.hex': ''.join(f'{k:016x} {im[k]:064x}\n' for k in sorted(im)),
                      f'prog/svc/{layer}/qwd.hex': ''.join(f'{c} {x:0128x}\n' for c, x in s['words'])}
        st = 'LOWERED'
    elif name == 'attn.rows_allgather' and not job.compressed:
        # A sliding layer attends only the 128 replicated local window rows. The constructor checks their exact
        # FP32 bits against BOTH window_load and rows_allgather, including the newly appended OWN_ROW. No selected
        # rows, SEL_IDS or ROWS traffic exists in this source programme: this op aliases the existing WIN_LOAD.
        contract = sliding_window_residency(job)
        st = 'LOWERED'
        r['unit'] = 'local HBM sliding-window read (alias of attn.window_load; no selected-row exchange)'
        r['files'] = {f'prog/svc/{ctx.get("layer")}/window_residency.json': json.dumps(contract, indent=2) + '\n'}
    elif name == 'attn.rows_allgather':
        st = 'GAP'
        r['gap'] = dict(module='ROWX production integration', port='service entry q / packed XB links',
                        missing='compressed selected rows still require an enabled ROWX profile, native bridge/controller, '
                                'and an accepted owner-to-system-circuit mapping; separate ROWX3b/codec component passes '
                                'do not qualify that production path')
    elif name in ('attn.window_load', 'attn.scores'):
        st = 'LOWERED'
    elif name == 'attn.gather' and job.compressed:
        # held rows: SEL_IDS -> per-slice HBM row fetch by index (dsdv_svc_att); other rows: ROWS words on q
        st = 'LOWERED'
        r['held_rows'], r['rows_words'] = int(job.held.sum()), int((~job.held).sum()) * 8
    elif name == 'attn.gather':
        st = 'GAP'
        r['gap'] = dict(module='lower_svc', port='fixtures', missing='window-only layer: no selected rows')
    elif name in ('attn.max', 'attn.exp') and PPATH:
        st = 'LOWERED'
        r['bench'] = BENCH_CMP if job.compressed else BENCH_P
    elif name in ('attn.den', 'attn.sink') and PPATH:
        st = 'PARTIAL'
        r['gap'] = dict(SO_ALLQ_GAP if job.allq else SO_INPUT_GAP)
    elif name == 'attn.normalize' and job.allq:
        st = 'PARTIAL'                       # programme LOWERED + bench_so; input HW = SO_ALLQ_GAP (no cross-die part)
        r['bench'] = BENCH_CMP if job.compressed else BENCH_SO
        r['gap'] = dict(SO_ALLQ_GAP)
    elif name == 'attn.pv' and job.allq:
        # RTLGAP-SO (10-21): all 512 dims of the rank leave this die (E tiles 0..7, W tiles 8..15); bench_allq
        st = 'LOWERED'
        r['bench'] = BENCH_CMP if job.compressed else BENCH_ALLQ
    elif name == 'attn.pv':
        st = 'PARTIAL'
        r['gap'] = dict(module='dsdv_svc_att quarter ST (pvown) -- die gap G10 (cross-die part)',
                        port='P.V quarters 4 ST .. 4 ST + 3 (one die) -> wo_a (all 512 dims of the rank)',
                        missing='by design (results/arch/s81_dv_1016/svc_rs/decisions.json, svc_c rule) a die emits the P.V '
                                'of its stack\'s output quarter only (tiles 4 ST .. 4 ST + 3, dsdv_svc_att pvown); the '
                                'quarter words are bench-exact with P produced ON-DIE (PPATH).  ST is the CFG frame field '
                                '[32] / [31:30] since TOK-S81-GAPS/SVCP (one die netlist, 4 stack positions); the other 3 '
                                'quarters reach wo_a only through a cross-die exchange that no layer op prices or lowers '
                                '(TOK.DS.XDIE / S81-DIE8 decision)')
    else:
        st = 'GAP'
        r['gap'] = dict(SO_INPUT_GAP)
    if job.npass > 1:
        r['bench'] = BENCH_H8
    return dict(r, status=st)


def boot_main(argv):
    """lower_svc.py boot RES.json --out BOOT.json [--check BOOT.json] : make or check the boot CFG frame of a bind"""
    import argparse
    ap = argparse.ArgumentParser(prog='lower_svc.py boot', description='the boot CFG frame (start offsets, P.V pads) from an arrival check made with --go-offset 0')
    ap.add_argument('res', help='res.json of tools/die_plan/svc_arrival_check.py --go-offset 0')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--out', help='write the frame record here')
    g.add_argument('--check', metavar='BOOT', help='compare this frame record with the bind; exit 1 when a value differs')
    ap.add_argument('--svc-cycles', help='with --check: the cycles table the programme was dated with must fit the same bind')
    ap.add_argument('--provisional', action='store_true', help='accept torn words (majority of the bits); the record says so. Never for a count')
    a = ap.parse_args(argv)
    try:
        res = json.loads(Path(a.res).read_text())
        if a.out:
            rec = boot_record(res, a.provisional)
            rec['check_sha256'] = hashlib.sha256(Path(a.res).read_bytes()).hexdigest()
            Path(a.out).write_text(json.dumps(rec, indent=1) + '\n')
        else:
            rec = json.loads(Path(a.check).read_text())
            if rec.get('schema') != BOOT_SCHEMA:
                raise ValueError(f'svc boot: {a.check} has schema {rec.get("schema")!r}')
            if rec.get('provisional') and not a.provisional:
                raise ValueError('svc boot: the frame record is provisional')
            check_boot(rec['frame'], res, a.provisional, json.loads(Path(a.svc_cycles).read_text()) if a.svc_cycles else None)
    except (ValueError, KeyError) as e:
        print('SVC_BOOT STOP', e)
        return 1
    print('SVC_BOOT', 'WRITTEN' if a.out else 'EQUAL', 'start', ' '.join(f'{k}={v}' for k, v in rec['start_offsets'].items()),
          '| P.V pads', ' '.join(f'{k}={v}' for k, v in rec['pv_pad'].items()), '| PROVISIONAL, torn: ' + ' '.join(rec['torn']) if rec['provisional'] else '')
    return 0


def main(argv=None):
    import argparse
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['boot']:
        return boot_main(argv[1:])
    ap = argparse.ArgumentParser(description='emit the svc bench images (base + mutants) from a layer fixture')
    ap.add_argument('--fixtures', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--sched', default=None, help='schedule.json of dv_layer_compile (else the L0 priced defaults)')
    ap.add_argument('--tag', type=lambda x: int(x, 0), default=0)
    ap.add_argument('--svc-setap-d', type=int, default=None, help='SE-tap depth (rtl -DOT_SVC_SETAP_D); see set_tap_dates')
    ap.add_argument('--svc-ptap-d', type=int, default=None, help='P-tap depth (rtl -DOT_SVC_PTAP_D): P_ARR + D')
    ap.add_argument('--svc-cut-k', type=int, default=None,
                    help='uniform attention-cut depth K on all 16 slices (rtl -DOT_SVC_ATT_K=K): P_ARR / PV_LAT / SOT_W_LAT + 2K; default env OT_SVC_ATT_K else 0')
    ap.add_argument('--svc-loopx', action='store_true', help='rtl -DOT_SVC_ATT_LOOPX build: apply its compiler rules (see set_loopx)')
    ap.add_argument('--svc-asbuilt', default=os.environ.get('OT_SVC_ASBUILT'),
                    help='bound as-built manifest: take the svc depth dates from its defines (see depths_from_asbuilt)')
    ap.add_argument('--timing-profile', choices=tuple(SERVICE_TIMING), default='legacy_fg3')
    ap.add_argument('--compressed-only', action='store_true', help='compressed layer: base + selection mutants only')
    ap.add_argument('--pio-safe', type=int, default=0, help='also emit base_safe with PIO this many edges later')
    ap.add_argument('--die-src', default=None, help='die tree of the compile (dv_layer_compile --die-src); else DIE_REF')
    ap.add_argument('--heads', type=int, choices=(16, 8), default=None,
                    help='svc slice head width (default OT_SVC_H, else 16); 8 = the R5 two-pass job + its mutants')
    ap.add_argument('--so-input-profile', choices=('legacy', 'bridge6'), default='legacy',
                    help='explicit H16 SO source profile: legacy preserves the existing 45-edge lead/order; '
                         'bridge6 matches actual ingress sequential heads and six-edge lead, with real SOT lifetime fencing')
    ap.add_argument('--owner-epoch', default='0', choices=('0', '1', '2', '3', 'none'),
                    help='SO source owner epoch stamped in CFG/PV (opt-in identity). Default 0 = the bench of record '
                         '(run_svc_bench.sh builds PV_IDENTITY=1, whose launch check faults without an owner); '
                         "'none' lowers the identity-off images for a PV_IDENTITY=0 build")
    ap.add_argument('--svc-cycles', default=None,
                    help='lane cycles table of the bound plan (svc_cycles.py): per-half P.V latency, PIO, P_ARR and SO dates')
    ap.add_argument('--svc-plan', default=None, help='the bound plan json itself; its sha must be the one in the table')
    ap.add_argument('--window-plan-sha256', default=None,
                    help='sha256 of the bound plan: the wait before GO by its window lanes (OT_S81_SVC_WINDOW_LANES, OT_S81_SVC_SELECTED_ROWS)')
    a = ap.parse_args(argv)
    if (a.svc_cycles is None) != (a.svc_plan is None):
        ap.error('--svc-cycles and --svc-plan go together')
    cycles = dict(table=a.svc_cycles, plan=a.svc_plan) if a.svc_cycles else None
    window = dict(plan_sha256=a.window_plan_sha256, bound=True) if a.window_plan_sha256 else None
    if cycles and svc_cycles.load(a.svc_cycles, a.svc_plan)['provisional']:
        raise ValueError(f'svc cycles table {a.svc_cycles} is provisional')
    if a.svc_asbuilt:
        apply_asbuilt_dates(a.svc_asbuilt)
    if a.svc_cut_k is not None:
        set_att_k(a.svc_cut_k)
    if a.svc_loopx and not SVC_LX_PE_N:
        set_loopx(3)
    if a.svc_setap_d is not None or a.svc_ptap_d is not None:
        set_tap_dates(SVC_SETAP_D if a.svc_setap_d is None else a.svc_setap_d, SVC_PTAP_D if a.svc_ptap_d is None else a.svc_ptap_d)
    set_stage_dates(SERVICE_TIMING[a.timing_profile].get('stages', 0))
    owner_epoch = None if a.owner_epoch == 'none' else int(a.owner_epoch)
    sched = json.loads(Path(a.sched).read_text()) if a.sched else None
    die = None
    try:
        import dv_layer_compile as DC
        die = DC.Die(DC.die_tree(DC.DIE_REF, src=a.die_src))
    except Exception as e:    # noqa: BLE001 -- the link ages fall back to the bind9 values
        print('die model unavailable, bind9 link ages:', e)
    muts = (None, 'slot', 'pio_early' if PPATH else 'late') + (('allq_off',) if ALLQ else ())
    if ALLQ and SMT:          # RTLGAP-SUKV: SOT programme negatives (each must FAIL with a target / gather fault)
        muts += ('no_sot', 'so_win_short', 'so_hm_shift')
    if a.compressed_only:     # TOK-DS-CMP: selection negatives (the compressed-row gather must catch them)
        muts = (None, 'sel_id', 'rows_pair', 'pio_early')
    if (a.heads or SVC_H) == 8:   # S81-SVCC-1: the two-pass negatives
        muts += ('hb_swap', 'pass_drop', 'pass_swap', 'more_off')
    for mut in muts:
        job, s = build(a.fixtures, sched, die, tag=a.tag, mutant=mut, owner_epoch=owner_epoch,
                       timing_profile=a.timing_profile, heads=a.heads, so_input_profile=a.so_input_profile, cycles=cycles, window=window)
        rec = bench_image(job, s, Path(a.out) / (mut or 'base'))
        print(mut or 'base', json.dumps({k: rec[k] for k in ('go', 'pv_first', 'done_w', 'done_e', 'frames')}))
    if a.pio_safe:            # a parallel calibration image: PIO a.pio_safe edges later (same programme otherwise)
        job, s = build(a.fixtures, sched, die, tag=a.tag, owner_epoch=owner_epoch, timing_profile=a.timing_profile, pio_extra=a.pio_safe,
                       heads=a.heads, so_input_profile=a.so_input_profile, cycles=cycles, window=window)
        rec = bench_image(job, s, Path(a.out) / 'base_safe')
        print('base_safe', json.dumps({k: rec[k] for k in ('go', 'pio', 'pv_first', 'done_w', 'done_e')}))


if __name__ == '__main__':
    sys.exit(main())
