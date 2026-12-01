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
