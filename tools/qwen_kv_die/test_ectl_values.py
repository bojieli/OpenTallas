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
    m = lambda sink, port, landed: dict(sink=sink, sink_port=port, sink_bits=[[0, 0]], landed=landed, asbuilt=2)
    table = dict(members=[m('h', 'a', 10)] + [m('ctl', p, 27) for p in S.PORTS])
    return dict(modules=mods), dict(top='top', transport=[dict(module='dly', map={'q': 'd'}, stages=2)]), table, {'ctl': 'hg_0', 'h': 'hub'}


def test_score_path():
    e, a, t, p = chain()
    assert {r['port']: r['added_now'] for r in S.score_paths(e, a, [t], p)} == dict.fromkeys(S.PORTS, 33)      # 8 to the head, 25 back


def test_missing_or_double_path_stops():
    e, a, t, p = chain(); u = copy.deepcopy(t); del u['members'][1]
    with pytest.raises(ValueError, match='ctl.s0'):
        S.score_paths(e, a, [u], p)
    e['modules']['top']['cells']['h2'] = dict(type='head_x', connections=dict(a=[1], y=[10]))                    # same score from a second, faster head
    e['modules']['top']['cells']['ctl']['connections']['s0'] = [10, 30]; e['modules']['top']['cells']['h2']['connections']['y'] = [30]
    t = copy.deepcopy(t); t['members'][1]['sink_bits'] = [[0, 1]]; t['members'].append(dict(sink='h2', sink_port='a', sink_bits=[[0, 0]], landed=9, asbuilt=2))
    with pytest.raises(ValueError, match='32, 33'):
        S.score_paths(e, a, [t], p)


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
