"""tests for apply_hard_core_move_override.py (KV-PV-REBUILD a3): TAP-NAME CHECK and the plan-level rider rules."""
import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("hcmo", HERE / "apply_hard_core_move_override.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


# ---------------------------------------------------------------------------------------------------- TAP-NAME CHECK
def test_tap_rebinds_flags_a_renumbered_density_tap():
    # the kv3_pv_v4ne case: a new site inserted before clk_t120 shifts the names that follow it
    before = {"clk_t119": (523.808, 1503.392), "clk_t120": (1657.824, 1503.392), "clk_t121": (1679.392, 1503.392)}
    after = {"clk_t119": (415.776, 1503.392), "clk_t120": (523.808, 1503.392), "clk_t121": (1657.824, 1503.392),
             "clk_t122": (1679.392, 1503.392)}
    r = M.tap_rebinds(before, after)
    assert [x[0] for x in r["rebound"]] == ["clk_t119", "clk_t120", "clk_t121"]
    assert r["added"] == ["clk_t122"] and r["removed"] == []
    assert r["rebound"][1][3] == pytest.approx(1134.016, abs=1e-3)


def test_tap_rebinds_tolerance_and_identity():
    same = {"clk_t1": (1.0, 2.0), "clk_t2": (3.0, 4.0)}
    assert M.tap_rebinds(same, dict(same)) == {"rebound": [], "added": [], "removed": []}
    nudged = {"clk_t1": (1.05, 2.0), "clk_t2": (3.0, 4.0)}
    assert M.tap_rebinds(same, nudged, tol=0.1)["rebound"] == []          # inside tolerance
    assert len(M.tap_rebinds(same, nudged, tol=0.01)["rebound"]) == 1      # outside it


def test_tap_rebinds_removed_tap():
    r = M.tap_rebinds({"a": (0, 0), "b": (1, 1)}, {"a": (0, 0)})
    assert r["removed"] == ["b"] and r["rebound"] == [] and r["added"] == []


# ---------------------------------------------------------------------------------------------------- move + rider rules
def plan(points=None, cores=None):
    return {"partition_types": {"T": {
        "outline_um": [200.0, 200.0],
        "hard_cores": cores or [
            {"inst": "A", "origin_um": [20.0, 150.0], "outline_um": [40.0, 30.0], "orient": "R0"},
            {"inst": "B", "origin_um": [120.0, 20.0], "outline_um": [40.0, 30.0], "orient": "R0"}],
        "clock": {"taps": [{"xy": [30.0, 160.0]}]},       # strictly inside A: attached, must ride
        "relay_sites": points or {"r0": [100.0, 100.0]}}}}


def test_attached_tap_rides_with_its_core():
    out, rep = M.apply_moves(plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    assert out["partition_types"]["T"]["hard_cores"][0]["origin_um"] == [20.0, 123.0]
    assert out["partition_types"]["T"]["clock"]["taps"][0]["xy"] == [30.0, 133.0]
    assert [r["path"] for r in rep["riders_moved"]] == ["clock.taps[0].xy"]


def test_staying_point_inside_new_footprint_refuses():
    with pytest.raises(ValueError, match="inside the new footprint"):
        M.apply_moves(plan(points={"r0": [30.0, 140.0]}), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)


def test_core_gap_below_minimum_refuses():
    # B (120..160 x 20..50) -> (65.46..105.46 x 155..185): 5.46 um east of A (20..60 x 150..180), y-overlapping it
    with pytest.raises(ValueError, match="min-gap"):
        M.apply_moves(plan(), "T", {"B": (-54.54, 135.0)}, min_gap=10.8, halo=0.5, edge=4.32)


def test_off_grid_offset_refuses():
    with pytest.raises(ValueError, match="site grid"):
        M.apply_moves(plan(), "T", {"A": (0.0, -27.01)}, min_gap=10.8, halo=0.5, edge=4.32)


def test_plan_in_is_not_mutated():
    p = plan()
    M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    assert p["partition_types"]["T"]["hard_cores"][0]["origin_um"] == [20.0, 150.0]
    assert p["partition_types"]["T"]["clock"]["taps"][0]["xy"] == [30.0, 160.0]
