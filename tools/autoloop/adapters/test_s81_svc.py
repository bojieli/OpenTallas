import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..'), os.path.join(HERE, '..', '..', 'die_plan')]
import cutreq  # noqa: E402
import lss_testlib as T  # noqa: E402
import rows_s81_svc_defines as ROW  # noqa: E402
import s81_svc  # noqa: E402
import s81_svc_bench as BENCH  # noqa: E402

REP = 's81'  # lag table root marker


def run(tmp_path, typ, reqs, *extra):
    rq = T.save(tmp_path / 'req.json', T.request(typ, reqs))
    rc = s81_svc.main(['apply', '--request', rq, '--out', str(tmp_path / 'o'), '--root', str(tmp_path / 'root')] + list(extra))
    resp = cutreq.load_response(str(tmp_path / 'o' / 'cut_response.json'), json.load(open(rq)))
    return rc, resp


def test_rules_apply_and_widen(tmp_path):
    reqs = [T.one('se', 'FF', 'u_sx.t_y', 'u_rs.se_acc'), T.one('p', 'FF', 'u_sx.rt_d', 'u_rs.phold'),
            T.one('att', 'MACRO', 'u_rs.cs_q', 'u_att.u_mem', ask={'stages': 3}),
            T.one('pc', 'FF', 'u_att.req_q', 'u_pc.dsfd_svc_pc.rq'),
            T.one('rd', 'MACRO', 'u_pbuf_mem.rd', 'u_p_source.beat', construct='multicycle', ask={'access_cycles': 2})]
    rc, r = run(tmp_path, 'svc_hi_dsdv_svc_rs__t4', reqs)
    assert rc == 0
    assert {x['status'] for x in r['results']} == {'WIDENED'}
    spec = json.load(open(tmp_path / 'o' / 's81_svc_defines.json'))
    assert spec['defines'] == ['OT_SVC_ATT_K=10', 'OT_SVC_SETAP_D=3', 'OT_SVC_PTAP_D=3', 'OT_SVC_PCPIPE=6',
                               'OT_S81_SVC_PBUF_RDREG']
    assert [x['lag'][0]['delta_cycles'] for x in r['results']] == [3, 3, 20, 6, 0]
    on = r['exact']['bench_on']
    assert on[on.index('--svc-cut-k') + 1] == '10' and '--rdreg' in on
    t = cutreq.load_lag(cutreq.lag_path(str(tmp_path / 'root'), 'S81'), 'S81')
    assert len(t['entries']) == 5
    lk = cutreq.load_lock(cutreq.lock_path(str(tmp_path / 'root'), 'S81'), 'S81')
    assert len(lk['entries']) == 5


def test_refusals(tmp_path):
    reqs = [T.one('rst', 'RESET', 'u_rr', 'u_x', construct='reset', ask={'reset_stages': 1}),
            T.one('addr', 'MACRO', 'u_rs.pfire', 'u_pbuf_mem.r_addr'),
            T.one('li', 'FF', 'u_rs.pl_v', 'u_sx.g_hrow.u_hrow.l_i'),
            T.one('cl', 'PORT', 'attn_i[3]', 'u_cland0'),
            T.one('nk', 'FF', 'u_nothing', 'u_else')]
    rc, r = run(tmp_path, 'svc_hi_dsdv_svc_rs__t4', reqs)
    assert rc == 3
    assert all(x['status'] == 'REFUSED' and x['reason'].startswith('NO-GENERATOR-KNOB') for x in r['results'])
    assert r['exact'] == {} and not os.path.exists(cutreq.lag_path(str(tmp_path / 'root'), 'S81'))


def test_names_of_a_real_request(tmp_path):
    """flattened bound names as lane CORE reports them (svc_hi_dsdv_svc_rs__t2, 12-03)"""
    def q(rid, frm, pin_f, to, pin_t):
        r = T.one(rid, 'MACRO', frm, to)
        r['bundle']['from']['pin_or_port'], r['bundle']['to']['pin_or_port'] = pin_f, pin_t
        return r
    assert s81_svc.knob_of(q('a', 'u_bound.u_u_rsv_u_u_sx.g_r.g_h.u_hrow', 'rt_o', 'u_bound.g_u_rsv_u_src_99_q', 'D'))[0] == 'PTAP'
    assert s81_svc.knob_of(q('b', 'u_bound.u_u_rsv_u_u_sx.g_r.g_h.u_hrow', 't_o', 'u_bound.g_u_rsv_u_driver_se_acc_q', 'D'))[0] == 'SETAP'
    k, why = s81_svc.knob_of(q('c', 'u_bound.g_u_rsv_u_src_27_q', 'QN', 'u_bound.u_u_rsv_u_u_pbuf_mem.ra_q', 'D'))
    assert k is None and 'ADDRESS' in why
    k, why = s81_svc.knob_of(q('d', 'u_bound.u_u_rsv_u_g_smt_u_tgt.head_q', 'QN', 'u_bound.u_u_rsv_u_g_smt_u_tgt.g_bank.u_mem', 'w_ce_in'))
    assert k is None and 'SMTAP' in why


def test_tap_is_the_launch_side(tmp_path):
    def q(frm, pin_f, to):
        r = T.one('a', 'MACRO', frm, to)
        r['bundle']['from']['pin_or_port'] = pin_f
        return r
    hrow = 'u_bound.u_u_rsv_u_u_sx.g_r.g_h.u_hrow'
    assert s81_svc.knob_of(q(hrow, 't_o', 'u_bound.g_u_rsv_u_driver_se_v_q'))[0] == 'SETAP'
    assert s81_svc.knob_of(q('u_bound.g_u_rsv_u_driver_pp_v_q', 'QN', 'u_bound.g_u_rsv_u_src_43_q'))[0] is None
    k, why = s81_svc.knob_of(q('u_bound.u_bin_i_u_rsv_09_Y_p/q', 'QN', 'u_bound.g_u_rsv_u_src_1b_q'))
    assert k is None and 'landing bin' in why


def test_lo_refused(tmp_path):
    rc, r = run(tmp_path, 'svc_lo_dsdv_svc_rs__t3', [T.one('se', 'FF', 'u_sx.t_y', 'se_acc')])
    assert rc == 3 and 'flat' in r['results'][0]['reason']


def test_row_off_identical_on_idempotent(tmp_path):
    (tmp_path / 'asb.json').write_text('{"defines": ["OT_SVC_ALLQ"],  "x": 1}')
    raw = (tmp_path / 'asb.json').read_bytes()
    assert ROW.apply_row(tmp_path, 'asb.json', [])['added'] == []
    assert (tmp_path / 'asb.json').read_bytes() == raw
    assert ROW.apply_row(tmp_path, 'asb.json', ['OT_SVC_SETAP_D=3'])['added'] == ['OT_SVC_SETAP_D=3']
    mid = (tmp_path / 'asb.json').read_bytes()
    assert ROW.apply_row(tmp_path, 'asb.json', ['OT_SVC_SETAP_D=3'])['added'] == []
    assert (tmp_path / 'asb.json').read_bytes() == mid
    with pytest.raises(ROW.RowError):
        ROW.apply_row(tmp_path, 'asb.json', ['OT_SVC_SETAP_D=4'])
    (tmp_path / 'p.json').write_text('{"verdict": "PASS", "defines": []}')
    with pytest.raises(ROW.RowError):
        ROW.apply_row(tmp_path, 'asb.json', ['OT_SVC_PTAP_D=3'], str(tmp_path / 'p.json'))
    assert (tmp_path / 'asb.json').read_bytes() == mid


def test_row_cli_plan_untouched(tmp_path, monkeypatch):
    (tmp_path / 'asb.json').write_text('{"defines": []}')
    (tmp_path / 'plan.json').write_bytes(b'{"a":  1}\n')
    monkeypatch.chdir(tmp_path)
    assert ROW.main(['plan.json', 'out.json', 'rep.json', '--asbuilt', 'asb.json']) == 0
    assert (tmp_path / 'out.json').read_bytes() == b'{"a":  1}\n' and (tmp_path / 'asb.json').read_text() == '{"defines": []}'


def test_already(tmp_path):
    (tmp_path / 'asb.json').write_text('{"defines": ["OT_SVC_SETAP_D=3"]}')
    rc, r = run(tmp_path, 'svc_hi_dsdv_svc_rs__t4', [T.one('se', 'FF', 'u_sx.t_y', 'se_acc')], '--asbuilt',
                str(tmp_path / 'asb.json'))
    assert rc == 0 and r['results'][0]['status'] == 'ALREADY'


def test_bench_judge(tmp_path):
    line = 'SVCLOW die=0 st=0 cycles=1 verdict=%s\n'
    for n, v in (('run_base_s1.log', 'PASS'), ('run_base_s2.log', 'PASS'), ('run_pio_early_s1.log', 'FAIL')):
        (tmp_path / n).write_text(line % v)
    assert BENCH.judge(str(tmp_path), 'on', 'pio_early') == 0
    assert BENCH.judge(str(tmp_path), 'mutant', 'pio_early') == 1
    assert BENCH.judge(str(tmp_path), 'mutant', 'slot') == 2          # never ran: not a FAIL


def test_lower_svc_dates_from_asbuilt(tmp_path):
    pytest.importorskip('numpy')
    root = os.path.join(HERE, '..', '..')
    sys.path[:0] = [root, os.path.join(root, 's81_dv', 'layer_prog')]
    L = pytest.importorskip('lower_svc')
    base = (L.P_ARR, L.PV_LAT, L.SOT_W_LAT)
    (tmp_path / 'a.json').write_text('{"defines": ["OT_SVC_ALLQ"]}')
    L.apply_asbuilt_dates(tmp_path / 'a.json')
    assert (L.P_ARR, L.PV_LAT, L.SOT_W_LAT) == base
    (tmp_path / 'b.json').write_text('{"defines": ["OT_SVC_ATT_K=10", "OT_SVC_PTAP_D=3", "OT_SVC_SETAP_D=3"]}')
    L.apply_asbuilt_dates(tmp_path / 'b.json')
    assert (L.P_ARR, L.PV_LAT, L.SOT_W_LAT) == (base[0] + 23, base[1] + 20, base[2] + 20)
    L.apply_asbuilt_dates(tmp_path / 'a.json')
    assert (L.P_ARR, L.PV_LAT, L.SOT_W_LAT) == base


def test_consumer_deltas(tmp_path):
    depth = {'ATT_K': 10, 'SETAP': 3, 'PTAP': 3}
    prep, cons = s81_svc.consumers(depth, ['OT_SVC_ATT_K=10', 'OT_SVC_SETAP_D=3', 'OT_SVC_PTAP_D=3'])
    d = {c['keys']: c['delta'] for c in cons if c['type'] == 'json_delta'}
    assert d == {'P_ARR': 23, 'PV_LAT': 20, 'SOT_W_LAT': 20}
    assert [c for c in cons if c['type'] == 'argv'][0]['argv'][-1] == '3' and prep[0][-1] == 'OT_SVC_PTAP_D=3'
