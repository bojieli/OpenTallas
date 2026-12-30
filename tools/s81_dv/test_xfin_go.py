"""The compiler stops on a finish-core go that would cut off the Engram totals before it (hand-made programmes)."""
import json
from types import SimpleNamespace

import pytest

import dv_layer_compile as D
from layer_prog import xfin_go as X

LAST, TO_CORE = 1644, 9         # totals of the go that arrives at 1100
TOTALS = LAST - 4 - TO_CORE     # first arrival that keeps all of them without ECQ
FIRST = LAST - 2 - TO_CORE      # first arrival that also hides no fault of the last result, without options


def prog(second, second_eng=False, date=LAST, inst='u_s_0N', second_inst='u_s_0N'):
    pay = [D.ctl_payload(0xFFFF, 1, 0, D.xfin_go(1, eng=True, eng_scale=2)), D.ctl_payload(0xFFFF, 1, 0, D.xfin_go(1, eng=second_eng)),
           D.ctl_payload(0xFFFF, 5, 0, 0)]
    ev = [dict(cycle=c, inst=i, port='ri_e', dir='in', kind='CTL', tag=t, payload=f'template {n}')
          for c, i, t, n in ((1100, inst, 'eng.XFIN_GO', 0), (1200, inst, 'x.GAIN', 2), (second, second_inst, 'ffn.XFIN_GO', 1),
                               (second - 5, second_inst, 'ffn.NORMR.k4', 2))]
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
    for second in (FIRST - 1, TOTALS):
        with pytest.raises(ValueError, match=f'hides a late core fault.*{FIRST - second} too early after Engram go'):
            X.check(prog(second, eng))
    with pytest.raises(ValueError, match='cuts off Engram totals.*1 too early.*ECQ off'):
        X.check(prog(TOTALS - 1, eng))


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


def test_ejq_needs_two_cycles_more(monkeypatch):
    X.check(prog(FIRST))
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'OT_S81DV_EJQ')
    assert X.check(prog(FIRST + 2))[0]['next_go_not_before'] == FIRST + 2
    with pytest.raises(ValueError, match='hides a late core fault.*1 too early'):
        X.check(prog(FIRST + 1))
    with pytest.raises(ValueError, match='cuts off Engram totals.*1 too early.*EJQ on'):
        X.check(prog(TOTALS + 1))


@pytest.mark.parametrize('where', ['list', 'manifest', 'row'])
def test_ecq_needs_one_cycle_more(where, tmp_path, monkeypatch):
    X.check(prog(FIRST))
    _ecq(where, tmp_path, monkeypatch)
    dlv = 4 if where == 'list' else 0                                # this list also has DLV5
    with pytest.raises(ValueError, match='cuts off Engram totals.*1 too early.*ECQ on'):
        X.check(prog(TOTALS))
    with pytest.raises(ValueError, match='hides a late core fault.*1 too early'):
        X.check(prog(FIRST + dlv))
    X.check(prog(FIRST + dlv + 1))


def test_options_behind_the_core_do_not_move_the_limit(monkeypatch):
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', 'OT_S81DV_XF_RLV5,OT_S81DV_EOQ,OT_S81DV_RSTQ')
    assert X.check(prog(FIRST))[0]['next_go_not_before'] == FIRST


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


def test_slices_are_separate():
    X.check(prog(1300, second_inst='u_s_1N'))
    p = prog(1300); p.events = p.events[1:]; p.eng_totals = []
    assert [(r['inst'], r['go'], r['mode']) for r in X.check(p)] == [('u_s_0N', 1300, 'NORM')]


def test_explicit_payload_word_is_read():
    p = prog(FIRST - 1); e = p.events[2]; e['payload186'] = f'{p.templates[1]:x}'; e['payload'] = 'entry word'
    with pytest.raises(ValueError, match='1 too early'):
        X.check(p)



T29 = 'OT_S81DV_XF_DLV5,OT_S81DV_XF_RLV5,OT_S81DV_EOQ,OT_S81DV_ECQ,OT_S81DV_RSTQ'


@pytest.mark.parametrize('eng', [False, True])
@pytest.mark.parametrize('defs,add', [(T29 + ',OT_S81DV_XF_FLV5', 8), (T29 + ',OT_S81DV_XF_FLV4', 7), (T29, 3), ('OT_S81DV_XF_DLV5', 2), ('OT_S81DV_XF_FLV1', -1), ('OT_S81DV_DLQ,OT_S81DV_XF_FLV5', 4)])
def test_late_engram_fault(monkeypatch, defs, add, eng):
    """the bench: DLV5 RLV5 EOQ ECQ FLV5, last total without options at 544, a fault of the last result is seen from go distance 552 on"""
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', defs)
    first = LAST + add - TO_CORE
    assert X.check(prog(first, eng))[0]['next_go_not_before'] == first
    with pytest.raises(ValueError, match='hides a late core fault.*1 too early after Engram go'):
        X.check(prog(first - 1, eng))
    with pytest.raises(ValueError, match='cuts off Engram totals'):
        X.check(prog(TOTALS - 1, eng))


def norms(second, normr=True, spread=0):
    """a norm go at 1100 in one slice, another slice's NORMRs spread cycles later, then the next go"""
    p = prog(second, date=None); p.templates[0] = D.ctl_payload(0xFFFF, 1, 0, D.xfin_go(1))
    p.events[0]['tag'] = 'attn.XFIN_GO'
    if normr:
        p.events += [dict(cycle=1095 + d, inst=i, port='ri_e', dir='in', kind='CTL', tag='attn.NORMR.k4', payload='template 2')
                     for i, d in (('u_s_0N', 0), ('u_s_1S', spread))]
    return p


@pytest.mark.parametrize('spread', [0, 40])
def test_late_norm_fault(monkeypatch, spread):
    base = 1095 + spread + D.BEAT['go_to_partial_normr'] + D.XFIN['dl'] + D.XFIN['collector'] + D.XFIN['last_partial_to_rstd']
    for defs, add in (('none', 0), (T29, 4), (T29 + ',OT_S81DV_XF_FLV5', 9)):          # ECQ does not touch a norm
        monkeypatch.setenv('OT_S81_SELECTED_DEFINES', defs)
        first = base - 2 + add
        rows = X.check(norms(first, spread=spread))
        assert [(r['go'], r['mode']) for r in rows] == [(1100, 'NORM'), (first, 'NORM')] and rows[0]['next_go_not_before'] == first
        p = norms(first, spread=spread); p.events = p.events[:2] + p.events[4:]        # one single norm go: it binds the next programme
        assert X.check(p) == [dict(inst='u_s_0N', go=1100, mode='NORM', next_go_not_before=first)]
        with pytest.raises(ValueError, match='hides a late core fault.*1 too early after norm go attn.XFIN_GO'):
            X.check(norms(first - 1, spread=spread))
    with pytest.raises(ValueError, match='no NORMR near it'):
        X.check(norms(first + 5000, normr=False))
    p = norms(first, normr=False); p.events = p.events[:2]
    with pytest.raises(ValueError, match='no NORMR near it'):        # the last go of a programme too
        X.check(p)


def test_last_norm_after_an_engram_go_has_its_row():
    rows = X.check(prog(FIRST))
    assert [r['mode'] for r in rows] == ['ENG', 'NORM']
    base = FIRST - 5 + D.BEAT['go_to_partial_normr'] + D.XFIN['dl'] + D.XFIN['collector'] + D.XFIN['last_partial_to_rstd']
    assert rows[1]['next_go_not_before'] == base - 2


def test_late_fault_reads_plan_rows(tmp_path, monkeypatch):
    (tmp_path / 'p.json').write_text(json.dumps(dict(partition_types=dict(t=dict(verilog_defines=['OT_S81DV_XF_DLV5', 'OT_S81DV_XF_FLV5'])),
                                                     partitions=[dict(name='s_5S_C', type='t')])))
    monkeypatch.setenv('OT_S81_TYPE_DEFINES_PLAN', str(tmp_path / 'p.json'))
    X.check(prog(LAST + 7 - TO_CORE))
    with pytest.raises(ValueError, match='hides a late core fault'):
        X.check(prog(LAST + 6 - TO_CORE))


def test_the_compiler_calls_it(monkeypatch):
    """compile_layer runs the check on the finished event list"""
    import inspect
    src = inspect.getsource(D.compile_layer)
    assert src.index('row_ctl_events(die, prog)') < src.index('xfin_go_check(prog)') < src.index('files = {}')
