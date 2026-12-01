#!/usr/bin/env python3
"""Collect the worst TT setup path of each listed type from its existing stage reports (read-only).

stdin: JSON list of rows of TYPE-STATUS.tsv (type, blocker_stage, kit_dir, ...) living on this host.
stdout: JSON list: per row the report used, the worst max-delay path block parsed into arcs, the next
distinct-group worst blocks, and the kit's config/tool facts.  No tool run, no DB write."""
import glob, json, os, re, sys

NUM = r'-?\d+\.\d+'
ARC = re.compile(r'^\s*((?:\d+\s+)?(?:' + NUM + r'\s+)*)(' + NUM + r')\s+(' + NUM + r')\s+([\^v])\s+(\S+)\s+\(([^)]*)\)')


def report_for(row):
    kd, st = row['kit_dir'], row['blocker_stage']
    base = glob.glob(kd + '/run/reports/asap7/*/base')
    if st == 'signoff':
        return [kd + '/signoff/tt/sta.log']
    if not base:
        return []
    name = {'place': '3_detailed_place.rpt', 'cts': '4_cts_final.rpt',
            'grt': '5_global_route.rpt', 'route': '6_finish.rpt'}.get(st)
    return [os.path.join(base[0], name)] if name else []


def blocks(text):
    """Yield every report_checks path block (Startpoint .. slack)."""
    cur = None
    for line in text.splitlines():
        if line.startswith('Startpoint:'):
            cur = [line]
        elif cur is not None:
            cur.append(line)
            if re.search(r'slack \((MET|VIOLATED)\)', line):
                yield cur
                cur = None
            elif len(cur) > 6000:
                cur = None


def parse(b):
    t = '\n'.join(b)
    pt = re.search(r'Path Type:\s*(\w+)', t)
    if not pt or pt.group(1) != 'max':
        return None
    d = {'slack': float(re.findall(r'(' + NUM + r')\s+slack', t)[-1])}
    d['startpoint'] = b[0].split(':', 1)[1].split()[0]
    d['endpoint'] = re.search(r'Endpoint:\s*(\S+)', t).group(1)
    d['group'] = (re.search(r'Path Group:\s*(\S+)', t) or [None, '?'])[1]
    d['check'] = ' '.join(re.findall(r'\(((?:recovery|removal|clock gating)[^)]*)\)', t))[:80]
    d['start_kind'] = re.sub(r'\s+', ' ', ' '.join(b[1:3])).strip()[:120]
    arcs, req_arcs, part = [], [], 'arr'
    for line in b:
        if 'data arrival time' in line and part == 'arr':
            d['arrival'] = float(line.split()[0])
            part = 'req'
            continue
        if 'data required time' in line and part == 'req':
            d['required'] = float(line.split()[0])
            part = 'end'
            continue
        if part == 'end':
            continue
        dst = arcs if part == 'arr' else req_arcs
        m = ARC.match(line)
        if m:
            pre = m.group(1).split()
            fan = cap = None
            if pre and '.' not in pre[0]:
                fan = int(pre[0]); pre = pre[1:]
                cap = float(pre[0]) if pre else None; pre = pre[1:]
            dst.append({'pin': m.group(5), 'cell': m.group(6), 'delay': float(m.group(2)), 't': float(m.group(3)),
                        'slew': float(pre[-1]) if pre else None, 'fan': fan, 'cap': cap})
            continue
        s = line.strip()
        mm = re.match(r'(' + NUM + r')\s+(' + NUM + r')\s+(.*)$', s)
        if mm:
            dst.append({'note': mm.group(3), 'delay': float(mm.group(1)), 't': float(mm.group(2))})
        elif s.endswith('(net)'):
            dst.append({'net': s[:-5].strip()})
    d['arcs'], d['req'] = arcs, req_arcs
    return d


def facts(row):
    kd = row['kit_dir']
    f = {}
    try:
        cfg = open(kd + '/config.mk').read()
        keys = ('VT', 'LIB', 'TOOLPLACE', 'RESET', 'RST', 'MAX_FANOUT', 'ABC', 'SYNTH', 'REPAIR', 'MULTIVT',
                'REGDUP', 'WIREPIPE', 'RETIM', 'TAP', 'CLOCK', 'PIN')
        f['config'] = [l.strip()[:200] for l in cfg.splitlines()
                       if l.startswith('export') and any(k in l.split('=')[0] for k in keys)]
    except OSError:
        f['config'] = None
    for n in ('flow_tag', 'kit_effective_env.json'):
        try:
            f[n] = open(kd + '/' + n).read()[:1500]
        except OSError:
            pass
    try:
        s = open(kd + '/constraint.sdc').read()
        f['sdc_period'] = re.findall(r'(?:create_clock|set\s+clk_period)[^\n]*', s)[:4]
    except OSError:
        pass
    dbs = glob.glob(kd + '/run/results/asap7/*/base/*.odb')
    f['dbs'] = sorted(os.path.basename(p) for p in dbs)
    f['db_dir'] = os.path.dirname(dbs[0]) if dbs else None
    return f



def main():
    out = []
    for row in json.load(sys.stdin):
        r = dict(row)
        try:
            r['facts'] = facts(row)
            rep = [p for p in report_for(row) if os.path.exists(p)]
            r['report'] = rep[0] if rep else None
            if rep:
                text = open(rep[0], errors='replace').read()
                r['report_mtime'] = os.path.getmtime(rep[0])
                paths, seen = [], set()
                for b in blocks(text):
                    p = parse(b)
                    if p and (p['startpoint'], p['endpoint']) not in seen:
                        seen.add((p['startpoint'], p['endpoint']))
                        paths.append(p)
                paths.sort(key=lambda p: p['slack'])
                r['paths'] = paths[:12]
                r['n_violating_shown'] = sum(p['slack'] < -42 for p in paths)
        except Exception as e:  # one bad kit never hides the others
            r['error'] = repr(e)
        out.append(r)
    json.dump(out, sys.stdout)


if __name__ == '__main__':
    main()
