#!/usr/bin/env python3
"""AUTOLOOP/EXACT mutation coverage, counted per lag entry x word member x consumer class (DIECOMP review v1).
A member is one bundle of the applied cut (response cut.bundles; else one group of added registers); a consumer class is
one kind of object whose declared lag the entry sets (a hard-block type, a block side, an output port, a register) and
every calendar / table consumer.  A cell the member feeds is OBSERVED when at least one generated or declared mutation
that omits the member (or shifts that consumer) FAILS at that consumer; the layer is recorded.  Structural cells are
generated here: only the logic in the class's fan-in is solved, with only that class's declared lags pinned; that probe
must accept the cut and must refuse it once the member's added stage is bypassed."""
import re
from collections import defaultdict, deque

import exact_netlist as EN


def members(resp, on, new):
    """{(result id, member name): [added register keys]}"""
    out = {}
    want = [(r['id'], b['name']) for r in resp.get('results', []) if r.get('status') in ('APPLIED', 'WIDENED')
            for b in (r.get('cut') or {}).get('bundles', [])]
    if not want:
        groups = defaultdict(list)
        for k in new:
            groups[EN.group_of(k)].append(k)
        rid = next((r['id'] for r in resp.get('results', []) if r.get('status') in ('APPLIED', 'WIDENED')), '')
        return {(rid, g): sorted(v) for g, v in groups.items()}
    alias = on.aliases()
    d_of = {k: on.cells[on.regs[k]]['conn']['D'][0] for k in new}
    for rid, name in want:
        rx = re.compile(r'(^|\.)%s(\[\d+\])?$' % re.escape(name))
        out[(rid, name)] = sorted(k for k, b in d_of.items()
                                  if rx.search(k) or any(rx.search(a) for a in alias.get(b, ())))
    return out


def downstream(on, keys):
    """hard-block pins ("inst.pin") and output port bits reached from the added registers `keys`"""
    users = on.users()
    seen, work, hit = set(), deque(on.cells[on.regs[k]]['conn']['Q'][0] for k in keys), set()
    ports = defaultdict(list)
    for pn, (d, bits) in on.ports.items():
        if d in ('output', 'inout'):
            for i, b in enumerate(bits):
                ports[b].append('%s[%d]' % (pn, i))
    while work:
        b = work.popleft()
        if b in seen:
            continue
        seen.add(b)
        hit.update(ports.get(b, ()))
        for n, p in users.get(b, ()):
            c = on.cells[n]
            if not c['type'].startswith('$'):
                hit.add('%s.%s' % (n, p))
                continue
            if EN.FF_RE.match(c['type']):
                if p in ('D', 'E'):
                    work.append(c['conn']['Q'][0])
                continue
            work.extend(o for q, bits in c['conn'].items() if c['dirs'].get(q) == 'output' for o in bits if isinstance(o, int))
    return hit


def fanin(on, objects):
    """cells in the fan-in of the objects (block names, "inst.pin", output bits, register keys); hard blocks reached
    backwards are included as sources and not traversed"""
    work = deque()
    for o in objects:
        if o in on.cells:
            work.extend(b for p, bits in on.cells[o]['conn'].items() if on.cells[o]['dirs'].get(p) != 'output' for b in bits)
            continue
        n, _, p = o.rpartition('.')
        if n in on.cells and p in on.cells[n]['conn']:
            work.extend(on.cells[n]['conn'][p])
            continue
        if o in on.regs:
            work.append(on.cells[on.regs[o]]['conn']['Q'][0])
            continue
        m = re.fullmatch(r'(\w+)\[(\d+)\]', o)
        if m and m.group(1) in on.ports:
            work.append(on.ports[m.group(1)][1][int(m.group(2))])
    cone, seen = set(), set()
    while work:
        b = work.popleft()
        if not isinstance(b, int) or b in seen:
            continue
        seen.add(b)
        d = on.drv.get(b)
        if not d or d[0] == 'in':
            continue
        kind, n, _ = d
        if kind == 'reg':
            n = on.regs[n]
        cone.add(n)
        if kind == 'block':
            continue
        c = on.cells[n]
        for p, bits in c['conn'].items():
            if c['dirs'].get(p) != 'output' and p not in ('C', 'R', 'S', 'L'):
                work.extend(bits)
    return cone


def object_class(on, label):
    """class of a declared object: a block instance, "inst.pin", an output bit or a register key"""
    if label in on.cells and not on.cells[label]['type'].startswith('$'):
        return 'block:' + _mod(on.cells[label]['type'])
    n, _, p = label.rpartition('.')
    if n in on.cells and not on.cells[n]['type'].startswith('$'):
        return 'side:' + _mod(on.cells[n]['type'])
    m = re.fullmatch(r'(\w+)\[\d+\]', label)
    if m and m.group(1) in on.ports:
        return 'port:' + m.group(1)
    return 'register'


def _mod(t):
    return t.split('\\')[1] if t.startswith('$paramod') and '\\' in t else t


def structural_cells(off, on, resp, spec, lags, base):
    """-> [cell] for every (entry, member, netlist consumer class) the member feeds"""
    mem = members(resp, on, base.new)
    scope_of = {r['id']: [e['scope'] for e in r.get('lag', [])] for r in resp.get('results', [])}
    classes = defaultdict(lambda: defaultdict(set))             # scope -> class -> object labels
    for label, scope in base.declared.items():
        classes[scope][object_class(on, label)].add(label)
    cells, controls = [], {}
    for (rid, name), keys in sorted(mem.items()):
        down = downstream(on, keys) if keys else set()
        mut = EN.bypass(on, keys) if keys else None
        for scope in scope_of.get(rid, []):
            if keys and not classes.get(scope):                    # reset tree / loop / phase construct: no lagging object
                r = EN.Structural(off, mut, spec, lags).run()
                cells.append(dict(entry=scope, member=name, consumer='netlist:construct', fed=True, bits=len(keys),
                                  observed_by=['structural'] if r['verdict'] == 'FAIL' else [],
                                  structural_mutation=dict(name='drop %s' % name, verdict=r['verdict'], why=(r['errors'] or [''])[0][:200])))
            if not keys:
                cells.append(dict(entry=scope, member=name, consumer='*', fed=True, observed_by=[],
                                  note='no added register of ON belongs to this cut member'))
                continue
            for cls, objs in sorted(classes.get(scope, {}).items()):
                def fed_obj(o):
                    return o in down or any(h.startswith(o + '.') for h in down)
                fed = sorted(o for o in objs if fed_obj(o))
                c = dict(entry=scope, member=name, consumer=cls, fed=bool(fed), objects=len(objs), fed_objects=len(fed),
                         observed_by=[], bits=len(keys))
                if fed:
                    cone = fanin(on, objs)
                    if (scope, cls) not in controls:          # the probe itself must accept the unmutated cut
                        s0 = EN.Structural(off, on, spec, lags, cone=cone, only=cls, classify=lambda lb: object_class(on, lb))
                        controls[(scope, cls)] = s0.run(functions=False)
                    ctl = controls[(scope, cls)]
                    mc = fanin(mut, objs)
                    s = EN.Structural(off, mut, spec, lags, cone=mc, only=cls, classify=lambda lb: object_class(mut, lb))
                    r = s.run(functions=False)
                    why = next((e for e in s.errors if e.startswith('LAG')), (r['errors'] or [''])[0])
                    c['structural_mutation'] = dict(name='drop %s, probe of %s fan-in' % (name, cls), verdict=r['verdict'],
                                                    control=ctl['verdict'], why=why[:200])
                    if ctl['verdict'] == 'PASS' and r['verdict'] == 'FAIL' and why.startswith('LAG'):
                        c['observed_by'].append('structural')
                    elif ctl['verdict'] != 'PASS':
                        c['structural_mutation']['control_why'] = (ctl['errors'] or [''])[0][:200]
                cells.append(c)
    return cells, mem


def finish(cells, mem, lags, consumer_detail, consumer_muts, bench_muts, spec_muts, logs):
    """add calendar-consumer cells and what the bench mutations observed; set every cell's status"""
    names = sorted({n for _, n in mem})
    for i, d in enumerate(consumer_detail or []):
        if not d.get('delta'):
            continue
        bad = [m for m in consumer_muts if m['verdict'] == 'FAIL']
        for scope in d.get('scopes', []):
            for n in names:
                cells.append(dict(entry=scope, member=n, consumer='calendar:' + d['file'].rsplit('/', 1)[-1], fed=True,
                                  observed_by=['consumers (word-level: shifted / stale table)'] if bad else []))
    for m in bench_muts:
        spec = next((s for s in spec_muts or [] if s.get('name') == m['name']), {})
        for cov in spec.get('x_covers') or []:
            text = logs.get(m['name'], '')
            if m['verdict'] != 'FAIL' or (cov.get('log_re') and not re.search(cov['log_re'], text, re.M)):
                continue
            hit = False
            for c in cells:
                if re.search(cov['member'], c['member']) and re.search(cov['consumer'], c['consumer']):
                    c['observed_by'].append('bench %s%s' % (m['name'], ' (joint: omits several members)' if cov.get('joint') else ''))
                    hit = True
            if not hit:
                cells.append(dict(entry='*', member=cov['member'], consumer=cov['consumer'], fed=True,
                                  observed_by=['bench ' + m['name']], note='bench-only cell'))
    for c in cells:
        c['status'] = 'NOT-FED' if not c['fed'] else ('OBSERVED' if c['observed_by'] else 'UNOBSERVED')
        if c['status'] == 'NOT-FED':
            c['note'] = 'no net of this member reaches the class without crossing another hard block'
    return cells


def without_netlist(resp_lags, bench_muts, spec_muts):
    """matrix when no netlist proof exists: lag entry x cut member, consumer classes unknown; a cell is OBSERVED only if
    a bench mutant that declares it (x_covers.member) FAILED"""
    cells = []
    for r in resp_lags.get('results', []):
        if r.get('status') not in ('APPLIED', 'WIDENED'):
            continue
        for e in r.get('lag', []):
            for b in (r.get('cut') or {}).get('bundles', []) or [dict(name='*')]:
                seen, tried = [], []
                for m in bench_muts:
                    spec = next((x for x in spec_muts if x.get('name') == m['name']), {})
                    if any(re.search(c['member'], b['name']) for c in spec.get('x_covers') or []):
                        tried.append('%s=%s' % (m['name'], m['verdict']))
                        if m['verdict'] == 'FAIL':
                            seen.append('bench ' + m['name'])
                cells.append(dict(entry=e['scope'], member=b['name'], consumer='(not resolved: no netlist proof)', fed=True,
                                  observed_by=seen, mutants_tried=tried, status='OBSERVED' if seen else 'UNOBSERVED'))
    return cells
