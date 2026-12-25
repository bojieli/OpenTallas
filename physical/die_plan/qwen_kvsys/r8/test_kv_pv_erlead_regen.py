import importlib.util
from pathlib import Path

import pytest

s = importlib.util.spec_from_file_location("kv_pv_erlead_regen", Path(__file__).with_name("kv_pv_erlead_regen.py"))
M = importlib.util.module_from_spec(s)
s.loader.exec_module(M)


def ports(**over):
    p = {f"vport_{q}_{i}": dict(E={40 + 10 * i}, DQ=15, RT=87, pr_pad=30, halves=64) for q in ("EN", "ES", "WN", "WS") for i in range(4)}
    for k, v in over.items():
        p[k].update(v)
    return p


def test_table():
    t = M.lead_table(ports())
    assert t["vport_EN_2"]["LEAD"] == 60 and t["vport_EN_2"]["ADV"] == 0 and t["vport_EN_2"]["tap"] == 15 + 87 + 2 - 60


def test_long_lead_needs_early_request():
    t = M.lead_table(ports(vport_WS_3=dict(E={129})))
    assert t["vport_WS_3"]["ADV"] == 129 - 104 and t["vport_WS_3"]["tap"] == 0 and t["vport_WS_3"]["DQ_min_for_ADV0"] == 40


def test_no_pad_for_early_request():
    with pytest.raises(M.RuleError, match="pad stages"):
        M.lead_table(ports(vport_WS_3=dict(E={129}, pr_pad=10)))


def test_port_halves_disagree():
    with pytest.raises(M.RuleError, match="differs over its halfwords"):
        M.lead_table(ports(vport_EN_0=dict(E={40, 41})))


def test_e_not_late():
    with pytest.raises(M.RuleError, match="not late"):
        M.lead_table(ports(vport_EN_0=dict(E={0})))


def test_port_count():
    p = ports()
    del p["vport_EN_0"]
    with pytest.raises(M.RuleError, match="15 V ports"):
        M.lead_table(p)
