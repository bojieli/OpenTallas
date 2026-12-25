"""tests of rows_kv_pcingress.py and the ingress equal-port / schema key it relies on (KV-PCIN 11-29)"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pcingress as R  # noqa: E402
import schema as S  # noqa: E402
import wire_pipe as W  # noqa: E402


def _rep(tn, d2):
    legs = [dict(core="kvpc0", port="pc__pi", bus="i_phy", bit_ranges=[[0, 3]], path_um=1400.0, stages_existing=0, D=3),
            dict(core="kvpc2", port="pc__pi", bus="i_phy_d2", bit_ranges=[[0, 3]], path_um=900.0, stages_existing=0, D=d2)]
    rows = [dict(inst="kvpc1", port="i_next", side="sink", bits=[0, 7], D=1)]
    rows += [dict(inst=x["core"], port=x["port"], side="sink", bits=x["bit_ranges"][0], D=x["D"], ingress_bus=x["bus"],
                  stages_existing=0, path_um=x["path_um"]) for x in legs if x["D"]]
    return dict(type=tn, legs=legs, rows_data=rows, extra_cycles=3, bus_cycles={x["bus"]: x["D"] for x in legs if x["D"]})


def test_equal_port_takes_the_largest_d_on_every_core_and_zero_runs():
    reps = [_rep("a", 2), _rep("b", 0)]
    assert W.ingress_equal_ports(reps, {"pc__pi"}) == {"pc__pi": 3}
    for rep in reps:
        got = sorted((r["inst"], r["D"]) for r in rep["rows_data"])
        assert got == [("kvpc0", 3), ("kvpc1", 1), ("kvpc2", 3)]


def test_row_sets_landing_extra_and_refuses_a_lost_base_row():
    reps = [_rep("a", 2)]
    W.ingress_equal_ports(reps, {"pc__pi"})
    plan = {"partition_types": {"a": {"relay_depth": [dict(inst="kvpc1", port="i_next", side="sink", bits=[0, 7], D=1)]}}}
    done, extra = R.apply(plan, reps, Path("."))
    assert extra == 3 and plan["latency"]["pc_landing_extra"] == 3 and done["a"]["added"] == 2 and done["a"]["seats"] == 0
    plan["partition_types"]["a"]["relay_depth"] = [dict(inst="kvpc3", port="i_next", side="sink", bits=[0, 7], D=1)]
    with pytest.raises(SystemExit):
        R.apply(plan, reps, Path("."))


def test_row_refuses_unequal_pi():
    plan = {"partition_types": {"a": {}}}
    with pytest.raises(SystemExit):
        R.apply(plan, [_rep("a", 2)], Path("."))


def test_id_seats_walk_the_polyline_off_blocks():
    pins = {c: (300.0 + 100 * c, 300.0) for c in range(4)}
    out, pts = R.seats({(0, "pc__pc"): (3, [[0, 4]]), (0, "pc__cfg_stack"): (3, [[0, 1]])}, (1067.0, 629.0), pins,
                       [(0.0, 700.0, 1100.0, 800.0)], (1149.12, 1520.64))
    assert sorted(out) == sorted(f"u_y_xd_kvpc0_{p}_0_{j}.q" for p in ("pc_pc", "pc_cfg_stack") for j in range(3))
    assert len(pts[0]) == 3 and all(not (700 <= y <= 800) for _, y in pts[0])


def test_ingress_bus_is_a_schema_key():
    spec = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_depth"]
    errs = []
    S._check([dict(inst="kvpc0", port="pc__pi", side="sink", bits=[0, 3], D=3, ingress_bus="i_phy")], spec, "$.x", errs)
    assert errs == []


def test_link_piped_port_deepens_the_pipe_instead_of_a_row():
    reps = [_rep("a", 3)]
    plan = {"partition_types": {"a": {"hard_cores": [dict(inst="kvpc0", module="m"), dict(inst="kvpc2", module="m")]}},
            "clock": {"core_link_pipe": {"types": ["a"], "modules": {"m": {"pc__pi": 1}}}}}
    done, _ = R.apply(plan, reps, Path("."))
    assert plan["clock"]["core_link_pipe"]["modules"]["m"]["pc__pi"] == 4
    assert [r["inst"] for r in plan["partition_types"]["a"]["relay_depth"]] == ["kvpc1"] and done["a"]["rows"] == 1


def test_row_keeps_no_ingress_bus_key():
    reps = [_rep("a", 3)]
    plan = {"partition_types": {"a": {}}}
    R.apply(plan, reps, Path("."))
    rows = plan["partition_types"]["a"]["relay_depth"]
    assert not any("ingress_bus" in r for r in rows) and sum("note" in r for r in rows) == 2
