"""lower_svc with a per-plan lane cycles table (svc_cycles.py): off = byte-identical, on = every date from the table, and
each wrong date, a swapped half and the four cases the hardware does not report are refused."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_svc as L  # noqa: E402
import svc_cycles as SC  # noqa: E402
import test_lower_svc_h8 as H8  # noqa: E402

AG = H8.AG
# the numbers of plan T12p (12-24), for which the RTL bench SVC-PV ran this very programme: every entry word, stamp and
# done pulse at its compiled cycle; they serve as test numbers here, the compiler reads a plan's own table
ADDS = dict(PV_LAT_W=29, PV_LAT_E=38, PIO=77, P_ARR=64)
_P = """00 11 0 0 0 18 16 | 01 8 8 3 5 8 8 | 02 12 0 0 0 17 11 | 03 3 3 3 20 3 3 | 04 18 0 0 0 11 11 | 05 0 12 3 17 0 0
06 9 0 0 0 20 17 | 07 6 10 3 5 8 7 | 08 23 0 0 0 15 15 | 09 12 3 3 16 7 7 | 10 20 0 0 0 18 10 | 11 0 12 3 26 0 0
12 23 0 0 0 15 13 | 13 5 12 3 16 5 5 | 14 20 0 0 0 18 20 | 15 10 3 3 12 13 13"""
PATHS = {r.split()[0]: dict(zip(SC.PATH, [*map(int, r.split()[1:]), 0])) for r in _P.replace('\n', ' | ').split(' | ')}
SILENT = {'04': -1, '10': -1, '02': +1, '15': +1}          # RTL bench SVC-PV: wrong P.V words, no fault


def files(tmp_path, adds=None, drift=None, path=None, **kw):
    plan = tmp_path / 'plan.json'
    plan.write_text('{"tiles": []}\n')
    adds = dict(ADDS, **(adds or {}))
    d = {f'{i:02d}': ADDS['PV_LAT_W' if i < 8 else 'PV_LAT_E'] for i in range(16)}
    d.update(drift or {})
    t = dict(schema=SC.SCHEMA, plan='test', plan_sha256=SC.plan_sha(plan), e_minus_w=0, adds=adds, pv_drift=d,
             paths={k: dict(v, **(path or {}).get(k, {})) for k, v in PATHS.items()})
    t.update(kw)
    tab = tmp_path / 'cycles.json'
    tab.write_text(json.dumps(t))
    return tab, plan


def dated(job, tab=None, plan=None):
    if tab is not None:
        job.cycles_table, job.cycles = tab, SC.load(tab, plan)
    s = L.dated_schedule(job, 1805, 3001, 3763, AG['j_w'], AG['j_e'])
    s['issue'] = s['s_j'] - 2
    return L.finish(job, s, AG)


@pytest.mark.parametrize('T', [128, 256])
def test_off_is_byte_identical(T):
    exp = json.loads((HERE / 'svc/h8_digest_base.json').read_text())
    j = H8.synth(16, T=T)
    s = dated(j)
    assert H8.digest(j, s) == exp[str(T)]
    assert not [k for k in s if 'half' in k or 'cycles' in k] and L.cycles_record(s) == {}


def test_every_date_comes_from_the_table(tmp_path):
    j0, j = H8.synth(8), H8.synth(8)
    s0, s = dated(j0), dated(j, *files(tmp_path))
    p0, p = s0['passes'], s['passes']
    for k, (a, b) in enumerate(zip(p0, p)):
        name = 'GO' if k == 0 else f'GO.{k}'
        ga, gb = (SC.go_dates(x['frame_words'][name][0][1]) for x in (s0, s))
        assert {f: gb[f] - ga[f] for f in ga} == dict(pio=77, po=141, pvo=141)
        base = a['pv_first'] - a['go'] + 141
        assert b['pv_first_half'] == dict(W=b['go'] + base + 29, E=b['go'] + base + 38)
        assert b['pv_first'] == b['pv_first_half']['W'] and b['pv_last'] == b['pv_last_half']['E']
        for entry, half in (('u_rsv_05', 'W'), ('u_rsv_11', 'E')):
            assert L.pv_words(j, s, entry, pass_k=k)[0][0] == b['pv_first_half'][half] - 1
    # the later half ends the pass: next pass and the SO programme wait for it
    assert s['at']['ATTN_Q1'] >= p[0]['pv_last'] + L.JD_LAT + L.PASS_GAP and p[1]['go'] >= p[0]['pv_last'] + L.PASS_GAP
    assert s['at']['SMJ_SO'] >= p[-1]['pv_last'] + L.SO_GAP
    # SO rows, per slice: written in + out later, at the entry dn + rt after the read, done dn + up after the retire
    tile = {L.tile_of(sid): PATHS[f'{sid:02d}'] for sid in range(16)}
    for t, q in tile.items():
        h0, h = s0['sot']['heads'][t], s['sot']['heads'][t]
        assert (h['first'] - s['at'][f'SMJ_OP{t}']) - (h0['first'] - s0['at'][f'SMJ_OP{t}']) == q['in'] + q['out']
        assert (s['sot']['arrival'][t][0] - h['read']) - (s0['sot']['arrival'][t][0] - h0['read']) == q['dn'] + q['rt']
        assert h['read'] > h['last'] + 1
    depth = {t: (d, half) for t, d, half in L.so_depth().values()}
    for half, done in (('W', s['done_w']), ('E', s['done_e'])):
        assert done == L.JD_SO + max(s['sot']['pw1'] + L.SOT_INST + 2 * L.DN_HOP * depth[t][0] + q['dn'] + q['up']
                                     + s['sot']['heads'][t]['retire'] for t, q in tile.items() if depth[t][1] == half)
    # the words of two heads never meet at an entry
    for half in 'WE':
        a = sorted(x[:2] for x in s['sot']['arrival'].values() if x[3] == half)
        assert all(n[0] > m[1] for m, n in zip(a, a[1:]))


# ---------------------------------------------------------------------------------------------------------- red controls
def test_other_plan_is_refused(tmp_path):
    tab, plan = files(tmp_path)
    plan.write_text('{"tiles": [1]}\n')
    with pytest.raises(ValueError, match='the bound plan'):
        SC.load(tab, plan)


def test_gzipped_plan_has_the_same_identity(tmp_path):
    import gzip
    tab, plan = files(tmp_path)
    gz = tmp_path / 'plan.json.gz'
    gz.write_bytes(gzip.compress(plan.read_bytes()))
    assert SC.load(tab, gz)['plan_sha256'] == SC.plan_sha(plan)


@pytest.mark.parametrize('sid', sorted(SILENT))
def test_the_four_silent_owner_cases_are_refused(tmp_path, sid):
    half = 'W' if int(sid) < 8 else 'E'
    with pytest.raises(ValueError, match=f'slice {sid}:'):
        SC.load(*files(tmp_path, drift={sid: ADDS['PV_LAT_' + half] + SILENT[sid]}))


@pytest.mark.parametrize('sid', range(16))
@pytest.mark.parametrize('d', [-1, 1])
def test_any_owner_one_cycle_off_is_refused(tmp_path, sid, d):
    s = f'{sid:02d}'
    with pytest.raises(ValueError, match=f'slice {s}:'):
        SC.load(*files(tmp_path, drift={s: ADDS['PV_LAT_W' if sid < 8 else 'PV_LAT_E'] + d}))


@pytest.mark.parametrize('adds', [dict(PV_LAT_W=30), dict(PV_LAT_W=28), dict(PV_LAT_E=39), dict(PV_LAT_E=37),
                                  dict(PV_LAT_W=38, PV_LAT_E=29)])
def test_half_latency_off_or_swapped_in_the_table_is_refused(tmp_path, adds):
    with pytest.raises(ValueError, match='differs inside a half'):
        SC.load(*files(tmp_path, adds=adds))


@pytest.mark.parametrize('kw, msg', [(dict(e_minus_w=1), 'after W'), (dict(schema='x'), 'schema'),
                                     (dict(pv_drift={}), 'pv_drift names')])
def test_incomplete_or_unsimulated_table_is_refused(tmp_path, kw, msg):
    with pytest.raises(ValueError, match=msg):
        SC.load(*files(tmp_path, **kw))


def test_missing_date_is_refused(tmp_path):
    tab, plan = files(tmp_path)
    t = json.loads(tab.read_text())
    del t['adds']['P_ARR']
    tab.write_text(json.dumps(t))
    with pytest.raises(ValueError, match='adds'):
        SC.load(tab, plan)


@pytest.mark.parametrize('v', [-1, 1.5, True, '29', None])
def test_a_date_that_is_no_cycle_count_is_refused(tmp_path, v):
    with pytest.raises(ValueError, match='PIO'):
        SC.load(*files(tmp_path, adds=dict(PIO=v)))


@pytest.mark.parametrize('sid', SC.SIDS)
@pytest.mark.parametrize('k', ['dn', 'in', 'pv', 'rt', 'start'])
def test_a_stretch_one_cycle_off_is_refused(tmp_path, sid, k):
    """SO words one cycle early or late raise no fault in hardware (RTL bench: slices 4 and 10)"""
    with pytest.raises(ValueError, match=f'slice {sid} dn'):
        SC.load(*files(tmp_path, path={sid: {k: PATHS[sid][k] + 1}}))


def test_incomplete_paths_are_refused(tmp_path):
    with pytest.raises(ValueError, match='paths names'):
        SC.load(*files(tmp_path, paths={}))
    with pytest.raises(ValueError, match='paths 03 up'):
        SC.load(*files(tmp_path, path={'03': dict(up=None)}))


def test_paths_come_from_the_arrival_check():
    """two slices on one branch, each lane counted once on every way through it"""
    par = {'03': '05', '01': '03', '00': '01', '02': '03', '04': '05', '07': '05', '06': '07', '13': '11', '09': '11',
           '10': '11', '12': '13', '15': '13', '08': '09', '14': '15'}
    lanes = {}
    for i, (c, p) in enumerate(sorted(par.items())):
        lanes.update({f'dn_{p}_{c}': 100 + i, f'pr_{c}_{p}': 200 + i, f'up_{c}_{p}': 300 + i, f'sg_{c}_{p}': 9})
    lanes['pr_09_07'] = 7                                    # P path between the halves: not on any return
    sl = {s: dict(cut_d=1, seam_in=2, seam_out=3, seam_pv=4) for s in SC.SIDS}
    p = SC.paths_of(dict(lanes=lanes, slices=sl))
    assert p['05'] == {'dn': 0, 'in': 3, 'out': 4, 'pv': 5, 'rt': 0, 'up': 0, 'start': 0}
    q = SC.paths_of(dict(lanes=lanes, slices=sl, start_offsets={'05': 83}))['05']
    assert q == dict(p['05'], start=83)                      # never inside in: the operand rows do not wait for GO
    o = sorted(par)
    n = o.index('00') + o.index('01') + o.index('03')
    assert (p['00']['dn'], p['00']['rt'], p['00']['up']) == (300 + n, 600 + n, 900 + n)
    assert (p['09']['dn'], p['09']['rt']) == (100 + o.index('09'), 200 + o.index('09'))
    del lanes['dn_05_03']
    with pytest.raises(ValueError, match='does not reach its entry'):
        SC.paths_of(dict(lanes=lanes, slices=sl))


def test_the_start_offset_moves_no_operand_window(tmp_path):
    """RTL (dsdv_svc_att.sv): gdx is added to the GO delay only.  Booked into the write window it raises the operand-row fault
    in every slice with an offset above SOT_SLACK (16-slice bench 12-25, plans T28 and T29)"""
    old, new = 'in', 'start'
    moved = {s: {old: 0, new: q[old]} for s, q in PATHS.items() if q[old]}        # same P.V return, another reason for it
    assert len(moved) > 5
    j0, j = H8.synth(8), H8.synth(8)
    (tmp_path / 'a').mkdir(), (tmp_path / 'b').mkdir()
    s0, s = dated(j0, *files(tmp_path / 'a')), dated(j, *files(tmp_path / 'b', path=moved))
    for sid in range(16):
        t, q = L.tile_of(sid), PATHS[f'{sid:02d}']
        h0, h = s0['sot']['heads'][t], s['sot']['heads'][t]
        assert (h['first'] - s['at'][f'SMJ_OP{t}']) - (h0['first'] - s0['at'][f'SMJ_OP{t}']) == -q[old]
    a, b = ([p['pv_first_half'] for p in x['passes']] for x in (s0, s))
    assert a == b


def test_a_v2_table_is_refused(tmp_path):
    with pytest.raises(ValueError, match='schema'):
        SC.load(*files(tmp_path, schema='opentallas.s81.svc_cycles.v2'))


def test_only_the_simulated_programme_is_dated(tmp_path, monkeypatch):
    tab, plan = files(tmp_path)
    for job in [H8.synth(16), H8.synth(8, so=False)]:
        monkeypatch.setattr(L, 'Job', lambda fx, job=job, **kw: job)
        with pytest.raises(ValueError, match='only the H8'):
            L.build(None, cycles=dict(table=tab, plan=plan))


@pytest.mark.parametrize('heads', [16, 8])
@pytest.mark.parametrize('name', ['PIO', 'P_ARR', 'PV_LAT_W', 'PV_LAT_E'])
@pytest.mark.parametrize('d', [-1, 1])
def test_a_scheduler_that_is_one_cycle_off_is_caught(tmp_path, heads, name, d):
    """the scheduler works with a wrong number, the table on disk is right: the programme is refused"""
    j = H8.synth(heads)
    tab, plan = files(tmp_path)
    j.cycles_table, j.cycles = tab, SC.load(tab, plan)
    j.cycles['adds'][name] += d
    with pytest.raises(ValueError, match='differ from the table'):
        L.dated_schedule(j, 1805, 3001, 3763, AG['j_w'], AG['j_e'])


def test_a_scheduler_that_swaps_the_halves_is_caught(tmp_path):
    j = H8.synth(8)
    tab, plan = files(tmp_path)
    j.cycles_table, j.cycles = tab, SC.load(tab, plan)
    a = j.cycles['adds']
    a['PV_LAT_W'], a['PV_LAT_E'] = a['PV_LAT_E'], a['PV_LAT_W']
    with pytest.raises(ValueError, match='half W'):
        L.dated_schedule(j, 1805, 3001, 3763, AG['j_w'], AG['j_e'])


def test_command_line_needs_both_files():
    with pytest.raises(SystemExit):
        L.main(['--fixtures', 'x', '--out', 'y', '--svc-cycles', 'z'])


def emitting_job(tmp_path, monkeypatch):
    """a synthetic job complete enough for build / bench_image / lower"""
    import numpy as np
    job = H8.synth(8)
    fx = tmp_path / 'fx'
    (fx / 'ops').mkdir(parents=True)
    (fx / 'ops.json').write_text(json.dumps({'attn.normalize.unrope': dict(dtype='float32', shape=[16, 512])}))
    np.zeros((16, 512), np.float32).tofile(fx / 'ops/attn.normalize.unrope.bin')
    job.fx, job.anchor = fx, {}
    job.hbm_image, job.expected_hex = (lambda: {0: 0}), (lambda: ([0], [0]))
    monkeypatch.setattr(L, 'Job', lambda *a, **kw: job)
    return job, fx


def test_bench_image_and_layer_events_carry_the_half_dates(tmp_path, monkeypatch):
    import svc_core_cycles
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'none')
    monkeypatch.setattr(svc_core_cycles, 'of_plan', lambda plan, defines: dict(sm=0, merge=0, pvq_wr=0))     # the test plan has no cores (test_svc_core_cycles.py)
    job, fx = emitting_job(tmp_path, monkeypatch)
    tab, plan = files(tmp_path)
    cyc = dict(table=str(tab), plan=str(plan))
    job, s = L.build(fx, cycles=cyc)
    rec = L.bench_image(job, s, tmp_path / 'img')
    off = rec['tb_offset']
    assert rec['svc_cycles']['plan_sha256'] == SC.plan_sha(plan)
    for p, q in zip(s['passes'], rec['passes']):
        assert q['pv_first_half'] == {h: c + off for h, c in p['pv_first_half'].items()}
    L._CACHE.clear()
    ctx = dict(fixtures=fx, layer='L0', svc_timing_profile='closing_allq', svc_heads=8, svc_allq=True, svc_cycles=cyc)
    r = L.lower(None, dict(op='attn.own_row_write'), ctx)
    L._CACHE.clear()
    pv = [(e['inst'], e['cycle'], e['words'][0][0]) for e in r['events'] if e['kind'] == 'PV']
    assert pv == [(i, p['pv_first_half'][h], p['pv_first_half'][h] - 1) for i, h in (('u_rsv_11', 'E'), ('u_rsv_05', 'W'))
                  for p in s['passes']]
    assert [e['cycle'] for e in r['events'] if e['kind'] == 'SVCDONE'] == [s['done_w'], s['done_e']]
    assert r['svc_jobs'][0]['svc_cycles']['adds'] == ADDS
    assert r['svc_jobs'][0]['passes'][1]['pv_last_half'] == s['passes'][1]['pv_last_half']


# ------------------------------------------------------------------------------------------------------- layer compiler
def test_layer_compiler_ties_the_table_to_the_bind(tmp_path):
    sys.path.insert(0, str(HERE.parent))
    import dv_layer_compile as DC
    tab, plan = files(tmp_path)
    assert DC.svc_cycles_ctx(tab, plan, SC.plan_sha(plan)) == dict(table=str(tab), plan=str(plan))
    for sha in ('0' * 64, None):
        with pytest.raises(ValueError, match='the bind was made from plan'):
            DC.svc_cycles_ctx(tab, plan, sha)
    with pytest.raises(ValueError, match='needs --bound-data'):
        DC.compile_layer('L00', tmp_path / 'out', tmp_path, svc_cycles=tab)
    assert not (tmp_path / 'out').exists()


def test_a_final_bound_compile_without_the_table_is_refused_and_recorded(tmp_path):
    sys.path.insert(0, str(HERE.parent))
    import dv_layer_compile as DC
    strict = dict(dir=tmp_path / 'bind', manifest='m.json')
    with pytest.raises(ValueError, match='SVC_CYCLES_MISSING'):
        DC.compile_layer('L00', tmp_path / 'out', tmp_path, bound_data=strict, fixtures=tmp_path)
    rec = json.loads((tmp_path / 'out/svc_cycles_refused.json').read_text())
    assert rec['code'] == 'SVC_CYCLES_MISSING' and rec['bind'] == str(tmp_path / 'bind')
    need = lambda *a: DC.svc_cycles_required(*a, tmp_path / 'other')
    assert 'without --svc-cycles' in need(None, dict(strict, diagnostic=True), tmp_path)      # goes on, named in the manifest
    assert need('t.json', strict, tmp_path) is None                                          # a table is there
    assert need(None, None, tmp_path) is None and need(None, strict, None) is None           # nominal die / no svc programme
    assert not (tmp_path / 'other').exists()


def test_the_bind_table_is_complete_only_with_the_measured_numbers(tmp_path):
    tab, plan = files(tmp_path)
    ref = json.loads(Path(tab).read_text())
    res = dict(pv_lat_add=dict(W=ref['adds']['PV_LAT_W'], E=ref['adds']['PV_LAT_E']), pv_drift=ref['pv_drift'],
               so_paths=ref['paths'], e_minus_w=None)
    out = SC.bind_table(res, SC.plan_sha(plan))
    p = tmp_path / 'bind.json'
    p.write_text(json.dumps(out))
    with pytest.raises((ValueError, TypeError)):
        SC.load(p, plan)
    out['adds'].update(PIO=ref['adds']['PIO'], P_ARR=ref['adds']['P_ARR'])
    p.write_text(json.dumps(out))
    with pytest.raises((ValueError, TypeError)):
        SC.load(p, plan)                                   # the E - W GO offset is still open
    out['e_minus_w'] = 0
    p.write_text(json.dumps(out))
    got, want = SC.load(p, plan), SC.load(tab, plan)
    assert {k: v for k, v in got.items() if k not in ('plan', 'table_sha256')} == {
        k: v for k, v in want.items() if k not in ('plan', 'table_sha256')}
    for miss in ('pv_lat_add', 'pv_drift', 'so_paths'):
        assert SC.bind_table(dict(res, **{miss: None}), 'x') is None
