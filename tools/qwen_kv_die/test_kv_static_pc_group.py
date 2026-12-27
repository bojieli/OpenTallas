"""Price group-bus source and legacy sink relay declarations in the KV calendar."""
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_static_programme as P  # noqa: E402


@pytest.fixture(autouse=True)
def _declared_rows(monkeypatch):
    """these tests cover the declared-row image of record; the bound-RTL rule is test_pc_group_depth.py"""
    monkeypatch.setenv('OT_KV_PC_GROUP_DEPTHS', P.LEGACY_DEPTHS)


def _plan(types, **extra):
    f = Path(tempfile.mkdtemp()) / 'plan.json'
    f.write_text(json.dumps(dict(partition_types=types, **extra)))
    return str(f)


def _rows(d, ports=('i_grp_c', 'i_grp_f')):
    return [dict(inst=f'kvpc{q}', port=p, side='sink', bits=[0, 9], D=d) for q in range(4) for p in ports]


def _source_rows(d):
    return [dict(inst='slg', port=f'o_pc{q}', D=d) for q in range(4)]


def test_default_zero_and_no_rows():
    assert P.plan_pc_group_extra(None) == 0
    assert P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': [dict(inst='kvpc0', port='pc__pi', side='sink', bits=[0, 3], D=3)]}})) == 0


def test_one_stage_on_every_group_port():
    assert P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': _rows(1)}, 'kv3_hg': {'relay_depth': _rows(5)}})) == 1


def test_unequal_depths_refused():
    rows = _rows(1) + [dict(inst='kvpc9', port='i_grp_f', side='sink', bits=[0, 1], D=2)]
    with pytest.raises(ValueError):
        P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': rows}}))


def test_cal_pin_edges_adds_the_extra_and_component_keeps_two():
    assert P.cal_pin_edges({}) == P.CAL_PIN_EDGES == 2
    assert P.cal_pin_edges({'cal_pin_edges': P.CAL_PIN_EDGES + 1}) == 3


def test_logical_port_rows_count():
    rows = [dict(inst=f'kvpc{q}', port='i_grp', side='sink', bits=[0, 127], D=1) for q in range(4)]
    assert P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': rows}})) == 1


def test_source_rows_count_once_per_group_bus():
    rows = _source_rows(1)
    rows[0].update(inst='u_slg', side='source')
    rows.append(dict(inst='unrelated', port='o_pc0', D=3))
    assert P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': rows}})) == 1


@pytest.mark.parametrize('rows', [
    _source_rows(1)[:3],
    _source_rows(1) + [_source_rows(1)[0]],
    _source_rows(1) + _rows(1),
    _source_rows(1)[:3] + [dict(inst='slg', port='o_pc3', D=2)],
    _source_rows(1)[:3] + [dict(inst='slg', port='o_pc3', D=True)],
])
def test_ambiguous_source_group_depth_refused(rows):
    with pytest.raises(ValueError):
        P.plan_pc_group_extra(_plan({'kv3_pc_x': {'relay_depth': rows}}))


def _placed(deep=('WS_1', 'WN_1', 'ES_1', 'EN_1')):
    return [{'name': f'pc_{s}_{g}', 'type': 'kv3_pc_extra' if f'{s}_{g}' in deep else 'kv3_pc_original'}
            for s in P.STACKS for g in range(8)]


def test_mixed_deployed_depth_compiles_deepest_and_pads_the_others():
    types = {'kv3_pc_extra': {'relay_depth': _source_rows(1)}, 'kv3_pc_original': {},
             'kv3_pc_unused': {'relay_depth': _source_rows(3)}}
    plan = _plan(types, partitions=_placed())
    assert P.plan_pc_group_depths(plan) == {'kv3_pc_extra': 1, 'kv3_pc_original': 0}
    assert P.plan_pc_group_extra(plan) == 1
    pads = P.plan_pc_group_pads(plan)
    assert len(pads) == 28 and set(pads.values()) == {1} and not {'WS_1', 'WN_1', 'ES_1', 'EN_1'} & set(pads)


def test_uniform_depth_has_no_pads():
    types = {'kv3_pc_extra': {'relay_depth': _source_rows(1)}, 'kv3_pc_original': {'relay_depth': _source_rows(1)}}
    assert P.plan_pc_group_pads(_plan(types, partitions=_placed())) == {}
    assert P.plan_pc_group_pads(None) == {}


def test_mixed_depth_without_all_groups_refused():
    types = {'kv3_pc_extra': {'relay_depth': _source_rows(1)}, 'kv3_pc_original': {}}
    with pytest.raises(ValueError, match='32 calendar groups'):
        P.plan_pc_group_pads(_plan(types, partitions=_placed()[:31]))


def test_only_deployed_pc_types_price_the_shared_calendar():
    plan = _plan({
        'kv3_pc_active': {'relay_depth': _source_rows(1)},
        'kv3_pc_unused': {},
    }, partitions=[{'type': 'kv3_pc_active'}])
    assert P.plan_pc_group_extra(plan) == 1


def test_priced_extra_group_stage_costs_zero_token_cycles(monkeypatch):
    """KV-TIMING-R2 12-01 exact price (compile_all, die profile, plan D=0 vs D=1 on the group port): the extra o_pc register stage
    moves the K-go calendar event one edge earlier (kgo_event 267 -> 266) and costs 0 core edges per token: stage_end, lead_k/lead_v,
    ring margins, the attention window and the boot image sizes are unchanged. (emb_fill FAIL margin -158 is a pre-existing main result, identical at D=0 and D=1.)"""
    try:
        ages = json.loads((P.ROOT / P.AGES).read_text())
        res = {}
        for d in (0, 1):
            rows = _source_rows(d) if d else []
            monkeypatch.setenv('OT_KV_PLAN_JSON', _plan({'kv3_pc_x': {'relay_depth': rows}}))
            pr = P.profile('die', ages)
            assert P.cal_pin_edges(pr) == P.CAL_PIN_EDGES + d
            res[d] = P.compile_all(pr, 0x0b0b, None)
    except FileNotFoundError as e:
        pytest.skip(f'compile inputs not checked out: {e}')
    a, b = res[0], res[1]
    assert b['leads']['kgo_event'] == a['leads']['kgo_event'] - 1
    for k in ('k', 'v', 'start_lead', 'law'):
        assert b['leads'][k] == a['leads'][k]
    assert b['layer']['rows'][0]['roots'] == a['layer']['rows'][0]['roots']   # stage1 roots incl. stage_end
    assert b['attention'] == a['attention']
