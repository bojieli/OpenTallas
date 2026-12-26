"""ectl_values.py PLAN LANDING SCORE OUT : values every head controller of the KV die has to be built with, from the lane tables of ONE plan.
  RESPONSE_LAT = 8 + request lane (o_ectl rq) + answer lane (krsp)     QK_ISSUE_AGE = RESPONSE_LAT + 11     HXK = 15 + score path (t/e -> head -> s0..s3)
Lanes: registered cycles pin to pin (PLAN latency.lanes[].cycles, plus the landing pad if LANDING has an entry for the lane at that sink).
SCORE: output of ectl_score_paths.py for the same LANDING (path through the bound netlist); registers inside the type (relay_depth at ectl.s0..s3) are added.  Fail closed: a missing lane, four score ports that differ, or tables of
another plan stop.  compare(want, record) checks a record of a built core; every quarter core q0..q3 of a type carries the same three values."""
import hashlib, json, sys
NAMES = ('RESPONSE_LAT', 'QK_ISSUE_AGE', 'HXK')
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()


def values(plan, landing, score):
    ty = {p['name']: p['type'] for p in plan['partitions']}
    lanes, land = plan['latency']['lanes'], {}
    for m in landing['members']:
        land.setdefault((m['lane'], m['sink_part']), set()).add(m['pad'])
    at = {}
    for q in plan['ports']:
        i = q['id'].rsplit('_', 1)[0]
        for e, bus, k in (('src', 'o_ectl_Q_N_rq', 'rq'), ('dst', 'i_slg_Q_N_krsp', 'krsp')):
            if q[e].get('bus') == bus:
                pad = land.get((i, q['dst']['part']), {0})
                if len(pad) != 1:
                    raise ValueError(f'{i}: pads {sorted(pad)}')
                at.setdefault(q[e]['part'], {}).setdefault(k, set()).add((i, lanes[i]['cycles'] + next(iter(pad))))
    path = {}
    for r in score['rows']:
        q = path.setdefault(r['partition'], {})
        if r['port'] in q or any(e != r['ectl'] for e, _ in q.values()):
            raise ValueError(f'{r["partition"]}: more than one controller, {r["ectl"]} is the second')
        q[r['port']] = (r['ectl'], r['added_now'])
    extra = lambda t, port: sum(int(e['D']) for e in plan['partition_types'][t].get('relay_depth', []) if e.get('inst') == 'ectl' and e.get('port') == port)
    out = {}; hg = {n for n, t in ty.items() if t == 'kv3_hg' or t.startswith('kv3_hg_')}
    if not hg or set(path) != hg:
        raise ValueError(f'plan has {len(hg)} head-group partitions, the score table {len(path)} with a controller: only in one of them {sorted(hg ^ set(path), key=str)[:6]}')
    for p in sorted(hg):
        a, s = at.get(p, {}), {k: (e, n + extra(ty[p], k)) for k, (e, n) in path.get(p, {}).items()}
        if {len(a.get(k, ())) for k in ('rq', 'krsp')} != {1} or set(s) != {'s0', 's1', 's2', 's3'} or len(set(s.values())) != 1:
            raise ValueError(f'{p}: request {a.get("rq")}, answer {a.get("krsp")}, score path {s}')
        (li, rq), (lk, kr), (ectl, sc) = *a['rq'], *a['krsp'], s['s0']
        lat = 8 + rq + kr
        out[p] = dict(type=ty[p], controller=ectl, lanes={li: rq, lk: kr}, score_path=sc, values=dict(RESPONSE_LAT=lat, QK_ISSUE_AGE=lat + 11, HXK=15 + sc))
    return out


def same_plan(plan_sha256, landing):
    b = (landing.get('plan_binding') or {}).get('plan_sha256')
    if b != plan_sha256:
        raise ValueError(f'landing table was made for plan {str(b)[:12]}, not {plan_sha256[:12]}')


def compare(want, record, db_sha256):
    """findings; empty = this core fits every controller of the plan"""
    if not want:
        return ['no controller in the plan values']
    if not record:
        return ['no record of the built values']
    if record.get('db_sha256') != db_sha256 or len(str(db_sha256)) != 64:
        return [f'record is for database {str(record.get("db_sha256"))[:12]}, not {str(db_sha256)[:12]}']
    v = record.get('values') or {}
    return [f'{p} {n}: built {v.get(n)}, the paths of the plan need {w["values"][n]}' for p, w in want.items() for n in NAMES if v.get(n) != w['values'][n]]


if __name__ == '__main__':
    P, L, S, O = sys.argv[1:5]; sc = json.load(open(S))
    if sc.get('table_sha256', sha(sc['table'])) != sha(L):
        raise SystemExit(f'score table was made from {sc["table"]}, not from {L}')
    if not sc.get('netlist_sha256'):
        raise SystemExit('score table without the sha256 of its netlist: made by an old ectl_score_paths.py')
    land = json.load(open(L)); same_plan(sha(P), land)
    w = values(json.load(open(P)), land, sc)
    json.dump(dict(plan_sha256=sha(P), landing_sha256=sha(L), score_sha256=sha(S), netlist_sha256=sc['netlist_sha256'], controllers=w), open(O, 'w'), indent=1)
    print(len(w), 'controllers', sorted({tuple(x['values'].values()) for x in w.values()}), sha(O))
