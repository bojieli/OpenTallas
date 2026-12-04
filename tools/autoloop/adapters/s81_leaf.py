#!/usr/bin/env python3
"""AUTOLOOP adapter of the S81 leaves (ot_s81sl_leaf__t* / ot_s81sl_kv_leaf__t*).  Scope: lane REDESIGN-LEAF (12-03):
only the zero-feed-through representatives; no core move or outline change; no cut inside a feed-through.

  s81_leaf.py probe --type T
  s81_leaf.py apply --request cut_request.json --out DIR [--root REPO] [--plan PLAN.json] [--bound BOUND.sv] [--no-lag-table]

Construct: n stages on ONE whole core<->core link class (every signal of the class, all lanes: CS_<CLASS>_D of
ot_s81sl_leaf; a part of the class is not a knob).  Generator: tools/die_plan/rows_s81_leaf_cs.py (plan station rows of
the class + n); the die netlist is restaged from them by stage_lfcs_netlist.py.  Lag consumers: the leaf's static
schedule takes the depths as RTL parameters (VP HQX etc.), lower_vs.py reads LF_CS_VER_D; die level = DIECOMP.
Exactness: the beat-leaf bench of that class with the kit's bound depths (off), depth + n (on), and a station mutant
that must FAIL.  A class not in OBSERVED (all of them today) is REFUSED NO-CONSUMER with the candidate row (x_candidate).  --plan default: the live S81 plan of the wave config (hub); --bound default: the kit's bound netlist
(depths 0 when unreadable).
"""
import json
import os
import re
import sys

import s81_lss_common as C

sys.path.insert(0, os.path.join(C.ROOT, 'tools/die_plan'))
import rows_s81_leaf_cs as ROW  # noqa: E402

TOOL = 'tools/die_plan/rows_s81_leaf_cs.py'
TYPE_RE = re.compile(r'ot_s81sl_(kv_)?leaf__')
REPS = ('ot_s81sl_leaf__t27', 'ot_s81sl_leaf__t42')
WAVE = os.path.expanduser('~/coord/autopilot/kit_wave.json')
MACV = ' '.join('physical/asap7_memory_macros_v2/%s/%s.v' % (m, m) for m in
                ('ot_sram_1r1w_128x256_m1_r2c2', 'ot_sram_1r1w_512x128_m4_r2c2', 'ot_rom_4096x72_m8'))
BEATMAC = 'physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r0c0/ot_sram_1r1w_512x128_m4_r0c0.v'
# Link classes whose consumer is OBSERVED: a bench in which a station-skew mutant of that class has been seen to FAIL.
# Empty on 12-03: the beat-leaf SU bench passed off, on AND the late-valid mutant of CS_VNI_D (it issues vs ops 8..13 only,
# nothing crosses u_cst_vni; same result as lane REDESIGN-LEAF), and no other class's mutant has been run.  A class is added
# here only together with the failing run; until then a stage on it is REFUSED NO-CONSUMER.
OBSERVED = frozenset()
CLASSES = ('hi', 'ho', 'vni', 'vno', 'y', 'u', 'sw', 'swr', 'ra', 'rar', 've', 'ver', 'pvs', 'vsp')

# (core of the hard-core pin end, pin regex, core / net of the other end, class)
ENDS = [('vn', r'(hq_|hr_)', r'g_ln|u_l\b', 'hi'), ('vn', r'hw_', r'g_ln|u_l\b', 'ho'),
        ('vn', r'(n_go|n_pre|wl_|hw_|hr_)', r'u_vp|u_u_vp|vp_driver', 'vni'), ('vn', r'hq_', r'u_vp|vp_driver', 'vno'),
        ('vn', r'y', r'u_vq', 'y'), ('vq', r'(u_|um_|u$)', r'u_vs', 'u'), ('vsw', r'i_', r'u_vs(?!w)', 'sw'),
        ('vsw', r'o_', r'u_vs(?!w)', 'swr'), ('rxsf', r'ra_|i_', r'u_vs', 'ra'), ('rxsb', r'o_', r'u_vs', 'rar'),
        ('ve', r'(r_|a_)', r'u_vs', 've'), ('ve', r'(p_|o_|fi)', r'u_vs', 'ver'),
        ('vs', r'x_q', r'u_vp|u_b[01]', 'pvs'), ('vs', r'x_', r'u_vp|u_b[01]', 'vsp')]


def flat(n):
    return re.sub(r'_+', '_', (n or '').replace('.', '_').replace('/', '_'))


def core_of(inst):
    """the sub-leaf a bound instance path names (hard core instance), or None"""
    m = re.search(r'(?:^|_)u_(?:u_)?(vn|vq|vsw|rxsf|rxsb|ve|vs)(?:_u_[abms])?$', flat(inst))
    return m.group(1) if m else None


def class_of(q):
    """-> CS link class of a request bundle, or None"""
    t = C.text_of(q)
    m = re.search(r'u_cst_(vni|vno|vsp|ver|swr|rar|pvs|hi|ho|sw|ra|ve|y|u|m)(?![a-z0-9])', flat(t))
    if m:
        return 'y' if m.group(1) == 'm' else m.group(1)
    b = q['bundle']
    for a, z in (('to', 'from'), ('from', 'to')):
        end, other = b.get(a) or {}, b.get(z) or {}
        core = core_of(end.get('inst'))
        if not core:
            continue
        pin = end.get('pin_or_port') or ''
        far = flat(other.get('inst'))
        for c, prx, orx, cls in ENDS:
            if c == core and re.match(prx, pin) and re.search(flat(orx) if '_' in orx and '|' not in orx else orx, far):
                return cls
    return None


def refusal(typ, q):
    """-> reason string, or None when a CS class stage can answer the request"""
    t = C.text_of(q)
    if typ not in REPS:
        return ('leaf cuts are taken on the redesign representatives only (%s; kv_leaf has none): per-type leaf cuts are '
                'refused by REDESIGN-LEAF' % ', '.join(REPS))
    if q['family'] == 'RESET' or q['construct'] == 'reset':
        return ('reset: full-cycle local reset relay per tap group + reset contract depth is planned, not written '
                '(review L6; REDESIGN-LEAF has not decided the knob)')
    if q['family'] == 'RESEAT' or q['construct'] == 'reseat':
        return 'REDESIGN-LEAF refuses any core move or outline change by the adapter (leaf_resite.py is its row)'
    if re.search(r'u_ft|u_hdly|leafdn|leafup|\bft\d', t):
        return 'feed-through path: planned to leave the leaf (REDESIGN-LEAF refuses cuts inside u_ft_*; review L1/L7)'
    if re.search(r'cland', t):
        return 'port -> cland ring on forwarded clocks: ideal-clock artefact / seat class (review L2), no stage knob'
    if re.search(r'rd_out|u_b[01][./_].*(dout|rd_)', t):
        return 'SRAM bank read arc: register bank at vp_u_b0/b1 rd_out (+1 read, loop schedule) is planned, not written (review L3)'
    if q['construct'] != 'stage':
        return 'no %s knob in the leaf generator' % q['construct']
    if class_of(q) is None:
        return 'bundle is not on a core<->core link class (VP soft logic / driver seats: review L4/L5, knobs not written)'
    return None


def default_plan():
    try:
        return json.load(open(WAVE))['dies']['s81']['plan']
    except (OSError, KeyError, ValueError):
        return ''


def bound_depths(req, bound):
    """{CS_X_D: n} of the kit's bound leaf netlist; {} when none is readable"""
    sys.path.insert(0, os.path.join(C.ROOT, 'tools/die_plan'))
    try:
        if not bound:
            import leaf_cs_depth
            bound = leaf_cs_depth.bound_file(os.path.join(req['kit']['dir'], 'rtl'), req['type'])
        if bound and os.path.isfile(str(bound)):
            import kit_istations
            return {k: v for k, v in kit_istations.native_params(open(str(bound)).read()).items() if k.startswith('CS_')}
    except (OSError, ImportError, KeyError):
        pass
    return {}


def cs_flags(d):
    return ' '.join('-G%s=%d' % (k, v) for k, v in sorted(d.items()) if v)


def bench_argv(cls, tag, depth, define=''):
    """argv of one bench run (exit 0 = PASS, 1 = FAIL, other = build / setup error)"""
    flags = (cs_flags(depth) + (' +define+' + define if define else '')).strip()
    out = '{out}/leafbench/' + tag
    if cls in ('hi', 'ho'):
        return ['env', 'S81SL_CST=%s %s' % (flags, BEATMAC), 'bash', 'tools/s81_slice/beat_bench.sh', out, 'base']
    if cls in ('ve', 'ver'):
        return ['env', 'S81SL_CST=' + flags, 'S81_VS_EXTRA_SOURCES=' + MACV, 'RAW=1', 'bash', 'tools/s81_slice/leaf_eng_bench.sh', out, '0']
    return ['env', 'S81SL_CST=' + flags, 'bash', 'tools/s81_slice/leaf_bench.sh', out, '0', 'L0']


def staged(base, add):
    d = dict(base)
    for c, n in add.items():
        k = 'CS_%s_D' % c.upper()
        d[k] = d.get(k, 0) + n
        if c in ('hi', 'ho'):
            d['CS_%s_GS' % c.upper()] = d[k]      # stage_lfcs_netlist: every hi / ho stage is a shared group stage
    return d


def exact_block(base, add):
    muts = []
    for c, n in sorted(add.items()):
        alone = staged({}, {c: base.get('CS_%s_D' % c.upper(), 0) + n})
        mut = 'OT_S81SL_CST_MUT_LANE' if c in ('hi', 'ho') else 'OT_S81SL_CST_MUT_LATEV'
        muts.append({'name': 'station-skew-' + c, 'argv': bench_argv(c, 'mut_' + c, alone, mut), 'expect': 'FAIL'})
    on = staged(base, add)
    # one bench per family of classes asked (SU / ENG / beat see different seams)
    reps = {('beat' if c in ('hi', 'ho') else 'eng' if c in ('ve', 'ver') else 'su'): c for c in sorted(add)}
    return {'bench_off': bench_argv(reps[min(reps)], 'off_' + min(reps), base) if len(reps) == 1 else
                         bench_argv(reps.get('su', reps[min(reps)]), 'off', base),
            'bench_on': bench_argv(reps.get('su', reps[min(reps)]), 'on', on),
            'mutations': muts, 'lag_table': 'physical/die_plan/s81/autoloop_lag.json',
            'x_more_benches': [bench_argv(c, 'on_' + k, on) for k, c in sorted(reps.items()) if len(reps) > 1 and k != 'su'],
            'x_run': {'mem': 32, 'threads': 8, 'disk': 10}}


def probe(a):
    rep = a.type in REPS
    no = 'NO: non-representative leaf type (REDESIGN-LEAF)'
    sup = {'FF': 'NO: CS_*_D station rows exist, no class has an observed consumer (NO-CONSUMER)', 'PORT': 'NO: feed-through ports leave the leaf; cland seat class',
           'MACRO': 'NO: same; SRAM read bank not written', 'LOOP': 'NO: same; SRAM storage loops have no knob',
           'RESET': 'NO: local reset relay not written', 'RESEAT': 'NO: refused (leaf_resite.py rows are REDESIGN-LEAF)'}
    return {'type': a.type, 'representatives': list(REPS), 'support': sup if rep else {k: no for k in sup},
            'classes': list(CLASSES)}


def apply(a, req):
    typ = req['type']
    if not TYPE_RE.match(typ):
        return C.finish('s81_leaf', a, req, [C.refused(q['id'], 'NOT-MY-FAMILY', 'not an S81 leaf type') for q in req['requests']])
    results, take, add = [], [], {}
    for q in req['requests']:
        why = refusal(typ, q)
        if why:
            results.append(C.refused(q['id'], 'NO-GENERATOR-KNOB', why))
            continue
        c = class_of(q)
        if c not in OBSERVED:
            r = C.refused(q['id'], 'NO-CONSUMER', 'link class %s: its lag consumer is UNOBSERVED (no bench has failed on a '
                          'station skew of this class); not applied' % c)
            r['x_candidate'] = {'tool': TOOL, 'args': ['--type', typ, '--add', '%s:%d' % (c, C.asked(q, 'stages'))],
                                'class': c}
            results.append(r)
            continue
        add[c] = max(add.get(c, 0), C.asked(q, 'stages'))
        take.append((q, c))
    plan_path = a.plan or default_plan()
    plan = None
    if take:
        try:
            plan = json.load(open(plan_path))
        except (OSError, ValueError):
            results += [C.refused(q['id'], 'NO-GENERATOR-KNOB', 'no readable plan (--plan): %r' % plan_path) for q, _ in take]
            take = []
    if plan is not None:
        for c in sorted(add):
            try:
                ROW.ops_for(plan, typ, {c: add[c]})
            except ROW.RowError as e:
                results += [C.refused(q['id'], 'NO-GENERATOR-KNOB', str(e)) for q, k in take if k == c]
                take = [(q, k) for q, k in take if k != c]
                del add[c]
    if not take:
        return C.finish('s81_leaf', a, req, results)
    os.makedirs(a.out, exist_ok=True)
    out_plan, rep = os.path.join(a.out, 'plan.json'), os.path.join(a.out, 'rows_report.json')
    spec = ['--type', typ]
    for c in sorted(add):
        spec += ['--add', '%s:%d' % (c, add[c])]
    if ROW.main([plan_path, out_plan, rep] + spec):
        raise SystemExit('s81_leaf: generator failed')
    base = bound_depths(req, a.bound)
    for q, c in take:
        n = add[c]
        results.append(C.applied(q['id'], 'WIDENED', 'whole link class %s: every signal and all lanes, CS_%s_D + %d' % (c, c.upper(), n),
                                 TOOL, spec, [C.bundle_ref(q)], 'every instance of ' + typ,
                                 [C.lag('leaf:%s:CS_%s_D' % (typ, c.upper()), n, kind='type')], -0.35, 'MODEL'))
    outputs = [{'path': plan_path, 'sha_before': C.sha12(plan_path), 'sha_after': C.sha12(out_plan)}]
    rebuild = {'types': [typ], 'spec': 'row_gate row "script:%s::{in} {out} {report} %s", then stage_lfcs_netlist.py on the '
               'die netlist and the type kit' % (TOOL, ' '.join(spec))}
    ex = exact_block(base, add)
    ex['x_bound_depths_read'] = bool(base)
    return C.finish('s81_leaf', a, req, results, outputs, out_plan, ex, rebuild)


def extra(p):
    p.add_argument('--plan', default=os.environ.get('OT_AUTOLOOP_PLAN', ''))
    p.add_argument('--bound', default='')


def main(argv=None):
    return C.cli('s81_leaf', __doc__, probe, apply, argv, extra)


if __name__ == '__main__':
    sys.exit(main())
