"""HEAD LEP K-credit loop consumer: lanes traced in the plan, committed W14a record, must-fail +1 per loop lane."""
import copy
import gzip
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import head_loops as L  # noqa: E402

REC = ROOT / 'physical/die_plan/s81_head/lat/s81_head_loops.json'
AUTH = ROOT / 'physical/die_plan/s81_head/lat/s81_head_authority.json'


def plan(name):
    return json.loads(gzip.decompress((HERE / 'testdata' / ('head_%s_reduced.json.gz' % name)).read_bytes()))


def rec(name):
    raw = plan(name)
    return L.derive(raw, L.lane_table(raw)), L.lane_table(raw)


def body(r):
    return {k: v for k, v in r.items() if k not in ('plan_sha256', 'lanes_source')}


def test_committed_record_is_the_w14a_derivation():
    r, _ = rec('w14a')
    c = json.loads(REC.read_text())
    assert body(c) == body(r)
    assert c['plan_sha256'] == json.loads(AUTH.read_text())['plan']['plan_sha256'] == plan('w14a')['x_reduced_from_sha256']
    assert L.check(c, L.lane_table(json.loads(AUTH.read_text()))) == dict(stale=[], rule=[])


def test_w14a_keeps_kcred():
    r, _ = rec('w14a')
    k = r['kcred']
    assert (k['live'], k['need'], k['value'], k['case'], k['plan_edits']) == (28, 24, 28, 'LIVE-SUFFICES', [])
    assert [x['rx_rtt'] for x in r['loops']] == [14, 24, 24, 21]          # the measured NF15f bench values
    assert [(list(x['return_lanes']), list(x['forward_lanes'])) for x in r['loops']] == [([], []), (['L2'], ['L3']), (['L4'], ['L5']), ([], [])]


def test_split_plan_needs_32_and_that_is_the_hard_maximum():
    r, _ = rec('split855')
    k = r['kcred']
    assert [x['rx_rtt'] for x in r['loops']] == [18, 32, 32, 25]
    assert (k['need'], k['value'], k['hard_max'], k['case'], k['margin']) == (32, 32, 32, 'RAISE-CONSTANT', 0)
    assert k['station_budget_cycles'] == {'0': 14, '1': 0, '2': 0, '3': 7}
    assert r['loops'][1]['return_lanes'] == {'L10': 2, 'L2': 4} and r['loops'][1]['forward_lanes'] == {'L11': 4, 'L3': 2}
    assert {(e['type'], e['inst']) for e in k['plan_edits']} == {('hd_lep0N_h', 'u_core'), ('hd_lep0N', 'u_rg0'), ('hd_lep0N', 'u_rg3'),
                                                               ('hd_lep0N_w', 'u_rg1'), ('hd_lep0N_w', 'u_rg2')}
    assert r['die_effective']['KRX'] == [2, 10, 10, 4] and r['die_effective']['TXI'] == [4, 8, 8, 4]


def test_past_the_maximum_is_a_station_budget():
    raw = plan('split855')
    cyc = L.lane_table(raw)
    cyc['L10'] += 2
    k = L.derive(raw, cyc)['kcred']
    assert (k['need'], k['value'], k['case'], k['station_budget_cycles']['1']) == (34, 32, 'STATION-BUDGET', -2)


@pytest.mark.parametrize('name', ['w14a', 'split855'])
def test_plus_one_on_every_loop_lane_is_caught(name):
    r, cyc = rec(name)
    rows = L.mutations(r, cyc)
    named = [l for x in r['loops'] for p in ('return_lanes', 'forward_lanes') for l in x[p]]
    assert [x[1] for x in rows] == named and named
    assert all(stale == 'FAIL' for _, _, stale, _ in rows)
    # the physical rule only sees a lane at the KCRED limit: on the others it is UNOBSERVED, not a pass
    limit = {x['lane'] for x in r['loops'] if x['rx_rtt'] == r['kcred']['value']}
    assert {k for k, _, _, rule in rows if rule == 'FAIL'} == limit
    assert limit == ({1, 2} if name == 'split855' else set())


def test_stale_kcred_on_split_fails_the_rule():
    r, cyc = rec('split855')
    stale = copy.deepcopy(r)
    stale['kcred']['value'] = 28
    assert L.check(stale, cyc)['rule']


def test_untraced_loop_is_refused():
    raw = plan('split855')
    raw['lanes'] = [l for l in raw['lanes'] if l['id'] != 'L10']
    with pytest.raises(L.LoopError):
        L.derive(raw, {**L.lane_table(raw), 'L10': 2})


NF = ["-DKTX_DUT=16'h1111", "-DKTR_DUT=16'h3112", "-DPIN_DUT=6", "-DPOUT_DUT=8", "-DPLW_DUT=3", "-DRXH_DUT=1"]


@pytest.mark.parametrize('name,krx,txi,col0,kcred', [('w14a', '2660', '2442', 2, 28), ('split855', '4aa2', '4884', 8, 32)])
def test_bench_defines_are_the_tuples_head_full_die_benched(name, krx, txi, col0, kcred):
    """the same values HEAD-FULL-DIE typed by hand into run_lat.sh (base and split_k32 cases)"""
    r, _ = rec(name)
    native = json.loads(AUTH.read_text())['lep_stage_tuple']
    got = L.bench_defines(r, native, json.loads(REC.read_text()))
    want = NF + ["-DKRX_DUT=16'h" + krx, "-DTXI_DUT=16'h" + txi, '-DCOL0_DUT=%d' % col0, '-DKCRED_DUT=%d' % kcred]
    assert sorted(got) == sorted(want)


@pytest.mark.parametrize('lane', ['L2', 'L3', 'L4', 'L5'])
def test_plus_one_on_a_loop_lane_changes_the_bench_parameters(lane):
    raw = plan('w14a')
    cyc = L.lane_table(raw)
    native = json.loads(AUTH.read_text())['lep_stage_tuple']
    base = json.loads(REC.read_text())
    cyc[lane] += 1
    assert L.bench_defines(L.derive(raw, cyc), native, base) != L.bench_defines(base, native, base)


def calendar():
    sys.path.insert(0, str(ROOT / 'tools'))
    from s81_head.lep_calendar_1113 import lep_calendar as C
    return C


def die_rtt(r):
    return tuple(x['rx_rtt'] for x in r['loops'])


def test_credit_ok_live_w14a_unchanged():
    C = calendar()
    live = C.live_stages()
    assert live.die_rx_rtt == (14, 24, 24, 21) and live.credit_ok()
    assert live.credit_ok(rx_rtt=die_rtt(rec('w14a')[0]))


def test_credit_ok_east_split_needs_32():
    C = calendar()
    rtt = die_rtt(rec('split855')[0])
    live = C.live_stages()
    assert live.kcred == 28 and not live.credit_ok(rx_rtt=rtt)
    assert C.replace(live, kcred=32).credit_ok(rx_rtt=rtt)
    assert live.credit_ok(rx_rtt=None)                  # the live die itself still passes
    # the native-stage form is blind to the seam lanes: that was the hole
    assert C.replace(live, die_rx_rtt=None).credit_ok()


@pytest.mark.parametrize('lane', ['L10', 'L2', 'L11', 'L3', 'L12', 'L4', 'L13', 'L5'])
def test_credit_ok_plus_one_on_split_lanes_1_2_fails_at_the_hard_maximum(lane):
    C = calendar()
    raw = plan('split855')
    cyc = L.lane_table(raw)
    cyc[lane] += 1
    rtt = die_rtt(L.derive(raw, cyc))
    assert max(rtt) == 33 and not C.replace(C.live_stages(), kcred=32).credit_ok(rx_rtt=rtt)
    with pytest.raises(ValueError):
        C.replace(C.live_stages(), kcred=33)


def test_east_hoist_option_a_is_traced_and_keeps_kcred_28():
    """C0 hoist (LEP0N-EAST-SPLIT-1 option A): hub module ot_s81hd_lep0N_noidx_hubx, coll0 legs through u_c0.  The loops trace and
    the live KCRED 28 suffices: RX round trips 18/24/24/25 (the hoist bench's values)."""
    r, _ = rec('hoist')
    k = r['kcred']
    assert (k['live'], k['need'], k['value'], k['case'], k['plan_edits']) == (28, 25, 28, 'LIVE-SUFFICES', [])
    assert [x['rx_rtt'] for x in r['loops']] == [18, 24, 24, 25]


def test_east_hoist_coll0_legs_cross_u_c0_and_a_renamed_module_loses_them():
    """the u_c0 pass-through puts the coll0 provider lane L1 in the trace; without it (module renamed: control) the legs vanish"""
    raw = copy.deepcopy(plan('hoist'))
    assert L.derive(raw, L.lane_table(raw))['coll0_provider_lanes'] == dict(in_lanes={'L1': 2}, out_lanes={})
    for t in raw['partition_types'].values():
        for c in t.get('contents', []):
            if c.get('module') == 'ot_s81hd_lep0N_c0':
                c['module'] = 'ot_s81hd_lep0N_c0_renamed'
    assert L.derive(raw, L.lane_table(raw))['coll0_provider_lanes'] == dict(in_lanes={}, out_lanes={})
