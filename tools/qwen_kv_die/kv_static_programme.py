#!/usr/bin/env python3
"""KVJ-E item 9 (Q-KVJOIN 10-17): the Qwen3-8B KV-die static programme compiler.

    kv_static_programme.py --out DIR [--ages results/arch/qwen_kv_static_programme_1017/die_ages.json]
                           [--profile die|component] [--epoch 0x0b0b] [--program HOST_IMAGE.hex]

One compile emits every boot-loaded image of the static KV subsystem and the boot-dispatch bundle that
qkd_static_kv_boot_dispatch consumes (targets 1..9 in order, then the ISA target 0, encoded by
tools/qwen_static_kv/program_target_frames.encode_boot_bundle into HOST class-8 frames):

  target 1  layer programme      327 words  36 x 9 roots + digest + epoch + footer (layer_programme.assemble_rows)
  target 2  writer programme     181 words  36 x {t0..t3, stop} + footer QKVPRG36 (qkd_kv_native_programme)
  target 3  ownership            4 words    enter / leave / deadline / seal QKVM (qkd_static_kv_ownership_calendar)
  target 4  landing calendars    192 words  32 groups x 6 (qkd_kv_landing_cal: id, XU, H0, {LD,RC}, K pace, V pace)
  target 5  front calendars      192 words  32 groups x 6 (qkd_kv_front_cal: id, -, H0, -, K pace, V pace)
  targets 6..9 controller cal.   4 x 1024   per stack 32 PCs x 32 words (qkd_controller_hbm_calendar, 16 x 128 b)
  target 0  ISA                  1024 + 8   the installed HOST programme (its digest is the layer image's LP_DIGEST)

plus the attention programme words of qkd_native_attention_programme (compiled_rx_cmd / compiled_tx_first /
compiled_end, fixed by the link; compiled_calendar per context T, the law the N1 generator implements) and the
opentallas.qwen_kv_static.programme.v1 operation list on actual template ports (kv_static.compile_graph input).

Sources composed (no timing is invented here; each constant names its source):
  link        tools/qwen_split/d2d_link_calendar.py --profile program (the same flags as chain/kvsys_prep.sh)
  roots       tools/qwen_static_kv/layer_roots_from_link.py laws (+ the die ages of kv_static_ages.py)
  K / V       tools/qwen_static_schedule/kv_calendar.py (k_streams, pc_schedule, pv16_v_streams, pc_schedule_paced,
              screen_36_capacity, compile_pv16_v) at T = 8192 (the reservation every context fits in)
  attention   tools/qwen_attention_native/attn_calendar.py (w16, G3S2) and compile_native_endpoint.py
  crossing    tools/qwen_static_kv/phase_launch.py (core -> HBM fixed-phase launch law)
  controller  tools/qwen_static_kv/controller_calendar_image.py (Run / compile_image; command words of the
              JEDEC-checked native controller bench run_controller_calendar_native.py)

--profile component reproduces the bench-fed component images (zero die ages, kit QK 34 / RL 21, kit V RL 19, no
crossing): the golden checks in test_kv_static_programme.py compare it to the committed layer image, the native
endpoint compiler and the kv_calendar pacing.  --profile die is the production compile on the die ages.
Status is always COMPILED_NOT_QUALIFIED: the static floorplan, its native benches and TT/FF closure are separate.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
for p in (ROOT, ROOT / 'tools', HERE, ROOT / 'tools/qwen_static_kv', ROOT / 'tools/qwen_attention_native'):
    sys.path.insert(0, str(p))

import attn_calendar as AC                                  # noqa: E402
import kv_qkh_safe32 as QKH32                               # noqa: E402
import compile_native_endpoint as CNE                      # noqa: E402
import controller_calendar_image as CCI                    # noqa: E402
import layer_roots_from_link as LR                         # noqa: E402
import program_target_frames as PTF                        # noqa: E402
from layer_programme import assemble_rows                  # noqa: E402
from tools.qwen_static_schedule import kv_calendar as KC   # noqa: E402
from tools.qwen_kv_die import static_kv_calendar as SKC    # noqa: E402

STACKS = ('WS', 'WN', 'ES', 'EN')
ORDER = SKC.GROUP_ORDER                                     # landing group order inside a stack strip
AGES = 'results/arch/qwen_kv_static_programme_1017/die_ages.json'
# HKV-ASTK 2026-10-18: the expanded ASTK strip (OT_KV_ASTK_EXPAND=1, as kv_static_die: RL 3 die-relayed chain hops, closed
# ctl Z stride 4, distributed e-read qkd_astk_er_chain_st ERL 42) moves the attention calendar by MEASURED shifts relative to
# the RL 1 / ERL 7 strip the attn_calendar laws were measured on (astk_calendar_sweep.sh on the actual strip + mapped SRAM,
# Verilator 5.050): LMAX / EXP / Z (+ the hub ages that follow them), the P.V e-read issue gap and the e-read latency.
# KV-FLOOR1 10-20 (default off): the pair END FLOOR control (ot_qwen_tp8_pv_wide_ctl_tbf, kv_bootage OT_KV_PVFIN_FLOOR):
# both pairs publish on pair 0's issue count, so the compiler law is P1 = P0 (die profile pv_floor)
PV_FLOOR = os.environ.get('OT_KV_PVFIN_FLOOR', '0') == '1'
ASTK_EXPAND = os.environ.get('OT_KV_ASTK_EXPAND', '1') == '1'   # HKV-DIE3 10-19: production default ON (= kv_static_die)
ASTK_LAW = 'results/arch/qwen_kv_die/hkv_astk_calendar_1018/astk_calendar_law.json'


def astk_law():
    law = json.loads((ROOT / ASTK_LAW).read_text())
    if law.get('schema') != 'opentallas.qwen_kv.astk_calendar_law.v1':
        raise ValueError('kv_static_programme: unknown ASTK calendar law schema')
    return law


def astk_pv_gap_shift(T, law):
    """P.V e-read issue gap shift at T: the larger of the measured neighbours (clamped at the measured range)"""
    pts = sorted((int(t), v) for t, v in law['d_pv_gap'].items())
    lo = [v for t, v in pts if t <= T] or [pts[0][1]]
    hi = [v for t, v in pts if t >= T] or [pts[-1][1]]
    return max(lo[-1], hi[0])
# ROOT-QLINE 10-18: the SAME compile as the committed production image rtl/qwen_sys/d2d_static_20261015/d2d_cal_image.svh
# (tools/qwen_split/d2d_cal_image_production.sh, QXF-LINK 6ef1a097f): die seam stages + the LAYERBENCH compiled token path,
# so target 11 (KV sequencer init) loads exactly the calendar the RTL image / D2D_TXDP_K were compiled from.  The old
# '--txd-c 1,1,1,2 --txd-k 1,2,1,1' args predate the compiled TXDP and no longer match the image.
# KV-LINKCFG-MU 10-19: ONE seam source.  The die seam stages are no longer a constant here (it was the stale dv2f14bq / kvs14p
# seam 2,2,2,2,2,2/11,11,9,9,9,11,11 after the pair image moved to the MU release seam): they are read from the D2D_TXDP_C
# record of the BOUND image (LINK_IMAGE), i.e. the stages the strict bind checks against the compute die.v
# (die_params audit (e), record_bundles.seam_stages) and the KV die table (BUNDLE_EQ K.*) the image was compiled for.
# OT_KV_MU=1 binds the MU image d2d_cal_image_mu.svh and compiles with --mu (the token run's MU context slot: K TX +1 entry,
# K TX SEG2 8 -> 9), so the KV link end carries the slot.  link_image_check() proves target 11 == the bound image.
LINK_IMAGE_SU = 'rtl/qwen_sys/d2d_static_20261015/d2d_cal_image.svh'
LINK_IMAGE_MU = 'rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_mu.svh'
LINK_MU = os.environ.get('OT_KV_MU', '0') == '1'
LINK_IMAGE = LINK_IMAGE_MU if LINK_MU else LINK_IMAGE_SU
# KV-EMBWIN16 10-20 (DRIVE-KV decision, KV-CAL15 finding): OT_KV_EMB_WIN=<edges> grows the token-run embedding window
# (d2d_link_calendar --emb-window; L0..L35 and the token period move with it) so the embedding fill meets the row header
# slot on the die relays.  The pair image is the committed d2d_cal_image[_mu]_ew<N>.svh (d2d_cal_image_production.sh with
# D2D_EMB_WINDOW=<N>); both link ends bind it (KV: target 11 + the dcal tile's START / period constants, compute: its
# sequencer).  Default unset = the priced window (272), images unchanged.
LINK_EMB_WIN = os.environ.get('OT_KV_EMB_WIN', '')
if LINK_EMB_WIN:
    if not LINK_EMB_WIN.isdigit():
        raise SystemExit(f'OT_KV_EMB_WIN={LINK_EMB_WIN!r}: an integer edge count expected')
    LINK_IMAGE = LINK_IMAGE.replace('.svh', f'_ew{int(LINK_EMB_WIN)}.svh')
# KV-PROG17 10-20: the r16 attention tile (OT_KV_ATTN_R16=1, kv_static_die.ATTN_R16) moves the K RESULT burst +1 (TX_SHIFT)
# and the K STATUS +213 (STATUS_DELAY) in every layer, so target 11 must load the r16 pair image
# d2d_cal_image[_mu][_ew<N>]_r16.svh (d2d_cal_image_production.sh D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213); fail closed.
LINK_R16 = os.environ.get('OT_KV_ATTN_R16', '0') == '1'
if LINK_R16:
    LINK_IMAGE = LINK_IMAGE.replace('.svh', '_r16.svh')
# The OVL source uses the actual RoPE pair image, not an intermediate scalar variant.
LINK_ROPE_OVL = os.environ.get('OT_KV_ROPE_OVL', '0') == '1'
# RoPE payload/calendar selection is independent of the optional OVL transport.
LINK_ROPE = os.environ.get('OT_KV_ROPE', '0') == '1' or LINK_ROPE_OVL
if LINK_ROPE:
    LINK_IMAGE = LINK_IMAGE.replace('.svh', '_rope.svh')
# TOK-QK 10-25 (opt-in, default unset = unchanged): OT_KV_HEAD_PREP_EDGES=<N> = the pair image was compiled with
# d2d_cal_image_production.sh D2D_HEAD_PREPARE_EDGES=<N> (recurring C->K HEAD_PREP kind-12 slot, RoPE only; the
# qwen_rom_pair_candidate_1024 image the kv44 dcal tile carries uses 12), so the link-calendar rebuild for target 11 adds it.
LINK_HEAD_PREP = os.environ.get('OT_KV_HEAD_PREP_EDGES', '')
if LINK_HEAD_PREP and not LINK_HEAD_PREP.isdigit():
    raise SystemExit(f'OT_KV_HEAD_PREP_EDGES={LINK_HEAD_PREP!r}: an integer edge count expected')
LINK_COMPUTE_RECORD_TXD = os.environ.get('OT_KV_COMPUTE_RECORD_TXD', '')
if LINK_COMPUTE_RECORD_TXD and (not LINK_COMPUTE_RECORD_TXD.isdigit() or
                                not 1 <= int(LINK_COMPUTE_RECORD_TXD) <= 255):
    raise SystemExit('OT_KV_COMPUTE_RECORD_TXD: actual P1 capture age must fit the TXDP byte')
# KV-P6-BOOT 10-23 (opt-in, default unset = unchanged): OT_KV_LINK_IMAGE=<path> binds a CANDIDATE pair image compiled by
# d2d_cal_image_production.sh with the bound KV seam stages (D2D_K_STAGES); link_image_check stays fail-closed on it.
# A candidate image is a PAIR change: the compute die sequencer must bind the same image before a release.
if os.environ.get('OT_KV_LINK_IMAGE'):
    LINK_IMAGE = os.environ['OT_KV_LINK_IMAGE']
if not (ROOT / LINK_IMAGE).is_file():
    raise SystemExit(f'no committed selected pair image {LINK_IMAGE} '
                     f'(MU={int(LINK_MU)}, EMB_WINDOW={LINK_EMB_WIN!r}, '
                     f'R16={int(LINK_R16)}, ROPE_OVL={int(LINK_ROPE_OVL)})')


def image_die_stages(img=None, root=None):
    """the die seam stages a committed d2d_cal_seq_image.py image records (D2D_TXDP_C comment) as a --die-stages string"""
    import ast
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    m = re.search(r"D2D_TXDP_C = 32'h[0-9a-fA-F]+;.*die stages (\{[^}]*\})", txt)
    if not m:
        raise SystemExit(f'kv_static_programme: {img or LINK_IMAGE} records no die stages (recompile it with '
                         'tools/qwen_split/d2d_cal_image_production.sh)')
    sys.path.insert(0, str(ROOT / 'tools' / 'qwen_split'))
    import d2d_link_calendar as _L
    st = ast.literal_eval(m.group(1))
    if set(st) != set(_L.STAGE_NAMES):
        raise SystemExit(f'kv_static_programme: image die stages {sorted(st)} != {_L.STAGE_NAMES}')
    v = [st[k] for k in _L.STAGE_NAMES]
    return ','.join(map(str, v[:6])) + '/' + ','.join(map(str, v[6:]))


def _link_kv_codec():
    """the KV attention codec edges as instantiated in the KV tile source (.LAND(1) -> 2), as the production image"""
    sys.path.insert(0, str(ROOT / 'tools' / 'qwen_layerbench'))
    import layer_compile as _LC
    return str(_LC.kv_codec_edges((ROOT / 'rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k.sv').read_text()))


def image_host_stages(img=None, root=None):
    """TOK-KV-4 10-29: the HOST record relay the image was compiled with (d2d_link_calendar --host-stages), read back from
    its D2D_TXDP_K byte 1 = 2 + host_stages + PR 2, so target 11 is rebuilt with the SAME relay as the bound image."""
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    m = re.search(r"D2D_TXDP_K = 32'h([0-9a-fA-F]+);", txt)
    if not m:
        return 0
    k1 = (int(m.group(1), 16) >> 8) & 0xFF
    if k1 < 4:
        raise SystemExit(f'kv_static_programme: {img or LINK_IMAGE} D2D_TXDP_K port 1 = {k1} < 4 (2 + PR 2)')
    return k1 - 4


def image_emb_stages(img=None, root=None):
    """KV-FN-7 10-31: the embedding provider relay the image was compiled with (d2d_link_calendar --emb-stages), read back
    from its D2D_TXDP_K byte 2 = 1 + emb_stages + PR 2, so target 11 is rebuilt with the SAME K port-2 slots."""
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    m = re.search(r"D2D_TXDP_K = 32'h([0-9a-fA-F]+);", txt)
    if not m:
        return 0
    k2 = (int(m.group(1), 16) >> 16) & 0xFF
    if k2 < 3:
        raise SystemExit(f'kv_static_programme: {img or LINK_IMAGE} D2D_TXDP_K port 2 = {k2} < 3 (1 + PR 2)')
    return k2 - 3


def image_calendar_offset(img=None, root=None):
    """The pair image's signed K-minus-C start offset for native target 11.

    Historical images omit the field and use zero; a malformed explicit field
    fails rather than silently rebuilding another calendar.
    """
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    m = re.search(r"localparam\s+integer\s+D2D_CAL_OFS\s*=\s*([+-]?\d+)\s*;", txt)
    if not m:
        if 'D2D_CAL_OFS' in txt:
            raise SystemExit(f'kv_static_programme: malformed D2D_CAL_OFS in {img or LINK_IMAGE}')
        return 0
    return int(m.group(1))


def image_link_phy(img=None, root=None):
    """PAIR-FDI 12-05: the link PHY hop the pair image was compiled with (its header: // pinreg=1 txl=6 phy=N).

    The image is the one authority (as for CAL_OFS): the native target-11 rebuild, the retirement contract and the
    compute sequencer then share one value.  A header without the field is a historical image = 5.  OT_KV_LINK_PHY, when
    set together with an explicit OT_KV_LINK_IMAGE, must agree with the image: a programme is never compiled against another link than its image.
    """
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    m = re.search(r"^//[^\n]*\bphy=(\d+)", txt, re.M)
    phy = int(m.group(1)) if m else 5
    env = os.environ.get('OT_KV_LINK_PHY')
    if 'OT_KV_LINK_IMAGE' in os.environ and env not in (None, '') and int(env) != phy:
        raise SystemExit(f'kv_static_programme: OT_KV_LINK_PHY={env} but {img or LINK_IMAGE} was compiled at phy={phy}')
    return phy


LINK_DIE_STAGES = image_die_stages()
LINK_HOST_STAGES = image_host_stages()
LINK_EMB_STAGES = image_emb_stages()
LINK_CAL_OFS = image_calendar_offset()
LINK_TXL = 6
LINK_PHY = image_link_phy()
LINK_TOKEN_PATH = 'results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz'
LINK_ARGS = ['--txl', str(LINK_TXL), '--phy', str(LINK_PHY), '--profile', 'program', '--die-stages', LINK_DIE_STAGES, '--kv-codec', _link_kv_codec(),
             '--host-stages', str(LINK_HOST_STAGES), '--emb-stages', str(LINK_EMB_STAGES), '--ofs', str(LINK_CAL_OFS), '--link-handoff', 'results/arch/qwen_split_compute_1014/res_train_decision_1015/decision.json',
             '--pinreg'] + (['--mu'] if LINK_MU else []) + (['--emb-window', str(int(LINK_EMB_WIN))] if LINK_EMB_WIN else []) + (['--rope'] if LINK_ROPE else []) \
    + (['--head-prepare-edges', LINK_HEAD_PREP] if LINK_HEAD_PREP else []) \
    + (['--compute-record-txd', LINK_COMPUTE_RECORD_TXD] if LINK_COMPUTE_RECORD_TXD else [])
# KV-PERIOD 12-03: ONE token period for the pair.  OT_KV_TOKEN_PERIOD = the frame T (run_mu833.sh learns it from the frame
# compiler and refuses a build whose image / programme / frame disagree); the link calendar idles up to it, period-align 1
# (common 833 ps clock).  Unset = the historical 768-padded token path.
if os.environ.get('OT_KV_TOKEN_PERIOD'):
    LINK_ARGS += ['--token-period', str(int(os.environ['OT_KV_TOKEN_PERIOD'])), '--period-align', '1']
#            + --token-path (decompressed in link_calendar)
T_MAX = 8192
CONTROLLER_CORE = os.environ.get('OT_KV_CONTROLLER_CORE', '0') == '1'
# Equal625/625 values are dimensionless phase ticks, not physical ps.
# The owner core-clock contract is exactly833.000ps (see kv_params below).
CORE_U, HBM_U = 625, (625 if CONTROLLER_CORE else 768)
XU_STRICT = CORE_U + 1          # phase launch: toggle 1 core edge after capture; first HBM edge strictly after it
LAUNCH_HBM_EDGES = 3            # phase launch: output register first_hbm + 2; front / controller go_q one edge later
CAL_PIN_EDGES = 2               # qkd_controller_hbm_calendar: event pin edge = captured go + start + 2
PUT_AFTER_GO = KC.SOURCED['put_after_go_hbm']
# controller command template (run_controller_calendar_native.py, checked against the JEDEC core): per pass a
# layer-row descriptor and a second command ahead of the RD reservation, at the bench's own leads.
LD_RETURN_BASE = 2                                          # return slot input flop + output flop (KV-R5F-BENCH, tools/qwen_kv_die/ld_bench)
K_CMDS = [(-110, dict(command=(256 << 20) | 1, layer_row=True)), (-40, dict(command=(1 << 31) | 1))]
V_CMDS = [(-400, dict(command=(512 << 33) | (768 << 20) | 1, layer_row=True)), (-300, dict(command=(1 << 31) | 1))]
# (the V pass keeps the bench's own leads: the K leads -110 / -40 fail the JEDEC core bench at the first V RD;
#  compile_image refuses any lead that lands on a K RD reservation edge)
# Decision 14: the die-clock controller needs K 8-on/3-off to stay below the
# 0.73-column/cycle DFI budget.  Keep legacy images reproducible; release rebinds
# select the new shape explicitly and must requalify the resulting controller image.
def rd_shape_env(name, default):
    raw = os.environ.get(name)
    if raw is None:
        return default
    try:
        burst, gap = (int(x) for x in raw.split(','))
    except (TypeError, ValueError):
        raise ValueError(f'{name}={raw!r}: expected burst,gap') from None
    # controller calendar Run encoding: burst 1..16, gap 0..255.
    if not 1 <= burst <= 16 or not 0 <= gap <= 255:
        raise ValueError(f'{name}={raw!r}: burst must be 1..16, gap 0..255')
    return burst, gap


RD_SHAPE_K = rd_shape_env('OT_KV_RD_SHAPE_K', (8, 3) if CONTROLLER_CORE else (8, 2))
RD_SHAPE_V = rd_shape_env('OT_KV_RD_SHAPE_V', (8, 6) if CONTROLLER_CORE else (8, 3))
CMD_LEAD = 118                  # first K RD reservation at 120: the K layer-row descriptor at 10 and the second command at 80, as the JEDEC bench
WRITER_STOP_AFTER = 5           # tb_qkd_kv_native_programme: stop 5 edges after the last word (RTL minimum 3)
FOOTER_WRITER = 0x514b565052473336
OWN_SEAL = 0x514b564d

if CONTROLLER_CORE:
    # Preserve physical HBM timing; only registered pipeline stages stay in cycles.
    # The source controller RL is 23 x1024 ps. Native controller rebind must use
    # the same rounded-up physical limits; this compile remains unqualified.
    ratio = KC.SOURCED['hbm_ps'] / 833.0
    KC.SOURCED = dict(KC.SOURCED, core_ps=833.0, hbm_ps=833.0,
                      rd_landing_nominal_hbm=4 + math.ceil(23 * ratio) + 5,
                      front_window_hbm=math.ceil(26 * ratio))
    K_CMDS = [(-math.ceil(-o * ratio), kw) for o, kw in K_CMDS]
    V_CMDS = [(-math.ceil(-o * ratio), kw) for o, kw in V_CMDS]
    CMD_LEAD = math.ceil(CMD_LEAD * ratio)

# PCC-RF4 12-25: controller cores with the static window and the read-banks-first refresh order (rf_kv4_static_window.py).
# The controller calendar starts CTRL_LEAD edges before the K fetch root: a bank refresh that began just before the layer
# (tRFCpb 241 edges at 833 ps) is over before the first K row command, reads and landing keep their absolute edges.
# The write window opens STATIC_AFTER edges after the last V read; without it a KV write or embedding read is a fault.
# Measured on the core RTL (tb_kv_window_all, 128 start points a value): +192 one fault, +208 .. +304 none.
PCC_RF4 = os.environ.get('OT_KV_PCC_RF4', '0') == '1'
CTRL_LEAD_MIN, CTRL_LEAD_DEFAULT = 224, 240
STATIC_AFTER = 15               # window entry: edges after the last V RD reservation
STATIC_MIN = 450                # shortest write window: four waiting KV words behind a bank refresh (measured: 300 fails 34 of 1,024 runs, 350 none of 2,048)
# A layer's reads bring some banks of a refresh round forward; until the order is normal again a code and a scale bank can lie two
# refreshes apart and the scale read takes up to 644 edges (limit ES_CFG_CTRL_LAT 535).  EMB_DISTURBED = the latest issue, edges
# after the last K/V access, at which that was seen; in normal order no pair the endpoint sends lies two apart (kv_context/run_emb_after_kv.sh).
EMB_DISTURBED = 1220
EMB_SETTLE = -(-EMB_DISTURBED * 5 // 4)     # smallest distance a frame may have: 25 % more
# Two tokens' embedding reads less than about 180 edges apart (late up to 144 measured + 25 %) can meet the same way; no check of its
# own, because controller_frame_check keeps two controller calendars `busy` edges apart, far more than that.


def ctrl_lead(rf4=None, raw=None):
    """edges between the controller calendar root (ctrl_go) and the K fetch root (kgo)"""
    rf4 = PCC_RF4 if rf4 is None else rf4
    raw = os.environ.get('OT_KV_CTRL_LEAD') if raw is None else raw
    if not rf4:
        if raw not in (None, '', '0'):
            raise ValueError('OT_KV_CTRL_LEAD needs OT_KV_PCC_RF4=1: the earlier cores fault at every lead')
        return 0
    if not CONTROLLER_CORE:
        raise ValueError('OT_KV_PCC_RF4=1 needs the common clock controller (OT_KV_CONTROLLER_CORE=1)')
    v = CTRL_LEAD_DEFAULT if raw in (None, '') else int(raw)
    if v < CTRL_LEAD_MIN:
        raise ValueError(f'controller lead {v} < {CTRL_LEAD_MIN}: a refresh before the layer can cover the first K read')
    return v


CTRL_LEAD = ctrl_lead()


def hbm_early(raw=None, lead=None):
    """OT_KV_HBM_EARLY: edges by which all PC reads start before the K / V fetch roots ask for them (long lanes PC <-> HBM PHY).
    The controller lead has to grow by the same amount: the first K read keeps its distance to ctrl_go, and so to a refresh before the layer."""
    raw = os.environ.get('OT_KV_HBM_EARLY') if raw is None else raw
    lead = CTRL_LEAD if lead is None else lead
    v = 0 if raw in (None, '') else int(raw)
    if v < 0:
        raise ValueError(f'OT_KV_HBM_EARLY={v}: 0 or more edges')
    if v and lead - v < CTRL_LEAD_MIN:
        raise ValueError(f'OT_KV_HBM_EARLY={v} needs OT_KV_CTRL_LEAD of at least {CTRL_LEAD_MIN + v}, compiled {lead}')
    return v


HBM_EARLY = hbm_early()


def group_lead(rel):
    """edges from the refresh decision to kgo the group starts may count on: early reads use up the first HBM_EARLY of them"""
    return rel['kgo'] - rel['ctrl_go'] - HBM_EARLY


def hbm_rounds(bus_groups):
    """{PC: read command to data} on the lanes of the bind, checked with the early reads and PHY registers of this compile"""
    from tools.qwen_kv_die import kv_group_start as GS
    return GS.hbm_round(bus_groups, HBM_EARLY, HBM_PHY_REGS)


# registers inside the HBM PHY macro between command and data pins, on top of the lanes and of the 29 edges of the benched model.
# Not known for the real macro: 0 is an assumption, and every image records it.
HBM_PHY_REGS = int(os.environ.get('OT_KV_HBM_PHY_REGS') or 0)
if HBM_PHY_REGS < 0:
    raise ValueError(f'OT_KV_HBM_PHY_REGS={HBM_PHY_REGS}: 0 or more registers')

# KV-PC-LDPR 12-25: PC cores that read only the rows of the running context (rf_kv5_context.py; landing group with
# qkd_static_kv_boot_cdc_ctx).  The two row descriptors and the two read runs of every PC programme carry the context mark;
# the cores use their go two edges later, because the row counts of the context are registered.
PCC_CTX = os.environ.get('OT_KV_PCC_CTX', '0') == '1'
if PCC_CTX and not PCC_RF4:
    raise ValueError('OT_KV_PCC_CTX=1 needs OT_KV_PCC_RF4=1 (the rf5 cores are built on the static window cores)')
CTX_PIN_EDGES = 4               # rf5 qkd_controller_context_calendar: event pin edge = captured go + start + 4
CTX_SPACING = 4                 # edges between two columns of one bank group at 833 ps
CTX_FIRST = 12                  # first command of a calendar, whatever the shift of the group: it closes the last write window


def pc_programme(k_issue, v_issue, k_edge, v_edge, context=None):
    """the programme of one PC: K and V read runs from k_edge / v_edge (edges after the captured ctrl_go) and their command
    template.  context = (stack, group) marks it for the rf5 cores.  Returns (compiled image, runs, window opening or 0)."""
    kr = runs_from_edges(k_issue, k_edge - k_issue[0], 1)
    vr = runs_from_edges(v_issue, v_edge - v_issue[0], 1)
    k0, v0 = kr[0].edge, vr[0].edge
    kc = [CCI.Run(k0 + o, **kw) for o, kw in K_CMDS]
    vc = [CCI.Run(v0 + o, **kw) for o, kw in V_CMDS]
    # the first command of a calendar stays at its edge right after the start: it closes the last layer's window
    kc[0] = CCI.Run(kc[0].edge - CTRL_LEAD, **K_CMDS[0][1])
    win = [CCI.Run(v0 + v_issue[-1] - v_issue[0] + STATIC_AFTER, mask=2)] if PCC_RF4 else []
    kw = {}
    if context is not None:
        if kc[1].edge <= CTX_FIRST:
            raise ValueError(f'second K command {kc[1].edge} edges after ctrl_go, not behind the first ({CTX_FIRST}): lead too small for this group')
        kc[0] = replace(kc[0], edge=CTX_FIRST)
        for name, r in (('K', kr), ('V', vr)):
            if len(r) != 1 or r[0].count != 256:
                raise ValueError(f'{name} reads of the context cores must be one run of 256 rows, got {[x.count for x in r]}')
        kc[0], kr = replace(kc[0], context_mode=1, context_descriptor=True), [replace(kr[0], context_mode=1)]
        vc[0], vr = replace(vc[0], context_mode=2, context_descriptor=True), [replace(vr[0], context_mode=2)]
        kw = dict(context=(8192, *context), pin_edges=CTX_PIN_EDGES, spacing=CTX_SPACING)
    runs = sorted(kc + vc + kr + vr + win, key=lambda r: r.edge)
    z = CCI.compile_image(runs, deadline=65535, capacity=16, **kw)
    want = {k0 + (e - k_issue[0]) for e in k_issue} | {v0 + (e - v_issue[0]) for e in v_issue}
    if {e for e, ev in z['events'].items() if ev['mask'] == 1} != want:
        raise ValueError('controller RD reservations differ from the kv_calendar issue edges')
    return z, runs, k0, v0, win[0].edge if win else 0


def group_start_doc():
    """OT_KV_GROUP_START = file of kv_group_start.py propose, OT_KV_BUS_GROUPS = the lane table it was made for: K / V roots and one start shift
    per PC group.  None = one start for all groups (old images; a hub bind compiled that way loses K rows in most groups)."""
    path = os.environ.get('OT_KV_GROUP_START', '')
    if not path:
        return None
    bus = os.environ.get('OT_KV_BUS_GROUPS', '')
    if not bus:
        raise ValueError('OT_KV_GROUP_START needs OT_KV_BUS_GROUPS (the lane table of the bound plan)')
    from tools.qwen_kv_die import kv_group_start as GS
    if not PCC_CTX:
        raise ValueError('OT_KV_GROUP_START is benched on the context cores only (OT_KV_PCC_RF4=1 OT_KV_PCC_CTX=1)')
    if (RD_SHAPE_K, RD_SHAPE_V) != (GS.K_SHAPE, GS.V_SHAPE):
        raise ValueError(f'OT_KV_GROUP_START needs read shapes K {GS.K_SHAPE} V {GS.V_SHAPE}, compiled K {RD_SHAPE_K} V {RD_SHAPE_V}')
    return GS.load(path, bus)


def pc_start_shift(group_start):
    """{physical PC: start shift}: the PC number follows GROUP_ORDER, not the group number"""
    return {SKC.physical_pc(s, g, q): group_start[f'{stn}_{g}']['shift'] if group_start else 0
            for s, stn in enumerate(STACKS) for g in range(8) for q in range(4)}


def pv_start_by_context(pr, service_end):
    """{T: PV_START as the bound generator counts it (PV_LAG inside)}.  A fixed start holds every context at 1024 + PV_START_FIX; the result
    slot does not move, so R shrinks by the same amount and must still cover both pair passes (pvfin joins on max(P0, P1, R))."""
    fix, out = pr.get('pv_start_fix', 0), {}
    for T in range(1, T_MAX + 1):
        c = attention_calendar(T, pr, service_end)
        own = c['PV_START'] + pr.get('pv_lag', 0)
        out[T] = max(own, 1024 + fix) if fix else own
        if c['R'] - (out[T] - own) < max(c['P0'], c['P1']):
            raise ValueError(f'context {T}: V pass held to {out[T]} leaves R {c["R"] - (out[T] - own)}, the pair passes need {max(c["P0"], c["P1"])}')
    return out


def controller_frame_check(rows, gaps, starts, period, busy, fetch=None, window=None, age=0, last_write=None):
    """Interleaved users share the PC controllers.  Refuse a frame in which a controller calendar starts before the last one
    is done and its write window was open STATIC_MIN edges (busy = edges ctrl_go -> that point), or in which a token's
    embedding fetch [begin + fetch[0], begin + fetch[1]) does not lie inside an open window (window = ctrl_go -> open;
    age = edges ctrl_go -> controller, so a calendar closes the window at ctrl_go + age), or starts less than EMB_SETTLE edges
    after the last K/V access any user can have at the controllers (window open + STATIC_MIN: the waiting writes are done)."""
    from tools.qwen_static_schedule import mu_calendar as MC
    _, _, _, gos, begins = MC.kv_programme_events(rows, gaps, starts, period, detail=True)
    go = sorted({c % period for c, _, _, _, root in gos if root == 'ctrl_go'})
    n = sum(1 for g in gos if g[4] == 'ctrl_go')
    if len(go) != n:
        raise MC.ScheduleError('two controller calendars start on one edge')
    gap = min((b - a) for a, b in zip(go, go[1:] + [go[0] + period]))
    if gap < busy:
        raise MC.ScheduleError(f'controller calendars {gap} edges apart, a layer holds the PC controllers for {busy}')
    room = quiet = None
    if fetch is not None:
        for u, _, s, b in begins:
            if s != 1:
                continue
            b0 = (b + fetch[0]) % period
            before = min((b0 - g - age) % period for g in go)            # since the last calendar reached the controllers
            after = min((g + age - b0) % period or period for g in go)   # until the next one does
            m = min(before - window, after - (fetch[1] - fetch[0]) - 1)
            room = m if room is None else min(room, m)
            if m < 0:
                raise MC.ScheduleError(f'user {u}: embedding fetch outside the write window by {-m} edges')
            q = before - window - STATIC_MIN
            quiet = q if quiet is None else min(quiet, q)
            if q < EMB_SETTLE:
                raise MC.ScheduleError(f'user {u}: embedding fetch {q} edges after the last K/V access, the refresh order needs {EMB_SETTLE} '
                                       f'(measured {EMB_DISTURBED} + 25 %)')
    return dict(controller_starts=n, closest=gap, busy=busy, fetch_room=room, fetch_quiet=quiet)



def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _sfi():
    s = importlib.util.spec_from_file_location('sys_face_image', ROOT / 'tools/qwen_split/sys_face_image.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def attn_r16():
    """KV-BIND4 10-19 (kv_static_die.ATTN_R16): (rx edges, tx shift, STATUS_DELAY) of the bound r16 attention tile"""
    from tools.qwen_kv_die import kv_static_die as KSD
    if not getattr(KSD, 'ATTN_R16', False):
        return dict(on=False, rx_edges=0, tx_shift=0, status_delay=0)
    # hub_C with boot values: STATUS_DELAY is a field of the same value file, no parameter of the tile
    path = os.environ.get('OT_KV_HUB_BOOT_VALUES', '')
    v = json.loads(Path(path).read_text()) if path and path != 'none' else None
    return dict(on=True, rx_edges=KSD.ATTN_R16_RX_EDGES, tx_shift=KSD.ATTN_R16_TX_SHIFT,
                status_delay=v.get('values', v)['STATUS_DELAY'] if v else KSD.ATTN_R16_PARAMS['STATUS_DELAY'])


def link_token_path():
    """(bytes, record) of the QC die's compiled token path (layer times) the link calendar is laid out on.
    D2D_TOKEN_PATH = the released file (json or json.gz), the variable d2d_cal_image_production.sh reads too, and
    D2D_TOKEN_PATH_SHA256 = its released full sha: a file of another sha stops the compile.  Neither set = the 10-18
    estimate LINK_TOKEN_PATH (QC layer 6,842 clocks), recorded as such: no final image."""
    import gzip
    import hashlib
    path, want = os.environ.get('D2D_TOKEN_PATH', ''), os.environ.get('D2D_TOKEN_PATH_SHA256', '').lower()
    if os.environ.get('OT_KV_FINAL_IMAGE', '0') == '1' and not want:
        raise ValueError('OT_KV_FINAL_IMAGE=1: a final image needs the released QC token path (D2D_TOKEN_PATH, D2D_TOKEN_PATH_SHA256)')
    if os.environ.get('OT_KV_FINAL_IMAGE', '0') == '1' and not os.environ.get('OT_KV_TOKEN_PERIOD'):
        raise ValueError('OT_KV_FINAL_IMAGE=1: a final image needs OT_KV_TOKEN_PERIOD, without it link and frame are not compared')
    if bool(path) != bool(want):
        raise ValueError('D2D_TOKEN_PATH and D2D_TOKEN_PATH_SHA256 go together: the released QC token path and its sha')
    src = Path(path) if path else ROOT / LINK_TOKEN_PATH
    raw = (src if src.is_absolute() else ROOT / src).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if want and got != want:
        raise ValueError(f'D2D_TOKEN_PATH {path}: sha256 {got}, released is {want}')
    data = gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw
    return data, dict(path=path or LINK_TOKEN_PATH, sha256=got, released=bool(want))


def one_period(program, frame, image_text):
    """every place of this compile that holds the pair's token period or its layer starts, against the link calendar: the multi-user frame
    (its spacing checks and the host start times) and the pair image, from which both glue ROMs and sys_c's profile ROM are filled -> record; a difference stops.
    The QC command calendar, the face's starts and the finished ROM profiles are not part of this compile: xdie_period_check.py R2, R5..R7."""
    from tools.qwen_static_schedule import xdie_period_check as XP
    T, img = program['token_period'], XP.parse_image(image_text)
    got = dict(link_calendar=T, pair_image=img.get('D2D_TOKEN_PERIOD'))
    if frame:
        got.update(multi_user_frame=frame['T'], multi_user_frame_H_by_F=frame['H'] / frame['F'])
    bad = [f'{k} {v}' for k, v in got.items() if v != T]
    want = [0] + [x['start'] for x in program['layers'][1:]]         # START[0] = 0: the token run itself (d2d_cal_seq_image.py)
    have = XP.starts_of(img)
    if want != have:
        d = [i + 1 for i, (a, b) in enumerate(zip(want, have)) if a != b]
        bad.append(f'pair image layer starts differ in {len(d)} layers, first {d[:3]}')
    if bad:
        raise ValueError(f'the pair has ONE token period, link calendar {T}: ' + '; '.join(bad))
    return dict(got, layer_starts_equal=True)


def final_check(report, period):
    """is this compile's report that of a final image for the token period?  It reads only what was written, so a step that was left out
    shows as a missing or different number -> [faults], empty = yes"""
    k, bad = report.get('link') or {}, []
    if not (k.get('token_path') or {}).get('released'):
        bad.append(f'QC token path is not the released file: {k.get("token_path")}')
    one = k.get('one_period') or {}
    for name, v in (('link.token_period', k.get('token_period')), ('mu_frame.T', (report.get('mu_frame') or {}).get('T')),
                    *((f'one_period.{n}', one.get(n)) for n in ('link_calendar', 'pair_image', 'multi_user_frame', 'multi_user_frame_H_by_F'))):
        if v != period:
            bad.append(f'{name} {v}, period {period}')
    if one.get('layer_starts_equal') is not True:
        bad.append('layer starts of pair image and link calendar not compared')
    run, made = k.get('attention_run_layer1'), k.get('group_start_run')
    if run is None or made != run:
        bad.append(f'group starts stand on attention run {made}, the compile runs at {run}')
    return bad


def final_stop(report):
    if not os.environ.get('OT_KV_TOKEN_PERIOD'):
        raise ValueError('a final image needs OT_KV_TOKEN_PERIOD: without it link and frame are not compared')
    bad = final_check(report, int(os.environ['OT_KV_TOKEN_PERIOD']))
    if bad:
        raise ValueError('FINAL_CHECK FAIL: ' + '; '.join(bad))
    print('FINAL_CHECK PASS')


def link_calendar(workdir, status_delay=0, attn_tx_shift=None, attn_service_pad=None):
    """attn_tx_shift None = the bound attention tile's TX shift (KV-BIND4 r16: +1 on the K RESULT burst / STATUS);
    attn_service_pad None = OT_KV_ATTN_SERVICE_PAD (default 0), an int = that pad (service_slot_pad's base slot)"""
    if attn_tx_shift is None:
        attn_tx_shift = attn_r16()['tx_shift']
    if attn_service_pad is None:
        attn_service_pad = int(os.environ.get('OT_KV_ATTN_SERVICE_PAD', '0'))
    out = Path(workdir) / 'cal'
    tp = Path(workdir) / 'token_path_compiled.json'
    tp_data, tp_rec = link_token_path()
    tp.write_bytes(tp_data)
    p = subprocess.run([sys.executable, str(ROOT / 'tools/qwen_split/d2d_link_calendar.py'), '--out', str(out)] + LINK_ARGS
                       + ['--token-path', str(tp), '--status-delay', str(status_delay)]
                       + (['--attn-service-pad', str(attn_service_pad)] if attn_service_pad else [])
                       + (['--attn-tx-shift', str(attn_tx_shift)] if attn_tx_shift else []),
                       cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit('link calendar compile failed: ' + p.stderr[-2000:])
    return dict(json.loads((out / 'calendar.json').read_text()), token_path_input=tp_rec)


LINK_CFG_TARGET, LINK_CFG_WORDS = 11, 66


def link_cfg_words(caldir, end='K', base_seg=2):
    """KVJ-SMALL 10-17: boot dispatcher target 11 (qkd_static_kv_boot_dispatch LINKCFG=1) for the KV link end's cfg port.
    Words in the calendar sequencer's init order (ot_qwen_d2d_cal_seq): TX entry i, RX entry i (i = 0..31), then the TX and
    RX segment-1 bases.  The KV sequencer runs ADM=1, so its init bases are the admission segment (seg2); data[63:32] = 0."""
    cd = Path(caldir)
    rd = lambda f: [int(x, 16) for x in (cd / f).read_text().split()]
    tx, rx = rd(f'cal_{end}_tx.memh'), rd(f'cal_{end}_rx.memh')
    if len(tx) != 32 or len(rx) != 32:
        raise ValueError('link calendar image must have 32 TX and 32 RX entries')
    sfx = f'_seg{base_seg}'
    words = [w for i in range(32) for w in (tx[i], rx[i])] + [rd(f'cal_{end}_tx{sfx}.memh')[0], rd(f'cal_{end}_rx{sfx}.memh')[0]]
    if len(words) != LINK_CFG_WORDS or any(not 0 <= w < 1 << 32 for w in words):
        raise ValueError('link cfg image: 66 words of 32 bits expected')
    return words


def image_link_cfg_words(img=None, end='K', root=None):
    """the 66 target-11 words a committed sequencer image implies for the KV end (the qkd_d2d_cal_seq init stream with
    ADM=1: TX i, RX i for i = 0..31, then the admission-segment TX / RX bases)"""
    import re
    txt = ((root or ROOT) / (img or LINK_IMAGE)).read_text()
    val = lambda n: int(re.search(rf"{n} = \d+'h([0-9a-fA-F]+);", txt).group(1), 16)
    tx, rx = val(f'D2D_CAL_{end}_TX_IMG'), val(f'D2D_CAL_{end}_RX_IMG')
    return [w for i in range(32) for w in ((tx >> 32 * i) & 0xffffffff, (rx >> 32 * i) & 0xffffffff)] + \
        [val(f'D2D_CAL_{end}_TX_SEG2'), val(f'D2D_CAL_{end}_RX_SEG2')]


def link_image_check(words, cal=None, img=None, root=None):
    """KV-LINKCFG-MU 10-19: target 11 must be the bound image's K calendar word for word (fail closed).  Also records the
    KV TXDP the compile implies with the die's own attention codec against the image's D2D_TXDP_K (a codec disagreement
    changes TXDP_K and the compute C RX image, never the K words: reported, not hidden)."""
    import re
    img = img or LINK_IMAGE
    want = image_link_cfg_words(img, root=root)
    diff = [i for i, (a, b) in enumerate(zip(words, want)) if a != b] + ([len(want)] if len(words) != len(want) else [])
    if diff:
        raise ValueError(f'target 11 differs from {img} at word(s) {diff[:8]} (MU {LINK_MU}, die stages {LINK_DIE_STAGES}): '
                         'the link end would load another calendar than the bound sequencer image')
    rec = dict(image=img, mu=LINK_MU, die_stages=LINK_DIE_STAGES, words=len(words), equal=True)
    if cal is not None and cal.get('txd'):
        sys.path.insert(0, str(ROOT / 'tools' / 'qwen_split'))
        import d2d_link_calendar as _L
        txt = ((root or ROOT) / img).read_text()
        rec.update(txdp_k_image=int(re.search(r"D2D_TXDP_K = 32'h([0-9a-fA-F]+);", txt).group(1), 16),
                   txdp_k_die_codec=_L.txdp_word(cal['txd']['K']), kv_codec=int(_link_kv_codec()))
        rec['txdp_k_agree'] = rec['txdp_k_image'] == rec['txdp_k_die_codec']
        if not rec['txdp_k_agree']:
            raise ValueError(f"target 11 TXDP codec differs from {img}: image {rec['txdp_k_image']:#010x}, die {rec['txdp_k_die_codec']:#010x}; recompile both pair images for the die codec")
    return rec


ES_CFG_TARGETS, ES_CFG_WORDS = (12, 13), (1024, 8)
ES_CFG_CTRL_LAT = 92          # KVJ-C3 bench model of the controller es -> er latency (open: measured per-PC value owed)
# PCC-RF4 12-25: worst controller es -> er latency measured on the core RTL behind a per-bank refresh (code read 378, scale
# read ES_SCALE_GAP edges behind it 428; 3,072 runs over 32 PCs), with reserve
ES_CTRL_LAT_MEASURED, ES_CTRL_LAT_RESERVE, ES_SCALE_GAP = 428, 1.25, None
if os.environ.get('OT_KV_PCC_RF4', '0') == '1':
    ES_CFG_CTRL_LAT, ES_SCALE_GAP = math.ceil(ES_CTRL_LAT_MEASURED * ES_CTRL_LAT_RESERVE), 8


def es_cfg_words(ctrl_lat=ES_CFG_CTRL_LAT, relay=(0, 0, 0, 0), return_relay=(0, 0, 0, 0), chain=None):
    """KVJ-SMALL b2 10-17: boot dispatcher targets 12 / 13 (qkd_static_kv_boot_dispatch ESCFG=1) for the shared boot bus
    of qkd_kv_es_fan_root + qkd_embedding_static_join4_cal (KVJ-C3).  Image = kvjc3_pc_chain.boot_words.  Target 12 word
    a = {stack[1:0], pc[4:0], reg[2:0]} (the dispatcher's es_cfg_addr = a[7:0]; data[17:16] = stack is checked against
    a[9:8]); target 13 word a = beat segment a (8 words, unused segments {len 0, off 0} = never a slot)."""
    import kvjc3_pc_chain as C3
    cal = C3.emb_calendar(ctrl_lat, list(relay), return_relay=return_relay, scale_gap=ES_SCALE_GAP, chain=chain)
    if chain is not None:       # a bound die: its PC cores must hold the reads this calendar has out at once
        C3.require_endpoints(cal)
    else:
        print(f'WARNING: endpoint form not checked: no PC chain table (OT_KV_PC_CHAIN), so this image names no PC cores; its embedding '
              f'calendar has {C3.open_reads(cal)} read(s) out at one PC (kvjc3_pc_chain.require_endpoints)', file=sys.stderr)
    words = C3.boot_words(cal)
    pc, beat = [None] * ES_CFG_WORDS[0], [(1 << 62)] * ES_CFG_WORDS[1]
    for addr, data in words:
        if data >> 62 == 0:
            a = (((data >> 16) & 3) << 8) | addr
            if pc[a] is not None or data >> 18:
                raise ValueError(f'es cfg: PC word {a} duplicated or malformed')
            pc[a] = data
        elif data >> 62 == 1:
            if addr > 7 or (data >> 24) & ((1 << 38) - 1):
                raise ValueError(f'es cfg: beat segment word {addr} malformed')
            beat[addr] = data
        else:
            raise ValueError('es cfg: boot word targets only 0 (root) / 1 (join4_cal)')
    if any(w is None for w in pc):
        raise ValueError('es cfg: the 128 x 8 PC player constants must all be present')
    return pc, beat


# ---- profile: every age the compile uses -----------------------------------------------------------------------------
def _face_land():
    """HKV-RSTCAP 10-19: kvs_attn_fl lands i_ctl (+1: every lprg -> attention launch one edge earlier = att + 1) and fin
    (+1: F_DLY + 1); every _fl tile releases reset +3 edges later (startup only; checked against the region hold budget).
    HKV-DIE3 10-19: per tile -- only the SELECTED tiles (kv_static_die.FACE_LAND_SEL) add their edges."""
    from tools.qwen_kv_die import kv_static_die as KSD
    sel = sorted(getattr(KSD, 'FACE_LAND_SEL', set(KSD.FACE_LAND_TILES) if KSD.FACE_LAND else set()))
    if not sel:
        return dict(enabled=False, selected=[], i_ctl=0, fin=0, rst_release_max=0)
    t = {k: KSD.FACE_LAND_TILES[k] for k in sel}
    rr = max(v['rst_release'] for v in t.values())
    if rr > KSD.FACE_LAND_RST_BUDGET:
        raise ValueError(f'face_land reset release +{rr} exceeds the region hold budget {KSD.FACE_LAND_RST_BUDGET}')
    a = t.get('kvs_attn', {})
    return dict(enabled=True, selected=sel, i_ctl=a.get('i_ctl', 0), fin=a.get('fin', 0), rst_release_max=rr,
                F_DLY_delta=a.get('fin', 0), tiles=sel,
                rst_release={k: v['rst_release'] for k, v in t.items()})


def hroot_landing(ksd=None):
    """Increment over the unlanded HROOT, per actual selected RTL implementation.

    Gather is an observer transport age, not an extra compute cycle. Its
    boot/ownership qualification still requires the die observer deadline audit.
    Do not use this delta model as proof of the unlanded die's absolute ages.
    """
    if ksd is None:
        from tools.qwen_kv_die import kv_static_die as ksd
    if not ksd.HROOT_LAND:
        return dict(chain=0, fan=0, gather=0, embedding=0)
    if ksd.HROOT_S32:
        raise ValueError('HROOT safe32 is retired; no production calendar law')
    if ksd.HROOT_ESH_MOD != 'qkd_kv_es_fan_stack_bl' or ksd.HROOT_RLY_MOD != 'qkd_kv_stack_relays_l':
        raise ValueError('HROOT landing implementation has no executable calendar law')
    return dict(chain=1, fan=1, gather=1, embedding=1)


# ---- KV-CAL15 10-20: ONE registry of the per-tile cycle deltas the die schedule admits (route A GEN9 strict source) -----
# Every flag below changes a tile's edge count; the compiler takes each delta exactly once, here, and the compile records
# them (compile_all()['cal_deltas']).  DRIVE-KV 10-20: the structurally safe variant + its cycles, priced, instead of waivers.
#   hroot     OT_KV_HROOT_LAND=1 (qkd_kv_es_fan_stack_bl / qkd_kv_stack_relays_l): chain +1 (es head h -> o_pc: PC players
#             and the join beat calendar via es_cfg relay), fan +1 (group launch age: pr['groups']), gather +1 (observer
#             transport only), embedding return +1 (es_cfg return_relay).  Law = hroot_landing (Codex 740bde993).
#   emb_join  OT_KV_EMB_PJ=1 (qkd_embedding_static_join4_cal PIPE_JOIN=1, KV-EMB4 z3): every join word / fault +1 edge after
#             the beat slot; the beat calendar (target 13) is unchanged, the row fill completes +1 later (emb_fill below).
#   ctl_own   OT_KV_CTL_C32=1|2 (qkd_static_kv_ownership_calendar_mu_c32 PIPE 1 SAFE 1, KV-CTL10): the enter / leave
#             drain guards sample &group_drained 2 edges earlier (guard at root - 2 on a one-edge-older AND) -> the
#             leave root (target 3 word 1) moves +2 so the drain / quiet margin of the BA tile is preserved; enter stays 3
#             (its guard samples the idle pre-token state; enter checks only the host -> native transition).
#             u_boot SRQ 2: setup_ready +2 boot edges -- HOST boot boundary (elastic, off-die), no static consumer.
#   ahub      OT_KV_AHUB_PAD=1 (+ OT_KV_AHUB_OFS): the hub view's fixed AP_OFS / FR_OFS; the generator pads ap_<st> /
#             ks_ahfr up to them (kv_bundle_eq) and kv_static_params AHUB_OFS_BOUND proves table == binding == kit:
#             0 compiler edges (the attention calendar already runs at the hub's offsets; fr_ofs read from the binding).
#   seam      OT_KV_SEAM_PIN=1: the K seam is padded to the PAIR image (TXDP_K 22 by contract, KV-D2D3): 0 compiler edges;
#             link_image_check stays fail-closed on the bound image.
CTL_OWN_GUARD_LEAD = 2
CAL_DELTAS_ZERO = dict(hroot=dict(chain=0, fan=0, gather=0, embedding=0), emb_join=0, ctl_own_leave=0, ctl_boot_setup_ready=0,
                       ahub=dict(compiler_edges=0, pad=False), seam=dict(compiler_edges=0, pin=False))


def final_reset_calendar():
    path = os.environ.get('OT_KV_FINAL_RESET_CALENDAR')
    if not path: return None
    data = json.loads(Path(path).read_text())
    if data.get('schema') != 'opentallas.kv_final_reset_stations.v1':
        raise ValueError('unknown final reset station calendar')
    return dict(data, ledger_path=path)


def cal_deltas(ksd=None):
    env = os.environ.get
    ctl = env('OT_KV_CTL_C32', '0')
    if ctl not in ('0', '1', '2'):
        raise ValueError(f'OT_KV_CTL_C32={ctl!r}: no calendar law')
    hl = hroot_landing(ksd)
    deltas = dict(hroot=hl, emb_join=1 if env('OT_KV_EMB_PJ', '0') == '1' else 0,
                ctl_own_leave=CTL_OWN_GUARD_LEAD if ctl != '0' else 0, ctl_boot_setup_ready=2 if ctl != '0' else 0,
                ahub=dict(compiler_edges=0, pad=env('OT_KV_AHUB_PAD', '0') == '1', proof='kv_static_params AHUB_OFS_BOUND'),
                seam=dict(compiler_edges=0, pin=env('OT_KV_SEAM_PIN', '0') == '1', proof='link_image_check (TXDP_K 22)'))
    reset = final_reset_calendar()
    if reset is not None: deltas['final_reset_stations'] = reset
    return deltas


# ---- KV-CAL15: embedding row fill deadline (RESULT -> the row_tx header slot) -----------------------------------------
# row_tx needs the row resident (64 words + scale) at the kind-8 header slot (d2d_link_calendar emb_header_send); the
# fill starts when the token-run RESULT start (svc[24]) is at the fan root.  Edge accounting (segment-1 edges):
#   r        = hbm_embedding_budget.result_at_kv_host + svc relays d2d -> kvs_ctl (fan root emb_start)
#   join     = svc relays d2d -> kvs_emb (join4_cal start); the calendar's beat slots count from the JOIN start, so a
#              root/join start skew (ctl - emb relays) is one more return edge on every stack
#   last     = r + emb_calendar(down, return)['last_word'] + PIPE_JOIN
#   deadline = header slot + emb_tx_slot relays d2d -> kvs_emb (row_tx sees the slot that much later); last + 1 <= it
# down[s] = die relays kvs_ctl.o_hroot_s -> hroot.i_ctl + hroot.o_pc -> kvpc_s_31 (+ hroot chain); return[s] = kvpc_s_31
# -> hroot.i_r + hroot.o_emb -> kvs_emb (+ hroot embedding).  The die relays come from the plan's relay_stages.json.
EMB_FILL_BUSES = dict(down=(('kvs_ctl', 'o_hroot_{s}', 'kvs_hroot_{s}', 'i_ctl'), ('kvs_hroot_{s}', 'o_pc', 'kvpc_{s}_31', 'i_next')),
                      ret=(('kvpc_{s}_31', 'o_next', 'kvs_hroot_{s}', 'i_r'), ('kvs_hroot_{s}', 'o_emb', 'kvs_emb', 'i_hroot_{s}')),
                      svc_root=('d2d_kv', 'svc', 'kvs_ctl', 'd2d__svc'), svc_join=('d2d_kv', 'svc', 'kvs_emb', 'd2d__svc'),
                      slot=('d2d_kv', 'emb_tx_slot', 'kvs_emb', 'd2d__emb_tx_slot'))


def die_emb_relays(relay_stages):
    """{down, ret, svc_root, svc_join, slot} from a kv_die relay_stages.json (buses by src/dst inst.port)"""
    doc = json.loads(Path(relay_stages).read_text()) if not isinstance(relay_stages, dict) else relay_stages
    B = {(b['src']['inst'], b['src']['port'], b['dst']['inst'], b['dst']['port']): b['stages'] for b in doc['buses']}

    def g(k, s=None):
        k = tuple(x.format(s=s) for x in k)
        if k not in B:
            raise ValueError(f'kv_static_programme emb_fill: no die bus {".".join(k[:2])} -> {".".join(k[2:])}')
        return B[k]
    import kvjc3_pc_chain as C3
    return dict(down=[sum(g(k, s) for k in EMB_FILL_BUSES['down']) for s in C3.STACKS],
                ret=[sum(g(k, s) for k in EMB_FILL_BUSES['ret']) for s in C3.STACKS],
                svc_root=g(EMB_FILL_BUSES['svc_root']), svc_join=g(EMB_FILL_BUSES['svc_join']), slot=g(EMB_FILL_BUSES['slot']),
                source=str(relay_stages) if not isinstance(relay_stages, dict) else 'dict')


# ---- KV-EMBWIN16 10-20: writer lanes on the die relays (shared es chain: writer KV words ride kvs_ctl.o_hroot -> hroot h ->
# o_pc -> PC chain, the same DOWN path as the embedding issue words, so HROOT_LAND chain +1 delays them too) ---------------
# On the GEN9 static die the native writer sits in kvs_ctl: its KVN words arrive over d2d_kv.{skw,srx,kvn_word_*} ->
# kvs_ctl relays (die ages d2d_to_writer is the old colocated plan's 0).  writer_die() composes (a) that KVN relay depth
# (OT_KV_WRITER_DIE=1: compile the writer start on it, pr['kvn']) and (b) every PC's writer word arrival age at its face /
# controller es (kvjc3_pc_chain.writer_ages on the die down relays + the HROOT_LAND chain delta) for the consumers
# (controller write readiness, K.STA.RETIRE); the record is written with every compile that names the die relays.
WRITER_KVN_BUSES = (('d2d_kv', 'skw', 'kvs_ctl', 'd2d__skw'), ('d2d_kv', 'srx', 'kvs_ctl', 'd2d__srx'),
                    ('d2d_kv', 'kvn_word_generation', 'kvs_ctl', 'd2d__kvn_word_generation'),
                    ('d2d_kv', 'kvn_word_identity', 'kvs_ctl', 'd2d__kvn_word_identity'))


def die_pc_chain():
    """The registers between the PCs of the bound die (kvjc3_pc_chain.load_chain).  The embedding words, the row fill check
    and the writer ages all take this one table; a die compiled on its relays without it stops, and so does a table of another
    plan: its shas must be those of OT_KV_BUS_GROUPS (required) and of OT_KV_PLAN_JSON (when set)."""
    import kvjc3_pc_chain as C3
    path = os.environ.get('OT_KV_PC_CHAIN')
    if not path:
        raise ValueError('OT_KV_PC_CHAIN is not set: the embedding return calendar of a bound die needs the register count '
                         'between every two neighbouring PCs (kvjc3_pc_chain.load_chain)')
    chain = C3.load_chain(path)
    if not os.environ.get('OT_KV_BUS_GROUPS'):
        raise ValueError('OT_KV_PC_CHAIN needs OT_KV_BUS_GROUPS (the lane table of the plan it was made for)')
    for env, key in (('OT_KV_BUS_GROUPS', 'bus_groups_sha256'), ('OT_KV_PLAN_JSON', 'plan_sha256')):
        file = os.environ.get(env)
        if file and hashlib.sha256(Path(file).read_bytes()).hexdigest() != chain[key]:
            raise ValueError(f'{path}: made for another plan ({key} {chain[key][:12]} is not the sha of {env}={file})')
    return chain


def writer_die(relay_stages, deltas, chain=None):
    doc = json.loads(Path(relay_stages).read_text()) if not isinstance(relay_stages, dict) else relay_stages
    B = {(b['src']['inst'], b['src']['port'], b['dst']['inst'], b['dst']['port']): b['stages'] for b in doc['buses']}
    kv = {'.'.join(k[:2]) + '->' + '.'.join(k[2:]): B[k] for k in WRITER_KVN_BUSES if k in B}
    if not kv:
        raise ValueError('writer_die: no d2d_kv -> kvs_ctl KVN bus in the die relays')
    if len(set(kv.values())) != 1:
        raise ValueError(f'writer_die: KVN buses to the writer differ in relay depth {kv}: pad them to one age')
    import kvjc3_pc_chain as C3
    d = die_emb_relays(doc)
    down = [x + deltas['hroot']['chain'] for x in d['down']]
    wa = C3.writer_ages(down, chain)
    per = {st: dict(down=down[i], pc31_wes=wa[f'{st}_31']['wes_lane01'], pc0_ctrl_es=wa[f'{st}_0']['ctrl_es_lane23'])
           for i, st in enumerate(C3.STACKS)}
    return dict(kvn_relays=next(iter(kv.values())), kvn_buses=kv, land_chain=deltas['hroot']['chain'], per_stack=per,
                worst_ctrl_es_age=max(v['pc0_ctrl_es'] for v in per.values()),
                rule='writer word at PC p of stack s reaches its controller es kvjc3.writer_ages(down + LAND chain) edges after '
                     'it leaves the writer; KVN words reach the writer kvn_relays edges after the d2d end')


def emb_fill(layout, deltas, die=None, ctrl_lat=ES_CFG_CTRL_LAT, chain=None):
    """the fill deadline on the link calendar layout (+ die relays when given; None = the zero-relay model)"""
    import kvjc3_pc_chain as C3
    d = die or dict(down=[0] * 4, ret=[0] * 4, svc_root=0, svc_join=0, slot=0, source='zero-relay model')
    hl = deltas['hroot']
    skew = d['svc_root'] - d['svc_join']
    if skew < 0:
        raise ValueError(f'emb_fill: join start {-skew} edges after the fan root start: beat calendar has no law for it')
    down = [x + hl['chain'] for x in d['down']]
    ret = [x + hl['embedding'] + skew for x in d['ret']]
    cal = C3.emb_calendar(ctrl_lat, down, return_relay=ret, scale_gap=ES_SCALE_GAP, chain=chain)
    eb = layout['hbm_embedding_budget']
    r = eb['result_at_kv_host'] + d['svc_root']
    last = r + cal['last_word'] + deltas['emb_join']
    hdr = layout['emb_header_send']
    deadline = hdr + d['slot']
    margin = deadline - (last + 1)
    return dict(result_at_kv_host=eb['result_at_kv_host'], root_start=r, down=down, ret=ret, root_join_skew=skew,
                controller_span=[r + min(p['absolute']['ISS'] for p in cal['pcs'].values()), r + max(p['absolute'][x] for k, p in cal['pcs'].items() for x in (('RET', 'SRET') if k.endswith('_0') else ('RET',)))],
                last_word_rel=cal['last_word'], pipe_join=deltas['emb_join'], last_word=last, header_slot=hdr,
                row_tx_slot=deadline, margin=margin, embed_window=layout['embed']['cycles'],
                embed_window_needed=layout['embed']['cycles'] + max(0, -margin), token_period=layout.get('token_period'),
                token_period_needed=(layout.get('token_period') or 0) + max(0, -margin), die_relays=d.get('source'),
                status='PASS' if margin >= 0 else 'FAIL',
                rule='last join word r + emb_calendar(down, return).last_word + PIPE_JOIN, + 1 (row_tx write) <= header slot '
                     '+ emb_tx_slot relays; r = RESULT at the KV d2d + svc relays to the fan root')


def plan_pc_landing_extra(plan_path=None):
    """KV-INT-R2 11-26: latency.pc_landing_extra of the plan named by OT_KV_PLAN_JSON (or plan_path): extra edges the PC read-landing
    consumer waits for PHY->PCC ingress relay_depth stages.  Absent plan / key = 0 (landing_uncertainty stays 1)."""
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    if not path:
        return 0
    n = (json.loads(Path(path).read_text()).get('latency') or {}).get('pc_landing_extra', 0)
    if type(n) is not int or not 0 <= n <= 64:
        raise ValueError(f'latency.pc_landing_extra {n!r}: integer 0..64 expected')
    return n


GROUP_SOURCES = frozenset(f'o_pc{q}' for q in range(4))
GROUP_PORTS = ('i_grp', 'i_grp_c', 'i_grp_f')


def plan_pc_group_depths(plan_path=None):
    """Return the group-bus relay depth of every deployed PC type.

    A type may declare its matched extra stage at the four SLG outputs or at
    the receiving logical or split PCC/PCF ports. An undeclared group has no
    extra stage. A plan with no physical instances, such as a unit-test plan,
    uses the supplied type records.
    """
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    if not path:
        return {}
    bound = bound_pc_groups(path)
    if bound is not None:
        return {tn: r['go'] for tn, r in bound.items()}
    plan = json.loads(Path(path).read_text())
    types = plan.get('partition_types') or {}
    placed = plan.get('partitions')
    names = types if placed is None else {part['type'] for part in placed}
    result = {}
    for tn in sorted(n for n in names if n.startswith('kv3_pc')):
        if tn not in types:
            raise ValueError(f'{tn}: deployed PC type is missing its plan record')
        rows = types[tn].get('relay_depth') or []
        sources = [r for r in rows if r.get('inst') in ('slg', 'u_slg')
                   and r.get('side', 'source') == 'source' and r.get('port') in GROUP_SOURCES]
        sinks = [r for r in rows if r.get('side') == 'sink' and r.get('port') in GROUP_PORTS]
        if sources and (sinks or len(sources) != len(GROUP_SOURCES)
                        or {r['port'] for r in sources} != GROUP_SOURCES):
            raise ValueError(f'{tn}: expected exactly one source relay_depth row for each slg.o_pc bus')
        depths = [r['D'] for r in sources or sinks]
        if any(type(d) is not int or not 0 <= d <= 8 for d in depths):
            raise ValueError(f'{tn}: group-bus relay_depth D must be an integer 0..8')
        distinct = set(depths)
        if len(distinct) > 1:
            raise ValueError(f'{tn}: group-bus relay_depth rows carry different D {sorted(distinct)}')
        result[tn] = distinct.pop() if distinct else 0
    return result


LEGACY_DEPTHS = 'legacy-declared'


def bound_pc_groups(plan_path=None):
    """KV-LD-BOUND 12-25: per deployed kv3_pc type the group round trip counted in the BOUND RTL (tools/qwen_kv_die/pc_group_depth.py
    table, OT_KV_PC_GROUP_DEPTHS): {type: dict(go, back, ld_max)}.  The declared relay_depth rows miss the as-built inner stages and the
    whole return direction, so they never set LD.  One landing calendar serves the four PCs of a group: unequal go or back depths of the
    four cores have no legal LD and stop the compile.  Returns None without a plan, or when the caller asks by name for the
    declared-row image of record (OT_KV_PC_GROUP_DEPTHS=legacy-declared: LD 1 / opt-in OT_KV_LD_PER_GROUP, faults on the bound die)."""
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    if not path:
        return None
    table = os.environ.get('OT_KV_PC_GROUP_DEPTHS')
    if table == LEGACY_DEPTHS:
        return None
    plan = json.loads(Path(path).read_text())
    types = plan.get('partition_types') or {}
    placed = plan.get('partitions')
    names = sorted({n for n in (types if placed is None else {p['type'] for p in placed}) if n.startswith('kv3_pc')})
    if not names:
        return None
    if not table:
        raise ValueError(f'OT_KV_PC_GROUP_DEPTHS is not set: the landing LD of {len(names)} kv3_pc types comes from the bound RTL '
                         '(tools/qwen_kv_die/pc_group_depth.py table)')
    got = json.loads(Path(table).read_text())
    if got.get('schema') != 'opentallas.kv_pc_group_depth.v1':
        raise ValueError(f'{table}: not a kv_pc_group_depth table')
    want = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    if got.get('plan_sha256') != want:
        raise ValueError(f'{table}: made for plan {str(got.get("plan_sha256"))[:12]}, not for {want[:12]} ({path})')
    out = {}
    for tn in names:
        r = (got.get('types') or {}).get(tn)
        if r is None:
            raise ValueError(f'{tn}: no bound RTL depth in {table}')
        for k in ('go', 'back'):
            v = r.get(k)
            if not isinstance(v, list) or len(v) != 4 or any(type(d) is not int or d < 0 for d in v):
                raise ValueError(f'{tn}: bound {k} depths {v!r}: four integers >= 0 expected')
            if len(set(v)) != 1:
                raise ValueError(f'{tn}: the four cores of the group have different bound {k} depths {v}; one landing calendar cannot serve them')
        if type(r.get('core_edges')) is not int or r['core_edges'] < 1:
            raise ValueError(f'{tn}: no return edge count of the bound cores ({r.get("core_edges")!r})')
        if r.get('ld_max') not in (8, 16, 32):
            raise ValueError(f'{tn}: landing calendar LD range {r.get("ld_max")!r}: 8, 16 or 32 expected')
        ld = r['core_edges'] + r['go'][0] + r['back'][0]
        if ld > r['ld_max']:
            raise ValueError(f'{tn}: LD {ld} = {r["core_edges"]} + go {r["go"][0]} + back {r["back"][0]} is over the calendar range {r["ld_max"]}')
        out[tn] = dict(go=r['go'][0], back=r['back'][0], ld=ld, ld_max=r['ld_max'])
    return out


def group_start_ld_fits(ld, bound_ld=None):
    """a group-start LD: 0..15, or above that only the LD of the bound table (plan_pc_group_ld, checked there against the
    type's calendar range, 16 or 32)"""
    return 0 <= ld < 16 or (bound_ld is not None and ld == bound_ld)


def plan_pc_group_ld(plan_path=None):
    """{calendar group (WS_0 .. EN_7): LD} from the bound RTL; {} for the legacy image"""
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    bound = bound_pc_groups(path)
    if bound is None:
        return {}
    ld = {}
    for part in json.loads(Path(path).read_text()).get('partitions') or []:
        if part['type'].startswith('kv3_pc'):
            m = PC_GROUP_NAME.match(part.get('name', ''))
            if not m or m.group(1) in ld:
                raise ValueError(f'PC instance {part.get("name")!r}: expected one pc_<stack>_<group> instance per calendar group')
            ld[m.group(1)] = bound[part['type']]['ld']
    if len(ld) != 32:
        raise ValueError(f'the landing LD needs all 32 calendar groups, plan places {len(ld)}')
    return ld


PC_GROUP_NAME = re.compile(r'^pc_((?:WS|WN|ES|EN)_[0-7])$')


def plan_pc_group_pads(plan_path=None):
    """KV-BOOT-R5F 12-03: per calendar group (WS_0 .. EN_7), how many edges this group's controller programmes must start
    LATER so that every PC sees its commands at the absolute edge of a compile of its OWN depth: pad = max depth - depth.
    The one global controller go is early enough for the deepest group; a shallower group waits in its ROM programme.
    Returns only non-zero pads.  A uniform-depth plan (or no plan) returns {} (unchanged image)."""
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    by_type = plan_pc_group_depths(path)
    if len(set(by_type.values())) <= 1:
        return {}
    placed = json.loads(Path(path).read_text()).get('partitions')
    if placed is None:
        raise ValueError('mixed group-bus depths need placed PC instances to assign them to calendar groups')
    depth = {}
    for part in placed:
        if not part['type'].startswith('kv3_pc'):
            continue
        m = PC_GROUP_NAME.match(part.get('name', ''))
        if not m or m.group(1) in depth:
            raise ValueError(f'PC instance {part.get("name")!r}: expected one pc_<stack>_<group> instance per calendar group')
        depth[m.group(1)] = by_type[part['type']]
    if len(depth) != 32:
        raise ValueError(f'mixed group-bus depths need all 32 calendar groups, plan places {len(depth)}')
    top = max(depth.values())
    return {g: top - d for g, d in sorted(depth.items()) if d != top}


def plan_pc_group_extra(plan_path=None):
    """The group-bus depth the shared timing (global go, H0) is compiled at: the DEEPEST deployed group; shallower groups
    are padded in their own controller programmes (plan_pc_group_pads)."""
    return max(plan_pc_group_depths(plan_path).values(), default=0)


def cal_pin_edges(pr):
    """HBM calendar event pin edge age: CAL_PIN_EDGES + the plan's extra group-bus stages (profile 'die'); the component profile keeps CAL_PIN_EDGES"""
    return pr.get('cal_pin_edges', CAL_PIN_EDGES)


def result_face_delay(ages):
    """Use the same F_DLY as the result face and the R17 attention calendar.

    The post-bind die ages carry the netlist-derived schedule. Older images
    may embed the boot ages directly. Only legacy inputs lacking both tables
    get the original one-edge result face.
    """
    delays = {}
    for key in ('schedule', 'boot_ages'):
        if key not in ages:
            continue
        table = ages[key]
        if not isinstance(table, dict):
            raise ValueError(f'{key} must be a table with attn.F_DLY')
        if key == 'boot_ages' and 'ages' in table:
            table = table['ages']
        attn = table.get('attn') if isinstance(table, dict) else None
        delay = attn.get('F_DLY') if isinstance(attn, dict) else None
        if type(delay) is not int or not 1 <= delay <= 127:
            raise ValueError(f'{key}.attn.F_DLY must be an integer in 1..127, got {delay!r}')
        delays[key] = delay
    if len(set(delays.values())) > 1:
        raise ValueError(f'inconsistent result face F_DLY values {delays}')
    return next(iter(delays.values()), 1)


def status_quiet(status_cyc, pr):
    """layer-relative edge after which the programme may be quiet: the STATUS slot leaves the d2d end at status_cyc and reaches
    qkd_native_attention_static_ctl over the att_tx_slot lane (pr['tx_slot'] stages)"""
    return status_cyc + pr['tx_slot'] + 1


# The calendar block of hub_C sends RESULT beat 0 for a service end of 1777 + SERVICE_PAD (qkd_attn_cal_gen_r18 SERVICE_END, k_se).
# The link pad OT_KV_ATTN_SERVICE_PAD counts from the slot this link calendar gives at pad 0, which moves with the lanes: the two pads
# are different numbers, only the two service ends must be equal (checked in attention_calendar).
HUB_SERVICE_END = 1777


def hub_boot_terms(ofs, environ=None, d_qk=None):
    """the calendar terms from the boot values of hub_C: OT_KV_HUB_BOOT_VALUES = value file of kv_hub_boot_fields (all fields).
    Without the file a bound hub has no terms and the calendar stops at the first missing one (age_term); a run for the old
    constant hub says so with OT_KV_HUB_BOOT_VALUES=none.  The hub sees R - HUB_START_DLY - FR_LEAD (FR_LEAD = registers from ahub to pvfin,
    a parameter of the bound calendar block), so its export offset is FR_OFS - HUB_START_DLY - FR_LEAD; everything that is given twice must agree.
    FR_OFS = D(kvs_attn.pvfst -> pvfin) - PV_LEAD - D(kvs_attn.ahs -> ahub) - 1 WITHOUT those registers: bound hub_C 45 - 38 - (45 + 6) - 1 = -45.  -47 of the older
    lists contained the two registers of that time; with FR_LEAD as well they count twice and the word comes 2 cycles early (KV-PC-LDPR 12-26)."""
    env = os.environ if environ is None else environ
    path = env.get('OT_KV_HUB_BOOT_VALUES', '')
    if not path:
        return {}
    if path == 'none':
        return dict(exp_add=0, pv_lag=0)
    from tools.qwen_kv_die import kv_hub_boot_fields as HB
    doc = json.loads(Path(path).read_text())
    v = doc.get('values', doc)
    HB.pack(v)                                               # every field present and in range
    if 'values' in doc and type(doc.get('d_qk')) is not int:
        raise ValueError('hub_C value file without d_qk')
    lead = doc.get('fr_lead') if 'values' in doc else 0         # flat file = component test without the registers
    if type(lead) is not int or lead < 0:
        raise ValueError(f'hub_C value file: fr_lead (registers from ahub to pvfin) must be given, 0 included, not {lead!r}')
    qk = doc['d_qk'] if 'values' in doc else d_qk
    if ofs is None:
        raise ValueError('OT_KV_HUB_BOOT_VALUES without OT_KV_AHUB_OFS: the hub binding is missing')
    fr = v['FR_OFS'] - v['HUB_START_DLY'] - lead
    bad = [f'{n}: {a} against {b}' for n, a, b in (
        ('FR_OFS', v['FR_OFS'], ofs['FR_OFS']), ('AP_OFS', [v[f'AP_OFS.{s}'] for s in HB.STACKS], [x if x < 32768 else x - 65536 for x in ofs['AP_OFS']]),
        ('PUB_GAP', v['PUB_GAP'], HUB_EXPORT_AFTER_PUB - fr),
        ('OT_KV_ASTK_ZB_ADD', int(env.get('OT_KV_ASTK_ZB_ADD') or v['Z_ADD']), v['Z_ADD']),
        ('D2D_STATUS_DELAY', int(env.get('D2D_STATUS_DELAY') or v['STATUS_DELAY']), v['STATUS_DELAY']),
        # an old pair (d_qk 149, PV_START_FIX 330) agrees with itself: both must be the ones of this compile
        ('d_qk', qk if d_qk is not None else None, d_qk),
        ('PV_START_FIX', v['PV_START_FIX'], HB.pv_start_fix(v, qk) if qk is not None else v['PV_START_FIX'])) if a != b]
    if qk is None and v['PV_START_FIX'] == 0:
        bad.append('PV_START_FIX 0: short contexts would start their V pass before the PC groups take the request')
    if bad:
        raise ValueError('hub_C boot values disagree: ' + '; '.join(bad))
    return dict(fr_ofs=fr, exp_add=v['EXP_ADD'], pv_lag=v['PV_LAG'], pv_result_extra=v['D_RL_ADD'], astk_zb_add=v['Z_ADD'],
                service_end_hub=HUB_SERVICE_END + v['SERVICE_PAD'], pv_start_fix=v['PV_START_FIX'])


def attention_slot_edges(link):
    """relays of the d2d end's att_tx_slot / kind / beat to the attention programme (KS_TXS).

    A table without the entry is accepted only when its rx side is colocated (0 edges): there the slot is local as well.
    A bound die has to name it; leaving it out would put every RESULT slot that many edges late (slot_fault)."""
    e = link.get('d2d_to_attention_tx_slot')
    if e is not None:
        return e['edges']
    if link['d2d_to_attention_rx']['edges'] == 0:
        return 0
    raise ValueError(f"die ages: d2d_to_attention_rx is {link['d2d_to_attention_rx']['edges']} edges, but "
                     "d2d_to_attention_tx_slot (att_tx_slot -> programme) is missing")


def result_slot_law():
    sys.path.insert(0, str(ROOT / 'tools' / 'qwen_split'))
    import d2d_link_calendar as _L
    return _L.result_slot_age


def profile(kind, ages=None):
    if kind == 'component':
        return dict(kind='component', start_relays=0, att=0, rx=0, tx_slot=0, writer=0, kvn=0, groups=0, crossing=False,
                    qk_age=KC.SOURCED['qk_consume_age'], qk_row_latency=KC.SOURCED['qk_row_latency'],
                    v_rl=19, d_rl=0, d_qk=0, phase=None, ld=1, rc=3, landing_uncertainty=0)
    L = ages['link']
    fl = _face_land()
    from tools.qwen_kv_die import kv_static_die as KSD
    ofs = KSD.ahub_ofs_bound()
    hl = hroot_landing(KSD)
    pr = dict(kind='die', fr_ofs=ofs['FR_OFS'] if ofs else None, start_relays=L['programme_start']['edges'], att=L['programme_to_attention']['edges'] + fl['i_ctl'],
                face_land=fl, hroot_landing=hl, cal_deltas=cal_deltas(KSD),
                rx=L['d2d_to_attention_rx']['edges'], tx_slot=attention_slot_edges(L), writer=L['programme_to_writer']['edges'], kvn=L['d2d_to_writer']['edges'],
                groups=L['programme_to_groups']['edges'] + hl['fan'], crossing=True,
                qk_age=ages['qk']['QK_ISSUE_AGE'], qk_row_latency=ages['qk']['row_latency_for_calendar'],
                v_rl=ages['pv']['RL'], d_rl=ages['pv']['RL'] - 19,
                pv_result_extra=int(ages['pv'].get('RESULT_TRUNK_EXTRA', 0)),
                attn_service_pad=int(os.environ.get('OT_KV_ATTN_SERVICE_PAD', '0')), d_qk=QKH32.calendar_d_qk(ages['qk']['QK_ISSUE_AGE'], AC.QK_CONSUME),
                phase=ages['phase_launch'], link_ages=L, ld=L['return_to_landing_ld']['LD'], rc=3, landing_uncertainty=1 + plan_pc_landing_extra(), cal_pin_edges=CAL_PIN_EDGES + plan_pc_group_extra(), pc_group_pads=plan_pc_group_pads(), pc_group_ld=plan_pc_group_ld(),
                rd_shape=dict(K=RD_SHAPE_K, V=RD_SHAPE_V), astk_law=astk_law() if ASTK_EXPAND else None,
                # KV-BOOTAGE 10-19: the result face's boot F_DLY (kv_bootage image; 1 = the closed face law, unchanged)
                f_dly=result_face_delay(ages),
                pv_floor=PV_FLOOR,
                # DIE-KV-97 11-09: the bound ZB_ADD of qkd_kvs_attn_fl (bind param_regen.json; run_mu833.sh exports it)
                astk_zb_add=int(os.environ.get('OT_KV_ASTK_ZB_ADD', '0')))
    pr['vport_ages'] = ages.get('vport')                    # WP / DQ of the 16 V ports (kv_group_start.py)
    pr['hub_unbound'] = ofs is None and os.environ.get('OT_KV_HUB_UNBOUND', '') == '1'
    pr.update(hub_boot_terms(ofs, d_qk=pr['d_qk']))
    if CONTROLLER_CORE:
        # One clock tree; no reset-relative beat origin. SAME_CLOCK RTL retains
        # the transport pipeline, with its first destination edge one cycle later.
        pr['phase'] = dict(PH0=0, SAFE_LOW_U=625, SAFE_HIGH_U=625,
                           META_HOLD_CORE=ages['phase_launch']['META_HOLD_CORE'])
        pr['controller_core'] = True
        pr['controller_period_ps'] = 833.0
        pr['phase_ticks'] = dict(core=625, controller=625, dimensionless=True)
    return pr



def kv_params(pr):
    refresh = KC.refresh_from_table()
    if CONTROLLER_CORE:
        refresh = dict(refresh, period_hbm=144,
                       source=refresh['source'] + ' (833ps: floor to even row-slot period144)')
    return dict(KC.SOURCED, ring_cdc_core_edges=pr['rc'], layer_period_core=6798, write_ready_core=0, front_nblk=10,
                ring_depth=64, refresh=refresh, qk_consume_age=pr['qk_age'], qk_row_latency=pr['qk_row_latency'])


# ---- attention calendar (the N1 law) ----------------------------------------------------------------------------------
# HKV-DIE3 10-19 (HKV-AHUB4 findings, coordinator (b)): ONE schedule for the hub export and the pvfin join.
#  * the link's RESULT slot is fixed, so R stays stretched to it (R = service_end - 49 - PV_START); qkd_pv_fin_s (QXF-FACE
#    F3, b6d08acc2) joins on max(P0, P1, R) through its 32-beat sum buffer, so a stretched R is legal there (the
#    'R <= LASTP + ADD_LAT + 1' refusal HKV-AHUB4 hit is the pre-F3 pvfin of its bench base, not the die's RTL);
#  * qkd_ahub_static_dw exports fr at io age PV_START + R + FR_OFS and faults unless that is after its rz_publish:
#    PV_START + R + FR_OFS >= HUB_PUB + HUB_EXPORT_AFTER_PUB (3).  The minimal R / PV_START therefore use the margin
#    max(RZ_MARGIN, 3 - FR_OFS) with the BOUND FR_OFS (pr['fr_ofs']; component profile / unbound: RZ_MARGIN 2);
#  * qkd_pv_fin_s refuses |P0 - P1| > SKEW (die binding SKEW 1).  P0 - P1 is set by the PAIR hardware (w16_nq: pair 1
#    has 0 / 16 / 32 fewer issue cycles when T <= 128 or T mod 256 in 1..128) -- no compiled field moves it; attention_checks
#    reports those contexts and kv_static_params FAILS (ATTN_CALENDAR PVFIN_PAIR_SKEW) until the RTL absorbs the skew.
HUB_EXPORT_AFTER_PUB = 3
PVFIN_SKEW = 1            # kv_static_die bindings qkd_pvfin SKEW
# KV-HG 12-25: qkd_ahub_static_dw publishes the reciprocals 75 edges after HUB_RECIP, two later than the hub the law was measured on (73); one
# edge too early faults every service (attention path with the real sequencer, stack control and hub: 73 faults, 75 is clean).  A profile
# that binds the dw hub (fr_ofs known) carries the two edges; qkd_attn_cal_gen_r18 has them as a fixed value.
HUB_DW_PUB_ADD = 2
HUB_DW_PUB_AFTER_RECIP = 75


def hub_pub_add(pr):
    pr = pr or {}
    if pr.get('fr_ofs') is None and pr.get('kind') == 'die' and not pr.get('hub_unbound'):
        raise ValueError('die profile without fr_ofs: the hub binding is missing (unbound estimate: hub_unbound=True)')
    return HUB_DW_PUB_ADD if pr.get('fr_ofs') is not None else 0


def age_term(pr, key):
    """a boot value of hub_C that moves the calendar.  With a bound hub (fr_ofs) it must be given; 0 has to be said."""
    v = pr.get(key)
    if v is None:
        if pr.get('fr_ofs') is not None:
            raise ValueError(f'{key} missing: the profile binds the attention hub (fr_ofs {pr["fr_ofs"]}); give the boot value of hub_C, 0 included')
        v = 0
    if not isinstance(v, int) or isinstance(v, bool) or v < 0:
        raise ValueError(f'{key} must be a nonnegative integer, not {v!r}')
    return v


def rz_margin(pr):
    fr = (pr or {}).get('fr_ofs')
    return AC.RZ_MARGIN if fr is None else max(AC.RZ_MARGIN, HUB_EXPORT_AFTER_PUB - fr)


def attention_calendar(T, pr, service_end=None):
    """attn_calendar.calendar_w16(T, head_g3s2=True) with the die's QK age shift (LMAX moves with the last consume)
    and V word latency shift (pair outputs move with RL); service_end stretches R so the last result beat lands on
    the link's fixed RESULT slot (static: a context-dependent service end would miss the compiled TX slot)."""
    lmax = AC.lmax_min(T) + pr['d_qk']
    c = AC.calendar(T, lmax=lmax, pv='w1')
    for f in ('LMAX', 'EXP', 'Z', 'HUB_LMAX', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB'):
        c[f] += AC.HEAD_G3S2_SHIFT
    law = pr.get('astk_law')
    d_gap = d_erl = 0
    if law:
        for f, k in (('LMAX', 'dLMAX'), ('HUB_LMAX', 'dLMAX'), ('EXP', 'dEXP'), ('Z', 'dZ'), ('HUB_Z', 'dZ'),
                     ('HUB_RECIP', 'dZ'), ('HUB_PUB', 'dZ')):
            c[f] += law[k]
        # bound hub: D_RL + D_RL_ADD is the whole age of the pair results (measured with the real tile, both neighbours fault), so
        # the law's own estimate of the e-read lanes must not be added to it
        d_gap, d_erl = astk_pv_gap_shift(T, law), 0 if pr.get('service_end_hub') else law['dERL']
    zb = pr.get('astk_zb_add') or 0
    if zb:
        # DIE-KV-97 / KV-TRANSPORT-FIX 11-09: qkd_attn_cal_gen_r17 ZB_ADD (bind hook kv_ep_offset_regen.py, the bound ASTK
        # chain) moves the generator's Z base by zb; this model already carries law dZ above the generator, so Z and the hub
        # ages that follow it move by zb - dZ (LMAX / EXP unchanged)
        if not isinstance(zb, int) or zb < 0:
            raise ValueError(f'astk_zb_add must be a nonnegative integer, not {zb!r}')
        for f in ('Z', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB'):
            c[f] += zb - (law['dZ'] if law else 0)
    # boot values of hub_C: EXP_ADD moves EXP and everything behind it; the dw hub publishes two edges later
    for f in ('EXP', 'Z', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB'):
        c[f] += age_term(pr, 'exp_add')
    c['HUB_PUB'] += hub_pub_add(pr)
    if hub_pub_add(pr) and c['HUB_PUB'] - c['HUB_RECIP'] != HUB_DW_PUB_AFTER_RECIP:
        raise ValueError(f"HUB_PUB - HUB_RECIP is {c['HUB_PUB'] - c['HUB_RECIP']}, the dw hub needs {HUB_DW_PUB_AFTER_RECIP}")
    po = [AC.w16_pair_out(T, 0) + pr['d_rl'] + d_erl, AC.w16_pair_out(T, 1) + pr['d_rl'] + d_erl]
    if pr.get('pv_floor'):
        # KV-FLOOR1: ctl_tbf ends FEED / publishes out_age on pair 0's issue count for both pairs (pv_floor_bench: P1 = P0
        # at every context, bit-exact).  Pair 0 has the most rows, so P0 = max(P0, P1): the join age is unchanged.
        if po[1] > po[0]:
            raise ValueError(f'T={T}: pair END FLOOR needs P0 >= P1 (P0 {po[0]}, P1 {po[1]})')
        po[1] = po[0]
    # Physical result-trunk transport moves the published pairs, independently
    # of the input request/response age (d_rl). Both pairs are statically aligned.
    result_extra = pr.get('pv_result_extra', 0)
    if not isinstance(result_extra, int) or result_extra < 0:
        raise ValueError('PV result-trunk extra age must be a nonnegative integer')
    # PV_LAG: edges the pair control starts after the calendar's own start (attention lanes); the pairs end that much later
    po = [p + result_extra + age_term(pr, 'pv_lag') for p in po]
    mg = rz_margin(pr)
    pv0 = c['EXP'] + AC.pv_after_exp_w16(T) + d_gap
    if zb:
        # the generator counts PV_START from its Z age, so the bound Z base moves it by all of zb (qkd_attn_cal_gen_r17 / r18: pv8 = z7 + pvo7;
        # compared over every context by rtl/test/kv_hubboot_1225/attn_cal_vs_compiler.py); the law's own estimate is not used then
        pv0 += zb - d_gap - (law['dEXP'] if law else 0)
    pv = max(pv0, c['HUB_PUB'] + mg - max(po))
    r = max(max(po), c['HUB_PUB'] + mg - pv)
    if service_end is not None:
        want = pr.get('service_end_hub')
        if want and service_end != want:
            raise ValueError(f'the link slot ends the service at {service_end}, the boot values of hub_C at {want}: '
                             f'OT_KV_ATTN_SERVICE_PAD has to change by {want - service_end:+d}')
        # service_cycles = PV_START + max(P, R) + 16 + 32 + F_DLY (KV-BOOTAGE: the face's RESULT_AGE PV_START + R + 16 +
        # F_DLY stays on the link slot service_end - 32; F_DLY 1 = the closed law service_end - 49 - PV_START)
        r_link = service_end - 48 - pr.get('f_dly', 1) - pv
        if r_link < r:
            raise ValueError(f'T={T}: attention service needs {pv + r + 49} edges, the link slot gives {service_end}')
        r = r_link
    c.update(P0=po[0], P1=po[1], PV_START=pv, R=r)
    AC.check(c)
    return c


def service_end_of(pr, workdir=None):
    """the attention service end the link's fixed RESULT slot leaves (= compile_all's service_end for this profile)"""
    with tempfile.TemporaryDirectory(dir=workdir) as td:
        cal = link_calendar(td, attn_service_pad=pr.get('attn_service_pad'))
    seg0 = [m for m in cal['messages'] if m.get('seg', 0) == 0]
    cmd = [m for m in seg0 if m['src'] == 'C' and m['rx_port'] == 0 and m['kind'] == 1]
    res = sorted((m for m in seg0 if m['src'] == 'K' and m['tx_port'] == 0 and m['kind'] == 3), key=lambda m: m['beat'])
    cmd_ev = cmd[0]['rx_out'] + LR.D2D_OUT + pr['rx']
    tx_first = result_slot_law()(res[0]['cyc'] + LR.D2D_OUT, cmd_ev, LR.RX_CMD, pr['tx_slot'])
    return tx_first - LR.RX_CMD - 2 + 31 - attn_r16()['tx_shift']   # KV-BIND4: r16 TX_SHIFT keeps SERVICE_END 1777


# ---- DIE-KV-18 10-28: the RESULT slot follows the service need (one law for every layer and context) -------------------
# The link's RESULT slot is static, so it must hold the LONGEST attention service over every context T in 1..T_MAX at the
# die's own ages (seam depths -> PV word latency RL -> pair outputs P0/P1, result-trunk extra, QK age).  The service need
# of context T is PV_START + R + 48 + F_DLY with R unstretched (attention_calendar(T, pr, None)); the slot pad is the
# excess of the worst need over the slot the link calendar gives at pad 0.  The pad is one static edge count added to
# every layer's attention window (d2d_link_calendar --attn-service-pad; TX_SHIFT unchanged).  A die whose need fits the
# unpadded slot gets pad 0, i.e. byte-identical images.
def service_need(pr, Ts=None):
    """worst attention service (edges from the run base) over contexts Ts (default 1..T_MAX) -> dict(need, T)"""
    worst = None
    for T in (Ts if Ts is not None else range(1, T_MAX + 1)):
        c = attention_calendar(T, pr, None)
        n = c['PV_START'] + max(c['P0'], c['P1'], c['R']) + 48 + pr.get('f_dly', 1)
        if worst is None or n > worst[0]:
            worst = (n, T)
    return dict(need=worst[0], T=worst[1])


def service_slot_pad(pr, Ts=None, workdir=None):
    """the static attention-service pad this profile's ages require: max(0, max_T need(T) - service_end at pad 0)"""
    base = service_end_of(dict(pr, attn_service_pad=0), workdir)
    n = service_need(pr, Ts)
    return dict(schema='opentallas.qwen_kv.service_slot_pad.v1', need=n['need'], worst_T=n['T'], base_service_end=base,
                pad=max(0, n['need'] - base), v_rl=pr.get('v_rl'), d_rl=pr.get('d_rl'),
                pv_result_extra=pr.get('pv_result_extra', 0), f_dly=pr.get('f_dly', 1),
                rule='pad = max(0, max_T (PV_START + R + 48 + F_DLY) - service_end(pad 0)); one pad for every layer')


def attention_checks(pr, service_end, fr_ofs=None, pvfin_skew=PVFIN_SKEW, pair_delta=0, Ts=range(1, 8193)):
    """HKV-DIE3: every context's emitted calendar against the BOUND hub / pvfin RTL refusals (fail-closed, no RTL
    threshold touched).  pair_delta = D(pvw_0 -> pvfin.p0) - D(pvw_1 -> pvfin.p1) on the die table (0 when equalised).
    -> dict(fails=[{id, contexts, examples}], ...)"""
    pr = dict(pr, fr_ofs=fr_ofs)
    bad = {}

    def add(k, T, **kw):
        b = bad.setdefault(k, dict(id=k, contexts=0, examples=[]))
        b['contexts'] += 1
        if len(b['examples']) < 8:
            b['examples'].append(dict(T=T, **kw))
    worst = dict(hub_export_margin=None, pvfin_skew=0)
    for T in Ts:
        try:
            c = attention_calendar(T, pr, service_end)
        except ValueError as e:
            add('CALENDAR_UNMEETABLE', T, what=str(e)[:200])
            continue
        hm = c['PV_START'] + c['R'] + (fr_ofs or 0) - (c['HUB_PUB'] + HUB_EXPORT_AFTER_PUB)
        worst['hub_export_margin'] = hm if worst['hub_export_margin'] is None else min(worst['hub_export_margin'], hm)
        if fr_ofs is not None and hm < 0:
            add('HUB_FR_EXPORT', T, PV_START=c['PV_START'], R=c['R'], FR_OFS=fr_ofs, HUB_PUB=c['HUB_PUB'], short=-hm)
        p0, p1 = c['P0'] + pair_delta, c['P1']
        sk = abs(p0 - p1)
        worst['pvfin_skew'] = max(worst['pvfin_skew'], sk)
        if sk > pvfin_skew:
            add('PVFIN_PAIR_SKEW', T, P0=p0, P1=p1, skew=sk, limit=pvfin_skew)
        if min(p0, p1, c['R']) < 1 or max(p0, p1, c['R']) + 64 + 13 > 0xffff:
            add('PVFIN_CAL_RANGE', T, P0=p0, P1=p1, R=c['R'])
    return dict(schema='opentallas.qwen_kv.attention_checks.v1', service_end=service_end, fr_ofs=fr_ofs,
                pvfin_skew_limit=pvfin_skew, pair_delta=pair_delta, contexts=len(list(Ts)), worst=worst,
                fails=sorted(bad.values(), key=lambda b: b['id']),
                rule='hub: PV_START + R + FR_OFS >= HUB_PUB + 3 (qkd_ahub_static_dw emit after rz_publish); pvfin: '
                     '|P0 - P1| <= SKEW, P/R >= 1, max + 77 <= 0xffff (qkd_pv_fin_s cal_bad); R stretched to the link slot')


# ---- crossing: core-edge offset of an HBM event after a go capture -----------------------------------------------------
def crossing_core(hbm_edges_after_A, pr):
    """worst core edges from the go_q capture edge c of the per-group tile to an HBM event at A + n (A = front /
    controller capture of the launched go): toggle at c+1, first HBM edge <= toggle + SAFE_HIGH u, A = +3 edges"""
    if not pr['crossing']:
        return 0
    hi = pr['phase']['SAFE_HIGH_U']
    return math.ceil((CORE_U + hi + (LAUNCH_HBM_EDGES + hbm_edges_after_A) * HBM_U) / CORE_U)


# ---- per-PC HBM schedules (K and V, worst context) ---------------------------------------------------------------------
def shaped_schedule(demand, p, shape, start_core=None):
    """kv_calendar.pc_schedule / pc_schedule_paced (front credit, worst landing, put stride, ring pacing when start_core
    is given) with the RD reservation shape the native controller + JEDEC core bench sustains: after every burst of
    shape[0] RDs, shape[1] idle edges (run_controller_calendar_native: K 8 / 2, V 8 / 3).  shape None = 1 RD an edge."""
    if shape is None:
        return KC.pc_schedule_paced(demand, p, start_core) if start_core is not None else KC.pc_schedule(demand, p, 0)
    burst, gap = shape
    nb, bl, st, dep = p['front_nblk'], p['front_blk'], p['front_stride'], p['ring_depth']
    n = len(demand)
    cons = [start_core + c for _, c, _ in demand] if start_core is not None else None
    blocks = math.ceil(n / bl)
    issue, go, put, freed = [0] * n, [0] * blocks, [0] * n, [0] * blocks
    t, k = 0, 0
    lmax = p['rd_landing_nominal_hbm'] + p['front_window_hbm']
    for b in range(blocks):
        if b >= nb and freed[b - nb] > t:
            t, k = freed[b - nb], 0                          # credit wait restarts the burst
        idx = range(b * bl, min(n, (b + 1) * bl))
        for i in idx:
            issue[i] = t
            t += 1
            k += 1
            if k == burst:
                t, k = t + gap, 0
        g = issue[idx[-1]] + lmax
        if b:
            g = max(g, put[b * bl - 1] + st - p['put_after_go_hbm'])
        if cons is not None:
            for j, i in enumerate(idx):
                if i - dep >= 0:
                    g = max(g, KC._core_to_hbm(cons[i - dep] + 1, p) - p['put_after_go_hbm'] - j * st)
        go[b] = g
        for j, i in enumerate(idx):
            put[i] = g + p['put_after_go_hbm'] + j * st
        freed[b] = put[idx[-1]] + 1
    return dict(issue=issue, go=go, put=put, freed=freed, rd_end=t)


def _visible(sch, p):
    return [KC.visible_core(x, p) for x in sch['put']]


def v_start(demand, p, shape):
    """minimal pair start after the V RD base with every put visible before its consume (kv_calendar._layer_pc_paced
    with the RD shape)"""
    if shape is None:
        return KC._layer_pc_paced(demand, p)[0]
    start = KC._layer_pc(demand, p)[0]
    while True:
        v_ = shaped_schedule(demand, p, shape, start)
        if all(x <= start + c for x, (_, c, _) in zip(_visible(v_, p), demand)):
            return start
        start += 1


def compile_params(pr):
    """the kv_calendar parameters of a profile, with its RD-phase landing margin"""
    P = kv_params(pr)
    return dict(P, rd_landing_nominal_hbm=P['rd_landing_nominal_hbm'] + pr['landing_uncertainty'])


def pc_plans(pr):
    """per PC K and V schedules at T 8192, the K lead (QK start after the K RD base) and the V lead (pair start after the
    V RD base), worst over the 128 PCs"""
    P = kv_params(pr)
    ks = KC.k_streams(T_MAX, P)
    vs = KC.pv16_v_streams(T_MAX, pv_rl=pr['v_rl'])
    PV = dict(P, rd_landing_nominal_hbm=P['rd_landing_nominal_hbm'] + pr['landing_uncertainty'])
    shape = pr.get('rd_shape') or {}
    plans, lead_k, lead_v = {}, 0, None
    for pc in range(128):
        k = shaped_schedule(ks[pc], PV, shape.get('K'))     # one H0 per leaf: K takes the V pass's one-edge RD margin
        lk = max(v - c for v, (_, c, _) in zip(_visible(k, PV), ks[pc]))
        start = v_start(vs[pc], PV, shape.get('V'))
        v = shaped_schedule(vs[pc], PV, shape.get('V'), start)
        plans[pc] = dict(k=k, v=v, v_start=start, nk=len(ks[pc]), nv=len(vs[pc]))
        lead_k = max(lead_k, lk)
        lead_v = start if lead_v is None else max(lead_v, start)
    return plans, P, lead_k, lead_v


def law_offsets(n, p0, gap):
    """qkd_kv_landing_cal / qkd_kv_front_cal put offsets: i up to P0, then GAP more before every further 8-block"""
    return [i + (gap * (1 + (i - p0) // 8) if i >= p0 else 0) for i in range(n)]


EARLY_MAX = 16                  # phase alignment: the most core edges a stage's launches may move earlier


LAW_TS = sorted(set(list(range(1, 8193, 61)) + [x + d for x in (128, 256, 512, 1024, 2048, 4096, 4224, 4352, 4480, 8192)
                                                   for d in (-1, 0, 1) if 1 <= x + d <= 8192]))


def law_check(pr, plans, Ts=LAW_TS):
    """The calendar leaves replay ONE (P0, GAP) law per group for every context, so the T-8192 image must hold at every
    T: K / V put visible before its consume (fixes the leads), every sector landed before its block's law blk_go, and
    (V) the ring slot of sector i - depth consumed before put i.  Returns the leads that hold for every T checked."""
    P = compile_params(pr)
    lmax = P['rd_landing_nominal_hbm'] + P['front_window_hbm']
    law = {}
    for s in range(4):
        for g in range(8):
            pl = plans[SKC.physical_pc(s, g, 0)]
            law[(s, g)] = {kind: dict(zip(('P0', 'GAP'), pacing_of(pl[kind]['put'])), go0=pl[kind]['go'][0] - pl[kind]['issue'][0],
                                      issue=[x - pl[kind]['issue'][0] for x in pl[kind]['issue']]) for kind in ('k', 'v')}
    need_k, need_v, bad = 0, None, []
    for T in Ts:
        ks = KC.k_streams(T, P)
        vs = KC.pv16_v_streams(T, pv_rl=pr['v_rl'])
        for (s, g), L in law.items():
            pc = SKC.physical_pc(s, g, 0)
            for kind, st in (('k', ks.get(pc, [])), ('v', vs.get(pc, []))):
                if not st:
                    continue
                l = L[kind]
                off = law_offsets(len(st), l['P0'], l['GAP'])
                put = [l['go0'] + PUT_AFTER_GO + o for o in off]
                for b in range(0, len(st), 8):
                    last = min(len(st), b + 8) - 1
                    if l['issue'][last] + lmax > l['go0'] + off[b]:
                        bad.append(dict(T=T, group=f'{s}{g}', kind=kind, block=b // 8, why='blk_go before landing'))
                req = max(KC.visible_core(x, P) - c for x, (_, c, _) in zip(put, st))
                if kind == 'k':
                    need_k = max(need_k, req)
                    L.setdefault('k_cases', []).append((put, [c for _, c, _ in st]))
                else:
                    need_v = req if need_v is None else max(need_v, req)
                    L.setdefault('v_cases', []).append((T, put, [c for _, c, _ in st]))
    v_slack, k_peak = None, [0] * (EARLY_MAX + 1)
    for (s, g), L in law.items():                            # V ring room at the one lead every T uses
        for T, put, cons in L.get('v_cases', []):
            for i in range(P['ring_depth'], len(put)):
                sl = KC.hbm_to_core(put[i], P) - (need_v + cons[i - P['ring_depth']] + 1)
                v_slack = sl if v_slack is None else min(v_slack, sl)
                if sl < 0:
                    bad.append(dict(T=T, group=f'{s}{g}', kind='v', sector=i, why='put before its ring slot is consumed'))
                    break
        for put, cons in L.get('k_cases', []):               # K ring occupancy if K is launched e edges earlier
            vis = [KC.visible_core(x, P) for x in put]
            for e in range(EARLY_MAX + 1):
                occ = peak = 0
                for _, d in sorted([(v, 1) for v in vis] + [(need_k + e + c + 1, -1) for c in cons]):
                    occ += d
                    peak = max(peak, occ)
                k_peak[e] = max(k_peak[e], peak)
        L.pop('v_cases', None)
        L.pop('k_cases', None)
    margins = dict(v_ring_slack_core=v_slack, k_ring_peak_by_early_edges=k_peak, ring_depth=P['ring_depth'])
    return need_k, need_v, bad, len(Ts), margins


LAUNCH_ROOTS = ('ctrl_go', 'kgo', 'vgo')
CAL_GEN_LAT = 10                # qkd_attn_cal_gen (KVJ-B): go -> done edges (10-edge pipeline, II 1)
STAGE_START_EDGE = 1            # qkd_static_kv_layer_programme: stage_start registered one edge after the stage load
TOKEN_START_PHASE_U = 0         # 625 x (token run start core edge) mod 768: the run start sits on the reset-release beat


def token_phases(period, phi0=TOKEN_START_PHASE_U):
    """the HBM-beat phases (625 u x start mod 768) every token run start of a run of tokens takes: one phase when the
    period is a multiple of 768 core edges, else up to 768 (token n at phi0 + 625 n P)"""
    return sorted({(phi0 + CORE_U * n * period) % HBM_U for n in range(HBM_U)})


def launch_gap(cyc, pr, phi):
    """qkd_static_kv_phase_launch next_gap (u) at the toggle edge of a root emitted at token cycle cyc: programme
    internal start +1, lprg -> group tree, go_q capture at the group tile, toggle one edge later (phase_launch.launch)"""
    c = cyc + 1 + pr['groups'] + 1
    return (pr['phase']['PH0'] - phi - CORE_U * (c + 1)) % HBM_U or HBM_U


def launch_legal(cyc, pr, phases):
    lo, hi = pr['phase']['SAFE_LOW_U'], pr['phase']['SAFE_HIGH_U']
    return all(lo <= launch_gap(cyc, pr, ph) <= hi for ph in phases)


def phase_align(pr, rel, frame, period, law, lead_k, lead_v):
    """Choose, once per compile, a V advance a (vgo and the controller V run move a core edges earlier than kgo + d_v)
    and per stage s an advance d_s (ctrl_go / kgo / vgo of stage s all move d_s edges earlier) so that all 108 launches
    sit inside the phase window at every token phase; minimise a + max d_s.  Moving a launch earlier only lengthens a
    fetch lead: the V ring room (law margins) bounds a + d_s, the K ring occupancy bounds d_s.  A period that is not a
    multiple of 768 core edges gives each launch every phase, so no choice holds and the compile refuses."""
    phases = token_phases(period)
    m = law['margins']
    v_room = m['v_ring_slack_core'] + (lead_v - law['lead_v'])          # V may move this many core edges earlier
    k_base = lead_k - law['lead_k']
    # K: the law-wide K lead already over-fills the 64-slot return ring at short contexts (peak at d = 0 reported
    # below, OPEN to the K ring owner); the alignment may only add the few sectors its advance lands early
    k_ok = lambda d: d + k_base <= EARLY_MAX
    best = None
    for a in range(EARLY_MAX + 1):
        adv = []
        for s in range(36):
            kc, vc = frame[s] + rel['kgo'], frame[s] + rel['vgo'] - a
            d = next((d for d in range(EARLY_MAX + 1) if launch_legal(kc - d, pr, phases) and launch_legal(vc - d, pr, phases)), None)
            if d is None:
                break
            adv.append(d)
        if len(adv) != 36:
            continue
        dm = max(adv)
        if a + dm + 1 > v_room or not k_ok(dm):          # +1: the HBM edge of an earlier launch may round one edge earlier
            continue
        if best is None or (a + dm, a) < (best['vgo_advance'] + max(best['stage_advance']), best['vgo_advance']):
            best = dict(vgo_advance=a, stage_advance=adv)
    if best is None:
        raise ValueError(f'no launch alignment within {EARLY_MAX} edges holds at token phases {phases[:4]}.. '
                         f'(token period {period}, phase modulus {HBM_U}, remainder {period % HBM_U})')
    dm = max(best['stage_advance'])
    best.update(token_phases=phases, max_stage_advance=dm, v_ring_room_core=v_room, v_early_used=best['vgo_advance'] + dm + 1,
                k_ring_peak=m['k_ring_peak_by_early_edges'][dm + k_base], k_ring_peak_unaligned=m['k_ring_peak_by_early_edges'][k_base],
                ring_depth=m['ring_depth'],
                k_ring_open='K return-ring peak exceeds ring_depth with the one law-wide K lead (all contexts), before any '
                            'alignment: pre-existing, K ring / lead owner',
                law='ctrl_go = kgo = layer root - d_s; vgo = kgo + d_v - a; e_v follows d_v - a (the controller V run)')
    return best


def phase_legality(pr, launches, period):
    """compiler legality check: every launch inside [SAFE_LOW, SAFE_HIGH] at every token phase the period gives, and the
    held-metadata / per-lane hold of qkd_static_kv_phase_launch (META_HOLD_CORE) between consecutive launches, across
    the token boundary too"""
    ph = pr['phase']
    phases = token_phases(period)
    bad, table = [], []
    for l in launches:
        gaps = sorted({launch_gap(l['token_cycle'], pr, p) for p in phases})
        out = [g for g in gaps if not ph['SAFE_LOW_U'] <= g <= ph['SAFE_HIGH_U']]
        table.append(dict(l, gap_u=gaps[0] if len(gaps) == 1 else [gaps[0], gaps[-1]]))
        if out:
            bad.append(dict(stage=l['stage'], root=l['root'], gaps_outside=len(out), phases=len(phases)))
    hold = []
    seq = sorted(launches, key=lambda l: l['token_cycle'])
    seq2 = seq + [dict(l, token_cycle=l['token_cycle'] + period) for l in seq[:3]]
    for x, y in zip(seq2, seq2[1:]):
        dt = y['token_cycle'] - x['token_cycle']
        if dt and dt <= ph['META_HOLD_CORE'] and (x['stage'] != y['stage'] or x['root'] == y['root']):
            hold.append(dict(a=f'S{x["stage"]}.{x["root"]}', b=f'S{y["stage"]}.{y["root"]}', edges=dt))
    return dict(assumption=f'first token run start at HBM-beat phase {TOKEN_START_PHASE_U} u (q = PH0 at the reset-release '
                           'beat); later runs at start + n x token period' if not CONTROLLER_CORE else
                           'single common clock; launch phase independent of reset release',
                token_period_core=period, token_period_mod_768=period % HBM_U, token_phases=len(phases),
                launches=len(launches), checks=len(launches) * len(phases), outside_window=bad, hold_conflicts=hold,
                window_u=[ph['SAFE_LOW_U'], ph['SAFE_HIGH_U']], launch_table=table)


def runs_from_edges(edges, base, mask):
    """compress sorted RD reservation edges (+ base) into exact Run descriptors (count <= 1023, burst 1..16, gap)"""
    rel = [e + base for e in edges]
    runs, i = [], 0
    while i < len(rel):
        best = (1, 1, 0)
        for burst in range(1, 17):
            if i + burst < len(rel):
                gap = rel[i + burst] - rel[i + burst - 1] - 1
                if not 0 <= gap <= 255:
                    gap = 0
            else:
                gap = 0
            n = 0
            while i + n < len(rel) and n < 1023 and rel[i + n] == rel[i] + n + (n // burst) * gap:
                n += 1
            if n > best[0]:
                best = (n, burst, gap)
        n, burst, gap = best
        runs.append(CCI.Run(rel[i], n, burst, gap, mask=mask))
        i += n
    return runs


def pacing_of(put):
    from tools.qwen_static_kv.landing_cal_golden import pacing
    return pacing([x - put[0] for x in put]) if put else (511, 0)


# ---- KV-PROG17 10-20: the retirement contract of the r16 STATUS (K.STA.RETIRE), built from the DIE health plane ----------
# OT_KV_RETIRE_SUCCESSOR=<run>/health_successor.json (kv_health_plane install: every source's measured plane edges on the
# die netlist), OT_KV_RETIRE_RESET (default the committed GEN7 reset candidate), OT_KV_RETIRE_RESET_DEPTH (default the
# die's rst_regional.json max_total_depth beside the successor: depth for sources the GEN7 candidate does not list).
RETIRE_RESET_DEFAULT = 'results/arch/kv_fault_reset_1019/gen7_evidence.tar.gz:gen7/reset_branch_candidate.json'
RETIRE_HOLD_BOUND = 273      # qkd_rst_region_pr_h273b HOLD (kvsys_prep OT_KV_RST_HOLD=273)


def die_retirement_contract(rx_cmd, tx_first, tx_end, service_end, token_period):
    import kv_retirement_contract as RC
    succ = Path(os.environ['OT_KV_RETIRE_SUCCESSOR'])
    rst = os.environ.get('OT_KV_RETIRE_RESET', str(ROOT / RETIRE_RESET_DEFAULT))
    depth = os.environ.get('OT_KV_RETIRE_RESET_DEPTH')
    if depth is None and (succ.parent / 'rst_regional.json').is_file():
        depth = json.loads((succ.parent / 'rst_regional.json').read_text())['max_total_depth']
    prog = dict(compiled_rx_cmd=rx_cmd, compiled_tx_first=tx_first, compiled_end=tx_end, service_end=service_end,
                token_period=token_period)
    c = RC.build(succ, rst, prog, LINK_TXL + LINK_PHY, default_depth=None if depth is None else int(depth))   # link = LINK_ARGS --txl / --phy
    need = c['reset']['required_sink_release_depth']
    reset = final_reset_calendar()
    if reset is not None:
        # Budget the generated station delay against THIS die plane's whole-plane requirement (K.RST 10-21: never a
        # constant from an older plane -- the 325 of PROG17/d22hl2 made every opt-in run read 414 > HOLD273).
        need = need + int(reset['max_added_reset_edges'])
        c['reset'].update(required_sink_release_depth=need,
                          hold_counter_bits=max(8,math.ceil(math.log2(need))),
                          final_reset_stations=reset)
        for source in c['sources']: source['sink_release_age'] = need
    c['reset'].update(bound_hold=RETIRE_HOLD_BOUND, fits_bound_hold=need <= RETIRE_HOLD_BOUND,
                      default_depth=None if depth is None else int(depth))
    return c


# ---- the compile -------------------------------------------------------------------------------------------------------
def compile_all(pr, epoch=0x0b0b, program_words=None, workdir=None, die_cfg_words=None, retirement_contract=None, status_delay=None, die_cfg_ages=False):
    r16 = attn_r16()
    if status_delay is None:     # KV-BIND4: the bound r16 tile's STATUS_DELAY (213) is a die fact, not an option
        status_delay = r16['status_delay']
    elif r16['on'] and status_delay != r16['status_delay']:
        raise ValueError(f"r16 attention tile binds STATUS_DELAY {r16['status_delay']}, compile asked for {status_delay}")
    # die_cfg_words: the pre-boot target-10 image (kv_static_kvjf_join.die_cfg_image from a die plan's ECTL cfg + reset
    # delays); without it the bundle carries targets 0..9, 11..13 and the die plan supplies target 10
    sfi = _sfi()
    prog = program_words or sfi.bench_program()
    if len(prog) != sfi.PW + sfi.DW:
        raise ValueError('HOST programme image must be PW1024 + DW8 words')
    digest = sfi.image_digest(prog)
    with tempfile.TemporaryDirectory(dir=workdir) as td:
        cal = link_calendar(td, status_delay)
        link_words = link_cfg_words(Path(td) / 'cal')
    link_check = link_image_check(link_words, cal)        # KV-LINKCFG-MU: target 11 == the bound image (fail closed)
    hl = pr.get('hroot_landing', dict(chain=0, fan=0, gather=0, embedding=0))
    es_relay, es_return = [hl['chain']] * 4, [hl['embedding']] * 4
    _die_rs = os.environ.get('OT_KV_EMB_FILL_RELAYS')     # KV-CAL15: compile targets 12/13 on the plan's real relays
    _chain = die_pc_chain() if _die_rs else None
    if _die_rs and pr['kind'] == 'die':                   # (down / return per stack + root-join skew + LAND, emb_fill law)
        _f = emb_fill(cal['program'], pr.get('cal_deltas') or CAL_DELTAS_ZERO, die_emb_relays(_die_rs), chain=_chain)
        es_relay, es_return = _f['down'], _f['ret']
    es_pc, es_beat = es_cfg_words(relay=es_relay, return_relay=es_return, chain=_chain)
    prog_cal = cal['program']
    lay = prog_cal['layers']
    starts = [l['start'] for l in lay]
    msgs = cal['messages']
    seg0 = [m for m in msgs if m.get('seg', 0) == 0]
    cmd = [m for m in seg0 if m['src'] == 'C' and m['rx_port'] == 0 and m['kind'] == 1]
    kvn = sorted((m for m in seg0 if m['src'] == 'C' and m['rx_port'] == 3 and m['kind'] == 5), key=lambda m: m['beat'])
    st = [m for m in seg0 if m['src'] == 'K' and m['tx_port'] == 0 and m['kind'] == 4]
    res = sorted((m for m in seg0 if m['src'] == 'K' and m['tx_port'] == 0 and m['kind'] == 3), key=lambda m: m['beat'])
    if len(cmd) != 1 or len(st) != 1 or len(kvn) != 4 or len(res) != 32:
        raise ValueError('link calendar: one CMD / STATUS, 4 KVN and 32 RESULT beats per layer run expected')

    # ---- attention programme: link-fixed words ----
    cmd_ev = cmd[0]['rx_out'] + LR.D2D_OUT + pr['rx']           # CMD at the attention programme's rx pin (run-base)
    run_ev = cmd_ev - LR.RX_CMD
    start_qk = run_ev + LR.RX_CMD + LR.Q_TO_START + r16['rx_edges']   # KV-BIND4: r16 registered RX validation +1
    tx_first = result_slot_law()(res[0]['cyc'] + LR.D2D_OUT, cmd_ev, LR.RX_CMD, pr['tx_slot'])   # att_tx_slot of RESULT beat 0 at the programme
    tx_end = tx_first + 34 + status_delay
    service_end = tx_first - LR.RX_CMD - 2 + 31 - r16['tx_shift']   # r16: TX_SHIFT 1 -> tx_first 1751, SERVICE_END 1777
    if res[-1]['cyc'] - res[0]['cyc'] != 31 or st[0]['cyc'] != res[0]['cyc'] + 33 + status_delay:   # static_ctl: STATUS at tx_first + 33
        raise ValueError('RESULT burst / STATUS not on consecutive link slots')

    retirement = None
    if status_delay:
        if retirement_contract is None and os.environ.get('OT_KV_RETIRE_SUCCESSOR'):
            retirement_contract = die_retirement_contract(LR.RX_CMD, tx_first, tx_end, service_end,
                                                          cal['program']['token_period'])
        if retirement_contract is None:
            raise ValueError('delayed STATUS requires a complete retirement contract (OT_KV_RETIRE_SUCCESSOR=<run>/'
                             'health_successor.json builds it from the die health plane)')
        from kv_retirement import prove
        retirement = prove(retirement_contract, tx_first, tx_end - 1)
        retirement['reset'] = retirement_contract.get('reset')
        retirement['inputs'] = {k: v for k, v in (retirement_contract.get('inputs') or {}).items() if k != 'programme'}
        if not retirement['qualified']:
            if os.environ.get('OT_KV_RETIRE_LOGICAL', '0') != '1':
                raise ValueError('delayed production STATUS requires qualified deadline/path/reset evidence '
                                 '(OT_KV_RETIRE_LOGICAL=1 compiles on the LOGICAL_ONLY contract, recorded NOT a release)')
            retirement['release'] = ('NOT_RELEASE: LOGICAL_ONLY retirement (no measured native path / reset / cross-root '
                                     'skew receipts); the frame and slots are final, the qualification is owed')

    # ---- K / V leads and the layer roots ----
    plans, P, lead_k, lead_v = pc_plans(pr)
    law = None
    if pr['kind'] == 'component':                           # the bench-fed image used the capacity screen's lead
        lead_k = KC.screen_36_capacity(T_MAX, P)['layer']['qk_start_after_prefetch_core']
    else:
        lk, lv, bad, nT, margins = law_check(pr, plans)
        if bad:
            raise ValueError(f'one calendar law per group does not hold for every context: {bad[:5]}')
        law = dict(contexts_checked=nT, lead_k_T8192=lead_k, lead_v_T8192=lead_v, lead_k=lk, lead_v=lv, margins=margins)
        lead_k, lead_v = max(lead_k, lk), max(lead_v, lv)
    att8192 = attention_calendar(T_MAX, pr)
    e_k = CMD_LEAD + 2
    if pr['kind'] == 'component':
        kgo_ev, d_v = start_qk - lead_k, KC._pv_start(T_MAX)    # layer_roots_from_link: kgo = start_qk - lead, vgo = kgo + PV
    else:
        kgo_ev = start_qk - lead_k - crossing_core(e_k + cal_pin_edges(pr), pr) - 1 - pr['groups'] - 1
        d_v = att8192['PV_START'] + lead_k - lead_v - 2
    gs = group_start_doc() if pr['kind'] == 'die' else None
    if HBM_EARLY and not gs:
        raise ValueError('OT_KV_HBM_EARLY needs OT_KV_GROUP_START: only there the landed lanes to the HBM are checked')
    if gs:                                                  # roots measured against the first request at every group (kv_group_start.py)
        from tools.qwen_kv_die import kv_group_start as GS
        gs = (GS.rebase(gs[0], run_ev - pr['att'] + LR.START_LEAD - pr['start_relays']), gs[1])
        kgo_ev, d_v = gs[0]['kgo'] - (LR.START_LEAD - pr['start_relays']), gs[0]['vgo'] - gs[0]['kgo']
    wdie = writer_die(_die_rs, pr.get('cal_deltas') or CAL_DELTAS_ZERO, _chain) if _die_rs and pr['kind'] == 'die' else None
    kvn_age = pr['kvn']
    if wdie and os.environ.get('OT_KV_WRITER_DIE', '0') == '1':   # KV-EMBWIN16: writer start on the die's KVN relays
        kvn_age = wdie['kvn_relays']
        wdie['writer_start_kvn_age'] = dict(ages_table=pr['kvn'], compiled=kvn_age)
    writer_ev = kvn[0]['rx_out'] + LR.D2D_OUT + kvn_age - LR.WRITER_T0 - pr['writer']
    if kgo_ev < CTRL_LEAD:
        raise ValueError(f'K fetch root {kgo_ev} edges after the layer start: no room for the controller lead {CTRL_LEAD}')
    rel = dict(ctrl_go=kgo_ev - CTRL_LEAD, kgo=kgo_ev, vgo=kgo_ev + d_v, attention_issue=run_ev - LR.ISSUE_TO_RUN - pr['att'],
               attention_run=run_ev - pr['att'], writer_start=writer_ev, link_start=LR.LINK_START,
               expected_quiet=status_quiet(st[0]['cyc'], pr))
    lead = LR.START_LEAD - pr['start_relays']
    rel = {k: (v + lead if k != 'link_start' else v) for k, v in rel.items()}
    ends = [starts[1]] + [lay[s]['start'] - lay[s - 1]['start'] for s in range(2, 36)] + [lay[35]['cycles']]
    frame = [sum(ends[:s]) + (starts[0] if s == 0 else 0) for s in range(36)]   # token cycle of a stage's root 0
    align = None
    if pr['phase']:
        align = phase_align(pr, rel, frame, prog_cal['token_period'], law, lead_k, lead_v)
        d_v -= align['vgo_advance']
        rel['vgo'] -= align['vgo_advance']
    group_start = hbm = None
    if gs:
        if align and (align['vgo_advance'] or any(align['stage_advance'])):
            raise ValueError('group starts: the phase alignment moves the launch roots away from the attention run')
        if pr.get('pc_group_pads'):
            raise ValueError('group starts: PC groups of different bus depth (pads) are not benched')
        if rel['ctrl_go'] < 0:
            raise ValueError(f'group starts: ctrl_go {rel["ctrl_go"]} before the layer start')
        group_start = GS.solve(gs[0], GS.lane_values(gs[1], dict(vport=pr['vport_ages'])), rel['attention_run'], group_lead(rel), pv_start_by_context(pr, service_end))
        rounds = hbm_rounds(gs[1])
        hbm = dict(early=HBM_EARLY, phy_regs=HBM_PHY_REGS, phy_regs_from='OT_KV_HBM_PHY_REGS' if os.environ.get('OT_KV_HBM_PHY_REGS') else 'assumed',
                   round_min=min(rounds.values()), round_max=max(rounds.values()))
    rows = []
    for s in range(1, 37):
        base = starts[0] if s == 1 else 0
        roots = {k: (v + base if k != 'link_start' else v) for k, v in rel.items()}
        if align:
            for k in LAUNCH_ROOTS:
                roots[k] -= align['stage_advance'][s - 1]
        roots['stage_end'] = ends[s - 1]
        rows.append(dict(stage=s, roots=roots))
    img = assemble_rows(rows, digest, epoch)
    if align:
        for e in img['events']:
            if e['kind'] in LAUNCH_ROOTS and e['token_cycle'] != frame[e['stage'] - 1] + rel[e['kind']] - align['stage_advance'][e['stage'] - 1]:
                raise ValueError(f'stage frame model differs from the layer image at S{e["stage"]}.{e["kind"]}')
    if img['token_core_cycles'] != prog_cal['token_cycles_through_L35']:
        raise ValueError('layer frames differ from the link token cycles')
    layer_words = img['words']

    # ---- writer programme (target 2): word slots after the writer start ----
    t = [LR.WRITER_T0 + (m['rx_out'] - kvn[0]['rx_out']) for m in kvn]
    stop = t[3] + WRITER_STOP_AFTER
    if t[0] < 4 or any(b <= a for a, b in zip(t, t[1:])) or stop - t[3] < 3:
        raise ValueError('writer programme slots violate qkd_kv_native_programme boot checks')
    writer_words = [w for _ in range(36) for w in t + [stop]] + [FOOTER_WRITER]

    # ---- ownership (target 3): go = token start (programme internal start) ----
    quiet36 = max(e['token_cycle'] for e in img['events'] if e['kind'] == 'expected_quiet')
    cd = pr.get('cal_deltas') or CAL_DELTAS_ZERO
    own_lead = cd['ctl_own_leave']                     # KV-CAL15: c32 drain guards 2 edges earlier -> leave +2
    own = [3, quiet36 + 1 + own_lead, img['token_core_cycles'], OWN_SEAL]
    if not 3 <= own[0] < own[1] < own[2]:
        raise ValueError('ownership roots out of order')

    # ---- per-group landing / front calendars (targets 4, 5) ----
    group = {}
    d_hbm_floor = (CORE_U * d_v) // HBM_U
    for s, stn in enumerate(STACKS):
        for g in range(8):
            pcs = [SKC.physical_pc(s, g, q) for q in range(4)]
            k = [plans[pc]['k'] for pc in pcs]
            v = [plans[pc]['v'] for pc in pcs]
            if any(x['put'] != k[0]['put'] for x in k) or any(x['put'] != v[0]['put'] for x in v):
                raise ValueError(f'group {stn}{g}: the four PCs need one put stream (one calendar leaf a group)')
            kp0, kgap = pacing_of(k[0]['put'])
            vp0, vgap = pacing_of(v[0]['put'])
            # front A (K) -> first put; V uses the same RD base convention through the controller's V run
            h0_k = e_k + cal_pin_edges(pr) + k[0]['go'][0] + PUT_AFTER_GO - k[0]['issue'][0]
            h0_v = e_k + cal_pin_edges(pr) + v[0]['go'][0] + PUT_AFTER_GO - v[0]['issue'][0]
            if pr['crossing'] and h0_k != h0_v:
                raise ValueError(f'group {stn}{g}: K / V first-put ages differ ({h0_k} / {h0_v}); one H0 per leaf')
            h0 = h0_k
            xu = XU_STRICT if pr['crossing'] else 0
            h0_l = h0 + (LAUNCH_HBM_EDGES if pr['crossing'] else 0)
            if not (0 <= xu < 768 and 0 <= h0_l < 256 and 0 <= h0 - 3 < 256 and 0 <= pr['ld'] <= 8 and 0 <= pr['rc'] < 16):
                raise ValueError(f'group {stn}{g}: calendar constant outside its field')
            ident = (s << 3) | g
            # KV-R5F-BENCH 12-04 / KV-LD-BOUND 12-25: the landing expected_put must meet the PC's actual_valid on the SAME edge:
            # LD = fixed return edges of the bound core (4 for the split cores) + go + back stages of the group bus, counted in the bound RTL
            # (plan_pc_group_ld).  Without that table (component profile, or legacy-declared by name): LD of the ages file, or the
            # declared-row depth with OT_KV_LD_PER_GROUP=1.
            ld_by = pr.get('pc_group_ld') or {}
            ld_g = pr['ld']
            if ld_by:
                ld_g = ld_by[f'{stn}_{g}']
            elif os.environ.get('OT_KV_LD_PER_GROUP') == '1':
                d_g = (pr.get('cal_pin_edges', CAL_PIN_EDGES) - CAL_PIN_EDGES) - (pr.get('pc_group_pads') or {}).get(f'{stn}_{g}', 0)
                ld_g = LD_RETURN_BASE + d_g
                if not 0 <= ld_g <= 8:
                    raise ValueError(f'group {stn}{g}: LD {ld_g} outside its field')
            rc_g = pr['rc']
            if group_start:                                 # measured on the bound split cores; LD above 8 needs the LDX landing
                x = group_start[f'{stn}_{g}']
                h0, h0_l, ld_g, rc_g = x['h0_front'], x['h0_landing'], x['ld'], x['rc']
                if not (3 <= h0 < 256 and h0_l < 256 and group_start_ld_fits(ld_g, ld_by.get(f'{stn}_{g}')) and rc_g < 16):
                    raise ValueError(f'group {stn}{g}: calendar constant outside its field')
            group[f'{stn}_{g}'] = dict(index=8 * s + g, pcs=pcs, K=dict(P0=kp0, GAP=kgap, n=len(k[0]['put'])),
                                       V=dict(P0=vp0, GAP=vgap, n=len(v[0]['put'])), H0_front=h0, H0_landing=h0_l, XU=xu,
                                       landing_words=[ident, xu, h0_l, (ld_g << 4) | rc_g, (kgap << 9) | kp0, (vgap << 9) | vp0],
                                       front_words=[ident, 0, h0, 0, (kgap << 9) | kp0, (vgap << 9) | vp0])
    landing_words = [w for k_ in sorted(group, key=lambda n: group[n]['index']) for w in group[k_]['landing_words']]
    front_words = [w for k_ in sorted(group, key=lambda n: group[n]['index']) for w in group[k_]['front_words']]

    # ---- per-PC controller calendars (targets 6..9): K and V RD reservations + the command template ----
    e_v = e_k + d_hbm_floor + (1 if pr['crossing'] else 0)
    ctrl, ctl_open = {}, 0
    pads = pr.get('pc_group_pads') or {}
    pc_pad = {SKC.physical_pc(s, g, q): pads.get(f'{stn}_{g}', 0)
              for s, stn in enumerate(STACKS) for g in range(8) for q in range(4)}
    pc_shift = pc_start_shift(group_start)
    pc_ctx = {SKC.physical_pc(s, g, q): (s, g) for s in range(4) for g in range(8) for q in range(4)}
    if set(pads) - {f'{stn}_{g}' for stn in STACKS for g in range(8)}:
        raise ValueError(f'PC group pads name unknown calendar groups {sorted(pads)}')
    for s in range(4):
        for pcl in range(32):
            pc = 32 * s + pcl
            pl, shift = plans[pc], pc_shift[pc]
            try:
                z, runs, k0, v0, opens = pc_programme(pl['k']['issue'], pl['v']['issue'], e_k + CTRL_LEAD - HBM_EARLY + shift + pc_pad[pc],
                                                      e_v + CTRL_LEAD - HBM_EARLY + shift + pc_pad[pc], pc_ctx[pc] if PCC_CTX else None)
            except ValueError as err:
                raise ValueError(f'PC {pc}: {err}') from None
            ctl_open = max(ctl_open, opens)
            words = []
            for w in z['words']:
                words += [w & ((1 << 64) - 1), w >> 64]     # cfg addr[4] selects the high half: addr n -> low, 16+n -> high
            lo, hi = words[0::2], words[1::2]
            ctrl[pc] = dict(runs=len(runs), k_first=k0, v_first=v0, pad=pc_pad[pc], shift=shift, words=lo + hi)
    ctrl_targets = {6 + s: [w for pcl in range(32) for w in ctrl[32 * s + pcl]['words']] for s in range(4)}

    # ---- phase legality of the launches at every token phase ----
    phase = None
    if pr['phase']:
        period = prog_cal['token_period']
        launches = [dict(stage=e['stage'], root=e['kind'], token_cycle=e['token_cycle']) for e in img['events']
                    if e['kind'] in LAUNCH_ROOTS]
        phase = phase_legality(pr, launches, period)
        phase['unpadded_counterfactual'] = {k: v for k, v in phase_legality(
            pr, launches, prog_cal.get('token_period_pad', {}).get('unpadded', period)).items() if k != 'launch_table'}
        phase['alignment'] = align
        if phase['outside_window'] or phase['hold_conflicts']:
            raise ValueError(f'phase launches illegal: {phase["outside_window"][:5]} {phase["hold_conflicts"][:5]}')

    # ---- attention control tile: N1 generator start and the service root's PV relay lead (KVJ-B note 10-17) ----
    # qkd_attn_cal_gen (KVJ-B 58f9ebdbb) is a CAL_GEN_LAT-edge pipeline started by the layer programme's stage-1
    # stage_start (registered: token cycle 1); the attention programme samples the calendar at its issue.  Both pulses
    # ride the same lprg -> attention control tile relays (pr['att']), so the margin is the root difference.
    issue1 = rows[0]['roots']['attention_issue']
    gen_go = STAGE_START_EDGE
    if issue1 - gen_go < CAL_GEN_LAT:
        raise ValueError(f'attention calendar generator go at {gen_go} is not {CAL_GEN_LAT} edges before the issue {issue1}')
    pv_starts = [attention_calendar(T, pr, service_end)['PV_START'] for T in sorted(set(LAW_TS) | {1, 2, 8192})]
    link_ages = (pr.get('link_ages') or {})
    pv_lead = link_ages.get('attention_to_pv', {}).get('edges')
    if pv_lead is not None and not 0 <= pv_lead < min(pv_starts):
        raise ValueError(f'service root PV_LEAD {pv_lead} must be below every PV_START (min {min(pv_starts)})')
    att_ctl = dict(cal_gen=dict(go='layer_programme stage_start of stage 1', go_token_cycle=gen_go, latency=CAL_GEN_LAT,
                                first_issue_token_cycle=issue1, margin=issue1 - gen_go - CAL_GEN_LAT,
                                relays='go and issue both cross lprg -> attention tile (%d edges): margin unchanged' % pr['att']),
                   service_root=dict(PV_LEAD=pv_lead, cls='MEASURED' if pv_lead is not None else 'PENDING',
                                     source='die ages link.attention_to_pv (attention control tile -> pvw_0/1 st relay edges)',
                                     pv_start_min=min(pv_starts), bound=f'0 <= PV_LEAD < {min(pv_starts)} (qkd_attn_service_root '
                                     'local_fault when PV_START_AGE <= PV_LEAD); start_pv leaves PV_LEAD edges early, the '
                                     'calendar words are unchanged',
                                     open=None if pv_lead is not None else 'the kvs13 plan has no service-root -> pvw st bus yet: '
                                     'price PV_LEAD from the static floorplan (KVJ-G) and recompile'))

    # ---- attention words ----
    att = dict(compiled_rx_cmd=LR.RX_CMD, compiled_tx_first=tx_first, compiled_end=tx_end, service_end=service_end,
               start_qk_run_age=start_qk - run_ev, law='calendar(T) = attention_calendar(T, profile, service_end): R stretched so '
               'PV_START + max(P0, P1, R) + 48 + F_DLY = service_end for every T in 1..8192',
               samples={}, control=att_ctl, retirement=retirement)
    for T in (1, 128, 1000, 2048, 4096, 6144, 8192):
        c = attention_calendar(T, pr, service_end)
        att['samples'][str(T)] = dict(cal=AC.hexcal(c), fields=c)
    if pr['kind'] == 'die':                                 # HKV-DIE3: every context vs the bound hub / pvfin refusals
        att['checks'] = attention_checks(pr, service_end, pr.get('fr_ofs'), Ts=sorted(set(range(1, 8193, 16)) | {8192}))

    # ---- boot bundle ----
    sfi_pw = sfi.PW
    images = [dict(target=1, program=layer_words, descriptors=[]), dict(target=2, program=writer_words, descriptors=[]),
              dict(target=3, program=own, descriptors=[]), dict(target=4, program=landing_words, descriptors=[]),
              dict(target=5, program=front_words, descriptors=[])] + \
             [dict(target=t_, program=ctrl_targets[t_], descriptors=[]) for t_ in (6, 7, 8, 9)] + \
             [dict(target=LINK_CFG_TARGET, program=link_words, descriptors=[]),        # KVJ-G2b: the HOST loader +
              dict(target=ES_CFG_TARGETS[0], program=es_pc, descriptors=[]),          # bundle encoder accept 10..13
              dict(target=ES_CFG_TARGETS[1], program=es_beat, descriptors=[])] + \
             ([dict(target=10, program=list(die_cfg_words), descriptors=[])] if die_cfg_words else []) + \
             [dict(target=0, program=prog[:sfi_pw], descriptors=prog[sfi_pw:])]
    mu = None
    if MU:              # MU-KV-BOOT 10-19 (OT_KV_MU=1): target 1 MU form + target 3 MU ownership roots (mu_calendar)
        ctl = None
        if PCC_RF4:         # the shared PC controllers as an exclusive resource of the frame + the embedding fetch in an open window
            f0 = emb_fill(prog_cal, cd, die_emb_relays(_die_rs) if _die_rs else None, chain=_chain)
            ctl = dict(busy=ctl_open + STATIC_MIN, window=ctl_open, fetch=f0['controller_span'],
                       age=1 + pr['groups'] + 1 + cal_pin_edges(pr))
            # every KV word of a layer must wait at its controller when the window opens: STATIC_MIN serves waiting words only
            lastw = (rel['writer_start'] + max(t) + 2 + (wdie['worst_ctrl_es_age'] if wdie else 0)) - (rel['ctrl_go'] + ctl['age'])
            if lastw >= ctl_open:
                raise ValueError(f'last KV word reaches its controller {lastw} edges after the calendar start, window opens at {ctl_open}')
            ctl['last_write'] = lastw
        mu = mu_images(layer_words, own, lead=own_lead, att_end=tx_end - LR.RX_CMD, ctl=ctl,
                       phase=None if not pr['phase'] else dict(PH0=pr['phase']['PH0'], lo=pr['phase']['SAFE_LOW_U'],
                                                               hi=pr['phase']['SAFE_HIGH_U'], groups=pr['groups'],
                                                               core_u=CORE_U, beat_u=HBM_U))   # TOK-QK-MUFS: this compile's ticks
        layer_words, own = mu['layer'], mu['ownership']
        images[0] = dict(target=1, program=layer_words, descriptors=[])
        images[2] = dict(target=3, program=own, descriptors=[])
    periods = one_period(prog_cal, (mu or {}).get('frame'), (ROOT / LINK_IMAGE).read_text()) if os.environ.get('OT_KV_TOKEN_PERIOD') else None
    bundle = PTF.encode_boot_bundle(epoch, images, mu=MU, die_cfg_ages=die_cfg_ages)
    if int(bundle['images'][-1]['digest'], 16) != digest:
        raise ValueError('HOST ISA image digest differs from the layer programme LP_DIGEST')
    die_rs = os.environ.get('OT_KV_EMB_FILL_RELAYS')      # KV-CAL15: the plan's relay_stages.json (case_kv/)
    fill = emb_fill(prog_cal, cd, die_emb_relays(die_rs) if die_rs else None, chain=_chain)
    if os.environ.get('OT_KV_EMB_FILL_STRICT', '0') == '1' and fill['status'] != 'PASS':
        raise ValueError(f'embedding fill deadline: margin {fill["margin"]} (last join word {fill["last_word"]} + 1 > row_tx '
                         f'slot {fill["row_tx_slot"]}); embed window {fill["embed_window"]} -> {fill["embed_window_needed"]}')
    return dict(profile=pr, cal_deltas=cd, emb_fill=fill, writer_die=wdie, mu_frame=(mu or {}).get('frame'), link=dict(cmd_event=cmd_ev, run_event=run_ev, start_qk=start_qk, result_first_slot=res[0]['cyc'],
                                      token_cycles=prog_cal['token_cycles_through_L35'], token_period=prog_cal.get('token_period'),
                                      token_period_unpadded=prog_cal.get('token_period_pad', {}).get('unpadded'),
                                      token_path=cal['token_path_input'], one_period=periods, attention_run_layer1=rel['attention_run'],
                                      group_start_run=gs[0].get('run') if gs else None),
                leads=dict(k=lead_k, v=lead_v, kgo_event=kgo_ev, vgo_minus_kgo=d_v, e_k=e_k, e_v=e_v, start_lead=lead, law=law),
                layer=dict(rows=rows, words=layer_words, digest=digest, epoch=epoch, token_core_cycles=img['token_core_cycles'],
                           events=img['events']),
                writer=dict(slots=t, stop=stop, words=writer_words), ownership=dict(words=own, go='token start (assumed)'),
                groups=group, group_start=group_start, hbm_reads=hbm, landing_words=landing_words, front_words=front_words, controller=ctrl, controller_targets=ctrl_targets,
                attention=att, phase=phase, images=images, bundle=bundle,
                # dispatcher target 11 (LINKCFG=1, order 1..9, 11, 0); in the HOST class-8 bundle (KVJ-G2b: the HOST
                # loader / program_target_frames accept targets 0..13; target 10 = pass 1 from the die plan)
                link_cfg=dict(target=LINK_CFG_TARGET, program=link_words, check=link_check),
                # dispatcher targets 12 / 13 (ESCFG=1, order 1..9, 11, 12, 13, 0): the KVJ-C3 PC chain root + join4_cal
                # calendar constants (kvjc3_pc_chain.boot_words at ctrl_lat ES_CFG_CTRL_LAT, relays 0); same HOST note
                es_cfg=dict(targets=list(ES_CFG_TARGETS), pc=es_pc, beat=es_beat, ctrl_lat=ES_CFG_CTRL_LAT, relay=es_relay, return_relay=es_return, pc_chain=_chain))


# ---- MU-KV-BOOT 10-19: the multi-user boot images (OT_KV_MU=1) ---------------------------------------------------------
MU = __import__('os').environ.get('OT_KV_MU', '0') == '1'


def mu_images(layer_words, own_words, receipt=False, lead=0, att_end=None, phase=None, ctl=None):
    """KV-PROG17 10-20: the frame compiler runs on THIS compile's attention busy end and phase-launch profile (PH0, SAFE
    window, lprg -> group relay edges); mu_calendar's module defaults are the committed 10-17 die report (groups 67), so a
    die whose relays moved got every user-0 launch judged on stale phases."""
    from tools.qwen_static_schedule import mu_calendar as MC
    keep = MC.KV_ATT_END, dict(MC.KV_PHASE), MC.KV_LINK
    keep_ctl = MC.KV_CTL
    try:
        if phase is not None:
            MC.KV_PHASE.update(phase)
        env = __import__('os').environ
        if env.get('OT_KV_MU_LINK_WINDOWS', '0') == '1':
            # KV-CAL2-I 12-03 (opt-in, default off = unchanged): the frame takes the compute die's op windows and L0 front
            # from the pair link calendar this build compiled beside OT_KV_LINK_IMAGE (mu_kv_link_check)
            img = Path(env['OT_KV_LINK_IMAGE'])
            MC.KV_LINK = MC.kv_link_params(json.loads((img.parent / 'program/calendar.json').read_text()), img.read_text())
        MC.KV_CTL = dict(busy=ctl['busy'], fetch=(ctl['fetch'][0] - ctl['age'], ctl['fetch'][1] - ctl['age'])) if ctl else None
        return _mu_images(layer_words, own_words, receipt, lead, att_end, ctl)
    finally:
        MC.KV_ATT_END = keep[0]
        MC.KV_CTL = keep_ctl
        MC.KV_LINK = keep[2]
        MC.KV_PHASE.clear()
        MC.KV_PHASE.update(keep[1])


def _mu_images(layer_words, own_words, receipt=False, lead=0, att_end=None, ctl=None):
    """the 4-user forms of targets 1 and 3 from the single-user ones: target 1 = rows + digest + epoch + the GAP[4][36]
    block compiled by mu_calendar (kv_frame_of_record on these rows) + seal at 470 (qkd_static_kv_layer_programme_mu,
    loaded through qkd_static_kv_boot_dispatch_mu); target 3 = enter 3, leave / deadline = the max over users
    (qkd_static_kv_ownership_calendar_mu re-arms on every user's go).  The single-user roots must be the ones the
    rows imply (enter 3, leave = stage-36 quiet + 1, deadline = token cycles)."""
    from tools.qwen_static_schedule import mu_calendar as MC
    MC.KV_TOKEN_PERIOD = int(os.environ['OT_KV_TOKEN_PERIOD']) if os.environ.get('OT_KV_TOKEN_PERIOD') else None
    # KV-PROG17 10-20: the attention busy run is run .. run + compiled_end - RX_CMD (qkd_native_attention_programme: a
    # second user's issue inside it is a sticky fault); 1784 is the priced tile (compiled_end 1786).  The r16 tile's
    # RETIRE_STATIC STATUS tail (+213) and TX shift (+1) extend it to 1998: the frame compiler must see the real span.
    if att_end is not None and att_end != MC.KV_ATT_END:
        if not attn_r16()['on']:
            raise ValueError(f'attention busy end {att_end} != mu_calendar.KV_ATT_END {MC.KV_ATT_END} without the r16 tile')
        MC.KV_ATT_END = att_end
    rows = MC.kv_rows_from_image(list(layer_words))
    accept = (lambda g, st, H: controller_frame_check(rows, g, st, H, **ctl)) if ctl else None
    if LINK_EMB_WIN or attn_r16()['on']:
        # KV-EMBWIN16 10-20: the filler first starts KV_FRAME_STARTS were searched on the priced-window (272) frame; on a
        # grown window the stage frame moves, so the same deterministic search (kv_frame_search seed 1) picks them here
        # KV-PROG17 10-20: OT_KV_MU_FRAME_F=3 = the r16 frame (one filler token a frame, fillers never overlap): with the
        # r16 STATUS tail the KV service window (2,003 edges) no longer fits beside u0 + a second filler (F 2 has no
        # frame: kv_frame_search fails), priced 9,300.6 vs 11,982.4 tok/s aggregate (u0 unchanged) -- COORD decision.
        F = int(os.environ.get('OT_KV_MU_FRAME_F', MC.KV_FRAME_F))
        ft = 1 if F > MC.KV_FRAME_F else None
        fs, _ = MC.kv_frame_search(rows, F, filler_tokens=ft, accept=accept)
        cal, gaps, starts, chk, per_user = MC.kv_frame_of_record(rows, F, tuple(fs), filler_tokens=ft)
    else:
        cal, gaps, starts, chk, per_user = MC.kv_frame_of_record(rows)
    ctl_rec = controller_frame_check(rows, gaps, starts, cal['H'], **ctl) if ctl else None     # refuses the compile
    if ctl_rec and os.environ.get('OT_KV_BUS_GROUPS'):       # a PV column's result word must be collected before the next V job overwrites it
        from tools.qwen_kv_die import pv_result_hold as RHOLD
        ctl_rec['pv_result_hold'] = RHOLD.check(json.loads(Path(os.environ['OT_KV_BUS_GROUPS']).read_text()), ctl_rec['closest'])
    own, per = MC.kv_ownership_roots_mu(rows, gaps)
    if list(own_words) != [3, per['leave_per_user'][0] + lead, per['deadline_per_user'][0], MC.KV_OWN_SEAL]:
        raise ValueError(f'single-user ownership roots {own_words} differ from the layer rows')
    if lead:                # KV-CAL15: the c32 guard lead on the MU leave root too (re-armed window: max over users + lead)
        own = list(own)
        own[1] += lead
        if not own[0] < own[1] < own[2]:
            raise ValueError(f'MU ownership roots {own} out of order with the c32 leave lead {lead}')
    out = dict(layer=MC.kv_layer_image_mu(list(layer_words), gaps), ownership=own, gaps=gaps, starts=starts, checks=chk)
    out['frame'] = None if not isinstance(cal, dict) else dict(F=cal['frame_tokens'], H=cal['H'], T=cal['T'], tokens_per_frame=cal['tokens_per_frame'],
                        aggregate_tok_s=round(cal['aggregate_tok_s'], 1), user_tok_s=[round(u['tok_s'], 1) for u in cal['users']],
                        first_starts=[u['first_start'] for u in cal['users']], att_end=MC.KV_ATT_END,
                        phase_groups=MC.KV_PHASE['groups'], **(dict(controllers=dict(ctl_rec, **ctl)) if ctl else {}))
    if receipt:
        out['receipt'] = MC.kv_gap_receipt(list(layer_words))
    return out


def write_mu(layer_words, own_words, out, root=ROOT):
    """--mu-from: the MU boot images + receipt + the bench's start / event lists from a compiled die image directory"""
    from tools.qwen_static_schedule import mu_calendar as MC
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    m = mu_images(layer_words, own_words, receipt=True)
    rows = MC.kv_rows_from_image(list(layer_words))
    (out / 'target1.hex').write_text(''.join(f'{w:016x}\n' for w in m['layer']))
    (out / 'target3.hex').write_text(''.join(f'{w:016x}\n' for w in m['ownership']))
    H = m['receipt']['frame']['H']
    st2 = {u: [s + k * H for k in range(2) for s in ss] for u, ss in m['starts'].items()}     # two frames
    starts = sorted((s, u, i) for u, ss in st2.items() for i, s in enumerate(ss))
    (out / 'bench_starts.txt').write_text(''.join(f'{s} {u} {i}\n' for s, u, i in starts))
    ev = MC.kv_event_list(rows, m['gaps'], st2)
    (out / 'bench_events.txt').write_text(''.join(f'{c} {u} {s} {mask}\n' for c, u, s, mask in ev))
    # bench negative controls (NOT compiler output: hand-made violations of the compiler's assertions)
    g0 = [list(g) for g in m['gaps']]
    g0[0][5] = 7                                                      # user 0 gap non-zero
    (out / 'mut_u0gap.hex').write_text(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(list(layer_words), g0)))
    gc = [list(g) for g in m['gaps']]
    b1 = st2[1][0] + gc[1][0]                                         # user 1 stage 1 begin onto user 0's kgo edge
    cyc0 = [c for c, u, s, mk in ev if u == 0 and c > b1][0]          # first user-0 event after user 1's begin
    gc[1][0] = m['gaps'][1][0] + (cyc0 - b1)
    (out / 'mut_collide.hex').write_text(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(list(layer_words), gc)))
    (out / 'mut_sealwrong.hex').write_text(''.join(f'{w:016x}\n' for w in layer_words))   # single-user form (seal at 326)
    rec = dict(m['receipt'], sources=dict(layer_image_sha256=hashlib.sha256(bytes(json.dumps(list(layer_words)), 'ascii')).hexdigest(),
                                          compiler=[dict(path=p, sha256=sha(root / p)) for p in (
                                              'tools/qwen_static_schedule/mu_calendar.py', 'tools/qwen_static_schedule/mu_opcal.py',
                                              'tools/qwen_kv_die/kv_static_programme.py')]),
               bench=dict(frames=2, starts=len(starts), event_cycles=len(ev),
                          mutants=dict(mut_u0gap='GAP[0][5] = 7', mut_collide=f'GAP[1][0] + {cyc0 - b1}: user 1 stage 1 '
                                       f'begins on user 0 event cycle {cyc0}', mut_sealwrong='the 327-word single-user image')),
               ownership_target3=m['ownership'])
    (out / 'kv_gap_receipt.json').write_text(json.dumps(rec, indent=1, default=str) + '\n')
    return rec


# ---- operations on actual template ports (opentallas.qwen_kv_static.programme.v1) -------------------------------------
ROOT_PORTS = {
    'ctrl_go': ('hbm_command', [('phase_{st}_{g}', 'ctrl_go')]),
    'kgo': ('k_row', [('phase_{st}_{g}', 'kgo'), ('lcal_{st}_{g}', 'kgo'), ('ki_{st}_{g}', 'kgo')]),
    'vgo': ('v_row', [('phase_{st}_{g}', 'vgo'), ('lcal_{st}_{g}', 'vgo')]),
    'attention_issue': ('head_compute', [('attention_programme', 'issue')]),
    'attention_run': ('head_compute', [('attention_programme', 'run')]),
    'writer_start': ('kv_write', [('wprg', 'start')]),
}


def operations(r):
    ops = []
    for e in r['layer']['events']:
        if e['kind'] not in ROOT_PORTS:
            continue
        kind, cons = ROOT_PORTS[e['kind']]
        operands = []
        for inst, port in cons:
            if '{st}' in inst:
                operands += [dict(instance=inst.format(st=st, g=g), port=port) for st in STACKS for g in range(8)]
            else:
                operands.append(dict(instance=inst, port=port))
        ops.append(dict(id=f'S{e["stage"]}.{e["kind"]}', kind=kind, cycle=e['token_cycle'], domain='core',
                        results=[dict(instance='layer_programme', port=e['kind'])], operands=operands))
        if e['kind'] == 'attention_run':
            ops.append(dict(id=f'S{e["stage"]}.att_cmd_rx', kind='link_transfer', cycle=e['token_cycle'] + r['attention']['compiled_rx_cmd'],
                            domain='core', results=[dict(instance='d2d', port='att_rx_v')],
                            operands=[dict(instance='attention_programme', port='rx_event')]))
            ops.append(dict(id=f'S{e["stage"]}.att_result_tx', kind='link_transfer',
                            cycle=e['token_cycle'] + r['attention']['compiled_tx_first'], domain='core',
                            results=[dict(instance='attention_programme', port='tx_valid')],
                            operands=[dict(instance='d2d', port='att_tx_v')]))
    return ops


def check_ports(ops, root=ROOT):
    """every operand / result names an actual input / output port of the static-join template instance"""
    import kv_static as K
    g, _ = K.template(root)
    specs = {}
    for i in g['instances']:
        sp = K.source(i['source'], i['module'], root)
        specs[i['name']] = {p['name']: p['direction'] for p in sp['ports']}
    for op in ops:
        for key, d in (('operands', 'input'), ('results', 'output')):
            for ep in op[key]:
                if specs.get(ep['instance'], {}).get(ep['port']) != d:
                    raise ValueError(f'{op["id"]}: {ep["instance"]}.{ep["port"]} is not an actual {d}')
    return len(ops)


def priced_template(pr, root=ROOT, ages_path=None):
    """kv_static.template() with kv_static_ages.apply(die ages): every ECTL A takes QK_ISSUE_AGE = the die age (62, the
    far groups' K response; the kit's 34 is too short) and ROW_RETURN_LAT = RESPONSE_LAT + 7 of its own issuer"""
    import kv_static as K
    import kv_static_ages as KA
    ages = json.loads(Path(ages_path or root / AGES).read_text())
    g, _ = K.template(root)
    left = KA.apply(g, ages)
    ect = [i for i in g['instances'] if i['role'] == 'ectla']
    qk = sorted({i['parameters']['QK_ISSUE_AGE'] for i in ect})
    if len(ect) != 32 or qk != [pr['qk_age']]:
        raise ValueError(f'ECTL A QK_ISSUE_AGE {qk} on {len(ect)} instances, the compile used {pr["qk_age"]}')
    for i in ect:
        ki = next(j for j in g['instances'] if j['name'] == i['name'].replace('ectl_a_', 'ki_'))
        if i['parameters']['ROW_RETURN_LAT'] != ki['parameters']['RESPONSE_LAT'] + 7:
            raise ValueError(f'{i["name"]}: ROW_RETURN_LAT != RESPONSE_LAT + 7')
    return dict(graph=g, ectla=len(ect), QK_ISSUE_AGE=qk[0], unpriced_left=left)


def write(r, out, root=ROOT):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ops = operations(r)
    check_ports(ops, root)
    srcs = ['tools/qwen_kv_die/kv_static_programme.py', 'tools/qwen_kv_die/kv_static_ages.py', 'tools/qwen_split/d2d_link_calendar.py',
            'tools/qwen_static_kv/layer_roots_from_link.py', 'tools/qwen_static_kv/layer_programme.py',
            'tools/qwen_static_kv/program_target_frames.py', 'tools/qwen_static_kv/controller_calendar_image.py',
            'tools/qwen_static_kv/landing_cal_golden.py', 'tools/qwen_static_schedule/kv_calendar.py',
            'tools/qwen_kv_die/static_qk_calendar.py', 'tools/qwen_kv_die/static_kv_calendar.py',
            'tools/qwen_attention_native/attn_calendar.py', 'tools/qwen_kv_die/compile_native_endpoint.py',
            'tools/qwen_split/sys_face_image.py', AGES]
    programme = dict(schema='opentallas.qwen_kv_static.programme.v1', status='COMPILED_NOT_QUALIFIED', profile=r['profile']['kind'],
                     compiler_sources=[dict(path=p, sha256=sha(root / p)) for p in srcs if (root / p).exists()],
                     operations=ops, emitted_instruction_count=len(ops))
    (out / 'programme.json').write_text(json.dumps(programme, indent=1) + '\n')
    (out / 'boot_bundle.json').write_text(json.dumps(r['bundle'], indent=1) + '\n')
    priced = None
    if r['profile']['kind'] == 'die':                   # the priced static-join template (coordinator 10-17 decision 1)
        priced = priced_template(r['profile'], root)
        (out / 'static_join.priced.json').write_text(json.dumps(priced.pop('graph'), indent=1) + '\n')
    (out / f'target{LINK_CFG_TARGET}.hex').write_text(''.join(f'{w:016x}\n' for w in r['link_cfg']['program']))
    for t, k in zip(ES_CFG_TARGETS, ('pc', 'beat')):
        (out / f'target{t}.hex').write_text(''.join(f'{w:016x}\n' for w in r['es_cfg'][k]))
    for im in r['images']:
        (out / f'target{im["target"]}.hex').write_text(''.join(f'{w:016x}\n' for w in im['program'] + im['descriptors']))
    vec = ''.join(f'{w:08x}' for w in reversed(r['layer']['words'][:324]))
    (out / 'layer_programme_image.svh').write_text(
        f'// GENERATED by tools/qwen_kv_die/kv_static_programme.py (profile {r["profile"]["kind"]}): do not edit\n'
        f"localparam [36*9*32-1:0] LP_ROOTS = {36*9*32}'h{vec};\n"
        f"localparam [63:0] LP_DIGEST = 64'h{r['layer']['digest']:016x};\n"
        f"localparam [15:0] LP_EPOCH = 16'd{r['layer']['epoch']};\n")
    report = dict(schema='opentallas.qwen_kv_static.programme_report.v1', status='COMPILED_NOT_QUALIFIED', mu_frame=r.get('mu_frame'),
                  profile=r['profile'], link=r['link'], leads=r['leads'], group_start=r['group_start'], hbm_reads=r['hbm_reads'], cal_deltas=r['cal_deltas'], emb_fill=r['emb_fill'],
                  layer_relative_roots=r['layer']['rows'][1]['roots'], stage1_roots=r['layer']['rows'][0]['roots'],
                  writer=dict(slots=r['writer']['slots'], stop=r['writer']['stop']), ownership=r['ownership'],
                  groups={k: {kk: vv for kk, vv in v.items() if kk not in ('landing_words', 'front_words')} for k, v in r['groups'].items()},
                  controller={str(pc): {k: v for k, v in c.items() if k != 'words'} for pc, c in r['controller'].items()},
                  attention=r['attention'], phase=r['phase'], priced_template=priced,
                  boot=dict(target_order=r['bundle']['target_order'], host_waits=r['bundle']['host_waits'], frames=len(r['bundle']['frames528']),
                            words={str(im['target']): len(im['program']) + len(im['descriptors']) for im in r['images']},
                            digests={str(i['target']): i['digest'] for i in r['bundle']['images']}),
                  operations=len(ops), boot_bundle_sha256=sha(out / 'boot_bundle.json'), programme_sha256=sha(out / 'programme.json'),
                  open=['static floorplan (OT_KV_STATIC plan) to replace PLAN_ANALOG / COLOCATED ages, then recompile',
                        'native benches of the boot-loaded images on the joined subsystem; TT/FF closure of every element',
                        'controller command words are the native bench template; JEDEC timing of the moved runs to re-check',
                        'embedding row / host transfer operations (KVJ-C) and the N1 generator RTL (KVJ-B) join'])
    (out / 'report.json').write_text(json.dumps(report, indent=1) + '\n')
    if os.environ.get('OT_KV_FINAL_IMAGE', '0') == '1':       # here, not in main: kv_boot_v36.py calls compile_all and write itself
        final_stop(json.loads((out / 'report.json').read_text()))
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--out', type=Path)
    ap.add_argument('--final-check', type=Path, metavar='REPORT', help='only check report.json of a compile: may it be the final image for OT_KV_TOKEN_PERIOD?')
    ap.add_argument('--ages', type=Path, default=ROOT / AGES)
    ap.add_argument('--profile', choices=('die', 'component'), default='die')
    ap.add_argument('--epoch', type=lambda s: int(s, 0), default=0x0b0b)
    ap.add_argument('--program', type=Path, help='installed HOST programme image (PW1024 + DW8 64-b hex words)')
    ap.add_argument('--mu-from', type=Path, help='MU-KV-BOOT: write the 4-user target 1 / 3 images, receipt and bench '
                                                 'lists to --out from a compiled die directory (its target1.hex / target3.hex)')
    a = ap.parse_args()
    if a.final_check:
        return final_stop(json.loads(a.final_check.read_text()))
    if not a.out:
        ap.error('--out is required')
    if a.mu_from:
        rd = lambda n: [int(x, 16) for x in (a.mu_from / n).read_text().split()]
        rec = write_mu(rd('target1.hex'), rd('target3.hex'), a.out)
        print(json.dumps(dict(frame=rec['frame'], checks=rec['checks'], ownership=rec['ownership_target3'], bench=rec['bench'])))
        return
    ages = json.loads(a.ages.read_text()) if a.profile == 'die' else None
    words = [int(x, 16) for x in a.program.read_text().split()] if a.program else None
    r = compile_all(profile(a.profile, ages), a.epoch, words)
    rep = write(r, a.out)
    print(json.dumps(dict(status=rep['status'], profile=a.profile, leads=rep['leads'], stage1=rep['stage1_roots'],
                          attention={k: rep['attention'][k] for k in ('compiled_rx_cmd', 'compiled_tx_first', 'compiled_end')},
                          boot=rep['boot']['words'], frames=rep['boot']['frames'], operations=rep['operations'],
                          phase_outside=None if rep['phase'] is None else len(rep['phase']['outside_window']),
                          ownership=r['ownership']['words'][:3], cal_deltas=r['cal_deltas'],
                          emb_fill={k: r['emb_fill'][k] for k in ('status', 'margin', 'last_word', 'row_tx_slot', 'embed_window_needed')})))


if __name__ == '__main__':
    main()
