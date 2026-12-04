#!/usr/bin/env python3
"""Must-fail mutations of tools/diecomp/head_regen.py: constant x mutation x check.  Each row states the verdict it must
get.  FAIL = the constant's check reports a finding.  UNOBSERVED = it does not: that copy / source is NOT covered by any
check (stated, never counted as a pass).  Nothing is written to the tree (in-memory overrides)."""
import json
import re

import head_regen as R

F, U = 'FAIL', 'UNOBSERVED'
H = R.RTL
SP = 'physical/die_plan/s81_head/lat/s81_head_authority.json'


def sub(rel, pattern, repl):
    """text substitution; a pattern that does not apply is an error, never a silent skip"""
    def m(view):
        new, n = re.subn(pattern, repl, view.text(rel), count=1, flags=re.M)
        if not n or new == view.text(rel):
            raise LookupError('mutation does not apply: %s %r' % (rel, pattern))
        return {rel: new}
    return m


def edit(rel, fn):
    def m(view):
        d = view.json(rel)
        before = json.dumps(d, sort_keys=True)
        fn(d)
        if json.dumps(d, sort_keys=True) == before:
            raise LookupError('mutation does not apply: %s' % rel)
        return {rel: json.dumps(d)}
    return m


def param(typ, inst, key, value):
    return edit(R.AUTH, lambda d: d['live_contents'][typ][inst]['params'].__setitem__(key, value))


def row(key, delta):
    return edit(R.DIE_JSON, lambda d: d['latency']['rows'].__setitem__(key, d['latency']['rows'][key] + delta))


def lane(lid, delta, summary=True):
    """a lane moved in the authority (a re-bound die) while the die-model record stays"""
    def fn(d):
        d['lanes'][lid] += delta
        if summary:
            import head_sched_authority as A
            d['spine_lane_cycles_worst'] = max(A.spine_paths(d['lanes']).values())
    return edit(R.AUTH, fn)


def add_level(d):
    d['lanes']['sp_x6'] = 2


def window_everywhere(view, value=10000):
    out = sub(R.MODEL, r'head_window=10_357', 'head_window=%d' % value)(view)
    for rel, _ in R.WINDOW_COPIES:
        out.update(sub(rel, r'issue_period=10357', 'issue_period=%d' % value)(view))
    out.update(edit(R.DIE_JSON, lambda d: d['latency'].__setitem__('calendar_head_window', value))(view))
    return out


def window_low(view):
    return window_everywhere(view, 9000)


def big_lag(view):
    """a re-bound die with 1100 more spine cycles, authority and die-model record both regenerated: only the slack is left"""
    out = edit(R.AUTH, lambda d: d.__setitem__('spine_lane_cycles_worst', d['spine_lane_cycles_worst'] + 1100))(view)
    v = R.View(view.root, view.out, out)
    out[R.DIE_JSON] = json.dumps(v.die_model().model())
    return out


def table():
    t = [
        ('calendar_window', 'model window stale', sub(R.MODEL, r'head_window=10_357', 'head_window=10_000'), F),
        ('calendar_window', 'issue_period copy stale (entry gate)', sub(R.WINDOW_COPIES[0][0], r'issue_period=10357', 'issue_period=10000'), F),
        ('calendar_window', 'issue_period copy stale (schedule test)', sub(R.WINDOW_COPIES[1][0], r'issue_period=10357', 'issue_period=10000'), F),
        ('calendar_window', 'head latency above the window', edit(R.DIE_JSON, lambda d: d['latency'].__setitem__('total', 10358)), F),
        ('calendar_window', 'system calendar moved, every copy equally stale', window_everywhere, U),
        ('calendar_window', 'head latency above the merge deadline copy', sub(R.DEADLINE_COPIES[0][0], r'merge_deadline=10000', 'merge_deadline=9000'), F),
        ('calendar_window', 'window lowered below the composed latency, every copy', window_low, F),
        ('calendar_window', 'spine lag +1100 (> slack), die record regenerated', big_lag, F),
        ('lep_stage_tuple', 'LEP record stale after a loop lane +1', lane('L2', 1, False), F),
        ('lep_stage_tuple', 'authority tuple PIN stale', edit(R.AUTH, lambda d: d['lep_stage_tuple'].__setitem__('PIN', '5')), F),
        ('lep_stage_tuple', 'io piece POUT stale', param('hd_lep0N', 'u_io', 'POUT', 7), F),
        ('lep_stage_tuple', 'region TXI stale', param('hd_lep0N_w', 'u_rg1', 'TXI', "16'h1111"), F),
        ('lep_stage_tuple', 'calendar drops KTR', sub(R.CAL, r"ktr=v\('KTR'\)", 'ktr=None'), F),
        ('lep_stage_tuple', 'history tuple NF15F edited (not live)', sub(R.CAL, r'^NF15F = Stages\(ktx=0x1111', 'NF15F = Stages(ktx=0x2222'), U),
    ]
    t += [('adder_skew_sk', 'stale copy %s' % rel.rsplit('/', 1)[-1], sub(rel, pat, _bump(pat, 8)), F) for rel, pat in R.SK_COPIES]
    t += [
        ('adder_skew_sk', 'adder depth changes (tile SPLIT9 1 -> 0), copies stale',
         sub(H + 'ot_s81hd_tile_native.sv', r'(parameter integer SPLIT9\s*=\s*)1', r'\g<1>0'), F),
        ('adder_skew_sk', 'testbench literal SK stale', sub(H + 'test/tb_s81hd_ctl_static.sv', r'SK=11', 'SK=8'), U),
        ('kcred', 'live KCRED back to the RTL default 12', param('hd_lep0N', 'u_core', 'KCRED', 12), F),
        ('kcred', 'one end stale (region 1)', param('hd_lep0N_w', 'u_rg1', 'KCRED', 24), F),
        ('kcred', 'K stages grow past the depth (KTR lane 3 +15)',
         edit(R.AUTH, lambda d: [x.__setitem__('KTR', "16'hf112") for x in
                                 (d['lep_stage_tuple'], d['live_contents']['hd_lep0N']['u_core']['params'])]), F),
        ('kcred', 'RTL default KCRED=12 edited (every live piece overrides)',
         sub(H + 'ot_s81hd_lep0N_core.sv', r'parameter integer KCRED=12', 'parameter integer KCRED=2'), U),
        ('kcred', 'measured RTT base stale (TX 15 -> 9)', sub(R.CAL, r'TX_RTT0, RX_RTT0 = 15', 'TX_RTT0, RX_RTT0 = 9'), U),
        ('kcred', 'seam lane L2 +1, loop record not regenerated', lane('L2', 1, False), F),
        ('kcred', 'seam lane L5 +1, loop record not regenerated', lane('L5', 1, False), F),
        ('bq', 'ep_core default 6', sub(*(R.BQ_COPIES[0][0], r'(parameter integer BQ\s*=\s*)7', r'\g<1>6')), F),
        ('bq', 'split default 6', sub(*(R.BQ_COPIES[1][0], r'(parameter integer BQ\s*=\s*)7', r'\g<1>6')), F),
        ('bq', 'live mesh BQ 6', param('hd_mesh', 'u_core', 'BQ', 6), F),
        ('bq', 'worse replay stall than the bench point (input stale)', _stall, U),
        ('hold_edges', 'RTL default 63', sub(R.HOLD_COPIES[0][0], r'(HOLD_EDGES = )64', r'\g<1>63'), F),
        ('hold_edges', 'event tool default 32', sub(R.HOLD_COPIES[1][0], r'(hold_edges\s*=\s*)64', r'\g<1>32'), F),
        ('hold_edges', 'release check literal 32', sub(R.HOLD_COPIES[2][0], r"(get\('HOLD_EDGES'\) != )64", r'\g<1>32'), F),
        ('hold_edges', 'live serdes param 32', param('hd_serdes', 'u_phy', 'HOLD_EDGES', 32), F),
        ('die_model', 'x_fill_and_return stale after a spine lane +1', lane('chW5_o0', 1), F),
        ('die_model', 'rank_merge stale after a mesh lane +10',
         edit(R.AUTH, lambda d: d.__setitem__('mesh_worst_on_die_cycles', d['mesh_worst_on_die_cycles'] + 10)), F),
    ]
    t += [('die_model', 'record row %s stale' % k, row(k, 1), F)
          for k in ('xb_ingress', 'x_fill_and_return', 'bundle', 'tile_merge_pipe', 'spine_merge_fire', 'rank_merge',
                    'mtp_seq_token_former', 'out_hop_issue')]
    t += [
        ('die_model', 'plan tile CMP_STAGES 4, model literal stale', param('hd_tile', 'u_core', 'CMP_STAGES', 4), F),
        ('die_model', 'a seventh spine level, model stale', edit(R.AUTH, add_level), F),
        ('die_model', 'xb_ingress source changes (lane into hd_ctl lw_i +5)', lane('head_lep_landing', 5, False), U),
        ('die_model', 'bundle RTL latency changes, literal stale',
         sub(H + 'ot_s81hd_tile_native.sv', r'(parameter integer XO_HOP\s*=\s*)(\d+)', r'\g<1>9'), U),
        ('die_model', 'mtp_seq_token_former RTL changes, literal stale',
         sub(H + 'ot_s81hd_ctl_core.sv', r'ING_STAGE=1', 'ING_STAGE=3'), U),
        ('die_model', 'out_hop_issue: ctl->hop die lane +5', lane('kd', 5, False), U),
    ]
    return t


def _bump(pattern, value):
    def repl(m):
        s, b = m.group(0), m.start(0)
        return s[:m.start(1) - b] + str(value) + s[m.end(1) - b:]
    return repl


def _stall(view):
    return sub(R.BQ_TOOL, r'^def occ\(N, T, phase, H=400\):', 'def occ(N, T, phase, H=401):')(view)


def run(root=R.ROOT, outdir=None, plan=None, sidecar=None):
    """-> [(constant, mutation, expected, got, first finding)]"""
    base = R.View(root, outdir)
    clean = {k: v for k, v in R.run_checks(base).items() if v}
    if clean:
        raise R.Refused('the unmutated tree does not pass, a mutation table would mean nothing: %s' % clean)
    rows = []
    for const, name, mut, want in table():
        found = R.run_checks(R.View(root, outdir, mut(base)), only=const)[const]
        rows.append((const, name, want, F if found else U, found[0] if found else ''))
    if plan:
        for name, mut in (('authority lanes stale vs the re-bound plan', lane('sp_x0', -1)),
                          ('authority LEP tuple stale vs the plan', edit(R.AUTH, lambda d: d['lep_stage_tuple'].__setitem__('PIN', '5')))):
            v = R.View(root, outdir, mut(base))
            found = R.plan_check(v, plan, sidecar)
            rows.append(('plan_vs_authority', name, F, F if found else U, found[0] if found else ''))
    return rows


def report(root, outdir, plan, sidecar):
    rows = run(root, outdir, plan, sidecar)
    print('constant\tmutation\texpected\tgot')
    for c, n, want, got, _ in rows:
        print('%s\t%s\t%s\t%s' % (c, n, want, got))
    wrong = [r for r in rows if r[2] != r[3]]
    print('HEAD_REGEN_MUTATIONS rows %d FAIL %d UNOBSERVED %d off-expectation %d'
          % (len(rows), sum(r[3] == F for r in rows), sum(r[3] == U for r in rows), len(wrong)))
    return 1 if wrong else 0
