"""Host words need a quiet ring at every die on the way (host_ring_quiet.py); each case is one deliberate change of a good book."""
import copy
import hashlib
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


def causes(b, j):
    return sorted({g['cause'] for g in H.check(b, j)[0]})


def test_good():
    b, j = good()
    gaps, rec = H.check(b, j)
    assert gaps == [] and [w['quiet'] for w in rec['way']] == [[10000 - B, 10151], [20000 - B, 20151]]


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
    assert [g['cause'] for g in H.check(b, j, 'B')[0]] == ['host_ring_no_way_to_copy_die']
    j.update(transit_route=[], host_distance=1, stage='S000')
    assert [g['cause'] for g in H.check(b, j, 'B')[0]] == ['host_ring_no_way_to_copy_die'] and H.check(b, j, 'A')[0] == []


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
    job = dict(words=[1] * N, rows=[], commands=[], nops=8, native_mu_initialization_words=[], native_mu_initialization_indices=[],
               KIT_issues=[1], issuer_stage=2, all_stage_ops_lowered=True, native_die_sha256='x', first_command_issue=0, end_issue=10,
               seal_phase=0, seal_word_index=N - 1, programme_payload_sha256='p', programme_id64=1, programme_tag32=1,
               native_calendar_sha256='c', sealed_programme_held=False, native_job=0, native_job_count=1, reload_direct_edges=1)
    monkeypatch.setattr(PB, 'native_job', lambda *a, **k: dict(job))
    monkeypatch.setattr(PB, 'decode_ks', lambda w: dict(user=0, token=0, position=0))
    monkeypatch.setattr(PB, 'encode_boot', lambda *a, **k: [])
    (tmp_path / 'ks').write_text('0\n')
    cal = dict(pipeline_graph=dict(positions=6, stages=[dict(stage='S002', position_windows=[[0, 10**6]] * 6)]),
               checker=dict(result='PASS', source_sha256='x'), mode='mtp', job_contexts=1, slots=[dict(user=0, shift=0, copy={})])

    def run(change, name):
        b, j = good()
        for s in j['host_slots']:
            s.update(head_header_edge=1, head_body_edge=2)
        ks = 5000 + 16 * N + 200
        j['ks_slots'].update(receiver_edge=ks, head_edge=ks, deadline=ks, slot=0)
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
        return m['status'], {g['cause'] for g in m['gaps'] if g['cause'].startswith('host_ring')}
    assert run(lambda b, j: None, 'ok')[1] == set()
    hit = lambda b, j: b['ring_output_dates']['adapters']['d2']['intervals'].append([20050, 20050])
    assert run(hit, 'hit') == ('PARTIAL', {'host_ring_not_quiet'})
    assert run(lambda b, j: b.pop('ring_output_dates'), 'none') == ('PARTIAL', {'host_ring_output_dates_missing'})
    late = lambda b, j: j['hbc_book'].update(local_status_sample=8000, local_return_send=8500)
    assert run(late, 'late') == ('PARTIAL', {'host_ring_return_frame_not_in_the_past'})
    m = json.loads((tmp_path / 'ok' / 'manifest.json').read_text())
    assert 'status_sample_before_actual_busy_clears' not in {g['cause'] for g in m['gaps']}
    assert m['status'] == 'PARTIAL' and 'host_arrival_plan_missing' in {g['cause'] for g in m['gaps']}

    def bound(lane, name):
        """arrival edges as booked; the link edges stand 11 clocks before them"""
        plan = tmp_path / 'plan.json'
        plan.write_text(json.dumps(dict(latency=dict(lanes=dict(ku_s_0N=dict(cycles=lane))))))
        sha = hashlib.sha256(plan.read_bytes()).hexdigest()

        def change(b, j):
            b.update(host_arrival_plan=dict(path='plan.json', sha256=sha), selected_physical_plan_fingerprint=sha)
            b['ring_output_dates']['physical_plan_fingerprint'] = sha
            for w in j['host_way']:
                w['load_edges'] = [w['first_frame_edge'] + x for x in (0, 8, 40)]
            die = lambda a, load, pairs, ks: dict(adapter_id=a, load_edges=[e - 11 for e in load], word_edges=[[x - 11, y - 11] for x, y in pairs], ks_edge=ks - 11)
            j['host_link'] = [die(f'd{i + 1}', j['host_way'][i]['load_edges'], [(s['transit'][i]['receiver_header_edge'], s['transit'][i]['transit_body_edge'])
                              for s in j['host_slots']], j['ks_slots']['transit'][i]['receiver_header_edge']) for i in (0, 1)]
            j['host_link'].append(die('destination', (20, 24, 30), [(s['receiver_header_edge'], s['receiver_body_capture_edge']) for s in j['host_slots']], j['ks_slots']['receiver_edge']))
        run(change, name)
        return {g['cause'] for g in json.loads((tmp_path / name / 'manifest.json').read_text())['gaps']}
    assert not {c for c in bound(11, 'lane') if c.startswith('host_')}
    for lane in (9, 10, 12):
        with pytest.raises(ValueError, match='HOST_ARRIVAL_DIFFERS'):
            bound(lane, f'lane{lane}')
        assert not (tmp_path / f'lane{lane}' / 'manifest.json').exists()
    cal['slots'][0]['copy']['S002'] = 'B'
    assert run(lambda b, j: None, 'copy') == ('PARTIAL', {'host_ring_no_way_to_copy_die'})


def test_return_in_the_past():
    d = lambda *x: H.return_in_the_past(dict(zip(('local_status_sample', 'local_return_send', 'local_epoch_at_config_body_capture'), x)))
    assert [d(0, 1, 1), d(1, 1, 1), d(0, 2, 1), d(0, 1), d(0, 1, None)] == [True, False, False, None, None]


def with_load():
    b, j = good()
    for d, w in enumerate(j['host_way'], 1):
        w['load_edges'] = [10000 * d, 10000 * d + 8, 10000 * d + 40]
    return j


def test_dates_at_the_merge_name_every_frame_once():
    rows, why = H.dates_at_merge(with_load(), 'd2')
    assert why == [] and [r['at'] for r in rows] == [20003, 20011, 20043] + [x for k in range(N) for x in (20103 + 16 * k, 20107 + 16 * k)] + [20103 + 16 * N]
    assert all((r['count'], r['step']) == (1, 1) for r in rows) and len({r['source'] for r in rows}) == HBC_ALL
    assert rows[0]['source'] == 'd2 load record header' and rows[-1]['source'] == 'd2 KS'


HBC_ALL = H.HBC_FRAMES + 2 * N + 1


@pytest.mark.parametrize('change,cause', [
    (lambda j: drop(j, 'host_way'), 'load_dates_unknown'),
    (lambda j: j['host_way'][1].pop('load_edges'), 'load_dates_unknown'),
    (lambda j: j['host_way'][1]['load_edges'].pop(), 'load_dates_unknown'),
    (lambda j: j['host_way'][1].update(load_edges=[20000, None, 20040]), 'load_dates_unknown'),
    (lambda j: j['host_way'].append(dict(j['host_way'][1])), 'load_dates_unknown'),
    (lambda j: j['host_slots'][1]['transit'].pop(), 'load_dates_unknown'),
    (lambda j: j['host_way'][1].update(load_edges=[20001, 20008, 20040]), 'load_dates_do_not_cover_the_frames'),
    (lambda j: j['host_way'][1].update(last_frame_edge=20149), 'load_dates_do_not_cover_the_frames'),
    (lambda j: j['host_way'][1].update(load_edges=[20000, 20003, 20040]), 'frames_closer_than_4_clocks'),
    (lambda j: j['host_way'][1].update(load_edges=[20000, 20008, 20097]), 'frames_closer_than_4_clocks'),
    (lambda j: j['transit_route'].pop(), 'die_not_on_the_way')])
def test_dates_at_the_merge_are_complete_or_absent(change, cause):
    j = with_load()
    change(j)
    assert H.dates_at_merge(j, 'd2') == (None, ['host_ring_' + cause])


def order_check():
    """calendar_order_check.py with the group `host` (#1728)"""
    C = pytest.importorskip('calendar_order_check')
    if not hasattr(C, 'host_in_window'):
        pytest.skip('calendar_order_check.py without host words')
    return C


KD = 10                                     # kd_s_0N of T29.1; it holds the stages of lepk_o0, which stand behind the merge


def ring_plan(kd=KD):
    return dict(latency=dict(lanes={k: dict(cycles=v) for k, v in dict(kd_s_0N=kd, lepf__s_0N_C__s_0N_LP=kd, unit__seqhost__s_0N_LP=105).items()}))


def broken(C, plan, **groups):
    r = C.check(plan, dict(schema=C.SCHEMA, endpoints=dict(s_0N=groups)))
    return sorted({(x['rule'], x.get('what', 'meet')) for x in r['first']})


@pytest.mark.parametrize('after', range(6))
def test_a_ring_word_3_clocks_after_the_arrival_of_a_host_frame_is_refused(after):
    """simulated on the RTL: only 3 collides, both words are lost; 0, 1, 2, 4, 5 are harmless"""
    C = order_check()
    j = with_load()
    rows, _ = H.dates_at_merge(j, 'd2')
    for arrival in [r['at'] - 3 for r in rows]:
        hit = broken(C, ring_plan(), host=rows, ring=[dict(at=arrival + after, source='hub')])
        assert hit == ([('R1', 'meet')] if after == 3 else [])
    assert j['host_way'][1]['load_edges'][0] + 3 == rows[0]['at']


@pytest.mark.parametrize('move', [-1, 0, 1])
def test_a_tag_window_one_clock_off_is_refused(move):
    """two messages 3 clocks apart leave one legal date for the second window"""
    C = order_check()
    ring = [dict(at=1000, count=80, source='m1'), dict(at=1082, count=80, source='m2')]
    lead = KD - 105
    window = [dict(at=998 + lead, source='w1'), dict(at=1080 + lead + move, source='w2')]
    assert bool(broken(C, ring_plan(), ring=ring, window=window)) == (move != 0)


@pytest.mark.parametrize('move', [2, 3, 4])
def test_windows_of_the_lanes_before_t291_move_by_exactly_3(move):
    C = order_check()
    ring = [dict(at=1000, count=80, source='m1'), dict(at=1082, count=80, source='m2')]
    window = [dict(at=998 + 7 - 105 + move, source='w1'), dict(at=1080 + 7 - 105 + move, source='w2')]
    assert bool(broken(C, ring_plan(), ring=ring, window=window)) == (move != 3)
