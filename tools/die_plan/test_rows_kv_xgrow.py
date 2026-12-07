"""KV-GATES 12-06: rows_kv_xgrow takes the whole Plan for a recentred type (AttributeError '_P' has no attribute 'parts' on kv3_hub_C /
kv3_sys_c) and keeps the two-attribute view otherwise."""
from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_xgrow as X


def _mods():
    seen = {}
    S = SimpleNamespace(Plan=lambda raw, path: seen.setdefault("plan", (raw, path)) and "PLAN")
    R = SimpleNamespace(_TapView=lambda raw, types: "VIEW")
    return R, S, seen


def test_recentred_type_gets_the_whole_plan_with_the_candidate_types():
    R, S, seen = _mods()
    types = {"t": {"clock": {"tap_recentre": True}}}
    assert X.tap_view(R, S, {"budgets": {}, "partition_types": {}}, types, "t", "p.json") == "PLAN"
    assert seen["plan"][0]["partition_types"] is types and seen["plan"][1] == "p.json"


def test_plain_type_keeps_the_small_view():
    R, S, seen = _mods()
    assert X.tap_view(R, S, {}, {"t": {"clock": {}}}, "t", "p.json") == "VIEW" and not seen


def test_lattice_refuses_off_grid_sizes():
    import pytest
    with pytest.raises(SystemExit):
        X.lattice(100.0, "--grow-x")


def test_collector_mask_child_count_is_not_a_point_list():
    side = {"collector": {"types": {"kv3_hub_C": {"mask": {"children": 4, "up_xy": [10.0, 1.0]}}}}}
    n = X.collector_piecewise(side, {"kv3_hub_C"}, lambda tn, x: x + 8.64)
    assert side["collector"]["types"]["kv3_hub_C"]["mask"] == {"children": 4, "up_xy": [18.64, 1.0]} and n["points"] == 1
