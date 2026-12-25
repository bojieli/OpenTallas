"""tests of rows_kv_pco3.py (KVT-PC-HSL 12-01)"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pco3 as R  # noqa: E402


def _plan(extra=()):
    cores = [dict(inst=f"kvpc{q}{s}") for q in range(4) for s in ("", "_f")]
    return {"partition_types": {"kv3_pc_x": dict(hard_cores=cores, relay_depth=list(extra)), "kv3_hg": {}}}


def test_four_buses_get_one_stage_on_the_logical_port():
    plan = _plan()
    assert R.apply(plan) == {"kv3_pc_x": 4}
    rows = plan["partition_types"]["kv3_pc_x"]["relay_depth"]
    assert {(r["inst"], r["port"], tuple(r["bits"]), r["D"], r["side"]) for r in rows} == {(f"kvpc{q}", "i_grp", (0, 127), 1, "sink") for q in range(4)}
    assert "relay_depth" not in plan["partition_types"]["kv3_hg"]


def test_refuses_an_existing_row_and_a_missing_core():
    with pytest.raises(SystemExit):
        R.apply(_plan([dict(inst="kvpc3", port="i_grp", side="sink", bits=[0, 127], D=1)]))
    plan = _plan()
    plan["partition_types"]["kv3_pc_x"]["hard_cores"] = [dict(inst="kvpc0")]
    with pytest.raises(SystemExit):
        R.apply(plan)


def test_only_filter_keeps_other_types_identical():
    import copy
    import rows_kv_pco3 as R
    cores = [{"inst": f"kvpc{q}"} for q in range(4)]
    plan = {"partition_types": {"kv3_pc_a": {"hard_cores": cores}, "kv3_pc_b": {"hard_cores": cores}}}
    before = copy.deepcopy(plan["partition_types"]["kv3_pc_b"])
    assert R.apply(plan, only=r"^kv3_pc_a$") == {"kv3_pc_a": 4}
    assert plan["partition_types"]["kv3_pc_b"] == before
