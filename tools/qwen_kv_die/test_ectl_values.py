"""controller values = path lengths (ectl_score_paths.py, ectl_values.py): one die with one controller, every wrong table is caught"""
import copy, os, sys
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ectl_score_paths as S, ectl_values as V
DB = 'a' * 64


def chain():
    """ctl.t -> head -> ctl.s0..s3, head in the neighbour partition; s1's score passes a delay line of the binder with two stages"""
    ports = {p: {'direction': 'input'} for p in S.PORTS} | {'t': {'direction': 'output'}}
    cell = lambda t, con: dict(type=t, connections=con)
    mods = {'top': dict(cells={
        'ctl': cell(S.CTRL, dict(t=[1], s0=[10], s1=[21], s2=[12], s3=[13])), 'h': cell('head_x', dict(a=[1], y=[10, 11, 12, 13])),
        'dl': cell('dly', dict(d=[11], q=[21]))}),
        S.CTRL: dict(ports=ports), 'head_x': dict(ports=dict(a={'direction': 'input'}, y={'direction': 'output'})),
        'dly': dict(ports=dict(d={'direction': 'input'}, q={'direction': 'output'}))}
    m = lambda sink, port, landed, asb=0: dict(sink=sink, sink_port=port, sink_bits=[[0, 0]], landed=landed, asbuilt=asb)
    table = dict(members=[m('h', 'a', 8)] + [m('ctl', p, 27 if p == 's1' else 25, 2 if p == 's1' else 0) for p in S.PORTS])
    return dict(modules=mods), dict(top='top', transport=[dict(module='dly', map={'q': 'd'}, stages=2)]), table, {'ctl': 'hg_0', 'h': 'hub'}


def test_score_path():
    e, a, t, p = chain()
    assert {r['port']: r['added_now'] for r in S.score_paths(e, a, [t], p)} == dict.fromkeys(S.PORTS, 33)      # 8 to the head, 25 back


def test_missing_or_double_path_stops():
    e, a, t, p = chain(); u = copy.deepcopy(t); del u['members'][1]
    with pytest.raises(ValueError, match=r'ctl.s0\[0\] from h.y: no entry'):
        S.score_paths(e, a, [u], p)


def second_head(module='head_x', pin='a', entry=True, own_bit=True):
    """a second head that is one cycle faster, on its own bit of s0 or in front of the first head"""
    e, a, t, p = chain(); C = e['modules']['top']['cells']
    if module not in e['modules']:
        e['modules'][module] = dict(ports={})
    e['modules'][module] = dict(ports=e['modules'][module]['ports'] | {pin: {'direction': 'input'}, 'y': {'direction': 'output'}})
    C['h2'] = dict(type=module, connections={pin: [1], 'y': [30]}); C['ctl']['connections']['s0'] = [10, 30]
    t['members'][1]['sink_bits'] = [[0, 1]]
    if entry:
        t['members'].append(dict(sink='h2', sink_port=pin, sink_bits=[[0, 0]], landed=7, asbuilt=0))
    return e, a, [t], p


@pytest.mark.parametrize('kw,why', [(dict(), '32, 33'), (dict(entry=False), 'h2.a.0. from ctl.t: no entry'), (dict(module='mux_x'), 'h2 .mux_x. drives a score input'),
                                    (dict(pin='port_a'), '32, 33')])
def test_faster_second_path_stops(kw, why):
    with pytest.raises(ValueError, match=why):
        S.score_paths(*second_head(**kw))


@pytest.mark.parametrize('k', [1, 2, 3])
def test_foreign_cells_inside_the_path_stop(k):
    e, a, t, p = chain(); C = e['modules']['top']['cells']; e['modules']['mux_x'] = e['modules']['head_x']
    C['h0'] = dict(type='head_x', connections=dict(a=[1], y=[40])); C['h']['connections']['a'] = [1, 40 + k]
    C.update({f'm{i}': dict(type='mux_x', connections=dict(a=[40 + i], y=[41 + i])) for i in range(k)})
    t['members'][0]['sink_bits'] = [[0, 1]]; t['members'].append(dict(sink='h0', sink_port='a', sink_bits=[[0, 0]], landed=7, asbuilt=0))
    with pytest.raises(ValueError, match='m0 .mux_x. <- h0 .head_x. lies in the score path before h '):
        S.score_paths(e, a, [t], p)


def test_one_bit_without_entry_or_without_driver_stops():
    e, a, t, p = chain(); c = e['modules']['top']['cells']; c['ctl']['connections']['s0'] = [10, 14]; c['h']['connections']['y'].append(14)
    with pytest.raises(ValueError, match=r's0.1. from h.y: no entry'):
        S.score_paths(e, a, [t], p)
    t['members'][1]['sink_bits'] = [[0, 1]]; assert S.score_paths(e, a, [t], p)[0]['added_now'] == 33
    c['h']['connections']['y'].pop()
    with pytest.raises(ValueError, match=r's0.1.: added cycles \[\]'):
        S.score_paths(e, a, [t], p)


@pytest.mark.parametrize('st', [0, 1, 3])
def test_stages_of_the_netlist_must_be_those_of_the_table(st):
    e, a, t, p = chain(); a['transport'][0]['stages'] = st
    with pytest.raises(ValueError, match=f's1.0. from h.y: {st} delay stages in the netlist, 2 in the table'):
        S.score_paths(e, a, [t], p)


def test_skipped_pins_are_clock_and_reset_only():
    assert all(S.SKIP.search(x) for x in ('rst_n', 'reset', 'ck', 'clk_t12', 'por', 'rst0', 'f_rst'))
    assert not any(S.SKIP.search(x) for x in ('port_a', 'report', 'ckpt', 'burst_v', 'first', 'clkgate_en_x'.replace('clk', 'c')))


def plan(rq=10, kr=13, relay=33):
    q = lambda i, s, d: dict(id=i + '_0', src=s, dst=d)
    return dict(partitions=[dict(name='hg_0', type='kv3_hg')], partition_types=dict(kv3_hg=dict(relay_depth=[dict(inst='ectl', port=p, D=relay) for p in ('s0', 's1')])),
                latency=dict(lanes=dict(L1=dict(cycles=rq), L2=dict(cycles=kr - 3))),
                ports=[q('L1', dict(part='hg_0', bus='o_ectl_Q_N_rq'), dict(part='hub')), q('L2', dict(part='hub'), dict(part='hg_0', bus='i_slg_Q_N_krsp'))])


LAND = dict(members=[dict(lane='L2', sink_part='hg_0', pad=3)])
ROWS = dict(rows=[dict(ectl='ctl', port=p, partition='hg_0', added_now=n) for p, n in zip(S.PORTS, (0, 0, 33, 33))])
REC = dict(db_sha256=DB, values=dict(RESPONSE_LAT=31, QK_ISSUE_AGE=42, HXK=48))


def test_values_fit():
    w = V.values(plan(), LAND, ROWS); assert w['hg_0']['values'] == REC['values'] and V.compare(w, REC, DB) == []


@pytest.mark.parametrize('kw,n', [(dict(rq=11), 2), (dict(kr=12), 2), (dict(relay=32), None)])
def test_one_cycle_off(kw, n):
    if n is None:
        with pytest.raises(ValueError, match='score path'):                                                    # the four inputs no longer agree
            V.values(plan(**kw), LAND, ROWS)
    else:
        assert len(V.compare(V.values(plan(**kw), LAND, ROWS), REC, DB)) == n


def test_old_core_foreign_record_and_no_record():
    w = V.values(plan(), LAND, ROWS); old = dict(db_sha256=DB, values=dict(RESPONSE_LAT=26, QK_ISSUE_AGE=37, HXK=48))
    assert len(V.compare(w, old, DB)) == 2 and V.compare(w, REC, 'b' * 64) and V.compare(w, None, DB)
    assert V.compare(w, dict(REC, values={}), DB)


def test_second_controller_missing_controller_and_no_type_stop():
    two = dict(rows=[dict(r, ectl='ctl0', added_now=r['added_now'] + 5) for r in ROWS['rows']] + ROWS['rows'])
    with pytest.raises(ValueError, match='more than one controller'):
        V.values(plan(), LAND, two)
    with pytest.raises(ValueError, match='1 head-group partitions, the score table 0'):
        V.values(plan(), LAND, dict(rows=[]))
    p = plan(); p['partitions'][0]['type'] = 'kv3_hub_C'
    with pytest.raises(ValueError, match='0 head-group partitions'):
        V.values(p, LAND, ROWS)
    assert V.compare({}, REC, DB)


def test_landing_of_another_plan_stops():
    V.same_plan('p' * 64, dict(plan_binding=dict(plan_sha256='p' * 64)))
    for b in ({}, dict(plan_binding=dict(plan_sha256='q' * 64))):
        with pytest.raises(ValueError, match='landing table'):
            V.same_plan('p' * 64, b)
