#!/usr/bin/env python3
"""TOK-S81-GAPS/XS2b (10-19): the slice x-streamer programme of the DV field placement -- what ot_s81sl_xs needs to
drive the frames of a slice with the phases xs_place.py compiles, and the capture-root configuration of those phases.

ot_s81sl_xs (rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs.sv) streams x from its own ROMs on a static calendar:
  CALENDAR  pq_calendar_action / pq_calendar_time (two ot_rom_4096x72_m8, the production paired calendar ROM,
            tools/s81_static_control/pq_calendar.action_word 75-b ABI, row = (timestamp << 75) | action): per phase
            ACCEPT (accept_tag, with the is_d GO), CFG (cfg_tag), LAUNCH (launch_tag = the frame go), one STREAM_REQ row
            per stream word (stream_tag / pos / fam / lastpos / lastop; the ROM address rides ADDR_LEAD = 2 rows later,
            stream_addr = sbase + word), RETIRE, and one final PHASE_END row.
  PHASE / STREAM ROMs  pq_phase0, pq_stream0..3 = the field's spine_phase / spine_stream words (lower_xs.xs_roms).
  is_d      the issuer words (160 b, ABI in the RTL header): the ring-arrival offset load, calendar PRIME / START,
            the gather window (family, buffer parity) and per phase the GO word {go, ph = field phase, np}.
  gathers   the x of the phase as ring all-gather beats (own / W / E, ring order of tools/s81_slice/xs_program.py).

THE STREAM SCHEDULE.  The frame return plan (frame_return_plan / xs_place ELEM_SEG) was measured on the frame bench
(tb_s81dv_frame.sv), whose x comes from the w17w10 PQ spine.  That spine streams one word per edge from go + 2 but
STALLS a beat until its x block is loaded (VM read 64 elements / edge into the act-quant: block data for load j present
at accept + LQ + j, LQ = 17; BF16: LB = 4), and the bench delays the x payload XDLY = 4 edges behind cfg / go.  The
calendar reproduces that word sequence exactly (stall-for-stall), so the frame sees the identical x words D edges
later and every return word lands on its planned edge + D -- the plan stays valid unchanged.  The xs itself never
stalls (x is in its buffer before the stream starts): the stalls are a property of the calibration vehicle that the
calendar keeps (cost = the stall edges per phase, reported; removing them needs the element terms re-measured on the xs
bench).

THE CAPTURE ROOT (ot_s81sl_cap cfg_d, per slice and die-wide phase): row tag -> the owning slice's output word.  The
cap decodes e = row - rbase (rcnt rows), leaf = (e >> 6) mod 5, word = obase + 64 ((e >> 6) div 5) + e % 64.  With the
frame row tag = the RANK-LOCAL output row (the op's row index; each slice owns one contiguous run of every op,
xs_place.op_groups), rbase = the slice's first row and rcnt = its share: every row of the slice decodes to a distinct
leaf word, rows of other slices fault (F9).  The frame images of xs_place tag phase rows 0..R-1 (phase-local): the cap
needs the rank-local tag, which `gen --tags rank` applies to a vector (cfg ROM tag fields rewritten; values and
calendar unchanged -- the bench proves it) and `cap` emits as a tag map + cfg_d words for every slice and phase.

    xs_calendar.py gen   --vec VEC --out DIR [--mutant shift|nostall|offm1|late] [--tags rank]   xs programme + images
    xs_calendar.py check --dir DIR --log RUN.LOG                                                    lockstep + RET check
    xs_calendar.py cap   --out FILE [--fixtures D] [--layer L0]                                      cap cfg_d + tag maps
    xs_calendar.py collect --out BENCH_OUT --res RESDIR DIR...                                      bench record
"""
from __future__ import annotations

import argparse
import json
import os
import math
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_xs as LX  # noqa: E402  (sys.path: tools, tools/s81_dv, tools/s81, tools/s81_static_control)

ROOT = LX.ROOT
sys.path.insert(0, str(ROOT / 'tools/s81_slice'))

# ---- the calibration vehicle (tb_s81dv_frame.sv + ot_v41_spine_pq_static_w17w10 PQ 1, GSLACK 36, BST 2)
P0 = 63                       # bench go -> spine accept edge (edge_n numbering of the frame bench)
CFG_WORD = P0 + 4             # spine cfg broadcast (bt_cfg P0 + 1, BST 2, lane register) -> lane word after edge P0 + 4
CFG_TO_GO = 63                # can_go: cfg_cnt >= CW + 1 + GSLACK = 62 -> go 63 edges after cfg
GO_TO_BEAT = 2                # beat 0 leaves bt 2 edges after go (sw load, s_adv)
XDLY = 4                      # the bench's payload delay behind cc (tb_s81dv_frame.sv XDLY)
LQ, LB = 17, 4                # q: VM read + act-quant 13 -> block data of load j usable at edge P0 + LQ + j; BF16: P0 + 4 + j
# ---- the xs (ot_s81sl_xs + ot_s81sl_xs_ctl, latencies of tools/s81_slice/xs_program.py, bench-verified 10-17)
GO_LAT = 3                    # calendar timestamp t -> captured by the controller at TS + 3 + t (+ OFF + XS_LAG)
XS_LAG = 3                    # is_d pin -> delayed issuer output (pin, delay line, output register)
CTL_TO_CC = 5                 # controller capture c -> cfg / go in the frame word after edge c + 5
CTL_TO_BEAT = 11              # stream request captured at c -> the beat's frame word after edge c + 11
ADDR_LEAD = 2                 # stream ROM address row = request row + 2
ND = 8                        # xs issuer delay-line depth
# ---- programme layout (iterations = frame-bench edges)
T_OFFCFG, GW_IT, GA0, TS = 24, 150, 200, 300
ACC = 20                      # accept row; cfg row ACC + 20
CFG_TO_GO_MIN = 52            # configuration to go of an element: 48 is the limit simulated on bound columns (1L01 48, 0L01 / 2L01 47, 12-25) + 4 margin
OFF = 37


def isd(**f):
    lay = dict(go=(0, 1), ph=(1, 10), np=(11, 3), xbase=(14, 19), xps=(33, 19), obase=(52, 19), ops=(71, 19),
               fmt=(90, 2), f_fault=(92, 1), prime=(93, 1), start=(94, 1), base=(95, 12), length=(107, 13),
               gw=(120, 1), gw_fam=(121, 1), gw_par=(122, 1), off_we=(123, 1), off=(124, 8))
    w = 0
    for k, v in f.items():
        lo, wd = lay[k]
        assert 0 <= v < (1 << wd), (k, v)
        w |= v << lo
    return w


def phase_word(P, ph):
    w = P[2 * ph]
    return dict(ph=ph, bf=w & 1, K=(w >> 1) & 0x1FFF, nb=(w >> 14) & 0xFFFF, sbase=(w >> 30) & 0xFFFF,
                rows=(w >> 46) & 0xFFFF)


def need_elems(w, fam):
    """elements of the x vector the spine must hold before it sends stream word w (ot_v41_spine s_ok)"""
    if not w & 1:
        return 0
    if fam:
        umax = max([(w >> (8 + 8 * k)) & 255 for k in range(4) if (w >> (4 + k)) & 1] + [0])
        return umax * 128 + 128
    u, b, sv = (w >> 1) & 255, (w >> 9) & 7, (w >> 12) & 3
    return ((u << 4) | (8 if sv & 2 else 0) | b) * 32 + 32


def spine_offsets(words, fam, K, stall=True):
    """beat i leaves the spine's beat register off_i edges after go's (off_0 = GO_TO_BEAT, + stalls)"""
    go_bt = P0 + 1 + CFG_TO_GO
    L = LB if fam else LQ
    loads = -(-K // 64)
    out, prev = [], None
    for i, w in enumerate(words):
        b = go_bt + GO_TO_BEAT if prev is None else prev + 1
        n = need_elems(w, fam)
        if stall and n:
            assert n <= 64 * loads, ('beat needs x beyond K', i, n, K)
            b = max(b, P0 + L + -(-n // 64))
        out.append(b - go_bt)
        prev = b
    return out


def ring_order(nbeat, slc):
    """per source (0 own, 1 W, 2 E): beats in ring order (xs_program.ring_order 'near': owner = beat // 5)"""
    own = [g for g in range(nbeat) if g // 5 == slc]
    W, E = [], []
    for d in range(1, 9):
        W += [g for g in range(nbeat) if g // 5 == (slc - d) % 16]
    for d in range(1, 8):
        E += [g for g in range(nbeat) if g // 5 == (slc + d) % 16]
    return [own, W, E]


def q_command_lead(fam, q_go_lead):
    """edges the go of an FP8 phase is sent ahead (lower_xs.q_command_lead on a bound die: what its q elements and its frames' stages need).

    In a pipeline the configuration and accept rows go with it, so configuration to go and go to the next configuration keep their
    measured distances.  Stream requests and return edges stay at their logical times; BF16 phases keep their launch."""
    if type(q_go_lead) is not int or q_go_lead < 0:
        raise ValueError(f'q go lead {q_go_lead!r}: a number of edges')
    return 0 if fam else q_go_lead


# BF word hold (12-25): the bound frames bring the x2 word up to 2 edges late or 1 edge early against xa / xb of the same word.
# Each BF word is sent on 4 consecutive beats; only the third carries the position the front matches (the others carry pos ^ 2:
# pos[0] stays, so the x parity of the streamer does not change).  A front may then use data from 2 beats before to 1 beat after
# the matching one: match minus data = -BF_HOLD[0] .. +BF_HOLD[1] (frame_schedule_asb --front-ages checks every front of the plan).
# Words cannot be closer than 4 edges (one issue an edge, 4 issues a word) nor 5 to 7 (front FIFO of 8 issues, integer issue period).
BF_HOLD = (2, 1)
BF_HOLD_LATE = 3              # edges the first match moves behind its unheld beat
BF_HOLD_POS = 2               # pos of the beats that must not match


def hold_beats(words, offs, hold=BF_HOLD):
    """[(edge offset, word index, matches)] of a BF phase whose words are held; the no-op words of the stream are not sent"""
    b, a = hold
    out, t = [], None
    for i, (w, o) in enumerate(zip(words, offs)):
        if not w & 1:
            continue
        t = o + BF_HOLD_LATE if t is None else max(o + BF_HOLD_LATE, t + a + b + 1)
        out += [(t + d, i, d == 0) for d in range(-b, a + 1)]
    return out


def ring_arrivals(path, slc, nbeat):
    """[(edge, source, beat)] of slice slc from a compiled ring schedule (tools/s81_slice/ring_schedule.py --out): the first arrival of
    the whole gather is GA0.  A gather of fewer beats uses the same slots.  The different command dates of the slices are not in here:
    the slice offset takes them (ring_xs_gen.py)."""
    a = json.loads(Path(path).read_text())['arrivals']
    names = [f's_{i // 2}{"SN"[i % 2]}' for i in range(16)]
    if sorted(a) != sorted(names) or not 0 < nbeat <= 80:
        raise ValueError(f'ring schedule {path}: 16 slices and 1..80 beats needed, got {len(a)} slices, {nbeat} beats')
    t0 = min(d for v in a.values() for d, _, _ in v)
    got = [(GA0 + d - t0, src, b) for d, src, b in a[names[slc]] if b < nbeat]
    if sorted(b for _, _, b in got) != list(range(nbeat)):
        raise ValueError(f'ring schedule {path}: slice {names[slc]} does not get every beat once')
    return got


def compile_phase(P, S, ph, slc, mutant=None, bf_hold=None, q_go_lead=0, ring=None):
    """the xs programme of one field phase: calendar rows, is_d words, gather arrivals, predicted shift D
    ring (or OT_XS_RING_SCHEDULE) = file of the compiled ring all-gather; None = the ideal arrivals, one beat an edge from each side
    bf_hold = (beats before, beats after) the matching one, for a BF phase of a bound die; None = every word sent once;
    q_go_lead = edges the launch row of an FP8 phase goes ahead (lower_xs.q_command_lead); configuration and accept stay"""
    from pq_calendar import action_word
    pw = phase_word(P, ph)
    fam, K, nb, sbase = pw['bf'], pw['K'], pw['nb'], pw['sbase']
    words = S[sbase:sbase + nb]
    offs = spine_offsets(words, fam, K, stall=mutant != 'nostall')
    rows = {}

    def ev(t, **f):
        r = rows.setdefault(t, {})
        for k, v in f.items():
            assert k not in r or r[k] == v, (t, k, r.get(k), v)
            r[k] = v
    a, tc = ACC, ACC + 20
    if CFG_TO_GO - q_command_lead(fam, q_go_lead) < CFG_TO_GO_MIN:
        raise ValueError(f'go {q_go_lead} edges ahead leaves {CFG_TO_GO - q_go_lead} edges after the configuration, {CFG_TO_GO_MIN} needed')
    tg = tc + CFG_TO_GO + (1 if mutant == 'shift' else 0)
    ev(a, accept_tag=0)
    ev(tc, cfg=1, cfg_tag=0)
    ev(tg - q_command_lead(fam, q_go_lead), launch=1, launch_tag=0)
    # payload delay XDLY behind cc and the xs beat latency (CTL_TO_BEAT - CTL_TO_CC = 6 = GO_TO_BEAT + XDLY)
    assert CTL_TO_BEAT - CTL_TO_CC == GO_TO_BEAT + XDLY
    beats = hold_beats(words, offs, bf_hold) if fam and bf_hold else [(o, i, True) for i, o in enumerate(offs)]
    ts = [tg + o - GO_TO_BEAT for o, _, _ in beats]
    seq = [(i, 0 if m else BF_HOLD_POS) for _, i, m in beats]
    for n, (t, (i, pos)) in enumerate(zip(ts, seq)):
        ev(t, stream_req=1, stream_tag=0, stream_pos=pos, stream_fam=fam, stream_lastpos=int(n == len(ts) - 1),
           stream_lastop=int(n == len(ts) - 1))
        ev(t + ADDR_LEAD, stream_addr=sbase + i)
    tr = max(ts) + ADDR_LEAD + 30
    ev(tr, retire_mask=1)
    ev(tr + 4, phase_end=1)
    tt = sorted(rows)
    assert len(tt) <= 4096
    packed = [(t << 75) | action_word(rows[t], action_bits=75) for t in tt]
    # is_d
    off_load = OFF - 1 if mutant == 'offm1' else OFF
    iss = {T_OFFCFG: isd(off_we=1, off=off_load), GW_IT: isd(gw=1, gw_fam=fam, gw_par=0),
           TS - 20: isd(prime=1, base=0, length=len(tt)), TS: isd(start=1, base=0, length=len(tt)),
           TS + GO_LAT + a: isd(go=1, ph=ph, np=0)}
    its = sorted(iss)
    for i in its:                                 # delay-line occupancy (words in flight OFF + 2 edges)
        assert len([j for j in its if j <= i < j + OFF + 2]) <= ND
    # gathers: every beat of the x vector (64 elements), 3 sources one beat / edge each, ring order of the slice
    nbeat = -(-K // 64)
    arr = []
    ring = ring or os.environ.get('OT_XS_RING_SCHEDULE') or None
    if ring:
        arr = [[t, src, fam, g] for t, src, g in ring_arrivals(ring, slc, nbeat)]
    else:
        for src, li in enumerate(ring_order(nbeat, slc)):
            for n, g in enumerate(li):
                arr.append([GA0 + n + (0 if src == 0 else 1), src, fam, g])
    ctl = lambda t: TS + GO_LAT + t + OFF + XS_LAG          # noqa: E731  controller capture edge of row t
    head = {}                                     # beat -> first stream-head edge reading it
    for t, (i, _) in zip(ts, seq):
        for g in beats_of(words[i], fam):
            head.setdefault(g, ctl(t) + 6)
    if mutant == 'late':                          # the beat read first arrives one edge after its stream head
        g0 = min(head, key=lambda g: head[g])
        for x in arr:
            if x[3] == g0:
                x[0] = head[g0] + 1
    slack = min(head[g] - it for it, _, _, g in arr if g in head)
    if ring and mutant != 'late' and slack < 0:
        raise ValueError(f'ring schedule {ring}: slice {slc} reads a beat {-slack} edges before it arrives; start the calendar later')
    D = ctl(tc) + CTL_TO_CC - CFG_WORD
    stalls = offs[-1] - (GO_TO_BEAT + nb - 1)
    return dict(rows=rows, packed=packed, iss=iss, arr=arr, D=D, ts=ts, seq=seq, tg=tg, tc=tc,
                go_command_lead_edges=q_command_lead(fam, q_go_lead), nbeat_x=nbeat, slack=slack,
                stall_edges=stalls, off_load=off_load, fam=fam, K=K, nb=nb, sbase=sbase, cal_rows=len(tt),
                end_iter=ctl(max(tt)) + 40)


def beats_of(w, fam):
    if not w & 1:
        return []
    if fam:
        out = []
        for k in range(4):
            if (w >> (4 + k)) & 1:
                u = (w >> (8 + 8 * k)) & 255
                out += [2 * u, 2 * u + 1]
        return out
    u, b, sv = (w >> 1) & 255, (w >> 9) & 7, (w >> 12) & 3
    return [((16 * u + 8 * h + b) >> 1) for h in (0, 1) if sv >> h & 1]


# ------------------------------------------------------------------------------------------------ phase pipeline
# S81-RATEFIX (10-19): the field phases of one op as ONE calendar segment, phases overlapped the way an accelerator
# streams weights (double-buffered configuration: phase i+1 is accepted and configured while phase i streams).
# compile_phase gives every phase its own segment (prime / start / ... / retire + 30 / phase_end) and one tag, so
# consecutive phases serialise on the whole segment: the measured fullsix minimum is 224 edges a phase for a 64-word
# stream (TOKSIM-S81/FIELD sweep, 223 fails: GO on the live tag 0).  Here:
#   * phase i launches at tg0 + i * period; its stream rows keep compile_phase's offsets from its launch (so every
#     element / frame / return-plan edge of the phase moves by exactly i * period -- the plan stays valid);
#   * tags alternate between 0 and 2 (tag[0] = 0 keeps the x-buffer parity spar = tag[0] ^ pos[0] = 0: the retained x);
#     the q element's own op tag is the cfg7 sequencer's go count, independent of these;
#   * cfg row = launch - cfg_lead, accept row = cfg row - acc_gap, retire = last stream row + ADDR_LEAD + retire_gap;
#   * one phase_end, on the last row (the reader's END ends the segment).
# Element constraints the period / cfg_lead must satisfy (measured on the fullsix P224 trace, Q_LIFETIME of all 54
# q elements; element edge = calendar row + 1472 for both cfg and go):  walk = go + 1 .. go + 64/66;  the
# configuration load (26 words) must start after the bank it writes (phase i-1's) drained: walk end + DRAIN (127);
# swap needs the load finished and walking low; go >= swap + 22 (replay 17 + RT + QM5 stage).  Hence
#   period >= 88 (replay) and 2 * period >= 195 + cfg_lead   ->   period >= 122 at DRAIN 127 and cfg_lead 48;
# a bound die needs cfg_lead >= CFG_TO_GO_MIN (52)   ->   period >= 124.
def compile_pipeline(P, S, phases, slc, period, cfg_lead=CFG_TO_GO_MIN, acc_gap=10, retire_gap=6, tags=(0, 2), bf_hold=None, q_go_lead=0):
    from pq_calendar import action_word
    rows = {}

    def ev(t, **f):
        r = rows.setdefault(t, {})
        for k, v in f.items():
            assert k not in r or r[k] == v, (t, k, r.get(k), v)
            r[k] = v
    per = []
    tg0 = None
    for n, ph in enumerate(phases):
        c = compile_phase(P, S, ph, slc, bf_hold=bf_hold)
        if tg0 is None:
            tg0 = c['tg']
        sh = tg0 + n * period - c['tg']                 # phase n's rows move by sh (its launch -> tg0 + n * period)
        tag = tags[n % len(tags)]
        assert tag & 1 == 0, 'x parity: tag[0] must be 0 for the retained x (spar = tag[0] ^ pos[0])'
        tg = c['tg'] + sh
        tc = tg - cfg_lead - q_command_lead(c['fam'], q_go_lead)
        ta = tc - acc_gap
        assert ta >= 0, ('accept before the segment start', n, ta)
        ev(ta, accept_tag=tag)
        ev(tc, cfg=1, cfg_tag=tag)
        ev(tg - q_command_lead(c['fam'], q_go_lead), launch=1, launch_tag=tag)
        ts = [t + sh for t in c['ts']]
        for i, (t, (wi, pos)) in enumerate(zip(ts, c['seq'])):
            ev(t, stream_req=1, stream_tag=tag, stream_pos=pos, stream_fam=c['fam'],
               stream_lastpos=int(i == len(ts) - 1), stream_lastop=int(i == len(ts) - 1))
            ev(t + ADDR_LEAD, stream_addr=c['sbase'] + wi)
        tr = max(ts) + ADDR_LEAD + retire_gap
        ev(tr, retire_mask=1 << tag)
        per.append(dict(phase=ph, tag=tag, accept=ta, cfg=tc, launch=tg, stream=[ts[0], ts[-1]], retire=tr,
                        nb=c['nb'], stall_edges=c['stall_edges'], D=c['D'], shift=sh))
    for n in range(2, len(per)):                         # tag reuse: retire of n-2 strictly before accept of n
        assert per[n - 2]['retire'] < per[n]['accept'], ('tag reused while live', n, per[n - 2]['retire'], per[n]['accept'])
    for n in range(1, len(per)):                         # streams never overlap (one stream word an edge)
        assert per[n - 1]['stream'][1] + ADDR_LEAD < per[n]['stream'][0], ('stream overlap', n)
    tend = max(rows) + 4
    ev(tend, phase_end=1)
    tt = sorted(rows)
    assert len(tt) <= 4096 and tt[-1] < (1 << 24)
    packed = [(t << 75) | action_word(rows[t], action_bits=75) for t in tt]
    # is_d: offset load, ONE prime / start, one GO per phase captured with its accept row
    iss = {T_OFFCFG: isd(off_we=1, off=OFF), TS - 20: isd(prime=1, base=0, length=len(tt)),
           TS: isd(start=1, base=0, length=len(tt))}
    for p in per:
        assert TS + GO_LAT + p['accept'] not in iss
        iss[TS + GO_LAT + p['accept']] = isd(go=1, ph=p['phase'], np=0)
    its = sorted(iss)
    for i in its:
        assert len([j for j in its if j <= i < j + OFF + 2]) <= ND
    ctl = lambda t: TS + GO_LAT + t + OFF + XS_LAG          # noqa: E731
    return dict(rows=rows, packed=packed, iss=iss, phases=per, cal_rows=len(tt), period=period, cfg_lead=cfg_lead,
                acc_gap=acc_gap, retire_gap=retire_gap, tags=list(tags), end_iter=ctl(tend) + 40)


# ------------------------------------------------------------------------------------------------ tag remap
def remap_tags(vec, out, meta):
    """rewrite the phase's row tags in the frame cfg ROM images: phase-local r -> the rank-local row (meta row_index
    via the rows' out_index / src); returns {r: tag}"""
    from field_cfg7_image import encode_bank, decode_bank
    ph = meta['field_phase']
    tmap = {}
    for r, v in meta['rows'].items():
        tmap[int(r)] = int(v.get('cap_tag', v['src'][1]))   # FMat src = (matrix, rank-local row); GU_MERGE: cap tag
    assert len(set(tmap.values())) == len(tmap) and max(tmap.values()) < (1 << 14)
    banks = {}
    for f in sorted(Path(out).glob('f_c*_[0-6].viamap.hex')):
        k, jb = re.match(r'f_c(\d+)_(\d)\.viamap', f.name).groups()
        banks.setdefault(int(k), {})[int(jb)] = f
    nfix = 0
    for k, bk in banks.items():
        dec = {jb: decode_bank([int(l, 16) for l in bk[jb].read_text().split()]) for jb in bk}
        for w_ in list(range(8)) + list(range(17, 25)):
            jb, row = w_ % 7, 4 * ph + w_ // 7
            v = dec[jb][row]
            if v == 0:
                continue
            t = v & 0xFFFF
            if t & 0x8000:                           # SENT (padding row of an odd super row)
                continue
            assert t in tmap, (k, w_, t)
            dec[jb][row] = (v & ~0xFFFF) | tmap[t]
            nfix += 1
        for jb in bk:
            assert all(x < (1 << 48) for x in dec[jb])
            bk[jb].write_text(''.join(f'{w:0144x}\n' for w in encode_bank(dec[jb])))
    return tmap, nfix


# ------------------------------------------------------------------------------------------------ gen / check
def viamap_of(words):
    from pq_calendar import viamap
    return viamap(words + [0] * (4096 - len(words)))


def cmd_gen(a):
    vec, out = Path(a.vec), Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(vec, out)
    meta = json.loads((vec / 'meta.json').read_text())
    P = [int(v, 16) for v in (vec / 'spine_phase.hex').read_text().split()]
    S = [int(v, 16) for v in (vec / 'spine_stream.hex').read_text().split()]
    ph = meta['field_phase']
    c = compile_phase(P, S, ph, meta['slice_index'], a.mutant, ring=a.ring)
    (out / 'pq_calendar_action.viamap.hex').write_text(viamap_of([w & ((1 << 72) - 1) for w in c['packed']]))
    (out / 'pq_calendar_time.viamap.hex').write_text(viamap_of([w >> 72 for w in c['packed']]))
    (out / 'xs_is.hex').write_text(''.join(f'@{it:x}\n{(1 << 160) | w:041x}\n' for it, w in sorted(c['iss'].items())))
    g = {}
    for it, src, fam, beat in c['arr']:
        v = g.get(it, 0)
        assert not (v >> src) & 1, ('two beats on one source edge', it, src)
        g[it] = v | (1 << src) | (fam << (3 + src)) | (beat << (6 + 7 * src))
    (out / 'xs_g.hex').write_text(''.join(f'@{it:x}\n{v:07x}\n' for it, v in sorted(g.items())))
    tmap = None
    if a.tags == 'rank':
        tmap, nfix = remap_tags(vec, out, meta)
        meta['rows'] = {str(tmap[int(r)]): v for r, v in meta['rows'].items()}
        from static_return_calendar import _f, _mk, norm
        ret = []
        for e, t, d, er in meta['plan']['ret']:
            row19, lo, k, n = _f(norm(t))
            pos, hi, row = row19 >> 16, (row19 >> 14) & 3, row19 & 0x3FFF
            ret.append([e, _mk((pos << 16) | (hi << 14) | tmap[row], lo, k, n), d, er])
        meta['plan']['ret'] = ret
        assert [w[0] for w in ret] == [w[0] for w in json.loads((vec / 'meta.json').read_text())['plan']['ret']]
        meta['tag_remap'] = dict(map={str(k): v for k, v in tmap.items()}, cfg_words_rewritten=nfix)
    D = c['D'] + a.stream_lag                            # a streamer whose outputs are N edges later moves D by N
    meta['spine_meta'] = 'meta_spine.json'
    meta['plan']['ret'] = [[w[0] + D] + list(w[1:]) for w in meta['plan']['ret']]
    T = max(w[0] for w in meta['plan']['ret']) + 600
    meta['cycles'] = T
    meta['xs'] = dict(D=D, off=OFF, off_load=c['off_load'], ts=TS, mutant=a.mutant, tags=a.tags, cal_rows=c['cal_rows'],
                      stall_edges=c['stall_edges'], gather_slack=c['slack'], nbeat_x=c['nbeat_x'], fam=c['fam'],
                      K=c['K'], nbeat_stream=c['nb'], sbase=c['sbase'], end_iter=c['end_iter'],
                      launch_row=c['tg'], cfg_row=c['tc'], stream_rows=[c['ts'][0], c['ts'][-1]],
                      is_d={str(k): f'{v:040x}' for k, v in sorted(c['iss'].items())},
                      calendar='pq_calendar_action/time.viamap.hex (75-b action ABI, tools/s81_static_control/pq_calendar)')
    shutil.copy(vec / 'meta.json', out / 'meta_spine.json')
    (out / 'meta.json').write_text(json.dumps(meta, indent=1) + '\n')
    # the TB cycles counted after the bench go (edge 63)
    (out / 'ARGS').write_text(f'+OT_ROM_DIR={out.resolve()} +T={T - P0 - 1} +K={meta["K"]} +OPS={meta["nrows"]} '
                              f'+PH={ph} +D={D}\n')
    print(f'XS_CAL_GEN {out.name} phase {ph} K {c["K"]} fam {c["fam"]} rows {c["cal_rows"]} D {D} stalls '
          f'{c["stall_edges"]} slack {c["slack"]} mutant {a.mutant} tags {a.tags}')
    return 0


def cmd_check(a):
    d = Path(a.dir)
    meta = json.loads((d / 'meta.json').read_text())
    log = Path(a.log).read_text()
    errs, summ = LX.check_words(meta, log)
    m = re.search(r'^XSL_LOCKSTEP (.*)$', log, re.M)
    lk = dict(re.findall(r'(\w+)=(-?\d+)', m.group(1))) if m else {}
    if not m:
        errs.append('NO_LOCKSTEP')
    else:
        lk = {k: int(v) for k, v in lk.items()}
        if lk.get('mismatch', 1) or lk.get('valid_ref', 0) == 0 or lk.get('valid_ref') != lk.get('valid_xs'):
            errs.append(f'LOCKSTEP {m.group(1)}')
        if lk.get('xs_fault_at', -1) >= 0:
            errs.append(f'XS_FAULT at {lk["xs_fault_at"]}')
    errs += re.findall(r'^XSL_MISMATCH .*$', log, re.M)[:4]
    ok = not errs
    chk = dict(summary=summ, lockstep=lk, errors=errs[:200], xs=meta['xs'], op=meta['op'], field_phase=meta['field_phase'],
               pass_=ok)
    (d / 'check.json').write_text(json.dumps(chk, indent=1) + '\n')
    for e in errs[:8]:
        print(e)
    print(f'XS_CAL_CHECK {"PASS" if ok else "FAIL"} {d.name} {meta["op"]} phase {meta["field_phase"]} '
          f'mutant={meta["xs"]["mutant"]} tags={meta["xs"]["tags"]} D={meta["xs"]["D"]} words={summ["words"]} '
          f'lockstep={lk} errors={len(errs)}')
    return 0 if ok else 1


def cmd_collect(a):
    res = ROOT / a.res
    res.mkdir(parents=True, exist_ok=True)
    out = Path(a.out)
    for f in ('sources.sha256', 'verilator.version'):
        if (out / f).exists():
            shutil.copy(out / f, res / f)
    runs = []
    for vd in a.dir:
        vd = Path(vd)
        n = vd.name
        log = out / f'run_{n}.log'
        rc = cmd_check(argparse.Namespace(dir=str(vd), log=str(log)))
        chk = json.loads((vd / 'check.json').read_text())
        lines = log.read_text().splitlines()
        wit = res / f'run_{n}.log'
        wit.write_text('\n'.join([l for l in lines if l.startswith(('RET ', 'FAULT', 'XSL_', 'XO_MISMATCH'))][:240]
                                 + lines[-4:] + [f'CHECK {e}' for e in chk['errors'][:20]]
                                 + [f'XS_CAL_CHECK {"PASS" if rc == 0 else "FAIL"} {n}']) + '\n')
        meta = json.loads((vd / 'meta.json').read_text())
        (res / f'meta_{n}.json').write_text(json.dumps({k: v for k, v in meta.items() if k not in ('plan', 'rows')},
                                                       indent=1) + '\n')
        (res / f'check_{n}.json').write_text(json.dumps(chk, indent=1) + '\n')
        for f in ('pq_calendar_action.viamap.hex', 'pq_calendar_time.viamap.hex', 'xs_is.hex', 'xs_g.hex'):
            if not meta['xs']['mutant']:
                shutil.copy(vd / f, res / f'{n}_{f}')
        runs.append(dict(name=n, op=meta['op'], field_phase=meta['field_phase'], mutant=meta['xs']['mutant'],
                         rtl_mutant=a.rtl_mutant.get(n), tags=meta['xs']['tags'], D=meta['xs']['D'],
                         stall_edges=meta['xs']['stall_edges'], pass_=rc == 0, words=chk['summary']['words'],
                         lockstep=chk['lockstep'], first_errors=chk['errors'][:3], witness=str(wit.relative_to(ROOT))))
    for r in runs:
        r['pass'] = r.pop('pass_')
    base = [r for r in runs if not r['mutant'] and not r['rtl_mutant']]
    muts = [r for r in runs if r['mutant'] or r['rtl_mutant']]
    rec = dict(schema='opentallas.s81_dv.bench_xs_slice.v1', bench='tools/s81_dv/layer_prog/xs/xs_slice_bench.sh',
               tb='rtl/dsrom_sys/s81_dv/frame/test/tb_s81dv_frame_xs.sv', compiler='tools/s81_dv/layer_prog/xs_calendar.py',
               host=a.host, runs=runs, base_pass=bool(base) and all(r['pass'] for r in base),
               mutants_fail=bool(muts) and all(not r['pass'] for r in muts))
    rec['pass'] = rec['base_pass'] and rec['mutants_fail']
    (res / 'check.json').write_text(json.dumps(rec, indent=1) + '\n')
    print(f'XS_CAL_COLLECT pass={rec["pass"]} base={[(r["name"], r["pass"]) for r in base]} '
          f'mutants={[(r["name"], r["pass"]) for r in muts]}')
    return 0 if rec['pass'] else 1


# ------------------------------------------------------------------------------------------------ capture root cfg_d
def cap_word(c):
    return (c['obase'] | c['ops'] << 12 | c['np'] << 24 | c['fmt'] << 27 | c['rbase'] << 29 | c['rcnt'] << 45 |
            c['rsplit'] << 56 | c['lo32'] << 72 | c['hi32'] << 73)


def cap_emit(XP, fx, ops, final_ffn=False, *, capture_only=False):
    """per slice and die-wide phase: cfg_d (rbase = the slice's first row of the op, rcnt = its share, fmt from the op's
    output format) + the frame tag map (phase-local r -> capture-root tag); validated through cap_model.decode: every
    row of the slice decodes in range to a distinct (leaf, word), no other slice's row decodes in range.  A GU_MERGE
    matrix (xs_place.merged_cap) carries its own tags / range (gate and up are two disjoint row runs of a slice).
    Returns (record, {(matrix base, gate|up|row, row): (slice, leaf, word)}, pairing-slot collisions)."""
    if capture_only and not final_ffn:
        raise ValueError('capture-only requires explicit final-FFN placement')
    from cap_model import decode
    seq = XP.phase_list(fx, ops)
    groups = {op: XP.op_groups(fx, op) for op in ops}
    obase = {}
    nxt = 0
    rec = dict(schema='opentallas.s81_dv.xs_cap_cfg.v1', fixtures=str(fx.d), gu_merge=XP.GU_MERGE,
               rule='frame row tag = rank-local row (GU_MERGE: xs_place.merged_cap tag); cap rbase = slice first tag, '
                    'rcnt = slice tag range', phases=[])
    bad, amap, slotc = 0, {}, []
    for k, (op, gi, ch, nseg, R) in enumerate(seq, start=1):       # field phase 0 = a_proj (lower_xs)
        grp = groups[op][gi]
        key = (op, grp['mat'])
        ctag = grp.get('cap_tags')
        tag = (lambda i: ctag[i]) if ctag else (lambda i: grp['rows'][i])   # noqa: E731
        per_slice = [sorted(i for fr in grp['groups'][g] for i in fr) for g in range(XP.NSLICE)]
        span = max(len(s) for s in per_slice)
        if key not in obase:                      # slice vp store: one 64-row-aligned region per matrix (allocation)
            if final_ffn and op == 'ffn.down':
                # cap addresses WORDS, while final_ffn allocates four-word ROWS.
                from layer_prog.final_ffn import CAPTURE, expert_slot, source_spans, capture_spans
                slot = expert_slot(grp['expert'], fx.meta['experts'])
                (capture_spans if capture_only else source_spans)(per_slice)
                if grp['out'] != 'bf16':
                    raise ValueError('final FFN requires actual output-sharded BF16 down capture')
                obase[key] = 4 * (CAPTURE + 16 * slot)
                nxt += 64 * -(-span // 320)  # preserve every other matrix's canonical allocation
            else:
                obase[key] = nxt
                nxt += grp['cap_alloc'] if ctag else 64 * -(-span // 320)
        slices = []
        for g in range(XP.NSLICE):
            rows = [tag(i) for i in per_slice[g]]
            if not rows:
                continue
            if ctag:
                rb, rc = grp['cap_range'][g]
                assert all(rb <= t < rb + rc for t in rows), ('merged tag outside the slice range', op, g)
            else:
                assert rows == list(range(rows[0], rows[0] + len(rows))), ('slice share not contiguous', op, g)
                rb, rc = rows[0], len(rows)
            fmt = 1 if grp['out'] == 'fp32' else 2
            cfg = dict(obase=obase[key] & 0xFFF, ops=0, np=0, fmt=fmt, rbase=rb, rcnt=rc, rsplit=0, lo32=0, hi32=0)
            tags = {}
            for f in range(len(grp['groups'][g])):   # S81-RATE3: the slice's physical frames (xs_topo)
                sel = XP.TP.chunk(grp, grp['groups'][g][f], ch, R)
                tags[f] = [tag(i) for i in sel]
                for i in sel:
                    r = grp['rows'][i]
                    if ctag:
                        nff = len(grp['rows']) // 2
                        kk = (grp['mat'][:-4], 'gate' if r < nff else 'up', r % nff)
                    elif grp['mat'].endswith(('.w1', '.w3')):
                        kk = (grp['mat'][:-3], 'gate' if grp['mat'].endswith('.w1') else 'up', r)
                    else:
                        kk = (grp['mat'], 'row', r)
                    b, leaf, port, addr, _ = decode(tag(i) << 13, 0, cfg)
                    amap[kk] = (g, leaf, addr)
            seen = set()
            for f, ts in tags.items():
                for t in ts:
                    b, leaf, port, addr, _ = decode(t << 13, 0, cfg)
                    if b or (leaf, addr) in seen:
                        bad += 1
                    seen.add((leaf, addr))
            sl_ = [t & 63 for ts in tags.values() for t in ts]       # cap pairing store slot (row + 8 pos) mod 64
            if len(sl_) != len(set(sl_)):
                slotc.append(dict(phase=k, op=op, mat=grp['mat'], slice_index=g, rows=len(sl_), slots=len(set(sl_))))
            for g2 in range(XP.NSLICE):           # rows of other slices must fault (F9), never alias
                if g2 != g and per_slice[g2]:
                    for i in per_slice[g2]:
                        if not decode(tag(i) << 13, 0, cfg)[0]:
                            bad += 1
            slices.append(dict(slice_index=g, cfg=cfg, cfg_d=f'{cap_word(cfg):040x}', frame_tags=tags))
        rec['phases'].append(dict(phase=k, op=op, mat=grp['mat'], chunk=ch, rows_per_phase=R, slices=slices))
    rec['faults'] = bad
    rec['vp_rows_used'] = nxt
    if final_ffn:
        rec['final_ffn_placement'] = dict(capture_rows=[128,240],assembled_rows=[320,432],combined_rows=[448,464],
                                         admitted=False,requires='dead VPX lease + real RD/allgather reservations')
    if capture_only:
        rec['capture_only'] = dict(enabled=True, native_RD_layout_admitted=False,
                                   mission_epoch=None, selected_native_timing_qualified=False,
                                   row_leases_qualified=False)
        rec['final_ffn_placement']['requires'] += '; current partial native RD bursts remain unadmitted'
    return rec, amap, slotc


def cmd_cap(a):
    """cap_emit for a layer (+ with GU_MERGE: the consumer-layout check against the two-matrix reference)"""
    import xs_place as XP
    bound_dir = getattr(a, 'bound_data', None)
    bound_manifest = getattr(a, 'bound_data_manifest', None)
    if bool(bound_dir) != bool(bound_manifest):
        raise ValueError('CAP requires both bound-data and bound-data-manifest')
    bind = None
    if XP.TP.ENABLED:          # S81-ROMOPT-A: the physical frames per slice come from the die (xs_topo)
        if not a.die_src:
            raise SystemExit('OT_XS_TOPO=1 needs --die-src (physical frames per slice)')
        import dv_layer_compile as C
        if bound_dir:
            from layer_prog import bound_data as BD
            bind = BD.load_bind(bound_dir, bound_manifest, C.ROOT)
            C.Die(C.die_tree(None, a.die_src), netlist=bind['netlist_path'],
                  netlist_sha=bind['netlist_sha256'], bound_rtl=Path(bind['bound']) / 'rtl')
        else:
            C.Die(C.die_tree(None, a.die_src))
    elif bound_dir:
        raise ValueError('bound CAP source needs the physical-frame topology enabled')
    fx = XP.Fix(a.fixtures)
    ops = getattr(a, 'op', None) or XP.XS_OPS[a.layer]
    if any(op not in XP.XS_OPS[a.layer] for op in ops):
        raise ValueError('CAP op is outside the selected layer field')
    ff = getattr(a, 'final_ffn_placement', False)
    rec, amap, slotc = cap_emit(XP, fx, ops, ff, capture_only=getattr(a, 'capture_only', False))
    rec['layer'] = a.layer
    if bind is not None:
        rec['bound_source'] = dict(manifest=str(bound_manifest),
                                   netlist_sha256=bind['netlist_sha256'],
                                   mission_epoch=None)
    rec['topo'] = XP.TP.describe()
    import xs_flags as XO
    rec['env'] = XO.describe()
    rec['pairing_slot_collisions'] = slotc
    bad = rec['faults']
    gu_ops = any(op in ('ffn.experts_gu', 'ffn.shared_gu') for op in ops)
    if XP.GU_PROP and gu_ops:     # DRIVE-S81-GUPROP: SW row-pair capture layout; the consumer check is the gather map (gu_gather)
        import gu_gather as GG
        gg = GG.check(amap, fx.meta['experts'])[0]
        gsl = [c for c in slotc if c['op'] in ('ffn.experts_gu', 'ffn.shared_gu')]
        rec['gu_gather_check'] = dict(gg, gu_slot_collisions=len(gsl), PASS=gg['PASS'] and not gsl)
        bad += 0 if rec['gu_gather_check']['PASS'] else 1
        print('XS_CAP_GU_GATHER', json.dumps({k: v for k, v in rec['gu_gather_check'].items() if k != 'refusals_first'}))
    elif XP.GU_MERGE and gu_ops:
        XP.GU_MERGE = False
        try:
            _r0, ref, _s0 = cap_emit(XP, fx, ops, ff, capture_only=getattr(a, 'capture_only', False))
        finally:
            XP.GU_MERGE = True
        diff = sorted(k for k in set(ref) | set(amap) if ref.get(k) != amap.get(k))
        gsl = [c for c in slotc if c['op'] in ('ffn.experts_gu', 'ffn.shared_gu')]
        ref_sl = [c for c in _s0 if c['op'] in ('ffn.experts_gu', 'ffn.shared_gu')]
        rec['merged_layout_check'] = dict(rows=len(amap), reference_rows=len(ref), differing=len(diff),
                                          first_differing=[list(map(str, d)) for d in diff[:5]],
                                          gu_slot_collisions=len(gsl), reference_gu_slot_collisions=len(ref_sl),
                                          vp_rows_used=rec['vp_rows_used'], reference_vp_rows_used=_r0['vp_rows_used'],
                                          PASS=not diff and not gsl and rec['vp_rows_used'] == _r0['vp_rows_used'])
        bad += 0 if rec['merged_layout_check']['PASS'] else 1
        print('XS_CAP_MERGED_LAYOUT', json.dumps({k: v for k, v in rec['merged_layout_check'].items()
                                                   if k != 'first_differing'}), diff[:3])
    image_dir = getattr(a, 'capture_image_dir', None)
    phase_calendar = getattr(a, 'phase_calendar', None)
    if bool(image_dir) != bool(phase_calendar):
        raise ValueError('capture images require the matching emitted phase calendar')
    if image_dir:
        if not getattr(a, 'capture_only', False) or bad:
            raise ValueError('capture images require passing explicit capture-only mode')
        from capture_payload_images import write_images
        image_manifest = write_images(rec, json.loads(Path(phase_calendar).read_text()), image_dir)
        rec['payload_images'] = dict(path=str(image_dir), status=image_manifest['status'],
                                     issue_epoch=None, install_admitted=False)
    Path(a.out).write_text(json.dumps(rec, indent=1) + '\n')
    print(f'XS_CAP {a.layer} phases {len(rec["phases"])} slices/phase <= {XP.NSLICE} faults {rec["faults"]} '
          f'vp rows {rec["vp_rows_used"]} slot collisions {len(slotc)} gu_merge {XP.GU_MERGE}')
    return 0 if bad == 0 else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    g = sp.add_parser('gen')
    g.add_argument('--vec', required=True)
    g.add_argument('--out', required=True)
    g.add_argument('--mutant', choices=('shift', 'nostall', 'offm1', 'late'), default=None)
    g.add_argument('--tags', choices=('phase', 'rank'), default='phase')
    g.add_argument('--ring', default=None, help='compiled ring schedule (tools/s81_slice/ring_schedule.py --out): real gather arrivals')
    g.add_argument('--stream-lag', type=int, default=0,
                   help='extra output edges of the selected streamer leaf (xs4: 1; xs4 + OT_S81SL_XS4_RDQ: 3)')
    c = sp.add_parser('check')
    c.add_argument('--dir', required=True)
    c.add_argument('--log', required=True)
    k = sp.add_parser('collect')
    k.add_argument('--out', required=True)
    k.add_argument('--res', required=True)
    k.add_argument('--host', default=None)
    k.add_argument('--rtl-mutant', type=json.loads, default={}, help='JSON {vec name: rtl mutant define}')
    k.add_argument('dir', nargs='+')
    p = sp.add_parser('cap')
    p.add_argument('--out', required=True)
    p.add_argument('--fixtures', default=str(LX.FIX))
    p.add_argument('--layer', default='L0')
    p.add_argument('--die-src', default=None, help='die tree (physical frames per slice; needed with OT_XS_TOPO=1)')
    p.add_argument('--bound-data', default=None, help='strict current bind output for selected physical topology')
    p.add_argument('--bound-data-manifest', default=None, help='matching as-built manifest of the strict bind')
    p.add_argument('--op', action='append', default=None, help='restrict CAP emission to this selected-layer op (repeatable)')
    p.add_argument('--capture-image-dir', default=None,
                   help='emit loadable CAP160/XRtarget3 payload186/line1104 hex; no mission issue dates')
    p.add_argument('--phase-calendar', default=None,
                   help='matching emitted per-op calendar supplies field phase IDs, never CAP issue dates')
    p.add_argument('--capture-only', action='store_true',
                   help='with --final-ffn-placement: emit arbitrary contiguous CAP ownership only; native RD/leases remain unadmitted')
    p.add_argument('--final-ffn-placement', action='store_true', help='opt-in actual VS13 capture rows; requires VPX lifetime proof')
    a = ap.parse_args(argv)
    return {'gen': cmd_gen, 'check': cmd_check, 'collect': cmd_collect, 'cap': cmd_cap}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
