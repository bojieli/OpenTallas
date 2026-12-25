import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import egress_remap as E

def plan(nodes):
    tree = {"relays": [{"q": "rst_rl_378", "xy": [100.0, 100.0]}, {"q": "rst_rl_348", "xy": [900.0, 100.0]}]}
    eg = [{"xy_um": [110.0, 120.0], "node": nodes[0]}, {"xy_um": [880.0, 90.0], "node": nodes[1]}]
    return {"partition_types": {"t36": {"clock": {"landing_contract": {"collector_tree": tree, "collector_egress_um": eg}}}}}

def test_stale_nodes_follow_the_nearest_relay():
    p = plan(["rst_rl_228", "rst_rl_277"])          # stale names (t36)
    n, rep = E.remap(p)
    eg = p["partition_types"]["t36"]["clock"]["landing_contract"]["collector_egress_um"]
    assert n == 2 and [e["node"] for e in eg] == ["rst_rl_378", "rst_rl_348"]
    assert rep["t36"]["changed"][0][3] == 30.0

def test_valid_entries_untouched():
    p = plan(["rst_rl_378", "rst_rl_348"])
    import json
    before = json.dumps(p, sort_keys=True)
    assert E.remap(p)[0] == 0 and json.dumps(p, sort_keys=True) == before

def test_far_valid_name_is_remapped_and_unreachable_is_reported():
    p = plan(["rst_rl_348", "rst_rl_348"])           # first entry's own relay is 800 um away
    n, rep = E.remap(p)
    assert n == 1 and p["partition_types"]["t36"]["clock"]["landing_contract"]["collector_egress_um"][0]["node"] == "rst_rl_378"
    q = plan(["rst_rl_1", "rst_rl_2"])
    q["partition_types"]["t36"]["clock"]["landing_contract"]["collector_egress_um"][0]["xy_um"] = [5000.0, 5000.0]
    n, rep = E.remap(q)
    assert rep["t36"]["unresolved"] and rep["t36"]["unresolved"][0][0] == 0

def test_list_of_points_and_missing_tree_are_ignored():
    p = {"partition_types": {"a": {"clock": {"landing_contract": {"collector_egress_um": [1.0, 2.0]}}},
                             "b": {"clock": {"landing_contract": {"collector_tree": {"relays": []}, "collector_egress_um": [{"xy_um": [0, 0], "node": "x"}]}}}}}
    assert E.remap(p) == (0, {})


def test_die_frame_stretch_calls_the_remap():
    src = (Path(__file__).resolve().parent / "die_frame_stretch.py").read_text()
    assert "import egress_remap as ER" in src and "OT_EGRESS_REMAP" in src
