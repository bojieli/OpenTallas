"""WIN_LOAD -> GO wait from the lanes of the bound plan (svc_window_wait.py)"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_window_wait as W  # noqa: E402
import test_lower_svc_h8 as T  # noqa: E402

PLAN = 'ab' * 32


def doc(**kw):
    return dict(dict(schema=W.SCHEMA, plan_sha256=PLAN, hbm=dict(access=72, reserve=0, basis='assumed 60 ns'),
                     slices={n: dict(round=10 + i, odd=i) for i, n in enumerate(W.SLICES)}), **kw)


def wait(tmp_path, d=None, bound=True, plan=PLAN, **env):
    if d is not None:
        (tmp_path / 'w.json').write_text(json.dumps(d))
        env['OT_S81_SVC_WINDOW_LANES'] = str(tmp_path / 'w.json')
    return W.window_wait(560, plan_sha256=plan, bound=bound, env=env)


def test_slowest_slice_decides(tmp_path):
    n, r = wait(tmp_path, doc())
    assert n == 9 * (25 + 72) + 15 and r['slowest'] == 'u_rsv_15' and r['need']['u_rsv_00'] == 9 * 82
    d = doc()
    d['hbm']['reserve'] = 5
    assert wait(tmp_path, d)[0] == n + 45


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
    (bad(lambda d: d['hbm'].pop('reserve')), 'hbm.reserve'),
    (bad(lambda d: d['hbm'].update(access=0)), 'hbm.access'),
    (bad(lambda d: d['hbm'].update(basis=' ')), 'hbm.basis'),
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
