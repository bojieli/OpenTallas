"""KVT-PC-HSL 12-01: plan relay_depth rows on the group-bus core ports (row PC-OPC-STAGE) drive kv_static_programme cal_pin_edges (default unchanged)."""
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_static_programme as P  # noqa: E402


def _plan(types):
    f = Path(tempfile.mkdtemp()) / 'plan.json'
    f.write_text(json.dumps(dict(partition_types=types)))
    return str(f)


def _rows(d, ports=('i_grp_c', 'i_grp_f')):
    return [dict(inst=f'kvpc{q}', port=p, side='sink', bits=[0, 9], D=d) for q in range(4) for p in ports]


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
