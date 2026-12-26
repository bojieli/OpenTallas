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
    assert (W.WAIT, W.OPEN_MAX, W.FIFO, W.WORDS, W.FIRST_REQUEST, W.LAST_ACCEPTED, W.ANSWER) == (4096, 4, 24, 6, 26, 1400, 7292)


@pytest.mark.parametrize('words', [3, 5])
def test_another_number_of_open_words_needs_its_own_last_acceptance(words):
    """LAST_ACCEPTED = 1400 holds for 4 open words; with 5 the last request is accepted at about 1,490 (estimate)."""
    source = Path(W.__file__).read_text()
    line = f'OPEN_MAX = {W.OPEN_MAX} '
    assert source.count(line) == 1
    exec(compile(source, 'eng_window', 'exec'), {'__name__': 'as_it_is'})
    with pytest.raises(KeyError, match=str(words)):
        exec(compile(source.replace(line, f'OPEN_MAX = {words} '), 'eng_window', 'exec'), {'__name__': 'changed'})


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


def test_the_counted_core_stops_with_its_640(tmp_path):
    import lower_eng
    from test_bound_eng import counted
    plan = counted(tmp_path)
    with pytest.raises(W.EngramWindowError, match='database e2eb598de76e .*waits 640 edges'):
        W.check_wait(lambda: lower_eng.core_wait(plan, tmp_path / 'views', tmp_path / 'table.json'))
    with pytest.raises(W.EngramWindowError, match='ENGRAM_WAIT_UNKNOWN.*e2eb598de76e, recorded wait 640'):
        W.check_wait(lambda: lower_eng.core_wait(plan, tmp_path, tmp_path / 'table.json'))


def test_a_written_wait_counts_only_for_a_core_that_loads_it():
    rec = dict(module='m', db_sha12='0123456789ab', lib='l', return_age=640, boot_loads=True)
    assert W.check_wait(lambda: rec, written=4096)['wait'] == 4096
    for r, w, code in ((dict(rec, boot_loads=None), 4096, 'ENGRAM_WAIT_UNKNOWN'), (dict(rec, return_age=4096), 640, 'ENGRAM_WAIT:'), (rec, '4096', 'ENGRAM_WAIT_UNKNOWN')):
        with pytest.raises(W.EngramWindowError, match=code):
            W.check_wait(lambda: r, written=w)


MAP = dict(stages=[dict(stage='R1', dense_layer=1), dict(stage='R2', dense_layer=2), dict(stage='R3', dense_layer=None)])
SHARED = dict(stages=[dict(stage='R1', dense_layer=1), dict(stage='R1', dense_layer=2)])


def programme(d, starts, readers, layer='L1', edge=0, users=None, **kw):
    d.mkdir(exist_ok=True)
    (d / W.FILE).write_text(json.dumps(W.layer_record(layer, starts, readers, edge, 'ar', **kw)))
    if users:
        (d / 'prog').mkdir(exist_ok=True)
        (d / 'prog/mu_slots.json').write_text(json.dumps(dict(period=users[0], rows=[dict(copy=c, start=s) for c, s in users[1]])))
    return d


def token(d, folders, stages=SHARED):
    (d / 'map.json').write_text(json.dumps(stages))
    return W.check_programmes(folders, d / 'map.json')


def test_a_window_nobody_checked_stops(tmp_path):
    eng, idle = programme(tmp_path / 'e', [1000], []), programme(tmp_path / 'i', [], [reader()], 'L2', edge=90000)
    W.require([idle])
    rec = token(tmp_path, [eng, idle])
    assert [p['layer'] for p in rec['programmes']] == ['L1', 'L2'] or [p['layer'] for p in rec['programmes']] == ['L2', 'L1']
    W.require([eng, idle], json.loads(json.dumps(rec)))
    for r in (None, {}, dict(rec, programmes=[]), dict(rec, schema='x')):
        with pytest.raises(W.EngramWindowError, match='ENGRAM_TOKEN_UNCHECKED.*/e$'):
            W.require([eng, idle], r)
    programme(tmp_path / 'e', [1000], [reader(open=1)])                                       # compiled again after the check
    with pytest.raises(W.EngramWindowError, match='UNCHECKED'):
        W.require([eng], rec)


def test_another_calendar_after_the_check_stops(tmp_path):
    eng = programme(tmp_path / 'e', [1000], [], users=(50000, [('A', 0)]))
    rec = token(tmp_path, [eng], MAP)
    W.require([eng], rec)
    programme(tmp_path / 'e', [1000], [], users=(50001, [('A', 0)]))
    with pytest.raises(W.EngramWindowError, match='UNCHECKED'):
        W.require([eng], rec)


def test_a_folder_without_its_readers_stops(tmp_path):
    for f in (W.require, W.token_check):
        with pytest.raises(W.EngramWindowError, match='readers of this programme are unknown'):
            f([tmp_path])
    with pytest.raises(W.EngramWindowError, match='token edge None'):
        W.token_check([programme(tmp_path / 'e', [1000], [], edge=None)])


def test_the_readers_of_another_layer_are_seen_only_in_the_token(tmp_path):
    """each layer passes alone; at its place in the token the other layer reads in the window"""
    idx = [reader('index scan', first=0, last=5000, done=5000, open=None)]
    eng = programme(tmp_path / 'e', [1000 - 70000], [], edge=70000)
    W.check([1000 - 70000], []), W.check([], idx)
    token(tmp_path, [eng, programme(tmp_path / 'x', [], idx, 'L2', edge=B + 1)])
    bad = programme(tmp_path / 'y', [], idx, 'L2', edge=B)
    with pytest.raises(W.EngramWindowError, match='L2 index scan'):
        token(tmp_path, [eng, bad])
    assert len(token(tmp_path, [eng, bad], MAP)['programmes']) == 1                           # on another die: another memory
    with pytest.raises(W.EngramWindowError, match='ENGRAM_WRITE: host'):
        W.token_check([eng], others=[reader('host', open=1, writes=True)])


def test_an_earlier_token_that_still_reads_is_seen(tmp_path):
    """the lookup of a user runs 250,000 edges before the layer, while the die reads for a user in front of it"""
    job = [reader('attention job', first=1840, last=3167, done=3167, open=None, limit=16)]
    lead, meet = -248530, 248530 + 1840 + W.FIRST_REQUEST                                    # a user this much later looks up when the job starts
    token(tmp_path, [programme(tmp_path / 'one', [lead], job)], MAP)
    ok = [('A', 0), ('A', 20000.5)]
    assert token(tmp_path, [programme(tmp_path / 'ok', [lead], job, users=(97000, ok))], MAP)['programmes'][0]['tokens'] == 'multi-user calendar'
    for k, (period, rows) in enumerate([(meet, [('A', 0)]), (meet / 5, [('A', 0)]), (1000000, [('A', 0), ('A', meet + 0.4)]), (1000000, [('A', meet), ('A', 0)]), (1000000, [('A', 0), ('A', meet - 1000000)])]):
        with pytest.raises(W.EngramWindowError, match='attention job .*user start'):
            token(tmp_path, [programme(tmp_path / f'bad{k}', [lead], job, users=(period, rows))], MAP)
    token(tmp_path, [programme(tmp_path / 'copies', [lead], job, users=(1000000, [('A', 0), ('B', meet)]))], MAP)      # copy B is another die


def test_programmes_of_one_die_need_one_calendar_and_workload(tmp_path):
    a, b = programme(tmp_path / 'a', [1000], [], users=(50000, [('A', 0)])), programme(tmp_path / 'b', [], [], 'L2', users=(50001, [('A', 0)]))
    c = programme(tmp_path / 'c', [], [], 'L2', users=(50000, [('A', 0)]))
    token(tmp_path, [a, c])
    (c / W.FILE).write_text((c / W.FILE).read_text().replace('"ar"', '"mtp"'))
    for other in (b, c):
        with pytest.raises(W.EngramWindowError, match='different workloads or calendars'):
            token(tmp_path, [a, other])


def test_two_lookups_that_overlap_stop(tmp_path):
    W.check([0, W.WAIT + 64], [])
    with pytest.raises(W.EngramWindowError, match='ENGRAM_II'):
        W.check([0, W.WAIT + 63], [])
    with pytest.raises(W.EngramWindowError, match='ENGRAM_II'):
        token(tmp_path, [programme(tmp_path / 'e', [0], [], users=(W.WAIT + 63, [('A', 0)]))], MAP)


def test_a_job_that_is_not_lowered_leaves_its_die_unchecked(tmp_path):
    ops = [dict(op='attn.scores'), dict(op='attn.idx.score'), dict(op='eng.hash')]
    assert W.unlisted(ops, []) == ['attention job', 'index scan'] and W.unlisted(ops[2:], []) == []
    assert W.unlisted(ops, [reader('attention job 0x21 rows')]) == ['index scan'] and W.unlisted(ops, [reader('index scan 0x3')]) == ['attention job']
    eng = programme(tmp_path / 'e', [1000], [], open_jobs=['attention job'])
    rec = token(tmp_path, [eng], MAP)
    assert not rec['programmes'] and 'L1 attention job is not lowered' in rec['open'][0]['why'][0]
    with pytest.raises(W.EngramWindowError, match='UNCHECKED'):
        W.require([eng], rec)
    rec = token(tmp_path, [programme(tmp_path / 'e', [1000], [])])                            # layer 2 of the same die is missing
    assert not rec['programmes'] and 'L2 is on the same die' in rec['open'][0]['why'][0]


def test_the_command_writes_the_record_or_stops(tmp_path, capsys):
    (tmp_path / 'map.json').write_text(json.dumps(MAP))
    args = ['--stage-map', str(tmp_path / 'map.json'), '--out', str(tmp_path / 'rec.json')]
    assert W.main(args + [str(programme(tmp_path / 'bad', [1000], [reader('planted', first=B, last=B, done=B)]))]) == 1
    assert 'planted' in capsys.readouterr().out and not (tmp_path / 'rec.json').exists()
    eng = programme(tmp_path / 'e', [1000], [])
    assert W.main(args + [str(eng)]) == 0
    W.require([eng], json.loads((tmp_path / 'rec.json').read_text()))


def test_the_replay_refuses_a_programme_without_the_check(tmp_path, monkeypatch, capsys):
    sys.path.insert(0, str(HERE.parent / 'tokfunc'))
    import run_layers
    out = tmp_path / 'o'
    out.mkdir(), (tmp_path / 'fix/L1').mkdir(parents=True)
    eng = programme(out / 'prog_L1_su', [1000], [])
    (eng / 'lowering.json').write_text('{}')
    monkeypatch.setattr(sys, 'argv', ['run_layers.py', str(tmp_path), str(tmp_path), str(tmp_path / 'fix'), str(out), 'L1'])
    for k, reason in ((0, 'ENGRAM_TOKEN_UNCHECKED'), (1, None)):
        if k:
            (out / 'engram_token_check.json').write_text(json.dumps(token(tmp_path, [eng], MAP)))
            (out / 'replays').rename(out / 'replays0')
        run_layers.main()
        row, = json.loads((out / 'layers_report.json').read_text())['layers']
        assert reason in row['reason'] and not row['cuts'] if reason else 'reason' not in row and row['cuts']


@pytest.mark.parametrize('first,rc', [(B, 1), (B + 1, 0)])
def test_the_compile_of_all_layers_ends_with_the_check(tmp_path, first, rc):
    """tokfunc/compile_layers.sh with a stand-in for the layer compiler that only puts prepared programmes in place"""
    import os
    import subprocess
    read = [reader('planted', first=first, last=first + 1, done=first + 1)]
    ready, out = tmp_path / 'ready', tmp_path / 'o'
    ready.mkdir(), out.mkdir(), (tmp_path / 'bin').mkdir()
    programme(ready / 'prog_L1_su', [1000], []), programme(ready / 'prog_L2_su', [], read, 'L2')
    (tmp_path / 'map.json').write_text(json.dumps(SHARED))
    (out / 'engram_token_check.json').write_text('old')
    py = tmp_path / 'bin/python3'
    py.write_text(f'''#!/bin/bash
case "$1" in *dv_layer_compile.py) while [ "$1" != --out ]; do shift; done; cp -r {ready}/$(basename "$2") "$2";;
*eng_window.py) exec {sys.executable} -B "$@";; esac
''')
    py.chmod(0o755)
    env = dict(os.environ, PATH=f'{tmp_path}/bin:{os.environ["PATH"]}', OT_S81_SELECTED_DEFINES='none', OT_S81_STAGE_MAP=str(tmp_path / 'map.json'))
    env.pop('OT_BOUND_DATA', None), env.pop('OT_BOUND_DATA_MANIFEST', None)
    r = subprocess.run(['bash', str(HERE.parent / 'tokfunc/compile_layers.sh'), str(HERE.parents[2]), str(tmp_path), str(tmp_path), str(out), 'L1', 'L2'],
                       env=env, capture_output=True, text=True, timeout=100)
    assert r.returncode == rc, r.stdout + r.stderr
    rec = out / 'engram_token_check.json'
    if rc:
        assert 'ENGRAM_OTHER_READ: L2 planted' in r.stdout and not rec.exists()
    else:
        W.require([out / 'prog_L1_su'], json.loads(rec.read_text()))


def test_the_real_stage_map_gives_every_layer_its_own_dies():
    d = W.dies(HERE.parents[2] / 'results/arch/s81_map72_1021/r2_241/stage_map_f72r224gpq_241.json')
    assert set(d) == {f'L{n}' for n in range(40)} and d['L14'] == {'R084', 'R085'}
    assert sum(map(len, d.values())) == len(set().union(*d.values()))


def test_the_manifest_of_a_layer_with_a_window_does_not_count():
    assert W.add_limit({}, []) == {} and W.add_limit(dict(limits=['x'], countable=False), []) == dict(limits=['x'], countable=False)
    assert W.add_limit({}, [5]) == dict(limits=[W.LIMIT], countable=False) and W.add_limit(dict(limits=['x']), [5])['limits'] == sorted(['x', W.LIMIT])


# ------------------------------------------------------------------------------------------------------------ what the lowerings hand over
def test_the_engram_lookup_opens_one_window_and_the_attention_job_is_a_reader():
    import lower_eng
    import lower_svc as L
    import test_lower_svc_h8 as H8
    got = {n: lower_eng.lower(None, dict(op=n), dict(t_issue=77))['engram_starts'] for n in ('eng.lead_flit', 'eng.hash', 'eng.hbm_read')}
    assert got == {'eng.lead_flit': [], 'eng.hash': [77], 'eng.hbm_read': []}        # the flit reaches the die when eng.hash starts
    job = H8.synth(8)
    s = L.finish(job, dict((s := L.dated_schedule(job, 20, 900, 1700, H8.AG['j_w'], H8.AG['j_e'])), issue=s['s_j'] - 2), dict(H8.AG))
    r = L.hbm_readers(job, s)
    assert r[0]['first'] <= s['at']['WIN_LOAD'] and r[0]['last'] == r[0]['done'] == s['go'] and r[0]['open'] is None and r[0]['writes']
    assert r[0]['limit'] == 16                                                               # 8 requests of 1 or 2 words
    ctx = dict(fixtures='none', layer='L0', svc_timing_profile='closing_allq')
    job.window_wait = None                                                                    # the synthetic job was not dated for a bound die
    with pytest.MonkeyPatch.context() as m:                                                   # the lowering hands the same readers to the compiler
        m.setattr(L, '_CACHE', {}), m.setattr(L, 'build', lambda *a, **k: (job, s))
        assert L.lower(None, dict(op='attn.own_row_write'), ctx)['hbm_readers'] == r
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
    for line in ('eng_window.check(prog.engram_starts, prog.hbm_readers)', "layer, prog.engram_starts, prog.hbm_readers, sched.get('token_edge'), wl, eng_window.unlisted(sched['ops'], prog.hbm_readers))", 'token_edge=math.floor(t0)',
                 "engram_wait_check(sched['ops'], LENG, xmid_plan)", 'man.update(eng_window.add_limit(man, prog.engram_starts))'):
        assert text.count(line) == 1
