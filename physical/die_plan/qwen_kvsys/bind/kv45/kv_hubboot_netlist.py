#!/usr/bin/env python3
"""KV-HG 2026-12-25: the KV as-built netlist with the boot-loaded lane values of hub_C and the four E read requests.

Input: die_bound_native_mission_lc_kst2.v.gz (asbuilt.netlist of asbuilt_v5_R2e) and asbuilt_map_binder2_kst2.json.  Changed lines:

  kvs_attn      qkd_kvs_attn_fl -> qkd_kvs_attn_fl_r18: i_ctl 110 bit (bit 109 = D_RL bit 8), cfg_x = 13 boot fields
  kvs_ctl       o_attn 110 bit, dcfg__age_pv 18 bit (the routed wide core 38d497c78203); boot image through kvhb_boot / kvhb_fia
  pvw_<p>__u_ctl  _tbf -> _tbfl: cfg_fia 9 bit = {age_pv[16 + p], age_pv[8p +: 8]}, cfg_trunk / cfg_flag / cfg_join = boot fields
  pvw_<p>__u_ctl in_*   through 16 return pads kvhb_ret_<st>_<k>
  pvw_<p>__u_RH_r0      through 8 result pads kvhb_rh_<p>_<a0|a1|b0|b1>
  ahub          qkd_ahub_static_dw -> _st: AP_OFS / FR_OFS as strap pins = boot fields; hs_* from kvhb_start (which holds 6 of
                the 50 as-built ks_ahs registers)
  kv_flush      kvhb_flush in front of the first output register: the 12 unit faults of kvs_attn, held, watched from setup_ready on
  E read        kvhb_er_<st> -> n_kvhb_er_<st> -> owner 0 of the stack (read_v / read_addr); the old taps on the V port lanes of
                owner 0 end in one kept register row each, kvhb_old_<st> in hg_<st>_0, which nothing reads (the counted pv and hgi
                blocks keep their consumer).  Exactly one source per owner is checked (both or neither stops).
Everything else is byte-identical; derive() counts every edit and stops on any other count.

  kv_hubboot_netlist.py             write netlist + map
  kv_hubboot_netlist.py --check     fail if the committed outputs are stale
  kv_hubboot_netlist.py --netlist X check only that X has exactly one E read source per stack
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
POR = HERE.parents[1] / 'plan_of_record' / 'inputs'
SRC, SRC_SHA = HERE / 'die_bound_native_mission_lc_kst2.v.gz', 'f1b720f2e07ea71c8dd9291dad1e7b167deec38384c3204d7396f50ea17852b2'
MAP = Path(os.environ.get('OT_KV_HB_MAP') or POR / 'asbuilt_map_binder2_kst2.json')   # not on main: lives in the die lane's tree
OUT, OUTMAP = HERE / 'die_bound_native_mission_lc_kst2_hb.v.gz', POR / 'asbuilt_map_binder2_kst2_hb.json'
sys.path.insert(0, str(HERE.parents[4] / 'tools' / 'qwen_kv_die'))
STACKS = ('WS', 'WN', 'ES', 'EN')
CK, RST, POR_N = 'n_clk_core_c[0]', 'n_rrs_n_rst_die_t0_0__g4_s11[0]', 'n_pll_lock[0]'
OWN = 'astk_{}__u_strip_g_er_chain_u_er_g_owner_0__u_owner'
HUB_PART = 'hub_C'


class Edit:
    """line edits by instance name; every instance must exist exactly once"""

    def __init__(self, text):
        self.lines = text.split('\n')
        self.at, self.n, self.new, self.wires = {}, {}, [], []
        rx = re.compile(r'^\s*[A-Za-z_]\w* (?:#\(.*?\)\) |#\([^()]*\) )?([A-Za-z_]\w*) \(\.')
        for i, s in enumerate(self.lines):
            m = rx.match(s)
            if m:
                if m.group(1) in self.at:
                    raise ValueError(f'instance {m.group(1)} twice')
                self.at[m.group(1)] = i

    def line(self, inst):
        if inst not in self.at:
            raise ValueError(f'instance {inst} not found')
        return self.lines[self.at[inst]]

    def sub(self, inst, old, new, count=1):
        s = self.line(inst)
        if s.count(old) != count:
            raise ValueError(f'{inst}: {s.count(old)} x {old[:80]!r}, expected {count}')
        self.lines[self.at[inst]] = s.replace(old, new)
        self.n[inst] = self.n.get(inst, 0) + count

    def module(self, inst, old, new):
        s = self.line(inst)
        if s.split()[0] != old:
            raise ValueError(f'{inst}: module {s.split()[0]}, expected {old}')
        self.lines[self.at[inst]] = s.replace(old + ' ', new + ' ', 1)
        self.n[inst] = self.n.get(inst, 0) + 1

    def pin(self, inst, name):
        m = re.search(r'\.%s\((\{[^{}]*\}|[^(){}]*)\)' % re.escape(name), self.line(inst))
        if not m:
            raise ValueError(f'{inst}: no pin {name}')
        return m.group(1)

    def repin(self, inst, name, expr):
        old = self.pin(inst, name)
        self.sub(inst, f'.{name}({old})', f'.{name}({expr})')
        return old

    def wire(self, name, width):
        self.wires.append(f'  wire [{width - 1}:0] {name};')
        return f'{name}[{width - 1}:0]'

    def widen(self, net, old, new):
        rows = [i for i, s in enumerate(self.lines) if s == f'  wire [{old - 1}:0] {net};']
        if len(rows) != 1:
            raise ValueError(f'wire {net}[{old - 1}:0]: {len(rows)} declarations')
        self.lines[rows[0]] = f'  wire [{new - 1}:0] {net};'
        self.n[net] = 1

    def cell(self, module, inst, pins, params=''):
        if inst in self.at:
            raise ValueError(f'{inst} exists')
        self.new.append((inst, f'  {module} {params + " " if params else ""}{inst} (' + ', '.join(f'.{k}({v})' for k, v in pins) + ');'))

    def text(self):
        first = next(i for i, s in enumerate(self.lines) if s.startswith('  wire ['))
        last = max(i for i, s in enumerate(self.lines) if s == 'endmodule')
        return '\n'.join(self.lines[:first] + self.wires + self.lines[first:last] + [s for _, s in self.new] + self.lines[last:])


def widen_chain(e, net, old, new):
    """widen a relay chain from its source net on: every register lane that carries bits [old-1:0] of it"""
    seen, todo = [], [net]
    while todo:
        a = todo.pop()
        seen.append(a)
        e.widen(a, old, new)
        base = old // 36 * 36
        for inst, i in list(e.at.items()):
            s = e.lines[i]
            if not s.lstrip().startswith('qkd_rlys_') or not re.search(r'\b%s\[' % re.escape(a), s.split('.b(')[0]):
                continue
            m = re.search(r'\.b\(\{?(?:n_\w+__spare\[[\d:]+\], )?(\w+)\[(\d+)(?::(\d+))?\]', s)
            if m is None:
                raise ValueError(f'{inst}: output not read')
            if m.group(1) not in todo and m.group(1) not in seen:
                todo.append(m.group(1))
            if int(m.group(2)) != old - 1:
                continue
            b = m.group(1)
            lo = int(m.group(3)) if m.group(3) else int(m.group(2))
            if lo != base:
                raise ValueError(f'{inst}: top lane starts at {lo}, expected {base}')
            w = new - base
            ck = e.pin(inst, 'ck')
            sp = f'n_{inst}__spare'
            for j, q in enumerate(e.lines):
                if q and re.fullmatch(r"  wire \[\d+:0\] %s;" % re.escape(sp), q):
                    e.lines[j] = f'  wire [{35 - w}:0] {sp};'
                    break
            else:
                e.wire(sp, 36 - w)
            zeros = ', '.join(["1'b0"] * (36 - w))
            e.lines[i] = f'  qkd_rlys_36 {inst} (.ck({ck}), .a({{{zeros}, {a}[{new - 1}:{base}]}}), .b({{{sp}[{35 - w}:0], {b}[{new - 1}:{base}]}}));'
            e.n[inst] = 1
    return seen


def derive(text):
    import kv_hub_boot_fields as F
    idx = {f[0]: i for i, f in enumerate(F.FIELDS)}
    e = Edit(text)
    e.wire('n_kvhb_f', 10 * len(F.FIELDS))

    def fld(name, w=10):
        i = idx[name]
        return f'n_kvhb_f[{10 * i + w - 1}:{10 * i}]'
    # ---- boot face ----
    face = (('pr', 'boot__boot_pr', 143), ('target', 'boot__boot_image_target', 4), ('ready', 'boot__boot_image_ready', 1),
            ('epoch', 'boot__boot_image_epoch', 16), ('digest', 'boot__boot_image_digest', 64))
    pins = [('ck', CK), ('por_n', POR_N)]
    for n, port, w in face:
        q = e.wire(f'n_kvhb_{n}', w) if w > 1 else e.wire(f'n_kvhb_{n}', 1).replace('[0:0]', '[0]')
        pins += [(f'i_{n}', e.repin('kvs_ctl', port, q)), (f'o_{n}', q)]
    e.wire('n_kvhb_xfault', 1), e.wire('n_kvhb_fault', 1), e.wire('n_kvhb_ok', 1), e.wire('n_kvhb_bad', 1)
    pins += [('i_fault', e.repin('kvs_ctl', 'boot__boot_image_fault', 'n_kvhb_fault[0]')), ('o_fault', 'n_kvhb_xfault[0]'),
             ('f', f'n_kvhb_f[{10 * len(F.FIELDS) - 1}:0]'), ('ok', 'n_kvhb_ok[0]'), ('bad', 'n_kvhb_bad[0]')]
    e.cell('qkd_kv_hub_boot_ext_hubc', 'kvhb_boot', pins)
    # ---- 9-bit start number: core pins [7:0] pair 0, [15:8] pair 1, [16] bit 8 of pair 0, [17] bit 8 of pair 1 ----
    if e.pin('kvs_ctl', 'dcfg__age_pv') != 'n_ks_age_pv[15:0]':
        raise ValueError('kvs_ctl age_pv')
    e.sub('kvs_ctl', '.dcfg__age_pv(n_ks_age_pv[15:0])', '.dcfg__age_pv(n_ks_age_pv[17:0])')
    ages = widen_chain(e, 'n_ks_age_pv', 16, 18)
    e.cell('qkd_kv_fia_check', 'kvhb_fia', [('ck', CK), ('por_n', POR_N), ('ok', 'n_kvhb_ok[0]'),
           ('field', '{' + fld('FIRST_INPUT_AGE.pair1', 9) + ', ' + fld('FIRST_INPUT_AGE.pair0', 9) + '}'),
           ('age', '{n_ks_age_pv[17], n_ks_age_pv[15:8], n_ks_age_pv[16], n_ks_age_pv[7:0]}'),
           ('i_fault', 'n_kvhb_xfault[0]'), ('o_fault', 'n_kvhb_fault[0]')])
    # ---- control tiles, return pads, result pads ----
    for p in (0, 1):
        t = f'pvw_{p}__u_ctl'
        old = e.pin(t, 'cfg_fia')
        m = re.fullmatch(r'(\w+)\[%d:%d\]' % (8 * p + 7, 8 * p), old)
        if not m or m.group(1) not in ages:
            raise ValueError(f'{t}: cfg_fia {old} is not lane {p} of the widened age')
        e.repin(t, 'cfg_fia', f'{{{m.group(1)}[{16 + p}], {old}}}')
        e.sub(t, "ot_qwen_tp8_pv_wide_ctl_tbf #(.END_FLOOR(1), .FIRST_INPUT_AGE(127), .FLAG_D(58), .MUT(0), .RESET_PIN(1), .TRUNK_D(54))",
              'ot_qwen_tp8_pv_wide_ctl_tbfl #(.END_FLOOR(1), .FIRST_INPUT_AGE(511), .MUT(0), .RESET_PIN(1))')
        e.sub(t, f'.clk({CK})', f'.clk({CK}), .cfg_trunk({fld(f"TRUNK_D.pair{p}")}), .cfg_flag({fld(f"FLAG_D.pair{p}")}), '
              f'.cfg_join({fld(f"JOIN_GO.pair{p}", 4)})')
        order = [f'{s}_{k}' for s in (STACKS[p], STACKS[p + 2]) for k in range(4)]
        src = [re.fullmatch(r'(n_pvh_(\w\w_\d)__r\d+)\[0\]', x) for x in e.pin(t, 'in_valid').strip('{}').split(', ')][::-1]
        if any(x is None for x in src) or [x.group(2) for x in src] != order:
            raise ValueError(f'{t}: in_valid order')
        for pin, rng in (('in_valid', '0'), ('in_t', '14:1'), ('in_epoch', '30:15')):
            want = '{' + ', '.join(f'{x.group(1)}[{rng}]' for x in src[::-1]) + '}'
            if e.repin(t, pin, '{' + ', '.join(f'n_kvhb_ret_{n}[{rng}]' for n in order[::-1]) + '}') != want:
                raise ValueError(f'{t}: {pin} is not the lane of in_valid')
        for n, x in zip(order, src):
            e.cell('qkd_kv_lane_ring', f'kvhb_ret_{n}', [('ck', CK), ('n', fld(f'RET_PAD.{n}', 6)), ('d', f'{x.group(1)}[30:0]'),
                   ('q', e.wire(f'n_kvhb_ret_{n}', 31))], '#(.W(31), .NB(6))')
        rh = f'pvw_{p}__u_RH_r0'
        for h in ('a0', 'a1', 'b0', 'b1'):
            w = 290 if h[0] == 'a' else 258
            m = re.fullmatch(r'(\w+)\[257:0\]', e.pin(rh, h))
            q = e.wire(f'n_kvhb_rh_{p}_{h}', w)
            e.repin(rh, h, f'n_kvhb_rh_{p}_{h}[257:0]')
            if w == 290:
                if e.repin(rh, h + 'v', f'n_kvhb_rh_{p}_{h}[288:258]') != f'{m.group(1)}[288:258]' or \
                        e.repin(rh, h + 't', f'n_kvhb_rh_{p}_{h}[289]') != f'{m.group(1)}[289]':
                    raise ValueError(f'{rh}: {h} header bits')
            e.cell('qkd_kv_lane_ring', f'kvhb_rh_{p}_{h}', [('ck', CK), ('n', fld(f'RH_PAD.pair{p}.{h}', 6)), ('d', f'{m.group(1)}[{w - 1}:0]'),
                   ('q', q)], f'#(.W({w}), .NB(6))')
    # ---- attention hub: offsets as straps, start behind the root ----
    s = e.line('ahub')
    m = re.search(r"qkd_ahub_static_dw #\(\.Z_IN_STRIDE\(4\), \.AP_OFS\(64'b[01]{64}\), \.FR_OFS\(-7\)\)", s)
    if not m:
        raise ValueError('ahub parameters')
    e.sub('ahub', m.group(0), 'qkd_ahub_static_dw_st #(.Z_IN_STRIDE(4))')
    e.sub('ahub', 'n_ks_ahs__r50[', 'n_kvhb_ahs[', 6)
    e.sub('ahub', f'.ck({CK})', f'.ck({CK}), .strap_ofs_ap({{{", ".join(fld("AP_OFS." + x, 8) for x in STACKS[::-1])}}}), '
          f'.strap_ofs_fr({fld("FR_OFS", 8)})')
    e.cell('qkd_kv_hub_start', 'kvhb_start', [('ck', CK), ('lag', fld('HUB_START_DLY', 8)), ('i', 'n_ks_ahs__r44[164:0]'),
           ('o', e.wire('n_kvhb_ahs', 165))])
    for d in range(44, 50):                                  # the 6 registers now inside kvhb_start
        for k in range(5):
            i = e.at.pop(f'rly_ks_ahs_{d}__s{k}')
            if f'n_ks_ahs__r{d}[' not in e.lines[i] or f'n_ks_ahs__r{d + 1}[' not in e.lines[i]:
                raise ValueError(f'ks_ahs register {d}')
            e.lines[i] = None
        e.n[f'ks_ahs {d}'] = 5
    # ---- calendar ----
    e.module('kvs_attn', 'qkd_kvs_attn_fl', 'qkd_kvs_attn_fl_r18')
    old = e.pin('kvs_attn', 'i_ctl')
    e.sub('kvs_ctl', '.o_attn(n_ks_kvs_ctl__o_attn[108:0])', '.o_attn(n_ks_kvs_ctl__o_attn[109:0])')
    lanes = widen_chain(e, 'n_ks_kvs_ctl__o_attn', 109, 110)
    m = re.fullmatch(r'(\w+)\[108:0\]', old)
    if not m or m.group(1) not in lanes:
        raise ValueError(f'kvs_attn: i_ctl {old}')
    e.sub('kvs_attn', '#(.RETIRE_STATIC(1), .STATUS_DELAY(213))', '#(.RETIRE_STATIC(1))')     # the delay is a boot field now
    x = [fld('PV_START_FIX'), fld('STATUS_DELAY', 9), fld('PUB_GAP')] + [fld('STACK_ADD.' + q, 8) for q in STACKS[::-1]] + [fld('EXP_ADD'), fld('Z_ADD'), fld('SERVICE_PAD'),
         fld('D_RL_ADD', 9), fld('PV_LAG')]
    e.repin('kvs_attn', 'i_ctl', f'{m.group(1)}[109:0]')
    e.sub('kvs_attn', f'.ck({CK})', f'.ck({CK}), .cfg_x({{{", ".join(x)}}})')
    # ---- fault lock in front of the kv_flush lane ----
    fl = [e.pin('kvs_attn', q) for q in ('ufk_EN', 'ufk_ES', 'ufk_WN', 'ufk_WS', 'uff', 'ufp1', 'ufp0', 'ufh', 'ufs_EN', 'ufs_ES', 'ufs_WN', 'ufs_WS')]
    if e.pin('kvs_attn', 'rst_n') != RST:
        raise ValueError('kvs_attn reset')
    e.wire('n_kvhb_flush', 1)
    if e.repin('rly_pinfix_ks_kvs_ctl_oobs_kv_flush_local_0__s0', 'a', 'n_kvhb_flush[0]') != 'n_ks_kvs_ctl__oobs__kv_flush_local[0]':
        raise ValueError('kv_flush lane')
    e.cell('qkd_kv_flush_lock', 'kvhb_flush', [('ck', CK), ('rst_n', RST), ('arm', 'n_ks_host_static_setup_ready[0]'), ('f', '{' + ', '.join(fl) + '}'),
           ('flush_in', 'n_ks_kvs_ctl__oobs__kv_flush_local[0]'), ('flush_out', 'n_kvhb_flush[0]')], "#(.NF(12), .LOCK(12'h0ff))")   # ufk_* (bits 11:8) do not lock until a normal run has watched them (COORD 12-25)
    # ---- E read requests ----
    for p, s in enumerate(STACKS):
        o = OWN.format(s)
        rq = '{' + ', '.join(f'n_pvrq_{s}_{k}[14:0]' for k in (3, 2, 1, 0)) + '}'
        n = '{' + ', '.join(fld(f'E_DLY.{s}_{k}', 9) for k in (3, 2, 1, 0)) + '}'
        e.wire(f'n_kvhb_er_{s}', 48)
        e.cell('qkd_kv_er_launch', f'kvhb_er_{s}', [('ck', CK), ('n', n), ('rq', rq), ('er', f'n_kvhb_er_{s}[47:0]')])
        taps = []
        for pin, new in (('read_v', f'n_kvhb_er_{s}__r1[3:0]'), ('read_addr', f'n_kvhb_er_{s}__r1[47:4]')):
            tap = e.repin(o, pin, new)
            if not re.search(r'pvh_%s_3' % s, tap):
                raise ValueError(f'{o}: {pin} was {tap[:80]}')
            taps.append(tap.strip('{}'))
        e.wire(f'n_kvhb_er_{s}__r1', 48), e.wire(f'n_rly_kvhb_er_{s}_0__s1__spare', 24)
        ock = e.pin(o, 'ck')
        e.cell('qkd_kv_lane_end', f'kvhb_old_{s}', [('ck', ock), ('d', '{' + ', '.join(taps[::-1]) + '}')], '#(.W(48))')   # {read_addr, read_v}
        e.cell('qkd_rlys_36', f'rly_kvhb_er_{s}_0__s0', [('ck', ock), ('a', f'n_kvhb_er_{s}[35:0]'), ('b', f'n_kvhb_er_{s}__r1[35:0]')])
        e.cell('qkd_rlys_36', f'rly_kvhb_er_{s}_0__s1', [('ck', ock), ('a', '{' + ', '.join(["1'b0"] * 24) + f', n_kvhb_er_{s}[47:36]}}'),
               ('b', f'{{n_rly_kvhb_er_{s}_0__s1__spare[23:0], n_kvhb_er_{s}__r1[47:36]}}')])
    e.lines = [x for x in e.lines if x is not None]
    out = e.text()
    er_sources(out)
    open_inputs(out)
    return out, [i for i, _ in e.new if not i.startswith('rly_')], e.n


def er_sources(text):
    """each stack's owner 0 reads from the launch of hub_C and from nothing else: both or neither stops"""
    for s in STACKS:
        row = [x for x in text.split('\n') if f' {OWN.format(s)} (' in x]
        if len(row) != 1:
            raise ValueError(f'{s}: {len(row)} owner 0')
        pins = ' '.join(re.search(r'\.%s\((\{[^{}]*\}|[^(){}]*)\)' % q, row[0]).group(1) for q in ('read_v', 'read_addr'))
        old, new = bool(re.search(r'n_(?:rly_)?pvh_', pins)), pins == f'n_kvhb_er_{s}__r1[3:0] n_kvhb_er_{s}__r1[47:4]'
        launch = len(re.findall(r'\.er\(n_kvhb_er_%s\[47:0\]\)' % s, text))
        if old or not new or launch != 1:
            raise ValueError(f'E read of {s}: {"old V lane tap and " if old else ""}{"launch" if new else "no launch net"} at owner 0, {launch} launch cells')


def input_ports(rtl):
    """{module: input names} of one RTL text (ANSI headers of this lane's cells)"""
    res = {}
    rtl = re.sub(r'//[^\n]*', '', rtl)
    for m in re.finditer(r'\bmodule\s+(\w+)\s*(?:#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)\s*;', rtl):
        d, names = None, set()
        for x in re.sub(r'\[[^\]]*\]', ' ', m.group(2)).split(','):
            w = x.split()
            if w and w[0] in ('input', 'output', 'inout'):
                d = w[0]
            if w and d == 'input':
                names.add(w[-1])
        res[m.group(1)] = names
    return res


def open_inputs(text, rtl_dir=HERE.parents[4] / 'rtl' / 'qwen_sys' / 'kv_hubboot_20261225'):
    """no input of a cell from kv_hubboot_20261225 may stay open (an open arm pin of the fault lock is silent)"""
    ports = {}
    for f in sorted(Path(rtl_dir).glob('*.sv')):
        ports.update(input_ports(f.read_text()))
    n = 0
    for line in text.split('\n'):
        mod = line.split(None, 1)[0] if line.strip() else ''
        if mod in ports:
            n += 1
            bad = sorted(q for q in ports[mod] if not re.search(r'\.%s\(\s*[^)\s]' % q, line))
            if bad or not ports[mod]:
                raise ValueError(f'{line.split(" (.")[0][-60:]}: open inputs {bad}')
    if n < 36:
        raise ValueError(f'only {n} cells of kv_hubboot_20261225 found')


def derive_map(m, cells):
    m = json.loads(json.dumps(m))
    for c in cells:
        if c in m['parts']:
            raise ValueError(f'{c} already mapped')
        old = re.fullmatch(r'kvhb_old_(\w\w)', c)
        m['parts'][c] = [f'hg_{old.group(1)}_0', 'kvhb_old'] if old else [HUB_PART, c]
    return m


def gz(b):
    import io
    f = io.BytesIO()
    with gzip.GzipFile(fileobj=f, mode='wb', mtime=0, filename='') as z:
        z.write(b)
    return f.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--netlist')
    a = ap.parse_args()
    if a.netlist:
        raw = Path(a.netlist).read_bytes()
        er_sources((gzip.decompress(raw) if a.netlist.endswith('.gz') else raw).decode())
        print('E read: one source per stack')
        return 0
    raw = gzip.decompress(SRC.read_bytes())
    if hashlib.sha256(raw).hexdigest() != SRC_SHA:
        raise SystemExit('source netlist changed')
    text, cells, n = derive(raw.decode())
    mp = json.dumps(derive_map(json.loads(MAP.read_text()), cells), indent=1) + '\n'
    if a.check:
        ok = OUT.exists() and gzip.decompress(OUT.read_bytes()).decode() == text and OUTMAP.exists() and OUTMAP.read_text() == mp
        print('PASS' if ok else 'FAIL: stale')
        return 0 if ok else 1
    OUT.write_bytes(gz(text.encode()))
    OUTMAP.write_text(mp)
    print(f'{len(cells)} new cells, {len(n)} edited objects, netlist sha256 {hashlib.sha256(text.encode()).hexdigest()}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
