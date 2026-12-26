"""Host words pass a die only while no job runs there (host_order.py)."""
import copy
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import host_order as O  # noqa: E402

NEAR = ['host_order_body_4_after_its_header_not_simulated_at_seqhost', 'host_order_no_stop_of_loading_on_a_fault']
ALWAYS = [*NEAR, 'host_order_frame_gap_after_more_than_one_hop_not_measured']


def job(stage, t_load, t_words, t_ks, user=0, pos=0, rank=0, done=()):
    return dict(stage=f'S{stage:03d}', user=user, position_index=pos, context=dict(rank=rank), load_head_edges=[t_load, t_load + 4, t_load + 40],
                host_slots=[dict(head_header_edge=t_words + 16 * k, head_body_edge=t_words + 16 * k + 4) for k in range(2)],
                ks_slots=dict(head_edge=t_ks, sent='behind_last_host_word'), after_results=[list(d) for d in done])


def good():
    """three dies: record sets nearest first, job words, then KS farthest first; a second job after the RESULT of the first"""
    first = [job(s, 100 + 100 * s, 1000 + 100 * s, 2000 - 20 * s) for s in range(3)]
    return first + [job(s, 9000 + 100 * s, 10000 + 100 * s, 11000 - 20 * s, pos=1, done=[(0, 0)]) for s in range(3)]


def causes(jobs, **k):
    return [g['cause'] for g in O.check(jobs, **k)]


def stops(jobs, text, **k):
    with pytest.raises(ValueError, match='HOST_ORDER: .*' + text):
        O.check(jobs, **k)


def test_good_order_leaves_only_the_frame_gap():
    assert causes(good()) == [*ALWAYS] and O.check([]) == []


@pytest.mark.parametrize('far', [1, 2])
def test_near_die_started_first_stops(far):
    """rule 2: the KS for the far die would pass a die that already runs"""
    j = good()[:3]
    j[0]['ks_slots']['head_edge'], j[far]['ks_slots']['head_edge'] = j[far]['ks_slots']['head_edge'], j[0]['ks_slots']['head_edge']
    stops(j, r'passes S00\d while user 0 position 0 runs there')


@pytest.mark.parametrize('frame', range(8))
def test_any_single_frame_past_a_running_die_stops(frame):
    """rule 1: only one frame of the far load is late, all other dates stay"""
    j = [job(0, 100, 1000, 2000), job(1, 300, 1200, 1900)]
    edges = [300, 304, 340, 1200, 1204, 1216, 1220, 1900]
    j[0]['ks_slots']['head_edge'] = edges[frame] - 1 if frame > 3 else 1199
    if frame <= 3:                                          # near job started before its words are sent again: whole far load comes later
        j[0] = job(0, 100, 150, 299)
        j[0]['host_slots'] = j[0]['host_slots'][:1]
    else:
        j[0]['host_slots'] = [dict(head_header_edge=1000, head_body_edge=1004)]
    stops(j, 'passes S000 while user 0 position 0 runs there')


def test_second_job_without_the_result_of_the_first_stops():
    j = good()
    for b in j[3:]:
        b['after_results'] = []
    stops(j, 'passes S000 while user 0 position 0 runs there')


def test_job_of_another_user_on_a_passed_die_counts():
    """rule 1 for every user: the waited RESULT is the one of user 0, user 1 still runs"""
    j = good()[:3] + [job(s, 3000 + 100 * s, 4000 + 100 * s, 5000 - 20 * s, user=1, done=[(0, 0)]) for s in range(3)]
    assert causes(j) == [*ALWAYS]
    late = [job(s, 9000 + 100 * s, 10000 + 100 * s, 11000 - 20 * s, pos=1, done=[(0, 0)]) for s in range(3)]
    stops(j + late, 'while user 1 position 0 runs there')
    for b in late:
        b['after_results'].append([1, 0])
    assert causes(j + late) == [*ALWAYS]


def test_end_not_stated_stops():
    """rule 3"""
    j = good()
    for b in j[3:]:
        del b['after_results']
    stops(j, 'passes S000 while user 0 position 0 runs there, no after_results stated')


def test_result_that_cannot_have_come_stops():
    j = good()
    j[1]['after_results'] = [[0, 0]]
    stops(j, 'waits for the RESULT of user 0 position 0, which jobs')
    j = good()
    j[4]['after_results'] = [[0, 0], [7, 0]]
    stops(j, 'waits for the RESULT of user 7 position 0, which nothing starts')
    j = good() + [job(0, 20000, 21000, 22000)]              # the same position is started once more, later
    stops(j, r'which jobs \[6\] start only later')


def test_statement_that_comes_after_the_frame_does_not_help():
    """the LOAD for S001 passes at 3000, the first job that waited for the RESULT starts at 3500"""
    j = good()[:3] + [job(1, 3000, 4000, 5000, pos=1), job(0, 3500, 3600, 5100, pos=1, done=[(0, 0)])]
    del j[3]['after_results']
    stops(j, 'passes S000 .* no after_results stated')
    j[4] = job(0, 2900, 3600, 5100, pos=1, done=[(0, 0)])
    j[4]['load_head_edges'] = [2900, 2904, 2984]
    assert causes(j) == [*ALWAYS]


def test_edges_of_two_ranks_are_not_compared():
    """each rank has its own head die and clock"""
    j = good()[:3] + [job(s, 101 + 100 * s, 1001 + 100 * s, 1501 - 20 * s, rank=1) for s in range(3)]
    assert causes(j) == [*ALWAYS]                 # rank 1 runs earlier by the numbers, no matter for rank 0
    assert causes(good() + [job(0, 9500, 9600, 9700, rank=1)]) == [*ALWAYS]  # position 0 on rank 1 has the later number
    j += [job(0, 9000, 9100, 9200, pos=1, rank=1, done=[(0, 0)]), job(1, 9500, 9600, 9700, pos=1)]
    del j[-1]['after_results']                              # a RESULT awaited on rank 1 states nothing for rank 0
    stops(j, 'passes S000 .* no after_results stated')


def test_die_without_its_record_set_passes_nothing():
    """rule 4"""
    j = good()[:3]
    j[2] = job(2, 220, 1200, 1960)                          # LOAD for S002 before the COMMIT of S001 (240)
    stops(j, 'before S001 has its first record set')
    j[2] = job(2, 256, 1200, 1960)
    assert causes(j) == [*ALWAYS]


def test_split_position_has_one_result_for_all_parts():
    """S000 runs position 0 in two native jobs"""
    j = good()
    j.insert(3, job(0, 2100, 2200, 2300))
    assert causes(j) == ALWAYS
    for b in j[4:]:
        b['after_results'] = []
    stops(j, 'passes S000 while user 0 position 0 runs there')


def test_ranks_have_their_own_stream():
    j = good()[:3] + [job(s, 100 + 100 * s, 1000 + 100 * s, 2000 - 20 * s, rank=1) for s in range(3)]
    assert causes(j) == [*ALWAYS]
    j[4]['context']['rank'] = 0
    stops(j, 'both send at edge')


def test_second_copy_is_not_on_the_way():
    """copy B of S001 runs: a frame for S002 does not pass it, but copy A has to be booked"""
    j = good()[:3]
    j[1] = job(1, 200, 1100, 1500)
    stops(j, 'passes S001')
    c = causes(j, copy_of=lambda user, stage: 'B' if stage == 'S001' else 'A')
    assert c == [*ALWAYS, 'host_order_passed_die_not_booked']


@pytest.mark.parametrize('change,cause', [
    (lambda b: b.pop('load_head_edges'), 'host_order_head_edges_missing'), (lambda b: b['load_head_edges'].pop(), 'host_order_head_edges_missing'),
    (lambda b: b['ks_slots'].pop('head_edge'), 'host_order_head_edges_missing'), (lambda b: b['host_slots'][1].pop('head_body_edge'), 'host_order_head_edges_missing'),
    (lambda b: b.update(stage='X'), 'host_order_stage_unknown')])
def test_missing_statement_is_a_gap(change, cause):
    j = good()
    change(j[1])
    assert causes(j) == [*ALWAYS, cause]


def test_die_on_the_way_without_a_booking_is_a_gap():
    j = good()
    g = O.check([j[0], j[2]])
    assert g[3:] == [dict(cause='host_order_passed_die_not_booked', job=1, stages=[1], count=1)]


@pytest.mark.parametrize('change,text', [
    (lambda b: b['load_head_edges'].reverse(), 'do not leave the head in the order'), (lambda b: b['ks_slots'].update(head_edge=1105), 'do not leave the head in the order'),
    (lambda b: b.update(after_results=[0, 0]), 'is no list'), (lambda b: b.update(after_results=[[0]]), 'is no list')])
def test_wrong_statement_stops(change, text):
    j = good()
    change(j[1])
    stops(j, text)


# ---- rules 5 and 6: one frame every 16 clocks, KS behind the last host word
def test_frames_16_clocks_apart():
    j = [job(0, 100, 1000, 1032)]                           # KS 16 after the last header
    assert causes(j) == NEAR
    j[0]['ks_slots']['head_edge'] = 1031
    stops(j, 'leave the head at 1016 and 1031, less than 16 clocks apart')


@pytest.mark.parametrize('change', [lambda b: b['load_head_edges'].__setitem__(2, 115), lambda b: b['host_slots'][0].update(head_header_edge=155, head_body_edge=159),
                                    lambda b: b['host_slots'][1].update(head_header_edge=1015, head_body_edge=1019)])
def test_15_clocks_stop(change):
    j = [job(0, 100, 1000, 2000)]
    change(j[0])
    stops(j, 'less than 16 clocks apart')


def test_frames_of_two_jobs_16_clocks_apart():
    j = good()[:3]
    assert causes(j[:1] + [job(0, 2016, 3000, 4000, pos=1, done=[(0, 0)])]) == NEAR
    stops(j[:1] + [job(0, 2015, 3000, 4000, pos=1, done=[(0, 0)])], 'frames of job 0 and 1 leave the head at 2000 and 2015')


@pytest.mark.parametrize('body', [3, 5, 8])
def test_body_not_4_clocks_after_its_header_stops(body):
    j = good()
    j[1]['host_slots'][0]['head_body_edge'] = j[1]['host_slots'][0]['head_header_edge'] + body
    stops(j, 'does not leave the head 4 clocks after')
    j = good()
    j[1]['load_head_edges'][1] = j[1]['load_head_edges'][0] + body
    stops(j, 'does not leave the head 4 clocks after')


def test_ks_before_the_last_host_word_stops():
    j = [job(0, 100, 1000, 1010)]
    stops(j, 'do not leave the head in the order')


@pytest.mark.parametrize('sent', [None, True, 'at_receiver_edge'])
def test_ks_given_as_a_clock_only_stops(sent):
    j = good()
    j[2]['ks_slots'].update(receiver_edge=5, sent=sent)
    stops(j, 'job 2 does not state that the host sends KS behind the last host word')
    del j[2]['ks_slots']['sent'], j[2]['ks_slots']['head_edge']
    stops(j, 'job 2 does not state that the host sends KS behind the last host word')


@pytest.mark.parametrize('stated', [True, False])
def test_word_that_arrives_a_clock_late_and_meets_a_ring_word(stated):
    """the ring word of S000 leaves one clock after the last frame for S001 as booked: no date collides, the programme stops all the same"""
    booked = good()[:2]
    assert causes(booked) == ALWAYS                         # S001 first: nothing passes S000 after its KS
    booked[0]['ks_slots']['head_edge'] = 1500               # S000 runs while KS for S001 (head edge 1980) passes it
    ring, late = 1981, 1
    passing = booked[1]['ks_slots']['head_edge']
    assert passing != ring and passing + late == ring
    if not stated:
        del booked[1]['after_results']
    stops(booked, 'passes S000 while user 0 position 0 runs there')


def test_input_is_not_changed():
    j = good()
    k = copy.deepcopy(j)
    O.check(j)
    assert j == k
