import json

import pytest

import rows_kv_fclk_tap as R


def test_only_far_taps_move_to_the_landing_pin():
    plan = dict(partition_types=dict(T=dict(clock=dict(
        landing_contract=dict(pins=[dict(name="a", xy_um=[0, 1000]), dict(name="b", xy_um=[0, 500])]),
        edge_clocks=[dict(port="a", tap_um=[0, 10]), dict(port="b", tap_um=[0, 400]), dict(port="c", tap_um=[9, 9])]))))
    out, moved = R.apply(plan)
    e = out["partition_types"]["T"]["clock"]["edge_clocks"]
    assert [m["port"] for m in moved] == ["a"] and e[0]["tap_um"] == [0, 1000]
    assert e[1]["tap_um"] == [0, 400] and e[2]["tap_um"] == [9, 9]
    assert R.apply(out)[1] == []


def die():
    sink = dict(outline_um=[100, 2000], clock=dict(landing_contract=dict(pins=[dict(name="fclk_in_a", xy_um=[0, 1500])]),
                                                   edge_clocks=[dict(port="fclk_in_a", tap_um=[0, 20])]))
    src = dict(outline_um=[100, 2000], clock=dict(landing_contract=dict(pins=[dict(name="fclk_out_a", xy_um=[100, 1500])])))
    return dict(partition_types=dict(K=sink, S=src),
                partitions=[dict(name="s", type="S", origin_um=[0, 0]), dict(name="k", type="K", origin_um=[104, 0])],
                clock=dict(landing_network=dict(edges=[dict(id="e", kind="clock", src=dict(part="s", bus="fclk_out_a"),
                                                            dst=dict(part="k", bus="fclk_in_a"))])))


def test_self_check_sees_the_die_wire_before_and_after():
    before = R.check(die())
    assert len(before["far_sinks"]) == 1 and len(before["far_edges"]) == 1 and before["clock_edges"] == 1
    after = R.check(R.apply(die())[0])
    assert not after["far_sinks"] and not after["far_edges"] and after["sinks"] == 1


def test_main_fails_when_a_clock_stays_far(tmp_path):
    p = die()
    p["partitions"][1]["origin_um"] = [900, 0]                 # moving the tap cannot fix a source that is far away
    (tmp_path / "in.json").write_text(json.dumps(p))
    with pytest.raises(SystemExit, match="self-check FAILED"):
        R.main([str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json")])


def test_a_declared_relay_splits_the_wire():
    p = R.apply(die())[0]
    p["partitions"][1]["origin_um"] = [704, 0]
    assert R.check(p)["far_edges"]
    p["clock"]["landing_network"]["edges"][0]["relays"] = [dict(xy_um=[402, 1500])]
    assert not R.check(p)["far_edges"]
