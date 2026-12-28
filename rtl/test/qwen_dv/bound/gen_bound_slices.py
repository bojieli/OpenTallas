#!/usr/bin/env python3
"""gen_bound_slices: the S8 slice row of tb_qfd_dv2 with the register stages of ONE bound latency table in its wires.

Stage-accurate, not netlist-accurate: the slice children are the unmodified RTL; every bound path becomes a plain register line of
the table's length (qc_bound_table.py; the slowest slice for the paths inside a slice, each hop its own length between slices).
The lane heads are the rebuilt ones (rtl/physical/qfd_dv_lane_h_su_waitp.sv): they wait what the start program loads (entry lane_boot).
The station gets a counter of the own words that wait for the neighbour (simulation only, in a copy; the RTL file stays as it is).

  python3 gen_bound_slices.py --table table.json --out DIR     -> DIR/{slices.sv, tb.sv, redstn2.sv, sim_table.json}
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ['rtl/qwen_dv/s5/s8/qfd_dv_s8_flat.sv', 'rtl/qwen_dv/s5/s8/qfd_dv_s8_ce.sv']
TB = 'rtl/test/qwen_dv/tb_qfd_dv2.sv'
STN = 'rtl/qwen_dv/qfd_dv_redstn2_regional.sv'
DLY = """
// one bound path: D plain registers (D = 0: a wire)
module qcb_dly #(parameter integer W = 1, parameter integer D = 0) (input wire ck, input wire [W-1:0] d, output wire [W-1:0] q);
    generate if (D == 0) begin : g0 assign q = d; end
    else begin : g
        reg [W-1:0] r [0:D-1]; integer i;
        initial for (i = 0; i < D; i = i + 1) r[i] = {W{1'b0}};
        always @(posedge ck) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
        assign q = r[D-1];
    end endgenerate
endmodule
"""


DLYV = """
// one bound path whose length differs by slice: n plain registers, n constant after boot (n = 0: a wire)
module qcb_dlyv #(parameter integer W = 1) (input wire ck, input wire [6:0] n, input wire [W-1:0] d, output wire [W-1:0] q);
    reg [W-1:0] m [0:127]; reg [6:0] p = 7'd0; integer i;
    initial for (i = 0; i < 128; i = i + 1) m[i] = {W{1'b0}};
    always @(posedge ck) begin m[p] <= d; p <= p + 7'd1; end
    wire [6:0] a = p - n;        // 7 bits: wraps with the write pointer
    assign q = n == 7'd0 ? d : m[a];
endmodule
"""


def stations(text, rows):
    """registers of the station paths, per slice (sid) and region, from the bind record (table entry station_regions).
    near / far words of both pairs: E(r) (the bind splits it into SKEW / HI_PAD inside the region: same result clock, other config window);
    result and neighbour-out words of all regions join on the lanes of region 0; scale table: regions 0..3 BT_LAT bt + 1, 4..7 as built"""
    if len(rows) != 12:
        raise SystemExit('station_regions: 12 slices wanted')

    def by_slice(f):
        x = [f(q) for q in rows]
        if min(x) < 0 or max(x) > 127:
            raise SystemExit(f'station register count out of range: {x}')
        return x[0] if len(set(x)) == 1 else '(' + ' : '.join(f"sid == 4'd{i} ? 7'd{y}" for i, y in enumerate(x)) + " : 7'd0)"
    out, n = [], 0
    for mod in re.split(r'(?m)^(?=module )', text):
        if not re.search(r'qfd_dv_s8_station_tail1(?:_nb0)?\s*(?:#\s*\([^;]*?\))?\s*u_r0\b', mod):
            out.append(mod)
            continue
        n += 1
        pre = ''
        for r in range(8):
            m = re.search(rf'^[ \t]*qfd_dv_s8_station_tail1(_nb0)?\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*u_r{r}\s*\(', mod, re.M)
            if not m:
                raise SystemExit(f'station region {r} not found')
            end = match(mod, m.end() - 1)
            body = mod[m.end():end]
            inp = dict.fromkeys(('rs_s_lo_p', 'rs_s_hi_p', 'rs_n_lo_p', 'rs_n_hi_p', 'rs_s_c_p', 'rs_n_c_p'), by_slice(lambda q: q['E'][r]))
            inp.update(dict.fromkeys(('cfg_v_p', 'cfg_mode_p', 'cfg_wsrc_p', 'cfg_nwords_p', 'cfg_sbase_p', 'cfg_kcm1_p'), by_slice(lambda q: q['cfg'][r])))
            inp['bt_q_p'] = by_slice(lambda q: q['bt'] if r < 4 else q['E'][r] - q['E'][0])
            if not m.group(1):
                inp.update(dict.fromkeys(('nb_d_p', 'nb_c_p'), by_slice(lambda q: q['nb_in'] + q['E'][r] - q['E'][0])))
            res = dict(r_d=by_slice(lambda q: q['E'][0] + q['bt'] + q['r_v'] - q['E'][r] - (q['bt'] if r < 4 else 0)),
                       nb_od=by_slice(lambda q: q['E'][0] + q['nb_out'] - q['E'][r]))
            decl = ''
            for port, d in list(inp.items()) + list(res.items()):
                c = list(re.finditer(r'\.' + port + r'\s*\(', body))
                if len(c) != 1:
                    raise SystemExit(f'u_r{r}: port {port} connected {len(c)} times')
                e = match(body, c[0].end() - 1)
                net, w = body[c[0].end():e], f'qcs_r{r}_{port}'
                i, o = (net, w) if port in inp else (w, net)
                decl += f'    wire [$bits({net})-1:0] {w};\n    qcb_dlyv #(.W($bits({net}))) u_{w} (.ck(ck), .n({d}), .d({i}), .q({o}));\n'
                body = body[:c[0].end()] + w + body[e:]
            bt = {q['bt'] for q in rows}
            if len(bt) != 1:
                raise SystemExit('different BT_LAT per slice: one parameter per module here')
            head = mod[m.start():m.end()]
            if r < 4:
                b = f'.BT_LAT({1 + bt.pop()})'
                head = re.sub(r'#\s*\(', f'#({b}, ', head, count=1) if m.group(2) else re.sub(rf'u_r{r}\s*\($', f'#({b}) u_r{r} (', head)
            mod = mod[:m.start()] + decl + head + body + mod[end:]
        # valid / index / last of region 0 at ctl, neighbour valid at ctl and at the output face
        for inst, ports in (('u_ctl', dict(r_v='r_v', r_idx='r_v', r_last='r_v', l9o_v='nb_v')),):
            m = re.search(rf'^[ \t]*qfd_\w+\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s*{inst}\s*\(', mod, re.M)
            end = match(mod, m.end() - 1)
            body, decl = mod[m.end():end], ''
            for port, key in ports.items():
                c = list(re.finditer(r'\.' + port + r'\s*\(', body))
                if len(c) != 1:
                    raise SystemExit(f'{inst}: port {port} connected {len(c)} times')
                e = match(body, c[0].end() - 1)
                net, w = body[c[0].end():e], f'qcs_{inst}_{port}'
                decl += f'    wire [$bits({net})-1:0] {w};\n    qcb_dlyv #(.W($bits({net}))) u_{w} (.ck(ck), .n({by_slice(lambda q: q[key])}), .d({net}), .q({w}));\n'
                body = body[:c[0].end()] + w + body[e:]
            mod = mod[:m.start()] + decl + mod[m.start():m.end()] + body + mod[end:]
        k = mod.count('.l9_c({oc0, ')
        if k > 1:
            raise SystemExit('neighbour output bus connected more than once')
        if k:
            i = mod.rindex('\n', 0, mod.rindex('qfd_', 0, mod.index('.l9_c({oc0, '))) + 1
            mod = mod[:i] + (f'    wire [1:0] qcs_oc0;\n    qcb_dlyv #(.W(2)) u_qcs_oc0 (.ck(ck), .n({by_slice(lambda q: q["nb_out"])}), .d(oc0), .q(qcs_oc0));\n'
                             ) + mod[i:].replace('.l9_c({oc0, ', '.l9_c({qcs_oc0, ', 1)
        out.append(mod)
    return ''.join(out), n


def paths(v):
    """instance pattern -> {port: stages}"""
    vm = max(v['lane_to_vm'], v['lane_to_ctl'], v['lane_to_stm'])
    if len({v['lane_to_vm'], v['lane_to_ctl'], v['lane_to_stm']}) != 1:
        raise SystemExit('lane_to_vm / ctl / stm differ: this model has one lane bus')
    lane = {p: vm for p in 'vm_we vm_waddr vm_wdata kv_we'.split()}
    red = v['adder_to_sc']
    if red != v['adder_to_ctl']:
        raise SystemExit('adder_to_sc / adder_to_ctl differ: this model has one adder bus')
    return {
        r'u_rp': dict(cmd_q=v['cmd_to_ctl'], chd_q=v['cmd_to_ctl']),
        r'u_ctl': dict(lane, kv_waddr=vm, kv_wdata=vm, red_we=red, red_addr=red, red_data=red, sc_w1_we=v['sc_to_ctl'],
                       sc_w1_addr=v['sc_to_ctl'], sc_w1_data=v['sc_to_ctl']),
        r'u_suvm': dict(lane, l_retire=vm, l_last=vm, l_fault=vm, su_cmd=v['ctl_to_su'], rd_v=red, red_busy=red, red_fault=red,
                        **{p: v['ctl_to_vm'] for p in 'w16_we w16_addr w16_data w1_we w1_addr w1_data tw_we tw_kind tw_addr tw_data'.split()}),
        r'u_lrly\d': dict(dict.fromkeys(('gb', 'gv', 'lv1', 'pd1'), v['su_to_lane']), **dict.fromkeys(('va_q', 'vb_q', 'vc_q', 'cr_q'), v['lane_loop'])),
        r'u_red': dict.fromkeys('l_ov l_out l_red0 l_redsq0 l_last0 l_raddr0'.split(), v['lane_to_adder']),
        r'u_sc': dict(red_we=red, red_addr=red, red_data=red, vm_we=vm, vm_win0=vm, vm_wdata0=vm),
        r'u_stm': {p: vm for p in ('vm_we', 'vm_waddr', 'vm_wdata')},
        r'u_fdn': dict.fromkeys(('own_ch', 'ag_own', 'cc_c', 'st_c'), v['ctl_to_out']),
    }


def match(s, i):
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == '(') - (s[j] == ')')
        if d == 0:
            return j
    raise SystemExit('unbalanced parentheses')


def rewrite(text, spec):
    """delay the named input ports of every matching instance"""
    out, pos, n = [], 0, {}
    names = '|'.join(spec)
    for m in re.finditer(r'^[ \t]*(?:qfd|ot)_\w+\s*(#\s*\()?', text, re.M):
        if m.start() < pos:
            continue
        i = m.end()
        if m.group(1):
            i = match(text, i - 1) + 1
        h = re.compile(r'\s*(' + names + r')\s*\(').match(text, i)
        if not h:
            continue
        end = match(text, h.end() - 1)
        key = next(k for k in spec if re.fullmatch(k, h.group(1)))
        body, pre = text[h.end():end], ''
        for port, d in spec[key].items():
            c = list(re.finditer(r'\.' + port + r'\s*\(', body))
            if len(c) != 1:
                raise SystemExit(f'{h.group(1)}: port {port} connected {len(c)} times')
            e = match(body, c[0].end() - 1)
            net, w = body[c[0].end():e], f'qcb_{h.group(1)}_{port}'
            pre += (f'    wire [$bits({net})-1:0] {w};\n    qcb_dly #(.W($bits({net})), .D({d})) u_{w} (.ck(ck), .d({net}), .q({w}));\n')
            body = body[:c[0].end()] + w + body[e:]
            n[(key, port)] = n.get((key, port), 0) + 1
        out += [text[pos:m.start()], pre, text[m.start():h.end()], body]
        pos = end
    text = ''.join(out) + text[pos:]
    text, k = re.subn(r'qfd_dv_lane_h_safe2 #\(\.MEMORY_ALIGNMENT\((\w+)\), \.MEMORY_READ_EXTRA\(S8_SRAM_MIF\)\) u_head(\d)',
                      r'qfd_dv_lane_h_su_waitp #(.MEMORY_ALIGNMENT(\1), .MEMORY_READ_EXTRA(1), .LANE_ID(\2)) u_head\2', text)
    # the die binds the adder with its parent registers (2 in, 3 out: 5 clocks, already in the calendar's slice ages)
    text, r = re.subn(r'\bqfd_dv_s5_red2_leaf u_red\b', 'qfd_dv_s5_red2p1_leaf u_red', text)
    if r != k // 8:
        raise SystemExit(f'{r} adders exchanged for {k // 8} slices')
    want = {(a, p) for a in spec for p in spec[a]}
    if set(n) != want or k % 8:
        raise SystemExit(f'not delayed: {sorted(want - set(n))}, lane heads {k}')
    return text


def bench(text, hops, nb_hop=None):
    """register lines between the slices: every chain input of a slice comes from its own line"""
    up = dict(cmdc=('cmd_i', 116, 'hop_cmd'), hrc=('hr_i', 453, 'hop_hr'), stu=('st_up_i', 1088, 'hop_st_up'), scu=('sc_up_i', 48, 'hop_sc_up'),
              chr=('ch_dn_i', 1038, 'hop_ret'))
    dn = dict(std_=('st_dn_i', 1088, 'hop_st_dn'), scd=('sc_dn_i', 48, 'hop_sc_dn'), cho=('ch_up_i', 1095, 'hop_ch_out'))
    pre = ''
    for net, (port, w, h) in list(up.items()) + list(dn.items()):
        a, off = ('k', 1) if net in up else ('k+1', 0)
        old = f'.{port}({net}[{a}])'
        if text.count(old) != 1:
            raise SystemExit(f'tb: {old} found {text.count(old)} times')
        text = text.replace(old, f'.{port}(qcb_{port})')
        edge = 'k == 0' if net in up else 'k == N - 1'
        tab = '{' + ', '.join(f"8'd{x}" for x in reversed(hops[h])) + '}'
        pre += (f'        localparam [87:0] H_{port} = {tab};\n        wire [{w-1}:0] qcb_{port};\n'
                f'        qcb_dly #(.W({w}), .D(({edge}) ? 0 : H_{port}[8*((k - {off}) % 11) +: 8])) u_qcb_{port} (.ck(ck), .d({net}[{a}]), .q(qcb_{port}));\n')
    if nb_hop:      # neighbour word: sender slice k - 1 -> receiver k
        old = '.l9_i(l9i)'
        if text.count(old) != 1:
            raise SystemExit(f'tb: {old} found {text.count(old)} times')
        text = text.replace(old, '.l9_i(qcb_l9i)')
        tab = '{' + ', '.join(f"8'd{x}" for x in reversed(nb_hop)) + '}'
        pre += (f'        localparam [95:0] H_l9 = {tab};\n        wire [513:0] qcb_l9i;\n'
                '        qcb_dly #(.W(514), .D(H_l9[8*k +: 8])) u_qcb_l9i (.ck(ck), .d(l9i), .q(qcb_l9i));\n')
    anchor = '        // slice instance (bound/gen'
    if text.count(anchor) != 1:
        raise SystemExit('tb: slice instance not found')
    return text.replace(anchor, pre + anchor)


LEAD = """`ifdef OT_SIM_LEAD_CHECK
    // u_h9 keeps 8 own words; a neighbour word 17 or more clocks late lets the ninth overwrite the first, and no fault is raised
    integer lead_max = 0;
    wire [4:0] lead_n = {1'b0, lead} + (own9 ? 5'd1 : 5'd0) - (v9_in ? 5'd1 : 5'd0);
    always @(posedge ck) if (sr_reset[16] && !cfg_final[21]) begin
        if (own9 && int'(lead_n) > lead_max) lead_max <= int'(lead_n);
        if (own9 && lead_n > 5'd8) $display("LEAD_OVERRUN %m waiting=%0d t=%0t", lead_n, $time);
    end
    final if (lead_max != 0) $display("LEAD_MAX %m %0d", lead_max);
`endif
"""


def lead_check(text):
    a = "        else lead <= lead + (own9 ? 4'd1 : 4'd0) - (v9_in ? 4'd1 : 4'd0);\n"
    if text.count(a) != 1:
        raise SystemExit('station: neighbour counter not found')
    return text.replace(a, a + LEAD)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--table', required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    t = json.loads(Path(a.table).read_text())
    v = {n: r['value'] for n, r in t['values'].items()}
    one = {n: max(x) for n, x in v.items() if isinstance(x, list) and len(x) == 12 and not n.startswith('st')}      # stations keep each slice's own values
    vm = max(one['lane_to_vm'], one['lane_to_ctl'], one['lane_to_stm'])
    one.update(lane_to_vm=vm, lane_to_ctl=vm, lane_to_stm=vm)
    red = max(one['adder_to_sc'], one['adder_to_ctl'])
    one.update(adder_to_sc=red, adder_to_ctl=red)
    a.out.mkdir(parents=True, exist_ok=True)
    spec = paths(one)
    parts = [rewrite((ROOT / f).read_text(), spec) for f in SRC]
    st = v.get('station_regions')
    if st is None:
        raise SystemExit('table without station_regions: the calendar counts station registers that this simulation would not have')
    got = [stations(x, st) for x in parts]
    if sum(k for _, k in got) != 4:
        raise SystemExit(f'stations of {sum(k for _, k in got)} slice modules, 4 wanted')
    (a.out / 'slices.sv').write_text(DLY + DLYV + '\n'.join(x for x, _ in got))
    (a.out / 'tb.sv').write_text(bench((ROOT / TB).read_text(), {n: x for n, x in v.items() if n.startswith('hop_')}, [q['nb_hop'] for q in st]))
    (a.out / 'redstn2.sv').write_text(lead_check((ROOT / STN).read_text()))
    # request path 0, answer path = lane_loop, WROM answer on the command bus (su_to_lane), one clock after VM / CROM
    w = 5 + one['lane_loop']
    t['lane_boot'] = [dict(lane=k, wait=w, req_pad=0, wrom_pad=one['lane_loop'] + 1 - one['su_to_lane']) for k in range(8)]
    one['lane_loop'] = w                                     # the head sends its requests 5 clocks later: calendar value
    for n, x in one.items():
        t['values'][n]['value'] = [x] * 12
    (a.out / 'sim_table.json').write_text(json.dumps(t, indent=1) + '\n')
    print(json.dumps(one))


if __name__ == '__main__':
    main()
