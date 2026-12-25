#!/usr/bin/env python3
"""AUTOLOOP adapter of the S81 svc slices (svc_hi_* / svc_lo_*).  Knobs and refusals: hub lanes/posts/
FABLE-REVIEW-S81-SETUP.md entries AUTOLOOP-ANSWER and REDESIGN PROPOSAL (12-03).

  s81_svc.py probe --type T
  s81_svc.py apply --request cut_request.json --out DIR [--root REPO] [--asbuilt FILE] [--no-lag-table]

Every cut is a die-wide as-built define, i.e. uniform on all 16 slices, hi and lo together (a per-slice or per-type svc
cut gives unequal operand arrival and is inexact): every taken request is WIDENED.  Depths are the redesign's bench-
proven values (a request asking for more gets more).  Generator: tools/die_plan/rows_s81_svc_defines.py (plan unchanged).
Lag consumer: lower_svc.py schedule dates (P_ARR / PV_LAT / SOT_W_LAT) for the same depths, proved by
s81_svc_bench.py (16-slice lower bench; mutation = the compiler's shifted-calendar image).  The die schedule ROM is
SVC-SCHED's (a uniform depth adds no slice-to-slice difference); die-level lag consumption is DIECOMP's.
--asbuilt: apply the generator to a copy of that as-built manifest in DIR and report its shas.
"""
import json
import os
import re
import shutil
import sys

import s81_lss_common as C

sys.path.insert(0, os.path.join(C.ROOT, 'tools/die_plan'))
import rows_s81_svc_defines as ROW  # noqa: E402

TOOL = 'tools/die_plan/rows_s81_svc_defines.py'
BENCH = 'tools/autoloop/adapters/s81_svc_bench.py'
CAL = 'tools/autoloop/adapters/s81_svc_cal.py'
TYPE_RE = re.compile(r'svc_(hi|lo)_')
REP = 'svc_hi_dsdv_svc_rs__t4'
ALL_SVC = 'all 16 svc slices, hi and lo together (die-wide as-built define: every svc_* type)'

# knob -> define, redesign depth (None = a switch), lag scope, cycles per unit of depth, bench option
KNOBS = {
    'ATT_K': ('OT_SVC_ATT_K', 10, 'svc:all-slices:u_att relay in+out (P_ARR, PV_LAT, SOT_W_LAT + 2K)', 2, '--svc-cut-k'),
    'SETAP': ('OT_SVC_SETAP_D', 3, 'svc:all-slices:SE tap (se_v / SM e rows)', 1, '--svc-setap-d'),
    'PTAP': ('OT_SVC_PTAP_D', 3, 'svc:all-slices:P tap (pp_v; P_ARR + D)', 1, '--svc-ptap-d'),
    'PCPIPE': ('OT_SVC_PCPIPE', 6, 'svc:all-slices:HBM request wire qrq->rq (elastic, DQ credits unchanged)', 1, '--pcpipe'),
    'RDREG': ('OT_S81_SVC_PBUF_RDREG', None, 'svc:all-slices:pbuf SRAM word captured before formatting', 0, '--rdreg'),
}

# the score-exchange taps: a tap stage cuts only arcs LAUNCHED by the tap (t_* -> SE assembler, rt_* -> P word path);
# (regex over the launch side, regex over the capture side, knob).  A path launched by a tap-fed register (pp_v -> ...) is
# downstream of the stage and is not cut by it.
TAPS = [(r'(u_sx|hrow).*(?<![a-z])rt_(o|d|v)(?![a-z])', r'.', 'PTAP'),
        (r'(u_sx|hrow).*(?<![a-z])t_(o|v|y|m|row|last|f)(?![a-z])', r'se_(acc|d|v|flag|nxt)(?![a-z])', 'SETAP')]

# first match wins: (regex over every name of the bundle, knob or None, reason when None)
RULES = [
    (r'attn_i\b|attn_i\[|cland', None, 'svc cland forwarded-clock latch class: judged an ideal-clock artefact until a CTS '
     'database exists (review C6)'),
    (r'svc_pc|\bqrq\b|u_pc\w*[./].*\brq\b', 'PCPIPE', ''),
    (r'native_memory', None, 'native_memory 2-cycle writers are planned, not written (review C4)'),
    (r'pfire|pk_n|ra_n|u_pbuf_mem\.(ra_q|byp_v|\S*r_addr)', None, 'pbuf look-ahead ADDRESS side: OT_S81_SVC_PBUF_RDREG registers only the read word, '
     'it leaves pfire -> pk_n -> ra_n unchanged; no knob cuts the address arc'),
    (r'u_pbuf\w*[./].*(rd|prw)|\bprw\b|u_p_source', 'RDREG', ''),
    (r'hrow\S*[./ ].*(?<![a-z])l_(i|v|d)(?![a-z])|(?<![a-z])pl_v(?![a-z])', None, 'controller -> hrow l_i stage OT_SVC_LTAP_D is planned, not written (review C1)'),
    (r'u_bin_', None, 'landing bin -> controller: relay stations per landing group are planned, not written (review C3)'),
    (r'w_mask|\bpq\b|u_irg', None, 'ingress pq -> bank broadcast: registered copy per bank is planned, not written (review C7)'),
    (r'u_att\b|u_att[./_]|dsdv_svc_att|\bak_', 'ATT_K', ''),
    (r'u_su_|su_sm|dsdv_sm_so|u_sm\b|g_smt_|u_sms_|u_smq', None, 'su-memory boundary stage OT_SVC_SMTAP_D is planned, not written (review C3)'),
]


def knob_of(q):
    """-> (knob, '') or (None, reason)"""
    if q['family'] == 'RESET' or q['construct'] == 'reset':
        return None, 'reset relay ranks (kit reset_tree.tcl + reset contract) are planned, not written (review C5)'
    if q['family'] == 'RESEAT':
        return None, 'svc reach is not fixed by a re-seat (zero-wire floorplan passes; strips need stages or tiles)'
    if q['construct'] == 'rate':
        return None, 'no svc rate / phase-enable knob'
    t = C.text_of(q)
    side = {k: ' '.join(str(v) for v in (q['bundle'].get(k) or {}).values()) for k in ('from', 'to')}
    for src, dst, knob in TAPS:
        if re.search(src, side['from']) and re.search(dst, side['to']):
            return (None, 'no multicycle access on a tap arc') if q['construct'] == 'multicycle' else (knob, '')
    for rx, knob, why in RULES:
        if re.search(rx, t):
            if q['construct'] == 'multicycle' and knob != 'RDREG':
                return None, 'no multicycle access on this arc (knob %s is a stage)' % knob
            return knob, why
    return None, 'no svc depth knob matches this bundle'


def consumers(depth, defs):
    """exact_check x_prepare / x_consumers: the compiler dates (lower_svc) move by exactly the declared depths; the SE tap
    moves no date and is covered by the closing profile's PIO slack.  PCPIPE has no calendar consumer (elastic under DQ
    credits): exact_check reports its lag uncovered until one exists."""
    cal = ['{python}', CAL]
    prep = cal + ['dump', '--out', '{out}/cal']
    for d in defs:
        prep += ['--define', d]
    scope = lambda *k: '|'.join(re.escape(KNOBS[x][2]) for x in k if x in depth)
    delta = lambda k, key: 2 * depth[k] if k == 'ATT_K' else (depth[k] if key == 'P_ARR' else 0)
    cons = []
    for key, knobs in (('P_ARR', ('ATT_K', 'PTAP')), ('PV_LAT', ('ATT_K',)), ('SOT_W_LAT', ('ATT_K',))):
        have = [k for k in knobs if k in depth]
        if have:
            cons.append({'scope': scope(*have), 'type': 'json_delta', 'off': '{out}/cal/off_%s.json' % key,
                         'on': '{out}/cal/on_%s.json' % key, 'keys': key, 'delta': sum(delta(k, key) for k in have)})
    if 'SETAP' in depth:
        cons.append({'scope': scope('SETAP'), 'type': 'argv', 'argv': cal + ['pio-slack', '--setap', str(depth['SETAP'])],
                     'mutation': cal + ['pio-slack', '--setap', '13']})
    if 'RDREG' in depth:
        cons.append({'scope': scope('RDREG'), 'type': 'argv', 'argv': cal + ['pio-slack', '--setap', '0'],
                     'mutation': cal + ['pio-slack', '--setap', '13']})
    return [prep], cons


def probe(a):
    lo = a.type.startswith('svc_lo_')
    no = 'NO: svc lo is flat (700-810k cells), re-partition first (redesign architect REFUSE)'
    sup = {'FF': 'PARTIAL: SE/P tap, att cut, PC request wire; l_i, su-mem, ingress bcast knobs not written',
           'PORT': 'PARTIAL: same knobs when the port bundle is on those arcs', 'MACRO': 'PARTIAL: pbuf read word (RDREG), att memories (ATT_K)',
           'LOOP': 'PARTIAL: only arcs the schedule dates cover (ATT_K)', 'RESET': 'NO: reset ranks planned', 'RESEAT': 'NO'}
    return {'type': a.type, 'representative': REP, 'support': {k: no for k in sup} if lo else sup,
            'knobs': {k: {'define': v[0], 'depth': v[1]} for k, v in KNOBS.items()}}


def apply(a, req):
    if not TYPE_RE.match(req['type']):
        return C.finish('s81_svc', a, req, [C.refused(q['id'], 'NOT-MY-FAMILY', 'not an svc type') for q in req['requests']])
    if req['type'].startswith('svc_lo_'):
        return C.finish('s81_svc', a, req, [C.refused(q['id'], 'NO-GENERATOR-KNOB', 'svc lo is flat: re-partition '
                                                      'before any cut (redesign architect REFUSE)') for q in req['requests']])
    results, take, depth = [], [], {}
    for q in req['requests']:
        knob, why = knob_of(q)
        if knob is None:
            results.append(C.refused(q['id'], 'NO-GENERATOR-KNOB', why))
            continue
        d = KNOBS[knob][1]
        if d is not None:
            d = max(d, C.asked(q, 'stages', 1), depth.get(knob, 0))
        depth[knob] = d
        take.append((q, knob))
    if not take:
        return C.finish('s81_svc', a, req, results)
    names = [k for k in KNOBS if k in depth]
    defs = [KNOBS[k][0] + ('' if depth[k] is None else '=%d' % depth[k]) for k in names]
    bench = []
    for k in names:
        bench += [KNOBS[k][4]] + ([] if depth[k] is None else [str(depth[k])])
    args = ['--asbuilt', '{asbuilt}']
    for d in defs:
        args += ['--define', d]
    for q, knob in take:
        define, _, scope, per, _opt = KNOBS[knob]
        d = depth[knob]
        delta = 0 if d is None else per * d
        why = 'uniform on all 16 slices: %s%s' % (define, '' if d is None else '=%d' % d)
        if knob == 'RDREG':
            lags, pct, basis = [C.lag(scope, 0, kind='region')], 0.0, 'DERIVED'
        elif knob == 'PCPIPE':
            lags, pct, basis = [C.lag(scope, delta, kind='region')], 0.0, 'DERIVED'   # 16-slice bench job cycles unchanged (3467, 12-03)
        else:
            lags, pct, basis = [C.lag(scope, delta, kind='region')], -1.8, 'MODEL'    # upper bound: whole job 3467 -> 3530 at K10/3/3
        results.append(C.applied(q['id'], 'WIDENED', why, TOOL, args, [C.bundle_ref(q)], ALL_SVC, lags, pct, basis))
    outputs, new_plan = [], 'plan unchanged; as-built defines += ' + ' '.join(defs)
    os.makedirs(a.out, exist_ok=True)
    spec = os.path.join(a.out, 's81_svc_defines.json')
    json.dump({'defines': defs, 'row': 'script:%s::{in} {out} {report} --asbuilt <ASBUILT> %s --reproof <REPROOF>'
               % (TOOL, ' '.join('--define ' + d for d in defs))}, open(spec, 'w'), indent=1)
    if a.asbuilt:
        tree = os.path.join(a.out, 'tree')
        os.makedirs(tree, exist_ok=True)
        shutil.copyfile(a.asbuilt, os.path.join(tree, 'asbuilt.json'))
        try:
            rep = ROW.apply_row(tree, 'asbuilt.json', defs)
        except ROW.RowError as e:
            raise SystemExit('s81_svc: %s' % e)
        outputs = [{'path': os.path.abspath(a.asbuilt), 'sha_before': rep['sha_before'], 'sha_after': rep['sha_after']}]
        if not rep['added']:
            for r in results:
                if r['status'] == 'WIDENED':
                    r.update(status='ALREADY', reason='the as-built manifest already carries ' + ' '.join(defs))
    else:
        outputs = [{'path': spec, 'sha_before': '', 'sha_after': C.sha12(spec)}]
    def run(mode):
        return ['{python}', BENCH, '--mode', mode, '--out', '{out}/svcbench'] + bench
    exact = {'bench_off': run('off'), 'bench_on': run('on'),
             'mutations': [{'name': 'shifted-calendar', 'argv': run('mutant'), 'expect': 'FAIL'}],
             'lag_table': cutreq_lag(a.root),
             'x_run': {'mem': 150, 'threads': 16, 'disk': 30, 'hosts': 'epyc13'}}
    exact['x_prepare'], exact['x_consumers'] = consumers(depth, defs)
    if a.asbuilt:
        asb = os.path.abspath(a.asbuilt)
        exact['x_identity'] = [{'regen': ['{python}', TOOL, asb, '{out}/identity.json', '{out}/identity_report.json',
                                          '--asbuilt', asb], 'out': '{out}/identity.json', 'ref': asb}]
    rebuild = {'types': [req['type']], 'spec': 'reprove (%s reprove) then row_gate with the row of %s; svc route only after '
               'the SVC-SCHED schedule event (ROM from the bind, tools/s81_dv/svc_rs/svc_sched_from_bind.py)' % (TOOL, spec),
               'x_ruling': 'redesign: rebuild the representative %s only' % REP}
    return C.finish('s81_svc', a, req, results, outputs, new_plan, exact, rebuild)


def cutreq_lag(root):
    p = C.cutreq.lag_path(root, 'S81')
    return os.path.relpath(p, root) if os.path.abspath(root) == C.ROOT else p


def extra(p):
    p.add_argument('--asbuilt', default=os.environ.get('OT_AUTOLOOP_ASBUILT', ''))


def main(argv=None):
    return C.cli('s81_svc', __doc__, probe, apply, argv, extra)


if __name__ == '__main__':
    sys.exit(main())
