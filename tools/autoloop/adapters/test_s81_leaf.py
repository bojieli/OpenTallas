import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..'), os.path.join(HERE, '..', '..', 'die_plan')]
import cutreq  # noqa: E402
import lss_testlib as T  # noqa: E402
import rows_s81_leaf_cs as ROW  # noqa: E402
import s81_leaf  # noqa: E402

REP = 'ot_s81sl_leaf__t27'


def row(launch, capture, regs):
    return {'launch': launch, 'capture': capture, 'conn': launch + '|' + capture, 'from_um': [0, 0], 'to_um': [900, 0],
            'regs_um': regs}


def plan(tmp_path):
    p = {'partition_types': {REP: {'internal_stations': [
        row('u_lf.u_vn.u_b.wl_d', 'u_lf.u_vp.u_b0', [[450, 0]]), row('u_lf.u_vn.u_a.wl_d', 'u_lf.u_vp.u_b1', [[450, 0]])]}}}
    f = tmp_path / 'plan.json'
    f.write_text(json.dumps(p))
    return f


def vni(rid='r001'):
    q = T.one(rid, 'MACRO', 'u_bound.g_u_vp_driver_lo_d_q', 'u_bound.u_u_vn_u_b')
    q['bundle']['to']['pin_or_port'] = 'wl_d'
    return q


def run(tmp_path, typ, reqs, *extra):
    rq = T.save(tmp_path / 'req.json', T.request(typ, reqs))
    rc = s81_leaf.main(['apply', '--request', rq, '--out', str(tmp_path / 'o'), '--root', str(tmp_path / 'root')] + list(extra))
    return rc, cutreq.load_response(str(tmp_path / 'o' / 'cut_response.json'), json.load(open(rq)))


def test_class_of():
    assert s81_leaf.class_of(vni()) == 'vni'
    assert s81_leaf.class_of(T.one('a', 'FF', 'u_bound.g_u_vp_g_ln_3_u_cst_hi_gd_s_0', 'x')) == 'hi'
    assert s81_leaf.class_of(T.one('a', 'FF', 'u_nothing', 'u_else')) is None


def test_core_class_names_match_plan_classes(tmp_path):
    d = ROW.depths(json.loads(plan(tmp_path).read_text()), REP)
    assert d == {'vni': 1}


def test_unobserved_consumer_is_refused(tmp_path):
    assert not s81_leaf.OBSERVED
    rc, r = run(tmp_path, REP, [vni()], '--plan', str(plan(tmp_path)))
    x = r['results'][0]
    assert rc == 3 and x['reason'].startswith('NO-CONSUMER') and x['x_candidate']['args'][-1] == 'vni:1'
    assert r['exact'] == {} and not (tmp_path / 'o' / 'plan.json').exists()
    assert not os.path.exists(cutreq.lag_path(str(tmp_path / 'root'), 'S81'))


def test_apply_mechanics_once_a_class_is_observed(tmp_path, monkeypatch):
    monkeypatch.setattr(s81_leaf, 'OBSERVED', frozenset({'vni'}))
    rc, r = run(tmp_path, REP, [vni()], '--plan', str(plan(tmp_path)))
    assert rc == 0 and r['results'][0]['status'] == 'WIDENED'
    new = json.loads((tmp_path / 'o' / 'plan.json').read_text())
    assert [len(e['regs_um']) for e in new['partition_types'][REP]['internal_stations']] == [2, 2]
    ex = r['exact']
    assert ex['bench_on'][1].endswith('-GCS_VNI_D=1') and 'MUT_LATEV' in ex['mutations'][0]['argv'][1]
    assert cutreq.load_lag(cutreq.lag_path(str(tmp_path / 'root'), 'S81'), 'S81')['entries'][0]['delta_cycles'] == 1


def test_off_is_byte_copy(tmp_path):
    f = plan(tmp_path)
    assert ROW.main([str(f), str(tmp_path / 'o.json'), str(tmp_path / 'r.json'), '--type', REP]) == 0
    assert (tmp_path / 'o.json').read_bytes() == f.read_bytes()


@pytest.mark.parametrize('typ,q', [
    ('ot_s81sl_leaf__t12', vni()), (REP, T.one('a', 'RESET', 'u_lk_xd', 'u_rr', construct='reset', ask={'reset_stages': 1})),
    (REP, T.one('a', 'FF', 'u_ft4_i', 'u_hdly_ft4')), (REP, T.one('a', 'MACRO', 'u_vp_u_b0.rd_out', 'u_x')),
    (REP, T.one('a', 'FF', 'u_nothing', 'u_else'))])
def test_refused(tmp_path, typ, q):
    rc, r = run(tmp_path, typ, [q], '--plan', str(plan(tmp_path)))
    assert rc == 3 and r['results'][0]['reason'].startswith('NO-GENERATOR-KNOB')
    assert not (tmp_path / 'o' / 'plan.json').exists()


def test_class_without_row_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(s81_leaf, 'OBSERVED', frozenset({'u'}))
    q = T.one('a', 'FF', 'u_bound.g_u_cst_u', 'x')
    rc, r = run(tmp_path, REP, [q], '--plan', str(plan(tmp_path)))
    assert rc == 3 and 'sited floorplan row' in r['results'][0]['reason']
