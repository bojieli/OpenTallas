"""The layer compiler hands --svc-cycles / --svc-arrival to lower_svc.bound_inputs and refuses them where they cannot apply."""
import inspect
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import dv_layer_compile as DC  # noqa: E402
import lower_svc as L  # noqa: E402

STAGES = {f'OT_SVC_{k}={v}' for k, v in L.STAGE_SET.items()}
CLOSING = {'OT_ATTN_HCORE', 'OT_S81C_HCORE_CTLA', 'OT_S81C_HCORE_RST_TIMED', 'OT_SVC_ALLQ', 'OT_SVC_ENG_XS', 'OT_SVC_NATIVE_RT2_CALENDAR'}


@pytest.mark.parametrize('kw', [dict(svc_cycles='t.json'), dict(svc_arrival='r.json'), dict(svc_cycles='t.json', bound_data=dict(dir='b', manifest='m')),
                                dict(svc_cycles='t.json', fixtures='f')])
def test_inputs_without_a_bind_or_a_programme_stop(tmp_path, monkeypatch, kw):
    monkeypatch.setattr(DC, 'LAYERS', ())                                 # the profile check is not the subject here
    with pytest.raises(ValueError, match='need --bound-data'):
        DC.compile_layer('L00', tmp_path / 'out', tmp_path, **kw)
    assert not (tmp_path / 'out').exists()


def test_stage_set_selects_its_profile(tmp_path, monkeypatch):
    run = lambda prof: DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof, svc_cycles='t.json')
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(STAGES | CLOSING))
    with pytest.raises(ValueError, match='need --bound-data'):            # past the profile check
        run('closing_allq_stages1')
    with pytest.raises(ValueError, match='disagrees with selected source closing_allq_stages1'):
        run('closing_allq')
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted((STAGES | CLOSING) - {'OT_SVC_ENG_XS'}))
    with pytest.raises(ValueError, match='has dates only with'):
        run('closing_allq_stages1')


def test_new_arguments_are_last_and_every_recompile_passes_them_on():
    assert list(inspect.signature(DC.compile_layer).parameters)[-2:] == ['svc_cycles', 'svc_arrival']
    src = inspect.getsource(DC.compile_layer)
    assert src.count('return compile_layer(') == src.count('svc_cycles=svc_cycles, svc_arrival=svc_arrival)') == 2


def _layer(tmp_path, monkeypatch, prof, die):
    """compile_layer up to the first step behind the profile check (Die), which die() replaces"""
    defs = CLOSING | STAGES if prof == 'closing_allq_stages1' else CLOSING - {'OT_SVC_ENG_XS', 'OT_SVC_NATIVE_RT2_CALENDAR'}
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(defs))
    monkeypatch.setattr(DC, 'Die', die)
    DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof)


def _job(tmp_path, prof):
    """a real job of the profile: past its own profile check it reads the fixture, which this folder does not have"""
    return lambda tree: L.Job(tmp_path, timing_profile=prof, heads=8)


def test_job_refuses_the_dates_of_another_stage_set(tmp_path):
    assert L.SVC_STAGES == 0
    with pytest.raises(ValueError, match=r'closing_allq_stages1 needs set_stage_dates\(1\), active: 0'):
        L.Job(tmp_path, timing_profile='closing_allq_stages1', heads=8)
    L.set_stage_dates(1)
    try:
        with pytest.raises(ValueError, match=r'closing_allq needs set_stage_dates\(0\), active: 1'):
            L.Job(tmp_path, timing_profile='closing_allq', heads=8)
        with pytest.raises(FileNotFoundError, match='meta.json'):         # the matching pair gets past the check
            L.Job(tmp_path, timing_profile='closing_allq_stages1', heads=8)
    finally:
        L.set_stage_dates(0)


def test_layer_of_the_stage_set_builds_its_job_with_the_stage_dates(tmp_path, monkeypatch):
    prof = 'closing_allq_stages1'
    with pytest.raises(FileNotFoundError, match='meta.json'):
        _layer(tmp_path, monkeypatch, prof, _job(tmp_path, prof))
    assert L.SVC_STAGES == 0


def test_stage_dates_do_not_outlive_a_layer_that_stops(tmp_path, monkeypatch):
    dates = lambda: (L.SVC_STAGES,) + tuple(getattr(L, k) for k in L.stage_moves() if k not in ('PIO', 'KPV'))
    before, seen = dates(), []

    def stop(tree):
        seen.append(dates())
        raise RuntimeError('first layer stops')
    with pytest.raises(RuntimeError, match='first layer stops'):
        _layer(tmp_path, monkeypatch, 'closing_allq_stages1', stop)
    assert seen[0][0] == 1 and seen[0] != before and dates() == before
    with pytest.raises(FileNotFoundError, match='meta.json'):             # the next layer, without stages, in the same process
        _layer(tmp_path, monkeypatch, 'closing_allq', _job(tmp_path, 'closing_allq'))
    L.set_stage_dates(1)                                                  # dates a caller had set stay his
    try:
        with pytest.raises(RuntimeError):
            _layer(tmp_path, monkeypatch, 'closing_allq_stages1', stop)
        assert L.SVC_STAGES == 1
    finally:
        L.set_stage_dates(0)


def test_command_line_takes_the_new_options_only_for_a_layer_programme():
    assert {'svc_cycles', 'svc_arrival'} <= set(DC.MODE_OPTIONS['a layer programme'])
    assert not {'svc_cycles', 'svc_arrival'} & {o for m, v in DC.MODE_OPTIONS.items() if m != 'a layer programme' for o in v}


@pytest.mark.skipif(not hasattr(L, 'STAGE_T291'), reason='lower_svc without the T29.1 stage set')
def test_t291_stages_get_their_own_profile_and_dates(tmp_path, monkeypatch):
    """a die with the T29.1 stages must never be compiled with the dates of the frozen set alone"""
    monkeypatch.setattr(DC, 'LAYERS', ('L00',))
    monkeypatch.setattr(DC.XTIER, 'selected_defines', lambda: sorted(STAGES | CLOSING | {f'OT_SVC_{k}={v}' for k, v in L.STAGE_T291.items()}))
    seen = []
    monkeypatch.setattr(DC, 'Die', lambda tree: seen.append(L.SVC_STAGES) or L.Job(tmp_path, timing_profile='closing_allq_stages2', heads=8))
    run = lambda prof: DC.compile_layer('L00', tmp_path / 'out', tmp_path, fixtures=tmp_path, svc_timing_profile=prof)
    with pytest.raises(ValueError, match='closing_allq_stages1 disagrees with selected source closing_allq_stages2'):
        run('closing_allq_stages1')
    with pytest.raises(FileNotFoundError, match='meta.json'):
        run('closing_allq_stages2')
    assert seen == [2] and L.SVC_STAGES == 0
