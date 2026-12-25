import copy

import pytest

import rows_kv_stretch_ist as R


def plan():
    t = dict(outline_um=[4000.0, 1000.0], contents=[dict(inst="m", origin_um=[1900, 400], outline_um=[200, 200])],
             internal_stations=[
                 dict(conn="bus:i_a", from_um=[3990, 500], regs_um=[[3700, 500], [300, 500]], to_um=[100, 500], bits=4),
                 dict(conn="bus:o_b", from_um=[10, 800], regs_um=[[200, 800]], to_um=[400, 800], bits=1,
                      bit_sites_um=[[[200, 800]]])])
    parts = [dict(name="s", type="kv3_sys_c", origin_um=[0, 0]), dict(name="x", type="p", origin_um=[4000, 0])]
    ports = [dict(id="L1_0", src=dict(part="x", bus="q"), dst=dict(part="s", bus="i_a")),
             dict(id="L2_0", src=dict(part="s", bus="o_b"), dst=dict(part="x", bus="r"))]
    return dict(partition_types={"kv3_sys_c": t, "p": dict(outline_um=[1, 1])}, partitions=parts, ports=ports,
                lanes=[dict(id="L1", ports=["L1_0"], fixed_cycles=2), dict(id="L2", ports=["L2_0"], fixed_cycles=1)],
                latency=dict(lanes=dict(L1=dict(cycles=5, fixed=2), L2=dict(cycles=4, fixed=1))))


def test_only_long_hops_get_ranks_and_lanes_follow():
    out, rep = R.apply(plan(), r"^kv3_sys_c$")
    a, b = out["partition_types"]["kv3_sys_c"]["internal_stations"]
    assert rep["over_reach_after"] == [] and rep["ranks_added"] == 8 and len(a["regs_um"]) == 10
    assert b == plan()["partition_types"]["kv3_sys_c"]["internal_stations"][1]            # short chain untouched
    assert out["lanes"][0]["fixed_cycles"] == 10 and out["latency"]["lanes"]["L1"]["cycles"] == 13
    assert out["lanes"][1]["fixed_cycles"] == 1
    box = R.boxes(out["partition_types"]["kv3_sys_c"])
    assert not any(x0 < p[0] < x1 and y0 < p[1] < y1 for p in a["regs_um"] for x0, y0, x1, y1 in box)


def test_bit_sites_stay_one_row_per_station_and_twice_is_refused():
    raw = plan()
    e = raw["partition_types"]["kv3_sys_c"]["internal_stations"][1]
    e["to_um"] = [1400, 800]
    out, rep = R.apply(raw, "sys_c")
    b = out["partition_types"]["kv3_sys_c"]["internal_stations"][1]
    assert len(b["bit_sites_um"]) == len(b["regs_um"]) > 1
    with pytest.raises(ValueError, match="twice"):
        R.apply(copy.deepcopy(out), "sys_c")
    with pytest.raises(ValueError, match="no type"):
        R.apply(plan(), "nothing")


def test_a_site_pushed_off_a_macro_gets_an_extra_rank():
    raw = plan()
    t = raw["partition_types"]["kv3_sys_c"]
    t["contents"] = [dict(inst="m", origin_um=[1270, 320], outline_um=[200, 160])]   # box pushes a site 100 um
    t["internal_stations"] = [dict(conn="bus:i_a", from_um=[2400, 400], regs_um=[[2390, 400]], to_um=[10, 400], bits=1)]
    out, rep = R.apply(raw, "sys_c")
    assert rep["over_reach_after"] == [], rep["over_reach_after"]
    assert rep["ranks_added"] > 6                     # more than the 6 a straight, unobstructed hop of this length takes


def test_types_without_chains_are_untouched():
    raw = plan()
    raw["partition_types"]["kv3_io_ft"] = dict(outline_um=[100, 100])
    before = copy.deepcopy(raw["partition_types"]["kv3_io_ft"])
    out, rep = R.apply(raw, r"^kv3_(sys_c|io_ft)$")
    assert out["partition_types"]["kv3_io_ft"] == before and rep["types"] == ["kv3_io_ft", "kv3_sys_c"]


def test_chain_with_inconsistent_bit_sites_is_left_alone_and_listed():
    raw = plan()
    chains = raw["partition_types"]["kv3_sys_c"]["internal_stations"]
    chains[1].update(to_um=[1400, 800], regs_um=[[200, 800], [300, 800]])             # two stations, one bank of sites
    before = copy.deepcopy(chains[1])
    out, rep = R.apply(raw, "sys_c")
    assert out["partition_types"]["kv3_sys_c"]["internal_stations"][1] == before
    assert [x["bus"] for x in rep["skipped_bit_site_mismatch"]] == ["o_b"]
    assert out["lanes"][1]["fixed_cycles"] == 1 and rep["ranks_added"] == 8
