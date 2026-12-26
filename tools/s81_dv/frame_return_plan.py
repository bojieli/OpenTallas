#!/usr/bin/env python3
"""S81-DV frame return plan (lane S81U-3F2, decision D2, 2026-10-17): the compiler's static return calendar of one frame.

The frame's return tree (dsfd_node_* = ot_s81_retn_static WIN 2 RST 1, fixed-slot sibling window, no arbitration) needs
the compiler to place rows so that every node sees at most one UNMERGED word per edge (F1), one merge issue per edge
(F2) and unique siblings (F3).  This tool is that compiler step for one frame master:

  TOPOLOGY   extracted from the frame wrapper itself (tools/s81_dv/frame_wrap.py build, r1 skew stage included): every
             node's a / b child (element row word, BF column word or child node) and the register stages on the link
             (relays, qbank, rstg) -- so the calendar is the netlist, not a drawing.
  EMISSION   when an element puts a row word on pv (the static element timing the compiler owns):
               E(pair, class) = beat(class) + ELEM_LAT + off(pair)
             beat(class) = index in the phase stream of the LAST beat that carries a unit of the element's segment class
             (the image writer's own stream, tools/v41_die_images_w17w10.add_phase); off(pair) = the x / go station
             skew of the pair inside the frame; ELEM_LAT and off are measured on the bound element (single-element
             frame bench, PV trace) and recorded in EMISSION below.  Both rows of a super row leave on that edge
             (NB 2); the r1 skew relay makes r1 reach the leaf one edge later.  Scope: ONE segment class (one hw slot)
             per element per phase -- the cadence of several slots in one element is not modelled (legaliser refuses).
  CALENDAR   tools/s81/static_return_calendar.node (the RTL's fixed-slot rule, cycle for cycle) composed bottom-up;
             root words land on the frame ret port CF edges after the root link (dsfd_cfifo_crs ri -> rd).
  LEGALISE   K-split rows -> pairs: every super row's nseg segments go to nseg elements (one each); the search picks the
             element groups, the segment order inside a group and the row order so the calendar has no F1 / F2 / F3
             fault, maximising in-tree merges (fewest root words).  The result is schedule data: plan JSON with the
             placement (pair, super row, segment), every node's merges / forwards / exit edges, and the predicted
             frame ret words (edge, tag, value) the bench must reproduce exactly.

    frame_return_plan.py topo --master col_h9 [--write]             print (and record) the topology (links, skew)
    frame_return_plan.py plan --master col_h9 --K 2048 --nseg 2 --rows 24 --out plan.json [--seed S]
"""
from __future__ import annotations

import argparse
import collections
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
sys.path.insert(0, str(ROOT / 'tools/s81'))
sys.path.insert(0, str(ROOT / 'tools/s81_dv'))
import static_return_calendar as C  # noqa: E402
import station_depth as SD  # noqa: E402  S81-FRAME-FIX-1: station register depth from the bound RTL

SCHEMA = 'opentallas.s81_dv.frame_return_plan.v1'
WIN, RST = 2, 1                   # dsfd_node_* (ot_s81_retn_static #(.WIN(2), .RST(1)))
CF = 2                            # dsfd_cfifo_crs: root word on ri at edge n -> frame ret (rd) at n + 2 (measured)
# LANDFIX-SQ/F (10-18): column FIFO x ingress.  The emission constants (EMISSION e0 / off) were measured on dsfd_cfifo_crs,
# whose x word reaches the column registers (xa / xb / cc / x2) X_CRS edges after the frame x pins (marker-sampled read
# epoch).  dsfd_cfifo_crs4 (the _l4 frames) lands every x lane in an ot_s81_land ring read E edges after the source's
# hop-0 gate opens (contract L3/L4: E = K + R0 - G, G = R0 -> E = K = the lane strap lk), i.e. X_CRS4(E) = E + 1 edges
# from the gate-relative launch.  Every frame-internal event (cfg / go / x beats ride the same lanes) therefore moves by
# X_CRS4(E) - X_CRS = E - 6 edges: E = 2 -> 4 edges earlier (measured, frame bench L4 LK 2, b1 10-18).
X_CRS = 7
# x minus go/cfg (registers) at a ROM element's pins for which the element computes the right values and its partials move
# with x alone.  Simulated 2026-12-26 on the committed col_h9 and col_h10 frames with the die's x rate and sequencers, every
# ROM element holding a first, a middle and a last segment and four rows in one phase, col_h9 also with phases 142 edges apart:
# -1, 0, +1, +2, +3 exact.  At -2 and -3 the first x beat has passed before the walker looks for it: the first segment of
# every row is lost, following phases go wrong, and the element itself reports nothing.
X_MINUS_GO = (-1, 3)


def station_x_edges(schedule, station):
    """registers added on x at one ROM element: the date of its partials.  The element waits for the x word its walker
    asks for, so go and cfg may arrive earlier or later within X_MINUS_GO without moving a partial.  All parts of the x
    word must arrive in one edge: the tag bits date the whole word, a part one edge off gives wrong values and no fault."""
    st = schedule['station_inputs'][station]
    assert st['all_x_inputs_equal_added_edges'], ('unaligned x calendar', station)
    add, = st['added_edges']
    ctl = sorted({c['added_edges'] for c in st['control'].values()})
    assert len(ctl) == 1, ('go and cfg of one station misaligned', station, ctl)
    frame = (schedule.get('bound_plan') or {}).get('frame_instance') or schedule.get('topology', {}).get('master')
    assert X_MINUS_GO[0] <= add - ctl[0] <= X_MINUS_GO[1], ('x against go/cfg outside the simulated range', frame, station,
                                                           add - ctl[0], X_MINUS_GO)
    return add


def x_shift(land_e):
    """edges the frame calendar moves when the column FIFO is dsfd_cfifo_crs4 with frame lane latency E (None: crs)"""
    return 0 if land_e is None else (land_e + 1) - X_CRS
OPTAG = 1                         # the PQ op tag of the bench's one op (row tag bits [15:14])
EMISSION = ROOT / 'results/arch/s81_dv_1016/frame/return_plan/emission.json'


def emission(master):
    """measured element emission constants (frame bench -DTB_PVTRACE, see the record's provenance):
    off[pair] = PV edge of pair - PV edge of pair 0 for the same single-element programme (x / go station skew);
    e0 = PV edge of beat 0's class on pair 0 in the bench programme (go at the bench's fixed edge + element latency)
    S81-FRAME-FIX-1 (11-11): off and e0 were measured 10-17 with 1-flop pass-through stations (record field
    station_depth_measured).  Every pair's emission moves by the register edges its x / go / cfg stations gained since,
    read from the bound RTL (station_shift): off'[pair] = off[pair] + shift[pair] (e0 is pair 0's, so pair 0's shift
    rides in off).  No constant: a station depth change in RTL moves the calendar here."""
    d = json.loads(EMISSION.read_text())
    m = d['masters'][master]
    sh = station_shift(master, d['station_depth_measured'])
    return {int(k): v + sh[int(k)] for k, v in m['off'].items()}, d['e0_bench']


_SHIFT = {}

INBAND_PINS = ('x', 'go', 'cfg_v')
# go_tag-to-go lead (edges) the element is proven for.  The element pin-registers go_tag beside go and cfg7_seq holds
# go_tag from the go edge to the next go (ot_s81_cfg7_seq.sv:271/309), so the sampled tag is the same for any lead below
# the go spacing; bench-proven at 1 (10-17 measurement), 2 (bound main RTL, frame_seq_gate) and 3 (frame_seq_gate
# --go-tag-lead3, S81-FRAME-FIX-1 11-11: 3-flop qbank_S, wq_b P128 / experts_gu P146 calendar + RET tag sequence equal to
# the lead-2 build, MUT_TAG caught).  A larger lead needs its own bench run.
GO_TAG_LEAD_MAX = 3


def schedule_paths(schedule):
    """per pair: in-band station path edges of x (one value over every xs_* bit), go, cfg_v and go_tag of a landed
    frame schedule (frame_schedule.py; path_edges = flat leg + cfg7_seq upstream chain)"""
    out = {}
    for e, st in schedule['station_inputs'].items():
        xs = {p['flat_link_edges'] for v in st['inputs'].values() for p in v['paths']}
        assert len(xs) == 1, ('unaligned in-band x paths', e, sorted(xs))
        c = st['control']
        assert all('path_edges' in c[k] for k in ('go', 'cfg_v')), ('schedule predates path_edges: re-extract', e)
        out[int(e[1:])] = dict(x=xs.pop(), go=c['go']['path_edges'], cfg_v=c['cfg_v']['path_edges'],
                               go_tag=c['go_tag']['path_edges'] if 'go_tag' in c else None)
    return out


def inband_shift(master, schedule):
    """S81-FRAME-FIX-1 11-11 (COORD item 3): the in-band station edges of a landed frame beyond what emission()
    already prices.  emission() = the 10-17 measurement (stations at station_depth_measured) + station_shift (depth
    changes since, read from RTL).  The reference = the measured frame's in-band paths at the measured depths
    (emission.json station_path_at_measure, extracted by frame_schedule.py under the measured-depth override), so
        extra[pair] = path(schedule) - path_at_measure - station_shift(pair)
    must agree over x / go / cfg_v (else the element sees a skewed go vs x: refused).  go_tag (cfg7_seq -> element,
    no qbank) is not delayed by an x/go station; its lead over go must stay within GO_TAG_LEAD_MAX (the proven
    element window) or the schedule is refused.  A schedule extracted before path_edges / at other station depths is
    refused (stale)."""
    import station_depth as SD
    assert schedule.get('station_depth') == SD.fingerprint(), 'landed schedule extracted at other station depths: re-extract'
    d = json.loads(EMISSION.read_text())
    ref = d['station_path_at_measure'][master]
    sh = station_shift(master, d['station_depth_measured'])
    got = schedule_paths(schedule)
    out = {}
    for pair, g in got.items():
        r = ref[str(pair)]
        ex = {k: g[k] - r[k] - sh[pair] for k in INBAND_PINS}
        assert len(set(ex.values())) == 1, ('in-band x/go/cfg skew', master, pair, ex)
        out[pair] = ex['x']
        if g['go_tag'] is not None:
            lead = g['go'] - g['go_tag']
            assert 0 < lead <= GO_TAG_LEAD_MAX, ('go_tag lead over go outside the proven window', master, pair, lead)
    return out


def station_shift(master, measured):
    """{pair: register edges the pair's element inputs (every xs_* bit, go, cfg_*) gained over the measured
    station depths}, traced on the frame wrapper (frame_wrap.build): x through qbank_S / relays / sstn_base566 xa-xb
    from the column FIFO, go / cfg through qbank_S, the cfg7 sequencer (lc) and the cc relay chain.  All inputs of one
    element must move by the same edges (otherwise the element's x / go alignment changed: refused, not priced)."""
    key = (master, json.dumps(measured, sort_keys=True), json.dumps(SD.fingerprint(), sort_keys=True))
    if key in _SHIFT:
        return _SHIFT[key]
    import frame_wrap as W
    import dsrom_s81_fulldie as F
    idx = W.rtl_index()
    pq = F._receipt_params(F.BOUND_VIEW_RECEIPTS['ot_v41_rom_elem_q_qxpq_w10'])
    insts, names, _, _, _ = W.build(master, idx, pq, False, r1_skew=True)
    drv = {}
    for it in insts:
        m_ = it['master']
        for p, v in it['conns'].items():
            d = ('output' if p in ('o', 'ck_o') else 'input') if m_ not in idx else W.port_dir(idx, m_, p)
            if d == 'output':
                for k, b in enumerate(v):
                    drv[b] = (it, p, k)

    def back(net):
        add, seq = 0, False
        while net in drv:
            it, p, k = drv[net]
            m_ = it['master']
            st = SD.step(m_, p)
            if st is None and m_.startswith('ot_s81_cfg7_seq') and not seq:
                net, seq = it['conns']['lc'][0], True       # go / cfg: the slot station's lc.go drives the sequencer
                continue
            if st is None:
                return add
            src, dep = st
            base = 'ot_s81_rly' if m_.startswith(('dsfd_rly', 'dsfd_dvrly')) else m_
            add += dep - measured[base][p]
            net = it['conns'][src][k]
        return add
    out = {}
    for it in insts:
        if it['master'] != 'ot_v41_rom_elem_q_qxpq_w10':
            continue
        adds = {back(b) for pin, v in it['conns'].items()
                if pin.startswith('xs_') or pin in ('go', 'cfg_v', 'cfg_a', 'cfg_d') for b in v}
        # go_tag leaves the sequencer straight to the element (no qbank_S): a level held between gos, not a timed
        # beat, so it is not part of the emission alignment (its go skew is reported by station_depth audit)
        nm = names[it['name']][2:]
        assert len(adds) == 1, ('station depth change moved x and go/cfg of an element differently', master, nm, adds)
        out[int(nm[1:])] = adds.pop()
    _SHIFT[key] = out
    return out


# ------------------------------------------------------------------------------------------------ topology
def topology(master, r1_skew=True):
    import frame_wrap as W
    import dsrom_s81_fulldie as F
    idx = W.rtl_index()
    pq = F._receipt_params(F.BOUND_VIEW_RECEIPTS['ot_v41_rom_elem_q_qxpq_w10'])
    insts, names, _, _, _ = W.build(master, idx, pq, False, r1_skew=r1_skew)
    drv = {}
    for it in insts:
        m_ = it['master']
        for p, v in it['conns'].items():
            d = ('output' if p in ('o', 'ck_o') else 'input') if m_ not in idx else W.port_dir(idx, m_, p)
            if d == 'output':
                for k, b in enumerate(v):
                    drv[b] = (it, p, k)

    def back(net):
        n_ = 0
        while net in drv:
            it, p, k = drv[net]
            m_ = it['master']
            st = SD.step(m_, p) if (m_.startswith('dsfd_rly') or m_ in ('dsfd_rstg',) or m_.startswith('dsfd_qbank')) else None
            if st is not None:          # S81-FRAME-FIX-1: register edges of the station from its RTL (rstg/qbank 2 since dc23a738)
                net, n_ = it['conns'][st[0]][k], n_ + st[1]
            elif m_.startswith('dsfd_node'):
                return names[it['name']][2:], n_
            elif m_ == 'ot_v41_rom_elem_q_qxpq_w10':
                assert p == 'pv'
                return f'{names[it["name"]][2:]}.r{len(it["conns"][p]) - 1 - k}', n_
            else:
                return f'{names[it["name"]][2:]}.{p}', n_
        raise ValueError(net)
    nodes, parent = {}, {}
    for it in insts:
        if it['master'].startswith('dsfd_node'):
            nm = names[it['name']][2:]
            d = {}
            for s in 'ab':
                src, L = back(it['conns'][s][-1])
                d[s], d['link_' + s] = src, L
                parent[src] = nm
            nodes[nm] = d
    cf = next(i for i in insts if i['master'] == 'dsfd_cfifo_crs')
    root, root_link = back(cf['conns']['ri'][-1])
    assert root in nodes and root not in parent
    return dict(master=master, r1_skew=r1_skew, win=WIN, rst=RST, cf=CF, nodes=nodes, root=root, root_link=root_link,
                station_depth=SD.fingerprint())


def topo_record(master):
    return ROOT / f'results/arch/s81_dv_1016/frame/return_plan/topology_{master}.json'


def load_topology(master):
    """the recorded topology (compiler schedule data), refused if the frame wrapper RTL changed since, or if any
    pass-through station's register depth in the bound RTL differs from the depth the record's link edges counted
    (S81-FRAME-FIX-1: dc23a738 made rstg / qbank 2 flops and the 10-17 record silently kept 1)"""
    import hashlib
    import os
    if os.environ.get('OT_S81_STATION_DEPTH_OVERRIDE'):
        # negative control only (frame gate): a forced wrong station depth is traced live, never read from a record
        return topology(master)
    t = json.loads(topo_record(master).read_text())
    rtl = ROOT / t['rtl']
    assert hashlib.sha256(rtl.read_bytes()).hexdigest() == t['rtl_sha256'], f'stale topology record for {master}'
    assert t.get('station_depth') == SD.fingerprint(), \
        f'stale topology record for {master}: station register depths {t.get("station_depth")} != RTL {SD.fingerprint()}'
    return t


def leaf_path(topo, leaf):
    """register stages + nodes from an element row word to the frame ret port: (edges, [nodes])"""
    up = {}
    for n, d in topo['nodes'].items():
        for s in 'ab':
            up[d[s]] = (n, d['link_' + s])
    e, path, x = 0, [], leaf
    while x in up:
        n, L = up[x]
        e += L + WIN + C.PIPE_C + RST
        path.append(n)
        x = n
    return e + topo['root_link'] + topo['cf'], path


# ------------------------------------------------------------------------------------------------ calendar
def compose(topo, leaves):
    """leaves: {'e<k>.r0': [(edge, tag, data, err)], ...} at the element pv port.  Returns (per-node report, ret words)"""
    streams = {k: list(v) for k, v in leaves.items()}
    rep = {}
    todo = dict(topo['nodes'])
    while todo:
        for nid, nd in sorted(todo.items()):
            if all(nd[s] in streams or not nd[s].startswith('n') for s in 'ab'):
                ins = []
                for s in 'ab':
                    src = streams.get(nd[s], [])
                    ins.append([(n + nd['link_' + s], t, d, e) for n, t, d, e in src])
                out, faults = C.node(ins[0], ins[1], WIN, RST)
                streams[nid] = [o[:4] for o in out]
                rep[nid] = dict(a=nd['a'], b=nd['b'], link_a=nd['link_a'], link_b=nd['link_b'],
                                arrive_a=[w[0] for w in ins[0]], arrive_b=[w[0] for w in ins[1]],
                                merges=sum(o[4] == 'sum' for o in out), forwards=sum(o[4] == 'fwd' for o in out),
                                exits=[o[0] for o in out], faults=[list(f) for f in faults])
                del todo[nid]
                break
        else:
            raise SystemExit(f'compose: unresolved {sorted(todo)}')
    ret = [(n + topo['root_link'] + topo['cf'], t, d, e) for n, t, d, e in streams[topo['root']]]
    return rep, sorted(ret)


def nfaults(rep):
    return sum(len(r['faults']) for r in rep.values())


# ------------------------------------------------------------------------------------------------ emission
def class_last_beat(stream, sbase, nbeat, u0, u1):
    """index (from the phase's first beat) of the last FP8 beat carrying a unit of [u0, u1)"""
    last = None
    for i in range(nbeat):
        v = stream[sbase + i]
        if v & 1 and u0 <= (v >> 1) & 0xFF < u1:
            last = i
    assert last is not None, (u0, u1)
    return last


# ------------------------------------------------------------------------------------------------ legaliser
def slot_order(items):
    """the element's hw slot order of its segments (v41_die_images_w17w10.add_phase: classes by ascending unit range, a
    class's segments by (fmt, row, tensor)); with one segment per class (S81-ROMOPT-C KSLOT) = ascending segment index"""
    return sorted(items, key=lambda it: (it[1], it[0]))


def leaves_for(assign, emit_edge, rows_vals, kslot=1):
    """assign: {pair: [(super row, seg, nseg)]}; emit_edge(pair, seg[, j, n]) -> edge.  kslot 1: one hw slot per element
    per phase (D2).  kslot k > 1 (S81-ROMOPT-C, OT_XS_KSLOT): up to k segment CLASSES per element (k segments of distinct
    segment indices, each its own class / unit range); slot j of n (hw slot order) leaves at the MEASURED multi-class
    cadence emit_edge(pair, seg, j, n).  Every leaf (element pv port, one word per macro per edge) must see distinct
    edges.  (k segments of ONE class are not legalisable: they leave 1 edge apart on both macros, and the element's
    leaf node -- r0 on a, r1 on b one edge later -- exits one word an edge: F1 in every element, ROMOPT-C 10-20.)"""
    lv = collections.defaultdict(list)
    for p, items in assign.items():
        n = len(items)
        if kslot == 1:
            assert n == 1, 'one hw slot per element per phase (cadence of several slots not modelled)'
        else:
            assert 1 <= n <= kslot, ('element over its k slots', p, n, kslot)
            assert len({it[1] for it in items}) == n, ('KSLOT: k DISTINCT segment classes per element', p, items)
        for j, (R, s, nn) in enumerate(slot_order(items)):
            e = emit_edge(p, s) if kslot == 1 else emit_edge(p, s, j, n)
            for jj in range(2):
                r = 2 * R + jj
                if r not in rows_vals:
                    continue
                lv[f'e{p}.r{jj}'].append((e, C._mk((OPTAG << 14) | r, s, 0, nn), rows_vals[r][s], 0))
    for k_, ws in lv.items():
        ed = sorted(w[0] for w in ws)
        if len(set(ed)) != len(ed):
            raise PortConflict(('element pv port: two words on one edge', k_, ed))
        if kslot > 1 and any(b_ - a_ < 2 for a_, b_ in zip(ed, ed[1:])):
            # E3: r0 / r1 of one element meet in its leaf node (r1 one edge later), which exits one word an edge; and
            # the measured cadence (each class at its own single-slot edge) holds only for classes >= 2 edges apart
            raise PortConflict(('element classes closer than 2 edges (leaf node exit / measured cadence)', k_, ed))
    return lv


class PortConflict(AssertionError):
    """a static port conflict (element pv port / frame RET bus): a compile fault, never a runtime stall"""


def score(topo, assign, emit_edge, rows_vals, kslot=1):
    try:
        rep, ret = compose(topo, leaves_for(assign, emit_edge, rows_vals, kslot))
    except PortConflict:
        return 10 ** 6, 10 ** 6, None, []
    return nfaults(rep), len(ret), rep, ret


def legalise(topo, pairs, nsr, nseg, emit_edge, rows_vals, seed, iters, ret_score=None, *, layout_cache=None):
    """pairs: the frame's q pairs; nsr super rows x nseg segments = len(pairs) slots.  Local search over the slot
    permutation (super row, seg) -> pair; objective (faults, root words)."""
    cache_key = None
    if layout_cache is not None and ret_score is None:
        # F1/F2/F3 and root-word count depend only on the packet tags,
        # populated rows, and timing tree. The final compose still evaluates
        # the actual FP values and carries its real data and error bits.
        nodes = tuple((name, nd['a'], nd['b'], nd['link_a'], nd['link_b'])
                      for name, nd in sorted(topo['nodes'].items()))
        emits = tuple((p, tuple(emit_edge(p, s) for s in range(nseg))) for p in pairs)
        cache_key = (topo['root'], topo['root_link'], topo['cf'], nodes, emits,
                     nsr, nseg, tuple(sorted(rows_vals)), seed, iters, WIN, RST)
        if cache_key in layout_cache:
            assign, faults, words = layout_cache[cache_key]
            actual_faults, actual_words, _, _ = score(topo, assign, emit_edge, rows_vals)
            if (actual_faults, actual_words) == (faults, words):
                return assign, faults, words

    slots = [(R, s, nseg) for R in range(nsr) for s in range(nseg)]
    assert len(slots) == len(pairs), (len(slots), len(pairs))
    rng = random.Random(seed)
    # start: siblings on nearest leaves (pair order), segment 0 first
    perm = list(range(len(slots)))

    def mk(pm):
        return {pairs[i]: [slots[pm[i]]] for i in range(len(pairs))}
    best = perm[:]
    bf, bw, _, ret = score(topo, mk(best), emit_edge, rows_vals)
    if ret_score is not None:
        bf += ret_score(ret)
    cur, cf_, cw = best[:], bf, bw
    T0 = 2.0
    for it in range(iters):
        cand = cur[:]
        i, j = rng.sample(range(len(cand)), 2)
        cand[i], cand[j] = cand[j], cand[i]
        f, w, _, ret = score(topo, mk(cand), emit_edge, rows_vals)
        if ret_score is not None:
            f += ret_score(ret)
        d = (f - cf_) * 100 + (w - cw)
        T = T0 * (1 - it / iters) + 1e-3
        if d <= 0 or rng.random() < pow(2.718, -d / T):
            cur, cf_, cw = cand, f, w
            if (f, w) < (bf, bw):
                best, bf, bw = cand[:], f, w
    result = (mk(best), bf, bw)
    if cache_key is not None:
        layout_cache[cache_key] = result
    return result


KSLOT_LAYOUTS = ROOT / 'tools/s81_dv/layer_prog/kslot_layouts.json'
_LAY = None


def kslot_key(master, fmt, K, nseg, nsr, k, stretch=None, rows=None):
    """the calendar of a k-class phase is fixed by (master, shape, super rows, k, stretch) AND the row count (an odd
    count leaves one idle half: fewer words, different merges)"""
    return f'{master}|{fmt}|{K}|{nseg}|{nsr}|{k}|r{rows}' + (f'|st{float(stretch):g}' if stretch else '')


def kslot_layouts():
    """legalised k-class layouts {key: {pair: [[super row, seg], ...]}} (tools/s81_dv/layer_prog/kslot_layouts.json)"""
    global _LAY
    if _LAY is None:
        import os
        f = Path(os.environ.get('OT_XS_KSLOT_LAYOUTS', str(KSLOT_LAYOUTS)))
        _LAY = json.loads(f.read_text())['layouts'] if f.exists() else {}
    return _LAY


def kslot_nsr(nseg, npairs, k):
    """S81-ROMOPT-C: super rows a k-class phase holds on npairs q pairs (k slots each, nseg slots a super row)"""
    return (k * npairs) // nseg


def kslot_layout(nsr, nseg, npairs):
    """initial k-class layout: slot t = (super row t // nseg, segment t % nseg) on pair t mod npairs (the frame's pair
    order); a pair's segment indices are t, t + npairs, ... mod nseg -- distinct while npairs is not a multiple of nseg"""
    lay = [[] for _ in range(npairs)]
    for t in range(nsr * nseg):
        lay[t % npairs].append((t // nseg, t % nseg))
    for it in lay:
        assert len({s for _, s in it}) == len(it), ('initial k-class layout repeats a class', it)
    return lay


def legalise_k(topo, pairs, nsr, nseg, k, emit_edge, rows_vals, seed, iters, ret_score=None, init=None):
    """S81-ROMOPT-C (OT_XS_KSLOT=k): legalise a k-class phase.  Layout = per pair <= k slots (super row, segment) of
    DISTINCT segment indices.  Local search: swap two slots between pairs (kept only if both pairs keep distinct
    classes) or swap two pairs' whole contents (moves the slots to other leaves / x stations); objective (faults incl.
    port conflicts, root words), as legalise."""
    assert nsr * nseg <= k * len(pairs), ('k-class phase over its slots', nsr, nseg, k, len(pairs))
    if init is None:
        lay = kslot_layout(nsr, nseg, len(pairs))
    else:    # a previous search's layout {pair: [(R, s, n)]} (kslot_search restarts)
        lay = [[(R, s_) for R, s_, *_ in init.get(q, [])] for q in pairs]
        assert sorted(x for L in lay for x in L) == sorted((R, s_) for R in range(nsr) for s_ in range(nseg))
    assert max(len(x) for x in lay) <= k
    rng = random.Random(seed)

    def mk(L):
        return {pairs[i]: [(R, s_, nseg) for R, s_ in x] for i, x in enumerate(L) if x}

    def ev(L):
        f, w, _, ret = score(topo, mk(L), emit_edge, rows_vals, k)
        if ret_score is not None and ret:
            f += ret_score(ret)
        return f, w

    def cp(L):
        return [list(x) for x in L]
    best = cp(lay)
    bf, bw = ev(best)
    cur, cf_, cw = cp(best), bf, bw
    import os
    T0 = float(os.environ.get('OT_XS_KSLOT_T0', '2.0'))      # annealing: fault weight W, start temperature T0
    W = float(os.environ.get('OT_XS_KSLOT_W', '100'))
    occ = [i for i, x in enumerate(lay)]
    for it in range(iters):
        cand = cp(cur)
        if rng.random() < 0.3:
            i, j = rng.sample(occ, 2)
            cand[i], cand[j] = cand[j], cand[i]
        else:
            i, j = rng.sample(occ, 2)
            if not cand[i] and not cand[j]:
                continue
            if cand[i] and (not cand[j] or rng.random() < 0.5 or len(cand[j]) >= k):
                a = rng.randrange(len(cand[i]))
                if cand[j] and len(cand[j]) >= k:
                    b_ = rng.randrange(len(cand[j]))
                    cand[i][a], cand[j][b_] = cand[j][b_], cand[i][a]
                else:
                    cand[j].append(cand[i].pop(a))
            else:
                b_ = rng.randrange(len(cand[j]))
                if len(cand[i]) >= k:
                    a = rng.randrange(len(cand[i]))
                    cand[i][a], cand[j][b_] = cand[j][b_], cand[i][a]
                else:
                    cand[i].append(cand[j].pop(b_))
            if any(len({s_ for _, s_ in x}) != len(x) for x in (cand[i], cand[j])):
                continue
        f, w = ev(cand)
        d = (f - cf_) * W + (w - cw)
        T = T0 * (1 - it / iters) + 1e-3
        if d <= 0 or rng.random() < pow(2.718, -d / T):
            cur, cf_, cw = cand, f, w
            if (f, w) < (bf, bw):
                best, bf, bw = cp(cand), f, w
    return mk(best), bf, bw


def place_fn(assign_slots, nseg):
    """an image-writer _place replacement: the legalised placement [(field slot, super row, seg)]"""
    import numpy as np
    import v41_rom_ksplit_bankmap as S

    def place(field, mats):
        assert len(mats) == 1
        m = mats[0]
        segs = S.segments(m.K, nseg)
        assert len(segs) == nseg, (m.K, nseg, segs)
        load = np.zeros(field.np, dtype=np.int64)
        out = []
        for slot, R, s in assign_slots:
            e0, el = segs[s]
            load[slot] += S.seg_words(m.fmt, e0, el)
            out.append(dict(mi=0, tensor=0, fmt=m.fmt, K=m.K, row=R, e0=e0, elems=el, pair=slot, seg=s, nseg=nseg))
        return out, [dict(off=0, srows=-(-m.rows // 2), s=nseg, segs=segs)], int(load.max())
    return place


def golden_vals(mat, x, nseg):
    """per row: the golden segment sums (frame_bench gen's formula: G.csum over each segment's blocks)"""
    import numpy as np
    import hdc_golden_v41 as G
    import v41_rom_ksplit_bankmap as S
    segs = S.segments(mat.K, nseg)
    xq, xe = G.quant_fp8(x)
    blocks = np.stack([np.ldexp((mat.w.q[:, b * 32:(b + 1) * 32] @ xq[b * 32:(b + 1) * 32]).astype(G.F),
                                mat.w.e[:, b] + xe[b]).astype(G.F) for b in range(mat.K // 32)], axis=-1)
    return {r: [int(G.bits(G.csum(blocks[r, e0 // 32:(e0 + el) // 32]))) for e0, el in segs] for r in range(mat.rows)}


def plan_phase(master, pairs, mat, x, nseg, seed=1, iters=4000, land_e=None, seg_extra=None, assign=None, frame_schedule=None, ret_score=None,
               kslot=1, nsr=None, slot_extra=None, stretch=None, frame_cohort=None, layout_cache=None):
    """legalise one K-split phase of the frame: every q pair one segment; returns the plan (schedule data).
    land_e: the _l4 successor (dsfd_cfifo_crs4) with every x lane at landing latency E (one E per frame); None = crs
    seg_extra: optional MEASURED element-work term per segment (TOK-S81-GAPS/XS, PV trace), added to E(pair, seg) before
    legalising (a per-segment term changes the calendar, so it cannot be added after planning)
    kslot k > 1 (S81-ROMOPT-C, OT_XS_KSLOT): nsr super rows, each element up to k of them on ONE segment index; slot j
    of an element holding n leaves slot_extra[n][j] (an int, or a list per segment index) edges after its single-slot
    E(pair, seg) (MEASURED multi-slot cadence,
    PV trace; None = unmeasured, 0)"""
    import v41_die_images_w17w10 as I
    import v41_rom_ksplit_bankmap as S
    topo = load_topology(master)
    off, e0 = emission(master)
    e0 += x_shift(land_e)
    if frame_schedule:
        import hashlib
        schedule = json.loads(Path(frame_schedule).read_text())
        if 'internal_visibility_profile' in schedule and frame_cohort != schedule.get('frame_cohort'):
            raise ValueError('internal frame schedule requires its explicit compiler cohort: ' + str(schedule.get('frame_cohort')))

        # S81-PLAN-1 11-10: the schedule's sources are the FRAME sources (lower_xs.frame_manifest root), not this tree
        import os
        sroot = Path(os.environ.get('OT_S81_FRAME_SOURCE_ROOT') or os.environ.get('OT_S81_SELECTED_SOURCE_ROOT') or ROOT)
        for f, sha in schedule['source_sha256'].items():
            assert hashlib.sha256((sroot/f).read_bytes()).hexdigest() == sha, f'stale landed schedule: {f}'
        # S81-CALVIEW 12-03: a qbank pin cycle in the bound kit (frame_band_plan.py --qb-pin-cycle) must be in this calendar
        import frame_pin_cycle
        frame_pin_cycle.gate(master, schedule, sroot)
        assert land_e is not None, 'landed frame schedule requires the actual cfifo landing E'
        assert schedule['topology']['master'] == master
        topo = schedule['topology']
        off = dict(off)
        # as-built band schedules (frame_schedule_asb.py, key asbuilt) carry station/control = LP + the MEASURED as-built
        # depth delta in their own added_edges (one tracer, real flops), so they are priced as on main (in-band 0 here);
        # the in-band pricing applies to the LP extractor (frame_schedule.py) schedules
        inb = ({int(e[1:]): 0 for e in schedule['station_inputs']} if 'asbuilt' in schedule
               else inband_shift(master, schedule))
        for pair in pairs:
            add = station_x_edges(schedule, f'e{pair}')
            # S81-FRAME-FIX-1 11-11: + the in-band station edges this frame has beyond the emission measurement's
            # frame (e.g. a qbank pin-cycle relay); 0 on the flat-equivalent frame
            off[pair] += add + inb[pair]
    if kslot == 1:
        nsr = len(pairs) // nseg
        ident = [(i, i // nseg, i % nseg) for i in range(len(pairs))]
    else:
        assert nsr is not None and nsr * nseg <= kslot * len(pairs), (nsr, nseg, kslot, len(pairs))
        ident = [(i_, R_, s_) for i_, it in enumerate(kslot_layout(nsr, nseg, len(pairs))) for R_, s_ in it]
    # the phase stream does not depend on which pair holds which segment (only on the units and the most words any element
    # reads a round, the same for every balanced k-slot layout): take it from a scratch placement
    scratch = I.Field(16, 1, 0, depth=8192, active=len(pairs), pp=True, fast=True)
    if kslot > 1:
        scratch.stretch = stretch
    orig = I._place
    I._place = place_fn(ident, nseg)
    try:
        ph = I.add_phase(scratch, [mat])
    finally:
        I._place = orig
    stream = scratch.stream[ph['sbase']:ph['sbase'] + ph['nbeat']]
    segs = S.segments(mat.K, nseg)
    beat = [class_last_beat(stream, 0, len(stream), *S.unit_range(mat.fmt, a0, el)) for a0, el in segs]

    sx = list(seg_extra) if seg_extra is not None else [0] * len(segs)
    assert len(sx) == len(segs), (sx, len(segs))

    kx = slot_extra if slot_extra is not None else {n_: [0] * n_ for n_ in range(1, kslot + 1)}

    def emit_edge(p, s, j=0, n=1):
        if kslot == 1:
            return e0 + beat[s] + off[p] + sx[s]
        d = kx[n][j]
        return e0 + beat[s] + off[p] + sx[s] + (d[s] if isinstance(d, (list, tuple)) else d)
    vals = golden_vals(mat, x, nseg)
    layout_key = None
    if assign is None and kslot > 1:
        # S81-ROMOPT-C: a legalised k-class layout of this shape (compiler data, kslot_search.py) is reused when it covers
        # these pairs and composes fault-free here (emission timing is value-independent, so every phase of one shape
        # has the same calendar faults); otherwise the search below runs
        layout_key = kslot_key(master, mat.fmt, mat.K, nseg, nsr, kslot, stretch, mat.rows)
        lay_ = kslot_layouts().get(layout_key)
        if lay_ is not None and {int(q_) for q_ in lay_} <= set(pairs):
            cand_ = {int(q_): [(R_, s_, nseg) for R_, s_ in v_] for q_, v_ in lay_.items()}
            if score(topo, cand_, emit_edge, vals, kslot)[0] == 0:
                assign = cand_
            else:
                layout_key = None
        else:
            layout_key = None
    if assign is None and kslot > 1:
        # k-class search: OT_XS_KSLOT_ITERS (x iters, default 1) and OT_XS_KSLOT_SEEDS restarts (seeds seed..), best kept;
        # the search stops at the first fault-free restart (deterministic for fixed settings)
        import os
        mul = int(os.environ.get('OT_XS_KSLOT_ITERS', '1'))
        best_ = None
        for sd_ in range(seed, seed + int(os.environ.get('OT_XS_KSLOT_SEEDS', '1'))):
            r_ = legalise_k(topo, pairs, nsr, nseg, kslot, emit_edge, vals, sd_, iters * mul, ret_score=ret_score)
            if best_ is None or r_[1:] < best_[1:]:
                best_ = r_
            if best_[1] == 0:
                break
        assign, f, w = best_
    elif assign is None:
        assign, f, w = legalise(topo, pairs, nsr, nseg, emit_edge, vals, seed, iters,
                                ret_score=ret_score, layout_cache=layout_cache)
    else:
        assert set(assign) <= set(pairs), ('fixed placement names a pair outside the frame', set(assign) - set(pairs))
        items = [tuple(it) for its in assign.values() for it in its]
        assert len({it[:2] for it in items}) == len(items) and all(it[2] == nseg for it in items), \
            'fixed placement repeats a (super row, seg) slot or has the wrong nseg'
    try:
        rep, ret = compose(topo, leaves_for(assign, emit_edge, vals, kslot))
        conflict = None
    except PortConflict as e_:      # an unlegalised k-class layout (iters 0): reported as a compile fault, not raised
        rep, ret, conflict = {}, [], str(e_)
    slot_of = {p: i for i, p in enumerate(pairs)}
    flat = [(p, j, len(its), R, s, n) for p, its in sorted(assign.items()) for j, (R, s, n) in enumerate(slot_order(its))]
    edges = ({f'e{p}': emit_edge(p, s) for p, [(R, s, n)] in assign.items()} if kslot == 1 else
             {f'e{p}': [emit_edge(p, s, j, n_) for (q_, j, n_, R, s, n) in flat if q_ == p] for p in assign})
    return dict(schema=SCHEMA, master=master, win=WIN, rst=RST, cf=CF, K=mat.K, nseg=nseg, super_rows=nsr,
                rows=mat.rows, topology=dict(nodes=topo['nodes'], root=topo['root'], root_link=topo['root_link'],
                                             r1_skew=topo['r1_skew']),
                frame_schedule=str(frame_schedule) if frame_schedule else None,
                **({'frame_cohort': frame_cohort} if frame_cohort is not None else {}),
                emission=dict(rule='E(pair, seg) = e0 + last_beat(seg class) + off(pair) + seg_extra(seg)', e0=e0, off=off,
                              seg_extra=sx,
                              cfifo='dsfd_cfifo_crs' if land_e is None else 'dsfd_cfifo_crs4', land_e=land_e,
                              x_shift=x_shift(land_e),
                              last_beat=beat, edges=edges,
                              **({} if kslot == 1 else dict(kslot=kslot, layout=layout_key,
                                                            slot_extra={str(n_): v for n_, v in kx.items()}))),
                placement=[dict(pair=p, field_slot=slot_of[p], super_row=R, seg=s, nseg=n, rows=[2 * R, 2 * R + 1],
                                **({} if kslot == 1 else dict(slot=j, slots=n_))) for (p, j, n_, R, s, n) in flat],
                assign_slots=[(slot_of[p], R, s) for (p, j, n_, R, s, n) in flat],
                nodes=rep, faults=nfaults(rep) + (1000 if conflict else 0), ret=[list(w_) for w_ in ret], ret_words=len(ret),
                **({'port_conflict': conflict} if conflict else {}),
                merges=sum(r['merges'] for r in rep.values()),
                rows_vals={str(r): v for r, v in vals.items()}, stream=stream)


# ------------------------------------------------------------------------------------------------ CLI
def cmd_topo(a):
    t = topology(a.master, not a.no_skew)
    if a.write:
        import hashlib
        rtl = f'rtl/dsrom_sys/s81_dv/frame/{a.master}.sv'
        t.update(schema=SCHEMA + '.topology', rtl=rtl, rtl_sha256=hashlib.sha256((ROOT / rtl).read_bytes()).hexdigest(),
                 leaf_paths={lf: leaf_path(t, lf) for lf in sorted({k for d in t['nodes'].values() for k in (d['a'], d['b'])
                                                                     if k[-3:-1] == '.r'})})
        topo_record(a.master).write_text(json.dumps(t, indent=1) + '\n')
        print('record', topo_record(a.master))
    for n in sorted(t['nodes'], key=lambda s: int(s[1:])):
        print(n, t['nodes'][n])
    print('root', t['root'], 'root_link', t['root_link'])
    for p in sorted({k.split('.')[0] for d in t['nodes'].values() for k in (d['a'], d['b']) if k[-3:-1] == '.r'}):
        for j in (0, 1):
            print(f'{p}.r{j}', *leaf_path(t, f'{p}.r{j}'))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    t = sp.add_parser('topo')
    t.add_argument('--master', default='col_h9')
    t.add_argument('--no-skew', action='store_true')
    t.add_argument('--write', action='store_true', help='write the topology record (results/.../return_plan)')
    a = ap.parse_args(argv)
    if a.cmd == 'topo':
        cmd_topo(a)


if __name__ == '__main__':
    main()
