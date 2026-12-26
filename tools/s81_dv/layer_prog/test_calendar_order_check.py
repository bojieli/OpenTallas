"""every order rule: a calendar that holds, the same one with one word moved into the forbidden slot, and a longer lane"""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import calendar_order_check as C  # noqa: E402

LANES = dict(kd_s_0N=8, lepf__s_0N_C__s_0N_LP=8, tl__bk_sel__s_0N_LP=112, qc__iqf__s_0N_LP=76, unit__seqhost__s_0N_LP=105,
             tp__s_0S_LP__s_0N_LP=40, ku_s_0N=9, xtier__bk_sel__seqhost=161, xtier__s_4N_C__seqhost=95)


def plan(**over):
    return dict(latency=dict(lanes={k: dict(cycles=v) for k, v in dict(LANES, **over).items()}))


def w(at, **k):
    return dict(at=at, source=f'word {at}', **k)


def cal():
    # ring words reach the pin at 1008..1087 and 1108..1187, slots + 2; the store fills at 2000..2079
    return dict(schema=C.SCHEMA, endpoints=dict(s_0N=dict(
        ring=[w(1000, count=80), w(1100, count=80)],
        window=[w(1008 - 4 - 105, first_word_at_pin=1008), w(1108 - 4 - 105, first_word_at_pin=1108)],
        tree=[w(1090 - 3 - 112)], query=[w(1091 - 4 - 76)],
        landed=[w(2000, count=80, user=3)], replay=[w(2080 - 105, user=3)], link=[w(2300, count=10, early=5, late=5)],
        tp_merge=[w(3000)], pair_b=[w(3060, early=8, late=8)])),
        seqhost=dict(north=[w(5000)], vi_s=[w(4841)], south=[w(6000)], vi_n=[w(5908)]))


def move(c, ep, group, i, to):
    c = copy.deepcopy(c)
    (c['endpoints'][ep] if ep else c['seqhost'])[group][i]['at'] = to
    return c


def rules(c, p=None):
    r = C.check(p or plan(), c)
    return r['findings'], sorted({b['rule'] for b in C.check(p or plan(), c)['first']})


def test_good_calendar():
    r = C.check(plan(), cal())
    assert r['findings'] == 0 and r['result'] == 'INCOMPLETE'            # the other three end slices are not given
    assert {x.split()[0] for x in r['checked']} == {'R1', 'R2', 'R3', 'R4', 'R5', 'R6'}
    assert not [x for x in r['not_checked'] if 's_0N' in x or 'seqhost' in x]


@pytest.mark.parametrize('group,i,to,rule', [
    ('tree', 0, 1089 - 3 - 112, 'R1'), ('query', 0, 1089 - 4 - 76, 'R1'), ('query', 0, 1090 - 4 - 76, 'R1'),
    ('window', 0, 1008 - 1 - 105, 'R2'), ('window', 0, 1008 - 105, 'R2'), ('window', 1, 1087 - 105, 'R2'),
    ('replay', 0, 2079 - 105, 'R3'), ('link', 0, 2080 + 5 + 79 + 5, 'R4'),
    ('tp_merge', 0, 3060 + 2 - 40 - 3 - 8, 'R5'), ('tp_merge', 0, 3060 + 2 - 40 - 3 + 8, 'R5')])
def test_one_word_in_the_forbidden_slot(group, i, to, rule):
    n, r = rules(move(cal(), 's_0N', group, i, to))
    assert n and r == [rule]


@pytest.mark.parametrize('group,i,to', [
    ('window', 0, 1008 - 2 - 105), ('window', 1, 1088 - 105), ('link', 0, 2080 + 5 + 80 + 5),
    ('tp_merge', 0, 3060 + 2 - 40 - 3 + 9)])
def test_the_slot_beside_it_holds(group, i, to):
    assert rules(move(cal(), 's_0N', group, i, to)) == (0, [])


def test_seqhost_rung():
    assert rules(move(cal(), None, 'vi_s', 0, 4842)) == (1, ['R6'])      # 4842 + 161 + 4 = 5000 + 7
    assert rules(move(cal(), None, 'vi_n', 0, 5909)) == (1, ['R6'])      # 5909 + 95 + 4 = 6000 + 8
    assert rules(cal(), plan(xtier__bk_sel__seqhost=162)) == (1, ['R6'])
    assert rules(cal(), plan(xtier__s_4N_C__seqhost=96)) == (1, ['R6'])


def test_store():
    c = cal()
    c['endpoints']['s_0N']['replay'][0]['user'] = 4
    assert rules(c) == (1, ['R3'])
    c = cal()
    c['endpoints']['s_0N']['replay'].append(w(2160 - 105, user=3))       # the last word still leaves
    assert rules(c) == (1, ['R3'])
    c = cal()
    c['endpoints']['s_0N']['landed'].append(w(2085, count=1, user=5))
    assert rules(c) == (1, ['R3'])


def test_period_torn_word_and_missing_groups():
    assert rules(dict(cal(), period=10000)) == (0, [])
    assert 'R1' in rules(dict(cal(), period=80))[1]
    assert rules(cal(), plan(kd_s_0N=7)) == (1, ['R0'])
    c = cal()
    del c['endpoints']['s_0N']['tree']
    r = C.check(plan(), c)
    assert 'R1 s_0N ring/tree' in r['not_checked'] and r['findings'] == 0
    c = cal()
    del c['endpoints']['s_0N']['ring'][0]['source']
    with pytest.raises(C.Bad):
        C.check(plan(), c)
    with pytest.raises(C.Bad):
        C.check(plan(tl__bk_sel__s_0N_LP=None), cal())


def placed(rbl=0, edges=30, **k):
    c = cal()
    e = c['endpoints']['s_0N']
    e['landed'] = [w(2000 - 9 - edges - 2 * rbl, count=80, user=3)]
    e['landed_path'] = dict(plan_lanes=['ku_s_0N'], edges=edges, rbl=rbl, lanes=1)
    e['replay'] = [dict(at='after_landed', source='replay', user=3)]
    return c


@pytest.mark.parametrize('rbl', [0, 1])
def test_replay_command_is_placed_after_the_last_landed_word(rbl):
    r = C.check(plan(), placed(rbl))
    assert r['findings'] == 0 and r['replay_placed']['s_0N'][0]['at'] == 2080 - 105
    longer = placed(rbl)
    longer['endpoints']['s_0N']['landed_path']['edges'] += 7
    r = C.check(plan(unit__seqhost__s_0N_LP=100), longer)                # both ways count
    assert r['findings'] == 0 and r['replay_placed']['s_0N'][0]['at'] == 2087 - 100
    early = placed(rbl)
    early['endpoints']['s_0N']['replay'][0]['at'] = 2079 - 105           # control: one edge earlier than the placed date
    assert rules(early) == (1, ['R3'])


def test_read_register_forgotten_is_found():
    c = placed(0)
    at = C.check(plan(), c)['replay_placed']['s_0N'][0]['at']
    c['endpoints']['s_0N']['landed_path']['rbl'] = 1
    c['endpoints']['s_0N']['replay'][0]['at'] = at
    assert rules(c) == (1, ['R3'])


def test_read_register_counts_per_lane_for_the_replay_and_not_for_a_full_store():
    at = lambda lanes: placed(1)['endpoints']['s_0N'] | {'landed_path': dict(plan_lanes=['ku_s_0N'], edges=30, rbl=1, lanes=lanes)}
    for lanes in (1, 2, 3):
        c = placed(1)
        c['endpoints']['s_0N'] = at(lanes)
        assert C.check(plan(), c)['replay_placed']['s_0N'][0]['at'] == 2080 - 105 + 2 * (lanes - 1)
    c = placed(1)                                                        # one replay, then words that may come 0 to 2 edges late
    e = c['endpoints']['s_0N']
    e['replay'] = [w(2080 - 105, user=3), w(2400 - 105, user=5)]
    e['landed'].append(w(0, count=80, user=5))
    seen = []
    for first in range(2120, 2180):                                      # source date of the second message
        e['landed'][1]['at'] = first
        seen.append(C.check(plan(), c)['findings'] == 0)
    ok = 2120 + seen.index(True)
    assert all(seen[ok - 2120:])
    e['landed_path']['rbl'] = 0                                          # earliest end: the same limit as without the register
    e['replay'][0]['at'] = 2080 - 105
    e['landed'][1]['at'] = ok
    assert C.check(plan(), c)['findings'] == 0
    e['landed'][1]['at'] = ok - 1
    assert C.check(plan(), c)['findings'] > 0


def test_two_more_stages_in_the_plan_and_the_read_register_move_the_replay_by_four():
    old = placed(0)                                                      # T29: 9 cycles, RBL 0; T29.1: 11 cycles, RBL 1
    at = C.check(plan(), old)['replay_placed']['s_0N'][0]['at']
    new = placed(0)
    new['endpoints']['s_0N']['landed_path']['rbl'] = 1
    for late, ok in ((0, False), (3, False), (4, True)):
        new['endpoints']['s_0N']['replay'] = [w(at + late, user=3)]
        assert (C.check(plan(ku_s_0N=11), new)['findings'] == 0) is ok
    new['endpoints']['s_0N']['replay'] = [dict(at='after_landed', source='replay', user=3)]
    assert C.check(plan(ku_s_0N=11), new)['replay_placed']['s_0N'][0]['at'] == at + 4


def test_replay_that_cannot_be_placed_stops():
    for change in (lambda e: e.pop('landed_path'), lambda e: e.pop('landed'), lambda e: e['landed_path'].pop('rbl'), lambda e: e['landed_path'].pop('lanes'), lambda e: e['landed_path'].pop('plan_lanes'),
                   lambda e: e['landed_path'].update(plan_lanes=[]), lambda e: e['landed_path'].update(plan_lanes=['no_such_lane']),
                   lambda e: e['landed_path'].update(lanes=0),
                   lambda e: e['landed_path'].update(rbl=2), lambda e: e['landed'][0].update(count=79),
                   lambda e: e['landed'][0].update(user=4), lambda e: e['replay'].append(w(5000, user=3))):
        c = placed()
        change(c['endpoints']['s_0N'])
        with pytest.raises(C.Bad):
            C.check(plan(), c)


def test_two_messages_and_a_store_that_is_still_busy():
    c = placed(1)
    e = c['endpoints']['s_0N']
    e['landed'].append(dict(e['landed'][0], at=e['landed'][0]['at'] + 400, user=5))
    e['replay'].append(dict(at='after_landed', source='second', user=5))
    r = C.check(plan(), c)
    assert r['findings'] == 0 and [x['at'] for x in r['replay_placed']['s_0N']] == [2080 - 105, 2480 - 105]
    e['landed'][1]['at'] -= 310                                          # lands while the first message is still replayed
    assert C.check(plan(), c)['result'] == 'FAIL'


def test_torn_ring_word_fails_the_whole_run(tmp_path):
    for name, p, code, result in (('whole', plan(), 0, 'INCOMPLETE'), ('torn', plan(kd_s_0N=7), 1, 'FAIL')):
        (tmp_path / 'p').write_text(json.dumps(p))
        (tmp_path / 'c').write_text(json.dumps(cal()))
        assert C.main([str(tmp_path / 'p'), str(tmp_path / 'c'), '--out', str(tmp_path / name)]) == code
        assert json.loads((tmp_path / name).read_text())['result'] == result
