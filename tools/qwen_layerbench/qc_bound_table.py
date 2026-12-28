#!/usr/bin/env python3
"""qc_bound_table: the QC latency input table of one bind, for the token calendar (dv_lower / dv_layer, qc_token_calendar).

Reads the bind's own records (bus_groups.json landed depths, param_regen.json hook shapes) and writes ONE table
(opentallas.qwen.qc-bound-table.v1).  Every value carries its source and a status:
    BIND      registers between two pins in the bound plan (landed_stages), or a parameter the bind derived
    NEEDED    what the bound plan needs, while the built block does not have it (field 'requires')
    DOCUMENT  a figure taken from a text or a relative model, to be replaced by a measurement
Nothing defaults: a path that the bind does not have raises.  --extra adds / replaces values from a json of the same rows
(built tile latencies, a slice latency list) and an unknown name raises.

  python3 qc_bound_table.py BIND_DIR --extra extra.json --out table.json
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path

SCHEMA = 'opentallas.qwen.qc-bound-table.v1'
SLICES = ['W5', 'W4', 'W3', 'W2', 'W1', 'W0', 'E0', 'E1', 'E2', 'E3', 'E4', 'E5']
N = len(SLICES)
SKEW0 = 14
# The only column tile delay a final programme may have, and the register options of the two node tiles it was simulated with (source code,
# all 48 C16 clusters, QC-SIGN-B 2026-12-25).  Another option of nk / nl changes the delay: simulate again, then change this entry.
TILE_FINAL = dict(tile_added=12, tiles=dict(nk=dict(LQR=31, PINC=1, RSTP=3),
                  nl=dict(ICG=1, ICG_RRST=1, NKP=15, LQR=25, TOX=4)))   # TOX: added stages at t_out; LQR 25 without them computes wrong


class TableError(ValueError):
    pass


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Paths:
    """landed depth of every crossing: (source leaf.port, sink leaf.port, source slice, sink slice) -> {stages}"""

    def __init__(self, bg):
        self.t = collections.defaultdict(set)
        for g in bg['landing']:
            p = g['sink'].split('.')
            for m in g['members']:
                s = m['source'].split('.')
                self.t[('.'.join(s[-2:]), f'{p[-1]}.{m["sink_port"]}', self.slc(s[0]), self.slc(p[0]))].add((m['asbuilt_stages'], m['landed_stages']))
        # bits of one port with a fixed as-built offset (a word split over two depths) keep it: count from the earliest group
        for k, v in self.t.items():
            lo = min(x for x, _ in v)
            self.t[k] = {y - (x - lo) for x, y in v}

    @staticmethod
    def slc(n):
        return n[4:] if n.startswith('dvs_') else ''

    def all(self, src, dst, a='', c=None):
        v = self.t.get((src, dst, a, a if c is None else c))
        if not v:
            raise TableError(f'no crossing {src} -> {dst} ({a or "die"} -> {(a if c is None else c) or "die"}) in the bind')
        return v

    def mx(self, *k):
        return max(self.all(*k))


def row(value, source, status='BIND', **kw):
    return dict(value=value, source=source, status=status, **kw)


def build(bind_dir):
    b = Path(bind_dir)
    bg = json.loads((b / 'bus_groups.json').read_text())
    pr = json.loads((b / 'param_regen.json').read_text())['record']
    P = Paths(bg)
    v = {}

    def hop(name, up, *legs):
        """one figure a hop k (slice k <-> k + 1): the sum of its legs, each (source, sink, side) with side n = the hop's near
        slice, f = the far one, nf / fn = the crossing between them"""
        out = []
        for k in range(N - 1):
            n, f = SLICES[k], SLICES[k + 1]
            out.append(sum(P.mx(s, d, *{'n': (n,), 'f': (f,), 'nf': (n, f), 'fn': (f, n)}[w]) for s, d, w in legs))
        v[name] = row(out, 'bus_groups landed: ' + ' + '.join(f'{s}>{d}' for s, d, _ in legs), direction=up)
    hop('hop_cmd', 'W5 to E5', ('u_fdn.cmd_q', 'u_fup.cmd_q', 'n'), ('u_fup.cmd_o', 'u_fdn.cmd_i', 'nf'))
    hop('hop_hr', 'W5 to E5', ('u_fdn.hr_q', 'u_fup.hr_c', 'n'), ('u_fup.hr_o', 'u_fdn.hr_i', 'nf'))
    hop('hop_ret', 'W5 to E5', ('u_fdn.chd_q', 'u_fup.chr_c', 'n'), ('u_fup.ch_up_o', 'u_fdn.ch_dn_i', 'nf'))
    hop('hop_st_up', 'W5 to E5', ('u_stm.so_e', 'u_fup.st_up_c', 'n'), ('u_fup.st_up_o', 'u_fdn.st_up_i', 'nf'), ('u_fdn.sw_q', 'u_stm.sw_i', 'f'))
    hop('hop_st_dn', 'E5 to W5', ('u_stm.so_w', 'u_fdn.st_dn_c', 'f'), ('u_fdn.st_dn_o', 'u_fup.st_dn_i', 'fn'), ('u_fup.se_q', 'u_stm.se_i', 'n'))
    hop('hop_sc_dn', 'E5 to W5', ('u_sc.dn_o', 'u_fdn.sc_dn_c', 'f'), ('u_fdn.sc_dn_o', 'u_fup.sc_dn_i', 'fn'), ('u_fup.scd_q', 'u_sc.dn_i', 'n'))
    hop('hop_sc_up', 'W5 to E5', ('u_sc.up_o', 'u_fup.sc_up_c', 'n'), ('u_fup.sc_up_o', 'u_fdn.sc_up_i', 'nf'), ('u_fdn.scu_q', 'u_sc.up_i', 'f'))
    hop('hop_ch_out', 'E5 to W5', ('u_fdn.ch_dn_o', 'u_fup.ch_up_i', 'fn'), ('u_fup.chu_q', 'u_fdn.chu_q', 'n'))

    def loc(name, what, f, **kw):
        v[name] = row([f(s) for s in SLICES], 'bus_groups landed, per slice: ' + what, **kw)
    lanes = range(8)
    loc('cmd_to_ctl', 'u_fdn.cmd_q>u_rp.cmd_q', lambda s: P.mx('u_fdn.cmd_q', 'u_rp.cmd_q', s))
    loc('ctl_to_su', 'u_ctl.su_cmd>su', lambda s: max(x for (a, d, p, q), y in P.t.items() if a == 'u_ctl.su_cmd' and p == q == s for x in y))
    loc('su_to_lane', 'u_su8.gb>u_lrly*.gb', lambda s: max(P.mx('u_su8.gb', f'u_lrly{l}.gb', s) for l in lanes))

    def loop(s):
        r = []
        for l in lanes:
            r.append(P.mx(f'u_lrly{l}.va_addr', 'u_rda.d', s) + max(P.mx(f'u_o{x}.q', f'u_lrly{l}.v{x}_q', s) for x in 'abc'))
        return r
    loc('lane_loop', 'u_lrly.va_addr>u_rda.d + u_oa/ob/oc.q>u_lrly.va/vb/vc_q, slowest lane of the slice', lambda s: max(loop(s)))
    v['lane_loop'].update(status='NEEDED', requires='lane fix (QC-LANE-MEM): the bound lane cores wait MEMORY_READ_EXTRA 9; all 8 lanes brought to the slowest one')
    loc('lane_to_adder', 'u_lrly*.l_out>u_red.l_out', lambda s: max(P.mx(f'u_lrly{l}.l_out', 'u_red.l_out', s) for l in lanes))
    loc('lane_to_vm', 'u_lrly*.vm_waddr>u_vwa.d', lambda s: max(P.mx(f'u_lrly{l}.vm_waddr', 'u_vwa.d', s) for l in lanes))
    loc('lane_to_ctl', 'u_lrly*.kv_wdata>u_ctl.kv_wdata', lambda s: max(P.mx(f'u_lrly{l}.kv_wdata', 'u_ctl.kv_wdata', s) for l in lanes))
    loc('lane_to_stm', 'u_lrly*.vm_wdata>u_stm.vm_wdata', lambda s: max(P.mx(f'u_lrly{l}.vm_wdata', 'u_stm.vm_wdata', s) for l in lanes))
    loc('adder_to_sc', 'u_red.red_we>u_sc.red_we', lambda s: P.mx('u_red.red_we', 'u_sc.red_we', s))
    loc('adder_to_ctl', 'u_red.red_we>u_ctl.red_we', lambda s: P.mx('u_red.red_we', 'u_ctl.red_we', s))
    loc('ctl_to_vm', 'u_ctl.w16_we / w1_we>u_vwa.d', lambda s: max(P.mx('u_ctl.w16_we', 'u_vwa.d', s), P.mx('u_ctl.w1_we', 'u_vwa.d', s)))
    loc('sc_to_ctl', 'u_sc.w1_we>u_ctl.sc_w1_we', lambda s: P.mx('u_sc.w1_we', 'u_ctl.sc_w1_we', s))
    loc('ctl_to_out', 'u_ctl.own_ch>u_fdn.own_ch', lambda s: P.mx('u_ctl.own_ch', 'u_fdn.own_ch', s))
    loc('hr_to_tap', 'u_fdn.hr_q>u_tap.hr_q', lambda s: P.mx('u_fdn.hr_q', 'u_tap.hr_q', s))
    loc('tap_to_head', 'u_tap.hw>u_xh*.a_d', lambda s: max(P.mx('u_tap.hw', f'u_xh{c}.a_d', s) for c in range(4)))
    # result stations: hook record E(r) (column head output -> station) + the r_d lane; the STN config lane of each region
    tr = pr['qc_fabric_transport']['slices']
    res, cfg, busy, near = [], [], [], []
    for s in SLICES:
        q = tr[s]['regions']
        bx = int(tr[s].get('bt_lat', 1)) - 1
        R, W, B, Q = [], [], [], []
        for r in range(8):
            x = q[str(r)]
            c = P.all('u_ctl.stn_cfg', f'u_r{r}.cfg_v_p', s)
            if len(c) != 1:
                raise TableError(f'{s} region {r}: STN config depths {sorted(c)}')
            c = next(iter(c))
            R.append(x['E'] + P.mx(f'u_r{r}.r_d', 'u_ctl.r_d', s))
            W.append(min(x['E'] + SKEW0 - x['SKEW_S'], x['E'] - x['HI_PAD'] + SKEW0 - x['SKEW_N'], x['E'] - x['HI_PAD']) - c)
            B.append(x['E'] - c)
            Q.append(max(x['E'] + SKEW0 - x['SKEW_S'], x['E'] - x['HI_PAD'] + SKEW0 - x['SKEW_N']) - c)
        res.append(max(R) + bx)
        cfg.append(min(W))
        busy.append(max(B) + bx)
        near.append(max(Q))
    h = 'param_regen qc_fabric_transport E(r) (column head output to station)'
    v['stn_result'] = row(res, h + ' + bus_groups u_r*.r_d>u_ctl.r_d + bt_lat - 1, slowest region')
    v['stn_cfg'] = row(cfg, h + ' first word of any region - its config lane')
    v['stn_near'] = row(near, h + ' last near word of any region - its config lane')
    v['stn_busy'] = row(busy, h + ' - config lane + bt_lat - 1')
    # the same record per region, for a simulation that has these registers in the slices (gen_bound_slices.stations)
    st = []
    for i, s in enumerate(SLICES):
        E = [tr[s]['regions'][str(r)]['E'] for r in range(8)]
        nb = 'u_fdn.l9_r0', 'u_r0.nb_d_p'
        st.append(dict(E=E, cfg=[P.mx('u_ctl.stn_cfg', f'u_r{r}.cfg_v_p', s) for r in range(8)], bt=int(tr[s].get('bt_lat', 1)) - 1,
                       r_v=P.mx('u_r0.r_v', 'u_ctl.r_v', s), nb_out=P.mx('u_r0.nb_oc', 'u_fup.l9_c', s), nb_v=P.mx('u_r0.nb_oc', 'u_ctl.l9o_v', s),
                       nb_in=P.mx(*nb, s) if (*nb, s, s) in P.t else 0,
                       nb_hop=max([P.mx('u_fup.l9_o', 'u_fdn.l9_i', x, s) for x in SLICES if ('u_fup.l9_o', 'u_fdn.l9_i', x, s) in P.t] or [0])))
    # level 9 pairs: neighbour word against the receiver's own word (output lane + hop + input lane, x wave of both slices)
    hop = v['hop_hr']['value']
    nb = [0] * 12
    for r, snd in ((1, 0), (3, 2), (5, 4), (6, 7), (8, 9), (10, 11)):
        x = st[snd]['E'][0] + st[snd]['nb_out'] + st[r]['nb_hop'] + st[r]['nb_in'] - st[r]['E'][0] + sum(hop[:snd]) - sum(hop[:r])
        if x < 0:
            raise TableError(f'{SLICES[r]}: neighbour word {-x} clocks before the own word (the station counts that as a fault)')
        nb[r] = x
    v['stn_nb'] = row(nb, 'station_regions + hop_hr: neighbour word later than the own word, against as built')
    v['station_regions'] = row(st, 'param_regen qc_fabric_transport E(r) + bus_groups landed, region 0 lanes; the other regions join on them')
    for n, s, d, a, c in (('ctlm_cmd', 'tt_ctlm.cmd', 'u_fdn.cmd_i', '', 'W5'), ('ctlm_hr', 'tt_ctlm.hr', 'u_fdn.hr_i', '', 'W5'),
                          ('ctlm_tl', 'tt_ctlm.tl', 'u_fdn.st_up_i', '', 'W5'),
                          ('to_collective', 'u_fdn.ch_dn_o', 'u_collective.in_data', 'W5', ''),
                          ('from_collective', 'u_collective.out_data', 'u_fdn.ch_dn_i', '', 'W5')):
        v[n] = row(P.mx(s, d, a, c), f'bus_groups landed: {s}>{d}')
    st = [k for k in P.t if k[2] == 'W5' and k[3] == '']
    for n, end in (('from_slices_ss', '.ss'), ('from_slices_ag', '.ag')):
        k = [x for x in st if x[1].startswith('tt_ctlm' + end)]
        if not k:
            raise TableError(f'no crossing to tt_ctlm{end}*')
        v[n] = row(max(max(P.t[x]) for x in k), f'bus_groups landed: {k[0][0]}>{k[0][1]}')
    k = [x for x in st if x[1].endswith('.dd_i')]
    v['to_native'] = row(max(max(P.t[x]) for x in k), 'bus_groups landed: u_fdn.ch_dn_o>native59.dd_i')
    k = [x for x in P.t if x[3] == 'W5' and x[2] == '' and x[0].endswith('.dr_o') and x[1] == 'u_fdn.ch_dn_i']
    v['from_native'] = row(max(max(P.t[x]) for x in k), 'bus_groups landed: native59.dr_o>u_fdn.ch_dn_i')
    cal = pr['calendar']
    v['collective_ls'] = row(cal['LS'], 'param_regen calendar LS = max over the 3 ports')
    v['collective_lu'] = row(cal['LU'], 'param_regen calendar LU')
    v['embed_dro'] = row(pr['embed_transport']['dr_o_added_edges'], 'param_regen embed_transport')
    return dict(schema=SCHEMA, tool='tools/qwen_layerbench/qc_bound_table.py', slices=SLICES,
                sources={f: sha(b / f) for f in ('bus_groups.json', 'param_regen.json')}, values=v)


def apply_extra(t, path):
    """rows {name: {value, source, status[, op]}}; op 'add' adds to the bind value (scalar on a list = every slice).  A new name needs
    'new': true, so that a misspelt name cannot pass."""
    ex = json.loads(Path(path).read_text())
    for n, r in ex['values'].items():
        for f in ('value', 'source', 'status'):
            if f not in r:
                raise TableError(f'extra {n}: no {f}')
        if n not in t['values']:
            if not r.get('new'):
                raise TableError(f'extra {n}: not a value of the table (new: true to add one)')
            t['values'][n] = {k: x for k, x in r.items() if k != 'new'}
            continue
        o = t['values'][n]
        if r.get('op') == 'add':
            a, b = o['value'], r['value']
            if isinstance(a, list):
                b = b if isinstance(b, list) else [b] * len(a)
                if len(b) != len(a):
                    raise TableError(f'extra {n}: {len(b)} values for {len(a)}')
                val = [x + y for x, y in zip(a, b)]
            else:
                val = a + b
            t['values'][n] = dict(o, value=val, source=o['source'] + ' + ' + r['source'], added=dict(value=r['value'], status=r['status']))
        else:
            t['values'][n] = dict(r, replaces=o['value'])
    t['sources'][Path(path).name] = sha(path)
    return t


def final_errors(t):
    """why a table may not make a FINAL programme (empty = it may): tile delay and node tile options as simulated, both given by the bind"""
    e = []
    r = t['values'].get('tile_added')
    if not r:
        e.append('no tile_added')
    elif type(r['value']) is not int or r['value'] != TILE_FINAL['tile_added']:
        e.append(f'tile_added {r["value"]!r}, simulated: {TILE_FINAL["tile_added"]}')
    b = t.get('tiles') or {}
    for n, want in TILE_FINAL['tiles'].items():
        if not b.get(n):
            e.append(f'no options of the bound {n} (--tiles)')
        elif b[n] != want:
            e.append(f'bound {n} {b[n]}, simulated: {want}')
    return e


def check_final(t):
    e = final_errors(t)
    if e:
        raise TableError('no final programme from this table: ' + '; '.join(e))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('bind_dir')
    ap.add_argument('--extra', action='append', default=[])
    ap.add_argument('--tiles', help='json {"nk": {option: value}, "nl": {...}}: register options of the node tiles that are bound')
    ap.add_argument('--final', action='store_true', help='stop unless the table may make a final programme (check_final)')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    t = build(a.bind_dir)
    for e in a.extra:
        apply_extra(t, e)
    if a.tiles:
        t['tiles'] = json.loads(Path(a.tiles).read_text())
        t['sources'][Path(a.tiles).name] = sha(a.tiles)
    if a.final:
        check_final(t)
    Path(a.out).write_text(json.dumps(t, indent=1) + '\n')
    for n, r in t['values'].items():
        print(f'{n:16} {r["status"]:9} {r["value"]}')


if __name__ == '__main__':
    main()
