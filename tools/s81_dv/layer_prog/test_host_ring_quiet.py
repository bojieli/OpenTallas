"""Host words need a quiet ring at every die on the way (host_ring_quiet.py); each case is one deliberate change of a good book."""
import copy
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import host_ring_quiet as H  # noqa: E402

ROOT = HERE.parents[2]
N, B = 3, H.MARGIN_BEFORE


def good():
    """three host words, two dies on the way, each with its own counter"""
    route = [dict(adapter_id=f'd{d}', receiver_clock_identity=f'ck{d}') for d in (1, 2)]
    t = lambda d, k: dict(adapter_id=f'd{d}', receiver_header_edge=10000 * d + 100 + 16 * k, transit_body_edge=10000 * d + 104 + 16 * k)
    host = [dict(receiver_header_edge=5000 + 16 * k, receiver_body_capture_edge=5004 + 16 * k, transit=[t(1, k), t(2, k)]) for k in range(N)]
    ks = dict(receiver_edge=5000 + 16 * N, transit=[dict(receiver_header_edge=10000 * d + 100 + 16 * N) for d in (1, 2)])
    way = [dict(adapter_id=f'd{d}', first_frame_edge=10000 * d, last_frame_edge=10000 * d + 100 + 16 * N, frames=3 + 2 * N + 1) for d in (1, 2)]
    ring = {f'd{d}': dict(receiver_clock_identity=f'ck{d}', known=[0, 90000], intervals=[[10000 * d - B - 50, 10000 * d - B - 1],
            [10000 * d + 100 + 16 * N + 4, 10000 * d + 400]]) for d in (1, 2)}
    return (dict(selected_physical_plan_fingerprint='p', ring_output_dates=dict(schema=H.SCHEMA, physical_plan_fingerprint='p', point='merge_input', adapters=ring)),
            dict(transit_route=route, host_slots=host, ks_slots=ks, host_way=way, host_distance=3, stage='S002',
                 hbc_book=dict(local_status_sample=0, local_return_send=1, local_epoch_at_config_body_capture=1)))


FIXED = 'host_ring_link_delay_not_fixed'     # every load that passes a die has it, once


def check(b, j, copy='A'):
    """(gaps, record) without the fixed one"""
    gaps, rec = H.check(b, j, copy)
    fixed = [g for g in gaps if g['cause'] == FIXED]
    assert len(fixed) == (1 if j.get('transit_route') else 0)
    return [g for g in gaps if g not in fixed], rec


def causes(b, j):
    return sorted({g['cause'] for g in check(b, j)[0]})


def test_good():
    b, j = good()
    gaps, rec = check(b, j)
    assert gaps == [] and [w['quiet'] for w in rec['way']] == [[10000 - B, 10151], [20000 - B, 20151]]


def test_a_load_that_passes_a_die_stays_partial_with_no_other_gap():
    import pipeline_boot as PB
    b, j = good()
    gaps, _ = H.check(b, j)
    assert gaps == [dict(cause=FIXED, dies_passed=2)] and PB.pipeline_status(gaps, []) == 'PARTIAL'
    b, j = good()                                           # the first die behind the head: nothing is passed
    j.update(stage='S000', host_distance=1, transit_route=[])
    gaps, _ = H.check(b, j)
    assert gaps == [] and PB.pipeline_status(gaps, []) == 'READY_FOR_RTL' and PB.pipeline_status([], ['S001']) == 'PARTIAL'


def test_margin_is_the_queue_of_the_source():
    src = (ROOT / 'physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lep.sv')
    if not src.is_file():
        pytest.skip('sparse checkout')
    s = src.read_text()
    core = s[s.index('module ot_s81sl_lep_core #('):]
    assert int(re.search(r'parameter integer DT = (\d+)', core)[1]) == H.QUEUE_WORDS
    assert re.search(r'= 0\.764 beats/cycle', s) and B == 671


@pytest.mark.parametrize('edge', [10000 - B, 10000, 10120, 10151])
@pytest.mark.parametrize('die', [1, 2])
def test_one_ring_word_in_the_window(edge, die):
    b, j = good()
    e = edge + 10000 * (die - 1)
    b['ring_output_dates']['adapters'][f'd{die}']['intervals'].append([e, e])
    assert causes(b, j) == ['host_ring_not_quiet']


@pytest.mark.parametrize('edge', [10000 - B - 1, 10152])
def test_next_to_the_window_is_allowed(edge):
    b, j = good()
    b['ring_output_dates']['adapters']['d1']['intervals'].append([edge, edge])
    assert causes(b, j) == []


def test_long_ring_burst_around_the_window():
    b, j = good()
    b['ring_output_dates']['adapters']['d2']['intervals'] = [[1, 80000]]
    assert causes(b, j) == ['host_ring_not_quiet']


def drop(d, *k):
    for x in k[:-1]:
        d = d[x]
    d.pop(k[-1])


R = ('ring_output_dates', 'adapters', 'd1')
UNKNOWN = [
    (lambda b, j: drop(b, 'ring_output_dates'), 'host_ring_output_dates_missing'),
    (lambda b, j: b['ring_output_dates'].update(schema='x'), 'host_ring_output_dates_missing'),
    (lambda b, j: b['ring_output_dates'].update(point='ring_output'), 'host_ring_output_dates_taken_at_another_point'),
    (lambda b, j: b['ring_output_dates'].pop('point'), 'host_ring_output_dates_taken_at_another_point'),
    (lambda b, j: b['ring_output_dates'].update(physical_plan_fingerprint='q'), 'host_ring_output_dates_not_of_the_selected_plan'),
    (lambda b, j: drop(b, 'selected_physical_plan_fingerprint'), 'host_ring_output_dates_not_of_the_selected_plan'),
    (lambda b, j: drop(b, *R), 'host_ring_output_dates_unknown'),
    (lambda b, j: drop(b, *R, 'known'), 'host_ring_output_dates_unknown'),
    (lambda b, j: drop(b, *R, 'intervals'), 'host_ring_output_dates_unknown'),
    (lambda b, j: b[R[0]][R[1]]['d1']['intervals'].append([None, 5]), 'host_ring_output_dates_unknown'),
    (lambda b, j: b[R[0]][R[1]]['d1'].update(known=[0, 10150]), 'host_ring_output_dates_unknown'),
    (lambda b, j: b[R[0]][R[1]]['d1'].update(known=[10001 - B, 90000]), 'host_ring_output_dates_unknown'),
    (lambda b, j: b[R[0]][R[1]]['d1'].update(receiver_clock_identity='ck2'), 'host_ring_output_dates_in_another_clock'),
    (lambda b, j: drop(j, 'host_way'), 'host_ring_load_dates_unknown'),
    (lambda b, j: j['host_way'].pop(), 'host_ring_load_dates_unknown'),
    (lambda b, j: j['host_way'][0].update(last_frame_edge=None), 'host_ring_load_dates_unknown'),
    (lambda b, j: j['host_slots'][1]['transit'].pop(), 'host_ring_load_dates_unknown'),
    (lambda b, j: drop(j, 'ks_slots', 'transit'), 'host_ring_load_dates_unknown'),
    (lambda b, j: j['host_way'][0].update(frames=2 * N + 1), 'host_ring_load_frame_count'),
    (lambda b, j: j['host_way'][0].update(first_frame_edge=10101), 'host_ring_load_dates_do_not_cover_the_frames'),
    (lambda b, j: j['host_way'][0].update(last_frame_edge=10147), 'host_ring_load_dates_do_not_cover_the_frames'),
    (lambda b, j: drop(j, 'host_distance'), 'host_ring_distance_missing'),
    (lambda b, j: j.update(host_distance=4), 'host_ring_way_incomplete'),
    (lambda b, j: j.update(host_distance=2), 'host_ring_distance_not_of_the_stage'),
    (lambda b, j: j.update(stage='S003'), 'host_ring_distance_not_of_the_stage'),
    (lambda b, j: j.update(stage='S001'), 'host_ring_distance_not_of_the_stage'),
    (lambda b, j: drop(j, 'stage'), 'host_ring_stage_unknown'),
    (lambda b, j: j.update(stage='S2'), 'host_ring_stage_unknown'),
    (lambda b, j: drop(j, 'hbc_book'), 'host_ring_return_date_missing'),
    (lambda b, j: drop(j, 'hbc_book', 'local_return_send'), 'host_ring_return_date_missing'),
    (lambda b, j: j['hbc_book'].update(local_epoch_at_config_body_capture=None), 'host_ring_return_date_missing'),
    (lambda b, j: j['hbc_book'].update(local_status_sample=1), 'host_ring_return_dates_not_in_order'),
    (lambda b, j: j['hbc_book'].update(local_return_send=2), 'host_ring_return_frame_not_in_the_past'),
    (lambda b, j: j['hbc_book'].update(local_status_sample=8000, local_return_send=8500), 'host_ring_return_frame_not_in_the_past'),
    (lambda b, j: j['host_slots'][1]['transit'][0].update(transit_body_edge=10119), 'host_ring_frames_closer_than_4_clocks'),
    (lambda b, j: j['host_slots'][1].update(receiver_body_capture_edge=5019), 'host_ring_frames_closer_than_4_clocks'),
]


@pytest.mark.parametrize('n', range(len(UNKNOWN)))
def test_unknown_or_wrong_is_a_gap(n):
    change, cause = UNKNOWN[n]
    b, j = good()
    change(b, j)
    assert cause in causes(b, j)


@pytest.mark.parametrize('k', [0, 1, 119, 240])
def test_distance_of_the_stage(k):
    """the head die is 0, S000 is 1, S240 is 241; a wrong number alone is a gap, also with a complete way"""
    b, j = good()
    j.update(stage=f'S{k:03d}', host_distance=k + 1)
    assert 'host_ring_distance_not_of_the_stage' not in causes(b, j)
    for d in (k, k + 2):
        j['host_distance'] = d
        assert 'host_ring_distance_not_of_the_stage' in causes(b, j)
    b, j = good()
    j['stage'] = 'S003'
    assert causes(b, j) == ['host_ring_distance_not_of_the_stage']


def test_body_too_late():
    b, j = good()
    s = j['host_slots'][-1]
    s['receiver_body_capture_edge'] = s['receiver_header_edge'] + 4001
    j['ks_slots']['receiver_edge'] = s['receiver_body_capture_edge'] + 4
    assert causes(b, j) == ['host_ring_body_later_than_4000_clocks']


def test_first_die_after_the_head_needs_no_ring_dates():
    b, j = good()
    b.pop('ring_output_dates')
    j.update(transit_route=[], host_distance=1, stage='S000')
    assert causes(b, j) == []
    j.update(host_distance=2, stage='S001')
    assert causes(b, j) == ['host_ring_way_incomplete']


def test_second_copy_of_a_stage_is_out_of_reach():
    """same stage number and distance as its twin, but no die passes host words to it"""
    b, j = good()
    assert [g['cause'] for g in check(b, j, 'B')[0]] == ['host_ring_no_way_to_copy_die']
    j.update(transit_route=[], host_distance=1, stage='S000')
    assert [g['cause'] for g in check(b, j, 'B')[0]] == ['host_ring_no_way_to_copy_die'] and check(b, j, 'A')[0] == []


def test_return_rule_holds_for_the_first_die_too():
    b, j = good()
    j.update(transit_route=[], host_distance=1, stage='S000')
    j['hbc_book'].update(local_return_send=2)
    assert causes(b, j) == ['host_ring_return_frame_not_in_the_past']


def test_return_date_is_compared_for_equality():
    """a date in the past never fires only because the book compares with =="""
    src = ROOT / 'rtl/dsrom_sys/s81_dv/hostb/dsdv_hbc1_affine_book.sv'
    if not src.is_file():
        pytest.skip('sparse checkout')
    s = src.read_text()
    assert 'status_sample_slot=context_valid&&receiver_edge==fields[441:394];' in s
    assert 'return_send_slot=context_valid&&receiver_edge==fields[489:442];' in s


S = lambda identity, words, accepted=True, ended=False: dict(identity=identity, words=words, accepted=accepted, old_context_ended=ended)


@pytest.mark.parametrize('sets,want', [
    ([S('a', 3)], [[0, 1, 2]]),
    ([S('a', 18)], [[*range(16), 0, 1]]),
    ([S('a', 1), S('a', 2)], [[0], [1, 2]]),                                # the same set again: dropped, counts on
    ([S('a', 2), S('b', 2)], [[0, 1], [0, 1]]),                             # another context
    ([S('a', 2), S('a', 2, ended=True)], [[0, 1], [0, 1]]),                 # the same set after the old context ended: a new one
    ([S('a', 2), S('b', 1, accepted=False)], [[0, 1], [2]]),                # damaged set: the old context goes on
    ([S('a', 1), S('b', 1), S('b', 1)], [[0], [0], [1]]),
])
def test_job_word_numbers(sets, want):
    assert H.job_word_numbers(sets) == want


@pytest.mark.parametrize('sets', [[dict(S('a', 1), accepted=None)], [dict(S('a', 1), old_context_ended=None)], [S(None, 1)], [S('a', -1)],
                                  [S('a', 1, accepted=False)]])
def test_job_word_numbers_need_a_fully_stated_set(sets):
    with pytest.raises(ValueError):
        H.job_word_numbers(sets)


def test_number_rule_of_the_receiver_source():
    src = ROOT / 'rtl/dsrom_sys/s81_dv/hostb/dsdv_hbc1_loader_id.sv'
    if not src.is_file() or 'HOP_ALL' not in src.read_text():
        pytest.skip('receiver without running number')
    s = src.read_text()
    assert 'wire act=good&&!dup_set;' in s and 'if(act)begin num<=0;numv<=0;end' in s and 'dup_set<=same&&!retire;' in s


def test_book_is_not_changed():
    b, j = good()
    x = copy.deepcopy((b, j))
    H.check(b, j)
    assert (b, j) == x


def test_pipeline_boot_reports_it(tmp_path, monkeypatch):
    """through compile_pipeline: a colliding ring word and missing dates each end in PARTIAL with the cause in the manifest"""
    import json
    import pipeline_boot as PB
    seal = PB.D.csr_pw(0, 3 << 26 | 1 << 25)
    job = dict(words=[1] * (N - 1) + [seal], rows=[], commands=[], nops=8, native_mu_initialization_words=[], native_mu_initialization_indices=[],
               KIT_issues=[1], issuer_stage=2, all_stage_ops_lowered=True, native_die_sha256='x', first_command_issue=0, end_issue=10,
               seal_phase=0, seal_word_index=N - 1, programme_payload_sha256='p', programme_id64=1, programme_tag32=1,
               native_calendar_sha256='c', sealed_programme_held=False, native_job=0, native_job_count=1, reload_direct_edges=1)
    monkeypatch.setattr(PB, 'native_job', lambda *a, **k: dict(job))
    monkeypatch.setattr(PB, 'decode_ks', lambda w: dict(user=0, token=0, position=0))
    monkeypatch.setattr(PB, 'encode_boot', lambda *a, **k: [])
    decided, status = [], PB.pipeline_status                # the gaps the status is really decided on
    monkeypatch.setattr(PB, 'pipeline_status', lambda gaps, missing: decided.append(list(gaps)) or status(gaps, missing))
    (tmp_path / 'ks').write_text('0\n')
    cal = dict(pipeline_graph=dict(positions=6, stages=[dict(stage='S002', position_windows=[[0, 10**6]] * 6)]),
               checker=dict(result='PASS', source_sha256='x'), mode='mtp', job_contexts=1, slots=[dict(user=0, shift=0, copy={})])

    def run(change, name):
        b, j = good()
        for s in j['host_slots']:
            s.update(head_header_edge=1, head_body_edge=5)
        ks = 5000 + 16 * N + 200
        j['ks_slots'].update(receiver_edge=ks, head_edge=ks, deadline=ks, slot=0, sent='behind_last_host_word')
        seq = ks + 2
        j.update(stage='S002', user=0, position_index=0, native_programme='n', descriptor_file='ks', first_command_edge=seq + PB.D.SEQ['job_to_age0'],
                 context=dict(stage_id=2, rank=0, transaction_id=1, user=0, token=0, position=0, epoch_identity=1), phase_epoch_edge=0,
                 issuer_phase_at_epoch=-seq % 4, issuer_phase_convention='preedge_phase_q', graph_epoch_receiver_edge=0,
                 receiver_contract=dict(host_body_to_seq_capture_edges=4, ks_header_to_seq_capture_edges=2, issuer_stage=2, source_sha256='s',
                                        clock_reset_identity='c'),
                 hbc_book=dict(local_epoch_at_config_body_capture=2, boot_header_edge=20, boot_commit_edge=30, clock_reset_id64=1,
                               prev_return_input_capture=9000, local_status_sample=1, local_return_send=2, expected_data_stage=2,
                               expected_data_rank=0))
        b.update(tp_ranks=[0, 1, 2, 3], jobs=[j], reset_after_fault=dict(host_hold_clocks=64, root_counter_clocks=2047, clock_running=True))
        change(b, j)
        PB.compile_pipeline(cal, b, tmp_path, tmp_path / name)
        m = json.loads((tmp_path / name / 'manifest.json').read_text())
        assert json.loads(json.dumps(decided[-1])) == m['gaps'] and FIXED in {g['cause'] for g in decided[-1]}
        return m['status'], {g['cause'] for g in m['gaps'] if g['cause'].startswith('host_ring') and g['cause'] != FIXED}
    assert run(lambda b, j: None, 'ok')[1] == set()
    hit = lambda b, j: b['ring_output_dates']['adapters']['d2']['intervals'].append([20050, 20050])
    assert run(hit, 'hit') == ('PARTIAL', {'host_ring_not_quiet'})
    assert run(lambda b, j: b.pop('ring_output_dates'), 'none') == ('PARTIAL', {'host_ring_output_dates_missing'})
    late = lambda b, j: j['hbc_book'].update(local_status_sample=8000, local_return_send=8500)
    assert run(late, 'late') == ('PARTIAL', {'host_ring_return_frame_not_in_the_past'})
    m = json.loads((tmp_path / 'ok' / 'manifest.json').read_text())
    assert [g for g in m['gaps'] if g['cause'] == FIXED] == [dict(cause=FIXED, dies_passed=2, job=0)]
    assert 'status_sample_before_actual_busy_clears' not in {g['cause'] for g in m['gaps']}
    # the words really written for the die are checked for harmful repeats
    assert 'host_words_repeated_word_without_a_rule' in {g['cause'] for g in m['gaps']}
    job['words'] = [seal, *range(1, 2 * N - 2, 2)]
    run(lambda b, j: None, 'one_seal')
    assert not [g for g in json.loads((tmp_path / 'one_seal' / 'manifest.json').read_text())['gaps'] if g['cause'].startswith('host_words')]

    # a second job on the same die: its load has to wait for the RESULT of the first
    def two(**second):
        def change(b, j):
            def later(x):
                if isinstance(x, dict):
                    return {k: later(v) if 'edge' in k or k in ('host_slots', 'transit', 'ks_slots', 'deadline', 'prev_return_input_capture') else v for k, v in x.items()}
                return [later(v) for v in x] if isinstance(x, list) else x + 40000 if type(x) is int and x >= 1000 else x
            k = dict(copy.deepcopy(j), position_index=1, **second)
            for name in ('host_slots', 'ks_slots', 'first_command_edge', 'hbc_book', 'host_way'):
                if name in k:
                    k[name] = later(k[name])
            b['jobs'].append(k)
        return change

    def words_gaps(change, name):
        run(change, name)
        return {g['cause'] for g in json.loads((tmp_path / name / 'manifest.json').read_text())['gaps'] if g['cause'].startswith('host_words')}
    job['words'] = [PB.D.csr_pw(0, 3 << 26), *[PB.D.csr_template(k, 0) for k in range(N - 2)], seal]
    always = {'host_words_last_row_issued_before_the_result_not_shown'}
    assert words_gaps(two(after_results=[[0, 0]]), 'two_ok') == always
    assert words_gaps(two(after_results=[[0, 0], [5, 0]]), 'two_other') == always      # user 5 never ran on this die
    with pytest.raises(ValueError, match='HOST_WORDS: .*load word while 1 started jobs are not over, no RESULT stated'):
        run(two(), 'two_open')
    with pytest.raises(ValueError, match='HOST_WORDS: .*load word while 1 started jobs are not over'):
        run(two(after_results=[]), 'two_bad')
    assert not (tmp_path / 'two_bad' / 'manifest.json').exists()
    job['words'] = [seal] * N
    with pytest.raises(ValueError, match='HOST_WORDS: .*second SEAL'):
        run(lambda b, j: None, 'two_seals')
    assert not (tmp_path / 'two_seals' / 'manifest.json').exists()
    job['words'] = [1] * (N - 1) + [seal]
    order = {g['cause'] for g in m['gaps'] if g['cause'].startswith('host_order')}
    always = {'host_order_body_4_after_its_header_not_simulated_at_seqhost', 'host_order_frame_gap_after_more_than_one_hop_not_measured',
              'host_order_no_stop_of_loading_on_a_fault'}
    assert order == always | {'host_order_head_edges_missing'}
    with pytest.raises(ValueError, match='HOST_ORDER: job 0 does not state that the host sends KS behind'):
        run(lambda b, j: j['ks_slots'].pop('sent'), 'ks_clock')

    def at_head(b, j, words=(100, 104, 116, 120, 132, 136)):
        j['load_head_edges'] = [10, 14, 50]
        for s, a, c in zip(j['host_slots'], words[::2], words[1::2]):
            s.update(head_header_edge=a, head_body_edge=c)
    run(at_head, 'order')
    m = json.loads((tmp_path / 'order' / 'manifest.json').read_text())
    assert {g['cause'] for g in m['gaps'] if g['cause'].startswith('host_order')} == always | {'host_order_passed_die_not_booked'}
    with pytest.raises(ValueError, match='HOST_ORDER: frames of job 0 do not leave'):
        run(lambda b, j: at_head(b, j, (45, 104, 116, 120, 132, 136)), 'order_bad')
    assert not (tmp_path / 'order_bad' / 'manifest.json').exists()
    cal['slots'][0]['copy']['S002'] = 'B'
    assert run(lambda b, j: None, 'copy') == ('PARTIAL', {'host_ring_no_way_to_copy_die'})


def test_return_in_the_past():
    d = lambda *x: H.return_in_the_past(dict(zip(('local_status_sample', 'local_return_send', 'local_epoch_at_config_body_capture'), x)))
    assert [d(0, 1, 1), d(1, 1, 1), d(0, 2, 1), d(0, 1), d(0, 1, None)] == [True, False, False, None, None]


def test_results_seen_by_the_host():
    import pipeline_boot as PB
    def b(edge, rank=0, **k):
        return dict(context=dict(rank=rank), load_head_edges=[edge], **k)
    jobs = [b(10), b(20, after_results=[[0, 0]]), b(30), b(15, rank=1, after_results=[[9, 9]]), b(40, after_results=[[0, 1]])]
    assert [PB.results_seen(jobs, j) for j in (jobs[0], jobs[2], jobs[4])] == [
        dict(results_seen=[], results_stated=False), dict(results_seen=[(0, 0)], results_stated=False), dict(results_seen=[(0, 0), (0, 1)], results_stated=True)]
    assert PB.results_seen(jobs, dict(context=dict(rank=0), after_results=[[5, 5]])) == dict(results_seen=[(5, 5)], results_stated=True)
