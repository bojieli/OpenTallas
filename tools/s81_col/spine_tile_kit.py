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


def map_cores_flex(tmpl_hc, new_cores):
    """TILES2-SPINE: kinds whose hard-core multiset differs from the template (h9r1, h9r0a/b1/b2/c have 11-13 nodes and 3 station pairs, the h9r2
    template 6 nodes and 2 pairs).  -> (mp {tmpl_inst: new_inst} for the cores both have, per module in sorted instance order; extras [(new_inst, module)]
    the template has no slot for; dropped [tmpl_inst] the new kind lacks).  The caller re-lays the floorplan out (relayout)."""
    key = lambda s: (instnum(s), s.endswith('__payload'))
    byt, byn = {}, {}
    for h in tmpl_hc: byt.setdefault(h['module'], []).append(h['inst'])
    for i, m in new_cores.items(): byn.setdefault(m, []).append(i)
    mp, extras, dropped = {}, [], []
    for m in sorted(set(byt) | set(byn)):
        a, b = sorted(byt.get(m, []), key=key), sorted(byn.get(m, []), key=key)
        mp.update(zip(a, b)); dropped += a[len(b):]; extras += [(i, m) for i in b[len(a):]]
    return mp, extras, dropped


NODE_PITCH, NODE_TOP_Y, NODE_BOT_Y, NODE_X0 = 60.48, 8.64, 414.72, 777.6
STN_BASE_X, STN_PAY_X = 138.24, 8.64
STN_Y = (25.92, 406.08, 200.0, 120.0, 300.0)


def relayout(t, extras, dropped, tmpl_inst_by_module=None):
    """re-place the hard cores of the mapped template plan after map_cores_flex: nodes alternate over the top and bottom rows, right to left from x 777.6
    at 60.48 um pitch; station pair k (base566 + payload536 of tile k) sits at the template x with one y per pair.  Extras copy a template entry of the
    same module; dropped template cores are removed (with their clock taps).  Clock taps follow their core."""
    import copy
    hc = {h['inst']: h for h in t['hard_cores']}
    taps = {tp['name']: tp for tp in t['clock'].get('taps', [])}
    for d in dropped:
        hc.pop(d, None)
    for d in list(taps):
        if d not in hc and d.startswith('u_r2.') and taps[d].get('kind') == 'core': taps.pop(d)
    for inst, m in extras:
        name = inst
        src = next(h for h in hc.values() if h['module'] == m)
        e = copy.deepcopy(src); e['inst'] = name
        e['physical_inst'] = 'u_bound.' + re.sub(r'^u_r2\.u_', 'u_u_', name).replace('__payload', '_payload')
        hc[name] = e
        st = next((tp for n, tp in taps.items() if n == src['inst']), None)
        if st: taps[name] = dict(copy.deepcopy(st), name=name)
    nodes = sorted((h for h in hc.values() if h['module'].startswith('dsfd_node_')), key=lambda h: instnum(h['inst']))
    for i, h in enumerate(nodes):
        col, row = divmod(i, 2)
        h['origin_um'] = [round(NODE_X0 - NODE_PITCH * col, 3), NODE_TOP_Y if row == 0 else NODE_BOT_Y]
    pairs = {}
    for h in hc.values():
        if h['module'].startswith('ot_s81_sstn_'): pairs.setdefault(instnum(h['inst']), []).append(h)
    for k, n in enumerate(sorted(pairs)):
        for h in pairs[n]:
            h['origin_um'] = [STN_BASE_X if h['module'].endswith('base566') else STN_PAY_X, STN_Y[k % len(STN_Y)]]
    for h in hc.values():
        tp = taps.get(h['inst'])
        if tp: tp['xy'] = [round(h['origin_um'][0] + h['outline_um'][0] / 2 + 23.0, 3), round(h['origin_um'][1] + h['outline_um'][1] / 2, 3)]
    t['hard_cores'] = sorted(hc.values(), key=lambda h: h['inst'])
    t['clock']['taps'] = [tp for tp in t['clock'].get('taps', []) if tp['name'] in taps or tp.get('kind') != 'core'] + [tp for n, tp in taps.items() if n not in {x['name'] for x in t['clock'].get('taps', [])}]
    return t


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
    flex = None
    try:
        mp = map_cores(t['hard_cores'], newc)
    except AssertionError:
        mp, extras, dropped = map_cores_flex(t['hard_cores'], newc)
        flex = (extras, dropped)
        print('FLEX floorplan: template has %d cores, kind has %d; extras %s dropped %s' % (len(t['hard_cores']), len(newc), [e[0] for e in extras], dropped))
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
    if flex:
        t = relayout(t, flex[0], flex[1])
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
