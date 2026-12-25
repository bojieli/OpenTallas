"""The finish delivery stages OT_S81DV_XF_DLV<n> (ot_s81dv_xfin) are priced per slice from the plan row, or refused."""
import json
import os
from pathlib import Path

import pytest

from layer_prog import slice_source as S

RTL = Path(__file__).resolve().parents[2] / 'rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv'


def price(root, monkeypatch, *defines, rows=None, text=None, bound=None):
    (root / 'rtl').mkdir(exist_ok=True)
    (root / 'rtl/norm.sv').write_text(text or RTL.read_text())
    (root / 'asbuilt.json').write_text(json.dumps(dict(base='.', files=['rtl/norm.sv'], defines=list(defines))))
    for k in ('OT_BOUND_DATA', 'OT_S81_SELECTED_DEFINES', 'OT_S81_SELECTED_CHILD_FILES', 'OT_S81_TYPE_DEFINES_PLAN'):
        monkeypatch.delenv(k, raising=False)
    if rows is not None:
        plan = root / f'plan{len(list(root.glob("plan*")))}.json'
        plan.write_text(json.dumps(dict(partition_types={s: dict(verilog_defines=v) for s, v in rows.items()},
                                        partitions=[dict(name=f's_{s}_C', type=s) for s in rows])))
        monkeypatch.setenv('OT_S81_TYPE_DEFINES_PLAN', str(plan))
    return S.xfin_delivery_contract(root, 'asbuilt.json', bound)


def test_die_wide_value(tmp_path, monkeypatch):
    assert price(tmp_path, monkeypatch)['delivery_cycles'] == 1
    for n in (1, 2, 3):
        for prefix in ('', '+define+', '-D'):
            r = price(tmp_path, monkeypatch, f'{prefix}OT_S81DV_XF_DLV{n}')
            assert r['delivery_cycles'] == n and 'delivery_cycles_by_slice' not in r


def test_plan_rows_price_each_slice_and_the_latest_sets_the_date(tmp_path, monkeypatch):
    r = price(tmp_path, monkeypatch, rows={'0N': ['OT_S81DV_XF_DLV2'], '1N': [], '2S': ['OT_S81DV_XF_DLV3', 'OTHER']})
    assert r['delivery_cycles_by_slice'] == {'u_s_0N': 2, 'u_s_1N': 1, 'u_s_2S': 3} and r['delivery_cycles'] == 3
    r = price(tmp_path, monkeypatch, 'OT_S81DV_XF_DLV2', rows={'0N': ['OT_S81DV_XF_DLV1'], '1N': []})
    assert r['delivery_cycles_by_slice'] == {'u_s_0N': 1, 'u_s_1N': 2} and r['delivery_cycles'] == 2
    assert price(tmp_path, monkeypatch, rows={'0N': [], '1N': ['OTHER']}) == price(tmp_path, monkeypatch)


@pytest.mark.parametrize('bad', [['OT_S81DV_XF_DLV'], ['OT_S81DV_XF_DLV=2'], ['OT_S81DV_XF_DLV4'], ['OT_S81DV_XF_DLV2', 'OT_S81DV_XF_DLV3']])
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
    with pytest.raises(ValueError, match='has no such form'):
        price(tmp_path, monkeypatch, rows={'0N': ['OT_S81DV_XF_DLV2']}, text=old)
    bound = tmp_path / 'b'; bound.mkdir()
    (bound / 's_0N_C.sv').write_text('ot_s81dv_xfin #(.DLV(1)) u_xf (.clk(clk));\n')
    assert price(tmp_path, monkeypatch, bound=bound)['delivery_cycles'] == 1
    with pytest.raises(ValueError, match='instance override'):
        price(tmp_path, monkeypatch, 'OT_S81DV_XF_DLV2', bound=bound)
