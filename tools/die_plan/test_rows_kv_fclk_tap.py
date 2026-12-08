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
