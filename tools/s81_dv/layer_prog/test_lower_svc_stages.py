"""SVC-STAGES: the compiler dates of the frozen common register-stage set of the 16 S81 service slices."""
import importlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_svc as L  # noqa: E402
import svc_cycles as SC  # noqa: E402
import test_lower_svc_h8 as H8  # noqa: E402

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
    assert L.stages_of_defines(FULL + ['OT_SVC_SRXA=0xDB97']) == 1
    for k in L.STAGE_SET:
        name = f'OT_SVC_{k}'
        with pytest.raises(ValueError, match=name):
            L.stages_of_defines([d for d in FULL if not d.startswith(name + '=')])
        with pytest.raises(ValueError, match=name):
            L.stages_of_defines([d for d in FULL if not d.startswith(name + '=')] + [f'{name}={L.STAGE_SET[k] + 1}'])


T291 = [f'OT_SVC_{k}={v}' for k, v in L.STAGE_T291.items()]
# the service switches of the T29.1 as-built list (hub SVC-RTL/v8/asbuilt_rh5s_lo_rs__t5.TRIAL.json, 4455677d4038)
AS_BUILT = '''OT_S81C_HCORE_CTLA OT_S81C_HCORE_RST_TIMED OT_S81C_TILE_SELCOPY OT_SVC_ALLQ OT_SVC_ATT_LAND_SRAM OT_SVC_ATT_MEM_MACRO OT_SVC_BCAST
OT_SVC_CC_MASK=240 OT_SVC_CC_W=44442 OT_SVC_CORE_COPY OT_SVC_DIEPOS OT_SVC_EIX=24 OT_SVC_ENG_XS OT_SVC_GDX OT_SVC_GP=1076 OT_SVC_H8
OT_SVC_H8_REUSE_RT2 OT_SVC_LANDX=3 OT_SVC_LANDX_BANK OT_SVC_LSX=15 OT_SVC_MERGE_H4 OT_SVC_MERGE_PR=2 OT_SVC_MWX=13 OT_SVC_NATIVE_RT2_CALENDAR
OT_SVC_PBRA=8 OT_SVC_PBWA=9 OT_SVC_PBX=15 OT_SVC_PTAP_D=14 OT_SVC_PVQ_HEAD OT_SVC_PVQ_WR=4 OT_SVC_PVX=13 OT_SVC_SELX=15 OT_SVC_SETAP_D=18
OT_SVC_SOX_10=18 OT_SVC_SOX_12=1033 OT_SVC_SRL=16 OT_SVC_SRLO=7 OT_SVC_SRX=16 OT_SVC_SRXA=48384 OT_SVC_SRXB=2 OT_SVC_SRXO=4368 OT_SVC_TGX=10
OT_SVC_WQ_NE OT_SVC_WTX=12 OT_SVC_XSX=12 S81CTRL_SRAM_P192'''.split()
OWN_STAGES = ('OT_SVC_PVQ_WR=', 'OT_SVC_MERGE_PR=', 'OT_SVC_LANDX=', 'OT_SVC_LANDX_BANK', 'OT_SVC_SOX_10=', 'OT_SVC_SOX_12=')


def test_t291_list_is_set_2_and_its_frozen_part_set_1():
    assert L.stages_of_defines(AS_BUILT) == L.stages_of_defines(FULL + T291) == 2
    frozen = [d for d in AS_BUILT if not d.startswith(OWN_STAGES)]
    assert L.stages_of_defines([d for d in frozen if d not in L.SWITCH_NEEDS]) == 1


@pytest.mark.parametrize('name, stage', [('OT_SVC_WQ_NE', 'OT_SVC_LANDX'), ('OT_SVC_PVQ_HEAD', 'OT_SVC_PVQ_WR')])
def test_switch_without_the_stage_it_was_run_with_stops(name, stage):
    assert L.stages_of_defines(FULL + T291 + [name]) == 2
    with pytest.raises(ValueError, match=f'{name} without {stage}$'):
        L.stages_of_defines(FULL + [name])


def test_switch_given_twice():
    assert L.stages_of_defines(AS_BUILT + ['OT_SVC_PBWA=9', 'OT_SVC_GDX=1']) == 2          # the same value again: no question which counts
    for base in ([], AS_BUILT):
        for a, b in (('OT_SVC_PBWA=9', 'OT_SVC_PBWA=10'), ('OT_SVC_SRX=7', 'OT_SVC_SRX=16'), ('OT_SVC_LANDX=3', 'OT_SVC_LANDX')):
            with pytest.raises(ValueError, match='given twice with different values: ' + a.partition('=')[0] + '='):
                L.stages_of_defines([a] + base + [b])


@pytest.mark.parametrize('n', [4, 5, 8])
def test_address_copy_not_built_stops(n):
    rest = [d for d in AS_BUILT if not d.startswith('OT_SVC_PBWA=')]
    with pytest.raises(ValueError, match=f'no dates known for OT_SVC_PBWA={n}$'):
        L.stages_of_defines(rest + [f'OT_SVC_PBWA={n}'])


@pytest.mark.parametrize('name', ['OT_SVC_' + k for k in L.STAGE_T291])
def test_t291_stages_all_or_nothing(name):
    rest = [d for d in AS_BUILT if d.partition('=')[0] != name]
    for bad in (rest, rest + [f'{name}=7']):
        with pytest.raises(ValueError, match='not the T29.1 stages: ' + name + '='):
            L.stages_of_defines(bad)
    alone = next(d for d in T291 if d.partition('=')[0] == name)
    if name in L.DATE_NEUTRAL:
        return                                       # test_sox_pair_without_a_set
    with pytest.raises(ValueError, match='not the frozen common set'):    # without the set it has no dates either
        L.stages_of_defines(['OT_SVC_ALLQ', alone])


def test_sox_pair_without_a_set():
    released = ['OT_SVC_ALLQ', 'OT_SVC_ENG_XS', 'OT_SVC_SRX=7', 'OT_SVC_SOX_10=18', 'OT_SVC_SOX_12=1033']
    assert L.stages_of_defines(released) == 0
    for bad in (released[:-1], released[:-2] + released[-1:], released[:-1] + ['OT_SVC_SOX_12=7']):
        with pytest.raises(ValueError, match='not the T29.1 stages: OT_SVC_SOX_1'):
            L.stages_of_defines(bad)
    # a partial set stays refused with the pair next to it
    for part in ('OT_SVC_XSX=12', 'OT_SVC_SRX=16 OT_SVC_EIX=24', 'OT_SVC_PVQ_WR=4', 'OT_SVC_LANDX=3'):
        with pytest.raises(ValueError, match='not the frozen common set'):
            L.stages_of_defines(released + part.split() if 'SRX=16' not in part else
                                [d for d in released if d != 'OT_SVC_SRX=7'] + part.split())


@pytest.mark.parametrize('extra', ['OT_SVC_NEW_STAGE', 'OT_SVC_ATT_LOOPX', 'OT_SVC_ATT_K=1', 'OT_S81C_TILE_NEW'])
def test_unknown_switch_next_to_a_set_stops(extra):
    for base in (FULL, AS_BUILT):
        with pytest.raises(ValueError, match='no dates known for ' + extra):
            L.stages_of_defines(base + [extra])


def test_known_switch_with_another_value_stops():
    for name, ok in L.SVC_SWITCHES.items():
        rest = [d for d in AS_BUILT if d.partition('=')[0] != name]
        assert all(L.stages_of_defines(rest + [f'{name}={v}']) == 2 for v in ok)
        with pytest.raises(ValueError, match=f'no dates known for {name}=99'):
            L.stages_of_defines(rest + [f'{name}=99'])


def test_select_scan_stages_stop_with_and_without_a_set():
    for base in ([], ['OT_SVC_ALLQ'], AS_BUILT):
        for d in ('OT_SVC_SCANX', 'OT_SVC_SCANX_NG=2'):
            with pytest.raises(ValueError, match='no dates for the select-scan stages'):
                L.stages_of_defines(base + [d])


def test_moves_of_set_2_and_every_change_between_sets():
    keys = [k for k in L.stage_moves() if k not in ('PIO', 'KPV')]
    at = lambda: {k: getattr(L, k) for k in keys}  # noqa: E731
    seen = {0: at()}
    for on in (1, 2):
        L.set_stage_dates(on)
        seen[on] = at()
    assert {k: seen[2][k] - seen[1][k] for k in keys if seen[2][k] != seen[1][k]} == dict(W_SLACK=3, ROWS_SLACK=3, SEL_SCAN=3)
    for on in (0, 2, 1, 2, 0, 1, 0):
        L.set_stage_dates(on)
        L.set_stage_dates(on)
        assert at() == seen[on]
    with pytest.raises(ValueError):
        L.set_stage_dates(3)
    a, b = L.SERVICE_TIMING['closing_allq_stages1'], L.SERVICE_TIMING['closing_allq_stages2']
    assert b['kpv'] - a['kpv'] == 6 and b['pio'] == a['pio'] and b['stages'] == 2


def _programme(on):
    """the two-pass H8 job on nominal lanes with the dates of set `on`"""
    L.set_stage_dates(on)
    job = H8.synth(8)
    job.timing_profile = f'closing_allq_stages{on}'
    job.timing = L.SERVICE_TIMING[job.timing_profile]
    s = L.dated_schedule(job, 20, 900, 1700, H8.AG['j_w'], H8.AG['j_e'])
    s['issue'] = s['s_j'] - 2
    return L.finish(job, s, dict(H8.AG))


def test_programme_of_set_2_moves_only_the_pv_drain():
    a, b = _programme(1), _programme(2)
    for x, y in zip(a['passes'], b['passes']):
        assert [y[k] - y['go'] for k in ('pv_first', 'pv_last')] == [x[k] - x['go'] + 6 for k in ('pv_first', 'pv_last')]
        assert y['pio'] == x['pio'] and y['po'] == x['po'] and y['pvo'] == x['pvo'] + 6
    # pass 1 and the SO part wait for the P.V before them: 6 later per pass, nothing else
    assert b['passes'][0]['go'] == a['passes'][0]['go'] and b['passes'][1]['go'] == a['passes'][1]['go'] + 6
    assert b['at']['SMJ_SO'] == a['at']['SMJ_SO'] + 12
    # the words are the same but for PVO [31:16] of the two GO words
    differ = [x ^ y for (_, x), (_, y) in zip(sorted(a['words']), sorted(b['words'])) if x != y and x >> 484 == 0xd090800]
    assert len(a['words']) == len(b['words']) and len(differ) == 2 and not any(d & ~0xffff0000 for d in differ)


@pytest.mark.parametrize('prof', ['closing_allq_stages1', 'closing_allq_stages2'])
def test_stage_dates_only_for_8_head_slices(tmp_path, prof):
    L.set_stage_dates(L.SERVICE_TIMING[prof]['stages'])
    with pytest.raises(ValueError, match='proven only for 8-head slices'):
        L.Job(tmp_path, timing_profile=prof, heads=16)
    with pytest.raises(FileNotFoundError, match='meta.json'):             # 8 heads get past it, to the fixture this folder does not have
        L.Job(tmp_path, timing_profile=prof, heads=8)


def test_bench_call_refuses_a_provisional_table(tmp_path, monkeypatch):
    plan, tab = tmp_path / 'plan.json', tmp_path / 'cycles.json'
    plan.write_text('{}\n')
    built = []
    monkeypatch.setattr(L, 'build', lambda *a, **k: built.append(k['cycles']) or (_ for _ in ()).throw(KeyError('built')))
    path = {k: 0 for k in SC.PATH}
    rec = dict(schema=SC.SCHEMA, plan='test', plan_sha256=SC.plan_sha(plan), e_minus_w=0, adds=dict(PV_LAT_W=0, PV_LAT_E=0, PIO=0, P_ARR=0),
               pv_drift={s: 0 for s in SC.SIDS}, paths={s: path for s in SC.SIDS})
    call = ['--fixtures', str(tmp_path), '--out', str(tmp_path / 'o'), '--svc-cycles', str(tab), '--svc-plan', str(plan), '--heads', '8']
    tab.write_text(json.dumps(dict(rec, provisional=True)))
    with pytest.raises(ValueError, match='is provisional'):
        L.main(call)
    assert not built
    tab.write_text(json.dumps(rec))                                       # the same table without the mark is used
    with pytest.raises(KeyError, match='built'):
        L.main(call)
    assert built == [dict(table=str(tab), plan=str(plan))]


def test_softmax_tree_level():
    assert [L.tree_level(n) for n in (1, 2, 3, 8, 33, 40, 64)] == [0, 1, 2, 3, 6, 6, 6]
    assert L.tree_level(L.TR // 16) == L.so_schedule(0, L.TR // 16)['lt'] == L.LT_MAX    # the longest job there is
    for f in (L.tree_level, lambda n: L.so_schedule(0, n)):
        with pytest.raises(ValueError, match='65 vectors need tree level 7'):
            f(65)


def test_profile():
    p, b = L.SERVICE_TIMING['closing_allq_stages1'], L.SERVICE_TIMING['closing_allq']
    assert p['pio'] - b['pio'] == 158 and p['kpv'] - b['kpv'] == 67 and p['stages'] == 1


def test_boot_cfg_offsets():
    g = [0, 1, 7, 511] + [t for t in range(12)]
    name, (w,) = L.boot_cfg(g)
    assert name == 'CFG.boot' and w >> 508 == 12 and w >> 58 & 1 == 1
    assert [w >> (59 + 9 * t) & 511 for t in range(16)] == g
    plain = L.hdr(12, 0, 0, spec=L.cfg_spec())
    assert plain >> 58 & ((1 << 145) - 1) == 0                       # a job's own CFG never touches offsets or phase
    assert w ^ plain == (1 << 58) | sum(x << (59 + 9 * t) for t, x in enumerate(g))
    for bad in (g[:15], g[:15] + [512], g[:15] + [-1], g[:15] + [1.0]):
        with pytest.raises(ValueError, match='GDX'):
            L.boot_cfg(bad)


def test_boot_cfg_pv_pads():
    g, p = list(range(16)), [511, 0, 25] + [3 * t for t in range(13)]
    (w,) = L.boot_cfg(g, pvd=p)[1]
    assert [w >> (203 + 9 * t) & 511 for t in range(16)] == p and [w >> (59 + 9 * t) & 511 for t in range(16)] == g
    assert w ^ L.boot_cfg(g)[1][0] == sum(x << (203 + 9 * t) for t, x in enumerate(p))      # nothing else moves, header included
    assert L.hdr(12, 0, 0, spec=L.cfg_spec()) >> 203 & ((1 << 144) - 1) == 0
    for bad in (p[:15], p[:15] + [512], p[:15] + [-1], p[:15] + [1.0]):
        with pytest.raises(ValueError, match='PVD'):
            L.boot_cfg(g, pvd=bad)
    with pytest.raises(ValueError, match='only together'):
        L.cfg_spec(pvd=p)


# the attention types of the frozen T29.1 list (hub evidence SVC-RTL/v8-T291-FROZEN/t291_types.json a458dbb33781), one per different form
FROZEN_FORMS = """0xBD00 0x0002 0x1110 44442 240;0xBDF0 - 0x1110 44411 240;0xABDF - 0x1110 4441 240;0x8BD0 - 0x1110 444 240;0x8BDF - 0x1110 444 240
0x89CE - 0x1110 444 240;0x8C6F - - 4 204;0x7B5E - - 4 204;0xDB97 - - 4 204;0xCA86 - - 4 204;0xCA86 - - 44 204;0xA976 - - 44 204"""


def _form(line):
    return [f'OT_SVC_{k}={v}' for k, v in zip(('SRXA', 'SRXB', 'SRXO', 'CC_W', 'CC_MASK'), line.split()) if v != '-']


def test_stage_lines_and_load_copies_only_in_a_form_that_was_run():
    rest = [d for d in AS_BUILT if d.partition('=')[0] not in L.COPY_KEYS]
    assert L.stages_of_defines(rest) == 2
    forms = [_form(x) for x in FROZEN_FORMS.replace('\n', ';').split(';')]
    assert len(forms) == 12
    for f in forms:
        line = [d for d in f if 'CC_' not in d]
        assert L.stages_of_defines(rest + f + ['OT_SVC_CORE_COPY']) == 2 and L.stages_of_defines(rest + line) == 2
        wrong = [f, line + ['OT_SVC_CORE_COPY'], [d for d in f if 'CC_W' not in d] + ['OT_SVC_CORE_COPY'], f + ['OT_SVC_CORE_COPY=2']]
        for name in ('SRXA', 'SRXB', 'SRXO', 'CC_W', 'CC_MASK'):
            wrong.append([d for d in f if name not in d] + [f'OT_SVC_{name}=0x7777', 'OT_SVC_CORE_COPY'])
        for w in wrong:
            with pytest.raises(ValueError, match='stage lines / load copies not run in this combination'):
                L.stages_of_defines(rest + w)
    with pytest.raises(ValueError, match='not run in this combination'):      # each half from another type
        L.stages_of_defines(rest + _form('0xBD00 0x0002 0x1110 444 240') + ['OT_SVC_CORE_COPY'])
