#!/usr/bin/env python3
"""AUTOLOOP adapter of the S81 column family (col_h9_* / col_h10_*).  Contract: hub lanes/handoff/AUTOLOOP/INTERFACE.md.

  s81_col.py probe --type T [--root REPO]
  s81_col.py apply --request cut_request.json --out DIR [--root REPO] [--from PLAN_KIT.sv] [--no-lag-table]
                   [--die-consumer MANIFEST]   (default off: the response is unchanged without it)
--die-consumer: the exact block also names the die-level consumer of the lag (tools/s81_dv/frame_lag_regen.py, run by
bind_s81_current.sh with FRAME_LAG set): its regeneration from this response's lag, its check with one must-fail control
per word member and for a stale calendar, and the bench mutant of each member (exact_check: x_die_consumer).  Cells of that path no run
has observed (NOT_EXACT) are declared in x_unobserved: exact_check answers CHECK-BLIND at best, never PASS.

A request bundle is mapped to the frame generator with no per-type table: the start instance named in the bound netlist
(u_bound.u_u_[r<n>_]<inst>...) is looked up in the plan-kit module <master>_l4_lp_r<n>; a column station (u_t<k>, its
__payload twin) or the first relay that station drives selects   frame_band_plan.py --station-stage u_t<k>   (one relay
stage on EVERY forward output of the station and its payload twin: the whole column word, never a partial cut; the tool
itself refuses unless the flat-twin trace and the re-extracted frame schedule agree).  Any other start (a landed band
input, a later relay, a qbank, a binder station chain) has no generator knob yet and is answered REFUSED with the knob
that is missing.  Exit 0: every request APPLIED / WIDENED / ALREADY; 3: at least one REFUSED; other: tool error.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TOOL = 'tools/s81_dv/frame_band_plan.py'
BENCH = 'tools/s81_dv/frame_station_stage_bench.sh'
PLAN = 'rtl/dsrom_sys/s81_dv/frame_lp/plan/%s_l4_lp_plan_kit.sv'
TYPE_RE = re.compile(r'col_(h9|h10)_r(\d)(?:_|$)')
PRICE = {'tok_s_pct': -0.03, 'basis': 'DERIVED'}   # +1 stage on a column lane (TIMING-FUNDAMENTAL 12-03 section 6)


def sha12(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:12] if os.path.exists(path) else ''


def master_band(type_id):
    m = TYPE_RE.match(type_id)
    if not m:
        raise SystemExit('s81_col: not a column type: %s' % type_id)
    return 'col_' + m.group(1), 'r' + m.group(2)


def load_module(root, master, band, src=None):
    """-> {instance name: {'master', 'conns'}} of the band module of the plan kit"""
    sys.path[:0] = [os.path.join(root, 'tools/s81_dv'), os.path.join(root, 'tools'), os.path.join(root, 'tools/s81'),
                    os.path.join(root, 'tools/landed_parent')]
    import frame_station_stage as F
    text = open(src or os.path.join(root, PLAN % master)).read()
    for name, a, b in F.modules(text):
        if name == '%s_l4_lp_%s' % (master, band):
            return F, F.instances(text[a:b])
    raise SystemExit('s81_col: no module %s_l4_lp_%s in the plan kit' % (master, band))


def flat(n):
    return re.sub(r'_+', '_', n)


def find_inst(ins, text):
    """plan-kit instance named by a bound-netlist path (longest match of the flattened hierarchy), or None"""
    if not text:
        return None
    t = flat(re.sub(r'^u_bound\.', '', text))
    t = re.split(r'[/.\[]', t)[0]
    best = None
    for n in ins:
        f = flat(n)
        if t == f or t.endswith('_' + f) or t.endswith(f):
            if best is None or len(f) > len(flat(best)):
                best = n
    return best


def is_station(F, ins, n):
    return n in ins and ins[n]['master'].startswith('ot_s81_sstn_')


def driver_station(F, ins, n):
    """the column station whose forward output feeds input i of relay n directly, or None"""
    if n not in ins or 'i' not in ins[n]['conns']:
        return None
    bits = set(F.bits_of(ins[n]['conns']['i'][0]))
    for s, o in ins.items():
        if not is_station(F, ins, s):
            continue
        for p in F.forward_ports(o['master'], o['conns']):
            if bits & set(F.bits_of(o['conns'][p][0])):
                return s
    return None


def station_of(F, ins, bundle):
    """(base station instance | None, reason)"""
    src = (bundle.get('from') or {}).get('inst') or bundle.get('rtl_hint') or bundle.get('name')
    n = find_inst(ins, src)
    if n is None:
        return None, 'start instance %r is not an instance of the plan-kit band module' % src
    if is_station(F, ins, n):
        return n[:-len('__payload')] if n.endswith('__payload') else n, ''
    d = driver_station(F, ins, n)
    if d:
        return d[:-len('__payload')] if d.endswith('__payload') else d, ''
    return None, ('start %s (%s) is not a column station nor a relay fed by one: needs the bus-level cut-set stage '
                  '(tools/s81_dv/frame_cut_stage.py, not on main yet)' % (n, ins[n]['master']))


def staged(ins, st):
    return any(n.startswith('u_y_stg_' + st[2:] + '_') for n in ins)


def probe(a):
    master, band = master_band(a.type)
    F, ins = load_module(a.root, master, band, a.src)
    st = sorted(n for n in ins if is_station(F, ins, n) and not n.endswith('__payload'))
    out = {'type': a.type, 'master': master, 'band': band,
           'stations': {s: ('STAGED' if staged(ins, s) else 'FREE') for s in st},
           'support': {'FF': 'PARTIAL: stage at a column station / first relay of its hop', 'MACRO': 'PARTIAL: same',
                       'PORT': 'NO: landed band inputs need frame_cut_stage', 'LOOP': 'NO', 'RESET': 'NO',
                       'RESEAT': 'NO'}}
    print(json.dumps(out, indent=1))
    return 0


DIE_TOOL = 'tools/s81_dv/frame_lag_regen.py'
# cells of the die-consumer path no run has observed (measured on col_h9 u_t0): (member suffix, consumer, why).  Never
# reported exact / PASS.
NOT_EXACT = (('.cc', 'die:element go pins (14 elements)', 'cc to go: the lock-step never pulses go (DIECOMP/T2)'),
             ('.cc', 'die:BF f_prog pins (u_e4, u_e8)', 'silent in the lock-step (DIECOMP/T2)'),
             ('.cc', 'die:u_c* and u_s* pins', 'the bench has no probe on them (DIECOMP/T2)'),
             ('__payload.o', 'die:as-built frame calendar', 'BF fronts are not scheduled: the dropped payload passed'))


def not_exact(members):
    return [{'member': m, 'consumer': c, 'why': w} for m in members for suffix, c, w in NOT_EXACT if m.endswith(suffix)]


def die_consumer(a, req, results, members, env, exact, sh):
    """opt-in: private lag table of this response, die-level regeneration and its must-fail controls"""
    import cutreq
    lagp = os.path.join(os.path.abspath(a.out), 'die_lag.json')
    resp = {'results': results}
    table, _ = cutreq.merge_lag(cutreq.empty_lag('S81'), cutreq.response_lag_entries(req, resp), req.get('plan'))
    cutreq.write_json(table, lagp)
    drop = 'MUT_DROP=' + ' '.join(members)
    env.append(drop)                      # prep (and the lock runs) see the member mutants
    exact['x_prep'] = env + exact['x_prep'][exact['x_prep'].index('bash'):]
    exact['mutations'] += [{'name': 'drop-' + m, 'argv': sh('lock', 'drop_' + m.replace('.', '_'), exact['x_bench_out']),
                            'expect': 'FAIL'} for m in members]
    exact['x_prepare'] = [['{python}', DIE_TOOL, 'regen', '--lag', lagp, '--manifest', a.die_consumer, '--out',
                           '{out}/die']]
    exact['x_die_consumer'] = {'tool': DIE_TOOL, 'lag': lagp, 'manifest': a.die_consumer, 'members': members,
                               'scopes': sorted({e['scope'] for e in table['entries']})}
    cells = not_exact(members)
    exact['x_die_consumer'].update(exact=False, not_exact_members=sorted({c['member'] for c in cells}))
    exact['x_unobserved'] = cells


def apply(a):
    sys.path.insert(0, os.path.join(a.root, 'tools/autoloop'))
    import cutreq
    req = cutreq.load_request(a.request)
    if req['die'] != 'S81':
        raise SystemExit('s81_col: die %s' % req['die'])
    master, band = master_band(req['type'])
    src = a.src or os.path.join(a.root, PLAN % master)
    F, ins = load_module(a.root, master, band, src)
    os.makedirs(a.out, exist_ok=True)
    results, stations, per = [], [], {}
    for q in req['requests']:
        rid = q['id']
        if q['construct'] != 'stage' or q['family'] not in ('FF', 'MACRO', 'PORT'):
            results.append({'id': rid, 'status': 'REFUSED', 'reason': 'NO-GENERATOR-KNOB: the column generator has '
                            'only the register-stage construct for FF / MACRO / PORT bundles (asked %s / %s)'
                            % (q['family'], q['construct'])})
            continue
        st, why = station_of(F, ins, q['bundle'])
        if st is None:
            results.append({'id': rid, 'status': 'REFUSED', 'reason': 'NO-GENERATOR-KNOB: ' + why})
            continue
        if staged(ins, st):
            results.append({'id': rid, 'status': 'REFUSED', 'reason': 'NO-GENERATOR-KNOB: station %s already carries a '
                            'stage; a second stage on the same hop needs frame_cut_stage' % st})
            continue
        per[rid] = st
        if st not in stations:
            stations.append(st)
    outputs, exact, rebuild, new_plan = [], {}, {}, ''
    if stations:
        rel = os.path.relpath(os.path.abspath(a.out), a.root)
        if rel.startswith('..'):
            raise SystemExit('s81_col: --out must be inside the repository (the twin directory is a repository path)')
        out_sv = os.path.join(a.out, os.path.basename(PLAN % master))
        argv = ['--master', master, '--from', os.path.relpath(src, a.root), '--station-stage', ','.join(stations),
                '--twin-dir', os.path.join(rel, 'twin'), '--out', os.path.join(rel, os.path.basename(out_sv)),
                '--map', os.path.join(rel, 'map.json')]
        r = subprocess.run([sys.executable, TOOL] + argv, cwd=a.root, capture_output=True, text=True)
        open(os.path.join(a.out, 'generator.log'), 'w').write(r.stdout + r.stderr)
        if r.returncode != 0 and 'StageError' not in r.stdout + r.stderr:
            # not a refusal of the cut: the generator itself could not run (e.g. inputs missing from a sparse checkout)
            sys.stderr.write((r.stdout + r.stderr)[-2000:])
            raise SystemExit('s81_col: generator tool error (rc %d), no response written; log %s'
                             % (r.returncode, os.path.join(a.out, 'generator.log')))
        if r.returncode != 0:
            tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or ['']
            for rid in per:
                results.append({'id': rid, 'status': 'REFUSED', 'reason': 'INEXACT-AS-ASKED: generator refused the cut: '
                                + tail[0][:300], 'widen_to': 'bus-level cut (frame_cut_stage)'})
            per, stations = {}, []
        else:
            m = json.load(open(os.path.join(a.out, 'map.json')))
            em = m['emission_delta'][master]
            cut = [{'name': '%s.%s' % (e['station'], e['port']), 'bits': e['width']}
                   for e in m['plan_edits'] if e['module'] == m['plan_edits'][0]['module']]
            for rid, st in per.items():
                mine = [c for c in cut if c['name'].split('.')[0] in (st, st + '__payload')]
                results.append({'id': rid, 'status': 'WIDENED', 'reason': 'whole column word of station %s (base + '
                                'payload forward outputs)' % st,
                                'generator': {'tool': TOOL, 'args': argv}, 'cut': {'bundles': mine, 'instances':
                                'every instance built from the plan kit of %s' % master},
                                'lag': [{'scope': 'frame:%s:station:%s' % (master, st), 'delta_cycles': 1, 'rate': 1,
                                         'access_cycles': 1}],
                                'price': dict(PRICE), 'x_emission_delta': em.get('elements')})
            outputs = [{'path': PLAN % master, 'sha_before': sha12(src), 'sha_after': sha12(out_sv)}]
            new_plan = os.path.join(rel, os.path.basename(out_sv))
            s0 = stations[0]
            env = ['env', 'MASTER=' + master, 'STATIONS=' + ','.join(stations), 'TWIN_DIR=' + os.path.join(rel, 'bench'),
                   'MUT_ONE=%s.xa' % s0, 'MUT_NOPAY=' + ','.join('%s.%s' % (t, p) for t in stations for p in ('xa', 'xb', 'cc'))]
            bo = os.path.join(rel, 'bench_out')
            sh = lambda *x: env + ['bash', BENCH] + list(x)
            exact = {'bench_off': sh('seam', 'base', bo), 'bench_on': sh('lock', 'stg', bo),
                     'mutations': [{'name': 'one-port-only', 'argv': sh('lock', 'xaonly', bo), 'expect': 'FAIL'},
                                   {'name': 'payload-omitted', 'argv': sh('lock', 'nopay', bo), 'expect': 'FAIL'},
                                   {'name': 'stale-calendar', 'argv': sh('seam', 'stale', bo), 'expect': 'FAIL'}],
                     'lag_table': os.path.join(rel, 'twin', master + '_schedule.json'),
                     'x_prep': sh('prep', bo), 'x_bench_on_framed': sh('seam', 'stg', bo)}
            if a.die_consumer:
                exact['x_bench_out'] = bo
            if a.die_consumer:
                die_consumer(a, req, results, sorted(c['name'] for c in cut), env, exact, sh)
            rebuild = {'types': [req['type']], 'spec': 'bash tools/autoloop/adapters/s81_col_rebuild.sh %s %s'
                       % (req['type'], new_plan)}
    order = {q['id']: i for i, q in enumerate(req['requests'])}
    results.sort(key=lambda x: order[x['id']])
    resp = {'schema': cutreq.RESPONSE_SCHEMA, 'die': req['die'], 'type': req['type'], 'iter': req['iter'],
            'request_sha': cutreq.request_sha(req), 'results': results, 'outputs': outputs, 'new_plan': new_plan,
            'exact': exact, 'rebuild': rebuild}
    cutreq.validate(resp, cutreq.RESPONSE_SCHEMA)
    errs = cutreq.check_response(resp, req)
    if errs:
        raise SystemExit('s81_col: response invalid: ' + '; '.join(errs))
    cutreq.write_json(resp, os.path.join(a.out, 'cut_response.json'))
    if stations and not a.no_lag_table:
        cutreq.record_lock(a.root, req, resp)      # DIECOMP lockfile physical/die_plan/s81/die_lock.json
        p = cutreq.lag_path(a.root, 'S81')
        table, ch = cutreq.merge_lag(cutreq.load_lag(p, 'S81'), cutreq.response_lag_entries(req, resp), req.get('plan'))
        if ch:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            cutreq.write_json(table, p)
    n_ref = sum(1 for x in results if x['status'] == 'REFUSED')
    print('s81_col: %d request(s): %d applied on stations %s, %d refused -> %s'
          % (len(results), len(results) - n_ref, ','.join(stations) or '-', n_ref, os.path.join(a.out, 'cut_response.json')))
    return 3 if n_ref else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('probe'); p.add_argument('--type', required=True)
    q = sub.add_parser('apply'); q.add_argument('--request', required=True); q.add_argument('--out', required=True)
    q.add_argument('--no-lag-table', action='store_true')
    q.add_argument('--die-consumer', metavar='MANIFEST', default=os.environ.get('OT_AUTOLOOP_S81_DIE_CONSUMER', ''))
    for x in (p, q):
        x.add_argument('--root', default=ROOT); x.add_argument('--from', dest='src')
    a = ap.parse_args(argv)
    a.root = os.path.abspath(a.root)
    return probe(a) if a.cmd == 'probe' else apply(a)


if __name__ == '__main__':
    sys.exit(main())
