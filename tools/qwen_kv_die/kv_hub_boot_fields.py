#!/usr/bin/env python3
"""KV-HG 2026-12-25: the lane values of hub_C in the unused bits of boot image 10 (rtl/qwen_sys/kv_hubboot_20261225/).

One table for the RTL limits, the boot image and the bench.  Field i sits in image word i // 2, data[51:40] (even i) or
data[63:52] (odd i): value 10 bit (two's complement where signed), bit 10 = present, bit 11 = odd parity over bits 10..0.
The 95 data words of image 10 have 190 fields; fields above len(FIELDS) are the reserve and must be 0.

    kv_hub_boot_fields.py --list              the table
    kv_hub_boot_fields.py --svh OUT           the parameters FMIN / FMAX / FSGN / NF for qkd_kv_hub_boot_ext
    kv_hub_boot_fields.py --table T.json      values derived from the lane table of a released plan (derive())
    kv_hub_boot_fields.py --values V.json     check a value file {name: integer} (every field, nothing else) and print the words
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_astk_links  # noqa: E402

STACKS = ('WS', 'WN', 'ES', 'EN')          # port i = 4 * stack + k, as qkd_kv_die_cfg_a
WORDS = 95                                  # image-10 words before the seal


def _table():
    # JOIN_GO from 3: 2 (the old constant) is refused by the loader and here, routed pv types have a sum lane of 2 registers
    t = []
    for name, lo, hi in (('FIRST_INPUT_AGE', 1, 511), ('TRUNK_D', 1, 511), ('FLAG_D', 1, 511), ('JOIN_GO', 3, 7)):
        t += [(f'{name}.pair{p}', lo, hi) for p in (0, 1)]
    t += [(f'AP_OFS.{s}', -128, 127) for s in STACKS] + [('FR_OFS', -128, 127)]      # qkd_ahub strap_ofs_ap byte s, strap_ofs_fr
    t += [(f'RH_PAD.pair{p}.{n}', 0, 63) for p in (0, 1) for n in ('a0', 'a1', 'b0', 'b1')]
    t += [(f'E_DLY.{s}_{k}', 0, 511) for s in STACKS for k in range(4)]             # request leaves the control tile -> E read launch
    t += [(f'RET_PAD.{s}_{k}', 0, 0) for s in STACKS for k in range(4)]              # reserved: hub_C has no return pad, the V words could not follow one
    t += [('HUB_START_DLY', 0, 255), ('PV_LAG', -512, 511), ('D_RL_ADD', 0, 511), ('SERVICE_PAD', 0, 1023), ('Z_ADD', 0, 1023), ('EXP_ADD', 0, 1023)]    # qkd_kv_hub_start, qkd_kvs_attn_r18
    t += [(f'STACK_ADD.{s}', 0, 255) for s in STACKS] + [('PUB_GAP', 0, 1023)]
    t += [('STATUS_DELAY', 213, 511)]          # STATUS leaves this long after the RESULT run: longest fault lane into qkd_kvs_attn + 21; the link uses the same number
    t += [('PV_START_FIX', 0, 1023)]            # 0: PV_START from the context; n: at least 1024 + n for every context (qkd_kvs_attn_r18)
    t += [('SERVICE_PAD_HI', 0, 1)]             # bit 10 of SERVICE_PAD: a boot field holds 10 bits, the value file has one number
    return tuple(t)


FIELDS = _table()                           # as the loader sees them
WIDE = {'SERVICE_PAD': ('SERVICE_PAD_HI', 2047)}      # one value in two boot fields: low 10 bits, rest
VALUES = tuple((n, lo, WIDE[n][1] if n in WIDE else hi) for n, lo, hi in FIELDS if n not in {h for h, _ in WIDE.values()})     # as the value file has them


def split(values):
    """value file -> boot fields; the range check comes first, so a value above the pair is never cut"""
    out = dict(values)
    for n, (high, top) in WIDE.items():
        v = values[n]
        if type(v) is not int or not 0 <= v <= top:
            raise ValueError(f'hub_C boot field {n} = {v!r} not in 0..{top}')
        out[n], out[high] = v & 0x3FF, v >> 10
    return out


def join(fields):
    """boot fields (read back) -> value file"""
    out = {n: fields[n] for n, _, _ in VALUES}
    for n, (high, _) in WIDE.items():
        out[n] += fields[high] << 10
    return out


def pv_start_fix(v, d_qk):
    """PV_START_FIX that makes every context start its V pass where the largest one (T 8192) starts by calculation, counted as
    qkd_attn_cal_gen_r18 does (PV_LAG inside): scan 255 + LMAX 156 + Z base 265 + Z width 240 - 64 = 852 plus the fields.
    Read out of the RTL for all contexts: 1359 with D_QK 154, Z_ADD 134, EXP_ADD 70, PV_LAG 149 (rtl/test/kv_hubboot_1225)."""
    return 852 + d_qk + v['Z_ADD'] + v['EXP_ADD'] + v['PV_LAG'] - 1024


def encode(v):
    a = (v & 0x3FF) | 0x400
    return a | ((bin(a).count('1') + 1) % 2) << 11


def check_slot(join, trunk, flag):
    return 29 + join + trunk + flag            # ot_qwen_tp8_pv_wide_ctl_tbfl k_chk


VOID_E_DLY = dict(WS=191, WN=213, ES=156, EN=190)          # 12-25: 7 cycles for the whole read chain and lane offsets of an older plan


def pack(values):
    """{name: value} -> the 95 upper parts (24 bit); fail closed on a missing, unknown or out-of-range field"""
    names = [f[0] for f in VALUES]
    old = [n for n in names if n.startswith('RET_PAD') and values.get(n) != 0]
    if set(values) == set(names) and old:
        raise ValueError(f'hub_C boot fields {old[:3]}: RET_PAD is reserved and must be 0; hub_C has no return pads (the V words could not follow one)')
    if set(values) == set(names) and {s: values[f'E_DLY.{s}_0'] for s in STACKS} == VOID_E_DLY:
        raise ValueError('hub_C boot fields: E_DLY 191 / 213 / 156 / 190 are the void values of value file 63884a22c8f5 and its predecessors '
                         '(read chain 14 cycles too short); use the file made for the plan')
    if set(values) != set(names):
        raise ValueError(f'hub_C boot fields: missing {sorted(set(names) - set(values))}, unknown {sorted(set(values) - set(names))}')
    for p in (0, 1):
        slot = check_slot(values[f'JOIN_GO.pair{p}'], values[f'TRUNK_D.pair{p}'], values[f'FLAG_D.pair{p}'])
        if slot > 1023:
            raise ValueError(f'hub_C pair {p}: check slot {slot} > 1023 (the control tile would fault at its first start)')
    up, values = [0] * WORDS, split(values)
    for i, (n, lo, hi) in enumerate(FIELDS):
        v = values[n]
        if type(v) is not int or not lo <= v <= hi:
            raise ValueError(f'hub_C boot field {n} = {v!r} not in {lo}..{hi}')
        up[i // 2] |= encode(v) << (12 * (i % 2))
    return up


def merge(words, values):
    """image 10 (95 words + seal, upper bits free) with the hub_C fields"""
    if len(words) != WORDS + 1 or any(w >> 40 for w in words[:-1]):
        raise ValueError('hub_C boot fields: image 10 must have 95 words with data[63:40] = 0 and the seal')
    return [w | u << 40 for w, u in zip(words, pack(values))] + [words[-1]]


ATTN = tuple(f[0] for f in FIELDS if f[0] in ('HUB_START_DLY', 'PV_LAG', 'D_RL_ADD', 'SERVICE_PAD', 'Z_ADD', 'EXP_ADD', 'PUB_GAP', 'STATUS_DELAY', 'PV_START_FIX') or f[0].startswith('STACK_ADD'))
JOIN_REF, RESULT_FIX = 2, 6
RESULT_REGS = 47                           # registers of the bound result trunk that pair[p]['rh'] (landed minus as-built) leaves out, measured with the real tile, join and trunk
PAD_FIX, E_FIX, FIA_FIX = 3, 5, 1          # result pads qkd_kv_lane_ring NB 6, E launch NB 9, control tile pin register (measured in tb_hub_lanes.sv)


def derive(tab):
    """lane table of a released plan -> ({field: value}, facts).  Registered cycles pin to pin:
    pair[p]: trunk, flag, join, sum_depth, rh {a0, a1, b0, b1} (registers added to the as-built ones, from the start of column 0 of pair 0),
    pair[0] also start (landed join_go of column 0);  port['WS_0'..]: rq, vport, ret, vb;
    eread['WS'..]: request (hub_C pin register to read_v of owner 0), links (7 landed, kv_astk_links.py), late (landed pe2 of a bank minus
    landed command of the same bank, one value per stack);  ahub: ap {WS..}, fr;
    stack[WS..]: qi0 (command lane of slice 0), xo (all score lanes to the control), token (all token lanes);  hxk (controller).
    sum_depth: registers of the slowest bank sum (command lane + sum lane) more than the join go of the same pair has
    (rtl/test/kv_pvalign_join/join_paths.py counts both lanes in the bound netlist).  JOIN_GO covers JOIN_GO - 1 of them: 2 with a
    sum lane ts0 of depth 2 adds the old sum and nothing faults, so the table has to say the depth and a smaller JOIN_GO stops.
    Rules as in rtl/test/kv_hubboot_1225/tb_hub_lanes.sv; every violated condition is named, nothing is clipped."""
    err, v, facts, head, way = [], {}, {}, {}, {}
    port, pair = tab['port'], tab['pair']
    if set(port) != {f'{s}_{k}' for s in STACKS for k in range(4)} or len(pair) != 2:
        raise ValueError('lane table: 16 ports WS_0..EN_3 and 2 pairs required')
    for p in (0, 1):
        ps = [f'{s}_{k}' for s in (STACKS[p], STACKS[p + 2]) for k in range(4)]
        h = max(port[n]['rq'] + port[n]['vport'] + port[n]['ret'] for n in ps)
        bank = h + pair[p]['trunk']
        for n in ps:
            q = port[n]
            v[f'RET_PAD.{n}'] = 0
            if q['rq'] + q['vport'] + q['ret'] != h:
                err.append(f'port {n}: header at the tile after {q["rq"] + q["vport"] + q["ret"]} cycles, the pair needs {h} (hub_C has no return pad)')
            er = (tab.get('eread') or {}).get(n[:2])
            if not er or set(er) != {'request', 'links', 'late'}:
                raise ValueError(f'eread.{n[:2]}: request, links and late are required (landing table of the plan)')
            way[n] = er['request'] + kv_astk_links.read_time(er['links']) + er['late']      # up to a bank, without that bank's command lane
            v[f'E_DLY.{n}'] = h - E_FIX - way[n]
            if q['rq'] + q['vport'] + q['vb'] != bank:
                err.append(f'port {n}: V word reaches the bank after {q["rq"] + q["vport"] + q["vb"]} cycles, command after {bank}')
        v[f'FIRST_INPUT_AGE.pair{p}'], v[f'TRUNK_D.pair{p}'], v[f'FLAG_D.pair{p}'], v[f'JOIN_GO.pair{p}'] = \
            h + FIA_FIX, pair[p]['trunk'], pair[p]['flag'], pair[p]['join']
        late = pair[p].get('sum_depth')
        if type(late) is not int or late < 0:
            err.append(f'pair {p}: sum_depth = {late!r}, the depth of the bank sums at the joins is not given')
        elif pair[p]['join'] < 1 + late:
            err.append(f'pair {p}: JOIN_GO {pair[p]["join"]} with bank sums of depth {late} at the join, at least {1 + late}')
        head[p] = bank + pair[p]['join']
        facts[f'V word lane budget pair{p}'] = bank
    end = max(head[p] + x for p in (0, 1) for x in pair[p]['rh'].values())
    for p in (0, 1):
        for n in ('a0', 'a1', 'b0', 'b1'):
            v[f'RH_PAD.pair{p}.{n}'] = end - head[p] - pair[p]['rh'][n]
    # the published result follows the lanes: D_RL (= FIRST_INPUT_AGE of pair 0 - 20) + D_RL_ADD (KV-PC-LDPR's bench: 584 passes, 583 / 585 fault).
    # rh counts from the start of column 0 of pair 0, which comes start - trunk cycles after the end of the trunk
    start = pair[0].get('start')
    if type(start) is not int or start < pair[0]['trunk']:
        raise ValueError(f'pair 0: start = {start!r}, the landed join_go of column 0 (column table of the plan) is required, at least the trunk {pair[0]["trunk"]}')
    add = end - (head[0] - pair[0]['trunk'] - pair[0]['join']) - JOIN_REF + RESULT_FIX + RESULT_REGS + start - pair[0]['trunk']
    if tab['attn']['D_RL_ADD'] != add:
        err.append(f'D_RL_ADD {tab["attn"]["D_RL_ADD"]}, the result lanes give {add}')
    v.update({f'AP_OFS.{s}': tab['ahub']['ap'][s] for s in STACKS}, FR_OFS=tab['ahub']['fr'], **{n: tab['attn'][n] for n in ATTN})
    # scores and tokens at the farthest stack (KV-PC-LDPR, hub bench with the real controller, 2026-12-25): one edge less faults
    st = tab.get('stack') or {}
    if set(st) != set(STACKS) or type(tab.get('hxk')) is not int or type(tab.get('qk_age')) is not int:
        err.append('stack {WS WN ES EN: qi0, xo, token}, hxk and qk_age are required for D_QK and Z_ADD')
    else:
        qk = {q: tab['qk_age'] + tab['hxk'] + st[q]['qi0'] + st[q]['xo'] - 64 - v[f'STACK_ADD.{q}'] for q in STACKS}
        za = {q: st[q]['qi0'] + st[q]['token'] - 12 for q in STACKS}                  # measured for WS (STACK_ADD 0)
        facts['D_QK'] = max(qk.values())
        facts['OT_KV_QK_CHAIN_ADD'] = facts['D_QK'] - (tab['qk_age'] - 34 + tab['hxk'] - 13)          # calendar_d_qk without the chains
        facts['D_QK per stack'], facts['Z_ADD at least'] = qk, max(za.values())
        if v['Z_ADD'] < max(za.values()):
            err.append(f'Z_ADD {v["Z_ADD"]}, the token lanes need {max(za.values())}')
        fix = pv_start_fix(v, facts['D_QK'])
        if v['PV_START_FIX'] != fix:                   # 0 = the context decides: short contexts ask for V before the PC groups take it
            err.append(f'PV_START_FIX {v["PV_START_FIX"]}, the calendar gives {fix}')
        if not 0 <= facts['D_QK'] <= 255:
            err.append(f'D_QK = {facts["D_QK"]} not in 0..255')
    # a reset must outlast every ring with its lane behind or in front of it (the rings have no reset)
    need = {n: max(port[n]['vport'] + port[n]['ret'], v[f'E_DLY.{n}'] + E_FIX + way[n] + pair[STACKS.index(n[:2]) % 2]['trunk']) for n in port}
    need.update({f'result.pair{p}.{n}': v[f'RH_PAD.pair{p}.{n}'] + PAD_FIX + pair[p]['rh'][n] for p in (0, 1) for n in pair[p]['rh']})
    worst = max(need, key=need.get)
    facts['shortest reset (cycles)'], facts['set by'] = need[worst] + 1, worst
    for n, lo, hi in VALUES:
        if not lo <= v[n] <= hi:
            err.append(f'{n} = {v[n]} not in {lo}..{hi}')
    if err:
        raise ValueError('hub_C lane table: ' + '; '.join(err))
    pack(v)
    return v, facts


def svh():
    n = len(FIELDS)
    lo = sum((f[1] & 0x3FF) << (10 * i) for i, f in enumerate(FIELDS))
    hi = sum((f[2] & 0x3FF) << (10 * i) for i, f in enumerate(FIELDS))
    sg = sum((f[1] < 0) << i for i, f in enumerate(FIELDS))
    out = ['// written by tools/qwen_kv_die/kv_hub_boot_fields.py --svh: do not edit', f'localparam integer KVHB_NF = {n};',
           f"localparam [{10 * n - 1}:0] KVHB_MIN = {10 * n}'h{lo:x};", f"localparam [{10 * n - 1}:0] KVHB_MAX = {10 * n}'h{hi:x};",
           f"localparam [{n - 1}:0] KVHB_SGN = {n}'h{sg:x};"]
    out += [f'localparam integer KVHB_{f[0].replace(".", "_")} = {i};' for i, f in enumerate(FIELDS)]
    return '\n'.join(out) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--svh')
    ap.add_argument('--values')
    ap.add_argument('--table', help='lane table of a released plan (JSON): print the values derived from it')
    a = ap.parse_args()
    if a.list:
        for i, (n, lo, hi) in enumerate(FIELDS):
            print(f'{i:3d}  word {i // 2:2d} bits {"63:52" if i % 2 else "51:40"}  {n:24s} {lo}..{hi}')
        print(f'{len(FIELDS)} fields used, {2 * WORDS - len(FIELDS)} free')
    if a.svh:
        open(a.svh, 'w').write(svh())
    if a.table:
        v, facts = derive(json.load(open(a.table)))
        print(json.dumps(dict(values=v, facts=facts), indent=1))
    if a.values:
        for i, u in enumerate(pack(json.load(open(a.values)))):
            print(f'{i:2d} {u:06x}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
