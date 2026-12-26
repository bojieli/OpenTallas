"""User-tag windows: every programme that u_lep would tag wrongly has to stop in the compiler, above all the ones the RTL cannot see."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import pipeline_boot as PB  # noqa: E402
from layer_prog import tag_window as TW  # noqa: E402

DEPTH = dict(mu_c=54, ring_in=5, ring_in_top=5, ring_out=5, mu_rt=57)
NB = 80


def bind(**over):
    rows = [dict(lane=ln, bound_stages=DEPTH[r], plan_cycles=DEPTH[r]) for ep in TW.ENDS for r, ln in TW.end_lanes(ep).items()]
    for r in rows:
        if r['lane'] in over:
            r['bound_stages'] = r['plan_cycles'] = over[r['lane']]
    return dict(buses=rows)


def book(kind='XB', gap=8, jitter=6, late=0, users=(3, 4, 5)):
    """back-to-back messages of NB beats, `gap` idle cycles between them; every command at its latest date (+ late)"""
    cmds, groups, at = [], [], 1000
    for u in users:
        groups.append(dict(user=u, position=7, kind=kind, tagged=True, beats=NB, first_edge=at, last_edge=at + NB - 1,
                           jitter=jitter, jitter_source='test value'))
        cmds.append(dict(user=u, position=7, pin_visible_after_edge=at + DEPTH['ring_in'] - 1 - DEPTH['mu_c'] + late))
        at += NB + gap
    return dict(schema=TW.SCHEMA, endpoint='0N', window_beats=NB, commands=cmds, groups=groups)


def causes(b, lanes=None, events=None):
    return [p['cause'] for p in TW.check(lanes or TW.load(bind()), b, events)]


@pytest.mark.parametrize('kind', ['XB', 'XQ'])
def test_good_programme_passes_and_tags_right(kind):
    b, L = book(kind), TW.load(bind())
    assert TW.check(L, b) == []
    out, te = TW.rtl_model(L, b)
    assert len(out) == 3 * NB and all(u == t for u, t in out) and not te


@pytest.mark.parametrize('kind', ['XB', 'XQ'])
@pytest.mark.parametrize('k', [1, 2, 3, 40])
def test_all_commands_late_is_silent_in_rtl_and_stops_here(kind, k):
    b, L = book(kind, gap=0, jitter=0, late=k), TW.load(bind())
    out, te = TW.rtl_model(L, b)
    assert not te and sum(t is None for _, t in out) == k and sum(t not in (None, u) for u, t in out) == 2 * k
    p = TW.check(L, b)
    assert [x['cause'] for x in p].count('tag_window_opens_after_the_first_beat') == 3
    assert all(x['missing_cycles'] == k for x in p)


@pytest.mark.parametrize('d', [1, 2, 3])
@pytest.mark.parametrize('lane', ['unit__seqhost__s_0N_LP', 'kd'])
def test_lane_change_with_the_old_programme_stops(lane, d):
    b = book()
    if lane == 'kd':                                             # beats later: the window opens on the previous user's delayed beats
        b['commands'] = [dict(c, pin_visible_after_edge=c['pin_visible_after_edge'] - (2 if i else 0)) for i, c in enumerate(b['commands'])]
        over = {'kd_s_0N': DEPTH['ring_in'] + d, 'lepf__s_0N_C__s_0N_LP': DEPTH['ring_in'] + d}
        want = 'tag_window_opens_while_other_beats_arrive'
    else:
        over, want = {lane: DEPTH['mu_c'] + d}, 'tag_window_opens_after_the_first_beat'
    assert causes(b) == []
    p = TW.check(TW.load(bind(**over)), b)
    assert p and {x['cause'] for x in p} == {want} and {x['missing_cycles'] for x in p} == {d}


def test_both_limits():
    L = TW.load(bind())
    for shift, ok in ((0, True), (-1, True), (-2, True), (-3, False), (1, False)):    # gap 8, variation 6: three dates
        b = book()
        b['commands'][1]['pin_visible_after_edge'] += shift
        assert (TW.check(L, b) == []) is ok, shift


@pytest.mark.parametrize('kind', ['XB', 'XQ', 'other'])
def test_foreign_beat_in_or_before_the_window_stops(kind):
    for at in (1000 - 1, 1000 + 20, 1000 + NB):                              # just before, inside, within the variation after it
        b = book()
        b['groups'].append(dict(user=9, position=0, kind=kind, tagged=False, beats=1, first_edge=at, last_edge=at, jitter=6,
                                jitter_source='test value'))
        assert 'tag_window_gap_smaller_than_arrival_variation' in causes(b)
    b = book()
    b['groups'].append(dict(user=9, position=0, kind=kind, tagged=False, beats=1, first_edge=900, last_edge=900, jitter=6,
                            jitter_source='test value'))
    assert causes(b) == []


@pytest.mark.parametrize('gap,jitter,missing', [(6, 6, None), (5, 6, 1), (0, 6, 6), (0, 0, None)])
def test_gap_against_arrival_variation(gap, jitter, missing):
    b = book(gap=gap, jitter=jitter)
    p = [x for x in TW.check(TW.load(bind()), b) if x['cause'] == 'tag_window_gap_smaller_than_arrival_variation']
    assert [x['missing_cycles'] for x in p] == ([] if missing is None else [missing] * 2)
    if missing is None:
        assert causes(b) == []


def test_window_book_must_match_programme_and_users():
    ev = [dict(pin_visible_after_edge=c['pin_visible_after_edge'], user=c['user'], position=c['position']) for c in book()['commands']]
    assert causes(book(), events=ev) == []
    assert causes(book(), events=ev[:2]) == ['tag_window_commands_are_not_the_programme_events']
    b = book()
    b['commands'][0]['user'], b['commands'][1]['user'] = 4, 3
    assert causes(b).count('tag_window_opens_for_another_user') == 2
    b = book()
    b['groups'][0]['beats'] -= 1
    assert 'tag_window_beat_count' in causes(b)
    b = book()
    del b['commands'][2]
    assert 'tag_window_command_count' in causes(b)


def test_no_defaults():
    for k in ('jitter', 'jitter_source', 'first_edge', 'last_edge', 'beats', 'tagged', 'kind', 'user', 'position'):
        b = book()
        del b['groups'][1][k]
        with pytest.raises(ValueError):
            causes(b)
    for g in (dict(kind='other'), dict(last_edge=book()['groups'][1]['first_edge'] + NB - 2)):
        b = book()
        b['groups'][1].update(g)
        with pytest.raises(ValueError):
            causes(b)
    for k in ('schema', 'window_beats', 'endpoint'):
        b = book()
        del b[k]
        with pytest.raises(ValueError):
            causes(b)
    with pytest.raises(ValueError):
        causes(dict(book(), groups=[], commands=[]))


@pytest.mark.parametrize('ep', TW.ENDS)
def test_lanes_fail_closed(ep):
    assert TW.load(bind())[ep]['ring_in'] == 5
    for role, lane in TW.end_lanes(ep).items():
        b = bind()
        b['buses'] = [r for r in b['buses'] if r['lane'] != lane]
        with pytest.raises(ValueError, match=lane):
            TW.load(b)
        for f, v in (('bound_stages', None), ('bound_stages', 99), ('plan_cycles', None)):
            b = copy.deepcopy(bind())
            next(r for r in b['buses'] if r['lane'] == lane)[f] = v
            with pytest.raises(ValueError, match=lane):
                TW.load(b)
    with pytest.raises(ValueError, match=f's_{ep}: the ring word is torn.*1 missing on kd'):       # 5 and 6 stages
        TW.load(bind(**{f'lepf__s_{ep}_C__s_{ep}_LP': 6}))
    with pytest.raises(ValueError, match='1 missing on lepf'):
        TW.load(bind(**{f'kd_s_{ep}': 6}))


def test_boot_compiler_resource(tmp_path):
    (tmp_path / 'b.json').write_text(json.dumps(bind()))
    res = ('S001', 'A', 0)
    ev = [dict(endpoint_name='s_0N', kind=0, user=c['user'], position=c['position'], pin_visible_after_edge=c['pin_visible_after_edge'])
          for c in book()['commands']]
    run = lambda bk, e=ev: [p['cause'] for p in TW.resource_problems(bk, tmp_path, res, e)]
    good = dict(native_mu_bind_latency='b.json', native_mu_tag_window_books=[dict(resource=list(res), ends=[book()])])
    assert run(good) == [] and run({}, []) == []
    assert run({}) == ['native_MU_tag_window_lanes_not_bound']
    assert run(dict(good, native_mu_tag_window_books=[dict(resource=list(res), ends=[book(), book()])])) == ['native_MU_tag_window_unqualified']
    early = [dict(e, pin_visible_after_edge=e['pin_visible_after_edge'] - 1) for e in ev]          # programme and book disagree
    assert run(good, early) == ['tag_window_commands_are_not_the_programme_events']
    idle = dict(book(), endpoint='7S')                                                     # a book for an end without a command
    assert run(dict(good, native_mu_tag_window_books=[dict(resource=list(res), ends=[book(), idle])])) == [
        'tag_window_commands_are_not_the_programme_events']
    assert run(dict(good, native_mu_tag_window_books=[])) == ['native_MU_tag_window_book_missing']
    assert run(good, ev + [dict(ev[0], endpoint_name='s_7S')]) == ['native_MU_tag_window_book_missing']
    (tmp_path / 'b.json').write_text(json.dumps(bind(lepf__s_0N_C__s_0N_LP=6)))
    assert run(good) == ['native_MU_tag_window_unqualified']
    # the call sites: both checks get the bound lanes
    src = Path(PB.__file__).read_text()
    assert 'consumer_problems(bookings,root,hwin,booking.get(\'native_hwin_consumer_book\'),resource)' in src
    assert 'gaps.extend(resource_problems(bookings,root,resource,' in src


def test_boot_compiler_consumer_dates_use_the_bound_lanes(tmp_path):
    from layer_prog import bound_ctl_lanes as BC
    rows = [dict(lane=k, bound_stages=54, plan_cycles=54) for k in BC.LANES]
    (tmp_path / 'b.json').write_text(json.dumps(dict(buses=rows)))
    ev = dict(event=0, kind=0, endpoint=2, endpoint_name='s_0N', pin_visible_after_edge=500)
    led = dict(events=[ev], clock_reset_identity='ck')
    bk = lambda n: dict(schema='opentallas.s81.native_hwin_consumer_booking.v1', clock_reset_identity='ck', resource=['r'],
                        events=[dict(ev, consumer_sampling_edge=500 + n, transport_edges=n, consumer_source='lep')])
    run = lambda b, n: [p['cause'] for p in PB.consumer_problems(b, tmp_path, led, bk(n), ('r',))]
    assert run(dict(native_mu_bind_latency='b.json'), 54) == []
    for n in (51, 53, 55):
        assert run(dict(native_mu_bind_latency='b.json'), n) == ['native_HWIN_consumer_transport_not_bound_depth']
    assert run({}, 54) == ['native_HWIN_consumer_lanes_not_bound']


def test_boot_compiler_marks_a_constant_calendar(tmp_path):
    cal = dict(pipeline_graph=dict(positions=6, stages=[]), checker=dict(result='PASS', source_sha256='x'), mode='mtp', job_contexts=1, slots=[])
    bk = dict(tp_ranks=[0, 1, 2, 3], jobs=[], reset_after_fault=dict(host_hold_clocks=64, root_counter_clocks=2047, clock_running=True))
    n = 0
    for c, want in ((cal, 1), (dict(cal, crossing_source='bound_lanes'), 0)):
        n += 1
        r = PB.compile_pipeline(c, bk, tmp_path, tmp_path / f'o{n}')
        assert [g['cause'] for g in r['gaps']].count('calendar_crossing_is_a_constant_not_countable') == want


def test_constant_crossing_calendar_is_marked():
    assert TW.calendar_countable(dict(crossing_source='bound_lanes')) == {}
    assert TW.calendar_countable({})['cause'] == 'calendar_crossing_is_a_constant_not_countable'
    import dv_layer_compile as D
    cal = dict(tables={'S000': dict(copies=1, users_per_copy=1, rows=[dict(user=0, copy='A', start=0)])}, pos=dict(stride=1), mode='ar',
               slots=[dict(user=0, slot=0)], period=1, slot=1, lemma=dict(brute_force=dict(result='PASS')))
    assert D.mu_slot_tables(cal, 'L0')['not_countable'] and not D.mu_slot_tables(dict(cal, crossing_source='bound_lanes'), 'L0')['not_countable']
