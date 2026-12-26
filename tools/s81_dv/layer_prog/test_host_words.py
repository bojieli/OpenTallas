"""Host words that must not reach a die twice (host_words.py)."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import dv_layer_compile as D  # noqa: E402
import host_words as W  # noqa: E402

LENGTH, ROW, TEMPLATE = D.csr_len(3), D.csr_pw(5, 1 << 26 | 77), D.csr_template(3, 99)
BEGIN, SEAL = D.csr_pw(0, 3 << 26 | 9), D.csr_pw(0, 3 << 26 | 1 << 25 | 9)
G = D.csr_gunit(7, 123)
ID = [('LOAD', 'a'), ('BODY', 'a'), ('COMMIT', 'a')]
KS = ('KS', 11)
OVER = ('RESULT', 11)


def head(count, mode=0):
    return D.host_word(1, count << 240 | mode)


def data(value=0):
    return D.host_word(2, value)


GOOD = [*ID, LENGTH, BEGIN, ROW, TEMPLATE, G, head(2), data(5), data(5), head(1), data(5), SEAL, KS]


def twice(x):
    i = GOOD.index(x)
    return GOOD[:i + 1] + GOOD[i:]


def stops(items, text):
    with pytest.raises(ValueError, match='HOST_WORDS: .*' + text):
        W.check(items)


def causes(items):
    return [g['cause'] for g in W.check(items)]


def test_good_programme_passes():
    assert W.check(GOOD) == [] and W.check([]) == []


# ---- the table: refuse
def test_second_seal_stops():
    stops(twice(SEAL), 'second SEAL')
    stops(GOOD[:-1] + [G + (1 << 9), SEAL, KS], 'second SEAL')


def test_second_data_header_stops():
    stops(twice(head(2)), 'job starts while 2 data words of 2 headers')
    stops(twice(head(2))[:-1], '2 data words of 2 headers are missing')
    stops(GOOD[:-1] + [head(1)], '1 data words')


def test_too_much_data_stops():
    stops(GOOD[:-2] + [data(5)] + GOOD[-2:], 'more data words than')


def test_second_start_of_the_same_job_stops():
    stops(twice(KS), 'started twice')
    stops(GOOD + [('KS', 12), KS], 'started twice')


def test_second_g_unit_row_stops():
    stops(twice(G), 'G unit row 7 is sent twice')
    stops(GOOD[:-1] + [D.csr_gunit(7, 5), KS], 'G unit row 7')      # another value for the same row


# ---- the table: allow
@pytest.mark.parametrize('word', [LENGTH, BEGIN, ROW, TEMPLATE])
def test_harmless_words_pass_twice(word):
    assert W.check(twice(word)) == []


def test_new_load_with_its_own_data_passes():
    assert W.check(GOOD[:-2] + [head(2), data(5), data(5)] + GOOD[-2:]) == []


def test_other_job_passes():
    assert W.check(GOOD + [('KS', 12)]) == []


# ---- templates: seqhost gives no fault when one is missing or old, and nothing reads them back
def programme(arg, eng=0, i=2):
    return [LENGTH, BEGIN, *[D.csr_pw(a, d) for a, d in D.pw_row_words(i, D.pack_row(9, 5, eng, arg))], SEAL]


@pytest.mark.parametrize('eng', [0, 1, 2])
def test_start_without_a_template_of_its_rows_stops(eng):
    p = programme(1 << 7 | 3, eng)                          # arg bit 7 is the context, not the template
    assert W.check(p + [TEMPLATE, KS]) == []
    stops(p + [KS], r'without its templates \[3\]')
    stops(p + [D.csr_template(4, 99), KS], r'without its templates \[3\]')


@pytest.mark.parametrize('eng', [4, 14, 15])
def test_other_engines_name_no_template(eng):
    assert W.check(programme(3, eng) + [KS]) == []


def test_new_position_needs_all_its_templates_again():
    rows = [w for k in range(3) for w in programme(k, i=k)[2:5]]
    load = [LENGTH, BEGIN, *rows, SEAL, *[D.csr_template(k, 7) for k in range(3)]]
    assert causes(load + [KS, OVER, *load, ('KS', 12)]) == [W.LAST_ROW]
    stops(load + [KS, OVER, *load[:-1], ('KS', 12)], r'without its templates \[2\]')
    stops(load + [KS, ('KS', 12)], r'without its templates \[0, 1, 2\]')
    short = [D.csr_len(2), BEGIN, *rows, SEAL, *load[-3:-1]]
    assert W.check(short + [KS]) == []                      # row 2 is behind the end of the programme
    first = load + [('KS', 11, 'p0'), TEMPLATE]
    assert causes(first + [('KS', 13, 'p0')]) == [W.SPLIT]   # part of the same position: the others are still there
    stops(load[:-1] + [('KS', 11, 'p0')], r'without its templates \[2\]')
    stops([LENGTH, BEGIN, SEAL, ('KS', 11, 'p0'), *load[:-1], ('KS', 13, 'p0')], r'without its templates \[2\]')


# ---- numbers seqhost does not hold (simulated: row 128 overwrites row 0 without a fault)
def raw(op, value, a=0):
    return D.host_word(0, op | value << 32 | a << 96)


def test_number_above_the_store_stops():
    last = raw(0x10, 1 << 26 | 77, 127)
    assert last == D.csr_pw(127, 1 << 26 | 77) and W.check([raw(0x11, 128), BEGIN, last, raw(0x13, 0) | 127 << 9, SEAL]) == []
    for a in (128, 256, 896, 1024):
        stops([LENGTH, BEGIN, raw(0x10, 1 << 26 | 77, a)], 'overwrites another')
    stops([D.host_word(0, 0x13 | 128 << 8)], 'overwrites another')
    for n in (0, 129, 256, 257):
        stops([raw(0x11, n)], f'programme of {n} rows')


def test_encoders_do_not_cut_a_number():
    for f, bad in ((lambda n: D.csr_pw(n, 1), 128), (lambda n: D.csr_template(n, 1), 128), (D.csr_len, 256)):
        f(bad - 1)
        for n in (bad, -1):
            with pytest.raises(AssertionError):
                f(n)


# ---- identity set
def test_identity_set_is_repeated_as_a_whole_only():
    assert W.check(ID + GOOD) == []
    for k in range(3):
        stops(GOOD[:k + 1] + GOOD[k:], 'outside a whole identity set')
    for some in ([ID[0]], ID[:2]):
        stops(GOOD[:-1] + some + [KS], 'is interrupted')
        stops(GOOD + some, 'ends before')
    stops([ID[0], ID[1], ('COMMIT', 'b')] + GOOD[3:], 'outside a whole identity set')
    stops([ID[0], ID[2]] + GOOD[3:], 'outside a whole identity set')


# ---- second programme
def test_second_programme_passes_and_second_identity_is_a_gap():
    second = [BEGIN, ROW, SEAL, KS]
    assert causes(GOOD + [OVER] + second[:-1] + [('KS', 12)]) == [W.LAST_ROW]
    assert causes(GOOD + second) == [W.SPLIT]                       # same job: next part of a split position
    assert causes(GOOD + [(k, 'b') for k, _ in ID]) == [W.SECOND_IDENTITY]
    stops(GOOD + [OVER, SEAL], 'SEAL without a new BEGIN')
    stops(ID + [(k, 'b') for k, _ in ID] + GOOD[3:], 'second identity before')
    stops(GOOD + [OVER] + second + [KS], 'started twice')


def test_g_unit_row_after_a_start_is_a_gap():
    assert causes(GOOD + [OVER, G, ('KS', 12)]) == [W.LAST_ROW, W.G_ROW_AGAIN]
    stops(GOOD + [OVER, G, G], 'G unit row 7')


# ---- load words only after the end of all jobs
@pytest.mark.parametrize('word', [BEGIN, ROW, TEMPLATE, SEAL, LENGTH, G])
def test_load_word_while_a_job_runs_stops(word):
    stops(GOOD + [word], 'load word while 1 started jobs are not over')
    stops(GOOD + [('KS', 12), OVER, word], 'load word while 1 started jobs')
    stops(GOOD + [('KS', 12), word], 'load word while 2 started jobs')


def test_template_after_the_result_passes():
    assert causes(GOOD + [OVER, TEMPLATE, ('KS', 12)]) == [W.LAST_ROW]
    assert causes(GOOD + [('KS', 12), OVER, ('RESULT', 12), OVER, TEMPLATE]) == [W.LAST_ROW]


def test_result_not_stated_stops():
    none = ('RESULT', None)
    stops(GOOD + [none, TEMPLATE, ('KS', 12)], 'load word while 1 started jobs are not over, no RESULT stated')
    assert causes(GOOD + [OVER, none, TEMPLATE]) == [W.LAST_ROW]


def test_part_of_a_split_position():
    first, second = GOOD[:-1] + [('KS', 11, 'p0')], [TEMPLATE, ('KS', 11, 'p1')]
    assert causes(GOOD[:-1] + [('KS', 11, 'p0'), TEMPLATE, ('KS', 12, 'p0')]) == [W.SPLIT]
    stops(first + second, 'load word while 1')                      # names decide, not the descriptor
    stops(GOOD[:-1] + [('KS', 10, 'q'), ('KS', 11, 'p0'), TEMPLATE, ('KS', 12, 'p0')], 'load word while 1')


def test_result_of_an_unknown_job_stops():
    stops([OVER] + GOOD, 'was not started')
    stops(GOOD + [('RESULT', 12)], 'was not started')


def test_seal_alone_after_the_end_stops():
    stops(GOOD + [OVER, SEAL], 'SEAL without a new BEGIN')
    stops(GOOD + [OVER, TEMPLATE, SEAL], 'SEAL without a new BEGIN')
    assert causes(GOOD + [OVER, ROW, SEAL, ('KS', 12)]) == [W.LAST_ROW]        # one row anew, the others stay


# ---- data headers
def test_headers_ahead_of_their_data():
    assert W.check([head(1)] * 4 + [data()] * 4) == []
    stops([head(1)] * 5 + [data()] * 5, 'more than 4 data headers')
    assert W.check([head(3, mode) for mode in (0, 2, 3)] + [data()] * 9) == []


@pytest.mark.parametrize('word,text', [(head(0), 'mode 0 and 0 data words'), (head(1, 1), 'mode 1'), (D.host_word(3, 1), 'class 3'), (2, 'no valid'), (1 << 515 | 1, 'no valid'),
                                       (True, 'no valid'), (('STOP', 1), 'no valid')])
def test_wrong_words_stop(word, text):
    stops([word], text)


def test_other_words():
    end = D.host_word(0, 0x02)
    assert W.check([end]) == [] and causes([end, end]) == [W.NO_RULE]


# ---- read in the source: the seal is lost
@pytest.mark.parametrize('word,text', [(BEGIN, 'takes the seal away'), (ROW, 'takes the seal away'), (D.csr_len(4), 'other length')])
def test_word_after_the_seal_stops(word, text):
    stops(GOOD[:-1] + [word, KS], text)
    stops(GOOD + [OVER, word, ('KS', 12)], 'without a sealed programme')


def test_after_the_seal():
    assert W.check(GOOD[:-1] + [LENGTH, TEMPLATE, KS]) == []
    stops(GOOD[:3] + [KS], 'without a sealed programme')


# ---- slot table 0x15 / 0x16
def cfg(op, value):
    return D.host_word(0, op | (1 << 25 | value) << 32)


def slot_table(gaps):
    slots = 47 if len(gaps) == 1 else len(gaps)
    events = [[cfg(0x16, k), cfg(0x16, 1 << 21 | 100 + k)] + [cfg(0x16, 2 << 21 | s) for s in range(slots)] for k in range(8)]
    return [cfg(0x15, g) for g in gaps] + [cfg(0x15, 1 << 24 | 79)] + [w for e in events for w in e]


@pytest.mark.parametrize('gaps', [[152], [152, 152, 152], [152] * 47])
def test_slot_table(gaps):
    mu = slot_table(gaps)
    assert W.check(ID + mu + GOOD[3:]) == [] and W.check(mu) == []
    for i in (0, len(gaps), len(gaps) + 1, len(gaps) + 2, len(gaps) + 3):   # gap, return time, event, delay, attribute
        stops(ID + mu[:i + 1] + mu[i:] + GOOD[3:], 'slot table')
        stops(mu[:i + 1] + mu[i:], 'slot table')
    for w in (mu[0], mu[-1]):
        stops(ID + mu + GOOD[3:] + [w], 'after the first start')
        stops(GOOD + [w], 'after the first start')
