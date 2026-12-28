#!/usr/bin/env python3
"""d2_rows.py -- frozen plan D2 (S81 column SPLIT INPUT WORD fix) as plan relay_depth rows.

  d2_rows.py gen   PLAN_IN ROOT IN_DIR ROWS_OUT   work out the rows (needs the netlists under ROOT for the payload meta bits)
  d2_rows.py apply PLAN_IN ROWS PLAN_OUT [d2_exchanges.tsv]
                                                  add them to any plan whose column rows equal those of the base plan; with the
                                                  exchange table (plan repointed to the *_d2 column modules) without the core rows

Same rows as XS4-RTL's mergeD.py on CURE-PLAN-D-NAMED, REPAIR-NETS-D2 and D1-0R01; payload meta bits as in S81-LINT's cure.py.
IN_DIR holds the three frozen tables and xgo_frame_check.py.  (LOGICFIX-COL)
"""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

SCHEMA = 'opentallas.s81.d2_rows.v1'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def table(p):
    lines = [l for l in Path(p).read_text().split('\n') if l.strip() and not l.startswith('#')]
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:]]


def name(t, r):
    k = re.search(r'_r(\d)', t)[1]
    return (re.sub(r'^u_r%s_' % k, '', r['inst']), r.get('port', 'i'), r.get('side'), tuple(r.get('bits') or (0, None)))


def typehash(rows):
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()[:16]


def gen(plan_in, root, ind, out):
    ind = Path(ind)
    spec = importlib.util.spec_from_file_location('x', ind / 'xgo_frame_check.py')
    X = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(X)
    plan = json.loads(Path(plan_in).read_text())
    types = plan['partition_types']
    mods = X.load(plan, Path(root), {})

    def metabits(t, inst):
        M = mods(types[t])
        X.Frame([t], types, mods, ())
        bf = [(i, c) for i, (m, c) in M.inst.items() if m.startswith('dsfd_bf_front')]
        found = {}
        o = M.inst[inst][1]['o']
        ix = {n: z for z, n in enumerate(o)}
        for i, c in bf:
            for n in c['xb_meta']:
                while n and n not in ix:
                    if n in M.drv:
                        a, pin, b = M.drv[n]
                        mm, cc = M.inst[a]
                        if 'cfifo' in mm:
                            break
                        n = cc[next(x for q, x in X.PASS if q.match(mm))[pin]][b]
                    elif n in M.alias:
                        n = M.alias[n]
                    else:
                        break
                if n in ix:
                    found[ix[n]] = 1
        return sorted(found)

    adds, seen = [], set()
    cores = {}
    for r in table(ind / 'CURE-PLAN-D-NAMED-1226.tsv'):
        t, i, v = r['type'], r['instance'], r['registers']
        if (t, i) in seen:
            continue
        seen.add((t, i))
        cores.setdefault(t, {})[i] = r['core_version']
        g = {a: int(b) for a, b in re.findall(r'(data|meta|xa|xb|cc)(\d+)', v)}
        if v.startswith('payload'):
            d, m = g['data'] - 2, g['meta'] - 2
            if d:
                adds.append((t, dict(inst=i, port='i', D=d, bits=[0, 535], side='sink')))
            if m - d:
                bits = metabits(t, i)
                assert bits, 'no meta bits found for %s %s' % (t, i)
                adds.extend((t, dict(inst=i, port='i', D=m - d, bits=[z, z], side='sink')) for z in bits)
        elif v.startswith('base'):
            for p, k in (('xai', 'xa'), ('xbi', 'xb'), ('cci', 'cc')):
                if g[k] > 2:
                    adds.append((t, dict(inst=i, port=p, D=g[k] - 2, side='sink')))
        else:
            raise SystemExit('unknown core ' + v)
    for r in table(ind / 'REPAIR-NETS-D2-1226.tsv'):
        p = r['pin_bus']
        b = re.search(r'\[(\d+):(\d+)\]', p)
        q = dict(inst=r['sink_instance'], port=p.split('[')[0], D=int(r['registers_per_bit']), side='sink')
        if b:
            q['bits'] = [int(b[1]), int(b[2])]
        adds.append((r['column_type'], q))
    for r in table(ind / 'D1-0R01-1226.tsv'):
        inst, port = r['node_pin'].split('.')
        adds.append((r['column_type'], dict(inst=inst, port=port, D=int(r['registers_added']), side='sink')))
    touched = sorted({t for t, _ in adds})
    doc = dict(schema=SCHEMA, base_plan_sha256=sha(plan_in),
               inputs={f: sha(ind / f) for f in ('CURE-PLAN-D-NAMED-1226.tsv', 'REPAIR-NETS-D2-1226.tsv', 'D1-0R01-1226.tsv')},
               types={t: dict(base_rows=typehash(types[t]['relay_depth']), add=[r for u, r in adds if u == t], core_versions=cores.get(t, {}))
                      for t in touched})
    Path(out).write_text(json.dumps(doc, indent=1, sort_keys=True))
    print('types', len(touched), 'exchanges', len(seen), 'rows', len(adds), 'sha256', sha(out))


def drop_core_rows(doc, exchanges):
    """remove the rows that stand for a deeper station module (d2_exchanges.tsv column 5): the RTL names the module"""
    n = 0
    for line in Path(exchanges).read_text().split('\n')[1:]:
        if not line:
            continue
        t, inst, _, _, stand = line.split('\t')
        add = doc['types'][t]['add']
        for item in stand.split(';'):
            port, d, sel = re.match(r'^(\w+)\+(\d+)(?:\[(.*)\])?$', item).groups()
            want = [None] if sel is None else [[z, z] for z in range(44)] if sel == 'meta bits' else [[int(x) for x in sel.split(':')]]
            for bits in want:
                hit = [r for r in add if (r['inst'], r['port'], r['D'], r.get('bits')) == (inst, port, int(d), bits)]
                assert len(hit) == 1, (t, inst, port, d, bits, len(hit))
                add.remove(hit[0])
                n += 1
    return n


def apply(plan_in, rows, out, cores_in_rtl=None):
    doc = json.loads(Path(rows).read_text())
    assert doc['schema'] == SCHEMA
    if cores_in_rtl:
        print('D2_ROWS core rows dropped', drop_core_rows(doc, cores_in_rtl))
    plan = json.loads(Path(plan_in).read_text())
    types = plan['partition_types']
    wrong = [t for t, v in doc['types'].items() if t not in types or typehash(types[t].get('relay_depth')) != v['base_rows']]
    if wrong:
        raise SystemExit('D2_ROWS STOP: column rows differ from the base plan in %d types, e.g. %s' % (len(wrong), wrong[:3]))
    new = summed = 0
    for t, v in doc['types'].items():
        have = types[t]['relay_depth']
        for r in v['add']:
            for q in have:
                if name(t, q) == name(t, r):
                    q['D'] = int(q['D']) + int(r['D'])
                    summed += 1
                    break
            else:
                have.append(dict(r))
                new += 1
    Path(out).write_text(json.dumps(plan))
    print('D2_ROWS APPLIED types', len(doc['types']), 'new rows', new, 'summed', summed, 'out sha256', sha(out))


if __name__ == '__main__':
    dict(gen=gen, apply=apply)[sys.argv[1]](*sys.argv[2:])
