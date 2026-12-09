import json

import check_spine_clock as C


def plan(flops):
    bay = lambda x: dict(kind="die_clock_tree", rect_um=[x, 10, x + 2, 11])
    t = dict(outline_um=[1000, 100], clock=dict(added_taps=[1], reserved_sites_um=[bay(10), bay(200)]))
    return dict(partition_types=dict(T=t), partitions=[dict(name="p", type="T", origin_um=[0, 0], orient="MY")], clock=dict(source=dict(bus="clk")),
                reset=dict(spine_relays=dict(die=dict(flops=flops))))


def test_clocked_stage_passes():
    assert C.check(plan([[0, None, 989, 10.5]]))["bad"] == []          # MY: bay at local x 10 is die x 988..990


def test_deliberately_unclocked_stage_is_listed(tmp_path):
    p = plan([[0, None, 989, 10.5], [1, 0, 500, 90]])
    r = C.check(p)
    assert [b["flop"] for b in r["bad"]] == [1] and "not in a reserved die clock bay" in r["bad"][0]["why"]
    (tmp_path / "p.json").write_text(json.dumps(p))
    assert C.main([str(tmp_path / "p.json")]) == 1


def test_no_free_leaf_bay_and_unclocked_block_and_empty():
    p = plan([[0, None, 989, 10.5], [1, 0, 799, 10.5]])               # both bays hold a flop
    assert "no free clock bay within 405 um" in C.check(p)["reasons"]
    p["partition_types"]["T"]["clock"]["added_taps"] = []
    assert any("no clock taps" in w for w in C.check(p)["reasons"])
    p["reset"] = {}
    assert C.check(p)["flops"] == 0


def test_add_bays_clears_the_missing_leaf_site(tmp_path):
    p = plan([[0, None, 989, 10.5], [1, 0, 799, 10.5]])
    p, added, stuck = C.add_bays(p)
    assert added == {"T": 1} and not stuck and C.check(p)["bad"] == []
