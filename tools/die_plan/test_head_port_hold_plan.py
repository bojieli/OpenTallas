"""C147 HEAD turn kits bind a plan without changing legacy timing."""
import copy
import json
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys
import io_hold_qualification as iq
import schema

ENV = 'OT_HEAD_PORT_HOLD_PLAN_SHA256'


@pytest.fixture
def parent(tmp_path, monkeypatch):
    # Exercise plan matching without distributing the private C147 plan.
    # Only the test substitutes the public plan's digest for the reviewed one.
    path = HERE.parents[1] / 'physical/die_plan/s81_head/die_plan.json'
    raw = json.loads(path.read_text())
    local = tmp_path / 'plan.json'
    local.write_text(json.dumps(raw))
    monkeypatch.delenv('OT_IO_HOLD', raising=False)
    return schema.Plan(raw, local)


def enable(parent, monkeypatch):
    expected = iq.plan_digest(parent.raw)
    monkeypatch.setattr(gen_phys, '_HEAD_PORT_HOLD_PLAN', expected)
    monkeypatch.setenv(ENV, expected)
    return expected


@pytest.mark.parametrize('tn', ['hd_turn_a', 'hd_turn_b'])
def test_legacy_policy_bound_without_changing_delays(parent, tmp_path, monkeypatch, tn):
    monkeypatch.delenv(ENV, raising=False)
    assert gen_phys.head_port_hold_budget(parent, tn) is None
    monkeypatch.setenv(ENV, iq.plan_digest(parent.raw))
    with pytest.raises(ValueError, match='matching complete'):
        gen_phys.head_port_hold_budget(parent, tn)
    expected = enable(parent, monkeypatch)
    hold = gen_phys.head_port_hold_budget(parent, tn)
    assert hold == dict(mode='legacy', kind='ff_hold_port_start_only',
                        plan_sha256=expected, requires_parent=True)
    assert gen_phys.io_hold_mode(parent, tn) == 'legacy'
    (tmp_path / 'budget.json').write_text(json.dumps(dict(die=parent.name, type=tn, io_hold=hold)))
    rec = dict(inputs=dict(kit=str(tmp_path)), verdict='SIGNED')
    rec['io_hold'] = iq.port_hold_policy(rec, ['t_i', 'arst_n', 'start_i'])
    assert rec['io_hold']['plan_sha256'] == expected
    iq.apply_obligation(rec)
    assert not rec['release_qualified']
    assert rec['parent_qualification']['status'] == 'CONTRACT'


@pytest.mark.parametrize('case', ['empty', 'digest', 'file', 'coverage', 'projected', 'scope', 'mode'])
def test_refuse_before_creating_kit(parent, monkeypatch, tmp_path, case):
    enable(parent, monkeypatch)
    tn = 'hd_turn_b'
    if case == 'empty':
        monkeypatch.setenv(ENV, '')
    elif case == 'digest':
        monkeypatch.setenv(ENV, '0' * 64)
    elif case == 'file':
        parent.path.write_text('{}')
    elif case == 'coverage':
        parent.raw['ports'].pop()
        monkeypatch.setenv(ENV, iq.plan_digest(parent.raw))
    elif case == 'projected':
        parent.io_hold_parent_raw = copy.deepcopy(parent.raw)
        parent.raw['partition_types'][tn]['outline_um'][0] += 1
    elif case == 'scope':
        tn = 'hd_tile'
    else:
        monkeypatch.setenv('OT_IO_HOLD', 'sender_min')
    with pytest.raises(ValueError, match=ENV):
        gen_phys.write_type_kit(parent, tn, tmp_path, [])
    assert not (tmp_path / tn).exists()
