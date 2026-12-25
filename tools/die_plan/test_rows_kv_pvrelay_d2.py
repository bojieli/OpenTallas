import json

import pytest

import rows_kv_pvrelay_d2 as R


def plan():
    rs = {"u_pv_u_T0Q1_24_r0.b[0]": [100.0, 100.0], "u_pv_u_T0Q1_27_r0.b[0]": [400.0, 700.0],
          "u_pv_u_T0Q1_24_r0.b[1]": [100.0, 100.0], "u_pv_u_T0Q1_27_r0.s_r": [1.0, 1.0],
          "u_pv_u_T0Q0_24_r0.b[0]": [5.0, 5.0]}
    return {"partition_types": {"kv3_pv_x": {"outline_um": [1000.0, 1000.0], "relay_sites": rs, "hard_cores": []},
                                "kv3_hg": {"outline_um": [10.0, 10.0]}}}


def test_seats_only_bits_with_both_ends_seated():
    p = plan()
    done = R.apply(p)
    rs = p["partition_types"]["kv3_pv_x"]["relay_sites"]
    assert rs["u_d2_pv_u_T0Q1_24_r0_b.r[0][0]"] == [200.0, 300.0]
    assert rs["u_d2_pv_u_T0Q1_24_r0_b.r[1][0]"] == [300.0, 500.0]
    assert done["kv3_pv_x"]["seats"] == 2
    assert not [k for k in rs if k.startswith("u_d2_pv_u_T0Q0")]


def test_point_in_core_moves_to_its_edge():
    p = plan()
    p["partition_types"]["kv3_pv_x"]["hard_cores"] = [{"origin_um": [180.0, 250.0], "outline_um": [100.0, 100.0]}]
    R.apply(p)
    x, y = p["partition_types"]["kv3_pv_x"]["relay_sites"]["u_d2_pv_u_T0Q1_24_r0_b.r[0][0]"]
    assert not (178 < x < 282 and 248 < y < 352)


def test_second_application_refuses(tmp_path):
    a, b, rep = tmp_path / "a.json", tmp_path / "b.json", tmp_path / "r.json"
    a.write_text(json.dumps(plan()))
    R.main([str(a), str(b), str(rep)])
    assert json.loads(rep.read_text())["row"] == "PV-RELAY-D2"
    with pytest.raises(R.RowError):
        R.main([str(b), str(a), str(rep)])


def test_leg_goes_round_a_core():
    boxes = [(150.0, 150.0, 450.0, 650.0)]          # blocks the straight and the x-first leg, not the y-first one
    line = R.route([100.0, 100.0], [400.0, 700.0], boxes)
    assert line == [[100.0, 100.0], [100.0, 700.0], [400.0, 700.0]]
    assert R.along(line, 1 / 3) == (100.0, 400.0)


def bank_plan(n_first):
    rs = {f"u_pv_u_T0Q0_24_r0.b[{i}]": [100.0 + i % 3, 100.0] for i in range(n_first)}
    t = {"outline_um": [1000.0, 1000.0], "relay_sites": rs, "hard_cores": [],
         "internal_stations": [{"launch": "leaf u_pv_u_T0Q0_27_r0.b (y from j)", "from_um": "[700.0, 700.0]", "conn": "bus:o"}]}
    return {"partition_types": {"kv3_pv_y": t}}


def test_majority_bank_is_completed_and_the_next_stage_anchored():
    p = bank_plan(200)
    R.apply(p)
    rs = p["partition_types"]["kv3_pv_y"]["relay_sites"]
    assert rs["u_pv_u_T0Q0_24_r0.b[257]"] == rs["u_pv_u_T0Q0_24_r0.b[199]"]
    assert rs["u_pv_u_T0Q0_27_r0.b[5]"] == [700.0, 700.0]
    assert rs["u_pv_u_T0Q0_27_r0.s_r"] == [700.0, 700.0] and "u_pv_u_T0Q0_24_r0.s_r" in rs
    assert "u_d2_pv_u_T0Q0_24_r0_b.r[1][256]" in rs and "u_d2_pv_u_T0Q0_24_r0_b.r[1][257]" not in rs


def test_minority_bank_is_left_to_gpl():
    with pytest.raises(R.RowError):
        R.apply(bank_plan(60))


def test_measured_ring_gets_one_soft_region_round_its_band():
    p = bank_plan(200)
    t = p["partition_types"].pop("kv3_pv_y")
    t["clock"] = {"landing_contract": {"bands": {"ft42_i": {"rect_um": [180.0, 300.0, 250.0, 500.0]}}}}
    p["partition_types"]["kv3_pv_v4n"] = t
    R.apply(p)
    (r,) = t["place_regions"]
    assert r["kind"] == "soft" and r["box_um"] == [120.0, 300.0, 302.0, 506.0]
    import re
    assert re.search(r["inst_re"], "u_bound.u_cland_ft42_i/u_ring.dch[1].x") and not re.search(r["inst_re"], "u_bound.u_cland_reader_start_ft42_i_6/g")
