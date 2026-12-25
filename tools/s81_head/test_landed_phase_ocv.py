"""LAND-HEAD-2: landed_phase_ocv (derated landed phase margin with the shared clk_aocv model)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import clk_aocv as CA  # noqa: E402
import landed_phase_ocv as LP  # noqa: E402


def _case(tmp_path):
    tree = {"taps": [{"port": "t_a__clk", "part": "a", "xy": [0, 0], "node": 1},
                     {"port": "t_b__clk", "part": "b", "xy": [1000, 0], "node": 2}],
            "node_buf": {"0": "b0", "1": "b1", "2": "b2"},
            "parent_of": {"r1": "b0", "b1": "r1", "b2": "b0"},
            "sites": {"b0": [500, 0], "r1": [250, 0], "b1": [0, 0], "b2": [1000, 0]}}
    plan = {"ports": [{"id": "p0", "src": {"part": "a"}, "dst": {"part": "b"}}]}
    T = CA.load(HERE.parent / "die_plan" / "clk_aocv_table_g021.json")
    arr = ({"t_a__clk": 1100.0, "t_b__clk": 1000.0}, {"b0": 100.0, "r1": 500.0, "b1": 1050.0, "b2": 950.0})
    return plan, tree, arr, T


def test_lca_and_branches(tmp_path):
    plan, tree, arr, T = _case(tmp_path)
    r = LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "regions")[0]
    assert r["lca"] == "b0" and r["stages_a"] == 2 and r["stages_b"] == 1
    assert r["unshared_a_ps"] == 1000.0 and r["unshared_b_ps"] == 900.0 and r["d_ps"] == -100.0
    assert abs(r["dist_um"] - 1000.0) < 1e-6


def test_matches_shared_model_and_droop(tmp_path):
    plan, tree, arr, T = _case(tmp_path)
    fc = T["classes"]["A"]["TT"]["cell_share"]
    a = dict(cell_ps=fc * 1000, net_ps=(1 - fc) * 1000, stages={"A": 2})
    b = dict(cell_ps=fc * 900, net_ps=(1 - fc) * 900, stages={"A": 1})
    reg = LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "regions")[0]
    same = LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "same")[0]
    pdn = CA.branch_pessimism(T, "TT", a, b, 1000.0, False, "setup")
    assert abs(reg["p_dn_ps"] - round(pdn, 2)) < 0.01
    # droop charged only across regions: exactly 5.11 % of the late branch cell delay
    assert abs((reg["p_dn_ps"] - same["p_dn_ps"]) - T["droop"]["one_sided_late_frac"] * fc * 1000) < 0.02
    # d = -100 grows by p_dn (a late, b early)
    assert abs(reg["derated_abs_ps"] - (100 + reg["p_dn_ps"])) < 0.02
    assert abs(reg["margin_ps"] - (416.5 - reg["derated_abs_ps"])) < 0.02


def _gate_json(tmp_path, late):
    (tmp_path / "tap_arrivals_TT.json").write_text(json.dumps(
        {"taps": [{"port": p, "late_ps": v} for p, v in late.items()]}))


def test_arrival_source_check_ok_mismatch_missing(tmp_path):
    """CA-ONESOURCE-1 (P-FALSE-GREEN): planner arr file and gate tap_arrivals json must agree per tap, else fail closed."""
    arr = ({"t_a__clk": 1100.0, "t_b__clk": 1000.0}, {})
    _gate_json(tmp_path, {"t_a__clk": 1100.2, "t_b__clk": 1000.0})
    n, bad = LP.arrival_source_check(tmp_path, "TT", arr)
    assert n == 2 and bad == []
    _gate_json(tmp_path, {"t_a__clk": 1125.0, "t_b__clk": 1000.0})
    n, bad = LP.arrival_source_check(tmp_path, "TT", arr)
    assert [b["port"] for b in bad] == ["t_a__clk"] and bad[0]["diff_ps"] == -25.0
    _gate_json(tmp_path, {"t_a__clk": 1100.0, "t_c__clk": 5.0})
    assert LP.arrival_source_check(tmp_path, "TT", arr)[1][0]["port"] == "t_c__clk"
    n, bad = LP.arrival_source_check(tmp_path / "nowhere", "TT", arr)
    assert bad and "missing" in bad[0]["reason"]


def _multi(tmp_path):
    """real HEAD regions.json: lep0N_w is a relay part of lep0N, ctl_estrip / ctl_nstrip belong to ctl"""
    reg = LP.load_part_region(HERE / "test_data" / "head_regions.json")
    assert len(reg) == 359 and reg["lep0N_w"] == "lep0N" and reg["ctl_estrip"] == "ctl" and reg["ctl_nstrip"] == "ctl"
    parts = ["lep0N", "lep0N_w", "ctl", "ctl_estrip", "host_e"]
    tree = {"taps": [{"port": f"t_{p}__clk", "part": p, "xy": [i * 500, 0], "node": i + 1} for i, p in enumerate(parts)],
            "node_buf": {str(i + 1): f"b{i + 1}" for i in range(len(parts))} | {"0": "b0"},
            "parent_of": {f"b{i + 1}": "b0" for i in range(len(parts))},
            "sites": {"b0": [0, 0]} | {f"b{i + 1}": [i * 500, 0] for i in range(len(parts))}}
    pairs = [("lep0N", "lep0N_w"), ("lep0N_w", "ctl_estrip"), ("ctl_estrip", "ctl"), ("ctl", "host_e")]
    plan = {"ports": [{"id": f"p{i}", "src": {"part": a}, "dst": {"part": b}} for i, (a, b) in enumerate(pairs)]}
    T = CA.load(HERE.parent / "die_plan" / "clk_aocv_table_g021.json")
    arr = ({f"t_{p}__clk": 1000.0 + 10 * i for i, p in enumerate(parts)}, {"b0": 100.0} | {f"b{i + 1}": 900.0 for i in range(len(parts))})
    return plan, tree, arr, T, reg


def test_rows_keyed_by_declared_region_not_partition(tmp_path):
    plan, tree, arr, T, reg = _multi(tmp_path)
    fine = LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "regions")
    assert {(r["src"], r["dst"]) for r in fine} == {("lep0N", "lep0N_w"), ("lep0N_w", "ctl_estrip"), ("ctl_estrip", "ctl"), ("ctl", "host_e")}
    rows = LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "regions", part_region=reg)
    assert {(r["src"], r["dst"]) for r in rows} == {("lep0N", "ctl"), ("ctl", reg["host_e"])}      # same-region ports are no crossings
    assert LP.analyse.dropped_same_region == 2
    assert {(r["src_part"], r["dst_part"]) for r in rows} == {("lep0N_w", "ctl_estrip"), ("ctl", "host_e")}


def test_partition_without_region_fails_closed(tmp_path):
    import pytest
    plan, tree, arr, T, reg = _multi(tmp_path)
    reg = {k: v for k, v in reg.items() if k != "host_e"}
    with pytest.raises(ValueError, match="host_e"):
        LP.analyse(plan, tree, arr, CA, T, "TT", 0.0, 416.5, "regions", part_region=reg)
