"""pv_date_gate: real bench logs (words without their data) against the compiler's tables, and each kind of fault on its own"""
import gzip
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pv_date_gate as G  # noqa: E402

SVC = HERE / 'svc'
LOGS = json.loads(gzip.decompress((SVC / 'pv_date_logs.json.gz').read_bytes()))['logs']      # name -> lines PROG / PV / END / EF / UPF
T = {p: SVC / f'pv_dates_{p}.tsv' for p in ('T28', 'T29')}


def log(tmp_path, lines):
    f = tmp_path / 'run.log'
    f.write_text('\n'.join(lines) + '\n')
    return f


@pytest.mark.parametrize('plan', ['T28', 'T29'])
@pytest.mark.parametrize('run', ['o0', 'o1'])                # o1: the bench starts one cycle earlier, the dates stay
def test_nominal_runs_pass(tmp_path, plan, run):
    lines = LOGS[f'{plan}_{run}']
    assert sum(x.startswith('PV ') for x in lines) == 2 * (2 * 320 + 192)
    assert G.check(T[plan], log(tmp_path, lines)) == []


@pytest.mark.parametrize('plan', ['T28', 'T29'])
@pytest.mark.parametrize('run,sid', [('pad_s4m1', 4), ('pad_s2p1', 2)])
def test_a_pad_one_cycle_off_fails_though_the_hardware_is_silent(tmp_path, plan, run, sid):
    lines = LOGS[f'{plan}_{run}']
    assert lines[-1].startswith('END') and not [x for x in lines if x.split()[0] in ('EF', 'UPF')]
    assert sum(x.startswith('PV ') for x in lines) == 1664   # no word is missing: only its cycle tells
    err = G.check(T[plan], log(tmp_path, lines))
    for k in (0, 1):
        assert any(e.startswith(f'slice {sid} pass{k} at entry 5: no word at 1 dated') for e in err)
    assert any('2 words at cycles without a date' in e for e in err)
    assert not [e for e in err if e.startswith('slice') and not e.startswith(f'slice {sid} ')]


def pv(lines):
    return [i for i, x in enumerate(lines) if x.startswith('PV ')]


def shifted(lines, idx, by):
    out = list(lines)
    for i in idx:
        _, e, c = out[i].split()
        out[i] = f'PV {e} {int(c) + by}'
    return out


@pytest.mark.parametrize('by', [-1, 1])
def test_every_word_moved_together_fails(tmp_path, by):
    """the case a nominal log cannot show: all words of the run are beside their dates"""
    lines = LOGS['T29_o0']
    assert G.check(T['T29'], log(tmp_path, shifted(lines, pv(lines), by)))


def test_missing_extra_and_double_word(tmp_path):
    lines = LOGS['T29_o0']
    i = pv(lines)
    assert G.check(T['T29'], log(tmp_path, lines[:i[700]] + lines[i[700] + 1:]))
    assert G.check(T['T29'], log(tmp_path, ['PV 5 5000'] + lines))
    assert G.check(T['T29'], log(tmp_path, [lines[i[3]]] + lines))
    assert any('entry 7' in e for e in G.check(T['T29'], log(tmp_path, ['PV 7 3000'] + lines)))


def test_slice_without_words(tmp_path):
    lines = LOGS['T29_o0']
    want, last = G.load(T['T29'])
    off = 65
    gone = {f'PV {e} {c + off}' for e, w in want.items() for c, (s, _) in w.items() if s == 9}
    assert len(gone) == 104
    err = G.check(T['T29'], log(tmp_path, [x for x in lines if x not in gone]))
    assert 'slice 9 has no word at any of its dates' in err and not [e for e in err if e.startswith('slice') and ' 9 ' not in e]


def test_no_end_and_faults(tmp_path):
    lines = LOGS['T29_o0']
    assert G.check(T['T29'], log(tmp_path, [x for x in lines if not x.startswith('END')])) == ['the run has no END']
    assert G.check(T['T29'], log(tmp_path, ['UPF 10 face 0'] + lines)) == ['1 faults']
    assert G.check(T['T29'], log(tmp_path, ['EF 10 slice 0'] + lines)) == ['1 faults']
    assert G.check(T['T29'], log(tmp_path, ['EF 10 slice 0', 'UPF 10 face 0'] + lines)) == ['2 faults']


def test_not_judged(tmp_path):
    lines = LOGS['T29_o0']
    no = [x for x in lines if not x.startswith('PROG')]
    for bad in (no, lines + [x for x in lines if x.startswith('PROG')], []):
        with pytest.raises(ValueError):
            G.check(T['T29'], log(tmp_path, bad))
    with pytest.raises(ValueError, match='ends at'):         # a run of another plan
        G.check(T['T28'], log(tmp_path, lines))
    half = tmp_path / 'half.tsv'
    half.write_text(''.join(x for x in T['T29'].read_text().splitlines(True) if '\t9\t' not in x))
    with pytest.raises(ValueError, match='16 slices'):
        G.load(half)


def test_two_words_with_one_date_make_the_table_unusable(tmp_path, capsys):
    rows = T['T29'].read_text().splitlines(True)
    i = [k for k, x in enumerate(rows) if x[0].isdigit()]
    f = rows[i[0]].split('\t')
    other = next(rows[k].split('\t') for k in i if rows[k].split('\t')[0] == f[0] and rows[k].split('\t')[1] != f[1])
    first = f[3].split('-')[0]
    # another slice at the same entry gets one word more, at a date that is taken
    bad = tmp_path / 'twice.tsv'
    bad.write_text(''.join(rows) + '\t'.join(other[:3] + [f'{first}-{first}\n']))
    with pytest.raises(ValueError, match=f'two words dated {first} at entry {f[0]}'):
        G.load(bad)
    run = log(tmp_path, LOGS['T29_o0'])
    assert G.main([str(bad), str(run)]) == 2 and 'NOT JUDGED' in capsys.readouterr().out


def test_exit_codes(tmp_path, capsys):
    f = [tmp_path / n for n in 'abc']
    for p, k in zip(f, ('T29_o0', 'T29_pad_s4m1', 'T28_o0')):
        p.write_text('\n'.join(LOGS[k]) + '\n')
    t = str(T['T29'])
    assert [G.main([t, str(p)]) for p in f] == [0, 1, 2]
    assert G.main([t, str(f[0]), str(f[1])]) == 1 and G.main([t, str(tmp_path / 'none')]) == 2 and G.main([t]) == 2
    # several logs in one call: the worst one decides, in any order
    for order, rc in (('ac', 2), ('ca', 2), ('bc', 2), ('cb', 2), ('acb', 2), ('cab', 2), ('ba', 1), ('ab', 1), ('aa', 0)):
        assert G.main([t] + [str(f['abc'.index(x)]) for x in order]) == rc, order
    capsys.readouterr()


@pytest.mark.parametrize('plan', ['T28', 'T29'])
def test_the_tables_are_what_the_compiler_dates_today(tmp_path, plan):
    """a change of a date in lower_svc has to come with new tables"""
    pytest.importorskip('svc_cycles', reason='the dates from the plan lanes come with PR #1445')
    c = json.loads((SVC / 'pv_dates_cycles.json').read_text())[plan]
    lanes = tmp_path / 'plan.txt'
    lanes.write_text(c['lanes'])
    (tmp_path / 'cycles.json').write_text(json.dumps(c['table']))
    G.make(tmp_path / 'new.tsv', tmp_path / 'cycles.json', lanes, 'x')
    body = lambda p: [x for x in p.read_text().splitlines() if not x.startswith('# ')]
    assert body(tmp_path / 'new.tsv') == body(T[plan])
