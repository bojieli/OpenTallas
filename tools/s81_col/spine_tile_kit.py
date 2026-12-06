#!/usr/bin/env python3
"""Spine tile kit builder (COL-SPINE2): port of the h9r2 prep scripts (mps.py / gw.py / posthook) to any spine kind.

Inputs (all paths given on the command line, nothing is hard-coded to a host):
  --work    spine cut work dir of one kind (kinds/<kind>/work): spine_rtl/<kind>.sv, <kind>_bound.sv, <kind>_buses.sv, bus_map.json
  --tmpl    a spine tile kit dir that already generated through gen.py phys once: mini_spine.json (floorplan template),
            rtlkit/ (support RTL), genenv.sh
  --kind    ot_s81_spine_h10r2   --tmpl-kind ot_s81_spine_h9r2
  --out     output dir: <out>/rtlkit, <out>/mini_spine.json, <out>/genenv.sh, <out>/gen.sh
The floorplan of the template is reused module-for-module: hard cores are mapped to the new kind's instances by (module, sorted
instance number); stations map by sorted number and payload suffix.  Buses are regenerated from bus_map.json: all input buses
except frame_in are merged into one misc_in (as the template does), faces are the template faces.
"""
import argparse, json, re, shutil, os, copy, sys

FACE = {'frame_in': 'S', 'misc_in': 'S', 'rst_to_tiles': 'N', 'frame_out': 'N', 'rst_out': 'N', 'misc_out': 'N',
        'xa_out': 'W', 'xb_out': 'W', 'cc_out': 'W', 'payload_out': 'W', 'ccr_out': 'W'}
MERGE_IN = ['misc_in', 'lane_w_in', 'lane_r_in', 'es_in', 'rt_a_in', 'rt_bsk_in', 'rt_b_in']
ORDER = ['frame_in', 'misc_in', 'rst_to_tiles', 'frame_out', 'rst_out', 'misc_out', 'xa_out', 'xb_out', 'cc_out', 'payload_out', 'ccr_out']


def instnum(s):
    m = re.search(r'u_(?:n|t)(\d+)', s)
    return int(m[1])


def map_cores(tmpl_hc, new_cores):
    """tmpl_hc: list of template hard-core dicts; new_cores: {inst: module}. Returns {tmpl_inst: new_inst}."""
    mp = {}
    bymod = {}
    for h in tmpl_hc:
        bymod.setdefault(h['module'], []).append(h['inst'])
    nbymod = {}
    for i, m in new_cores.items():
        nbymod.setdefault(m, []).append(i)
    assert sorted(bymod) == sorted(nbymod) and all(len(bymod[m]) == len(nbymod[m]) for m in bymod), (
        {m: len(v) for m, v in bymod.items()}, {m: len(v) for m, v in nbymod.items()})
    key = lambda s: (instnum(s), s.endswith('__payload'))
    for m in bymod:
        for a, b in zip(sorted(bymod[m], key=key), sorted(nbymod[m], key=key)):
            mp[a] = b
    return mp


def core_modules(bound_sv):
    txt = open(bound_sv).read()
    res = {}
    for m in re.finditer(r'^\s*(dsfd_node_\w+|ot_s81_sstn_\w+)\s+(?:#\([^;]*?\)\s*)?(u_\w+)\s*\(', txt, re.M):
        res[m[2]] = m[1]
    return res


def newc_for_clk(sr, K):
    return core_modules(sr + '/%s_bound.sv' % K)


def build_buses(busmap, outline, tmpl_buses):
    groups = {}
    for k, e in busmap.items():
        d, name = k.split('_', 1)
        groups.setdefault(name, []).append((d, e))
    merged = {}
    for name in groups:
        tgt = 'misc_in' if name in MERGE_IN else name
        merged.setdefault(tgt, []).append((name, groups[name][0][0], groups[name][0][1]))
    tface = {b['name'].split('_', 1)[1]: b['face'] for b in tmpl_buses}
    LEN = {'W': outline[1], 'E': outline[1], 'N': outline[0], 'S': outline[0]}
    byface = {}
    for name in [n for n in ORDER if n in merged] + [n for n in merged if n not in ORDER]:
        byface.setdefault(tface.get(name, FACE.get(name, 'N')), []).append(name)
    buses = []
    for f, names in byface.items():
        ent = []
        for n in names:
            w = sum(e['width'] for _, _, e in merged[n])
            d = {'input': 'in', 'output': 'out'}[merged[n][0][1]]
            port = ('i_' if d == 'in' else 'o_') + n
            ent.append((n, d, port, w))
        tot = sum(w for *_, w in ent)
        lo, hi = 20.0, LEN[f] - 20.0
        per = (hi - lo) / tot
        x = lo
        for n, d, port, w in ent:
            ww = max(w * per, 1.6)
            buses.append(dict(dir=d, face=f, kind='data', layers=(['M6', 'M4'] if f in 'EW' else ['M7', 'M5', 'M3']),
                              name=port, order='lsb_low', width=w, window_um=[round(x, 3), round(x + ww, 3)]))
            x += ww + 0.1
        assert x - 0.1 <= LEN[f] - 20.0 + 1e-6 or tot * 0 == 0
    return buses


def merge_wrapper(txt, busmap, kind_old, kind_new):
    """Merge the non-frame input buses of the generated bus wrapper into one i_misc_in (template convention)."""
    parts = []  # (name, width) in merge order
    off = {}
    o = 0
    for n in MERGE_IN:
        k = 'input_' + n
        if k in busmap:
            off[busmap[k]['port']] = o
            o += busmap[k]['width']
    W = o
    # port declarations
    lines = txt.split('\n')
    out = []
    done = False
    for ln in lines:
        m = re.match(r'\s*input wire \[(\d+):0\] (i_\w+),?$', ln)
        if m and m[2] in off:
            if not done:
                out.append('    input wire [%d:0] i_misc_in,' % (W - 1))
                done = True
            continue
        out.append(ln)
    txt = '\n'.join(out)

    def sl(m):
        name, hi, lo = m[1], int(m[2]), int(m[3])
        if name not in off:
            return m[0]
        return 'i_misc_in[%d:%d]' % (hi + off[name], lo + off[name])
    txt = re.sub(r'\b(i_(?:misc_in|lane_w_in|lane_r_in|es_in|rt_a_in|rt_bsk_in|rt_b_in))\[(\d+):(\d+)\]', sl, txt)
    return txt


def lift_edge_clock(txt, busmap, name):
    """Forwarded (PHY-edge) input clock of a clock-landing spine: the cut puts i_<name> on one bit of an input bus, where gen.py would
    constrain it as data and leave its flops without a clock (SPINE-H10 12-06: build stopped at OT_VCLK_MEASURED_HOLD, 8 registers
    without a clock).  Make it a scalar port <name> of the wrapper, drop the bit from the bus (higher slices move down by one) and from
    bus_map.  -> new wrapper text; busmap is edited in place."""
    net = 'i_' + name
    key = [k for k, e in busmap.items() if k.startswith('input_') and any(n[0] == net for n in e['nets'])]
    assert len(key) == 1, (name, key)
    e = busmap[key[0]]; port = e['port']
    bit, w = next((n[1], n[2]) for n in e['nets'] if n[0] == net)
    assert w == 1, (name, w)
    line = '    wire %s = %s[%d:%d];\n' % (net, port, bit, bit)
    assert txt.count(line) == 1, line
    txt = txt.replace(line, '    wire %s = %s;\n' % (net, name))

    def sl(m):
        hi, lo = int(m[1]), int(m[2])
        assert not (lo <= bit <= hi), (name, hi, lo)
        return '%s[%d:%d]' % (port, hi - 1, lo - 1) if lo > bit else m[0]
    txt = re.sub(re.escape(port) + r'\[(\d+):(\d+)\]', sl, txt)
    decl = '    input wire [%d:0] %s,\n' % (e['width'] - 1, port)
    assert txt.count(decl) == 1, decl
    txt = txt.replace(decl, '    input wire %s,\n' % name + ('    input wire [%d:0] %s,\n' % (e['width'] - 2, port) if e['width'] > 2 else '    input wire [0:0] %s,\n' % port))
    e['width'] -= 1
    e['nets'] = [[n[0], n[1] - (1 if n[1] > bit else 0), n[2]] for n in e['nets'] if n[0] != net]
    return txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True)
    ap.add_argument('--tmpl', required=True)
    ap.add_argument('--kind', required=True)
    ap.add_argument('--tmpl-kind', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--n-tap-clks', type=int, default=5, help='clk_t1..N tile tap ports (plan contract; PORT_BIND needs them)')
    ap.add_argument('--outline', default=None, help='W,H um (default: template outline)')
    ap.add_argument('--edge-clock', action='append', default=[], metavar='NAME=X,Y',
                    help='forwarded input clock of a clock-landing spine (e.g. fclk_in_cland_dn_0): scalar port + plan clock.edge_clocks tap at X,Y um')
    a = ap.parse_args()
    K, TK = a.kind, a.tmpl_kind
    T, TT = K + '__t1', TK + '__t1'
    os.makedirs(a.out + '/rtlkit', exist_ok=True)
    sr = a.work + '/spine_rtl'
    busmap = json.load(open(sr + '/bus_map.json'))
    # --- RTL kit
    for f in os.listdir(a.tmpl + '/rtlkit'):
        if f.startswith(TT) or f == 'files.f':
            continue
        shutil.copy(a.tmpl + '/rtlkit/' + f, a.out + '/rtlkit/' + f)
    w = open(sr + '/%s_buses.sv' % K).read()
    edge = [(x.split('=')[0], [float(v) for v in x.split('=')[1].split(',')]) for x in a.edge_clock]
    for nm, _ in edge:
        w = lift_edge_clock(w, busmap, nm)
    w = merge_wrapper(w, busmap, TK, K)
    w = w.replace('module %s (' % K, 'module %s (' % T).replace('%s_bound u_bound' % K, '%s_bound u_bound' % T)
    b = open(sr + '/%s_bound.sv' % K).read().replace('module %s_bound (' % K, 'module %s_bound (' % T)
    open(a.out + '/rtlkit/%s_bound.sv' % T, 'w').write(b)
    ncore = len(newc_for_clk(sr, K))
    extra = ''.join('    input wire clk_c%d,\n' % i for i in range(ncore)) + ''.join('    input wire clk_t%d,\n' % i for i in range(1, a.n_tap_clks + 1))
    w = w.replace('    input wire clk,\n', '    input wire clk,\n' + extra, 1)
    open(a.out + '/rtlkit/%s.sv' % T, 'w').write(w)
    kit = os.path.abspath(a.out + '/rtlkit')
    names = [T + '.sv', T + '_bound.sv'] + sorted(f for f in os.listdir(a.out + '/rtlkit') if f not in (T + '.sv', T + '_bound.sv', 'files.f'))
    # keep the template order (spine first, bind_cells, reset_sync, rom bb, rly masters, pl_seam)
    tf = [os.path.basename(l.strip()) for l in open(a.tmpl + '/rtlkit/files.f') if l.strip()]
    order = [T + '.sv', T + '_bound.sv'] + [x for x in tf if x in names and not x.startswith(TT)]
    open(a.out + '/rtlkit/files.f', 'w').write('\n'.join(kit + '/' + x for x in order) + '\n')
    # --- plan
    P = json.load(open(a.tmpl + '/mini_spine.json'))
    t = P['partition_types'][TT]
    newc = core_modules(sr + '/%s_bound.sv' % K)
    newc = {'u_r2.' + re.sub(r'^u_u_', 'u_', i).replace('_payload', '__payload'): m for i, m in newc.items()}
    mp = map_cores(t['hard_cores'], newc)
    pat = re.compile(r'u_r2\.u_(?:n|t)\d+(?:__payload)?(?![\w])')
    phys = {'u_bound.' + re.sub(r'^u_r2\.u_', 'u_u_', k).replace('__payload', '_payload'):
            'u_bound.' + re.sub(r'^u_r2\.u_', 'u_u_', v).replace('__payload', '_payload') for k, v in mp.items()}
    ppat = re.compile(r'u_bound\.u_u_(?:n|t)\d+(?:_payload)?(?![\w])')
    def jt(o):
        s = json.dumps(o)
        s = pat.sub(lambda m: mp.get(m[0], m[0]), s)
        s = ppat.sub(lambda m: phys.get(m[0], m[0]), s)
        return json.loads(s)
    t = jt(t)
    t['hard_cores'].sort(key=lambda h: h['inst'])
    outline = [float(v) for v in a.outline.split(',')] if a.outline else t['outline_um']
    t['outline_um'] = outline
    t['buses'] = build_buses(busmap, outline, t['buses'])
    bind = {'clk': 'clk'}
    bind.update({bb['name']: 'bus:' + bb['name'] for bb in t['buses']})
    for nm, xy in edge:
        bind[nm] = nm
    if edge:
        t['clock']['edge_clocks'] = [dict(port=nm, period_mult=1, tap_um=xy, note='forwarded clock of the landing monitor in this spine (as-built region port)') for nm, xy in edge]
    t['contents'] = [dict(bind=bind, inst='u_r2', module=K, note='SPINE of region r2 (as built)', status='new')]
    t['note'] = 'COL-SPINE2 spine tile %s derived by tools/s81_col/spine_tile_kit.py from template %s floorplan' % (K, TK)
    P = jt(P)
    t0 = P['partition_types'].pop(TT)
    P['partition_types'] = {}
    t['module'] = T
    P['partition_types'][T] = t
    P['die']['outline_um'] = outline
    P['die']['label'] = 'S81 SPINE %s isolated G0 context' % K[len('ot_s81_spine_'):]
    tw = P['clock'].get('tap_window')
    if tw and TT in tw.get('per_type_ps', {}):
        tw['per_type_ps'][T] = tw['per_type_ps'].pop(TT)
    P['partitions'] = [dict(name='sp0', type=T, orient='R0', origin_um=[0, 0])]
    ports = []
    lanes = []
    for bb in t['buses']:
        n = bb['name']
        a_ = dict(part='@die', bus=n)
        z = dict(part='sp0', bus=n)
        ports.append(dict(id='p_' + n, kind='data', width=bb['width'], src=a_ if bb['dir'] == 'in' else z, dst=z if bb['dir'] == 'in' else a_))
        lanes.append(dict(id='l_' + n, ports=['p_' + n], fixed_cycles=0))
    P['lanes'] = lanes
    P['ports'] = ports
    P['census'] = []
    if 'latency' in P:
        P['latency'] = {k: (v if k != 'lanes' else {l['id']: dict(cycles=1, stations=0, boundary=1, faces=1, fixed=0, natural=1, pad=0, param='LAT_' + l['id'].upper()) for l in lanes}) for k, v in P['latency'].items()}
    json.dump(P, open(a.out + '/mini_spine.json', 'w'), indent=1)
    shutil.copy(a.tmpl + '/genenv.sh', a.out + '/genenv.sh')
    json.dump(dict(core_map=mp, buses=[(b['name'], b['face'], b['width']) for b in t['buses']]), open(a.out + '/spine_map.json', 'w'), indent=1)
    print('map', mp)
    print('buses', [(b['name'], b['face'], b['width']) for b in t['buses']])


if __name__ == '__main__':
    main()
