"""u_vq across the jobs of one die: joined at the real starts, a missing date is a gap, and pipeline_boot reports both"""
import hashlib
import json
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import vq_layer_change as V  # noqa: E402

A = ('S002', 'A', 0)


def job(n, start, edges, resource=A, clock='c', missing=None):
    return dict(job=n, resource=resource, clock=clock, start=start, edges=edges, missing=missing)


def e(first, free):
    return dict(first=first, free=free)


def test_distance_at_the_real_starts():
    a = {'s.leaf0': e(10, 500), 's.leaf4': e(10, 516)}
    b = {'s.leaf0': e(20, 90), 's.leaf4': e(36, 90)}
    assert V.check([job(0, 1000, a), job(1, 1480, b)]) == []                         # 1500 and 1516: exactly free
    g, = V.check([job(1, 1479, b), job(0, 1000, a)])                                 # booked in any order
    assert (g['cause'], g['conflicts'], g['resource']) == ('u_vq_mode_set_while_the_layer_before_is_sent', 2, list(A))
    assert g['first'] == dict(leaf='s.leaf0', job=1, first=1499, free=1500, previous_job=0)
    assert V.check([job(0, 1000, a), job(1, 1479, b, resource=('S002', 'A', 1))]) == []     # another die
    assert V.check([job(0, 1000, a), job(1, 1400, {'s.leaf1': e(0, 50)})]) == []             # another leaf
    assert V.check([job(0, 1000, a), job(1, 1000, {})]) == []                                # a layer without vectors


def test_a_long_layer_blocks_more_than_the_next_job():
    long, short = {'x': e(0, 1000)}, {'x': e(0, 10)}
    g, = V.check([job(0, 0, long), job(1, 100, short), job(2, 900, short), job(3, 1000, short)])
    assert g['conflicts'] == 2 and g['first']['previous_job'] == 0


def test_missing_edges_and_different_clocks_are_gaps():
    g, = V.check([job(0, 0, {'x': e(0, 10)}), job(1, 100, None, missing='why')])
    assert g == dict(cause='u_vq_edges_of_a_layer_unknown', job=1, resource=list(A), detail='why')
    g, = V.check([job(0, 0, {'x': e(0, 10)}), job(1, 100, {'x': e(0, 10)}, clock='d')])
    assert g['cause'] == 'u_vq_jobs_of_a_die_on_different_clocks' and g['jobs'] == [0, 1]


def layer(d, vq, sha=None, t0=0):
    d.mkdir(exist_ok=True)
    (d / 'prog').mkdir(exist_ok=True)
    (d / 'prog/calendar.json').write_text(json.dumps(dict(job=[{} if t0 is None else dict(layer_issue0=t0)])))
    (d / 'schedule.json').write_text(json.dumps({} if vq is None else dict(vq_mode=vq)))
    (d / 'manifest.json').write_text(json.dumps(dict(files={
        'schedule.json': sha or hashlib.sha256((d / 'schedule.json').read_bytes()).hexdigest(),
        'prog/calendar.json': hashlib.sha256((d / 'prog/calendar.json').read_bytes()).hexdigest()})))
    return d


def vq(edges, **k):
    return dict(dict(leaves=len(edges), edges=edges, norms_without_date=[]), **k)


def test_record_reads_the_compiled_layer(tmp_path):
    assert V.record(layer(tmp_path / 'a', vq({'x': e(3, 9)})), 1) == ({'x': e(3, 9)}, None)
    assert V.record(layer(tmp_path / 'a', vq({})), 1) == ({}, None)


@pytest.mark.parametrize('change,why', [
    (dict(vq=None), 'no complete'), (dict(vq=vq({'x': e(3, 9)}, leaves=2)), 'no complete'), (dict(vq=dict(leaves=0, norms_without_date=[])), 'no complete'),
    (dict(vq=vq({'x': e(3, None)})), 'first and free'), (dict(vq=vq({'x': e(3, 3)})), 'first and free'), (dict(vq=vq({'x': e(3.0, 9)})), 'first and free'),
    (dict(vq=vq({'x': e(3, 9)}, norms_without_date=['ffn.quant'])), 'ffn.quant'), (dict(vq={k: v for k, v in vq({}).items() if k != 'norms_without_date'}), 'without a date'),
    (dict(vq=vq({'x': e(3, 9)}), sha='0'), 'differs'), (dict(vq=vq({'x': e(3, 9)}), count=2), 'split layer')])
def test_record_refuses(tmp_path, change, why):
    c = dict(dict(sha=None, count=1), **change)
    edges, text = V.record(layer(tmp_path / 'a', c['vq'], c['sha']), c['count'])
    assert edges is None and why in text


def test_record_shifts_onto_the_rebased_rows(tmp_path):
    d = layer(tmp_path / 'a', vq({'x': e(-54, 9)}), t0=-64)
    assert V.record(d, 1) == ({'x': e(10, 73)}, None)


@pytest.mark.parametrize('change,why', [('nolist', 'not readable'), ('edit', 'prog/calendar.json differs'), ('gone', 'not readable'),
                                        ('not0', 'no layer_issue0')])
def test_record_refuses_without_the_rebase(tmp_path, change, why):
    d = layer(tmp_path / 'a', vq({'x': e(3, 9)}), t0=None if change == 'not0' else 0)
    cal = d / 'prog/calendar.json'
    if change == 'nolist':
        m = json.loads((d / 'manifest.json').read_text())
        del m['files']['prog/calendar.json']
        (d / 'manifest.json').write_text(json.dumps(m))
    elif change == 'edit':
        cal.write_text(cal.read_text() + ' ')
    elif change == 'gone':
        cal.unlink()
    edges, text = V.record(d, 1)
    assert edges is None and why in text


def test_record_without_files(tmp_path):
    assert V.record(tmp_path / 'none', 1)[0] is None
    d = layer(tmp_path / 'a', vq({}))
    (d / 'manifest.json').write_text('{"files": {}}')
    assert V.record(d, 1)[0] is None


def test_pipeline_boot_joins_the_jobs(tmp_path, monkeypatch):
    """through compile_pipeline: two positions of one user on one die, at their real KS edges"""
    import pipeline_boot as PB
    from test_host_ring_quiet import N, good
    row = dict(words=[1] * N, rows=[], commands=[], nops=8, native_mu_initialization_words=[], native_mu_initialization_indices=[],
               KIT_issues=[1], issuer_stage=2, all_stage_ops_lowered=True, native_die_sha256='x', first_command_issue=0, end_issue=10,
               seal_phase=0, seal_word_index=N - 1, programme_payload_sha256='p', programme_id64=1, programme_tag32=1,
               native_calendar_sha256='c', sealed_programme_held=False, native_job=0, native_job_count=1, reload_direct_edges=1)
    monkeypatch.setattr(PB, 'native_job', lambda *a, **k: dict(row))
    monkeypatch.setattr(PB, 'decode_ks', lambda w: dict(user=0, token=0, position=0))
    monkeypatch.setattr(PB, 'encode_boot', lambda *a, **k: [])
    (tmp_path / 'ks').write_text('0\n')
    cal = dict(pipeline_graph=dict(positions=6, stages=[dict(stage='S002', position_windows=[[0, 10**6]] * 6)]),
               checker=dict(result='PASS', source_sha256='x'), mode='mtp', job_contexts=1, slots=[dict(user=0, shift=0, copy={})])

    def booking(pos, later):
        b, j = good()
        for s in j['host_slots']:
            s.update(head_header_edge=1, head_body_edge=2)
        ks = 5000 + 16 * N + 200 + later
        j['ks_slots'].update(receiver_edge=ks, head_edge=ks, deadline=ks, slot=0)
        seq = ks + 2
        j.update(stage='S002', user=0, position_index=pos, native_programme=f'n{pos}', descriptor_file='ks',
                 first_command_edge=seq + PB.D.SEQ['job_to_age0'], phase_epoch_edge=0, issuer_phase_at_epoch=-seq % 4,
                 issuer_phase_convention='preedge_phase_q', graph_epoch_receiver_edge=0,
                 context=dict(stage_id=2, rank=0, transaction_id=1, user=0, token=0, position=0, epoch_identity=1),
                 receiver_contract=dict(host_body_to_seq_capture_edges=4, ks_header_to_seq_capture_edges=2, issuer_stage=2, source_sha256='s',
                                        clock_reset_identity='c'),
                 hbc_book=dict(local_epoch_at_config_body_capture=2, boot_header_edge=20, boot_commit_edge=30, clock_reset_id64=1,
                               prev_return_input_capture=9000, local_status_sample=1, local_return_send=2, expected_data_stage=2,
                               expected_data_rank=0))
        return b, j

    def run(name, distance):
        (b, first), (_, second) = booking(0, 0), booking(1, distance)
        b.update(tp_ranks=[0, 1, 2, 3], jobs=[first, second],
                 reset_after_fault=dict(host_hold_clocks=64, root_counter_clocks=2047, clock_running=True))
        PB.compile_pipeline(cal, b, tmp_path, tmp_path / name)
        m = json.loads((tmp_path / name / 'manifest.json').read_text())
        return m['status'], [g for g in m['gaps'] if g['cause'].startswith('u_vq')]
    layer(tmp_path / 'n0', vq({'x': e(10, 700)}))
    layer(tmp_path / 'n1', vq({'x': e(0, 50)}))
    assert run('fits', 700)[1] == []
    status, (g,) = run('early', 699)
    assert status == 'PARTIAL' and g['cause'] == 'u_vq_mode_set_while_the_layer_before_is_sent' and g['first']['job'] == 1
    start = 5000 + 16 * N + 202 + PB.D.SEQ['job_to_age0']
    assert (g['first']['first'], g['first']['free']) == (start + 699, start + 700)
    layer(tmp_path / 'n0', vq({'x': e(10, 700)}), t0=-64)         # the earlier layer was rebased: it ends 64 edges later
    status, (g,) = run('rebased', 700)
    assert status == 'PARTIAL' and (g['first']['first'], g['first']['free']) == (start + 700, start + 764)
    assert run('rebased_fits', 764)[1] == []
    layer(tmp_path / 'n0', vq({'x': e(10, 700)}))
    (tmp_path / 'n1/schedule.json').write_text('{}')
    assert [(g['cause'], g['job']) for g in run('unknown', 700)[1]] == [('u_vq_edges_of_a_layer_unknown', 1)]
