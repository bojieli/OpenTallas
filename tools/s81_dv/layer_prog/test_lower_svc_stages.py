"""SVC-STAGES: the compiler dates of the frozen common register-stage set of the 16 S81 service slices."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_svc as L  # noqa: E402

FULL = [f'OT_SVC_{k}={v}' for k, v in L.STAGE_SET.items()]


@pytest.fixture(autouse=True)
def _as_built():
    yield
    L.set_stage_dates(0)


def test_set_is_version_3():
    assert L.STAGE_SET == dict(SRX=16, XSX=12, PVX=13, SRL=16, WTX=12, TGX=10, LSX=15, SETAP_D=18, PTAP_D=14, SELX=15,
                               PBX=15, MWX=13, EIX=24)


def test_moves():
    m = L.stage_moves()
    assert m['PIO'] == 158 and m['P_ARR'] == 42 and m['KPV'] == 67     # P feed and arrival move by even counts (II = 2 slot)
    assert m['GW_ARR'] == 22 and m['SO_RETIRE'] == 10 and m['SO_WT'] == 12
    assert m['PIO'] % 2 == 0 and m['P_ARR'] % 2 == 0


def test_dates_apply_once_and_come_back():
    keys = [k for k in L.stage_moves() if k not in ('PIO', 'KPV')]
    base = {k: getattr(L, k) for k in keys}
    L.set_stage_dates(1)
    L.set_stage_dates(1)
    assert {k: getattr(L, k) - base[k] for k in keys} == {k: L.stage_moves()[k] for k in keys}
    L.set_stage_dates(0)
    assert {k: getattr(L, k) for k in keys} == base


def test_defines_all_or_nothing():
    assert L.stages_of_defines(['OT_SVC_ALLQ', 'OT_SVC_SRX=7']) == 0
    assert L.stages_of_defines(FULL + ['OT_SVC_SRXA=17803']) == 1
    for k in L.STAGE_SET:
        name = f'OT_SVC_{k}'
        with pytest.raises(ValueError, match=name):
            L.stages_of_defines([d for d in FULL if not d.startswith(name + '=')])
        with pytest.raises(ValueError, match=name):
            L.stages_of_defines([d for d in FULL if not d.startswith(name + '=')] + [f'{name}={L.STAGE_SET[k] + 1}'])


def test_profile():
    p, b = L.SERVICE_TIMING['closing_allq_stages1'], L.SERVICE_TIMING['closing_allq']
    assert p['pio'] - b['pio'] == 158 and p['kpv'] - b['kpv'] == 67 and p['stages'] == 1


def test_boot_cfg_offsets():
    g = [0, 1, 7, 127] + [t for t in range(12)]
    name, (w,) = L.boot_cfg(g)
    assert name == 'CFG.boot' and w >> 508 == 12 and w >> 170 & 1 == 1
    assert [w >> (58 + 7 * t) & 127 for t in range(16)] == g
    plain = L.hdr(12, 0, 0, spec=L.cfg_spec())
    assert plain >> 58 & ((1 << 113) - 1) == 0                       # a job's own CFG never touches offsets or phase
    assert w ^ plain == (1 << 170) | sum(x << (58 + 7 * t) for t, x in enumerate(g))
    for bad in (g[:15], g[:15] + [128], g[:15] + [-1], g[:15] + [1.0]):
        with pytest.raises(ValueError, match='GDX'):
            L.boot_cfg(bad)


def test_boot_cfg_pv_pads():
    g, p = list(range(16)), [127, 0, 25] + [3 * t for t in range(13)]
    (w,) = L.boot_cfg(g, pvd=p)[1]
    assert [w >> (171 + 7 * t) & 127 for t in range(16)] == p and [w >> (58 + 7 * t) & 127 for t in range(16)] == g
    assert w ^ L.boot_cfg(g)[1][0] == sum(x << (171 + 7 * t) for t, x in enumerate(p))      # nothing else moves, header included
    assert L.hdr(12, 0, 0, spec=L.cfg_spec()) >> 171 & ((1 << 112) - 1) == 0
    for bad in (p[:15], p[:15] + [128], p[:15] + [-1], p[:15] + [1.0]):
        with pytest.raises(ValueError, match='PVD'):
            L.boot_cfg(g, pvd=bad)
    with pytest.raises(ValueError, match='only together'):
        L.cfg_spec(pvd=p)
