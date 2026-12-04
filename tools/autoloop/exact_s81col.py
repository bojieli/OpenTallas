#!/usr/bin/env python3
"""exact_s81col.py -- AUTOLOOP/EXACT: the check blocks of the S81 column family (frame_band_plan.py --station-stage),
derived from the adapter's cut_response.json and the generator's own map.json; nothing is per type.  exact_check applies
complete() when a response of this generator carries no x_structural block; only x_ keys are added.

Family facts (stated once, every one checked by the netlist): the frame's hard blocks are the ROM elements, the
sequencer ROMs and the column FIFO dsfd_cfifo_crs4; the FIFO forwards the column word (its own time) and also takes the
return side (ri / st in, rd out = frame port ret), which moves with the elements; ret[69] ORs the FIFO's own lane fault
with the station status and is not on one time; the FIFO's rs output is the partition reset; ROMs behind a delayed
sequencer follow it (their lag is derived, all their pins equal)."""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

GEN = 'tools/s81_dv/frame_band_plan.py'
RECORD = 'results/arch/s81_station_stage_1203/%s_t0/bench_premerge.json'
PLAN = 'rtl/dsrom_sys/s81_dv/frame_lp/plan/%s_l4_lp_plan%s.sv'
LAND = ['rtl/common/landed_parent/ot_pl_land.sv', 'rtl/common/landed_parent/ot_pl_land_field_copies.sv',
        'rtl/common/landed_parent/ot_pl_land_reset_forest.sv', 'rtl/lib/ot_reset_sync.sv',
        'rtl/common/landed_parent/ot_pl_seam.sv', 'rtl/dsrom_sys/s81_dv/frame/dsfd_rly_frame_exact.sv',
        'rtl/hdc/ot_hdc_delay.sv', 'rtl/proto/ot_fp32_add_rne_pipe.sv', 'rtl/common/ot_prefix.sv']
SRC_RE = r's81_glue|s81_static_net|s81_fill2|cfg7|ot_rst_relay|ot_s81_bf_prog_seq'
LIB = ['rtl/v41rom/ot_v41_rom_elem_q_qxpq_w10.sv', 'rtl/v41rom/ot_v41_rom_elem_q_qxpq_w10_gb_split.sv',
       'rtl/dsrom_sys/s81_die_bind/dsfd_bf_front_roots.sv', 'rtl/dsrom_sys/s81_die_bind/dsfd_bf_col.sv',
       'rtl/dsrom_sys/s81_dv/land/dsfd_cfifo_crs4.sv',
       'physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8_bb.v']
PASS_RE = r'^(SEAM_BENCH \S+ \S+: .*pass=1 fail=0 seam_mismatch_lines=0\s*$|STAGE_LOCKSTEP PASS)'
FAIL_RE = r'^(SEAM_BENCH \S+ \S+: .*pass=0 fail=1|STAGE_LOCKSTEP FAIL)'


def applies(resp):
    return any((r.get('generator') or {}).get('tool') == GEN and '--station-stage' in (r['generator'].get('args') or [])
               for r in resp.get('results', []))


def arg(args, name):
    return args[args.index(name) + 1]


def complete(ctx):
    """-> the response's exact block with the family's x_ keys filled in (existing keys win)"""
    resp = ctx.resp
    gen = next(r['generator'] for r in resp['results'] if r.get('status') in ('APPLIED', 'WIDENED'))
    a = gen['args']
    master, src, out, mp, twin = (arg(a, f) for f in ('--master', '--from', '--out', '--map', '--twin-dir'))
    m = json.loads(ctx.path(mp).read_text())
    em = m['emission_delta'][master]
    el = {k: v for k, v in em['elements'].items() if v}
    deltas = set(el.values())
    scopes = sorted({e['scope'] for r in resp['results'] for e in r.get('lag', [])})
    ex = copy.deepcopy(ctx.exact)
    inc, files = [], []
    for line in ctx.path('tools/s81_dv/frame_bench.f').read_text().split():
        if line.startswith('+incdir+'):
            inc.append(line[len('+incdir+'):])
        elif re.search(SRC_RE, line):
            files.append(line)
    btop = PLAN % (master, '_btop')
    net = lambda top: dict(yosys=dict(files=files + LAND + [top, btop], lib=LIB, incdirs=inc, top=master + '_l4_lp',
                                      defines=['DSFD_PQ_STATIC_X2', 'DSFD_PQ_HAS_BF_X2', 'LK=2'],
                                      sed=[['parameter string ', 'parameter ']]))
    nums = '|'.join(sorted((k[1:] for k in el), key=int))
    rule = r'\.u_e(%s)[ew]?$' % nums
    if len(deltas) == 1 and len(el) == len(em['elements']):          # every element moves: so does the return side
        rule += r'|\.u_cf\.(ri|rd|st)$|^ret\[([0-9]|[1-5][0-9]|6[0-8])\]$'
    nodes = [dict(scope=scopes[0], match=rule)] if len(scopes) == 1 else []
    ex.setdefault('x_structural', dict(
        netlist_off=net(src), netlist_on=net(out), static=r'^lk$', reset_sources=r'\.u_cf\.rs$', follow=[r'^type:ot_rom_'],
        nodes=nodes, independent=[dict(pin=r'^(output )?ret\[69\]', reason='column FIFO lane fault is made in front of the stage')]))
    pairs = '|'.join(sorted((k for k, v in em['pair_off'].items() if v), key=int))
    pd = {v for v in em['pair_off'].values() if v}
    ex.setdefault('x_consumers', [dict(
        scope='.*', type='json_delta', off='%s/%s_base_schedule.json' % (twin, master), on='%s/%s_schedule.json' % (twin, master),
        keys=r'station_inputs/e(%s)/(control/\w+/path_edges|inputs/\w+/paths/\d+/flat_link_edges)' % pairs,
        ignore=r'^source_sha256|^spec', **({'delta': pd.pop()} if len(pd) == 1 else {}))])
    die = ex.get('x_die_consumer')
    if die:                                    # opt-in (s81_col --die-consumer): the die-level consumer of the lag
        tool = ['{python}', die['tool']]
        check = tool + ['check', '--record', '{out}/die/frame_lag.json']      # regenerated by x_prepare
        ex['x_consumers'] = list(ex['x_consumers']) + [
            dict(scope='.*', type='argv', argv=check, mutation=check + ['--mutate', mu])
            for mu in ['stale'] + ['drop:' + m for m in die['members']]]
    plan = PLAN % (master, '')
    first = dict(regen=['{python}', GEN, '--master', master, '--out', '{out}/off_plan.sv', '--map', '{out}/off_map.json',
                        '--bench-top', '{out}/off_btop.sv'], out='{out}/off_plan.sv')
    rec = ctx.path(RECORD % master)
    if rec.exists():
        # the committed sim twin also carries a hand-carried die edit (51ef5a95597) the generator default never emitted,
        # so the golden of "option absent" is the default output committed in the option's own record (pre-option tool)
        first.update(ref_sha=json.loads(rec.read_text())['sources'][plan], ref_from=RECORD % master)
    else:
        first['ref'] = plan
    ex.setdefault('x_identity', [first, dict(out='{out}/off_btop.sv', ref=btop)])
    ex.setdefault('x_verdict', dict(pass_re=PASS_RE, fail_re=FAIL_RE))
    if ex.get('x_bench_on_framed') and ex.get('bench_on') and not isinstance(ex['bench_on'][0], list):
        ex['bench_on'] = [ex['bench_on'], ex['x_bench_on_framed']]  # lock-step (mandatory) and the framed compiler calendar
    ex.setdefault('x_run', dict(mem=14, threads=12, disk=15))
    # what each declared bench mutant is able to show (the logs must say so, else the cell stays with the other layers)
    cov = {'payload-omitted': [dict(member=r'__payload\.o$', consumer=r'bf_(front_roots|col)$',
                                    log_re=r'^STAGE_MISMATCH \S*u_e(4|8|13)[ew]?_xb_(data|meta)')],
           'one-port-only': [dict(member=r'\.(xb|cc)$|__payload\.o$', consumer=r'elem_q', joint=True,
                                  log_re=r'^STAGE_MISMATCH \S*u_e\d+_(xs_|go|cfg)')],
           'stale-calendar': [dict(member='.', consumer=r'^calendar:', joint=True, log_re=r'PLAN_MISMATCH')]}
    ex['mutations'] = [dict(m, x_covers=m.get('x_covers') or cov.get(m['name'], [])) for m in ex.get('mutations', [])]
    return ex


def evidence(response, their_root, their_out, their_twin, their_logs, bench_out, twin, out, source):
    """the evidence file that adopts finished frame_station_stage_bench runs (a run tree <their_out>, job logs
    <their_logs>/s3m_*.log) for `response`: every generated input they read must equal the one x_prep made here, and
    every RTL / bench source of this checkout must equal theirs"""
    resp = json.loads(Path(response).read_text())
    master = re.match(r'col_h\d+', resp['type']).group(0)
    gen = ['base.sv', 'stg.sv', 'xaonly.sv', 'nopay.sv', 'base_renamed.sv', 'tb_stg.sv', 'tb_xaonly.sv', 'tb_nopay.sv', 'vec']
    inputs = [dict(theirs='%s/%s' % (their_out, f), mine='%s/%s' % (bench_out, f)) for f in gen]
    for f in ('%s_base_schedule.json' % master, '%s_schedule.json' % master):
        inputs.append(dict(theirs='%s/twin/%s' % (their_twin, f), mine='%s/twin/%s' % (twin, f),
                           json_ignore=r'^spec$|^source_sha256/results/'))
    here = Path(__file__).resolve().parents[2]
    lst = [w for w in (here / 'tools/s81_dv/frame_bench.f').read_text().split() if not w.startswith('+')]
    lst += LAND + ['rtl/dsrom_sys/s81_dv/land/dsfd_cfifo_crs4.sv', 'rtl/dsrom_sys/s81_dv/land/ot_s81_land.sv',
                   'tools/s81_dv/frame_bench.f', 'tools/s81_dv/frame_seam_bench.sh', 'tools/s81_dv/frame_station_stage_bench.sh',
                   'tools/s81_dv/frame_station_stage.py', 'tools/s81_dv/frame_seam_ref.py', 'tools/s81_dv/frame_bench.py']
    why = ('cc823754554 parameterised the script (MASTER / STATIONS / mutant ports); this response passes the former '
           'constants, and every generated input of the runs is compared above')
    inputs += [dict(theirs='%s/%s' % (their_root, f), mine=f,
                    **({'accept_diff': why} if f.endswith('frame_station_stage_bench.sh') else {})) for f in sorted(set(lst))]
    lock = lambda n: dict(log='%s/s3m_lock_%s.log' % (their_logs, n), done_re=r'^S3JOB lock %s exit 0' % n,
                          detail=['%s/lock_%s/summary.log' % (their_out, n)])
    seam = lambda n: dict(log='%s/seam_%s.log' % (their_out, n), done_re=r'^SEAM_BENCH_EXIT ')
    runs = {'off': seam('base'), 'on0': lock('stg'), 'on1': seam('stg'), 'one-port-only': lock('xaonly'),
            'payload-omitted': lock('nopay'), 'stale-calendar': seam('stale')}
    rel = lambda p: p.split(their_root.rstrip('/') + '/')[-1]
    pm = [['%s/vec' % their_out, str(Path(bench_out).resolve() / 'vec')], [rel(their_twin), twin]]
    Path(out).write_text(json.dumps(dict(**{'from': source}, response_sha=hashlib.sha256(Path(response).read_bytes()).hexdigest(),
                                         path_map=pm, inputs=inputs, runs=runs), indent=1) + '\n')


def main(argv=None):
    ap = argparse.ArgumentParser(description=evidence.__doc__)
    for f in ('response', 'their-root', 'their-out', 'their-twin', 'their-logs', 'bench-out', 'twin', 'out', 'source'):
        ap.add_argument('--' + f, required=True)
    evidence(**vars(ap.parse_args(argv)))


if __name__ == '__main__':
    main()
