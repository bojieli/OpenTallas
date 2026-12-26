"""every order rule: a calendar that holds, the same one with one word moved into the forbidden slot, and a longer lane"""
import copy
import json
import os
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault('OT_S81_SELECTED_DEFINES', 'none')                     # the compiler modules want a define list when they are loaded
from layer_prog import calendar_order_check as C  # noqa: E402

LANES = dict(kd_s_0N=8, lepf__s_0N_C__s_0N_LP=8, tl__bk_sel__s_0N_LP=112, qc__iqf__s_0N_LP=76, unit__seqhost__s_0N_LP=105,
             tp__s_0S_LP__s_0N_LP=40, ku_s_0N=9, xtier__bk_sel__seqhost=161, xtier__s_4N_C__seqhost=95,
             xtier__seqhost__bk_sel=154, xtier__s_6S_C__eng=93, xtier__s_6N_C__eng=134, xtier__s_3S_C__gunit=104, xtier__s_3N_C__gunit=39)


def plan(**over):
    return dict(latency=dict(lanes={k: dict(cycles=v) for k, v in dict(LANES, **over).items()}))


def w(at, **k):
    return dict(at=at, source=f'word {at}', **k)


def cal():
    # ring words reach the pin at 1008..1087 and 1108..1187, slots + 2; the store fills at 2000..2079
    return dict(schema=C.SCHEMA, endpoints=dict(s_0N=dict(
        ring=[w(1000, count=80), w(1100, count=80)],
        window=[w(1008 - 4 - 105, first_word_at_pin=1008), w(1108 - 4 - 105, first_word_at_pin=1108)],
        host=[w(1190 - 8)], tree=[w(1090 - 3 - 112)], query=[w(1091 - 4 - 76)],
        landed=[w(2000, count=80, user=3)], replay=[w(2080 - 105, user=3)], link=[w(2300, count=10, early=5, late=5)],
        tp_merge=[w(3000)], pair_b=[w(3060, early=8, late=8)])),
        seqhost=dict(north=[w(5000)], vi_s=[w(4838)], south=[w(6000)], vi_n=[w(5905)]),
        bk_sel=dict(south=[w(7000, count=40)], vi_n=[w(6999 - 154 - 5), w(7040 - 154 - 5)]),
        eng=dict(own=[w(8000, count=96)], vi_s=[w(7996 - 93 - 2, count=4), w(8096 - 93 - 2)], vi_n=[w(7999 - 134 - 2)]),
        gunit=dict(north=[w(9000)], vi_s=[w(9001 - 104 - 12)], south=[w(9100)], vi_n=[w(9099 - 39 - 12)]))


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
    assert {x.split()[0] for x in r['checked']} == {f'R{i}' for i in range(1, 10)}
    assert all(x.startswith(('all rules at', 'R10 leaf sums')) for x in r['not_checked'])


@pytest.mark.parametrize('group,i,to,rule', [
    ('tree', 0, 1089 - 3 - 112, 'R1'), ('query', 0, 1089 - 4 - 76, 'R1'), ('query', 0, 1090 - 4 - 76, 'R1'),
    ('host', 0, 1088 - 8, 'R1'), ('host', 0, 1089 - 8, 'R1'), ('host', 0, 1104 - 8, 'R2'), ('host', 0, 1004 - 8, 'R2'),
    ('window', 0, 1008 - 1 - 105, 'R2'), ('window', 0, 1008 - 105, 'R2'), ('window', 1, 1087 - 105, 'R2'),
    ('replay', 0, 2079 - 105, 'R3'), ('link', 0, 2080 + 5 + 79 + 5, 'R4'),
    ('tp_merge', 0, 3060 + 2 - 40 - 3 - 8, 'R5'), ('tp_merge', 0, 3060 + 2 - 40 - 3 + 8, 'R5')])
def test_one_word_in_the_forbidden_slot(group, i, to, rule):
    n, r = rules(move(cal(), 's_0N', group, i, to))
    assert n and r == [rule]


@pytest.mark.parametrize('group,i,to', [
    ('host', 0, 1090 - 8), ('host', 0, 1103 - 8), ('host', 0, 1188 - 8), ('host', 0, 1003 - 8), ('window', 0, 1008 - 2 - 105), ('window', 1, 1088 - 105), ('link', 0, 2080 + 5 + 80 + 5),
    ('tp_merge', 0, 3060 + 2 - 40 - 3 + 9)])
def test_the_slot_beside_it_holds(group, i, to):
    assert rules(move(cal(), 's_0N', group, i, to)) == (0, [])


def rung(c, unit, group, i, to):
    c = copy.deepcopy(c)
    c[unit][group][i]['at'] = to
    return c


def test_seqhost_rung():
    assert rules(move(cal(), None, 'vi_s', 0, 4839)) == (1, ['R6'])      # 4839 + 161 + 7 = 5000 + 7
    assert rules(move(cal(), None, 'vi_n', 0, 5906)) == (1, ['R6'])      # 5906 + 95 + 7 = 6000 + 8
    assert rules(cal(), plan(xtier__bk_sel__seqhost=162)) == (1, ['R6'])
    assert rules(cal(), plan(xtier__s_4N_C__seqhost=96)) == (1, ['R6'])
    assert rules(move(cal(), None, 'vi_s', 0, 4842)) == (0, [])          # the old constant (4 edges, unit without its two hops) stopped here


@pytest.mark.parametrize('unit,group,i,to,rule', [
    ('bk_sel', 'vi_n', 0, 7000 - 159, 'R7'), ('bk_sel', 'vi_n', 1, 7039 - 159, 'R7'),
    ('eng', 'vi_s', 0, 7997 - 95, 'R8'), ('eng', 'vi_s', 1, 8095 - 95, 'R8'), ('eng', 'vi_n', 0, 8000 - 136, 'R8'), ('eng', 'vi_n', 0, 8095 - 136, 'R8'),
    ('gunit', 'vi_s', 0, 9000 - 116, 'R9'), ('gunit', 'vi_n', 0, 9100 - 51, 'R9')])
def test_passing_word_in_an_own_slot(unit, group, i, to, rule):
    """the first and the last own slot; the good calendar has the words directly beside them"""
    assert rules(cal()) == (0, []) and rules(rung(cal(), unit, group, i, to)) == (1, [rule])


@pytest.mark.parametrize('name,by,rule', [
    ('xtier__seqhost__bk_sel', 1, 'R7'), ('xtier__s_6S_C__eng', 1, 'R8'), ('xtier__s_6N_C__eng', 1, 'R8'), ('xtier__s_3S_C__gunit', -1, 'R9'),
    ('xtier__s_3N_C__gunit', 1, 'R9')])
def test_lane_length_comes_from_the_plan(name, by, rule):
    n, r = rules(cal(), plan(**{name: LANES[name] + by}))
    assert n and r == [rule]


@pytest.mark.parametrize('unit,group', [(u, g) for u in C.RUNG for g in cal()[u]])
def test_missing_dates_of_a_unit_are_never_a_pass(unit, group):
    c = cal()
    del c[unit][group]
    r = C.check(plan(), c)
    assert r['result'] == 'INCOMPLETE' and any(x.startswith(f'{C.RUNG[unit][0]} {unit} ') and group in x for x in r['not_checked'])
    del c[unit]
    assert len([x for x in C.check(plan(), c)['not_checked'] if x.split()[1] == unit]) == len(C.RUNG[unit][2])


def test_wrong_group_name_stops():
    with pytest.raises(C.Bad, match='bk_sel: unknown groups'):
        C.check(plan(), dict(cal(), bk_sel=dict(south=[], vi_s=[])))


def test_transit_agrees_with_the_compiler():
    """the same numbers stand in the compiler and in the norm report: they must not run apart"""
    here = Path(__file__).resolve().parent
    n = dict(re.findall(r'u_(\w+)=(\d+)', re.search(r'bridges = dict\((.*?)\)', (here / 'norm_q_report.py').read_text())[1]))
    assert {k: int(n[k]) for k in C.RUNG} == {k: v[1] for k, v in C.RUNG.items()}
    d = (here.parent / 'dv_layer_compile.py').read_text()
    assert int(re.search(r'^BKSEL_TRANSIT = (\d+)', d, re.M)[1]) == C.RUNG['bk_sel'][1]
    seq = {k: int(v) for k, v in re.findall(r'(\w+)=(\d+)', re.search(r'^SEQ = dict\((.*?)\)', d, re.M)[1])}
    assert C.RUNG['seqhost'][2][0][1] == seq['v_cmd_to_vo'] and C.RUNG['seqhost'][2][1][1] == seq['v_cmd_to_vo'] + seq['vo_s_land']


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
    for name, p, code, result in (('whole', plan(), 3, 'INCOMPLETE'), ('torn', plan(kd_s_0N=7), 1, 'FAIL')):
        (tmp_path / 'p').write_text(json.dumps(p))
        (tmp_path / 'c').write_text(json.dumps(cal()))
        assert C.main([str(tmp_path / 'p'), str(tmp_path / 'c'), '--out', str(tmp_path / name)]) == code
        assert json.loads((tmp_path / name).read_text())['result'] == result


def dated(**over):
    c = cal()
    c['ring_dates'] = dict(adapter='die 3', receiver_clock_identity='ck_K die 3', complete=[900, 5000])
    for k, v in over.items():
        (c['ring_dates'] if k in c['ring_dates'] else c['endpoints']['s_0N'])[k] = v
    return c


def dates(c):
    return C.ring_dates(c, 'sha')['adapters']['die 3']


def test_ring_dates_at_the_merge():
    f = C.ring_dates(dated(), 'sha')
    assert (f['schema'], f['point'], f['physical_plan_fingerprint']) == ('opentallas.s81.ring_output_dates.v1', 'merge_input', 'sha')
    d = f['adapters']['die 3']
    assert d['known'] == [900, 5000] and d['receiver_clock_identity'] == 'ck_K die 3'
    assert d['intervals'] == [[t] * 2 for t in [*range(1000, 1080), *range(1100, 1180)]]      # ring words only, no host, tree or query word
    assert len(d['sources']) == 160 and d['sources'][80] == 'word 1100'


def test_ring_dates_of_words_that_can_move_and_of_a_repeating_calendar():
    c = dated(ring=[w(1000, early=2, late=5)], complete=[900, 1500])
    assert dates(c)['intervals'] == [[998, 1005]] and dates(c)['known'] == [905, 1498]              # the known range shrinks by the movement
    for complete, want in (([0, 700], [100, 400, 700]), ([90, 420], [100, 400]), ([1300, 1300], [1300]), ([2201, 2399], [])):
        got = dates(dict(dated(ring=[w(1000)], complete=complete), period=300))
        assert [a for a, _ in got['intervals']] == want
    assert dates(dated(ring=[]))['intervals'] == []                                                  # stated: no ring words at all


def test_ring_dates_need_every_statement():
    for change in (lambda c: c.pop('ring_dates'), lambda c: c['ring_dates'].pop('complete'), lambda c: c['ring_dates'].update(complete=[5, 4]),
                   lambda c: c['ring_dates'].update(adapter=''), lambda c: c['ring_dates'].update(receiver_clock_identity=None),
                   lambda c: c['endpoints']['s_0N'].pop('ring'), lambda c: c['endpoints'].pop('s_0N')):
        c = dated()
        change(c)
        with pytest.raises(C.Bad):
            C.ring_dates(c, 'sha')


def test_no_ring_dates_from_a_calendar_that_breaks_a_rule(tmp_path):
    (tmp_path / 'p').write_text(json.dumps(plan()))
    for name, c, code in (('good', dated(), 3), ('bad', move(dated(), 's_0N', 'tree', 0, 1089 - 3 - 112), 1), ('silent', cal(), 2)):
        (tmp_path / 'c').write_text(json.dumps(c))
        assert C.main([str(tmp_path / 'p'), str(tmp_path / 'c'), '--ring-dates', str(tmp_path / name)]) == code
        assert (tmp_path / name).exists() is (code == 3)
    f = json.loads((tmp_path / 'good').read_text())
    assert f['physical_plan_fingerprint'] == C.hashlib.sha256((tmp_path / 'p').read_bytes()).hexdigest()
    assert f['order_check']['result'] == 'INCOMPLETE'                                                # says which rules were not checked


def test_missing_host_words_are_a_gap():
    c = cal()
    del c['endpoints']['s_0N']['host']
    r = C.check(plan(), c)
    assert {'R1 s_0N ring/host', 'R1 s_0N host/tree', 'R1 s_0N host/query', 'R2 s_0N host'} <= set(r['not_checked'])


def test_host_words_only_at_s_0N():
    p = plan(kd_s_7N=8, lepf__s_7N_C__s_7N_LP=8, unit__seqhost__s_7N_LP=105, tp__bk_sel__s_7N_LP=40)
    c = cal()
    c['endpoints']['s_7N'] = dict(ring=[w(1000)], host=[])
    assert C.check(p, c)['findings'] == 0
    c['endpoints']['s_7N']['host'] = [w(1)]
    with pytest.raises(C.Bad, match='s_7N has no host input'):
        C.check(p, c)


@pytest.mark.parametrize('group,at', [('ring', 1000), ('window', 1008 - 4 - 105)])
@pytest.mark.parametrize('side', ['early', 'late'])
def test_a_word_that_can_move_is_refused_beside_a_window(group, at, side):
    c = move(cal(), 's_0N', group, 0, at)
    assert rules(c) == (0, [])
    c['endpoints']['s_0N'][group][0][side] = 3
    with pytest.raises(C.Bad, match='R2 needs fixed dates'):
        C.check(plan(), c)
    c['endpoints']['s_0N']['window'] = []                                                            # no window: nothing to judge
    C.check(plan(), c)


def test_host_word_after_a_window_that_never_fills():
    c = cal()
    c['endpoints']['s_0N']['ring'][1]['count'] = 79                                                  # the second window stays open
    what = [b['what'] for b in C.check(plan(), c)['first']]
    assert what == ['window gets 79 of 80 ring words', 'host word in an open tag window']


@pytest.mark.parametrize('group', ['tree', 'query'])
def test_host_word_meets_a_tree_or_query_word(group):
    c = cal()
    e = C.check(plan(), c)                                                                           # slots 1090 and 1091 are taken
    assert e['findings'] == 0
    assert rules(move(c, 's_0N', 'host', 0, dict(tree=1088, query=1089)[group] - 8)) == (1, ['R1'])


def test_host_word_on_the_last_word_of_a_window():
    assert rules(move(cal(), 's_0N', 'host', 0, 1187 - 8)) == (2, ['R1', 'R2'])


@pytest.mark.parametrize('at,k,want', [
    (1003, dict(), []), (1003, dict(late=1), ['R2']), (1000, dict(late=3), []), (1000, dict(late=4), ['R2']),      # window opens at 1004
    (1188, dict(), []), (1188, dict(early=1), ['R1', 'R2']), (1198, dict(early=10, late=50), []),                # its last word is at 1187
    (1091, dict(early=2), []), (1091, dict(early=3), ['R1'])])                                                   # tree word in slot 1090
def test_the_whole_range_of_a_host_word_counts(at, k, want):
    c = move(cal(), 's_0N', 'host', 0, at - 8)
    c['endpoints']['s_0N']['host'][0].update(k)
    c['endpoints']['s_0N']['query'] = []
    assert rules(c)[1] == want


def test_host_range_that_covers_a_whole_window():
    ring, wins = C.words([w(10, count=80)], 'ring'), C.words([w(6)], 'window')
    hit = C.host_in_window(ring, C.words([w(0, late=200)], 'host'), wins, 80)
    assert [h['edge'] for h in hit] == [6]
    assert C.host_in_window(ring, C.words([w(0, late=5), w(90, late=200)], 'host'), wins, 80) == []


SLICES = [f'u_s_{n}{t}' for t in 'NS' for n in range(8)]


def leaf_case(own=(1, 1, 0, 1, 1), vni=0):
    """plan, traced report and top of 16 slices; own = registers of the slice on the way back that are in no lane"""
    lanes, leaves, top = dict(LANES), [], ''
    for i, s in enumerate(SLICES):
        for k in range(5):
            dn, up = 11 + k + i % 3, 9 + 2 * k
            lanes.update({f'dn_{s[2:]}_L{k}': dn, f'up_{s[2:]}_L{k}': up})
            leaves.append(dict(slice=s, sid=i, leaf=k, command_lane=f'dn_{s[2:]}_L{k}', partial_lane=f'up_{s[2:]}_L{k}', pdsk_edges=4 - k,
                               xr_command_to_leaf_boundary_edges=dn, local_command_edges=0,
                               vn_b_partial_to_xr_input_edges=up + own[k], local_partial_edges=own[k]))
        top += f"  ot_slice #(.X(1), .LF_CS_VNI_D(20'h{vni:05x})) {s} (.clk(clk));\n"
    top = top.encode()
    p = dict(latency=dict(lanes={k: dict(cycles=v) for k, v in lanes.items()}))
    return p, dict(schema='opentallas.s81.emitted_leaf_boundary_routes.v1', verdict='PASS_SELECTED_BOUNDARY_WIRING',
                   source_top_sha256=C.hashlib.sha256(top).hexdigest(), leaves=leaves), top


def sums(own=(1, 1, 0, 1, 1), vni=0):
    """issue dates that meet, calculated here by hand from the numbers of leaf_case"""
    out = []
    for i, s in enumerate(SLICES):
        e = [11 + k + i % 3 + 9 + 2 * k + own[k] for k in range(5)]
        n = [e[k] + 4 - k + (vni >> 4 * k & 15) for k in range(5)]
        out += [dict(slice=s, op=op, issue=[500 + max(x) - y for y in x], source=op) for op, x in (('engram', e), ('norm', n))]
    return out


def r10(rows, case):
    r = C.check(case[0], dict(cal(), leaf_sums=rows), C.leaf_ways(*case))
    return [b for b in r['first'] if b['rule'] == 'R10'], [x for x in r['not_checked'] if x.startswith('R10')]


def test_leaf_sums_meet_with_the_registers_of_the_netlist():
    assert r10(sums(), leaf_case()) == ([], [])
    assert r10(sums(vni=0x20103), leaf_case(vni=0x20103)) == ([], [])


@pytest.mark.parametrize('own', [(0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (1, 1, 0, 2, 1)])
def test_leaf_sums_dated_from_other_registers_fail(own):
    """dates from the plan's lanes alone, one register for every leaf, one relay row more: each is an edge off at some leaf"""
    hits, _ = r10(sums(own), leaf_case())
    assert hits
    assert {h['source'] for h in hits} == {'engram', 'norm'}


def test_a_leaf_with_stations_inside_moves_only_the_norm():
    hits, _ = r10(sums(), leaf_case(vni=0x00010))
    assert {h['source'] for h in hits} == {'norm'} and len(hits) == 16


def test_slices_without_a_sum_or_a_route_are_named():
    rows, case = sums(), leaf_case()
    assert r10(rows[1:], case)[1] == ['R10 u_s_0N engram']
    case[1]['leaves'] = case[1]['leaves'][:20]
    assert r10(rows[:8], case)[1] == ['R10 12 slices without leaf routes']
    with pytest.raises(C.Bad, match='not in the leaf routes'):
        r10(rows, case)
    r = C.check(case[0], dict(cal(), leaf_sums=rows))
    assert 'R10 leaf sums: no leaf routes of the bound netlist' in r['not_checked'] and r['result'] == 'INCOMPLETE'


@pytest.mark.parametrize('change,match', [
    (lambda c: c[1].update(derived_from_plan_offsets={}), 'calculated from a table'),
    (lambda c: c[1].update(source_top_sha256='0'), 'not made from this bound top'),
    (lambda c: c[1].update(verdict='FAIL'), 'emitted_leaf_routes'),
    (lambda c: c[0]['latency']['lanes']['up_s_3S_L2'].update(cycles=40), 'up_s_3S_L2 has 13 edges in the report and 40 in the plan'),
    (lambda c: c[0]['latency']['lanes']['dn_s_0N_L0'].update(cycles=12), 'dn_s_0N_L0'),
    (lambda c: c[1]['leaves'].pop(), 'has leaves'), (lambda c: c[1]['leaves'].append(c[1]['leaves'][0]), 'twice')])
def test_routes_that_do_not_fit_stop(change, match):
    case = leaf_case()
    change(case)
    with pytest.raises(C.Bad, match=match):
        C.leaf_ways(*case)


def test_null_is_not_an_empty_group():
    c = cal()
    c['endpoints']['s_0N']['host'] = None
    with pytest.raises(C.Bad, match='s_0N.host is null'):
        C.check(plan(), c)
    with pytest.raises(C.Bad, match='leaf_sums is null'):
        r10(None, leaf_case())


def test_leaf_routes_from_the_command_line(tmp_path):
    p, routes, top = leaf_case()
    for name, text in (('p', json.dumps(p)), ('r', json.dumps(routes)), ('t', top.decode()), ('c', json.dumps(dict(cal(), leaf_sums=sums()))),
                       ('w', json.dumps(dict(cal(), leaf_sums=sums((0,) * 5))))):
        (tmp_path / name).write_text(text)
    more = ['--leaf-routes', str(tmp_path / 'r'), '--bound-top', str(tmp_path / 't'), '--out', str(tmp_path / 'o')]
    assert C.main([str(tmp_path / 'p'), str(tmp_path / 'c')] + more) == 3                   # the other three end slices are not given
    out = json.loads((tmp_path / 'o').read_text())
    assert 'R10 leaf sums of 16 slices' in out['checked'] and out['leaf_routes_sha256']
    assert C.main([str(tmp_path / 'p'), str(tmp_path / 'w')] + more) == 1
    with pytest.raises(SystemExit):
        C.main([str(tmp_path / 'p'), str(tmp_path / 'c')] + more[:2])


def test_only_a_complete_calendar_ends_with_0(tmp_path, monkeypatch):
    (tmp_path / 'p').write_text(json.dumps(plan()))
    (tmp_path / 'c').write_text(json.dumps(cal()))
    real = C.check
    for result, code in (('PASS', 0), ('INCOMPLETE', 3), ('FAIL', 1)):
        monkeypatch.setattr(C, 'check', lambda *a, result=result: dict(real(*a), result=result))
        assert C.main([str(tmp_path / 'p'), str(tmp_path / 'c')]) == code
