#!/usr/bin/env python3
"""path_census_s81.py -- classify the worst TT setup path of every setup-failing S81 type (PATHCENSUS-S81, 11-29).

  path_census_s81.py COLLECTED.json [--sta DIR] [--geom G.json ...] --out OUT.tsv

COLLECTED = path_census_s81_collect.py output (the stage reports of each kit), --sta = path_census_s81_sta.py logs (read-only
replay: more endpoints, and pre-CTS input-port arcs cut), --geom = path_census_s81_geom.py outputs (instance locations).
Primary class of the worst real path (one per type; first rule that holds):
  P  no real violation: the failing number is a pre-CTS artifact (virtual / forwarded input launch latency against an
     ideal capture clock); every internal path is >= -42 in the replay
  b  unbuffered net (max slew >= 1000 ps)
  d  cross-tap skew alone covers the shortfall
  e  too much logic: launch clk->q + logic cells + setup exceed the window even with zero wire / buffer delay
  b  reset / broadcast distribution (recovery check, reset-named start or end, or one-bit pad fan-out to relays)
  a  a-far: path ends >= 500 um apart
  c  slow cells: shortfall <= 15% of the path's cell delay (LVT/SLVT range), ends close
  a  a-spread (route >= 2.5 x end distance: cells / buffers placed away from the ends), a-wire (otherwise wire-dominated)
The column lvt_range says for EVERY type whether the shortfall is within 15% of the cell delay.
  f  none of the above
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path_census_s81_collect as C  # noqa: E402

LIMIT = -42.0
LVT_GAIN = 0.15
OUTPIN = re.compile(r'/(Y|QN|Q|H|SN|CON)$')
BUF = re.compile(r'(BUF|INV|CKINV|HB\d)')
RST = re.compile(r'rst|reset|rrl|_rr\.|u_rr\b|_rs\.|crr_|lpad_leafdn_i\d\.q\[(0|594)\]')


def fam(s):
    s = re.sub(r'\$_\w+_', '', s).replace('u_bound.', '')
    return re.sub(r'\d+', '#', s)


def features(p):
    """-> dict of delay terms of one parsed path block (None when the launch pin is not printed)."""
    arcs, req = p['arcs'], p['req']
    pins = [a for a in arcs if 'pin' in a]
    sp = p['startpoint']
    i = next((k for k, a in enumerate(pins) if a['pin'].startswith(sp + '/') or a['pin'] == sp), None)
    if i is None:
        return None
    port = pins[i]['cell'] in ('in', 'inout')
    launch_t = pins[i]['t']
    data = pins[i + 1:]
    # a cell arc is an output-pin line (it has fanout, or - in the compact report form without input pins - an output pin name)
    out = lambda a: a.get('fan') is not None or (a.get('fan') is None and a['delay'] > 0 and OUTPIN.search(a['pin']))
    cells = [a for a in data if out(a)]
    wire = sum(a['delay'] for a in data if not out(a))
    bufs = [a for a in cells if BUF.match(a['cell'])]
    logic = [a for a in cells if not BUF.match(a['cell'])]
    # clock edges: the first line of each section that names the clock edge
    notes = [a for a in arcs if 'note' in a]
    launch_edge = notes[0]['t'] if notes and 'edge' in notes[0]['note'] else 0.0
    rnotes = [a for a in req if 'note' in a]
    cap_edge = next((a['t'] for a in rnotes if 'edge' in a['note']), 833.0)
    cppr = sum(a['delay'] for a in rnotes if 'pessimism' in a['note'])
    rpins = [a for a in req if 'pin' in a]
    if rpins:
        cap_t = rpins[-1]['t']
    else:
        cap_t = cap_edge + sum(a['delay'] for a in rnotes if 'latency' in a['note'] or 'network delay' in a['note'])
    arrival, required = p.get('arrival'), p.get('required')
    window = cap_edge - launch_edge
    skew = (launch_t - launch_edge) - (cap_t - cap_edge + cppr)
    if port:
        launch_t = launch_edge  # latency + external delay are part of the budget, reported inside data
    return dict(window=window, skew=0.0 if port else skew, data=arrival - launch_t,
                setup_term=required - cap_t - cppr, wire=wire, bufd=sum(a['delay'] for a in bufs),
                logicd=sum(a['delay'] for a in logic), nlogic=max(0, len(logic) - (0 if port else 1)), nbuf=len(bufs),
                maxslew=max([a['slew'] or 0 for a in data] + [0]), maxfan=max([a['fan'] or 0 for a in cells] + [0]),
                port=port, end=pins[-1]['pin'], startpin=pins[i]['pin'], pins=[a['pin'] for a in pins[i:]])


def distances(f, loc):
    pts = []
    for pin in f['pins']:
        x = loc.get(pin.rsplit('/', 1)[0]) or loc.get(pin)
        if x:
            pts.append((x[0], x[1]))
    if len(pts) < 2:
        return None, None
    man = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    return man(pts[0], pts[-1]), sum(man(a, b) for a, b in zip(pts, pts[1:]))


def classify(p, f, direct, route):
    need = LIMIT - p['slack']
    name = p['startpoint'] + ' ' + p['endpoint'] + ' ' + f['end']
    note = ['half-cycle'] if f['window'] < 600 else []
    wire = f['wire'] + f['bufd']
    resetish = 'recovery' in p['check'] or RST.search(name)
    if f['maxslew'] >= 1000:
        return 'b', 'unbuffered', note
    if f['skew'] >= need:
        return 'd', 'skew', note + (['also-wire'] if wire > f['window'] / 2 else [])
    if f['logicd'] - f['setup_term'] > f['window'] + 42:
        return 'e', 'logic', note
    far = direct is not None and direct >= 500
    if resetish:
        return 'b', 'reset-dist' + ('-far' if far else ''), note
    if far:
        return 'a', 'a-far', note
    if need <= LVT_GAIN * (f['logicd'] + f['bufd']):
        return 'c', 'LVT-range', note
    if route is not None and route >= 400 and route >= 2.5 * max(direct, 1):
        return 'a', 'a-spread', note
    if wire >= need:
        return 'a', 'a-wire', note
    return 'f', 'other', note


def replay(sta_dir, typ):
    fn = os.path.join(sta_dir or '/nonexistent', typ + '.log')
    if not os.path.exists(fn):
        return None
    t = open(fn, errors='replace').read()
    if 'OTDONE' not in t:
        return None
    head = t[t.find('OTCUT'):t.find('OTPATHS')]
    ws = re.search(r'worst slack max (-?[\d.]+)', head)
    n = re.search(r'OTENDS (\d+)', head)
    paths = [q for q in (C.parse(b) for b in C.blocks(t[t.find('OTPATHS'):])) if q]
    paths.sort(key=lambda q: q['slack'])
    return dict(ws=float(ws.group(1)), nviol=int(n.group(1)), paths=paths)


def chosen(r, rep):
    """the worst REAL path of a type -> (path or None, source tag)"""
    report = sorted(r.get('paths', []), key=lambda p: p['slack'])
    if r['blocker_stage'] != 'place':
        return (report[0] if report else None), 'report'
    if rep is not None:
        return (rep['paths'][0] if rep['paths'] else None), 'replay-cut'
    for p in report:  # no replay: first non-input-port path
        f = features(p)
        if f and not f['port']:
            return p, 'report-internal'
    return None, 'none'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('collected')
    ap.add_argument('--sta')
    ap.add_argument('--geom', nargs='*', default=[])
    ap.add_argument('--tool-facts', default='')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    G = {}
    for pat in a.geom:
        for fn in sorted(glob.glob(pat)):
            for t, v in json.load(open(fn)).items():
                G.setdefault(t, {}).update(v.get('loc', {}))
    cols = ('type host stage report_slack real_slack src n_viol_endpoints class sub notes startpoint endpoint logic_levels '
            'buffers logic_ps wire_ps skew_ps window_ps direct_um route_um max_slew max_fan lvt_range top_endpoint_group '
            'top_group_share tool_release').split()
    rows = []
    for r in json.load(open(a.collected)):
        rep = replay(a.sta, r['type'])
        st = r['blocker_stage']
        rs = float(re.search(r'setup (-?[\d.]+)', r['cause']).group(1))
        out = dict.fromkeys(cols, '')
        out.update(type=r['type'], host=r['host'], stage=st + ('(pre-CTS est)' if st == 'place' else ''),
                   report_slack=rs, tool_release=r['tool_release'])
        p, src = chosen(r, rep)
        out['src'] = src
        if rep:
            out['n_viol_endpoints'] = rep['nviol']
            if rep['paths']:
                g = collections.Counter((fam(q['startpoint']), fam(q['endpoint'])) for q in rep['paths'])
                k, n = g.most_common(1)[0]
                out['top_endpoint_group'] = k[0] + ' -> ' + k[1]
                out['top_group_share'] = '%d/%d' % (n, len(rep['paths']))
        if p is None or (st == 'place' and p['slack'] >= LIMIT):
            ws = rep['ws'] if rep else (p['slack'] if p else '')
            out.update(real_slack=ws, **{'class': 'P', 'sub': 'pre-CTS input artifact' if rep else 'no replay'})
            rows.append(out)
            continue
        f = features(p)
        if f is None:
            out.update(real_slack=p['slack'], **{'class': 'f', 'sub': 'unparsed'})
            rows.append(out)
            continue
        direct, route = distances(f, G.get(r['type'], {}))
        cl, sub, note = classify(p, f, direct, route)
        out.update(real_slack=p['slack'], startpoint=re.sub(r'\$_\w+_', '', p['startpoint']),
                   endpoint=re.sub(r'\$_\w+_', '', p['endpoint']) + ('' if '$' in p['endpoint'] else '/' + f['end'].rsplit('/', 1)[-1]),
                   logic_levels=f['nlogic'], buffers=f['nbuf'], logic_ps=round(f['logicd']),
                   wire_ps=round(f['wire'] + f['bufd']), skew_ps=round(f['skew']), window_ps=round(f['window']),
                   direct_um='' if direct is None else round(direct), route_um='' if route is None else round(route),
                   max_slew=round(f['maxslew']), max_fan=f['maxfan'],
                   lvt_range='yes' if LIMIT - p['slack'] <= LVT_GAIN * (f['logicd'] + f['bufd']) else 'no', notes=','.join(note), sub=sub, **{'class': cl})
        rows.append(out)
    rows.sort(key=lambda o: (o['class'], o['sub'], o['type']))
    with open(a.out, 'w') as fh:
        fh.write('\t'.join(cols) + '\n')
        for o in rows:
            fh.write('\t'.join(str(o[c]) for c in cols) + '\n')
    c = collections.Counter((o['class'], o['sub']) for o in rows)
    for k, v in sorted(c.items()):
        print(v, k)
    print('total', len(rows))


if __name__ == '__main__':
    main()
