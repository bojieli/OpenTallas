#!/usr/bin/env python3
"""KVJ-C3 2026-10-17: the static PC chain's join model (kv_static_join_plan.md items 6 + 7).

Ages and the embedding token-run calendar for qkd_kv_es_fan_root -> 4 x 32 qkd_kv_pc_chain_station (inside
qkd_static_kv_pc_path_fan) -> qkd_static_kv_pc_es_merge -> controller, and back over the four return trains
(qkd_embedding_static_return_head + 31 hops) into qkd_embedding_static_join4_cal.  Edge convention: "after edge t" =
the value a register drives once edge t has happened; r = the edge after which the d2d kind-15 RESULT start is present
at the root and join4_cal inputs; w = the edge after which the native writer's outputs of one high-half slot are present.

Every number here is a compiler constant; nothing stretches at run time.  The bench
rtl/test/qwen_static_kv/tb_kvjc3_emb_player.sv plays this calendar on the RTL and checks every join word edge.

    python3 tools/qwen_kv_die/kvjc3_pc_chain.py --ctrl-lat 92 --out DIR [--relay 0,0,0,0]
"""
import argparse
import json
import re
from pathlib import Path

STACKS = ('WS', 'WN', 'ES', 'EN')
N = 32                       # PCs per stack chain (slot 31 nearest the root)
ROOT = 2                     # writer / RESULT output -> root pin flop (+1) -> chain register (+1)
HOP = 1                      # one registered edge per station: the source station (dout = c).  The bound station has two, see load_chain
PLAYER = 3                   # chain input present -> pin flop (+1) -> counter 0 (+1) -> output register (+1)
MERGE = 2                    # player issue -> strap endpoint es (+1) -> es merge (+1): controller es present
TRAIN_HOP = 2                # return station: two sampled edges per station
REGS = ('ISS', 'RET', 'CAP', 'TRN', 'SISS', 'SRET', 'SCAP', 'STRN')


CHAIN_SCHEMA = 'opentallas.kv_pc_chain_registers.v1'
# the station every chain word passes through.  The head core qkd_kvs_pcc_h_head_p (dout = c, one register) is PC 0 only: the
# chain ends there and its dout is not a core port, so its form has no effect on any age.
BOUND_STATION = Path(__file__).resolve().parents[2] / 'results/kv_host_regen_1/rtl_rf5/qkd_kvs_pcc/qkd_kv_pc_chain_station_b.sv'


def station_hop(path):
    """Registers between di and dout of a chain station, read from its RTL: 1 = dout is the hop register c, 2 = c feeds
    one output register per bit.  Any other form has no law here."""
    t = re.sub(r'//[^\n]*|/\*.*?\*/', '', Path(path).read_text(), flags=re.S)
    if not re.search(r'\bc\s*\[W-1:F_V\+2\]\s*<=\s*di\s*\[W-1:F_V\+2\]\s*;', t):
        raise ValueError(f'{path}: hop register c <= di not found')
    fwd = re.search(r'\bassign\s+dout\s*=', t)
    regs = set(re.findall(r'\b(ot_kvpc_pin_(?:ar0|dff))\s+\w+\s*\([^;]*?\.d\(port_fwd_d\[fp\]\),\s*\.q\(dout\[fp\]\)', t))
    if fwd and not regs:
        return 1
    if not fwd and regs == {'ot_kvpc_pin_ar0', 'ot_kvpc_pin_dff'} and re.search(r'\bport_fwd_d\s*=\s*\{bt,\s*c\[', t):
        return 2
    raise ValueError(f'{path}: dout has neither the plain nor the registered form')


BOUND_ENDPOINTS = tuple(BOUND_STATION.parents[1] / c / 'qkd_static_kv_pc_es_merge.sv' for c in ('qkd_kvs_pcc', 'qkd_kvs_pcc_h_head_p'))

EMB_PAIR_WAIT = 429     # longest es -> er wait of the second read of a pair, every bank pair and refresh phase (kv_window/run_kv_pair.sh)


def endpoint_reads(path):
    """Embedding reads a PC core may have out at once, read from the RTL of its endpoint: 1 = one label (pending), 2 = the endpoint of
    rf_kv5_two_reads.py: two labels, two early answers, and the scale read first where its bank follows the code word's bank in the
    refresh order (without that a pair can wait for two refreshes, 652 edges).  Any other form stops."""
    t = re.sub(r'//[^\n]*|/\*.*?\*/', '', Path(path).read_text(), flags=re.S)
    t = t[t.index('module qkd_embedding_static_pc_strap'):]
    t = t[:t.index('endmodule')]
    one = bool(re.search(r'\breg\s+pending\s*;', t))
    two = all(re.search(x, t) for x in (r'\btag\s*\[0:1\]', r'\bh_d\s*\[0:1\]', r"issue_v\s*&&[^;]*\bnp\s*==\s*2'd2",
                                           r'\bwire\s+sw\s*=\s*!scale\s*&&\s*near\b', r'\.scale\(m_scale\)'))
    if one == two:
        raise ValueError(f'{path}: neither the endpoint for one read nor the one for two in the order the refresh needs')
    return 2 if two else 1


def open_reads(cal):
    """The most reads any PC has out at once in an embedding calendar: 2 when a scale read leaves before the code answer is taken."""
    return max(1 + (p['absolute']['SISS'] <= p['absolute']['RET']) for p in cal['pcs'].values())


def require_endpoints(cal, paths=BOUND_ENDPOINTS):
    """A bound die: every PC core must hold as many reads as the calendar has out at once, and the endpoint for two reads needs both
    answers at the slot of the code word: the scale read out before it, by the longest wait of a pair."""
    need, reads = open_reads(cal), {str(p): endpoint_reads(p) for p in paths}
    late = max(p['absolute']['SISS'] + MERGE + EMB_PAIR_WAIT - p['absolute']['RET'] for p in cal['pcs'].values())
    if late > 0 and 2 in reads.values():
        raise ValueError(f'the endpoint for two reads takes the scale word first for some tokens; in this calendar it can come {late} edges '
                         f'after the slot of the code word (OT_KV_PCC_RF4=1 needed): {[p for p, n in reads.items() if n == 2]}')
    bad = [p for p, n in reads.items() if n < need]
    if bad:
        raise ValueError(f'the embedding calendar has {need} reads out at one PC, but this core holds one: {bad}; its endpoint '
                         'faults and labels the code word as the scale word (cores of rf_kv5_two_reads.py needed)')


def chain_from_tsv(text, plan_sha256, bus_groups_sha256):
    """The load_chain document from the plan's link table: tab separated, columns stack, direction (out / return), from, to, cycles
    (registers from core pin to core pin).  Links to and from the hub are not between PCs: the relay table has them."""
    rows = [r.split('\t') for r in text.splitlines() if r.strip() and not r.startswith('#')]
    col = {k: i for i, k in enumerate(rows[0])}
    st = {s: dict(out={}, back={}) for s in STACKS}
    for r in rows[1:]:
        s, d, a, b, n = (r[col[k]] for k in ('stack', 'direction', 'from', 'to', 'cycles'))
        x, y = (re.fullmatch(rf'kvpc_{s}_(\d+)\.(\w+)', v) for v in (a, b))
        if not (x and y):
            continue
        way = {('out', 'o_prev', 'i_next'): 'out', ('return', 'o_next', 'i_prev'): 'back'}[d, x[2], y[2]]
        k = f'{x[1]}>{y[1]}'
        if k in st[s][way]:
            raise ValueError(f'{s} {way} {k}: named twice')
        st[s][way][k] = int(n)
    return dict(schema=CHAIN_SCHEMA, plan_sha256=plan_sha256, bus_groups_sha256=bus_groups_sha256, stacks=st)


def load_chain(path, station=BOUND_STATION):
    """The chain between the PCs of a bound die -> dict(hop, out, back, source).
    out[s][p]:  registers from kvpc_<p+1>.o_prev to kvpc_<p>.i_next (780 b, outward)
    back[s][p]: registers from kvpc_<p>.o_next to kvpc_<p+1>.i_prev (299 b, return), p = 0..30.
    Every register between the two core pins counts once; those inside the cores are HOP / TRAIN_HOP.  File:
    {schema, plan_sha256, bus_groups_sha256 (the plan's lane table, OT_KV_BUS_GROUPS), stacks: {WS: {out: {"31>30": n, ..}, back: {"0>1": n, ..}}, ..}}.  A pair without a count stops."""
    doc = json.loads(Path(path).read_text())
    shas = {k: doc.get(k) for k in ('plan_sha256', 'bus_groups_sha256')}
    if doc.get('schema') != CHAIN_SCHEMA or not all(re.fullmatch(r'[0-9a-f]{64}', str(v)) for v in shas.values()):
        raise ValueError(f'{path}: schema {CHAIN_SCHEMA} with the full plan_sha256 and bus_groups_sha256 expected')
    if set(doc.get('stacks', ())) != set(STACKS):
        raise ValueError(f'{path}: stacks {sorted(doc.get("stacks", ()))}, expected {sorted(STACKS)}')
    want = dict(out=[f'{p + 1}>{p}' for p in range(N - 1)], back=[f'{p}>{p + 1}' for p in range(N - 1)])
    got = dict(out=[], back=[])
    for st in STACKS:
        for d, keys in want.items():
            t = doc['stacks'][st].get(d) or {}
            bad = [k for k in keys if type(t.get(k)) is not int or not 0 <= t[k] <= 63]
            if bad or set(t) != set(keys):
                raise ValueError(f'{path}: {st} {d}: no register count (integer 0..63) for {bad[:6]}, unknown pairs {sorted(set(t) - set(keys))[:6]}')
            got[d].append([t[k] for k in keys])
    return dict(hop=station_hop(station), source=str(path), **shas, **got)


def chain_in(stack, slot, relay, chain=None):
    """Edges from the root input to the chain input of PC `slot` of `stack`.  chain None = the unbound source chain (one
    register per PC, none between them)."""
    if chain is None:
        return ROOT + relay[stack] + HOP * (N - 1 - slot)
    return ROOT + relay[stack] + chain['hop'] * (N - 1 - slot) + sum(chain['out'][stack][slot:])


def chain_back(stack, slot, chain=None):
    """Registers between the PCs on the return way of PC `slot` (the stations themselves are TRAIN_HOP each)."""
    return 0 if chain is None else sum(chain['back'][stack][slot:])


def writer_ages(relay, chain=None):
    """Writer output edge w -> the PC face (wes) and -> the controller es (after the es merge, +1)."""
    out = {}
    for s, st in enumerate(STACKS):
        for p in range(N):
            a = chain_in(s, p, relay, chain) + 2      # hop pin flop + PC face register
            out[f'{st}_{p}'] = dict(wes_lane01=a, wes_lane23=a + 1, ctrl_es_lane01=a + 1, ctrl_es_lane23=a + 2,
                                    context_lag=1)
    return out


def emb_calendar(ctrl_lat, relay, stack_order=(0, 1, 2, 3), return_relay=(0, 0, 0, 0), scale_gap=None, chain=None):
    """Absolute edges relative to r, and each PC's 8 player offsets.  ctrl_lat: controller es -> er (exact).
    scale_gap (PCC-RF4 12-25, None = the scale read waits for the code return): scale issue, edges after the code
    issue; the controller returns one PC's reads in order, so both captures keep at least ctrl_lat after their own issue."""
    if scale_gap is not None and (type(scale_gap) is not int or not 2 <= scale_gap <= 64):
        raise ValueError(f'scale_gap {scale_gap!r}: 2..64 edges')
    if len(relay) != 4 or len(return_relay) != 4 or any(x < 0 for x in (*relay, *return_relay)):
        raise ValueError('four nonnegative down / return ages required')
    L = ctrl_lat
    issue = PLAYER + max(chain_in(s, 0, relay, chain) for s in range(4))       # earliest edge the farthest player can issue
    ret = issue + MERGE + L
    cap = ret + 1                                                        # strap beat_v = return_slot + 1
    j0 = cap + 1 + TRAIN_HOP * N + max(return_relay[s] + chain_back(s, 0, chain) for s in range(4))                                         # first stack's slot 0: T = J0 - 64 = cap + 1
    pcs, beats = {}, []
    u_scale = j0 + 4 * N + 1                                             # one-edge gap after the 128 code beats
    for k, s in enumerate(stack_order):
        for p in range(N):
            u = j0 + N * k + p
            back = TRAIN_HOP * (N - p) + return_relay[s] + chain_back(s, p, chain)
            t = u - back                                  # transfer: root word at u = t + 2 + 2(31-p)
            # scale slot: its capture comes after the code transfer.  One read at a time: issued after the code return, L before its
            # slot.  Two reads: always scale_gap behind the code read (the endpoint may read the pair the other way round and needs
            # both words at the slot of the code word); it holds the word until the slot.
            r2 = max((ret + 1 if scale_gap is None else issue + scale_gap) + MERGE + L, t)
            i2 = r2 - MERGE - L if scale_gap is None else issue + scale_gap
            c2 = r2 + 1
            t2 = u_scale - back
            assert t >= cap + 1 and c2 >= t + 1 and t2 >= c2 + 1, (s, p)
            a = chain_in(s, p, relay, chain)
            ab = dict(ISS=issue, RET=ret, CAP=cap, TRN=t, SISS=i2, SRET=r2, SCAP=c2, STRN=t2)
            off = {x: ab[x] - a - PLAYER for x in REGS}
            assert all(0 <= v < 0xffff for v in off.values()), (s, p, off)
            pcs[f'{STACKS[s]}_{p}'] = dict(stack=s, pc=p, chain_in=a, absolute=ab, offsets=off)
            beats.append(dict(u=u, stack=s, pc=p, word=(s << 4) | (p >> 1), half=p & 1, scale=0))
    # join4_cal: beat_slot after edge r + 3 + off; join word_v after edge u + 2 (join4 pin capture + join register)
    segs = [dict(off=j0 - 3, len=4 * N), dict(off=u_scale - 3, len=1)]
    words = [dict(edge=b['u'] + 2, word=b['word'], scale=0) for b in beats if b['half'] == 1]
    words.append(dict(edge=u_scale + 2, word=0, scale=1))
    return dict(ctrl_lat=L, relay=list(relay), return_relay=list(return_relay), stack_order=list(stack_order), issue=issue, code_return=ret,
                first_root_beat=j0, scale_root_beat=u_scale, last_word=u_scale + 2, beat_segments=segs, words=words,
                pcs=pcs)


def boot_words(cal):
    """(cfg_addr, cfg_data) on the shared boot bus: PC player constants (target 0), join beat calendar (target 1)."""
    out = []
    for d in cal['pcs'].values():
        for reg, x in enumerate(REGS):
            out.append(((d['pc'] << 3) | reg, (d['stack'] << 16) | d['offsets'][x]))
    for k, sgm in enumerate(cal['beat_segments']):
        out.append((k, (1 << 62) | (sgm['len'] << 16) | sgm['off']))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ctrl-lat', type=int, default=92)
    ap.add_argument('--relay', default='0,0,0,0')
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    relay = [int(x) for x in a.relay.split(',')]
    cal = emb_calendar(a.ctrl_lat, relay)
    a.out.mkdir(parents=True, exist_ok=True)
    words = boot_words(cal)
    (a.out / 'boot.memh').write_text(''.join(f'{ad:02x}{dt:016x}\n' for ad, dt in words))
    (a.out / 'words.memh').write_text(''.join(f'{w["edge"]:04x}{w["scale"]:01x}{w["word"]:02x}\n' for w in cal['words']))
    rep = dict(schema='opentallas.qwen_kv.kvjc3_pc_chain.v1', model=__doc__.split('\n\n')[0],
               constants=dict(root=ROOT, hop=HOP, player=PLAYER, merge=MERGE, train_hop=TRAIN_HOP),
               writer_ages=writer_ages(relay), embedding=cal, boot_words=len(words))
    (a.out / 'kvjc3_pc_chain.json').write_text(json.dumps(rep, indent=1) + '\n')
    print(f'issue {cal["issue"]} first_root_beat {cal["first_root_beat"]} last_word {cal["last_word"]} '
          f'boot_words {len(words)}')


if __name__ == '__main__':
    main()
