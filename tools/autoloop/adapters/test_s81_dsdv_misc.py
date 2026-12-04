import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..'), os.path.join(HERE, '..', '..', 'die_plan')]
import cutreq  # noqa: E402
import lss_testlib as T  # noqa: E402
import s81_dsdv  # noqa: E402
import s81_misc  # noqa: E402

DT = 'dsdv_slice_c1x_C__t4'


def run(mod, tmp_path, typ, reqs, *extra):
    rq = T.save(tmp_path / 'req.json', T.request(typ, reqs))
    rc = mod.main(['apply', '--request', rq, '--out', str(tmp_path / 'o'), '--root', str(tmp_path / 'root')] + list(extra))
    return rc, cutreq.load_response(str(tmp_path / 'o' / 'cut_response.json'), json.load(open(rq)))


def test_dsdv_bus_stage_is_no_consumer_with_candidate(tmp_path):
    plan = {'partition_types': {DT: {'internal_stations': [{'conn': 'bus:leafdn_o0', 'regs_um': [[10, 10]],
                                                            'from_um': [0, 0], 'to_um': [800, 0]}]}},
            'partitions': [{'name': 's0', 'type': DT}],
            'ports': [{'name': 'p', 'src': {'part': 's0', 'bus': 'leafdn_o0'}, 'dst': []}]}
    f = tmp_path / 'plan.json'
    f.write_text(json.dumps(plan))
    rc, r = run(s81_dsdv, tmp_path, DT, [T.one('a', 'FF', 'u_bound.u_ist_leafdn_o0_0', 'x'),
                                         T.one('b', 'FF', 'u_glue', 'u_y')], '--plan', str(f))
    a, b = r['results']
    assert rc == 3 and a['reason'].startswith('NO-CONSUMER') and b['reason'].startswith('NO-GENERATOR-KNOB')
    assert a['x_candidate']['ops'] and a['x_candidate']['bus'] == 'leafdn_o0'
    assert not os.path.exists(cutreq.lag_path(str(tmp_path / 'root'), 'S81'))


def test_misc_reasons(tmp_path):
    rc, r = run(s81_misc, tmp_path, 'serdes__t1__clb45db5be', [T.one('a', 'FF', 'u_lpl_0_w', 'u_o'),
                                                               T.one('b', 'MACRO', 'u_dmem', 'u_chn')])
    assert rc == 3 and 'LOCALVLD' in r['results'][0]['reason'] and 'rxdec' in r['results'][1]['reason']
    rc, r = run(s81_misc, tmp_path, 'seqhost__t1', [T.one('a', 'FF', 'u_eng', 'u_ra')])
    assert 'NEARMISS' in r['results'][0]['reason']


def test_families_route(tmp_path):
    for typ, fam in (('ot_s81sl_leaf__t27', 's81_leaf'), ('ot_s81sl_kv_leaf__t3', 's81_leaf'), (DT, 's81_dsdv'),
                     ('svc_hi_dsdv_svc_rs__t4', 's81_svc'), ('svc_lo_dsdv_svc_rs__t3', 's81_svc'),
                     ('serdes__t13', 's81_misc'), ('gunit__t1', 's81_misc'), ('seqhost__t1', 's81_misc')):
        assert cutreq.lookup_family('S81', typ)['family'] == fam, typ
