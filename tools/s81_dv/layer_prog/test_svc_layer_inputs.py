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
