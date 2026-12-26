"""The rule for the memory channels while an Engram window is open: each of its conditions stops alone, and a window nobody checked stops too."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eng_window as W  # noqa: E402

A, B = 1000 + W.FIRST_REQUEST, 1000 + W.LAST_ACCEPTED        # window of the token start 1000


def reader(name='r', first=0, last=900, done=2000, **kw):
    return dict(dict(name=name, first=first, last=last, done=done, open=4, limit=24), **kw)


def codes(*readers, **kw):
    try:
        W.check([1000], readers, **kw)
        return set()
    except W.EngramWindowError as e:
        return {x.split(':')[0] for x in str(e).split(' | ')}


def test_the_numbers_of_the_rule():
    assert (W.WAIT, W.OPEN_MAX, W.FIFO, W.WORDS, W.FIRST_REQUEST, W.LAST_ACCEPTED, W.ANSWER) == (4096, 4, 24, 6, 26, 1200, 6848)


def test_four_open_reads_pass_and_five_stop():
    assert codes(reader(open=4)) == set() and codes(reader(open=5)) == {'ENGRAM_OPEN_READS'}


def test_all_readers_of_a_channel_count_together():
    assert codes(reader('a', open=2), reader('b', open=2)) == set()
    assert codes(reader('a', open=2), reader('b', open=3)) == {'ENGRAM_OPEN_READS'}
    assert codes(reader('a', open=2, channels=[0, 1]), reader('b', open=3, channels=[2])) == set()
    with pytest.raises(W.EngramWindowError, match='a 2 [+] b 3.*channels 1$'):
        W.check([1000], [reader('a', open=2, channels=[0, 1]), reader('b', open=3, channels=[1, 2])])


@pytest.mark.parametrize('first, last, stops', [(0, A - 1, False), (0, A, True), (A, A, True), (B, B, True), (B, B + 9000, True), (B + 1, B + 9, False), (0, B + 9, True)])
def test_no_other_request_until_the_last_engram_request(first, last, stops):
    assert ('ENGRAM_OTHER_READ' in codes(reader(first=first, last=last, done=last + 1, open=1))) == stops


def test_the_landing_fifo_is_a_condition_of_its_own():
    assert codes(reader(open=4), words=20) == set() and codes(reader(open=4), words=21) == {'ENGRAM_FIFO'}


def test_a_waiting_write_stops_even_alone():
    assert codes(reader(open=1, writes=True)) == {'ENGRAM_WRITE'} and codes(reader(open=1, writes=True, done=A)) == set()


def test_an_unknown_reader_counts_with_its_limit_until_its_last_answer():
    assert codes(reader(open=None)) == {'ENGRAM_OPEN_READS', 'ENGRAM_FIFO'}
    assert codes(reader(open=None, limit=None)) == {'ENGRAM_OPEN_READS', 'ENGRAM_FIFO'}
    assert codes(reader(open=None, limit=8)) == {'ENGRAM_OPEN_READS'} and codes(reader(open=None, limit=4)) == set()
    old = A - W.ANSWER                                                                  # last answer due exactly at the window start
    assert codes(reader(first=old - 9, last=old, done=None, open=None)) == set()
    assert codes(reader(first=old - 9, last=old + 1, done=None, open=None)) == {'ENGRAM_OPEN_READS', 'ENGRAM_FIFO'}


def test_reads_later_in_the_wait_are_named_not_stopped():
    got = W.check([1000], [reader('late', first=B + 1, last=B + 9, done=B + 99), reader('after', first=A + W.WAIT + 65, last=9000, done=9000)])
    assert got['windows'] == 1 and len(got['in_wait']) == 1 and got['in_wait'][0].startswith('late from')


@pytest.mark.parametrize('bad', [dict(first=None), dict(last=-1), dict(done=5), dict(open='4'), dict(channels=[]), dict(channels=[32]), dict(open=True)])
def test_a_reader_without_usable_dates_stops(bad):
    assert codes(reader(**bad)) == {'ENGRAM_READER'}


def programme(d, starts, readers, layer='L1'):
    d.mkdir()
    (d / W.FILE).write_text(json.dumps(W.layer_record(layer, starts, readers)))
    return d


def test_a_window_nobody_checked_stops(tmp_path):
    eng, idle = programme(tmp_path / 'e', [1000], []), programme(tmp_path / 'i', [], [reader()], 'L2')
    W.require([idle])
    for rec in (None, {}, W.token_check([(idle, 0)]), dict(W.token_check([(eng, 0)]), schema='x')):
        with pytest.raises(W.EngramWindowError, match='ENGRAM_TOKEN_UNCHECKED.*/e$'):
            W.require([eng, idle], rec)
    rec = W.token_check([(eng, 0), (idle, 90000)], out=tmp_path / 'rec.json')
    W.require([eng, idle], json.loads((tmp_path / 'rec.json').read_text()))
    (eng / W.FILE).write_text(json.dumps(W.layer_record('L1', [1000], [reader(open=1)])))      # compiled again after the check
    with pytest.raises(W.EngramWindowError, match='UNCHECKED'):
        W.require([eng], rec)


def test_a_folder_without_its_readers_stops(tmp_path):
    for f in (W.require, lambda d: W.token_check([(d[0], 0)])):
        with pytest.raises(W.EngramWindowError, match='readers of this programme are unknown'):
            f([tmp_path])


def test_the_readers_of_another_layer_are_seen_only_in_the_token(tmp_path):
    """each layer passes alone; at its place in the token the other layer reads in the window"""
    eng, idx = programme(tmp_path / 'e', [1000], []), programme(tmp_path / 'x', [], [reader('index scan', first=0, last=5000, done=5000, open=None)], 'L2')
    W.check([1000], []), W.check([], [reader(first=0, last=5000, done=5000, open=None)])
    assert W.token_check([(eng, 0), (idx, B + 1)])['readers'] == 1
    with pytest.raises(W.EngramWindowError, match='L2 index scan'):
        W.token_check([(eng, 0), (idx, B)])
    with pytest.raises(W.EngramWindowError, match='ENGRAM_WRITE: host'):
        W.token_check([(eng, 0)], others=[reader('host', open=1, writes=True)])


def test_the_manifest_of_a_layer_with_a_window_does_not_count():
    assert W.add_limit({}, []) == {} and W.add_limit(dict(limits=['x'], countable=False), []) == dict(limits=['x'], countable=False)
    assert W.add_limit({}, [5]) == dict(limits=[W.LIMIT], countable=False) and W.add_limit(dict(limits=['x']), [5])['limits'] == sorted(['x', W.LIMIT])


# ------------------------------------------------------------------------------------------------------------ what the lowerings hand over
def test_the_engram_lookup_opens_one_window_and_the_attention_job_is_a_reader():
    import lower_eng
    import lower_svc as L
    import test_lower_svc_h8 as H8
    got = {n: lower_eng.lower(None, dict(op=n), dict(t_issue=77))['engram_starts'] for n in ('eng.lead_flit', 'eng.hash', 'eng.hbm_read')}
    assert got == {'eng.lead_flit': [77], 'eng.hash': [], 'eng.hbm_read': []}
    job = H8.synth(8)
    s = L.finish(job, dict((s := L.dated_schedule(job, 20, 900, 1700, H8.AG['j_w'], H8.AG['j_e'])), issue=s['s_j'] - 2), dict(H8.AG))
    r = L.hbm_readers(job, s)
    assert r[0]['first'] <= s['at']['WIN_LOAD'] and r[0]['last'] == r[0]['done'] == s['go'] and r[0]['open'] is None and r[0]['writes']
    W.check([s['go']], r[:1])
    for t in (s['go'] - W.FIRST_REQUEST - 1, s['at']['WIN_LOAD'] - W.LAST_ACCEPTED):
        with pytest.raises(W.EngramWindowError, match='attention job'):
            W.check([t], r)


def test_the_layer_compiler_collects_checks_and_writes():
    """the hook in dv_layer_compile: Prog.absorb keeps readers and starts; compile_layer checks them, writes the file and marks the manifest"""
    sys.path.insert(0, str(HERE.parent))
    import dv_layer_compile as C
    p = C.Prog(None)
    for r in (dict(hbm_readers=[reader(open=5)]), dict(engram_starts=[1000]), {}):
        p.absorb('x', dict(id='o'), r)
    with pytest.raises(W.EngramWindowError, match='ENGRAM_OPEN_READS'):
        W.check(p.engram_starts, p.hbm_readers)
    text = Path(C.__file__).read_text()
    for line in ('eng_window.check(prog.engram_starts, prog.hbm_readers)', 'eng_window.layer_record(layer, prog.engram_starts, prog.hbm_readers)',
                 'man.update(eng_window.add_limit(man, prog.engram_starts))'):
        assert text.count(line) == 1
