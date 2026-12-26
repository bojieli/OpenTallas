"""service job numbers: two pending jobs never share the low 7 bits of their rows"""
import inspect
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import svc_job_numbers as S  # noqa: E402


def job(row, issue, end, **k):
    return dict(row=row, issue=issue, end=end, what=f'job {row}', **k)


def test_rows_that_never_wait_together_may_share_a_number():
    assert S.check([job(5, 0, 100), job(133, 101, 200), job(6, 50, 150)]) == 2
    assert S.check([job(133, 101, 200), job(5, 0, 100)]) == 1                 # the order of the list does not matter


@pytest.mark.parametrize('a,b', [(job(5, 0, 100), job(133, 100, 200)), (job(133, 40, 60), job(5, 0, 100)), (job(5, 0, None), job(133, 10 ** 6, 10 ** 6 + 9)),
                                 (job(0, 0, 9), job(1024, 3, 4))])
def test_two_pending_jobs_with_equal_low_bits_stop(a, b):
    with pytest.raises(ValueError, match='same low 7 bits'):
        S.check([a, b])


def test_the_neighbour_number_is_free():
    assert S.check([job(5, 0, 100), job(134, 10, 90), job(4, 10, 90)]) == 3


def test_a_repeated_row_waits_for_its_last_job():
    assert S.check([job(9, 0, 50, repeat=dict(count=4, distance=51))]) == 1
    with pytest.raises(ValueError, match='is issued again at edge 50, the job of edge 0 ends at 50'):
        S.check([job(9, 0, 50, repeat=dict(count=4, distance=50))])
    with pytest.raises(ValueError, match='no known end'):
        S.check([job(9, 0, None, repeat=dict(count=2, distance=10 ** 6))])


def test_a_repeated_row_meets_another_row_in_its_third_turn():
    with pytest.raises(ValueError, match='row 9'):
        S.check([job(9, 0, 50, repeat=dict(count=4, distance=100)), job(137, 220, 230)])


def test_nine_pending_jobs_stop():
    rows = [job(i, i, 100) for i in range(9)]
    assert S.check(rows[:8]) == 8
    with pytest.raises(ValueError, match='9 service jobs pending'):
        S.check(rows)


def test_every_header_carries_the_number_of_the_job():
    assert S.check([job(133, 0, 9, headers=[5, 128 + 5])]) == 1             # bit 7 is the slot
    with pytest.raises(ValueError, match='carries number 4, the job 5'):
        S.check([job(133, 0, 9, headers=[5, 4])])


@pytest.mark.parametrize('bad', [job(-1, 0, 9), job('5', 0, 9), job(5, 0.5, 9), job(5, 10, 9), job(5, 0, 9, repeat=dict(count=0, distance=5)),
                                 job(5, 0, 9, repeat=dict(count=2))])
def test_unusable_rows_stop(bad):
    with pytest.raises(ValueError):
        S.check([bad])


def layer(rows=1, done=((1700,), (1680,)), tag=3):
    header = tag << 495
    ev = [dict(kind='SVCDONE', inst=f'u{i}', cycle=c) for i, cc in enumerate(done) for c in cc]
    ev.append(dict(kind='QF', inst='u0', words=[[10, f'{header << 1 | 1:x}', 'f'], [11, f'{(1 << 512) - 1:x}', 'f']]))
    rr = [dict(eng=0, issue=0)] * 3 + [dict(eng=4, issue=20 + n, what='svc') for n in range(rows)]
    return [(1000, None, (rr, None, None))], ev


def test_rows_of_a_layer_with_dates_and_headers():
    r, = S.of_layer(*layer(done=((1700.5,), (1680,))), 4)
    assert r == dict(row=3, issue=1020, end=1701, what='svc', headers=[3])


def test_a_layer_with_a_wrong_header_stops():
    with pytest.raises(ValueError, match='carries number 2, the job 3'):
        S.of_layer(*layer(done=((1700,), (1680,)), tag=2), 4)


@pytest.mark.parametrize('kw', [dict(rows=2, done=((1700,), (1680,))), dict(done=((1700,),)), dict(done=((1700, 1800), (1680,)))])
def test_an_end_that_belongs_to_no_single_job_is_unknown(kw):
    assert {r['end'] for r in S.of_layer(*layer(**kw), 4)} == {None}


def test_layers_of_a_die_are_checked_together(tmp_path, capsys):
    for name, rows in (('a', [job(5, 10, 500)]), ('b', [job(5, 10, 500)]), ('old', None)):
        (tmp_path / name).write_text(json.dumps(dict(svc_rows=rows) if rows else {}))
    a, b = str(tmp_path / 'a'), str(tmp_path / 'b')
    assert S.main([a, f'491:{b}']) == 0 and 'at most 1 pending' in capsys.readouterr().out
    assert S.main([a, f'490:{b}']) == 1
    assert S.main([a, str(tmp_path / 'old')]) == 2 and 'compiled before this rule' in capsys.readouterr().err
    assert S.main([]) == 2


def test_the_compiler_checks_every_layer_and_writes_the_rows():
    import dv_layer_compile as DC
    src = inspect.getsource(DC.compile_layer)
    at = src.index("svc_job_numbers.of_layer(jobs, prog.events, ENG['SVC'])")
    assert src.index('svc_tag=need.pop()') < at < src.index("(out / 'prog/calendar.json').write_text") and 'svc_rows=svc_rows' in src
