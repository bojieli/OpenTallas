"""The rule for the memory channels while an Engram window is open: each of its conditions stops alone, and a window nobody checked stops too."""
import gzip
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
    assert (W.WAIT, W.OPEN_MAX, W.FIFO, W.WORDS, W.FIRST_REQUEST, W.LAST_ACCEPTED, W.ANSWER) == (4096, 4, 24, 6, 26, 1200, 7292)


def test_four_open_words_pass_and_one_read_of_five_words_stops():
    assert codes(reader(open=4)) == set() and codes(reader(open=5)) == {'ENGRAM_OPEN_WORDS'}


def test_all_readers_of_a_channel_count_together():
    assert codes(reader('a', open=2), reader('b', open=2)) == set()
    assert codes(reader('a', open=2), reader('b', open=3)) == {'ENGRAM_OPEN_WORDS'}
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
    assert codes(reader(open=None)) == {'ENGRAM_OPEN_WORDS', 'ENGRAM_FIFO'}
    assert codes(reader(open=None, limit=None)) == {'ENGRAM_OPEN_WORDS', 'ENGRAM_FIFO'}
    assert codes(reader(open=None, limit=8)) == {'ENGRAM_OPEN_WORDS'} and codes(reader(open=None, limit=4)) == set()
    old = A - W.ANSWER                                                                  # last answer due exactly at the window start
    assert codes(reader(first=old - 9, last=old, done=None, open=None)) == set()
    assert codes(reader(first=old - 9, last=old + 1, done=None, open=None)) == {'ENGRAM_OPEN_WORDS', 'ENGRAM_FIFO'}


def test_reads_later_in_the_wait_are_named_not_stopped():
    got = W.check([1000], [reader('late', first=B + 1, last=B + 9, done=B + 99), reader('after', first=A + W.WAIT + 65, last=9000, done=9000)])
    assert got['windows'] == 1 and len(got['in_wait']) == 1 and got['in_wait'][0].startswith('late from')


@pytest.mark.parametrize('bad', [dict(first=None), dict(last=-1), dict(done=5), dict(open='4'), dict(channels=[]), dict(channels=[32]), dict(open=True)])
def test_a_reader_without_usable_dates_stops(bad):
    assert codes(reader(**bad)) == {'ENGRAM_READER'}


# ------------------------------------------------------------------------------------------------------------ the wait of the bound core
LOOKUP = [dict(op='attn.scores'), dict(op='eng.hbm_read')]


def die(d, age=4096, pack=False, **kw):
    """a plan with one engine core, and lower_eng with the table of the waits built into the finished cores"""
    import types
    import lower_eng
    from test_bound_eng import core
    core(d, age, **kw)
    if pack:
        (d / 'plan.json').write_bytes(gzip.compress((d / 'plan.json').read_bytes()))
    return types.SimpleNamespace(OPS=lower_eng.OPS, core_wait=lambda p: lower_eng.core_wait(p, d, d / 'waits.json')), d / 'plan.json'


@pytest.mark.parametrize('pack', [False, True])
def test_a_core_that_waits_long_enough_passes(tmp_path, pack):
    assert W.check_bound(LOOKUP, *die(tmp_path, pack=pack))['wait'] == 4096


@pytest.mark.parametrize('age', [640, 1536, 4095])
def test_a_core_that_waits_less_stops_and_is_named(tmp_path, age):
    with pytest.raises(W.EngramWindowError, match=f'ENGRAM_WAIT: engine core dsdv_eng_rr_e database 0123456789ab .*waits {age} edges.*at most 4 open words'):
        W.check_bound(LOOKUP, *die(tmp_path, age))
    assert W.check_bound([dict(op='attn.scores')], *die(tmp_path, age)) is None               # no lookup in this layer


@pytest.mark.parametrize('kw', [dict(age=None), dict(lib='other'), dict(lib_sha256='0'), dict(db_sha12=None)])
def test_a_core_with_an_unknown_wait_stops(tmp_path, kw):
    with pytest.raises(W.EngramWindowError, match='ENGRAM_WAIT_UNKNOWN'):
        W.check_bound(LOOKUP, *die(tmp_path, **kw))


def test_an_unreadable_plan_or_table_stops(tmp_path):
    eng, plan = die(tmp_path)
    for f in (tmp_path / 'waits.json', plan):
        f.rename(f.with_suffix('.away'))
        with pytest.raises(W.EngramWindowError, match='ENGRAM_WAIT_UNKNOWN'):
            W.check_bound(LOOKUP, eng, plan)
        f.with_suffix('.away').rename(f)
    assert W.check_bound(LOOKUP, eng, plan)


def test_the_counted_core_stops_with_its_640():
    import lower_eng
    lib = 'physical/die_plan/s81/cores/views/engrr_vJ_eco1_1108/dsdv_eng_rr_e/dsdv_eng_rr_e_tt.lib'
    plan = dict(partition_types=dict(eng__t1=dict(hard_cores=[dict(module='dsdv_eng_rr_e', lib=lib)])))
    with pytest.raises(W.EngramWindowError, match='database e2eb598de76e .*waits 640 edges'):
        W.check_wait(lambda: lower_eng.core_wait(plan))


def test_a_written_wait_counts_only_for_a_core_that_loads_it():
    rec = dict(module='m', db_sha12='0123456789ab', lib='l', return_age=640, boot_loads=True)
    assert W.check_wait(lambda: rec, written=4096)['wait'] == 4096
    for r, w, code in ((dict(rec, boot_loads=None), 4096, 'ENGRAM_WAIT_UNKNOWN'), (dict(rec, return_age=4096), 640, 'ENGRAM_WAIT:'), (rec, '4096', 'ENGRAM_WAIT_UNKNOWN')):
        with pytest.raises(W.EngramWindowError, match=code):
            W.check_wait(lambda: r, written=w)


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
    assert r[0]['limit'] == 16                                                               # 8 requests of 1 or 2 words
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
    with pytest.raises(W.EngramWindowError, match='ENGRAM_OPEN_WORDS'):
        W.check(p.engram_starts, p.hbm_readers)
    text = Path(C.__file__).read_text()
    for line in ('eng_window.check(prog.engram_starts, prog.hbm_readers)', 'eng_window.layer_record(layer, prog.engram_starts, prog.hbm_readers)',
                 "engram_wait_check(sched['ops'], LENG, xmid_plan)", 'man.update(eng_window.add_limit(man, prog.engram_starts))'):
        assert text.count(line) == 1
