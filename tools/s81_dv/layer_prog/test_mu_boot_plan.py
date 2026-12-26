"""D and RL come from the plan: a longer lane moves D, a late window and a short RL are refused"""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC  # noqa: E402
from layer_prog import mu_boot_plan as M  # noqa: E402

T28 = {'unit__seqhost__s_0N_LP': 106, 'unit__seqhost__s_7N_LP': 125, 'kd_s_0N': 7, 'lepf__s_0N_C__s_0N_LP': 7,
       'kd_s_7N': 9, 'lepf__s_7N_C__s_7N_LP': 9, 'ctrl__s_0N_LP__seqhost': 113, 'unit__s_7N_LP__seqhost': 128}


def plan(**over):
    v = {k: 1 for k in BC.MU_LANES}
    v.update(T28)
    v.update(over)
    return dict(latency=dict(lanes={k: dict(cycles=n) for k, n in v.items()}))


def prog(ep='s_0N', **over):
    p = dict(schema=M.SCHEMA, slot_gaps=[440] * 44, kit_issue=9000, kit_to_return=5,
             windows=[dict(endpoint=ep, first_beat=8000 + 80 * k, ab=0, land=0, source='test') for k in range(4)])
    p.update(over)
    return p


def delays(c):
    return [e['delay'] for e in c['events'] if e['kind'] == 0]


def test_value_and_lane_changes():
    c, info = M.compute(plan(), prog())
    assert delays(c) == [8000 + 80 * k + 7 - 106 - 1 - 4 for k in range(4)] and c['return_latency'] == 9004
    assert info['notes'] and info['lanes'] == {'s_0N': dict(mu_c=106, ring_word=7)}
    assert delays(M.compute(plan(unit__seqhost__s_0N_LP=105), prog())[0])[0] == delays(c)[0] + 1
    assert delays(M.compute(plan(kd_s_0N=8, lepf__s_0N_C__s_0N_LP=8), prog())[0])[0] == delays(c)[0] + 1


def test_torn_word_counts_from_the_later_lane():
    c, info = M.compute(plan(lepf__s_0N_C__s_0N_LP=8), prog())
    assert c['events'] == M.compute(plan(kd_s_0N=8, lepf__s_0N_C__s_0N_LP=8), prog())[0]['events']
    assert any('torn' in n for n in info['notes']) and not any('torn' in n for n in M.compute(plan(), prog())[1]['notes'])


def test_old_table_on_a_new_plan():
    p = prog('s_7N')
    old, _ = M.compute(plan(), p)
    new = plan(unit__seqhost__s_7N_LP=133, kd_s_7N=10, lepf__s_7N_C__s_7N_LP=10)
    assert M.check(plan(), old, p) == []
    assert len(M.check(new, old, p)) == 4                       # 7 edges of lead lost: mu_c after the ring word
    assert M.check(new, M.compute(new, p)[0], p) == []
    edge = plan(unit__seqhost__s_7N_LP=127)                     # 2 edges of lead left hold, 1 does not
    assert M.check(edge, old, p) == [] and len(M.check(plan(unit__seqhost__s_7N_LP=128), old, p)) == 4


@pytest.mark.parametrize('pl,pr,text', [
    (plan(), prog(lead=1), 'lead'),
    (plan(), prog('s_3N'), 'no mu_c'),
    (plan(), prog(kit_issue=8000), 'outside'),
    (plan(unit__seqhost__s_0N_LP=None), prog(), 'no cycles'),
    (plan(), prog(windows=[]), 'windows'),
])
def test_refusals(pl, pr, text):
    with pytest.raises(ValueError, match=text):
        M.compute(pl, pr)


def book(turn):
    t = lambda n: dict(edges=n, source='test')  # noqa: E731
    return dict(schema=BC.RX_BOOK_SCHEMA, paths=[dict(tx=a, rx=b, sender_start=t(0), event_delay=t(7896), turnaround=t(turn))
                                                 for a, b in (('0N', '0N'), ('7N', '7N'))])


def test_return_latency_against_the_lanes():
    need = 7896 + 1 + 125 + 700 + 128 + 1
    ok = prog(rx_book=book(700), kit_issue=need - 4)
    assert M.compute(plan(), ok)[0]['return_latency'] == need and not M.compute(plan(), ok)[1]['notes']
    with pytest.raises(ValueError, match='below'):
        M.compute(plan(unit__s_7N_LP__seqhost=129), ok)


def test_rows_and_wrong_end_slice():
    c, _ = M.compute(plan(), prog())
    assert len(c['events']) == 8 and all(len(e['attributes']) == 44 for e in c['events'])
    assert all(not a['land'] for e in c['events'] if e['kind'] == 1 for a in e['attributes'])
    broken = copy.deepcopy(c)
    broken['events'][0]['endpoint'] = 0
    assert M.check(plan(), broken, prog())


def test_no_tagged_beats():
    mu = BC.mu_transport({k: plan()['latency']['lanes'][k]['cycles'] for k in BC.MU_LANES})
    b = book(700)
    both = BC.required_return_latency(mu, b)
    b['paths'] = [p for p in b['paths'] if p['rx'] == '0N']
    with pytest.raises(ValueError, match='no path'):
        BC.required_return_latency(mu, b)
    b['no_tagged_beats'] = {'7N': 'calendar: tag windows only at s_0N'}
    assert BC.required_return_latency(mu, b) < both
    for wrong in ({'7N': ' '}, {'0N': 'beside a path'}, {'7S': 'returns nothing'}, {'7N': None}):
        with pytest.raises(ValueError):
            BC.required_return_latency(mu, dict(b, no_tagged_beats=wrong))
    with pytest.raises(ValueError):
        BC.required_return_latency(mu, dict(b, paths=[], no_tagged_beats={'7N': 'x', '0N': 'x'}))


def test_pipeline_uses_the_bound_lanes(tmp_path):
    import json
    from layer_prog import pipeline_boot as PB
    assert PB.bound_transport({}, tmp_path) is None
    buses = [dict(lane=k, bound_stages=T28.get(k, 1), plan_cycles=T28.get(k, 1)) for k in BC.LANES]
    (tmp_path / 'b.json').write_text(json.dumps(dict(buses=buses)))
    assert PB.bound_transport(dict(native_mu_bind_latency='b.json'), tmp_path)['s_7N'] == 125
    assert 'bound_transport(bookings,root)' in Path(PB.__file__).read_text()
