#!/usr/bin/env python3
"""Cut the hub_C boot value cells and everything they touch out of a KV die netlist: hubboot_sub.py NETLIST[.gz] OUT.sv [swap|xtap|field|flush]
The cut netlist lines are used unchanged (last argument: one wiring fault for a red control)."""
import gzip
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(HERE / 'tools/qwen_kv_die')]
import kv_hub_boot_fields as F
raw = Path(sys.argv[1]).read_bytes()
lines = (gzip.decompress(raw) if sys.argv[1].endswith('.gz') else raw).decode().split('\n')
rx = re.compile(r'^  (\w+) (?:#\(.*?\)\) |#\([^()]*\) )?(\w+) \(\.')
keep = re.compile(r'kvhb_\w+|kvs_attn|kvs_ctl|ahub|pvw_[01]__u_(ctl|RH_r0)|rly_(pinfix_)?ks_age_pv_\w+|rly_(pinfix_)?ks_kvs_ctl_+o_attn_\w+|rly_kvhb_\w+|'
                  r'rly_(pinfix_)?ks_ahs_\w+|rly_pinfix_ks_kvs_ctl_oobs_kv_flush_local_0__s0|astk_[EW][NS]__u_strip_g_er_chain_u_er_g_owner_0__u_owner')
ins = {}
for s in lines:
    m = rx.match(s)
    if m and keep.fullmatch(m.group(2)):
        ins[m.group(2)] = s
mode = sys.argv[3] if len(sys.argv) > 3 else ''


def cut(i, a, b):
    assert ins[i].count(a) == 1, (i, a)
    ins[i] = ins[i].replace(a, b)


if mode == 'swap':                                       # the two top bits of age_pv exchanged at the tiles
    for i, a, b in (('pvw_0__u_ctl', '[16], ', '[17], '), ('pvw_1__u_ctl', '[17], ', '[16], ')):
        cut(i, a, b)
if mode == 'field':                                      # EXP_ADD and Z_ADD exchanged at the calendar
    k = {f[0]: i for i, f in enumerate(F.FIELDS)}
    a, b = (f'n_kvhb_f[{10 * k[n] + 9}:{10 * k[n]}]' for n in ('EXP_ADD', 'Z_ADD'))
    cut('kvs_attn', f'{a}, {b}', f'{b}, {a}')
if mode == 'xtap':                                       # E read of WN and WS exchanged
    for i, a, b in (('kvhb_er_WS', 'n_pvrq_WS_1', 'n_pvrq_WN_1'),):
        cut(i, a, b)
if mode == 'flush':                                      # one fault not connected
    cut('kvhb_flush', 'n_ks_af_ufp1[0]', "1'b0")
body = '\n'.join(ins.values())
used = set(re.findall(r'\bn_\w+', body))
wires = [s.replace('  wire ', '  logic ', 1) for s in lines if s.startswith('  wire [') and s.split()[-1].rstrip(';') in used]
v = {n: lo + (i * 37 + 11) % (hi - lo + 1) for i, (n, lo, hi) in enumerate(F.FIELDS)}
flt = re.search(r'\.f\(\{([^}]*)\}\)', next(s for s in lines if ' kvhb_flush (' in s)).group(1).split(', ')[::-1]
w = {n: re.search(r'\.in_valid\(\{([^}]*)\}|', ins[n]) for n in ()}
# a fault net that a unit of the cut drives itself: the lock's pin gets its own bench net (the only line of the cut that is changed)
drv = [n for n in flt if re.search(r'\.fault\(%s\)' % re.escape(n), body)]
for n in drv:
    ln = ins['kvhb_flush']
    body = body.replace(ln, ln.replace(n, 'tb_' + n.replace('[0]', '') + '[0]'))
    flt[flt.index(n)] = 'tb_' + n
    wires.append(f"  logic [0:0] tb_{n.replace('[0]', '')};")
print('bench nets at the lock:', drv)
out = ['`timescale 1ns/1ps', 'module sub;'] + wires + [body, 'endmodule', 'package hbv;', f'localparam integer NF={len(F.FIELDS)};',
       'localparam integer V[0:NF-1]=\'{' + ','.join(str(v[f[0]]) for f in F.FIELDS) + '};']
out += [f"localparam integer I_{f[0].replace('.', '_')}={i};" for i, f in enumerate(F.FIELDS)] + ['endpackage']
lane = {}                                                # header lanes end at the control tiles, no pad between
for p in (0, 1):
    for n in re.search(r'\.in_valid\(\{([^}]*)\}', ins[f'pvw_{p}__u_ctl']).group(1).split(', '):
        m = re.fullmatch(r'(n_pvh_(\w\w_\d)__r\d+)\[0\]', n)
        lane[m.group(2)] = m.group(1)
ret = [lane[f'{st}_{k}'] for st in F.STACKS for k in range(4)]
rh = [re.search(r'\.d\((\w+)\[\d+:0\]\)', ins[f'kvhb_rh_{p}_{h}']).group(1) for p in (0, 1) for h in ('a0', 'a1', 'b0', 'b1')]
out += ['`define SET_PVH(D) begin ' + ' '.join(f's.{n}=D[{i}];' for i, n in enumerate(ret)) + ' end',
        '`define SET_RQ(D) begin ' + ' '.join(f's.n_pvrq_{st}_{k}=D[{4 * i + k}];' for i, st in enumerate(F.STACKS) for k in range(4)) + ' end',
        '`define SET_RH(D) begin ' + ' '.join(f's.{n}=296\'(D[{i}]);' for i, n in enumerate(rh)) + ' end',
        '`define SET_FLT(D) begin ' + ' '.join(f's.{n}=D[{i}];' for i, n in enumerate(flt)) + ' end',
        '`define GET_ER(D) begin ' + ' '.join(
            f'D[{4 * i + k}]={{s.astk_{st}__u_strip_g_er_chain_u_er_g_owner_0__u_owner.read_addr[{11 * k}+:11],s.astk_{st}__u_strip_g_er_chain_u_er_g_owner_0__u_owner.read_v[{k}]}};'
            for i, st in enumerate(F.STACKS) for k in range(4)) + ' end']
Path(sys.argv[2]).write_text('\n'.join(out) + '\n')
print(len(ins), 'instances')
