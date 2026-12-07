import pytest
import rows_kv_m9_grant as G


def plan():
    return {"die": {"layer_budget": {"partition_signal_max": "M7"}},
            "partitions": [{"type": t} for t in ("kv3_hg", "kv3_hg_v1", "kv3_hgi", "kv3_pv_v2")]}


def test_two_lanes_merge_into_one_list():
    p = plan()
    G.apply(p, [r"^kv3_hg(_|$)"], "clk.guide")
    r = G.apply(p, [r"^kv3_pv"], "clk.guide")
    assert r["added"] == ["kv3_pv_v2"]
    assert p["die"]["layer_budget"]["type_m9_grant"] == {"enable": True, "guide": "clk.guide",
                                                         "types": ["kv3_hg", "kv3_hg_v1", "kv3_pv_v2"]}


def test_refusals():
    with pytest.raises(SystemExit):
        G.apply(plan(), [r"^kv3_hg"], None)
    with pytest.raises(SystemExit):
        G.apply(plan(), [r"^nothing"], "clk.guide")
    p = plan()
    G.apply(p, [r"^kv3_hg"], "a.guide")
    with pytest.raises(SystemExit):
        G.apply(p, [r"^kv3_pv"], "b.guide")
