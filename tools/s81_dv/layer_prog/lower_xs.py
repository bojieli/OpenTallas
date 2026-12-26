#!/usr/bin/env python3
"""LB2-S81/CC-xs (10-18): frame matvec lowering -- per-frame DV ROM images + the frame return plan (+ the slice xs
phase / stream ROM images) for the frame-held matrices of one layer, from the layer fixtures (real checkpoint rows).

SCOPE (this module claims OPS only):  attn.a_proj (wq_a ++ wkv, K 5120, FP8 E4M3 + UE8M0 32x32 blocks).

PLACEMENT (SPEC section 2 "Ownership": the compiler places each matrix's output rows in the frames of the owning slice,
every frame holds rows / 128):  the rank's a_proj rows are the concatenation wq_a[tp rows] ++ wkv[tp rows] (448 rows at
TP4); slice g (= the slice's sid strap, else its die order) holds rows [28 g, 28 g + 28).  The frame return legaliser
(tools/s81_dv/frame_return_plan.py plan_phase) places 2 x pairs / nseg rows per frame; K 5120 has golden-aligned
segment counts 1, 2, 3, 5, 10, 20 only (tools/v41_rom_ksplit_bankmap.segments: chunk groups are powers of two), so
3.5 rows / frame is not placeable; the lowering uses NSEG 5 on 10 of a frame's 12 q elements (2 super rows = 4 rows,
2 rows x 1024 K per element: the same per-element work as 3 or 4 rows) on the slice's first 7 frames (7 x 4 = 28) and
leaves the 8th frame without an a_proj phase (it still forwards the x chain).  The phase stream (x broadcast order) does
not depend on the placement (plan_phase), so all frames of a slice share one stream = the slice xs stream.

ABI (derived from the built RTL of record, not docs):
  * element ROM / cfg ROM images: the image writer tools/v41_die_images_w17w10.add_phase / write_field (FP8 block words
    {exp byte, 32 codes}: tools/rtl_v41_rom_array.Mat.block_word), cfg7 il7 banking LAYOUT 1 (word w of phase p in bank
    w % 7 at row 4 p + w // 7; tools/s81_static_control/field_cfg7_image.encode_bank) read by ot_s81_cfg7_seq(_bfp)
    LAYOUT 1 inside the frame masters (rtl/dsrom_sys/s81_dv/frame/col_h9.sv, col_h10.sv, built by frame_wrap.py).
    Frame image names are per die instance: <die frame inst>_e<k>{,b}_<parity>.viamap.hex, <inst>_c<k>_<bank>.viamap.hex
    (the die must bind .INSTANCE(<die inst>) on every frame: gap G4 of the die, owned by the die lane).
  * return calendar: frame_return_plan.plan_phase (ot_s81_retn_static WIN 2 / RST 1 fixed-slot rule per node,
    tools/s81/static_return_calendar.node), dsfd_cfifo_crs4 landing E = the instance's lk strap (lane k = lk[3k +: 3];
    all four lanes of a die frame carry one K): frame_return_plan.x_shift.
  * slice xs ROMs: ot_s81sl_xs reads the production phase / stream images (rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs.sv:164
    u_phase0 addr {0, ph, 0} = phase word 2 ph; :167-172 ot_s81_pq_stream_rom4_sel + pq_stream0..3 = stream word w in
    ROM w >> 12 row w & 4095), the same spine_phase / spine_stream words the image writer emits (tools/s81_slice/
    xs_program.py loads them that way), via-map encoded (tools/s81_static_control/pq_calendar.viamap).

    lower_xs.py gen   --frame u_f_0L00 --out DIR [--fixtures D] [--mutant swap|shift]   bench vectors of one die frame
    lower_xs.py check --dir DIR --log RUN.LOG                                             frame bench check + fixture
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import re
import struct
import sys
from pathlib import Path

os.environ.setdefault('HDC_V41_ARITH', 'chunk8')
ROOT = Path(__file__).resolve().parents[3]
for p in ('tools', 'tools/s81_dv', 'tools/s81', 'tools/s81_static_control'):
    sys.path.insert(0, str(ROOT / p))

import numpy as np  # noqa: E402
from rtl_v41_rom_array import Mat  # noqa: E402

OPS = [r'^attn\.a_proj$', r'^attn\.(wq_b|wo_a|wo_b|idx\.q|cmp\.wk)$', r'^ffn\.(router|shared_gu|experts_gu|down)$',
       r'^eng\.wkv$']   # the others: xs_place.py (TOK-S81-GAPS/XS)
FIX = Path.home() / 'scratch/layerbench-s81/fixtures/L0'
BENCH = 'results/rtl/s81_layer_tput_1018/compiler/bench_xs'
NSEG = 5
NPAIRS = 10                     # q elements per frame used by a_proj (2 super rows x NSEG)
ROWS_PER_FRAME = 2 * NPAIRS // NSEG
ROWS_PER_SLICE = 28
CYCLES = 3000
SEED = 1
ITERS = 4000
# element work term of the emission rule (frame_return_plan.emission e0_bench was fitted on 1-unit (512-element) segments,
# 2 rows per element): a 2-unit (1024-element) segment with 2 rows per element emits ELEM_EXTRA edges later.  MEASURED on
# the bench of record (bench_xs base, ot-epyc4 10-18: all 10 ret words exactly +33 vs e0_bench, every relative edge exact);
# per (units per segment, rows per element) class -- other classes need their own measurement (lowering refuses them).
ELEM_EXTRA = {(2, 2): 33}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


# ------------------------------------------------------------------------------------------------ fixture matrices
class FixMat(Mat):
    """rows of a fixture FP8 matrix as the image writer's Mat (codes, raw UE8M0 exp per (row, 32-col block), Q8 w)"""

    def __init__(self, name, codes, sc, rows):
        import hdc_golden_v41 as G
        self.name, self.fmt, self.K, self.r0, self.k0, self.phase = name, 'fp8', codes.shape[1], 0, 0, 'a_proj'
        self.rows = len(rows)
        self.codes = codes[rows]
        self.exp = np.repeat(sc, 32, axis=0)[rows]                        # 32 x 32 blocks -> per row
        self.w = G.Q8(G.E4M3[self.codes].astype(np.float64), self.exp.astype(np.int64) - 127)
        self.src = [(name, int(r)) for r in rows]


def load_fixture(fx):
    fx = Path(fx)
    files = json.loads((fx / 'files.json').read_text())
    meta = json.loads((fx / 'meta.json').read_text())

    def arr(rel):
        f = files[rel]
        return np.fromfile(fx / rel, dtype=np.dtype(f['dtype'])).reshape(f['shape'])
    w = {n: (arr(f'weights/{n}.bin'), arr(f'weights/{n}.scale.bin')) for n in ('wq_a', 'wkv')}
    return dict(meta=meta, x=arr('ops/attn.norm.scale.bin'), a_proj=arr('ops/attn.a_proj.bin'), w=w, files=files)


def a_proj_rows(fx):
    """rank-local a_proj row r -> (tensor, tensor-local row, global a_proj output index)"""
    m = fx['meta']
    (q0, q1), (k0, k1) = m['tp_split']['a_proj.wq_a_rows'][m['rank']], m['tp_split']['a_proj.wkv_rows'][m['rank']]
    nq = fx['w']['wq_a'][0].shape[0]
    assert nq == q1 - q0 and fx['w']['wkv'][0].shape[0] == k1 - k0
    return [('wq_a', r, q0 + r) for r in range(q1 - q0)] + [('wkv', r, 1280 + k0 + r) for r in range(k1 - k0)]


def frame_mats(fx, rows):
    """FixMats (one per tensor touched, row order kept) for the a_proj rows `rows` (rank-local indices)"""
    allr = a_proj_rows(fx)
    sel = [allr[r] for r in rows]
    mats = []
    for name in ('wq_a', 'wkv'):
        rr = [t for n, t, _ in sel if n == name]
        if rr:
            c, s = fx['w'][name]
            mats.append(FixMat(name, c, s, np.array(rr)))
    return mats, [g for _, _, g in sel]


# ------------------------------------------------------------------------------------------------ placement
def slice_index(die, sl):
    s = die.slices()
    if s.get(sl, {}).get('sid') is not None:
        return s[sl]['sid']
    return sorted(s).index(sl)


def aproj_topology_enabled():
    return os.environ.get('OT_XS_APROJ_TOPO', '0') == '1'


def aproj_rank_tags_enabled():
    enabled = os.environ.get('OT_XS_APROJ_RANK_TAGS', '0') == '1'
    assert not enabled or aproj_topology_enabled(), 'rank-tag a_proj requires the actual topology owner map'
    return enabled


def rank_cfg_words(words, rank_rows):
    """Production cfg image row IDs; SENT, segments, ROM addresses and arithmetic stay unchanged."""
    out = list(words)
    assert len(rank_rows) == len(set(rank_rows)) and all(0 <= r < (1 << 14) for r in rank_rows)
    for w in list(range(8)) + list(range(17, 25)):
        v = out[w]
        if not v or (v & 0x8000):
            continue
        row = v & 0xFFFF
        assert row < len(rank_rows), ('a_proj cfg row outside owner map', row, rank_rows)
        out[w] = (v & ~0xFFFF) | rank_rows[row]
    return out


def rank_plan(plan, rank_rows):
    from static_return_calendar import _f, _mk, norm
    out = dict(plan)
    ret = []
    for edge, tag, data, err in plan['ret']:
        row19, lo, k, n = _f(norm(tag))
        pos, flags, row = row19 >> 16, (row19 >> 14) & 3, row19 & 0x3FFF
        ret.append([edge, _mk((pos << 16) | (flags << 14) | rank_rows[row], lo, k, n), data, err])
    out['ret'] = ret
    out['rows_vals'] = {str(rank_rows[int(r)]): v for r, v in plan['rows_vals'].items()}
    return out


def dense_split2():
    """DENSE2 (10-20, opt-in; unset = the one-stage layout, byte-identical): a dense layer's a_proj rows split over the
    TWO consecutive stage die-groups of a split stage map.  OT_XS_DENSE_SPLIT2 = A (the upstream stage: it owns
    rank-local a_proj rows [0, R)) | B (the downstream stage: rows [R, 448) + every other dense op of the layer) |
    X (an expert-only stage of a split map: no a_proj phase at all).  R = OT_XS_DENSE_SPLIT2_ROWS (default half).
    Output-row split: every a_proj output is ONE complete dot product on one die (same rows, same K order, same
    arithmetic as the one-stage layout), so no partial sum crosses the die link; B lands A's outputs in rank-row
    order (A rows ++ B rows = the one-stage order) before q_norm / kv_norm."""
    v = os.environ.get('OT_XS_DENSE_SPLIT2', '')
    assert v in ('', 'A', 'B', 'X'), ('OT_XS_DENSE_SPLIT2', v)
    assert not v or aproj_topology_enabled(), 'DENSE2 split requires the actual topology owner map (OT_XS_APROJ_TOPO=1)'
    assert not (v and aproj_rank_tags_enabled()) or os.environ.get('OT_XS_APROJ_ALIGN4', '0') == '1', \
        'DENSE2 rank-tag CAP requires the aligned native-row ownership contract'
    return v or None


def dense_split2_rows(total):
    """(lo, hi) rank-local a_proj rows this stage owns, or None (one-stage layout)"""
    v = dense_split2()
    if v is None:
        return None
    r = int(os.environ.get('OT_XS_DENSE_SPLIT2_ROWS', total // 2))
    assert 0 < r < total, ('DENSE2 split rows', r, total)
    return {'A': (0, r), 'B': (r, total), 'X': (0, 0)}[v]


def placement(die, sl, fx=None, *, selected_frame=None):
    """Assign rows over the full topology, then price the requested frame tables."""
    frames = die.frames_of(sl)
    if selected_frame is not None and selected_frame not in frames:
        raise ValueError(f'{selected_frame} is not a frame of {sl}')
    selected = frames if selected_frame is None else [selected_frame]
    g = slice_index(die, sl)
    if dense_split2() == 'X':
        return g, [dict(frame=f, master=die.inst[f]['master'], lk=frame_lk(die, f), rows=[]) for f in selected]
    if aproj_topology_enabled():
        # One real phase on EVERY real frame: preserve tensor row order, keep
        # wq_a/wkv in separate frames, and never exceed the measured four rows.
        # CAP/gather ownership must consume this exact map before adoption.
        assert fx is not None, 'OT_XS_APROJ_TOPO requires actual fixture shapes'
        slices = sorted(die.slices(), key=lambda s: slice_index(die, s))
        all_frames = [f for s in slices for f in die.frames_of(s)]
        tensors = [('wq_a', fx['w']['wq_a'][0].shape[0]), ('wkv', fx['w']['wkv'][0].shape[0])]
        own = dense_split2_rows(sum(n for _, n in tensors))
        if own is None:
            starts = [0, tensors[0][1]]
        else:
            # DENSE2: this stage owns the contiguous rank-local rows [lo, hi) of wq_a ++ wkv; each tensor keeps its
            # owned contiguous sub-range (tensor row order kept), tensors with no owned rows get no frames.
            lo, hi = own
            t0, rng = 0, []
            for name, n in tensors:
                a, b = max(lo, t0), min(hi, t0 + n)
                if b > a:
                    rng.append((name, a, b - a))
                t0 += n
            starts = [a for _, a, _ in rng]
            tensors = [(name, n) for name, _, n in rng]
        total = sum(n for _, n in tensors)
        align4 = os.environ.get('OT_XS_APROJ_ALIGN4', '0') == '1'
        source_frames = all_frames
        if align4:
            # RD transports whole 256-bit pairs: choose even active frame counts
            # per slice, so every owner boundary is eight captured values aligned.
            source_frames = [frame for sl_ in slices for frame in die.frames_of(sl_)[:2 * (len(die.frames_of(sl_)) // 2)]]
            # Whole native SRAM rows: four captured FP32/BF16-expanded values.
            # Real frames beyond this subset are idle, never phantom owners.
            assert own is not None, 'aligned a_proj map requires a selected DENSE2 stage'
            assert all(n % 8 == 0 and start % 8 == 0 for (_, n), start in zip(tensors, starts))
            counts = [n // 4 for _, n in tensors]
            assert sum(counts) <= len(source_frames), ('aligned a_proj actual capacity', counts, len(source_frames))
        else:
            numer = [n * len(all_frames) for _, n in tensors]
            counts = [n // total for n in numer]
            for i in sorted(range(len(counts)), key=lambda i: (-(numer[i] % total), i))[:len(all_frames) - sum(counts)]:
                counts[i] += 1
        assigned, row0, fi = {}, 0, 0
        for (name, nrows), nf, start in zip(tensors, counts, starts):
            assert 0 < nf <= nrows and nrows <= nf * ROWS_PER_FRAME, ('a_proj one-phase capacity', name, nrows, nf)
            assert start == (row0 if own is None else start)
            row0 = start
            q, rem = divmod(nrows, nf)
            off = row0
            for j in range(nf):
                n = q + (j < rem)
                assigned[source_frames[fi]] = list(range(off, off + n))
                off += n
                fi += 1
            assert off == row0 + nrows
            row0 += nrows
        assert fi == sum(counts) and row0 == (total if own is None else own[1])
        for frame in all_frames:
            assigned.setdefault(frame, [])
        return g, [dict(frame=f, master=die.inst[f]['master'], lk=frame_lk(die, f), rows=assigned[f]) for f in selected]
    out = []
    for j, f in enumerate(frames):
        if f not in selected:
            continue
        r0 = ROWS_PER_SLICE * g + ROWS_PER_FRAME * j
        rows = list(range(r0, r0 + ROWS_PER_FRAME)) if ROWS_PER_FRAME * (j + 1) <= ROWS_PER_SLICE else []
        out.append(dict(frame=f, master=die.inst[f]['master'], lk=frame_lk(die, f), rows=rows))
    return g, out


def aproj_capture_contract(die, sl, fx, flags):
    """Prospective one-phase native CAP descriptor, tied to the exact producer map.

    Flags are the actual element GO epoch, never inferred from source row IDs.
    This describes capture addresses only; FIN schedule, downstream gather and
    current physical CAP parent remain unadmitted.
    """
    assert aproj_topology_enabled() and aproj_rank_tags_enabled()
    assert type(flags) is int and 0 <= flags < 4
    sid, frames = placement(die, sl, fx)
    rows = [r for p in frames for r in p['rows']]
    assert rows and rows == list(range(rows[0], rows[0] + len(rows)))
    assert len(rows) < 2048
    cfg = dict(obase=0, ops=0, np=0, fmt=2, rbase=(flags << 14) + rows[0], rcnt=len(rows),
               rsplit=0, lo32=0, hi32=0)
    word = (2 << 27) | (cfg['rbase'] << 29) | (cfg['rcnt'] << 45)
    out = a_proj_rows(fx)
    return dict(scope='PROSPECTIVE_CAPTURE_ADDRESS_CONTRACT_ONLY', admitted=False,
                slice=sl, slice_index=sid, die_sha=die.die_sha, cfg=cfg, cfg_d=f'{word:040x}', flags=flags,
                frames=frames, rows=[dict(rank_row=r, tensor=out[r][0], tensor_row=out[r][1],
                                         golden_output_index=out[r][2]) for r in rows],
                producer_added_phases=0, producer_added_edges=0, source_to_cap_ages=None,
                requires=['actual frame-to-CAP arrival calendar and FIN lifetime',
                          'registered cfg path for current source CAP candidate',
                          'actual capture-to-consumer gather addresses and ages'])


def base_master(m):
    # TOK-FUNC-S81: 72-frame die binds the landed-parent wrappers col_h*_l4_lp; TOK-DS-11 (10-27): the current die binds
    # the as-built band compositions col_h*_l4_lp_asb_{x,nx}, whose base master (pair numbering, emission off(pair) flat
    # base) is the same col_h*; their timing comes ONLY from their own extracted schedule (source_frame_schedule)
    return re.sub(r'(_MX)?_l4(_lp)?(_asb_n?x)?$', '', m)


def is_asbuilt(m):
    return re.search(r'_l4_lp_asb_n?x$', m) is not None


def land_e(lk):
    ks = {(lk >> (3 * k)) & 7 for k in range(4)}
    assert len(ks) == 1, f'one landing E per frame expected, lk {lk:03x}'
    return ks.pop()


def frame_lk(die, frame):
    """Use the actual cfifo constant of an as-built wrapper which has no parent lk pin."""
    master = die.inst[frame]['master']
    value = die.strap(frame, 'lk')
    if is_asbuilt(master):
        path = source_frame_schedule(master, frame)
        measured = json.loads(path.read_text()).get('landing_lk')
        if type(measured) is not int or not 0 <= measured < 4096:
            raise ValueError('as-built frame schedule lacks its measured cfifo lk: ' + master)
        if value is not None and value != measured:
            raise ValueError('as-built frame parent lk differs from measured cfifo lk: ' + frame)
        check_plan_lk(frame, measured)
        return measured
    return value


def frame_lk_plan():
    """TOK-DS-12 (COORD ruling TOK-DS-11 (b), 10-27): the per-frame landing K comes from the measured landing window
    (S81-UNBLOCK-3 frame_lk.json, one row per die frame instance).  OT_S81_FRAME_LK_PLAN overrides the path."""
    path = Path(os.environ.get('OT_S81_FRAME_LK_PLAN', str(ROOT / 'results/s81_unblock3_1027/fi_seam/frame_lk.json')))
    if not path.is_file():
        raise ValueError('per-frame landing plan (frame_lk.json) missing: ' + str(path))
    plan = json.loads(path.read_text())
    if plan.get('schema') != 'opentallas.s81.frame_lk.v1' or not isinstance(plan.get('rows'), dict):
        raise ValueError('per-frame landing plan has an unknown schema: ' + str(path))
    return plan


def check_plan_lk(frame, measured):
    """Every lane of the as-built cfifo constant must land at the plan's per-frame K (no blanket value)."""
    row = frame_lk_plan()['rows'].get(frame)
    if row is None:
        raise ValueError('as-built frame has no per-frame landing plan row: ' + frame)
    lanes = sorted({(measured >> (3 * k)) & 7 for k in range(4)})
    if lanes != [row['K']] or row['K'] not in row.get('legal_E', [row['K']]):
        raise ValueError(f'as-built frame cfifo lk {measured:03x} lands at E {lanes}, plan K {row["K"]}: ' + frame)


GB_QUAL = 'gb_provider_qualification.json'
GB_QUAL_USED = {}   # master -> sha256 of the qualification record a compile used


def gb_provider_record(record_dir, source_root, schedule, master):
    """S81-PLAN-1 D (COORD ruling 11-10): the sha-bound GB GO/TAG provider qualification record
    (tools/s81_dv/tokfunc/check_native_go_split.py) beside the frame schedules.  Usable only when its verdict is PASS, every
    provider source it was benched on is byte-identical under the frame source root, and its element sha is the schedule's
    own gb_split source hash.  Returns (record, sha256) or (None, None) when there is no record."""
    if record_dir is None:
        return None, None
    path = Path(record_dir) / GB_QUAL
    if not path.is_file():
        return None, None
    raw = path.read_bytes()
    rec = json.loads(raw)
    if rec.get('schema') != 'opentallas.s81.gb_provider_qualification.v1' or rec.get('verdict') != 'PASS':
        raise ValueError('GB provider qualification record is not a PASS record: ' + str(path))
    for name, expected in rec['provider_source_sha256'].items():
        f = Path(source_root) / name
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != expected:
            raise ValueError('GB provider qualification was benched on other bytes than the selected source: ' + name)
    el = rec['element']
    if schedule['source_sha256'].get(el['source']) != el['sha256']:
        raise ValueError(f'GB provider qualification element {el["source"]} is not the schedule\'s own ({master})')
    # DIE-S81-88 11-12: an X age is added_edges over the schedule's LP calendar, so a record's ages mean the bench's
    # delays only on the calendar basis it was made for: age_basis.station_depth (check_native_go_split.py
    # --lp-schedule), or, without age_basis, the pre-FIX-1 calendar (no station_depth; x_age = dd + 2).
    want = (rec.get('age_basis') or {}).get('station_depth')
    lp = (schedule.get('asbuilt') or {}).get('lp_schedule')
    if lp is not None or want is not None:
        if lp is None or lp not in schedule['source_sha256']:
            raise ValueError(f'GB provider qualification X ages need the schedule\'s bound LP calendar ({master})')
        got = json.loads((Path(source_root) / lp).read_text()).get('station_depth')
        if got != want:
            raise ValueError(f'GB provider qualification X ages are on another LP calendar basis than {lp} '
                             f'(record station_depth {want}, calendar {got}) ({master})')
    return rec, hashlib.sha256(raw).hexdigest()


def qualify_frame_source(schedule, master, source_root, selected_manifest=None, record_dir=None):
    """A bound receipt qualifies its exact selected sources and GO interface, not just a filename."""
    hashes = schedule.get('source_sha256')
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError('as-built frame schedule lacks exact source hashes: ' + master)
    if selected_manifest is not None:
        root = Path(source_root).resolve()
        manifest = Path(selected_manifest)
        manifest = manifest.resolve() if manifest.is_absolute() else (root / manifest).resolve()
        if not manifest.is_relative_to(root) or manifest.relative_to(root).as_posix() not in hashes:
            raise ValueError('as-built frame schedule does not bind the selected manifest: ' + str(selected_manifest))
    for name, expected in hashes.items():
        path = Path(source_root) / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('as-built frame schedule differs from selected source: ' + name)
    stations = schedule.get('station_inputs', {})
    gb = [s for s in stations.values() if s.get('go_boundary_edges', 0) == 1]
    if gb:
        if len(gb) != len(stations):
            raise ValueError('mixed legacy/GB QX stations cannot use a global GO advance: ' + master)
        rec, rsha = gb_provider_record(record_dir, source_root, schedule, master)
        ages = set(rec['qualified_x_ages']) if rec is not None else set()
        for name, s in stations.items():
            added = s.get('added_edges') or []
            by_record = (rec is not None and len(added) == 1 and added[0] in ages and s.get('all_x_inputs_equal_added_edges')
                         and rec.get('required_go_issue_advance_edges') == 1)
            if s.get('required_go_issue_advance_edges') != 1 or not (
                    s.get('native_provider_qualified') is True or by_record or gb_provider_under_test()):
                raise ValueError('GB frame requires its qualified one-edge-early GO/TAG provider: ' + master
                                 + (f' (station {name} X age {added} not in the qualification record {sorted(ages)})'
                                    if rec is not None else ''))
        return rsha


def frame_manifest():
    """(source root, manifest) a frame schedule must hash-bind.  S81-PLAN-1 11-10: the FRAME sources (romq / gb_split
    ROM elements, plan kits) come from the bind's own as-built manifest, which is not the slice-source selection
    (OT_S81_SELECTED_ASBUILT_MANIFEST resolves slice internals that are not manifest files).  OT_S81_FRAME_ASBUILT_MANIFEST
    / OT_S81_FRAME_SOURCE_ROOT name it separately (dv_layer_compile --bound-data sets them to the bind's manifest);
    unset, the frame check binds the slice selection exactly as before."""
    root = os.environ.get('OT_S81_FRAME_SOURCE_ROOT') or os.environ.get('OT_S81_SELECTED_SOURCE_ROOT', str(ROOT))
    man = os.environ.get('OT_S81_FRAME_ASBUILT_MANIFEST') or os.environ.get(
        'OT_S81_SELECTED_ASBUILT_MANIFEST', 'physical/die_plan/s81/bind/asbuilt_b178_coll.json')
    return Path(root), man


def gb_provider_under_test():
    """TOK-ALL-15 bench-only admission: the native GB composition bench exercises the unqualified provider itself.

    Requires the native calendar Q issue advance (OT_XS_Q_CPR=1, xs_calendar.q_command_lead). It never marks the
    provider qualified; unset (the default) keeps the GB guard exactly as before."""
    if os.environ.get('OT_XS_GB_PROVIDER_UNDER_TEST', '0') != '1':
        return False
    if os.environ.get('OT_XS_Q_CPR', '0') != '1':
        raise ValueError('GB provider under test requires the native Q issue advance OT_XS_Q_CPR=1')
    return True


def frame_cohort(frame):
    """Explicit source-owner frame-instance map; absent = the unchanged baseline calendar."""
    path = os.environ.get('OT_XS_FRAME_COHORT_MAP')
    if not path or frame is None:
        return None
    record = json.loads(Path(path).read_text())
    if record.get('schema') != 'opentallas.s81.frame_cohort_map.v1':
        raise ValueError('invalid frame cohort map')
    return record['frames'].get(frame)


_FRAME_PLAN_DIGEST = {}


BOUND_PLAN_ENV = 'OT_S81_FRAME_BOUND_PLAN'     # set by dv_layer_compile --bound-data: the plan of the bound die


def frame_plan_digest(path):
    """Hash a selected plan once per immutable file version within a compiler process."""
    path = Path(path).resolve()
    st = path.stat()
    key = (str(path), st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns)
    if key not in _FRAME_PLAN_DIGEST:
        _FRAME_PLAN_DIGEST[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    return _FRAME_PLAN_DIGEST[key]


def check_bound_schedule(schedule, master, frame_instance, plan):
    """the schedule of one frame of a bound die: made for this frame and this plan, with every relay stage of the plan in it.
    A stage that is missing moves a word by a clock, two words meet in a return node and one is lost without a fault"""
    how = ' (frame_schedule_asb.py --bound-plan PLAN --frame-instance FRAME --schedule-relay-depth)'
    bound = schedule.get('bound_plan') or {}
    if bound.get('frame_instance') != frame_instance:
        raise ValueError(f'bound die: frame {frame_instance} needs its own schedule, {master} was made for '
                         f'{bound.get("frame_instance")}' + how)
    if bound.get('plan_sha256') != frame_plan_digest(plan):
        raise ValueError(f'bound die: schedule of frame {frame_instance} was made from another plan than {plan}')
    rows = bound.get('relay_depth_rows')
    if type(rows) is not int or rows < 0:
        raise ValueError(f'bound die: schedule of frame {frame_instance} does not name its relay stages' + how)
    if rows and not bound.get('relay_depth_scheduled'):
        raise ValueError(f'bound die: {rows} relay rows of frame {frame_instance} are not in its schedule' + how)
    if schedule.get('relay_depth_internal_skipped'):
        raise ValueError(f'bound die: relay rows of frame {frame_instance} inside an element are not in its schedule: '
                         + ', '.join(schedule['relay_depth_internal_skipped'][:4]))


def source_frame_schedule(master, frame_instance=None):
    """LP models are immutable source-qualified inputs, never inferred flat timing."""
    bound_plan = os.environ.get(BOUND_PLAN_ENV)
    if bound_plan and not master.endswith('_gb') and not (is_asbuilt(master) and frame_instance):
        raise ValueError(f'bound die: frame master {master} without an extracted schedule of its frame ({frame_instance})')
    if master.endswith('_gb'):
        raise ValueError('GB frame requires its own extracted schedule and qualified GO/TAG provider; '
                         'legacy frame calendars cannot qualify it: ' + master)
    if is_asbuilt(master):
        # TOK-DS-11 (10-27): an as-built band frame (r0/r1/r2 plan kits + 2-flop fint seams) is NOT the LP rf3r frame:
        # its schedule is extracted from its own elaborated RTL (tools/s81_dv/frame_schedule_asb.py, validated link by
        # link against the LP schedule on the LP seam twin) and is usable only with a PASS plan-latency consistency
        # check bound to that exact schedule file (every frame link = the die plan's declared latency).
        directory = Path(os.environ.get('OT_XS_ASB_SCHEDULE_DIR',
                         str(ROOT / 'results/arch/s81_dv_1016/frame_lp/asb_schedule')))
        record_dir = directory
        if frame_instance is not None:
            if not re.fullmatch(r'[A-Za-z_]\w*', frame_instance):
                raise ValueError('invalid frame schedule instance: ' + frame_instance)
            scoped = directory / 'frames' / frame_instance
            if scoped.is_dir():
                directory = scoped
        cohort = frame_cohort(frame_instance)
        selected = master + ('__' + cohort if cohort else '')
        path, chk = directory / (selected + '_schedule.json'), directory / (selected + '_check.json')
        if not chk.is_file():
            raise ValueError('as-built band frame needs its extracted frame schedule + plan check '
                             '(tools/s81_dv/frame_schedule_asb.py): ' + str(chk))
        c = json.loads(chk.read_text())
        if c.get('verdict') != 'PASS':
            raise ValueError('as-built frame schedule FAILS its extraction/plan latency check (' + master + '): '
                             + ', '.join(c.get('fails', [])[:8]))
        if not path.is_file() or c.get('schedule_sha256') != hashlib.sha256(path.read_bytes()).hexdigest():
            raise ValueError('as-built frame plan check is not bound to this schedule: ' + str(path))
        schedule = json.loads(path.read_text())
        if schedule.get('frame_cohort') != cohort:
            raise ValueError('selected frame calendar cohort differs from the instance map: ' + str(frame_instance))
        if cohort and 'internal_visibility_profile' not in schedule:
            raise ValueError('frame cohort calendar lacks its measured internal visibility profile')
        bound = schedule.get('bound_plan') or {}
        selected_frame = bound.get('frame_instance')
        if selected_frame is not None and selected_frame != frame_instance:
            raise ValueError('frame schedule selects another actual instance: ' + str(selected_frame))
        if directory != record_dir and selected_frame != frame_instance:
            raise ValueError('per-frame calendar has no matching actual instance identity')
        selected_plan = os.environ.get('OT_S81_FRAME_PLAN')
        if selected_plan:
            plan_sha = frame_plan_digest(selected_plan)
            if bound.get('plan_sha256') != plan_sha:
                raise ValueError('frame schedule selects another bound plan: ' + master)
        if bound_plan:
            check_bound_schedule(schedule, master, frame_instance, bound_plan)
        rsha = qualify_frame_source(schedule, master, *frame_manifest(), record_dir=record_dir)
        if rsha is not None:
            GB_QUAL_USED[master + (':' + frame_instance if frame_instance else '')] = rsha
        return path
    if not master.endswith('_lp'):
        return None
    directory = Path(os.environ.get('OT_XS_FRAME_SCHEDULE_DIR',
                     str(ROOT / 'results/arch/s81_dv_1016/frame_l4_cluster/compiler')))
    path = directory / (base_master(master) + '_schedule.json')
    if not path.is_file():
        raise ValueError('selected LP master requires its exact source frame schedule: ' + str(path))
    return path


# ------------------------------------------------------------------------------------------------ one frame programme
def refuse_faulty_return_plan(master, frame_instance, what, plan, iters=1):
    """an as-built die frame: a phase whose partial sums meet in a return node has no programme (a word would be lost or
    added to another row).  E.g. u_f_0R01 without its return registers: full row pairs on e6 / e7.  iters 0 = placed only,
    nothing was searched and no calendar is claimed."""
    if iters and is_asbuilt(master) and plan['faults']:
        raise ValueError(f"return tree collision at {frame_instance or master}: {what} has {plan['faults']} faults in the best "
                         'placement found; no programme')


def frame_programme(master, lk, mats, x, seed=SEED, iters=ITERS, pairs=None, rank_rows=None, cap_cfg=None, frame_instance=None):
    """legalise + place one a_proj phase on one frame (field phase 0); returns (field, ph, plan, pairs)"""
    import frame_bench as B
    import frame_return_plan as P
    import v41_die_images_w17w10 as I
    import v41_rom_ksplit_bankmap as S
    q, _bf = B.frame_pairs(base_master(master))
    if is_asbuilt(master):
        assert B.frame_pairs(master) == (q, _bf), ('as-built band frame pair numbering differs from its base', master)
    # plan_phase verifies every source hash in this extracted compiler schedule.
    frame_schedule = source_frame_schedule(master, frame_instance)
    assert len(mats) == 1, 'a frame phase mixing wq_a and wkv rows: plan_phase takes one matrix (not needed at 28 / slice)'
    ret_score = None
    if os.environ.get('OT_XS_APROJ_CAP_PLAN', '0') == '1':
        assert aproj_rank_tags_enabled() and rank_rows is not None and cap_cfg is not None
        sys.path.insert(0, str(ROOT / 'tools/s81_slice'))
        import cap_model as CM
        cache = {}
        def ret_score(ret):
            key = tuple(tuple(w) for w in ret)
            if key not in cache:
                # One-frame FIN obligations are invariant under the parent's
                # common input/tree/output time shift. This does NOT admit
                # simultaneous other-frame traffic or current physical ages.
                mapped = rank_plan(dict(ret=ret, rows_vals={}), rank_rows)['ret']
                lanes = [{} for _ in range(8)]
                lanes[0] = {edge: (tag, data, err, [(master, i)]) for i, (edge, tag, data, err) in enumerate(mapped)}
                finish = CM.model(lanes, [(0, cap_cfg)])
                count = len(finish['writes'])
                cache[key] = len(finish['faults']) + abs(len(rank_rows) - count)
            return cache[key]
    best = None
    cands = [pairs] if pairs else [q[:NPAIRS], q[len(q) - NPAIRS:], q[1:1 + NPAIRS]]
    if pairs is None and is_asbuilt(master):    # the relays of a die frame can make all three collide: any other ten of its elements
        cands += [c for c in map(list, itertools.combinations(q, NPAIRS)) if c not in cands]
    for cand in cands:
        plan = P.plan_phase(base_master(master), cand, mats[0], x, NSEG, seed=seed, iters=iters,
                            land_e=land_e(lk), frame_schedule=frame_schedule, ret_score=ret_score, frame_cohort=frame_cohort(frame_instance))
        finish_faults = ret_score(plan['ret']) if ret_score is not None else 0
        key = (plan['faults'] + finish_faults, plan['ret_words'])
        if best is None or key < best[0]:
            best = (key, cand, plan)
        if plan['faults'] == 0 and finish_faults == 0 and pairs is None:
            break
    _, qa, plan = best
    refuse_faulty_return_plan(master, frame_instance, 'attn.a_proj', plan, iters)
    if ret_score is not None:
        plan['single_frame_cap_score'] = ret_score(plan['ret'])
        plan['single_frame_cap_scope'] = 'logical FIN only; simultaneous frames and physical ages unadmitted'
        assert plan['single_frame_cap_score'] == 0, ('no single-frame CAP-safe assignment found', master, plan['single_frame_cap_score'])
    seg_units = {S.unit_range('fp8', a0, el)[1] - S.unit_range('fp8', a0, el)[0] for a0, el in S.segments(mats[0].K, NSEG)}
    cls = (seg_units.pop(), 2)
    assert not seg_units and cls in ELEM_EXTRA, ('no measured element-work term for segment class', cls)
    x_ = ELEM_EXTRA[cls]
    plan['ret'] = [[w_[0] + x_] + list(w_[1:]) for w_ in plan['ret']]
    plan['emission'] = dict(plan['emission'], elem_extra=x_, elem_class=list(cls),
                            edges={k: v + x_ for k, v in plan['emission']['edges'].items()})
    field = I.Field(16, 1, 0, depth=8192, active=len(qa), pp=True, fast=True)
    orig = I._place
    I._place = P.place_fn(plan['assign_slots'], NSEG)
    try:
        ph = I.add_phase(field, mats)
    finally:
        I._place = orig
    assert field.stream[ph['sbase']:ph['sbase'] + ph['nbeat']] == plan['stream'], 'stream differs from the plan'
    return field, ph, plan, qa, q, _bf


def field_images(field, qa, q, bf, inst, out, rank_rows=None):
    """the frame's ROM images under its die instance name: element via-maps + il7 cfg banks (phase 0)"""
    import v41_die_images_w17w10 as I
    from field_cfg7_image import encode_bank
    out = Path(out)
    tmp = out / '_field'
    I.write_field(field, tmp, 10, flat_viamaps=True)
    slot_of = {k: s for s, k in enumerate(qa)}
    names = []
    for k, s in slot_of.items():
        for mb in ('', 'b'):
            for par in (0, 1):
                (out / f'{inst}_e{k}{mb}_{par}.viamap.hex').write_text((tmp / f'e{s}{mb}_{par}.viamap.hex').read_text())
                names.append(f'{inst}_e{k}{mb}_{par}.viamap.hex')
    for k in q + bf:
        words = field.cfg[0][slot_of[k]] if k in slot_of else [0] * 25
        if aproj_rank_tags_enabled():
            assert rank_rows is not None, 'production a_proj images require their exact rank owner map'
            words = rank_cfg_words(words, rank_rows)
        banked = [[0] * 4096 for _ in range(7)]
        for w_, v in enumerate(words):
            banked[w_ % 7][w_ // 7] = v
        for j in range(7):
            (out / f'{inst}_c{k}_{j}.viamap.hex').write_text(''.join(f'{w:0144x}\n' for w in encode_bank(banked[j])))
            names.append(f'{inst}_c{k}_{j}.viamap.hex')
    for f in ('spine_phase.hex', 'spine_stream.hex'):
        (out / f).write_text((tmp / f).read_text())
    return names, tmp


def frame_image_material(field, qa, q, bf, inst, rank_rows=None):
    """Production files from the same native writer as cmd_gen; no synthetic values or new placement."""
    import tempfile
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', inst):
        raise ValueError('native frame image identity must be an exact die instance name')
    with tempfile.TemporaryDirectory(prefix='ot-frame-images-') as td:
        names, _ = field_images(field, qa, q, bf, inst, td, rank_rows)
        if len(names) != len(set(names)):
            raise ValueError('duplicate native frame image identity')
        material = {name: (Path(td) / name).read_text() for name in names}
    return material


def xs_roms(tmp, out):
    """slice xs ROM images (ot_s81sl_xs.sv:164-172): pq_phase0 = phase words, pq_stream0..3 = stream words"""
    from pq_calendar import viamap
    P = [int(v, 16) for v in (Path(tmp) / 'spine_phase.hex').read_text().split()]
    S = [int(v, 16) for v in (Path(tmp) / 'spine_stream.hex').read_text().split()]
    S += [0] * (16384 - len(S))
    out = Path(out)
    (out / 'pq_phase0.viamap.hex').write_text(viamap(P[:4096] + [0] * (4096 - min(4096, len(P)))))
    for b in range(4):
        (out / f'pq_stream{b}.viamap.hex').write_text(viamap(S[4096 * b:4096 * (b + 1)]))
    return ['pq_phase0.viamap.hex'] + [f'pq_stream{b}.viamap.hex' for b in range(4)]


# ------------------------------------------------------------------------------------------------ compiler hook
def lower(die, op, ctx):
    if op['op'] != 'attn.a_proj':
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import xs_place
        return xs_place.lower_placed(die, op, ctx)
    sl = ctx['slice']
    g = slice_index(die, sl)
    insts = die.frames_of(sl) + [sl]
    gap_rest = dict(module='ot_s81sl_xs / ot_s81sl_cap', port='pq_calendar_action / pq_calendar_time ROMs, is_d (GO ph '
                    'np, return fields), cap cfg_d',
                    missing='the frame images, the return calendar and the xs phase / stream ROM images are lowered and '
                    'benched (bench_xs PASS: real L0 wq_a rows 0-3 on die frame u_f_0L00, col_h9_l4 E 5, cycle-exact calendar, fixture BF16; the other 6 a_proj frames of the slice (col_h10_l4 E 2, col_h9_MX_l4 E 1) are legalised fault-free but not benched; ELEM_EXTRA is measured for the (2 units, 2 rows) class only); the slice xs CALENDAR images (the 75-b '
                    'action words: stream requests, VM responses, cfg / launch / retire, tools/s81_slice/xs_program.py '
                    'is bench stimulus for the c26l stages only), the is_d GO word and the cap write-back cfg_d for the '
                    'DV placement are not emitted yet, and no bench drives ot_s81sl_xs into a frame (the frame bench '
                    'drives the frame through the w17w10 spine with the same phase / stream words)')
    rec = dict(unit='frames (cfg7 programme, element ROMs) + frame return plan + slice xs phase / stream ROMs',
               insts=insts, rows=[], templates=[], gunit_rows=[], svc_jobs=[], events=[], bench=BENCH, files={})
    fxd = ctx.get('fixtures')
    if not fxd:
        return dict(rec, status='GAP', gap=dict(module='lower_xs', port='fixtures', missing='no --fixtures: the frame '
                                                'ROM images carry the checkpoint rows of the layer'))
    fx = load_fixture(fxd)
    g, pl = placement(die, sl, fx)
    native = bool(dense_split2()) and aproj_topology_enabled() and aproj_rank_tags_enabled() and \
        os.environ.get('OT_XS_APROJ_CAP_PLAN', '0') == '1'
    if native and any(p['master'].endswith('_lp') for p in pl) and not callable(globals().get('source_frame_schedule')):
        return dict(rec, status='GAP', gap=dict(module='lower_xs.source_frame_schedule', port='actual LP source schedule',
            missing='native LP GO/FIN lowering requires the source-qualified LP resolver and prepared models'))
    shared_phase = None
    native_error = None
    capture = aproj_capture_contract(die, sl, fx, 1) if native and any(p['rows'] for p in pl) else None
    frames = []
    frame_image_files = {}
    for p in pl:
        if not p['rows']:
            frames.append(dict(p, phase=None, note='idle actual frame: no a_proj rows in selected ownership map'))
            continue
        mats, gidx = frame_mats(fx, p['rows'])
        field, ph, plan, qa, q, bf = frame_programme(p['master'], p['lk'], mats, fx['x'], rank_rows=p['rows'],
                           cap_cfg=aproj_capture_contract(die, sl, fx, 1)['cfg'] if os.environ.get('OT_XS_APROJ_CAP_PLAN', '0') == '1' else None, frame_instance=p['frame'])
        if native:
            from layer_prog.aproj_native import phase_material
            material = phase_material(field)
            image_prefix = f'prog/xs/native/{op["id"]}/{sl}/frame_images'
            images = frame_image_material(field, qa, q, bf, p['frame'], p['rows'])
            if 'bound_image_selectors' in ctx:
                from frame_bound_images import alias_material
                images = alias_material(images, p['master'], p['frame'], qa,
                                        ctx['bound_image_selectors'], ROOT)
            for name, text in images.items():
                target = image_prefix + '/' + name
                if target in frame_image_files:
                    raise ValueError('duplicate production frame image path: ' + target)
                frame_image_files[target] = text
            if shared_phase is None:
                shared_phase = material
            elif material != shared_phase:
                native_error = 'active frame phase/stream words differ: one shared XS broadcast is not established'
            plan = rank_plan(plan, p['rows'])
        frames.append(dict(p, out_index=gidx, pairs=qa, nseg=NSEG, faults=plan['faults'], ret_words=plan['ret_words'],
                           merges=plan['merges'], ret=plan['ret'], placement=plan['placement'],
                           cfg_words={str(k): [f'{w:012x}' for w in
                               (rank_cfg_words(field.cfg[0][s], p['rows']) if native else field.cfg[0][s])]
                                      for s, k in enumerate(qa)},
                           phase=dict((k, v) for k, v in ph.items() if k != 'matrices'),
                           emission=plan['emission']))
        if native:
            model = source_frame_schedule(p['master'], p['frame'])
            frames[-1]['source_schedule'] = dict(path=str(model), sha256=sha(model.read_bytes())) if model else None
            cohort = frame_cohort(p['frame'])
            if cohort is not None:
                frames[-1]['source_schedule'].update(cohort=cohort, cohort_map_sha256=sha(Path(os.environ['OT_XS_FRAME_COHORT_MAP']).read_bytes()))
    ok = all(f['phase'] is None or f['faults'] == 0 for f in frames)
    rec['files'] = {f'prog/xs/{op["id"]}.json': json.dumps(dict(
        schema='opentallas.s81_dv.xs_lowering.v1', op=op, slice=sl, slice_index=g, nseg=NSEG, rows_per_slice=sum(len(p['rows']) for p in pl),
        frames=frames, images='per frame: python3 tools/s81_dv/layer_prog/lower_xs.py gen --frame <inst> --out DIR '
        '(element via-maps + il7 cfg banks named <inst>_*, xs pq_phase0 / pq_stream0..3)'), indent=1) + '\n'}
    if not ok:
        return dict(rec, status='GAP', gap=dict(module='tools/s81_dv/frame_return_plan.py', port='legalise',
                                                missing='return plan faults on ' + ', '.join(f['frame'] for f in frames if f['phase'] and f['faults'])))
    if native and shared_phase is None:
        from layer_prog.aproj_native import idle_programme
        rec['files'].update(idle_programme(die, op, ctx, frames))
        rec['frame_image_files'] = {}
        rec['unit'] = 'actual idle slice: zero-action XS images, no frame weights or issuer commands'
        return dict(rec, status='PARTIAL', gap=dict(module='selected XS4/frame/cap5r native programme',
            port='whole layer admission', missing='This actual slice owns zero rows; layer retirement and adoption remain unqualified.'))
    if native and shared_phase is not None:
        # Image content does not depend on whether the issuer path is admitted.
        # Keep actual weights/config aliases even when command lowering is blocked.
        rec['files'].update(frame_image_files)
        if ctx.get('native_images_only', False):
            import xs_calendar as XC
            from layer_prog.aproj_native import image_material
            from layer_prog.slice_source import resolve
            if native_error:
                return dict(rec, status='GAP', gap=dict(module='aproj_native', port='shared source image material',
                                                       missing=native_error))
            sid = die.slices()[sl]['sid']
            cal = XC.compile_phase(*shared_phase, 0, sid)
            material = image_material(shared_phase, cal)
            prefix = f'prog/xs/native/{op["id"]}/{sl}'
            for name, text in material.items():
                rec['files'][prefix + '/' + name] = text
            manifest = dict(schema='opentallas.s81.native_slice_images.v1', slice=sl, op=op['id'],
                status='PARTIAL', selected_slice_source=resolve(die, sl),
                lifetime_qualified=False, sealed_programme_held=True,
                native_rows=0, issuer_commands_emitted=False,
                qualification='actual image material only; native issuer path, gather ownership and retirement remain unqualified')
            rec['files'][prefix + '/programme.json'] = json.dumps(manifest, indent=1) + '\n'
            return dict(rec, status='PARTIAL', gap=dict(module='aproj_native', port='native command/calendar admission',
                missing=manifest['qualification']))
        from layer_prog.aproj_native import programme
        try:
            if native_error:
                raise ValueError(native_error)
            lowered = programme(die, op, ctx, shared_phase, frames, capture)
        except ValueError as exc:
            return dict(rec, status='GAP', gap=dict(module='aproj_native', port='current source XS/CAP native programme',
                                                   missing=str(exc)))
        rec['files'].update(frame_image_files)
        rec['files'].update(lowered.pop('files'))
        rec['frame_image_files'] = {name: sha(text.encode()) for name, text in frame_image_files.items()}
        rec.update(lowered)
        rec['unit'] = 'actual frame cfg7/MAT + XS phase/stream/calendar ROMs + native XR target2/3 command rows'
        return dict(rec, status='PARTIAL', gap=dict(module='selected XS4/frame/cap5r native programme',
            port='actual VQ/rstopt_xo/ring gather ownership and aggregate CAP fixed retirement',
            missing='Real target2/3 command rows, per-frame MAT/rank-tag CFG files and XS calendar ROMs are emitted. '
                    'Sealed programme is held: incoming gather producer, all-frame FIN/clock retirement, '
                    'per-instance MAT image binding and whole A/B schedule adoption remain unqualified.'))
    return dict(rec, status='PARTIAL', gap=gap_rest)


# ------------------------------------------------------------------------------------------------ bench vectors
def cmd_gen(a):
    import dv_layer_compile as C
    import hdc_golden_v41 as G
    import v41_rom_ksplit_bankmap as S
    import v41_die_images_w17w10 as I
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    die = C.Die(C.die_tree(a.die_ref, a.die_src))
    sl = a.slice or next(s for s in sorted(die.slices()) if a.frame in die.frames_of(s))
    fx = load_fixture(a.fixtures)
    g, pl = placement(die, sl, fx)
    p = next(x for x in pl if x['frame'] == a.frame)
    assert p['rows'], f'{a.frame}: no a_proj rows'
    mats, gidx = frame_mats(fx, p['rows'])
    field, ph, plan, qa, q, bf = frame_programme(p['master'], p['lk'], mats, fx['x'], rank_rows=p['rows'],
                           cap_cfg=aproj_capture_contract(die, sl, fx, 1)['cfg'] if os.environ.get('OT_XS_APROJ_CAP_PLAN', '0') == '1' else None, frame_instance=p['frame'])
    names, tmp = field_images(field, qa, q, bf, a.frame, out, p['rows'])
    xsn = xs_roms(tmp, out)
    # the frame bench instantiates the master with INSTANCE "f": the same images under the bench name
    if a.mutant == 'swap':      # wrong placement: the ROM images of two elements holding different rows swapped
        r_of = {d['pair']: d['rows'] for d in plan['placement']}
        e1, e2 = next((u, v) for u in qa for v in qa if u < v and r_of[u] != r_of[v])
    for n in names:
        dst = 'f' + n[len(a.frame):]
        if a.mutant == 'swap':
            dst = re.sub(rf'^f_e({e1}|{e2})(b?_\d)', lambda m: f'f_e{e2 if int(m.group(1)) == e1 else e1}{m.group(2)}', dst)
        (out / dst).write_text((out / n).read_text())
    gold = I.golden_phase(mats, fx['x'])
    rows, off = {}, 0
    xq, xe = G.quant_fp8(fx['x'])
    for mi, m in enumerate(mats):
        segs = S.segments(m.K, ph['matrices'][mi]['split'])
        blocks = np.stack([np.ldexp((m.w.q[:, b * 32:(b + 1) * 32] @ xq[b * 32:(b + 1) * 32]).astype(G.F),
                                    m.w.e[:, b] + xe[b]).astype(G.F) for b in range(m.K // 32)], axis=-1)
        for r in range(m.rows):
            vals = [int(G.bits(G.csum(blocks[r, e0 // 32:(e0 + el) // 32]))) for e0, el in segs]
            rows[off + r] = dict(vals=vals, acc=gold[off + r][0], bf16=gold[off + r][1], src=list(m.src[r]),
                                 out_index=gidx[off + r])
        off += m.rows
    for r, v in rows.items():
        assert plan['rows_vals'][str(r)] == v['vals'], r
    vm = [int(struct.unpack('<I', struct.pack('<f', float(v)))[0]) for v in fx['x']]
    (out / 'vm.hex').write_text(''.join(f'{v:08x}\n' for v in vm))
    plan.pop('stream')
    if a.mutant == 'shift':     # the compiler's calendar one edge late: the check must reject the cycle-exact compare
        plan['ret'] = [[e + 1] + list(rest) for e, *rest in plan['ret']]
    if aproj_rank_tags_enabled():
        rows = {p['rows'][r]: v for r, v in rows.items()}
        plan = rank_plan(plan, p['rows'])
    meta = dict(master=base_master(p['master']), die_frame=a.frame, die_master=p['master'], lk=p['lk'],
                gb_provider_under_test=gb_provider_under_test(), native_provider_qualified=False,
                land_e=land_e(p['lk']), slice=sl, slice_index=g, seed=SEED, only=None, K=mats[0].K,
                rows_per_mat=[m.rows for m in mats], mats=len(mats), q_pairs=q, bf_pairs=bf, pairs=qa,
                phase=dict((k, v) for k, v in ph.items() if k != 'matrices'), matrices=ph['matrices'], nrows=off, ops=off,
                rows={str(k): v for k, v in rows.items()}, cycles=a.cycles, plan=plan, mutant=a.mutant,
                fixture=dict(dir=str(a.fixtures), meta_sha256=sha((Path(a.fixtures) / 'meta.json').read_bytes()),
                             files={k: fx['files'][k]['sha256'] for k in ('weights/wq_a.bin', 'weights/wq_a.scale.bin',
                                                                         'weights/wkv.bin', 'weights/wkv.scale.bin',
                                                                         'ops/attn.norm.scale.bin', 'ops/attn.a_proj.bin')}),
                images={n: sha((out / n).read_bytes()) for n in names + xsn})
    schedule = source_frame_schedule(p['master'], p['frame'])
    if schedule is not None:
        (out / 'frame_schedule.json').write_bytes(schedule.read_bytes())
        meta['frame_schedule'] = dict(file='frame_schedule.json', sha256=sha(schedule.read_bytes()))
        cohort = frame_cohort(p['frame'])
        if cohort is not None:
            meta['frame_schedule'].update(cohort=cohort, cohort_map_sha256=sha(Path(os.environ['OT_XS_FRAME_COHORT_MAP']).read_bytes()))
    (out / 'return_plan.json').write_text(json.dumps(plan, indent=1) + '\n')
    (out / 'meta.json').write_text(json.dumps(meta, indent=1) + '\n')
    (out / 'T').write_text(f'{a.cycles}\n')
    (out / 'ARGS').write_text(f'+OT_ROM_DIR={out.resolve()} +T={a.cycles} +K={mats[0].K} +OPS={off}\n')
    # the fixture value of every row (the BF16 the frame's FP32 accumulator rounds to)
    ap = fx['a_proj']
    bad = [r for r, v in rows.items() if int(G.bits(G.F(ap[v['out_index']]))) >> 16 != v['bf16']
           or int(G.bits(G.F(ap[v['out_index']]))) & 0xFFFF]
    assert not bad, f'golden rows differ from the fixture: {bad}'
    print(f'XS_GEN {a.frame} ({p["master"]}, lk {p["lk"]:03x} E {land_e(p["lk"])}) slice {sl} g {g} rows {gidx} '
          f'pairs {qa} nseg {NSEG} faults {plan["faults"]} ret_words {plan["ret_words"]} beats {ph["nbeat"]} '
          f'mutant {a.mutant}')
    return 0


def check_words(meta, log):
    """frame ret words vs the golden segment tree and the compiler calendar.  Same rules as tools/s81_dv/frame_bench.py
    check (golden_node values, e flag, tiling of [0, nseg) once per row, one op tag, cycle-exact calendar, xo, faults)
    except the subtree shape: a node (lo, k) is legal iff lo % 2^k == 0 and lo < n (golden csum pads the segment tree to
    a power of two; frame_bench.py's 'lo + 2^k <= max(n, 2^k)' rejects the padded right subtree of nseg 5 / 3)"""
    from frame_bench import golden_node
    from static_return_calendar import _f, norm
    rows = {int(k): v for k, v in meta['rows'].items()}
    errs = []
    for r, v in rows.items():
        n = len(v['vals'])
        g, e = golden_node(v['vals'], 0, max(0, (n - 1).bit_length()), n)
        if g != v['acc'] or e:
            errs.append(f'SEGMENT_MODEL row {r} {g:08x} != acc {v["acc"]:08x}')
    words, cov, tags = [], {}, set()
    for m in re.finditer(r'^RET (\d+) ([0-9a-f]+)$', log, re.M):
        edge, w = int(m.group(1)), int(m.group(2), 16)
        words.append((edge, (w >> 1) & 0xFFFFFFFF, (w >> 33) & 0xFFFFFFFF, (w >> 65) & 1, w & 1))
    for edge, t_, d_, e_, v_ in words:
        row19, lo, k, n = _f(norm(t_))
        pos, optag, row = row19 >> 16, (row19 >> 14) & 3, row19 & 0x3FFF
        tags.add(optag)
        if not v_ or pos or row not in rows:
            errs.append(f'BAD_TAG edge {edge} t {t_:08x}')
            continue
        vals = rows[row]['vals']
        if n != len(vals) or lo % (1 << k) or lo >= n:
            errs.append(f'BAD_SHAPE edge {edge} row {row} lo {lo} k {k} n {n} nseg {len(vals)}')
            continue
        g, ge = golden_node(vals, lo, k, n)
        if d_ != g or e_ != ge:
            errs.append(f'MISMATCH edge {edge} row {row} lo {lo} k {k} got {d_:08x}/{e_} want {g:08x}/{ge}')
        cov.setdefault(row, []).extend(range(lo, min(lo + (1 << k), n)))
    for r, v in rows.items():
        if sorted(cov.get(r, [])) != list(range(len(v['vals']))):
            errs.append(f'COVERAGE row {r} segments {sorted(cov.get(r, []))} of {len(v["vals"])}')
    if len(tags) > 1:
        errs.append(f'OP_TAGS {sorted(tags)}')
    plan = meta['plan']
    if plan['faults']:
        errs.append(f'PLAN_FAULTS {plan["faults"]}')
    key = lambda e, t, d, er: (e, _f(norm(t))[0] & 0x3FFF, _f(norm(t))[1:], d, er)  # noqa: E731
    want = [key(*w_) for w_ in plan['ret']]
    got = [key(e, t, d, er) for e, t, d, er, _ in words]
    if want != got:
        errs.append(f'PLAN_MISMATCH predicted {len(want)} words, got {len(got)}; first diff '
                    f'{next(((w_, g_) for w_, g_ in zip(want, got) if w_ != g_), None)}')
    errs += re.findall(r'^XO_MISMATCH .*$', log, re.M)[:4] + re.findall(r'^FAULT .*$', log, re.M)[:4]
    done = re.search(r'^END edges=(\d+) ret_words=(\d+) xo_checked=(\d+) fault=(\d+)', log, re.M)
    if not done:
        errs.append('NO_END')
    complete = sum(1 for _, t_, _, _, _ in words if _f(norm(t_))[1] == 0 and (1 << _f(norm(t_))[2]) >= _f(norm(t_))[3])
    return errs, dict(words=len(words), rows=len(rows), complete_rows_at_root=complete, partial_words=len(words) - complete,
                      plan_exact=not any(e.startswith('PLAN_') for e in errs), end=done.group(0) if done else None)


def cmd_check(a):
    import hdc_golden_v41 as G
    d = Path(a.dir)
    meta = json.loads((d / 'meta.json').read_text())
    errs, summ = check_words(meta, Path(a.log).read_text())
    # fixture tie: every row's golden accumulator rounds to the fixture's BF16 a_proj output
    fixdir = Path(getattr(a, 'fixtures', None) or meta['fixture']['dir'])
    fix_rows = 0
    if (fixdir / 'ops/attn.a_proj.bin').exists():
        if sha((fixdir / 'ops/attn.a_proj.bin').read_bytes()) != meta['fixture']['files']['ops/attn.a_proj.bin']:
            errs.append('FIXTURE attn.a_proj.bin sha256 differs from the vectors\' fixture')
        ap = np.fromfile(fixdir / 'ops/attn.a_proj.bin', dtype=np.float32)
        for r, v in meta['rows'].items():
            fb = int(G.bits(G.F(ap[v['out_index']])))
            acc_bf = int(G.bits(G.to_bf16(np.array([v['acc']], dtype=np.uint32).view(np.float32))[0])) >> 16
            if fb >> 16 != acc_bf or fb >> 16 != v['bf16'] or fb & 0xFFFF:
                errs.append(f'FIXTURE row {r} out {v["out_index"]} fixture {fb >> 16:04x} acc->bf16 {acc_bf:04x}')
            fix_rows += 1
    else:
        errs.append(f'FIXTURE dir {fixdir} missing')
    ok = not errs
    chk = dict(summary=summ, pass_=ok, fixture_rows=fix_rows, errors=errs[:200], frame=meta['die_frame'],
               mutant=meta.get('mutant'))
    chk['pass'] = chk.pop('pass_')
    (d / 'check.json').write_text(json.dumps(chk, indent=1) + '\n')
    for e in errs[:8]:
        print(e)
    print(f'XS_CHECK {"PASS" if ok else "FAIL"} {meta["die_frame"]} mutant={meta.get("mutant")} rows={len(meta["rows"])} '
          f'fixture_rows={fix_rows} errors={len(errs)} {summ["end"]}')
    return 0 if ok else 1


def cmd_collect(a):
    """bench_xs record: base must PASS, every mutant must FAIL; commit each run's check + log tail as witness"""
    import shutil
    res = ROOT / BENCH
    res.mkdir(parents=True, exist_ok=True)
    out = Path(a.out)
    for f in ('sources.sha256', 'verilator.version'):
        shutil.copy(out / f, res / f)
    rec = dict(schema='opentallas.s81_dv.bench_xs.v1', bench='tools/s81_dv/layer_prog/xs/xs_bench.sh',
               lowering='tools/s81_dv/layer_prog/lower_xs.py', host=a.host, mutants=[])
    for vd in a.vec:
        vd = Path(vd)
        n = vd.name
        log = out / f'run_{n}.log'
        rc = cmd_check(argparse.Namespace(dir=str(vd), log=str(log)))
        chk = json.loads((vd / 'check.json').read_text())
        meta = json.loads((vd / 'meta.json').read_text())
        lines = log.read_text().splitlines()
        wit = res / f'run_{n}.log'
        wit.write_text('\n'.join([l for l in lines if l.startswith(('RET ', 'FAULT', 'XO_MISMATCH'))][:200] + lines[-5:]
                                  + [f'CHECK {e}' for e in chk['errors'][:20]]
                                  + [f'XS_CHECK {"PASS" if rc == 0 else "FAIL"} {n}']) + '\n')
        (res / f'check_{n}.json').write_text(json.dumps(chk, indent=1) + '\n')
        if n == 'base':
            rec.update(pass_=rc == 0, frame=meta['die_frame'], die_master=meta['die_master'], lk=meta['lk'],
                       land_e=meta['land_e'], rows=[v['out_index'] for v in meta['rows'].values()], pairs=meta['pairs'],
                       nseg=NSEG, K=meta['K'], summary=chk['summary'], fixture=meta['fixture'], images=meta['images'],
                       ret_calendar=meta['plan']['ret'])
        else:
            rec['mutants'].append(dict(name=n, failed=rc != 0, witness=str(wit.relative_to(ROOT)),
                                       first_errors=chk['errors'][:3],
                                       what={'swap': 'two elements holding different rows get each other\'s ROM images '
                                                     '(wrong placement)',
                                             'shift': 'the compiler\'s return calendar one edge late'}.get(n, n)))
    rec['pass'] = rec.pop('pass_', False) and all(m['failed'] for m in rec['mutants']) and bool(rec['mutants'])
    (res / 'check.json').write_text(json.dumps(rec, indent=1) + '\n')
    print(f'XS_COLLECT pass={rec["pass"]} mutants={[(m["name"], m["failed"]) for m in rec["mutants"]]}')
    return 0 if rec['pass'] else 1


def main(argv=None):
    import dv_layer_compile as C
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    g = sp.add_parser('gen')
    g.add_argument('--frame', default='u_f_0L00')
    g.add_argument('--slice', default=None)
    g.add_argument('--out', required=True)
    g.add_argument('--fixtures', default=str(FIX))
    g.add_argument('--die-ref', default=C.DIE_REF)
    g.add_argument('--die-src', default=None)
    g.add_argument('--cycles', type=int, default=CYCLES)
    g.add_argument('--mutant', choices=('swap', 'shift'), default=None)
    c = sp.add_parser('check')
    c.add_argument('--dir', required=True)
    c.add_argument('--log', required=True)
    k = sp.add_parser('collect')
    k.add_argument('--out', required=True, help='the xs_bench.sh outdir (logs fetched back)')
    k.add_argument('--host', default=None)
    k.add_argument('vec', nargs='+')
    a = ap.parse_args(argv)
    return {'gen': cmd_gen, 'check': cmd_check, 'collect': cmd_collect}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
