"""WIN_LOAD -> GO wait from the lanes of the bound plan (svc_window_wait.py)"""
import hashlib
import json
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_window_wait as W  # noqa: E402
import test_lower_svc_h8 as T  # noqa: E402

PLAN = 'ab' * 32


def doc(**kw):
    return dict(dict(schema=W.SCHEMA, plan_sha256=PLAN, hbm=dict(access=W.ACCESS, reserve_percent=10, source=dict(W.SOURCE)), stages=dict(OT_SVC_MWX=13, OT_SVC_PCPIPE=0),
                     slices={n: dict(round=17 + i, odd=i) for i, n in enumerate(W.SLICES)}), **kw)


def wait(tmp_path, d=None, bound=True, plan=PLAN, job=None, **env):
    if d is not None:
        (tmp_path / 'w.json').write_text(json.dumps(d))
        env['OT_S81_SVC_WINDOW_LANES'] = str(tmp_path / 'w.json')
    if (job or {}).get('ids'):
        env.setdefault('OT_S81_SVC_SELECTED_ROWS', str(W.selected_rows(job['ids'])))
    return W.window_wait(560, plan_sha256=plan, bound=bound, env=env, **(job or {}))


def test_slowest_slice_decides(tmp_path):
    n, r = wait(tmp_path, doc())
    assert n == math.ceil(1.1 * 9 * (32 + 106)) + 15 + 18 and r['slowest'] == 'u_rsv_15' and r['need']['u_rsv_00'] == math.ceil(1.1 * 9 * 123) + 18
    d = doc()
    d['hbm']['reserve_percent'] = 20
    assert wait(tmp_path, d)[0] == math.ceil(1.2 * 9 * 138) + 33
    d = doc(stages=dict(OT_SVC_MWX=0, OT_SVC_PCPIPE=6))
    assert wait(tmp_path, d)[0] == n - 13 + 6


def test_covers_every_measured_wait(tmp_path):
    assert W.ACCESS == math.ceil(max(w / 9 - r for r, w in W.MEASURED.items()))
    for r, w in W.MEASURED.items():
        d = doc(slices={n: dict(round=r, odd=0) for n in W.SLICES})
        n = wait(tmp_path, d)[0]
        assert 1.1 * w <= n - 18 < 1.2 * w
        assert 9 * (r + 72) < w                       # the assumption this replaces was too short everywhere
    d = doc()
    d['slices']['u_rsv_02'] = dict(round=3, odd=0)    # shorter than measured: the shortest measured one counts
    assert wait(tmp_path, d)[1]['need']['u_rsv_02'] == wait(tmp_path, doc())[1]['need']['u_rsv_00']


def test_only_what_was_measured(tmp_path):
    d = doc()
    d['slices']['u_rsv_14']['round'] = 152
    with pytest.raises(W.WindowWaitError, match='u_rsv_14 round: 152 .* measured only up to 151'):
        wait(tmp_path, d)
    for job, text in ((dict(T=136), 'T = 136: 128 window rows and 0 selected'), (dict(T=64), 'T = 64'), (dict(T=128, ids=[5]), '1 selected ids'), (dict(wb=0x110), '0x110'), (dict(stages=W.stages_of(())), 'the define list has')):
        with pytest.raises(W.WindowWaitError, match=text):
            wait(tmp_path, doc(), job=job)
    assert wait(tmp_path, doc(), job=dict(T=128, wb=0x100, stages=W.stages_of(['OT_SVC_MWX=13']))) == wait(tmp_path, doc())


def test_stages_come_from_the_define_list():
    assert W.stages_of(('A', '-DOT_SVC_MWX=13', '+define+OT_SVC_PCPIPE=6', 'OT_SVC_LANDX=3')) == dict(OT_SVC_MWX=13, OT_SVC_PCPIPE=6)
    assert W.stages_of(('OT_SVC_LANDX=3',)) == dict(OT_SVC_MWX=0, OT_SVC_PCPIPE=0)
    for d in (('OT_SVC_MWX',), ('OT_SVC_MWX=x',), ('OT_SVC_MWX=3', 'OT_SVC_MWX=4')):
        with pytest.raises(W.WindowWaitError, match='OT_SVC_MWX'):
            W.stages_of(d)


def group(n, die=0, stack=0, pc=0):
    """n ids on one channel"""
    return [k << 9 | pc << 8 | stack << 6 | die << 4 for k in range(n)]


def test_rows_are_counted_on_the_fullest_channel():
    assert W.selected_rows([]) == 0 and W.selected_rows(range(16)) == 16 and W.selected_rows(range(512)) == 16
    assert W.selected_rows(group(5) + group(7, pc=1)) == 7 and W.selected_rows(group(5, die=3) + group(4, stack=3)) == 5
    import lower_svc as L                                                                     # the same channel as in the HBM image of the job
    for g in group(1, 2, 1, 1) + group(1, 1, 3, 0):
        assert ((g >> 4) & 3, (g >> 6) & 3, (g >> 8) & 1) in ((2, 1, 1), (1, 3, 0))


def test_selected_rows_take_the_measured_time(tmp_path):
    lanes = max(W.SELECTED)
    d = doc(slices={n: dict(round=lanes, odd=3) for n in W.SLICES})
    window = wait(tmp_path, d)[0]
    for n, longest in W.SELECTED[lanes].items():
        if not n:
            continue
        w, r = wait(tmp_path, d, job=dict(T=128 + n + 1, ids=group(n) + group(1, die=2)))
        assert w == max(window, math.ceil(longest * 110 / 100 + 21 - 1e-9)) and (r['selected'], r['selected_on_one_channel']) == (n + 1, n)
    rows = sorted(W.SELECTED[lanes])
    a, b = (wait(tmp_path, d, job=dict(T=128 + n, ids=group(n)))[0] for n in (rows[-2] + 1, rows[-1]))
    assert a == b                                                                             # between two points: the larger one
    d['slices'] = {n: dict(round=min(W.SELECTED) - 9, odd=3) for n in W.SLICES}
    n = rows[-1]                                                                              # shorter lanes than measured: the shortest measured ones
    assert wait(tmp_path, d, job=dict(T=128 + n, ids=group(n)))[0] == math.ceil(W.SELECTED[min(W.SELECTED)][n] * 110 / 100 + 21 - 1e-9)


def test_selected_rows_outside_the_measurement_stop(tmp_path):
    lanes, most = max(W.SELECTED), max(W.SELECTED[max(W.SELECTED)])
    d = doc(slices={n: dict(round=lanes, odd=0) for n in W.SLICES})
    with pytest.raises(W.WindowWaitError, match=f'{most + 1} selected rows on one channel, measured only up to {most}'):
        wait(tmp_path, d, job=dict(T=129 + most, ids=group(most + 1)))
    d['slices']['u_rsv_07']['round'] = lanes + 1
    wait(tmp_path, d)
    with pytest.raises(W.WindowWaitError, match=f'u_rsv_07: {lanes + 1} lane cycles, with selected rows measured only up to {lanes}'):
        wait(tmp_path, d, job=dict(T=129, ids=group(1)))


def test_the_wait_holds_for_the_rows_asked_not_for_one_token(tmp_path):
    lanes = max(W.SELECTED)
    d = doc(slices={n: dict(round=lanes, odd=3) for n in W.SLICES})
    few, many = dict(T=130, ids=group(2)), dict(T=192, ids=group(64))
    w, r = wait(tmp_path, d, job=few, OT_S81_SVC_SELECTED_ROWS='64')
    assert w == wait(tmp_path, d, job=many)[0] == math.ceil(W.SELECTED[lanes][64] * 110 / 100 + 21 - 1e-9)
    assert (r['selected'], r['selected_on_one_channel'], r['dated_for_rows']) == (2, 2, 64)
    assert r['table'] == {n: dict(lanes=lanes, rows=64, cycles=W.SELECTED[lanes][64]) for n in W.SLICES}      # a later table shows in the record
    w48, r48 = wait(tmp_path, d, job=few, OT_S81_SVC_SELECTED_ROWS='48')
    assert w - w48 == 1017 and r48['dated_for_rows'] == 48                                    # 64 against 48 rows at the longest lanes
    assert wait(tmp_path, d, OT_S81_SVC_SELECTED_ROWS='64')[0] == wait(tmp_path, d)[0]        # a job without selected rows


def test_the_rows_must_be_said_and_must_be_enough(tmp_path):
    d, job = doc(slices={n: dict(round=max(W.SELECTED), odd=3) for n in W.SLICES}), dict(T=177, ids=group(49))
    with pytest.raises(W.WindowWaitError, match='49 selected rows on one channel, the programme is to be dated for 48'):
        wait(tmp_path, d, job=job, OT_S81_SVC_SELECTED_ROWS='48')
    assert wait(tmp_path, d, job=job, OT_S81_SVC_SELECTED_ROWS='49')[1]['dated_for_rows'] == 49
    with pytest.raises(W.WindowWaitError, match='for a bound plan needs the rows'):
        wait(tmp_path, d, job=job, OT_S81_SVC_SELECTED_ROWS='')
    assert wait(tmp_path, d, bound=False, job=job, OT_S81_SVC_SELECTED_ROWS='')[1]['dated_for_rows'] == 49
    for x in ('0', '-1', '64.0', 'all', '\u0666\u0664'):
        with pytest.raises(W.WindowWaitError, match='not a whole number of rows'):
            wait(tmp_path, d, job=job, OT_S81_SVC_SELECTED_ROWS=x)
    with pytest.raises(W.WindowWaitError, match='measured only up to 64'):
        wait(tmp_path, d, job=job, OT_S81_SVC_SELECTED_ROWS='65')


def test_the_table_grows_with_lanes_and_rows():
    for L, row in W.SELECTED.items():
        assert sorted(row) == list(row) and 0 in row
        for a, b in zip(list(row), list(row)[1:]):
            assert row[a] <= row[b]
    for a, b in zip(sorted(W.SELECTED), sorted(W.SELECTED)[1:]):
        assert all(W.SELECTED[a][n] <= W.SELECTED[b][n] for n in W.SELECTED[a])


def test_a_late_scan_counts_from_its_end():
    d, need = dict(slices=dict(a=dict(round=131), b=dict(round=43))), dict(a=4000, b=3000)
    early, late = 8 * (43 + 30), 8 * (131 + 30)
    assert W.scan_wait(d, need, early) == 4000 and W.scan_wait(d, need, early + 1) == 4000
    assert W.scan_wait(d, need, 1200) == 4200 and W.scan_wait(d, need, late) == 3000 + late and W.scan_wait(d, need, late + 1) == 4001 + late
    s = dict(go=5288, at=dict(WIN_LOAD=0, SEL_IDS=late - 512 - 3), frame_words=dict(SEL_IDS=[0] * 4))
    rec = dict(d, need=need, selected=9)
    assert W.scanned(s['at'], 4) == late + 1
    with pytest.raises(W.WindowWaitError, match='needs 5289'):
        W.check_go(s, 4000, rec)
    assert W.check_go(dict(s, go=5289), 4000, rec) == 5289 and W.check_go(s, 4000) == 5288 and W.check_go(s, 4000, dict(rec, selected=0)) == 5288


@pytest.mark.parametrize('heads', [16, 8])
def test_the_schedule_waits_for_the_scan(heads):
    import lower_svc as L
    def go(rec):
        j = T.synth(heads)
        j.w_slack, j.window_wait = 600, rec
        k = [n for n, _ in j.frames].index('WIN_LOAD') + 1
        j.frames = j.frames[:k] + [('SEL_IDS', [L.hdr(7, 1, j.tag, spec=1 << 10), 5])] + j.frames[k:]
        s = T.run(j)
        return s['go'] - s['at']['WIN_LOAD'], W.scanned(s['at'], 2), s
    rec = dict(selected=1, need=dict(a=3000), slices=dict(a=dict(round=10)))
    have, end, s = go(rec)
    assert have == 3000 + end and W.check_go(s, 600, rec) == have and go(None)[0] < have


@pytest.mark.parametrize('heads', [16, 8])
def test_ids_without_measured_lanes_are_scheduled(heads):
    import lower_svc as L
    rec = W.window_wait(560, bound=False, env={}, T=130, ids=group(2))[1]
    assert rec['selected'] == 2 and 'need' not in rec
    j = T.synth(heads)
    j.w_slack, j.window_wait = 600, rec
    k = [n for n, _ in j.frames].index('WIN_LOAD') + 1
    j.frames = j.frames[:k] + [('SEL_IDS', [L.hdr(7, 1, j.tag, spec=1 << 10), 5])] + j.frames[k:]
    s = T.run(j)
    assert W.check_go(s, 600, rec) == s['go'] - s['at']['WIN_LOAD']


def test_go_of_the_built_schedule():
    s = dict(go=2000, at=dict(WIN_LOAD=500))
    assert W.check_go(s, 1500) == 1500
    with pytest.raises(W.WindowWaitError, match='1500 cycles after WIN_LOAD, the window needs 1501'):
        W.check_go(s, 1501)


def test_no_lanes(tmp_path):
    assert wait(tmp_path, bound=False)[0] == 560
    assert wait(tmp_path, bound=False, OT_S81_SVC_WINDOW_LANES='none')[1]['status'] == 'CONSTANT'
    for env in ({}, dict(OT_S81_SVC_WINDOW_LANES='none'), dict(OT_S81_SVC_WINDOW_WAIT='9999')):
        with pytest.raises(W.WindowWaitError, match='needs the window lanes'):
            wait(tmp_path, **env)
    with pytest.raises(W.WindowWaitError, match='needs the window lanes'):
        W.window_wait(560, env=dict(OT_BOUND_DATA='x'))


def test_short_value_is_refused(tmp_path):
    n = wait(tmp_path, doc())[0]
    with pytest.raises(W.WindowWaitError, match=f'{n - 1} is below the {n} cycles needed .u_rsv_15'):
        wait(tmp_path, doc(), OT_S81_SVC_WINDOW_WAIT=str(n - 1))
    assert wait(tmp_path, doc(), OT_S81_SVC_WINDOW_WAIT=str(n))[0] == n
    assert wait(tmp_path, doc(), OT_S81_SVC_WINDOW_WAIT=str(n + 7))[1]['wait'] == n + 7
    with pytest.raises(W.WindowWaitError, match='whole number'):
        wait(tmp_path, doc(), OT_S81_SVC_WINDOW_WAIT='-1')


def bad(f):
    d = doc()
    f(d)
    return d


@pytest.mark.parametrize('d, text', [
    (bad(lambda d: d['slices'].pop('u_rsv_07')), 'u_rsv_07'),
    (bad(lambda d: d['slices'].update(u_rsv_16=dict(round=1, odd=0))), 'u_rsv_16'),
    (bad(lambda d: d['slices']['u_rsv_03'].pop('odd')), 'u_rsv_03 odd'),
    (bad(lambda d: d['slices']['u_rsv_03'].update(round=0)), 'u_rsv_03 round'),
    (bad(lambda d: d['slices']['u_rsv_03'].update(round=10.5)), 'u_rsv_03 round'),
    (bad(lambda d: d['hbm'].pop('reserve_percent')), 'hbm.reserve_percent'),
    (bad(lambda d: d['hbm'].update(reserve_percent=0)), 'hbm.reserve_percent'),
    (bad(lambda d: d['hbm'].update(reserve_percent=9)), 'hbm.reserve_percent'),
    (bad(lambda d: d['hbm'].update(access=105)), 'hbm.access'),
    (bad(lambda d: d['hbm'].update(access=72)), 'hbm.access'),
    (bad(lambda d: d['hbm'].pop('source')), 'hbm.source'),
    (bad(lambda d: d['hbm']['source'].update(timing=' ')), "hbm.source without ..timing"),
    (bad(lambda d: d.pop('stages')), 'stages.OT_SVC_MWX'),
    (doc(schema='x'), 'schema'),
    (doc(plan_sha256='cd' * 32), 'are for plan cdcdcdcdcdcd'),
])
def test_incomplete_or_foreign_file(tmp_path, d, text):
    with pytest.raises(W.WindowWaitError, match=text):
        wait(tmp_path, d)


def test_bound_without_plan_hash(tmp_path):
    with pytest.raises(W.WindowWaitError, match='no sha256'):
        wait(tmp_path, doc(), plan=None)


@pytest.mark.parametrize('heads', [16, 8])
def test_go_waits(heads):
    def go(w):
        j = T.synth(heads)
        j.w_slack = w
        s = T.run(j)
        return s['go'] - s['at']['WIN_LOAD'], s['ls']
    base, span = go(560)
    assert base > 560 and go(base) == (base, span)
    assert go(base + 300) == (base + 300, span + 300)


@pytest.mark.parametrize('early', [0, 1])
def test_build_hands_over_the_job_and_checks_its_own_go(monkeypatch, early):
    import types
    L, j, seen = T.L, T.synth(8), {}
    monkeypatch.setitem(sys.modules, 'dv_layer_compile', types.SimpleNamespace(SEQ=dict(svc_to_sj=2)))
    monkeypatch.setattr(L, 'Job', lambda *a, **k: j)
    monkeypatch.setattr(L, '_ages', lambda *a: dict(T.AG))
    monkeypatch.setattr(L, '_op_t', lambda *a: None)
    monkeypatch.setattr(W, 'window_wait', lambda default, **k: (seen.update(k), (1700, {}))[1])
    check, records = W.check_go, []
    monkeypatch.setattr(W, 'check_go', lambda s, w, r=None: (records.append(r), check(s, w, r))[1])
    schedule = j.schedule
    monkeypatch.setattr(j, 'schedule', lambda *a: (setattr(j, 'w_slack', 1700 - early), schedule(*a), setattr(j, 'w_slack', 1700))[1], raising=False)
    if early:
        with pytest.raises(W.WindowWaitError, match='GO leaves 1699 cycles after WIN_LOAD, the window needs 1700'):
            L.build(None, None, 0, window=dict(bound=True))
    else:
        s = L.build(None, None, 0, window=dict(bound=True))[1]
        assert s['go'] - s['at']['WIN_LOAD'] == 1700
    assert seen == dict(T=j.T, wb=L.WB, ids=[], bound=True)
    assert len(records) == 1 and records[0] is j.window_wait              # with the record, so the end of the id scan is checked too


def test_limit_stays_without_the_other_readers(tmp_path, capsys):
    m = tmp_path / 'readers.txt'
    m.write_text('measured')
    sha = hashlib.sha256(b'measured').hexdigest()
    (tmp_path / 'empty.txt').write_text('')
    nothing = hashlib.sha256(b'').hexdigest()
    for e in (None, {}, '', 'yes', True, dict(file='readers.txt'), dict(sha256=sha), dict(file=' ', sha256=sha), dict(file='readers.txt', sha256=''),
              dict(file='readers.txt', sha256=sha[:12]), dict(file='readers.txt', sha256='ab' * 32), dict(file='gone.txt', sha256=sha),
              dict(file='empty.txt', sha256=nothing)):
        n, r = wait(tmp_path, doc(**({} if e is None else dict(other_readers=e))), OT_S81_SVC_WINDOW_WAIT='99999')
        assert r['countable'] is False and len(r['limits']) == 1 and r['limits'][0].startswith(W.LIMIT), e
        assert 'NOT COUNTABLE: wait not proven with other readers on the same HBM channels' in capsys.readouterr().err
        assert W.programme_limits([dict(window_wait=r)]) == dict(limits=r['limits'], countable=False)
    r = wait(tmp_path, doc(other_readers=dict(file='readers.txt', sha256=sha)))[1]
    assert r['countable'] is True and r['limits'] == [] and not capsys.readouterr().err
    assert W.programme_limits([dict(window_wait=r)]) == {} == W.programme_limits([])
    assert W.programme_limits([dict(window_wait=r), {}])['countable'] is False
    assert wait(tmp_path, bound=False)[1]['countable'] is False


def test_the_manifest_says_for_how_many_rows(tmp_path):
    d, few = doc(slices={n: dict(round=max(W.SELECTED), odd=3) for n in W.SLICES}), dict(T=130, ids=group(2))
    job = lambda n: dict(window_wait=wait(tmp_path, d, job=few, OT_S81_SVC_SELECTED_ROWS=n)[1])
    none, plain = dict(window_wait=wait(tmp_path, d)[1]), dict(window_wait=W.window_wait(560, bound=False, env={}, T=130, ids=group(2))[1])
    rows = lambda *jobs: W.programme_rows(jobs)['svc_selected_rows']
    assert rows(job('64')) == 64 and rows(job('64'), none) == 64 and rows(job('64'), job('48')) == 48
    assert W.programme_rows([job('64'), plain, job('48'), none, {}])['svc_selected_ids'] == [2] and W.programme_rows([none])['svc_selected_ids'] == []
    many = dict(window_wait=wait(tmp_path, d, job=dict(T=131, ids=group(3)))[1])
    assert W.programme_rows([many, plain])['svc_selected_ids'] == [2, 3]
    assert rows(job('64'), plain) == 0 and rows(none) is None and rows() is None and rows({}) is None
    assert 'man.update(programme_rows(prog.svc))' in (Path(W.__file__).parents[1] / 'dv_layer_compile.py').read_text()


def test_manifest_and_job_carry_the_limit():
    src = Path(__file__).resolve().parents[1]
    assert 'man.update(programme_limits(prog.svc))' in (src / 'dv_layer_compile.py').read_text()
    assert 'window_wait=job.window_wait' in (src / 'layer_prog/lower_svc.py').read_text()


def test_the_stage_set_moves_the_constant_of_a_job_not_made_by_build():
    """w_slack must not keep the value W_SLACK had when the module was read: the stage dates move it later"""
    import lower_svc as L
    import test_lower_svc_h8 as H8
    try:
        L.set_stage_dates(2)
        s = H8.synth(8).schedule(1805, 1805, 3763, H8.AG['j_w'], H8.AG['j_e'])
        assert L.W_SLACK > 560 and s['go'] - s['at']['WIN_LOAD'] == L.W_SLACK
    finally:
        L.set_stage_dates(0)


def test_lower_hands_the_window_on_and_builds_again_for_another_one(monkeypatch):
    """lower() is the only way of a compiled layer to build(): without the window a bound plan would silently get the constant"""
    import lower_svc as L
    seen = []

    def build(fx, *a, **kw):
        seen.append((kw.get('window'), kw.get('cycles')))
        raise AssertionError('recorded')
    monkeypatch.setattr(L, 'build', build)
    monkeypatch.setattr(L, '_CACHE', {})
    ctx = dict(fixtures='/none', layer='L0', svc_timing_profile='closing_allq')
    one, two = (dict(plan_sha256=p * 64, bound=True, stages=dict(OT_SVC_MWX=13, OT_SVC_PCPIPE=0)) for p in 'ab')
    cyc = dict(table='t', plan='p')
    for w, c in ((None, None), (one, None), (two, None), (dict(two, bound=False), None), (two, cyc), (one, None)):
        L.lower(None, dict(op='attn.scores'), dict(ctx, svc_window=w, svc_cycles=c))
    assert seen == [(None, None), (one, None), (two, None), (dict(two, bound=False), None), (two, cyc)]      # the last one comes from the cache


def test_a_bound_job_through_lower_stops_without_lanes(monkeypatch):
    import lower_svc as L
    monkeypatch.delenv('OT_S81_SVC_WINDOW_LANES', raising=False)
    monkeypatch.delenv('OT_S81_SVC_WINDOW_WAIT', raising=False)
    job = T.synth(8)
    monkeypatch.setattr(L, 'Job', lambda *a, **kw: job)
    monkeypatch.setattr(L, '_CACHE', {})
    ctx = dict(fixtures='/none', layer='L0', svc_timing_profile='closing_allq')
    with pytest.raises(W.WindowWaitError, match='needs the window lanes of that plan'):
        L.lower(None, dict(op='attn.scores'), dict(ctx, svc_window=dict(plan_sha256=PLAN, bound=True)))
