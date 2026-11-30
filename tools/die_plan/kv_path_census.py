#!/usr/bin/env python3
"""Classify the setup-failing paths of kit stage databases (read-only census).

Inputs per type are the outputs of kv_path_census.tcl (run through kv_path_census_job.sh):
<dir>/<type>/<stage>.{worst,viol,end}.rpt, <stage>.loc.tsv, <stage>.log.
jobs.tsv: host, type, kit gen dir, stage, tool release, stage time (tab separated).

  kv_path_census.py --jobs jobs.tsv --res DIR [--fix NAME:SHA ... --repo CLONE] --out PREFIX

Writes PREFIX.types.tsv (worst path per type), PREFIX.paths.tsv (every violating path) and
PREFIX.counts.txt.  Classes: (a) FAR flop far from its logic or pin, (b) UNBUF unbuffered or
high-fanout net (reset included), (c) CELL slow cell, (d) SKEW clock arrival difference,
(e) LOGIC too much logic in the cycle, (f) a named other (HALFCYC latch leg).
"""
import argparse, collections, glob, os, re, subprocess

FAIL = -42.0
BUF = re.compile(r'^(BUF|INV|HB|CKINV|CKBUF)', re.I)
PIN = re.compile(r'^(?P<nums>[\s\d.\-]*?)\s(?P<edge>[\^v])\s+(?P<pin>\S+)\s+\((?P<cell>[^)]*)\)\s*$')


def parse_paths(path):
    block = []
    with open(path) as f:
        for line in f:
            if line.startswith('Startpoint:') and block:
                yield parse_block(block)
                block = []
            if line.startswith('Startpoint:') or block:
                block.append(line.rstrip('\n'))
    if block:
        yield parse_block(block)


def parse_block(b):
    p = dict(start=b[0].split(None, 1)[1], end='', group='', pins=[], launch_edge=0.0, cap_edge=None,
             launch_clk=0.0, cap_clk=0.0, given=0.0, crpr=0.0, setup=0.0, ext=0.0, slack=None,
             arrival=None, check='setup')
    head = ' '.join(x.strip() for x in b[:6])
    sec = 'launch'
    for line in b:
        s = line.strip()
        # the time-borrowing table of a latch endpoint repeats these labels with the number last: not part of the path
        if s.startswith(('library ', 'clock reconvergence', 'time given', 'clock network')):
            continue
        if s.startswith('Endpoint:'):
            p['end'] = s.split(None, 1)[1]
        elif s.startswith('Path Group:'):
            p['group'] = s.split(':', 1)[1].strip()
        elif 'data arrival time' in s and sec == 'launch':
            p['arrival'] = float(s.split()[0])
            sec = 'capture'
        elif re.search(r'clock \S+ \((rise|fall) edge\)', s):
            v = float(s.split()[0])
            p['launch_edge' if sec == 'launch' else 'cap_edge'] = v
        elif 'clock network delay' in s:
            p['launch_clk' if sec == 'launch' else 'cap_clk'] = float(s.split()[0])
        elif 'time given to startpoint' in s:
            p['given'] = float(s.split()[0])
        elif 'clock reconvergence pessimism' in s:
            p['crpr'] = float(s.split()[0])
        elif 'library setup time' in s or 'library recovery time' in s:
            p['setup'] = float(s.split()[0])
        elif 'external delay' in s:
            p['ext'] += float(s.split()[0])
        elif s.endswith('(VIOLATED)') or s.endswith('(MET)'):
            p['slack'] = float(s.split()[0])
        else:
            m = PIN.match(line)
            if m and sec == 'launch':
                n = m['nums'].split()
                if len(n) == 5:
                    fan, cap, slew, delay = int(n[0]), float(n[1]), float(n[2]), float(n[3])
                    out = True
                elif len(n) >= 3:
                    fan, cap, slew, delay = 0, 0.0, float(n[-3]), float(n[-2])
                    out = False
                else:
                    continue
                p['pins'].append(dict(out=out, fan=fan, cap=cap, slew=slew, delay=delay,
                                      pin=m['pin'], cell=m['cell']))
    if 'recovery check' in head:
        p['check'] = 'recovery'
    return p


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def measure(p, loc):
    pins = p['pins']
    r = dict(start=p['start'].split(' (')[0], end=p['end'].split(' (')[0], group=p['group'],
             slack=p['slack'], check=p['check'])
    # index 0 is the launch point (flop clock pin, latch D when borrowing, or an input port)
    body = pins[1:]
    r['wire'] = sum(x['delay'] for x in body if not x['out'])
    r['cell'] = sum(x['delay'] for x in body if x['out'])
    outs = [x for x in body if x['out']]
    logic = [x for x in outs[1:] if not BUF.match(x['cell'])]
    bufs = [x for x in outs[1:] if BUF.match(x['cell'])]
    r['levels'], r['nbuf'] = len(logic), len(bufs)
    r['clk2q'] = outs[0]['delay'] if outs else 0.0
    r['logic_ps'] = sum(x['delay'] for x in logic)
    r['buf_ps'] = sum(x['delay'] for x in bufs)
    r['maxfan'] = max([x['fan'] for x in outs] or [0])
    r['maxslew'] = max([x['slew'] for x in body] or [0.0])
    # worst single stage: wire into a cell plus that cell (reports hide neither with input_pins)
    worst, worst_fan, acc, drv_fan = 0.0, 0, 0.0, outs[0]['fan'] if outs else 0
    for x in body[1:]:
        acc += x['delay']
        if x['out'] or x is body[-1]:
            if acc > worst:
                worst, worst_fan = acc, drv_fan
            acc, drv_fan = 0.0, x['fan']
    r['stage_ps'], r['stage_fan'] = worst, worst_fan
    xy = [loc[x['pin']] for x in pins if x['pin'] in loc]
    r['span'] = md(xy[0], xy[-1]) if len(xy) > 1 else 0.0
    hops = [md(a, b) for a, b in zip(xy, xy[1:])]
    r['length'], r['maxhop'] = sum(hops), max(hops or [0.0])
    r['loop'], r['loop_direct'] = loop_excess(pins, loc)
    avail = (p['cap_edge'] - p['launch_edge']) if p['cap_edge'] is not None else None
    r['avail'] = avail
    # a hard macro's .lib folds its internal clock latency into a negative setup (reported positive): count it with the capture clock
    r['skew'] = (p['cap_clk'] + p['crpr'] + max(0.0, p['setup']) - p['launch_clk']) if p['cap_edge'] is not None else 0.0
    r['given'], r['setup'] = p['given'], p['setup']
    r['data'] = r['wire'] + r['cell']
    cells = {x['cell'] for x in (pins[:2] + pins[-1:])}
    r['latch'] = any(c.startswith(('DHL', 'DLL')) for c in cells) or p['given'] > 0 or 'level-sensitive' in p['start'] + p['end']
    r['macro_end'] = bool(pins) and not pins[-1]['cell'].endswith('75t_R') and pins[-1]['cell'] not in ('in', 'out')
    names = (r['start'] + ' ' + r['end']).lower()
    r['reset'] = p['check'] == 'recovery' or bool(re.search(r'rrl_|rs_ri|rst|reset|resetn', names))
    return r


def loop_excess(pins, loc):
    """Largest extra length of one repeater run: path of the BUF / INV cells between two other cells
    minus the Manhattan distance between those two."""
    best, run = (0.0, 0.0), []
    for x in pins:
        if x['pin'] not in loc:
            continue
        run.append(loc[x['pin']])
        rep = bool(BUF.match(x['cell']))
        if not rep and len(run) > 1:
            direct = md(run[0], run[-1])
            ex = sum(md(a, b) for a, b in zip(run, run[1:])) - direct
            if ex > best[0]:
                best = (ex, direct)
            run = [loc[x['pin']]]
    return best


def classify(r):
    data = max(r['data'], 1.0)
    wirebuf = r['wire'] + r['buf_ps']
    adverse = max(0.0, -r['skew']) if r['avail'] else 0.0
    # (d) the clock difference alone decides the miss
    if adverse > 60 and (r['slack'] + adverse >= FAIL or adverse >= 0.5 * -r['slack']):
        return 'd-SKEW', 'cross-tap'
    # (f) a latch in the path leaves half a cycle
    if r['latch'] and r['avail'] is not None and r['avail'] < 500:
        sub = 'unrepaired-Q' if (r['maxslew'] > 250 or r['stage_ps'] > 200) else \
              ('long-leg' if r['length'] > 250 else 'logic')
        return 'f-HALFCYC-LATCH', sub
    # (e) logic
    if r['levels'] >= 6 and r['logic_ps'] >= 0.45 * data:
        return 'e-LOGIC', 'depth'
    # (b) one net is the miss: very large slew or one huge stage, or a high-fanout stage
    if (r['maxslew'] > 300 and r['stage_ps'] > 0.3 * data) or r['stage_ps'] > max(300.0, 0.4 * data):
        sub = 'fanout' if r['stage_fan'] >= 8 else 'long-unbuffered'
        return 'b-UNBUF', ('reset-' if r['reset'] else '') + sub
    if r['maxfan'] >= 16 and r['stage_fan'] >= 8 and r['stage_ps'] > 0.2 * data:
        return 'b-UNBUF', ('reset-' if r['reset'] else '') + 'fanout'
    # (a) distance
    if r['length'] >= 400 and wirebuf >= 0.5 * data:
        if r['span'] >= 0.6 * r['length'] and r['span'] >= 400:
            sub = 'far-endpoints'
        elif r['span'] < 0.5 * r['length']:
            sub = 'detour'
        else:
            sub = 'long-route'
        return 'a-FAR', ('reset-' if r['reset'] else '') + sub
    if r['levels'] >= 3 and r['logic_ps'] >= 0.35 * data:
        return 'e-LOGIC', 'depth'
    # (c) a single cell is slow with no distance behind it
    if r['stage_ps'] > 150 and r['maxhop'] < 150:
        return 'c-CELL', 'weak-drive'
    if r['macro_end'] or r['setup'] > 100:
        return 'f-MACRO-SETUP', 'macro'
    if wirebuf >= 0.5 * data:
        return 'a-FAR', 'short-wire'
    return 'f-OTHER', 'budget'


def also(r):
    """Secondary conditions present on a path besides its class."""
    f = []
    if r['latch'] and r['avail'] is not None and r['avail'] < 500:
        f.append('halfcyc-latch')
    if r['maxslew'] > 300:
        f.append('slew%d' % r['maxslew'])
    if r['length'] >= 600:
        f.append('far%dum' % r['length'])
    if r['skew'] < -60:
        f.append('skew%d' % r['skew'])
    if r['maxfan'] >= 16:
        f.append('fan%d' % r['maxfan'])
    return ','.join(f) or '-'


def family(name):
    """Instance name with indices removed, for grouping paths of one bus."""
    n = name.split('/')[0] if '/' in name else name
    n = re.sub(r'\[\d+\]', '', n)
    n = re.sub(r'\$_\w+', '', n)
    return re.sub(r'(?<=_)\d+(?=_|$|\.)', 'N', n)


def has(repo, sha, rt):
    return subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', sha, rt],
                          capture_output=True).returncode == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', required=True)
    ap.add_argument('--res', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--repo')
    ap.add_argument('--fix', action='append', default=[], help='NAME:SHA of a fix a run may predate')
    a = ap.parse_args()
    types, paths = [], []
    for line in open(a.jobs):
        host, t, kit, stage, rt, when = (line.rstrip('\n').split('\t') + [''] * 6)[:6]
        pre = os.path.join(a.res, t, stage)
        if not os.path.exists(pre + '.loc.tsv'):
            types.append(dict(type=t, host=host, stage=stage, missing=True))
            continue
        loc = {}
        for ln in open(pre + '.loc.tsv'):
            c = ln.rstrip('\n').split('\t')
            loc[c[0]] = (float(c[1]), float(c[2]))
        wns = tns = None
        for ln in open(pre + '.log'):
            if ln.startswith('PC_WNS'):
                wns, tns = float(ln.split()[1]), float(ln.split()[3])
        nend = sum(1 for ln in open(pre + '.end.rpt') if ln.rstrip().endswith('(VIOLATED)'))
        got = []
        for f in ('viol', 'worst'):
            for p in parse_paths(pre + '.%s.rpt' % f):
                if p['slack'] is None or p['slack'] >= FAIL or not p['pins']:
                    continue
                r = measure(p, loc)
                r['cls'], r['sub'] = classify(r)
                r['type'] = t
                got.append(r)
            if got:
                break
        for r in got:
            paths.append(r)
        row = dict(type=t, host=host, stage=stage, rt=rt, when=when, wns=wns, tns=tns, nend=nend, kit=kit)
        if got:
            row['w'] = min(got, key=lambda r: r['slack'])
        row['hist'] = collections.Counter(r['cls'] for r in got)
        row['lacks'] = [n for n, s in (x.split(':') for x in a.fix) if a.repo and not has(a.repo, s, rt)]
        types.append(row)

    cols = ('type stage wns tns fail_endpoints class sub levels bufs data_ps cell_ps wire_ps stage_ps maxfan maxslew '
            'span_um path_um maxhop_um skew_ps avail_ps given_ps setup_ps check group start end estimate rt run_time lacks_fixes also loop_excess_um loop_direct_um').split()
    with open(a.out + '.types.tsv', 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for r in sorted(types, key=lambda r: r.get('wns') or 0):
            if 'w' not in r:
                f.write('%s\t%s\t%s\n' % (r['type'], r['stage'], 'NO-DATA' if r.get('missing') else r.get('wns')))
                continue
            w = r['w']
            v = [r['type'], r['stage'], '%.1f' % r['wns'], '%.0f' % r['tns'], r['nend'], w['cls'], w['sub'], w['levels'], w['nbuf'],
                 '%.0f' % w['data'], '%.0f' % w['cell'], '%.0f' % w['wire'], '%.0f' % w['stage_ps'], w['maxfan'], '%.0f' % w['maxslew'],
                 '%.0f' % w['span'], '%.0f' % w['length'], '%.0f' % w['maxhop'], '%.0f' % w['skew'],
                 '%.0f' % w['avail'] if w['avail'] is not None else '-', '%.0f' % w['given'], '%.0f' % w['setup'],
                 w['check'], w['group'], w['start'], w['end'],
                 'pre-CTS ideal clock' if r['stage'] == '3_place' else 'post-CTS, pre-route, no data repair after CTS',
                 r['rt'], r['when'], ','.join(r['lacks']) or '-', also(w), '%.0f' % w['loop'], '%.0f' % w['loop_direct']]
            f.write('\t'.join(map(str, v)) + '\n')
    pc = ('type class sub slack levels bufs data_ps wire_ps stage_ps maxfan maxslew span_um path_um skew_ps avail_ps group start end also loop_excess_um loop_direct_um').split()
    with open(a.out + '.paths.tsv', 'w') as f:
        f.write('\t'.join(pc) + '\n')
        for r in paths:
            f.write('\t'.join(map(str, [r['type'], r['cls'], r['sub'], r['slack'], r['levels'], r['nbuf'], round(r['data']), round(r['wire']),
                                        round(r['stage_ps']), r['maxfan'], round(r['maxslew']), round(r['span']), round(r['length']),
                                        round(r['skew']), round(r['avail']) if r['avail'] is not None else '-', r['group'],
                                        r['start'], r['end'], also(r), round(r['loop']), round(r['loop_direct'])])) + '\n')
    with open(a.out + '.counts.txt', 'w') as f:
        def table(title, c, ty=None):
            f.write('\n## %s\n' % title)
            for k, n in c.most_common():
                f.write('%s\t%d%s\n' % (k, n, '\t%d types' % len(ty[k]) if ty else ''))
        done = [r for r in types if 'w' in r]
        f.write('types %d, with data %d\n' % (len(types), len(done)))
        table('worst path per type, class', collections.Counter(r['w']['cls'] for r in done))
        table('worst path per type, class/sub', collections.Counter(r['w']['cls'] + '/' + r['w']['sub'] for r in done))
        ty = collections.defaultdict(set)
        c = collections.Counter()
        for r in paths:
            k = r['cls'] + '/' + r['sub']
            c[k] += 1
            ty[k].add(r['type'])
        table('violating paths (unique endpoints, <=1500 per group), class/sub', c, ty)
        for lim in (200, 500, 1000):
            hit = [r for r in paths if r['loop'] > lim]
            f.write('\n## repeater loops over %d um extra length: %d paths, %d types; worst-path types %d\n' % (
                lim, len(hit), len({r['type'] for r in hit}), sum(1 for r in done if r['w']['loop'] > lim)))


if __name__ == '__main__':
    main()
