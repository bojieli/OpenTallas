"""The finish core stages OT_S81DV_XF_DLV<n> / RLV<n>, DLQ, EOQ, ECQ (ot_s81dv_xfin) are priced once, alike in all slices, or refused."""
import json
import os
from pathlib import Path

import pytest

import dv_layer_compile as D
from layer_prog import norm_q as NQ, slice_source as S

RTL = Path(__file__).resolve().parents[2] / 'rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv'

# the forms the RTL branch of the finish core adds (SVC-RTL 12-25); here only so that "the source has no such form" does not fire
FORMS = ''.join(f'`ifdef {n}\n`endif\n' for n in ['OT_S81DV_ECQ', 'OT_S81DV_EJQ'] + [f'OT_S81DV_XF_DLV{i}' for i in range(4, 9)]
                + [f'OT_S81DV_XF_RLV{i}' for i in range(1, 9)])


def price(root, monkeypatch, *defines, rows=None, text=None, bound=None):
    (root / 'rtl').mkdir(exist_ok=True)
    (root / 'rtl/norm.sv').write_text(text or RTL.read_text() + FORMS)
    (root / 'asbuilt.json').write_text(json.dumps(dict(base='.', files=['rtl/norm.sv'], defines=list(defines))))
    monkeypatch.setenv('OT_S81_SELECTED_DEFINES', ','.join(defines) or 'none')
    for k in ('OT_BOUND_DATA', 'OT_S81_SELECTED_CHILD_FILES', 'OT_S81_TYPE_DEFINES_PLAN'):
        monkeypatch.delenv(k, raising=False)
    if rows is not None:
        plan = root / f'plan{len(list(root.glob("plan*")))}.json'
        plan.write_text(json.dumps(dict(partition_types={s: dict(verilog_defines=v) for s, v in rows.items()},
                                        partitions=[dict(name=f's_{s}_C', type=s) for s in rows])))
        monkeypatch.setenv('OT_S81_TYPE_DEFINES_PLAN', str(plan))
    return S.xfin_delivery_contract(root, 'asbuilt.json', bound)


def test_die_wide_value(tmp_path, monkeypatch):
    assert price(tmp_path, monkeypatch)['delivery_cycles'] == 1
    for n in range(1, 9):
        for prefix in ('', '+define+', '-D'):
            r = price(tmp_path, monkeypatch, f'{prefix}OT_S81DV_XF_DLV{n}')
            assert (r['delivery_cycles'], r['fault_cycles'], r['eng_extra_cycles']) == (n, n, 0)


def test_plan_rows_alike_in_all_slices(tmp_path, monkeypatch):
    r = price(tmp_path, monkeypatch, rows={'0N': ['OT_S81DV_XF_DLV2'], '1N': ['OT_S81DV_XF_DLV2', 'OTHER']})
    assert r['delivery_cycles'] == 2
    assert price(tmp_path, monkeypatch, rows={'0N': [], '1N': ['OTHER']}) == price(tmp_path, monkeypatch)


@pytest.mark.parametrize('name', ['OT_S81DV_XF_DLV2', 'OT_S81DV_XF_RLV1', 'OT_S81DV_XF_FLV5', 'OT_S81DV_DLQ', 'OT_S81DV_EOQ', 'OT_S81DV_ECQ', 'OT_S81DV_EJQ'])
def test_slices_that_differ_stop(tmp_path, monkeypatch, name):
    with pytest.raises(ValueError, match='differs between the slices'):
        price(tmp_path, monkeypatch, rows={'0N': [name], '1N': []})


@pytest.mark.parametrize('names,rb,eng,fault', [
    (['OT_S81DV_XF_DLV5', 'OT_S81DV_EOQ', 'OT_S81DV_ECQ', 'OT_S81DV_XF_RLV3'], 7, 9, 4),
    (['OT_S81DV_XF_DLV5', 'OT_S81DV_EOQ', 'OT_S81DV_XF_RLV5'], 9, 10, 4),
    (['OT_S81DV_XF_DLV5', 'OT_S81DV_EOQ', 'OT_S81DV_ECQ', 'OT_S81DV_XF_RLV5', 'OT_S81DV_RSTQ', 'OT_S81DV_XF_FLV5'], 9, 11, 9),
    (['OT_S81DV_XF_DLV5', 'OT_S81DV_EOQ', 'OT_S81DV_ECQ', 'OT_S81DV_EJQ', 'OT_S81DV_XF_RLV5', 'OT_S81DV_XF_FLV5'], 9, 13, 9),
    (['OT_S81DV_EJQ'], 0, 2, 0)])          # T29: FLV delays the faults only
def test_every_stage_adds_up(tmp_path, monkeypatch, names, rb, eng, fault):
    """over DLV1: rb_*, e_* and the finish faults, as counted in the RTL (SVC-RTL xfin-stages-names.txt)"""
    for r in (price(tmp_path, monkeypatch, *names), price(tmp_path, monkeypatch, rows={'0N': names, '1N': names})):
        assert (r['delivery_cycles'] - 1, r['delivery_cycles'] - 1 + r['eng_extra_cycles'], r['fault_cycles'] - 1) == (rb, eng, fault)
    r = price(tmp_path, monkeypatch, 'OT_S81DV_DLQ', 'OT_S81DV_EOR', 'OT_S81DV_RSTQ')
    assert (r['delivery_cycles'], r['fault_cycles'], r['eng_extra_cycles']) == (2, 2, 0)


def test_six_reset_stages_move_no_result(tmp_path, monkeypatch):
    base = 'OT_S81DV_XF_DLV5', 'OT_S81DV_XF_RLV5', 'OT_S81DV_XF_FLV5'            # T29.1
    assert price(tmp_path, monkeypatch, *base, 'OT_S81DV_RSTQ6') == price(tmp_path, monkeypatch, *base)
    with pytest.raises(ValueError, match='without a cycle price'):
        price(tmp_path, monkeypatch, *base, 'OT_S81DV_RSTQ7')                    # no such name in the RTL


def test_unpriced_finish_core_define_stops(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match='without a cycle price'):
        price(tmp_path, monkeypatch, 'OT_S81DV_XYZ')


def test_first_stage_counts_once():
    """last_partial_to_rstd = 263 was measured with one stage: DLV1 adds nothing, DLV3 adds two"""
    assert D.XFIN['last_partial_to_rstd'] == 263
    def added(**kw):
        return D.xfin_added(dict(xfin=kw))
    assert D.xfin_added({}) == (0, 0) and added(delivery_cycles=1, eng_extra_cycles=0) == (0, 1)
    assert added(delivery_cycles=3, eng_extra_cycles=2) == (2, 5) and added(delivery_cycles=0) == (-1, 0)


@pytest.mark.parametrize('n', [0, 1, 2, 5, 8])
def test_finish_root_takes_any_stage_count(n):
    dl = {5 * i: 100 + 4 * i for i in range(16)}
    assert NQ.finish_root(dl, n) == NQ.finish_root(dl, 0) + n


@pytest.mark.parametrize('n', [-1, 18, 2.0, None, True])
def test_finish_root_refuses_other_values(n):
    with pytest.raises(ValueError, match='delivery depth'):
        NQ.finish_root({5 * i: 100 + 4 * i for i in range(16)}, n)


def test_head_lowering_adds_the_same_stages():
    src = (Path(__file__).parent / 'layer_prog/lower_head.py').read_text()
    at = src.index("D.XFIN['last_partial_to_rstd']")
    assert "D.xfin_added(getattr(die, 'timing_contract', None))[0]" in src[at:at + 160]


def test_fault_stages_are_reported_and_two_values_stop(tmp_path, monkeypatch):
    assert price(tmp_path, monkeypatch)['fault_stages'] == 0
    assert price(tmp_path, monkeypatch, 'OT_S81DV_XF_FLV5')['fault_stages'] == 5
    with pytest.raises(ValueError, match='differs between the slices'):
        price(tmp_path, monkeypatch, rows={'0N': ['OT_S81DV_XF_FLV5'], '1N': ['OT_S81DV_XF_FLV4']})
    with pytest.raises(ValueError, match='need exactly one of OT_S81DV_XF_FLV1'):
        price(tmp_path, monkeypatch, 'OT_S81DV_XF_FLV5', 'OT_S81DV_XF_FLV4')


@pytest.mark.parametrize('bad', [['OT_S81DV_XF_FLV'], ['OT_S81DV_XF_FLV9'], ['OT_S81DV_XF_DLV'], ['OT_S81DV_XF_DLV=2'], ['OT_S81DV_XF_DLV9'], ['OT_S81DV_XF_RLV0'],
                                 ['OT_S81DV_XF_DLV2', 'OT_S81DV_XF_DLV3']])
def test_other_spellings_are_refused(tmp_path, monkeypatch, bad):
    with pytest.raises(ValueError, match='need exactly one of'):
        price(tmp_path, monkeypatch, *bad)
    with pytest.raises(ValueError, match='need exactly one of'):
        price(tmp_path, monkeypatch, rows={'0N': bad})


def test_mutants_old_source_and_double_setting_are_refused(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match='test-only'):
        price(tmp_path, monkeypatch, 'OT_S81DV_XF_DLV2', 'OT_S81DV_MUT_DLVD')
    old = 'module ot_s81dv_xfin #(\n    parameter integer DLV = 1\n) (input wire clk);\nendmodule\n'
    assert price(tmp_path, monkeypatch, text=old)['delivery_cycles'] == 1
    for name in ('OT_S81DV_XF_DLV2', 'OT_S81DV_XF_RLV1', 'OT_S81DV_EOQ', 'OT_S81DV_DLQ'):
        with pytest.raises(ValueError, match='has no such form'):
            price(tmp_path, monkeypatch, rows={'0N': [name]}, text=old)
    bound = tmp_path / 'b'; bound.mkdir()
    (bound / 's_0N_C.sv').write_text('ot_s81dv_xfin #(.DLV(1)) u_xf (.clk(clk));\n')
    assert price(tmp_path, monkeypatch, bound=bound)['delivery_cycles'] == 1
    with pytest.raises(ValueError, match='instance override'):
        price(tmp_path, monkeypatch, 'OT_S81DV_XF_DLV2', bound=bound)
