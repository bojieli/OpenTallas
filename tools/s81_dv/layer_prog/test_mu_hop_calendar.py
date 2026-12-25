"""Stage-hop calendar (12-25): sender start, event delay, turnaround, RL and KIT follow from the plan's lanes; every lane moves exactly the values
that contain it; nothing is defaulted; torn data / valid groups stop."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC, iface_groups as IG, lower_gu as LG, mu_hop_calendar as MH  # noqa: E402

LANES = {**{k: 1 for k in BC.LANES}, 'kd_s_0N': 7, 'ku_s_0N': 7, 'lepf__s_0N_C__s_0N_LP': 7, 'coll__s_0N_LP__lk_WN0': 35,
         'coll__s_0N_LP__lk_WN1': 43, 'coll__lk_WN2__s_0N_LP': 62, 'coll__lk_WN3__s_0N_LP': 36, 'unit__seqhost__s_0N_LP': 105,
         'ctrl__s_0N_LP__seqhost': 112, 'unit__s_7N_LP__seqhost': 126}


def e(n):
    return dict(edges=n, source='test value')


RATE1 = dict(beats=1, edges=1, source='test value')


def plan(defs=('OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP1'), relay=None, **lanes):
    return dict(latency=dict(lanes={k: dict(cycles=v) for k, v in {**LANES, **lanes}.items()}, **({} if relay is None else dict(
        lep_query_relay={'lep': dict(cycles=relay)}))), partitions=[dict(name='s_0N_LP', type='lep')],
        partition_types={'lep': dict(verilog_defines=list(defs), buses=[dict(name='ql_o0')])})


CAL = dict(circuits=dict(hop_windows=dict(windows_per_hop=4, beats_per_window=80)), slots=[{}] * 9,
           stage_model=dict(stages=[dict(id=s) for s in ('S0', 'S1', 'S2')]))


def terms(**kw):
    t = json.loads(Path(MH.__file__).with_name('mu_hop_terms.json').read_text())
    return {**t, **dict(cable=e(300), tile_tx=e(9), tile_rx=e(12), jitter=e(0), rate=RATE1, kit_to_return=e(6),
                       program={s: dict(h_first=e(5000), h_need=e(900), h_need_last=e(1219), kit_min=e(10)) for s in ('S0', 'S1', 'S2')}), **kw}


def test_dates_agree_with_a_walk_along_the_path():
    r = MH.compute(plan(), CAL, terms())
    h = r['hops']['S1']
    assert r['complete'] and h['link'] == 9 + max(35 + 300 + 62, 43 + 300 + 36) + 12
    ks_b = h['KS_offset']                                                 # A starts at 0, B at ks_b
    ro = 5000 + 7
    lep_b = ro + 6 + h['link']
    assert lep_b + 3 + 1 + 7 - ks_b == 900                                # RIP1: the beat is in the slice exactly when B needs it
    for w in range(4):
        mu_c = h['event_delay'][w] + 1 + 105                              # sampled at the lep of A
        assert mu_c == ro + 80 * w - 1
        assert mu_c + h['turnaround'][w] == lep_b + 3 + 80 * w + 79       # last tag of the window
    last = lep_b + 3 + 319 + 112 - ks_b                                   # at the seqhost of B
    assert h['required_RL'] == last + 1 and r['returns']['S1'] == dict(RL=max(last + 1, h['event_delay'][3] + 2), KIT=max(last + 1, h['event_delay'][3] + 2) - 6)
    assert r['returns']['S2'] == dict(RL=last + 1, KIT=last + 1 - 6)      # last stage sends nothing: only the tags count


@pytest.mark.parametrize('lane,offset,rl,delay', [('kd_s_0N', 1, 0, 1), ('ku_s_0N', 1, -1, 0), ('coll__s_0N_LP__lk_WN0', 1, 0, 0),
                                                 ('coll__s_0N_LP__lk_WN1', 0, 0, 0), ('unit__seqhost__s_0N_LP', 0, 0, -1), ('ctrl__s_0N_LP__seqhost', 0, 1, 0)])
def test_one_cycle_on_a_lane_moves_exactly_its_values(lane, offset, rl, delay):
    more = {lane: LANES[lane] + 1, **({'lepf__s_0N_C__s_0N_LP': 8} if lane == 'kd_s_0N' else {})}
    a, b = (MH.compute(plan(**k), CAL, terms())['hops']['S1'] for k in ({}, more))
    assert (b['KS_offset'] - a['KS_offset'], b['required_RL'] - a['required_RL'], b['event_delay'][0] - a['event_delay'][0]) == (offset, rl, delay)


def test_lep_registers_of_the_plan_are_counted():
    f = lambda *d, **k: MH.compute(plan(d, **k), CAL, terms())['hops']['S1']
    a = f('OT_S81SL_LEP_CRP2')
    for d, off, rl, kw in (('OT_S81SL_LEP_RIP1', 1, -1, {}), ('OT_S81SL_LEP_RXQ1', 1, 0, dict(relay=1)), ('OT_S81SL_LEP_TXP3', 3, 0, {}), ('OT_S81SL_LEP_ROS3', 3, 0, {})):
        b = f('OT_S81SL_LEP_CRP2', d, **kw)
        assert (b['KS_offset'] - a['KS_offset'], b['required_RL'] - a['required_RL']) == (off, rl), d
    with pytest.raises(ValueError, match='lep_query_relay'):
        f('OT_S81SL_LEP_RXQ1')


def test_missing_terms_are_listed_and_never_replaced():
    r = MH.compute(plan(), CAL, terms(cable=None))
    assert not r['complete'] and r['not_known'] == ['cable'] and r['hops'] == {} and r['returns']['S1'] == dict(RL=None, KIT=None)
    t = terms()
    t['program']['S1'] = dict(h_need=None, h_need_last=e(1219), h_first=e(5000), kit_min=e(1))
    r = MH.compute(plan(), CAL, t)
    assert r['not_known'] == ['program.S1.h_need'] and r['hops']['S1']['sender_start'] is None and r['returns']['S1']['RL'] is None
    assert r['hops']['S1']['event_delay'] and r['returns']['S2']['RL']    # what does not need it is still computed
    t = terms(cable=dict(edges=300))
    with pytest.raises(ValueError, match='source'):
        MH.compute(plan(), CAL, t)


def test_a_slower_link_and_jitter_move_the_last_tag():
    slow = dict(beats=3, edges=4, source='test value')
    a, b = (MH.compute(plan(), CAL, terms(**k))['hops']['S1'] for k in ({}, dict(rate=slow, jitter=e(2))))
    # simulated queue: beat n is offered at n and leaves no earlier than n * 4 / 3
    late = [next(x for x in range(n, 9999) if 3 * x >= 4 * n) - n + 2 for n in range(320)]
    assert [y - x for x, y in zip(a['turnaround'], b['turnaround'])] == [late[80 * w + 79] for w in range(4)]
    assert b['event_delay'] == a['event_delay'] and b['KS_offset'] - a['KS_offset'] == late[319]
    # the last beat sets the start of B, so the last tag keeps its distance to B's own return edge
    assert b['required_RL'] == a['required_RL']
    t = terms(rate=slow)
    t['program']['S1']['h_need_last'] = e(1219 + 200)                     # a consumer that takes the beats as slowly as they come
    c = MH.compute(plan(), CAL, t)['hops']['S1']
    assert c['KS_offset'] == a['KS_offset'] and c['required_RL'] == a['required_RL'] + late[319] - 2
    for k in ('rate', 'tile_tx', 'tile_rx', 'jitter'):
        assert MH.compute(plan(), CAL, terms(**{k: None}))['not_known'] == [k]
    with pytest.raises(ValueError, match='rate'):
        MH.compute(plan(), CAL, terms(rate=dict(beats=2, edges=1, source='x')))


def test_illegal_programs_stop():
    t = terms()
    t['program']['S0']['h_first'] = e(20)
    with pytest.raises(ValueError, match='S0 -> S1: event delay'):
        MH.compute(plan(), CAL, t)
    t = terms()
    t['program']['S1'].update(h_need=e(-200), h_need_last=e(119))
    with pytest.raises(ValueError, match='before the start'):
        MH.compute(plan(), CAL, t)
    t = terms()
    t['lep']['lead'] = e(4)                                               # 4 edges early: window opened while the last one is open (lep_hop.sh: fault)
    with pytest.raises(ValueError, match='lead 4'):
        MH.compute(plan(), CAL, t)
    t = terms()
    t['program']['S2']['kit_min'] = e(1 << 24)
    assert MH.compute(plan(), CAL, t)['unfit']


def test_torn_groups_stop():
    with pytest.raises(ValueError, match='ring_to_lep at s_0N'):
        MH.compute(plan(kd_s_0N=6), CAL, terms())
    p = plan()
    row = lambda port, d: dict(inst='u_gunit_u_l4', port=port, side='sink', D=d)
    p['partition_types']['gunit__t1'] = dict(relay_depth=[row('g_d', 1), row('g_acc', 1)])
    assert [(r['group'], r['cycles']['g_v']) for r in IG.torn(p)] == [('gunit_l4_g', [0])]
    p['partition_types']['gunit__t1']['relay_depth'] += [row('g_v', 1), row('g_i', 1)]
    assert IG.torn(p) == [] and any(r['group'] == 'gunit_l4_g' for r in IG.compare(p))
    q = copy.deepcopy(p)
    del q['latency']['lanes']['lepf__s_0N_C__s_0N_LP']
    with pytest.raises(ValueError, match='ring_to_lep'):
        IG.compare(q)


def test_untagged_return_lane_needs_a_reason():
    mu = BC.mu_transport({k: LANES[k] for k in BC.MU_LANES})
    book = MH.compute(plan(), CAL, terms())['hops']['S1']['book']
    assert set(BC.rx_arrivals(mu, book)) == {'0N'}
    for bad in ({}, {'7N': ' '}, {'0S': 'x'}, {'7N': 'x', '0N': 'x'}):
        with pytest.raises(ValueError):
            BC.rx_arrivals(mu, dict(book, untagged=bad))


def test_gunit_latency_is_keyed_by_the_relay_rows():
    rows = [dict(inst='u_gunit_u_l4', port='g_v', bits=[0, 0], side='sink', D=1, note='a'), dict(inst='u_gunit_u_l5', port='cw_a', D=1)]
    k = LG.rows_key(rows)
    assert k == LG.rows_key([dict(r, note='b') for r in reversed(rows)]) != LG.rows_key([dict(rows[0], D=2), rows[1]])
    assert LG.latencies([])['hc'] == [LG.HC_LAT_N, LG.HC_LAT_S]
    with pytest.raises(ValueError, match='not measured'):
        LG.latencies(rows)
    ent = dict(hc=[1023, 1021], router=[70, 68], rw_gap=5, south_lag=3, form_hc=[LG.HC_LAT_N, LG.HC_LAT_S], form_router=[LG.RT_LAT_N, LG.RT_LAT_S])
    assert LG.latencies(rows, dict(sets={k: ent}))['hc'] == [1023, 1021]
    assert LG.rows_key([dict(inst='u_a', D=1)]) == LG.rows_key([dict(inst='u_a', port='o', side='source', D=1)])     # plan defaults
    with pytest.raises(ValueError, match='refused: bad'):
        LG.latencies(rows, dict(sets={k: ent}, refused={k: 'bad'}))
    n = {p['row']: p['cycle'] for p in LG.sc_plan(100, lag=3)}
    assert (n[0], n[1]) == (100, 103) and {p['row']: p['cycle'] for p in LG.sc_plan(100)}[1] == 102
    with pytest.raises(ValueError, match='another RTL form'):
        LG.latencies(rows, dict(sets={k: dict(ent, form_hc=[1, 1])}))


def test_vs_weights_edge_follows_the_measured_rows(monkeypatch):
    import lower_vs as V
    sched = dict(ops=[dict(op='ffn.router_allgather', end=100)])
    rows = [dict(inst='u_l2', port='vi', D=2)]
    base, gu = V.gu_weights_vo_edge(sched)
    with pytest.raises(ValueError, match='not measured'):
        V.gu_weights_vo_edge(sched, rows)
    f = Path(LG.__file__).parent / 'gu/gunit_row_latency.json'
    ent = dict(hc=[LG.HC_LAT_N, LG.HC_LAT_S], router=[LG.RT_LAT_N + 6, LG.RT_LAT_S + 6], rw_gap=LG.RW_GAP + 3, south_lag=2,
               form_hc=[LG.HC_LAT_N, LG.HC_LAT_S], form_router=[LG.RT_LAT_N, LG.RT_LAT_S])
    read = Path.read_text
    monkeypatch.setattr(Path, 'read_text', lambda self, *a, **k: json.dumps(dict(sets={LG.rows_key(rows): ent}))
                        if self == f else read(self, *a, **k))
    assert V.gu_weights_vo_edge(sched, rows)[0] == base + 9


def test_two_gunit_rows_on_one_edge():
    ev = lambda port, c, tag: dict(inst='u_gunit', dir='out', kind='CTL', port=port, cycle=c, tag=tag)
    assert LG.output_conflicts([ev('vo_n', 5, 'hc'), ev('vo_s', 5, 'hc'), ev('vo_n', 6, 'ids')]) == []
    assert LG.output_conflicts([ev('vo_n', 5, 'hc'), ev('vo_n', 5, 'ids')]) == [('vo_n', 5, 'hc', 'ids')]
