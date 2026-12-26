"""dates of the hard service cores' pin registers: from the core list of the bound plan, never a silent 0"""
import copy
import json
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lower_svc as L  # noqa: E402
import svc_core_cycles as C  # noqa: E402
import svc_cycles as SC  # noqa: E402
import test_lower_svc_cycles as TC  # noqa: E402
import test_lower_svc_h8 as H8  # noqa: E402

PR = ('A', 'OT_SVC_MERGE_PR=2')


def plan(split=(1, 3)):
    """16 slices as in the T29 plan: some whole, some with the softmax or the engine part beside them"""
    core = lambda m: dict(module=m, inst='u', lef=f'physical/die_plan/s81/pgviews_1225/{m}_{next(iter(C.VIEWS[m]))}/{m}.lef')
    sm, eng = ([core(m) for m, n in C.PER_SLICE.items() for _ in range(n) if (m == C.MERGE) == e] for e in (False, True))
    d = dict(partition_types={}, partitions=[dict(name='gunit', type='gunit__t1')])
    for s in range(16):
        parts = {f'svc_{s}': eng, f'svc_{s}_rs': sm} if s in split else {f'svc_{s}': sm + eng}
        for n, c in parts.items():
            d['partition_types']['t_' + n] = dict(hard_cores=copy.deepcopy(c) + [dict(module='ot_other', lef='x/y.lef')])
            d['partitions'].append(dict(name=n, type='t_' + n))
    return d


def of(tmp_path, d, defines=PR):
    p = tmp_path / 'p.json'
    p.write_text(json.dumps(d))
    return C.of_plan(p, defines)


def cores(d, s, m):
    return [c for n, t in d['partition_types'].items() if n in (f't_svc_{s}', f't_svc_{s}_rs') for c in t['hard_cores'] if c['module'] == m]


def test_plan_gives_the_cycles(tmp_path):
    r = of(tmp_path, plan())
    assert (r['sm'], r['merge']) == (2, 2) and r['views'][C.MERGE] == ['45369d92']


@pytest.mark.parametrize('mod', list(C.PER_SLICE))
def test_unknown_view_or_missing_core_stops(tmp_path, mod):
    d = plan()
    cores(d, 7, mod)[0]['lef'] = f'a/{mod}_deadbeef/{mod}.lef'
    with pytest.raises(C.CoreCycleError, match=f'slice 07: {mod} view deadbeef is not in'):
        of(tmp_path, d)
    d = plan()
    cores(d, 7, mod)[0]['lef'] = f'a/{mod}.lef'
    with pytest.raises(C.CoreCycleError, match='do not assume 0'):
        of(tmp_path, d)
    d = plan()
    cores(d, 3, mod)[0]['module'] = 'ot_renamed'
    with pytest.raises(C.CoreCycleError, match='slice 03: cores'):
        of(tmp_path, d)


def test_missing_slice_and_mixed_cores_stop(tmp_path, monkeypatch):
    d = plan()
    d['partitions'] = [p for p in d['partitions'] if p['name'] != 'svc_11']
    with pytest.raises(C.CoreCycleError, match='expected 0..15'):
        of(tmp_path, d)
    with pytest.raises(C.CoreCycleError, match='expected 0..15'):
        of(tmp_path, dict(tiles=[]))
    monkeypatch.setitem(C.VIEWS, 'ot_s81_su_smc', {'94856c74': 0})
    with pytest.raises(C.CoreCycleError, match='no common dates'):
        of(tmp_path, plan())


def test_merge_core_needs_its_define(tmp_path):
    assert of(tmp_path, plan(), ['-DOT_SVC_MERGE_PR=2'])['merge'] == 2
    for d in ((), ('OT_SVC_MERGE_PR=0',), ('OT_SVC_MERGE_PR=1',), ('OT_SVC_MERGE_PR',), ('OT_SVC_MERGE_PR=2', 'OT_SVC_MERGE_PR=3')):
        with pytest.raises(C.CoreCycleError, match='OT_SVC_MERGE_PR'):
            of(tmp_path, plan(), d)


NAMES = ('SE_LAT', 'DEN_LAT0', 'SO_LAT', 'SOT_W_LAT', 'PIO_CORE', 'KPV_CORE')


def test_dates_move_once_and_back():
    at = lambda: tuple(getattr(L, n) for n in NAMES)
    base = at()
    try:
        for _ in range(2):
            L.set_core_dates(2, 2)
            assert tuple(b - a for a, b in zip(base, at())) == (6, 5, 2, 2, 6, 2)
        L.set_core_dates(2, 0)
        assert tuple(b - a for a, b in zip(base, at())) == (6, 5, 2, 2, 6, 0)
        for bad in ((1, 0), (0, 1), (4, 2)):
            with pytest.raises(ValueError, match='no measured dates'):
                L.set_core_dates(*bad)
    finally:
        L.set_core_dates(0, 0)
    assert at() == base


@pytest.mark.parametrize('sm, merge', [(2, 2), (2, 0), (0, 2)])
def test_programme_moves(sm, merge):
    a = TC.dated(H8.synth(8))
    try:
        L.set_core_dates(sm, merge)
        b = TC.dated(H8.synth(8))
    finally:
        L.set_core_dates(0, 0)
    for k, (x, y) in enumerate(zip(a['passes'], b['passes'])):
        name = 'GO' if k == 0 else f'GO.{k}'
        ga, gb = (SC.go_dates(s['frame_words'][name][0][1]) for s in (a, b))
        assert {f: gb[f] - ga[f] for f in ga} == dict(pio=3 * sm, po=3 * sm, pvo=3 * sm + merge)
        assert (y['pv_first'] - y['go']) - (x['pv_first'] - x['go']) == 3 * sm + merge
    op = lambda s: s['at']['SMJ_OP0']
    for g in range(16):
        wa, wb = (s['sot']['heads'][g] for s in (a, b))
        assert wb['first'] - wa['first'] == op(b) - op(a) + sm


@pytest.mark.parametrize('n', range(5))
def test_drain_waits_for_the_buffer_stages(tmp_path, n):
    a = TC.dated(H8.synth(8))
    assert of(tmp_path, plan(), PR + (f'OT_SVC_PVQ_WR={n}',))['pvq_wr'] == n
    try:
        L.set_core_dates(2, 2, n)
        b = TC.dated(H8.synth(8))
        assert L.KPV_CORE == 2 + n
    finally:
        L.set_core_dates(0, 0)
    ga, gb = (SC.go_dates(s['frame_words']['GO'][0][1]) for s in (a, b))
    assert {f: gb[f] - ga[f] for f in ga} == dict(pio=6, po=6, pvo=8 + n)


def test_buffer_stages_without_dates_stop(tmp_path):
    for d in ('OT_SVC_PVQ_WR=5', 'OT_SVC_PVQ_WR', 'OT_SVC_PVQ_WR=-1'):
        with pytest.raises(C.CoreCycleError, match='OT_SVC_PVQ_WR'):
            of(tmp_path, plan(), PR + (d,))
    with pytest.raises(C.CoreCycleError, match='no single number'):
        of(tmp_path, plan(), PR + ('OT_SVC_PVQ_WR=4', 'OT_SVC_PVQ_WR=0'))
    with pytest.raises(ValueError, match='has no dates'):
        L.set_core_dates(2, 2, 5)


@pytest.mark.parametrize('T', [128, 256, 640])
@pytest.mark.parametrize('n', [0, 4])
def test_the_later_drain_still_has_its_window(T, n):
    """the P.V buffer holds one pass: its drain must end before the next pass starts, and the SO programme waits for the last one"""
    try:
        L.set_core_dates(2, 2, n)
        s = TC.dated(H8.synth(8, T=T))
    finally:
        L.set_core_dates(0, 0)
    p = s['passes']
    assert len(p) == 2 and p[1]['go'] >= p[0]['pv_last'] + L.PASS_GAP and s['at']['ATTN_Q1'] > p[0]['pv_last']
    assert s['at']['SMJ_SO'] >= p[1]['pv_last'] + L.SO_GAP
    assert all(x['pvo'] + 8 * 40 + 511 < 1 << 16 for x in p)      # field and slice counter: drain slots and P.V pads on top


def test_build_reads_the_plan_of_the_table(tmp_path, monkeypatch):
    tab, p = TC.files(tmp_path)
    p.write_text(json.dumps(plan()))
    t = json.loads(tab.read_text())
    tab.write_text(json.dumps(dict(t, plan_sha256=SC.plan_sha(p))))
    monkeypatch.setitem(sys.modules, 'dv_layer_compile', types.SimpleNamespace(SEQ=dict(svc_to_sj=2)))
    jobs = [H8.synth(8) for _ in range(5)]
    monkeypatch.setattr(L, 'Job', lambda *a, **k: jobs.pop())
    monkeypatch.setattr(L, '_ages', lambda *a: dict(TC.AG))
    monkeypatch.setattr(L, '_op_t', lambda *a: None)
    build = lambda cyc: L.build(None, None, 0, cycles=cyc)[1]
    both = dict(table=tab, plan=p)
    try:
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', ','.join(PR + ('OT_SVC_PVQ_WR=4',)))
        assert build(both)['passes'][0]['pvo'] - build(None)['passes'][0]['pvo'] == TC.ADDS['PIO'] + TC.ADDS['P_ARR'] + 6 + 2 + 4
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', ','.join(PR))
        s = build(both)
        assert s['svc_cycles']['cores']['sm'] == 2 and L.SVC_CORES == (2, 2)
        assert build(None)['passes'][0]['pio'] == s['passes'][0]['pio'] - TC.ADDS['PIO'] - 6 and L.SVC_CORES == (0, 0)
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'none')
        with pytest.raises(C.CoreCycleError, match='OT_SVC_MERGE_PR is 0'):
            build(both)
    finally:
        L.set_core_dates(0, 0)


def test_set_2_counts_the_pv_stages_once(tmp_path, monkeypatch):
    """set 2 (T29.1) has MERGE_PR 2 and PVQ_WR 4 in its KPV: the cores add the softmax cycles only, and other values of the two stop"""
    tab, p = TC.files(tmp_path)
    p.write_text(json.dumps(plan()))
    t = json.loads(tab.read_text())
    tab.write_text(json.dumps(dict(t, plan_sha256=SC.plan_sha(p))))
    monkeypatch.setitem(sys.modules, 'dv_layer_compile', types.SimpleNamespace(SEQ=dict(svc_to_sj=2)))
    L.set_stage_dates(2)
    try:
        jobs = [H8.synth(8) for _ in range(4)]
        for j in jobs:
            j.timing_profile, j.timing = 'closing_allq_stages2', L.SERVICE_TIMING['closing_allq_stages2']
        monkeypatch.setattr(L, 'Job', lambda *a, **k: jobs.pop())
        monkeypatch.setattr(L, '_ages', lambda *a: dict(TC.AG))
        monkeypatch.setattr(L, '_op_t', lambda *a: None)
        build = lambda cyc: L.build(None, None, 0, cycles=cyc)[1]['passes'][0]
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', ','.join(PR + ('OT_SVC_PVQ_WR=4',)))
        a, b = build(None), build(dict(table=tab, plan=p))
        assert b['pio'] - a['pio'] == TC.ADDS['PIO'] + 6
        assert b['pvo'] - a['pvo'] == TC.ADDS['PIO'] + TC.ADDS['P_ARR'] + 6 and L.KPV_CORE == 0
        for d in ((), ('OT_SVC_PVQ_WR=3',)):
            monkeypatch.setenv('OT_S81_SELECTED_DEFINES', ','.join(PR + d))
            with pytest.raises(ValueError, match='set 2 has dates for MERGE_PR / PVQ_WR'):
                build(dict(table=tab, plan=p))
    finally:
        L.set_core_dates(0, 0)
        L.set_stage_dates(0)
