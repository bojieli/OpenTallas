"""The compiler stops on a finish-core go that would cut off the Engram totals before it (hand-made programmes)."""
import json
from types import SimpleNamespace

import pytest

import dv_layer_compile as D
from layer_prog import xfin_go as X

LAST, TO_CORE = 1644, 9         # totals of the go that arrives at 1100
FIRST = LAST - 4 - TO_CORE      # first arrival that keeps all of them without ECQ


def prog(second, second_eng=False, date=LAST, inst='u_s_0N', second_inst='u_s_0N'):
    pay = [D.ctl_payload(0xFFFF, 1, 0, D.xfin_go(1, eng=True, eng_scale=2)), D.ctl_payload(0xFFFF, 1, 0, D.xfin_go(1, eng=second_eng)),
           D.ctl_payload(0xFFFF, 5, 0, 0)]
    ev = [dict(cycle=c, inst=i, port='ri_e', dir='in', kind='CTL', tag=t, payload=f'template {n}')
          for c, i, t, n in ((1100, inst, 'eng.XFIN_GO', 0), (1200, inst, 'x.GAIN', 2), (second, second_inst, 'ffn.XFIN_GO', 1))]
    p = SimpleNamespace(templates=pay, events=ev, eng_totals=[])
    if date is not None:
        p.eng_totals.append(dict(inst=inst, go=1100, go_to_core=TO_CORE, last_total=date))
    if second_eng:
        p.eng_totals.append(dict(inst=second_inst, go=second, go_to_core=TO_CORE, last_total=second + 600))
    return p


@pytest.fixture(autouse=True)
def env(monkeypatch):
    for k in ('OT_S81_TYPE_DEFINES_PLAN', 'OT_S81_SELECTED_SOURCE_ROOT', 'OT_S81_SELECTED_ASBUILT_MANIFEST'):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'none')


@pytest.mark.parametrize('eng', [False, True])
def test_limit_without_ecq(eng):
    assert X.check(prog(FIRST, eng))[0]['next_go_not_before'] == FIRST
    with pytest.raises(ValueError, match='cuts off Engram totals.*1 too early.*ECQ off'):
        X.check(prog(FIRST - 1, eng))


def _ecq(where, tmp_path, monkeypatch):
    if where == 'list':
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'OT_S81DV_XF_DLV5,OT_S81DV_ECQ')
    elif where == 'manifest':
        (tmp_path / 'a.json').write_text(json.dumps(dict(defines=['OT_S81DV_ECQ=1'])))
        monkeypatch.setenv('OT_S81_SELECTED_SOURCE_ROOT', str(tmp_path)); monkeypatch.setenv('OT_S81_SELECTED_ASBUILT_MANIFEST', 'a.json')
    else:
        (tmp_path / 'p.json').write_text(json.dumps(dict(partition_types=dict(t=dict(verilog_defines=['-DOT_S81DV_ECQ'])),
                                                         partitions=[dict(name='s_5S_C', type='t')])))
        monkeypatch.setenv('OT_S81_TYPE_DEFINES_PLAN', str(tmp_path / 'p.json'))


@pytest.mark.parametrize('where', ['list', 'manifest', 'row'])
def test_ecq_needs_one_cycle_more(where, tmp_path, monkeypatch):
    X.check(prog(FIRST))
    _ecq(where, tmp_path, monkeypatch)
    with pytest.raises(ValueError, match='1 too early.*ECQ on'):
        X.check(prog(FIRST))
    X.check(prog(FIRST + 1))


def test_other_options_do_not_move_the_limit(monkeypatch):
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'OT_S81DV_XF_DLV5,OT_S81DV_XF_RLV5,OT_S81DV_EOQ')
    X.check(prog(FIRST))


def test_missing_or_wrong_date_is_refused():
    for second in (FIRST - 1, FIRST + 5000):
        with pytest.raises(ValueError, match='no date of its last total'):
            X.check(prog(second, date=None))
    p = prog(FIRST); p.events = p.events[:2]; p.eng_totals = []         # the ENG go is the last one of the programme
    with pytest.raises(ValueError, match='no date of its last total'):
        X.check(p)
    with pytest.raises(ValueError, match='not after the go'):
        X.check(prog(FIRST, date=1100))
    p = prog(FIRST); p.eng_totals[0]['go'] = 1101
    with pytest.raises(ValueError, match='no date of its last total'):
        X.check(p)
    p = prog(FIRST); p.eng_totals.append(dict(p.eng_totals[0], go=1300))
    with pytest.raises(ValueError, match='without its go'):
        X.check(p)


def test_slices_are_separate_and_norm_goes_are_free():
    X.check(prog(1300, second_inst='u_s_1N'))
    p = prog(1300); p.events = p.events[1:]; p.eng_totals = []
    assert X.check(p) == []


def test_explicit_payload_word_is_read():
    p = prog(FIRST - 1); e = p.events[2]; e['payload186'] = f'{p.templates[1]:x}'; e['payload'] = 'entry word'
    with pytest.raises(ValueError, match='1 too early'):
        X.check(p)


def test_the_compiler_calls_it(monkeypatch):
    """compile_layer runs the check on the finished event list"""
    import inspect
    src = inspect.getsource(D.compile_layer)
    assert src.index('row_ctl_events(die, prog)') < src.index('xfin_go_check(prog)') < src.index('files = {}')
