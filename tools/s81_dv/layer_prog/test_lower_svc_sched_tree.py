"""SVC-SCHED: bound-lane compiler dates are opt-in; a uniform table is the identity."""
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_svc as L


def source():
    at = {'SOT': 100, 'SMJ_SO': 1000}
    at.update({'SMJ_OP' + str(g): 1045 + 33 * g for g in range(16)})
    return SimpleNamespace(owner=0, tag=0, mutant=None, hs=16), dict(at=at, words=[(at['SMJ_OP15'] + 32, 0)])


def table(tmp_path, excess=(0, 0, 0, 0), lane=0, extra=0, hypothetical=False):
    depth = L.so_depth()
    slices = {str(s): dict(tile=t, t_dn=(5 + lane) * d, t_up=(5 + lane) * d, t_status=(5 + lane) * d) for s, (t, d, _) in depth.items()}
    c = dict(excess=dict(zip(('pv_pin', 'p_frame', 'score_tap', 'status_after_pv'), excess)),
             sot_w_lat_extra_by_head={str(t): extra for t, _, _ in depth.values()})
    p = tmp_path / ('tree%d%d%d.json' % (lane, extra, excess[0]))
    p.write_text(json.dumps(dict(bound=dict(hypothetical=hypothetical, plan_sha256='x', bus_groups_sha256='y'),
                                 compiler=c, slices=slices)))
    return str(p)


@pytest.fixture(autouse=True)
def clean():
    L.set_sched_tree(None)
    yield
    L.set_sched_tree(None)


def book():
    job, s = source()
    return L.sot_booking_for(job, s)


def test_uniform_table_is_identity(tmp_path):
    base, dates = book(), (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE)
    L.set_sched_tree(table(tmp_path))
    new = book()
    assert new['words'] == base['words'] and new['done'] == base['done']
    assert (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE) == dates


def test_terms_move_dates_and_removal_restores(tmp_path):
    base, dates = book(), (L.P_ARR, L.PV_LAT, L.JD_LAT)
    L.set_sched_tree(table(tmp_path, excess=(56, 63, 77, 1)))
    assert (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE) == (dates[0] + 63, dates[1] + 56, dates[2] + 1, 77)
    L.set_sched_tree(table(tmp_path, lane=3, extra=6))
    assert (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE) == dates + (0,)
    assert book()['words'] != base['words']
    L.set_sched_tree(None)
    assert book()['words'] == base['words']


def test_hypothetical_table_refused(tmp_path):
    with pytest.raises(ValueError):
        L.set_sched_tree(table(tmp_path, hypothetical=True))


@pytest.mark.skipif(not os.environ.get('SVC_SCHED_TREE_REAL'), reason='no bound tree.json')
def test_bound_tree_values():
    base = (L.P_ARR, L.PV_LAT)
    r = L.set_sched_tree(os.environ['SVC_SCHED_TREE_REAL'])
    assert (L.P_ARR - base[0], L.PV_LAT - base[1], L.PIO_LANE) == (63, 56, 77)
    assert sorted(r['heads']) == list(range(16))
    job, s = source()
    assert set(L.sot_booking_for(job, s)['done']) == {'W', 'E'}


def test_invalid_replacement_preserves_dates(tmp_path):
    current = L.set_sched_tree(table(tmp_path, excess=(56, 63, 77, 1)))
    dates = (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE)
    with pytest.raises(ValueError):
        L.set_sched_tree(table(tmp_path, hypothetical=True))
    with pytest.raises(ValueError):
        L.set_att_k(1)
    assert L.SCHED is current
    assert (L.P_ARR, L.PV_LAT, L.JD_LAT, L.PIO_LANE) == dates
