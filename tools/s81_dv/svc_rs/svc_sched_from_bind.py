#!/usr/bin/env python3
"""SVC-SCHED (12-03): the svc schedule latency table of a bound S81 plan.

Reads BIND_DIR/bus_groups.json (the landed stages of every crossing bit), BIND_DIR/asbuilt.json[.gz] (the netlist that
names bus_groups' cells: which face port a `u_rsv_NN.$k` buffer is, and the register depth of the attention cut) and
BIND_DIR/provenance_bind.json (plan sha).  Writes svc_sched_lat.json (opentallas.s81.svc_sched_lat.v1), the input of
svc_rs_embed.py / svc_rs_tree.py --lat.

Baseline: the generators' hop is made of flops INSIDE the two slice wrappers (cs, o0, o1 | p0, p1; score: hrow out
register, relay A, B | C, hrow pin flop) and so assumes 0 register stages between wrappers.  The delta of a lane is
therefore its whole landed depth between the wrappers.  bus_groups' asbuilt_stages (the as-built die top's landing
ring, which the bind replaces) is recorded, never subtracted.

A lane word = all bits of one lane class on one directed slice link (valid + data).  Bits at different depths = a torn
word: error, no output.  --torn-max evaluates as if every torn word were padded to its longest bit and marks the
table hypothetical, listing the pad each member needs.

SVC-ARRIVAL 12-06 (REVIEW-SVCR change d), for netlists with the redesign knobs (row3: OT_SVC_ATT_K, core cut registers):
 * attention displacement: the registers each way are core cut registers (g_cutr) + plain stages (g_attk) + the cut
   wrapper's CUT_D; the wrapper netlist alone shows only its own part (row3: 5 in / 0 out instead of 10).  With --tree
   the depth is read from the bound sources by svc_arrival_check.cut_of (the law the arrival gate uses) and the wrapper
   reading is kept as cut_wrapper_netlist.  Without --tree a bind whose asbuilt.ys carries an OT_SVC_CUT* / OT_SVC_ATT_K
   define is refused: the wrapper reading would be silently short.
 * attention seam, input side: where the netlist no longer has the cq / chw driver sinks (the stream registers moved
   with the knobs) the seam depth is taken from all attention-side sinks of that slice, which must then sit at ONE
   landed depth; the basis is recorded per slice (seam_in_basis).
"""
import argparse, hashlib, json, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'die_plan'))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)

SCHEMA = 'opentallas.s81.svc_sched_lat.v1'
CLASS = {'dn_o': 'dn', 'ro': 'pr', 'go_v': 'gather', 'go_d': 'gather', 'so_v': 'scatter', 'so_d': 'scatter',
         'up_o': 'up'}
WIDTH = {'up': 16}
HOST_PORTS = ('q', 'hw', 'j')        # inputs of an entry slice from outside the service slices
ENTRY = {'W': 5, 'E': 11}
DN_IN = re.compile(r'\$driver\$(cq_d|cq_v|chw_d|chw_v)$')
FACE_RE = re.compile(r'dsdv_svc_rs\w*_fv_[0-9a-f]+\$[\w.]*?u_rsv_(\d\d)$')
ATT_RE = re.compile(r'(dsdv_svc_att(?:_cut)?)\$[\w.]*?u_rsv_(\d\d)(?:\.u)+\.u_att$')
HEAD = re.compile(r'^    "([^"]+)": \{$')


class LatError(Exception):
    pass


def neighbour(sid, face):
    c, r = sid // 2, sid % 2
    dr, dc = {'n': (1, 0), 'e': (0, 1), 's': (-1, 0), 'w': (0, -1)}[face]
    r, c = r + dr, c + dc
    if not (0 <= r < 2 and 0 <= c < 8):
        raise LatError(f'slice {sid} face {face} has no neighbour')
    return 2 * c + r


def modules(path):
    """stream the (large, pretty-printed) Yosys JSON; yield (name, module) of the face wrappers and attention shares."""
    name, buf = None, []

    def done():
        t = ''.join(buf).rstrip()
        # the last module is followed by the closing braces of "modules" and of the file
        dec = json.JSONDecoder()
        return dec.raw_decode(t[t.index('{'):])[0]
    with BF.open_text(path) as f:
        for line in f:
            if line.startswith('    "'):
                m = HEAD.match(line.rstrip('\n'))
                if m:
                    if name:
                        yield name, done()
                    n = m.group(1)
                    name = n if FACE_RE.match(n) or ATT_RE.match(n) else None
                    buf = ['{\n'] if name else []
                    continue
            if name:
                buf.append(line)
    if name:
        yield name, done()


def cut_depth(m):
    """(in, out) register stages the dsdv_svc_att_cut wrapper puts between its ports and its inner share."""
    inner = [c for c in m['cells'].values() if not c['type'].startswith('$')]
    if len(inner) != 1:
        raise LatError('attention cut wrapper: expected exactly one inner share')
    inner = inner[0]
    drv = {}
    for c in m['cells'].values():
        for p, bits in c['connections'].items():
            if c.get('port_directions', {}).get(p) == 'output':
                for i, b in enumerate(bits):
                    if isinstance(b, int):
                        drv[b] = (c, i)
    inputs = {b for p in m['ports'].values() if p['direction'] == 'input' for b in p['bits']}

    def depth(bit, stop):
        n = 0
        for _ in range(64):
            if bit in stop:
                return n
            c, i = drv[bit]
            con = c['connections']
            if c['type'] == '$buf':
                bit = con['A'][i]
            elif c['type'] == '$mux' and con['S'][0] in ('0', '1'):
                bit = con['B' if con['S'][0] == '1' else 'A'][i]
            elif 'dff' in c['type']:
                n, bit = n + 1, con['D'][i]
            else:
                raise LatError(f'attention cut: unexpected {c["type"]} on a lane')
        raise LatError('attention cut: path does not end')
    din = {p: depth(inner['connections'][p][0], inputs) for p in ('q_v', 'q_d', 'hw_v', 'hw_d')}
    outs = {b for p, bits in inner['connections'].items() if inner.get('port_directions', {}).get(p) == 'output'
            for b in bits}
    dout = {p: depth(m['ports'][p]['bits'][0], outs) for p in ('l_v', 'l_d', 'pv_ov', 'pv_od', 'go_o', 'jc_o')}
    if len(set(din.values())) != 1 or len(set(dout.values())) != 1:
        raise LatError(f'attention cut depth differs between lanes: in {din} out {dout}')
    return din['q_v'], dout['l_v']


def netlist_facts(path):
    """{sid: {cell: {pin: [port names]}}}, {sid: (module, cut_in, cut_out)}"""
    faces, att = {}, {}
    for name, m in modules(path):
        mm = ATT_RE.match(name)
        if mm:
            sid = int(mm.group(2))
            if sid in att:
                raise LatError(f'two attention shares for slice {sid}')
            ci, co = cut_depth(m) if mm.group(1).endswith('_cut') else (0, 0)
            att[sid] = (name, ci, co)
            continue
        sid = int(FACE_RE.match(name).group(1))
        bit2port = defaultdict(set)
        for pn, p in m['ports'].items():
            for b in p['bits']:
                if isinstance(b, int):
                    bit2port[b].add(pn)
        cells = {}
        for cn, c in m['cells'].items():
            if c['type'] != '$buf':
                continue
            cells[cn] = {pin: sorted({q for b in bits if isinstance(b, int) for q in bit2port.get(b, ())})
                         for pin, bits in c['connections'].items()}
        faces[sid] = cells
    if set(faces) != set(range(16)) or set(att) != set(range(16)):
        raise LatError(f'netlist: face wrappers {sorted(faces)}, attention shares {sorted(att)} (need all 16)')
    return faces, att


def source_cut(bind_dir, tree, att):
    """att with the displacement of the bound sources (svc_arrival_check.cut_of) when a tree is given; else unchanged,
    refused when the bind declares registers the wrapper netlist cannot show"""
    ys = Path(bind_dir) / 'asbuilt.ys'
    if tree is None:
        if ys.is_file():
            knobs = sorted(set(re.findall(r'-D(OT_SVC_(?:CUT\w*|ATT_K))\b', ys.read_text())))
            if knobs:
                raise LatError(f'the bind declares {knobs}: attention registers outside the cut wrapper; pass --tree')
        return att, 'attention cut wrapper netlist'
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'die_plan'))
    import svc_arrival_check as SAC
    try:
        src = SAC.Sources(bind_dir, tree)
        types, _ = SAC.die_slices(src)
        depth = {s: SAC.cut_of(src, types[s])[2] for s in range(16)}
    except SAC.Undetermined as e:
        raise LatError(f'bound sources: {e}')
    return ({s: (att[s][0], depth[s], depth[s]) for s in att},
            'bound sources (svc_arrival_check.cut_of: g_cutr + g_attk + CUT_D), each way')


def nbits(m):
    return sum(b - a + 1 for a, b in m['sink_bits'])


def sid_of(path):
    m = re.match(r'u_rsv_(\d\d)\.', path)
    return None if not m else int(m.group(1))


def build(bus, faces, att, torn_max=False):
    words = defaultdict(list)        # (class, a, b) -> members
    seam = defaultdict(list)         # (sid, 'in' | 'in_other' | 'out') -> members
    host = defaultdict(list)         # (half, port) -> members
    for g in bus['landing']:
        sink = g['sink']
        db = sid_of(sink)
        for m in g['members']:
            src = m['source']
            sa = sid_of(src)
            att_src, att_sink = '.u_att.' in src, '.u_att.' in sink
            if db is not None and sa == db and g['src_part'] != g['sink_part']:
                if att_src and not att_sink:
                    seam[db, 'out'].append((m, sink))
                elif att_sink and not att_src:
                    dn = bool(DN_IN.search(sink))
                    seam[db, 'in' if dn else 'in_other'].append((m, sink))
            elif db is not None and sa is not None and sa != db:
                mm = re.match(r'u_rsv_\d\d\.(\$\d+)\.Y$', src)
                if not mm:
                    continue
                ports = faces[sa].get(mm.group(1), {}).get('Y', [])
                if not ports:
                    raise LatError(f'{src}: not a face port buffer of the netlist')
                pm = re.match(r'(.+)_([nesw])$', ports[0])
                if not pm or pm.group(1) not in CLASS:
                    continue
                if len(ports) != 1:
                    raise LatError(f'{src}: drives several ports {ports}')
                if neighbour(sa, pm.group(2)) != db:
                    raise LatError(f'{src} port {ports[0]} does not reach slice {db}')
                words[CLASS[pm.group(1)], sa, db].append((m, sink, ports[0]))
            if db in ENTRY.values() and sa is None and not g['src_part'].startswith('svc_'):
                # the half's inputs from outside the service slices: q (carries GO), hw, j
                p = ('q' if m['sink_port'] == 'q' else 'hw' if '.s_hw' in src else 'j' if src.endswith('.s_j') else None)
                if p:
                    host['W' if db == ENTRY['W'] else 'E', p].append((m, sink))
    edges, torn = {}, []
    for (cls, a, b), ms in sorted(words.items()):
        stages = sorted({m['landed_stages'] for m, _, _ in ms})
        top = stages[-1]
        e = dict(delta=top, between_wrapper_stages=top, rom_assumes=0,
                 asbuilt_die_stages=sorted({m['asbuilt_stages'] for m, _, _ in ms}),
                 bits=sum(nbits(m) for m, _, _ in ms),
                 members=[dict(port=p, source=m['source'], sink=s, bits=nbits(m), sink_bits=m['sink_bits'],
                               landed=m['landed_stages'], lane=m['lane']) for m, s, p in ms])
        if len(stages) > 1:
            e['torn'] = stages
            torn.append(dict(cls=cls, edge=f'{a}>{b}', stages=stages,
                             pads=[dict(x, pad=top - x['landed']) for x in e['members'] if x['landed'] != top]))
        edges.setdefault(cls, {})[f'{a}>{b}'] = e
    slices = {}
    for sid in range(16):
        name, ci, co = att[sid]
        out = dict(attention_module=name, cut_in=ci, cut_out=co)
        basis = 'cq/chw driver sinks'
        if not seam.get((sid, 'in')) and seam.get((sid, 'in_other')) and seam.get((sid, 'out')):
            other = sorted({m['landed_stages'] for m, _ in seam[sid, 'in_other']})
            if len(other) != 1:
                raise LatError(f'slice {sid}: no cq/chw seam sink and the other attention sinks land at {other}')
            seam[sid, 'in'] = seam[sid, 'in_other']
            basis = 'all attention-side sinks (no cq/chw driver sink in this netlist; one landed depth)'
        out['seam_in_basis'] = basis
        for d in ('in', 'out'):
            ms = seam.get((sid, d), [])
            stages = sorted({m['landed_stages'] for m, _ in ms})
            if len(stages) > 1:
                torn.append(dict(cls=f'att_seam_{d}', edge=f'slice {sid}', stages=stages,
                                 pads=[dict(source=m['source'], sink=s, bits=nbits(m), landed=m['landed_stages'],
                                            pad=stages[-1] - m['landed_stages'], lane=m['lane'])
                                       for m, s in ms if m['landed_stages'] != stages[-1]]))
            out[f'seam_{d}'] = stages[-1] if stages else 0
            out[f'seam_{d}_members'] = len(ms)
            out[f'seam_{d}_evidence'] = sorted({f"{m['lane']}: {m['source']} -> {s} @{m['landed_stages']}"
                                                for m, s in ms})[:3]
        if bool(out['seam_in_members']) != bool(out['seam_out_members']):
            raise LatError(f'slice {sid}: attention seam seen in one direction only')
        out['seam_static_in_stages'] = sorted({m['landed_stages'] for m, _ in seam.get((sid, 'in_other'), [])})
        out['A_in'] = ci + out['seam_in']
        out['A_out'] = co + out['seam_out']
        slices[str(sid)] = out
    host_entry = {}
    for half in ENTRY:
        host_entry[half] = {}
        for p in HOST_PORTS:
            st = sorted({m['landed_stages'] for m, _ in host.get((half, p), [])})
            if not st and p == 'q':
                raise LatError(f'no host q lane into the {half} entry slice')
            if len(st) > 1:
                torn.append(dict(cls=f'host_{p}', edge=half, stages=st, pads=[]))
            host_entry[half][p] = st[-1] if st else None
        host_entry[half]['q_sources'] = sorted({f"{m['lane']}: {m['source']} -> {s} @{m['landed_stages']}"
                                                for m, s in host.get((half, 'q'), [])})
    if torn and not torn_max:
        raise LatError('torn lane words (no output; --torn-max evaluates them padded to their max):\n' +
                       '\n'.join(f"  {t['cls']} {t['edge']} stages {t['stages']}: " +
                                 ', '.join(f"{x['source']} {x['bits']} b @{x['landed']} +{x['pad']}" for x in t['pads'])
                                 for t in torn))
    return dict(edges=edges, slices=slices, host_entry=host_entry, torn=torn, hypothetical=bool(torn))


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('bind_dir', type=Path)
    ap.add_argument('--out', type=Path, default=Path('svc_sched_lat.json'))
    ap.add_argument('--torn-max', action='store_true')
    ap.add_argument('--tree', type=Path, help='die source tree: read the attention displacement from the bound sources')
    a = ap.parse_args(argv)
    bg = a.bind_dir / 'bus_groups.json'
    nl = a.bind_dir / 'asbuilt.json'
    try:
        nl = next(iter(BF.forms(nl)), nl)
        faces, att = netlist_facts(nl)
        wrapper = {str(s): [att[s][1], att[s][2]] for s in sorted(att)}
        att, cut_basis = source_cut(a.bind_dir, a.tree, att)
        res = build(json.loads(bg.read_text()), faces, att, a.torn_max)
    except LatError as e:
        print(f'ERROR: {e}', file=sys.stderr)
        return 1
    prov = json.loads((a.bind_dir / 'provenance_bind.json').read_text())['provenance']
    out = dict(schema=SCHEMA, plan_sha256=prov['plan_sha256'], bus_groups_sha256=sha(bg), bind_dir=str(a.bind_dir),
               netlist=str(nl), rom_assumes_between_wrapper_stages=0, cut_basis=cut_basis,
               cut_wrapper_netlist=wrapper, **res)
    a.out.write_text(json.dumps(out, indent=1) + '\n')
    print(f"{a.out}: " + ', '.join(f"{c} {len(v)} links" for c, v in out['edges'].items()) +
          f"; torn {len(out['torn'])}{' HYPOTHETICAL' if out['hypothetical'] else ''}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
