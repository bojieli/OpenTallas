"""KV-GATES 12-06: rows_kv_xgrow takes the whole Plan for a recentred type (AttributeError '_P' has no attribute 'parts' on kv3_hub_C /
kv3_sys_c) and keeps the two-attribute view otherwise."""
from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_xgrow as X


def _mods():
    seen = {}
    S = SimpleNamespace(Plan=lambda raw, path: seen.setdefault("plan", (raw, path)) and "PLAN")
    R = SimpleNamespace(_TapView=lambda raw, types: "VIEW")
    return R, S, seen


def test_recentred_type_gets_the_whole_plan_with_the_candidate_types():
    R, S, seen = _mods()
    types = {"t": {"clock": {"tap_recentre": True}}}
    assert X.tap_view(R, S, {"budgets": {}, "partition_types": {}}, types, "t", "p.json") == "PLAN"
    assert seen["plan"][0]["partition_types"] is types and seen["plan"][1] == "p.json"


def test_plain_type_keeps_the_small_view():
    R, S, seen = _mods()
    assert X.tap_view(R, S, {}, {"t": {"clock": {}}}, "t", "p.json") == "VIEW" and not seen


def test_lattice_refuses_off_grid_sizes():
    import pytest
    with pytest.raises(SystemExit):
        X.lattice(100.0, "--grow-x")


def _gate_plan(rect, pin, window=(1500.0, 1600.0)):
    """one grown type with one soft landing band whose window lives on the die PORT (the KV form): the port's die window
    1500-1600 maps to the type-local window 500-600 on face S, so the real entry pin is (550, 0)."""
    return {"partitions": [{"name": "p0", "type": "T", "origin_um": [1000.0, 2000.0]}],
            "partition_types": {"T": {"outline_um": [1080.0, 1520.64], "buses": [{"name": "b", "dir": "in", "width": 64}],
                                      "clock": {"landing_contract": {
                                          "bands": {"b": {"rect_um": list(rect), "max_pin_to_band_hop_um": 100.0}},
                                          "collector_local_sources": [{"name": "b", "xy_um": list(pin),
                                                                       "pin_xy_um": list(pin)}]}}}},
            "ports": [{"id": "P0", "face": "S", "window_um": [float(window[0]), float(window[1])],
                       "src": {"part": "@die", "bus": "x"}, "dst": {"part": "p0", "bus": "b"}}]}


IN_REACH = [500.0, 100.0, 600.0, 150.0]          # far hop 200.0 um from (550, 0)
OVER_REACH = [500.0, 100.0, 1000.0, 150.0]       # far hop 600.0 um


def test_band_census_measures_from_the_real_window_not_the_recorded_pin():
    raw = _gate_plan(OVER_REACH, [975.0, 0.0])
    got = X.band_census(raw, "T", X._frame_shift().bus_windows(raw)["T"])
    assert got["b"][0] == 600.0 and got["b"][1] == "onface_STALE" and got["b"][3] == [500.0, 600.0]
    # the stale pin is exactly what makes the plan's own check pass: 475 um of x + 150 of y measured from (975, 0) is 625,
    # but the pin the contract records sits 375 um outside the window it is supposed to be the centre of
    assert X.band_census(_gate_plan(IN_REACH, [550.0, 0.0]), "T", X._frame_shift().bus_windows(_gate_plan(IN_REACH, [550.0, 0.0]))["T"])["b"][:2] \
        == (200.0, "onface_inside")


def test_band_reach_gate_refuses_a_planted_over_reach_band():
    rep, viol = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(OVER_REACH, [550.0, 0.0]), ["T"])
    assert len(viol) == 1 and "over the 402.84 um reach" in viol[0]
    assert rep["broke"] == [dict(type="T", band="b", far_hop_um=600.0, was_um=200.0, window_um=[500.0, 600.0],
                                 recorded_pin_xy_um=[550.0, 0.0], pin_class="onface_inside")]
    assert (rep["measured"], rep["over_in"], rep["over_out"], rep["no_window"]) == (1, 0, 1, 0)


def test_band_reach_gate_refuses_a_planted_stale_pin():
    rep, viol = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [1630.0, 0.0]), ["T"])
    assert len(viol) == 1 and "outside the real port window" in viol[0]
    assert rep["pins"] == [dict(type="T", band="b", recorded_pin_xy_um=[1630.0, 0.0], window_um=[500.0, 600.0],
                                far_hop_um=200.0)]
    assert (rep["stale_in"], rep["stale_out"]) == (0, 1)


def test_band_reach_gate_reports_but_never_refuses_what_the_row_was_handed():
    """the KV base of this row carries 73 bands already over reach (REFLOOR census, 49 types): an absolute gate could not pass,
    so the row is judged on its own damage only -- unchanged, and improved, bands are counted and let through."""
    rep, viol = X.band_reach_gate(_gate_plan(OVER_REACH, [1630.0, 0.0]), _gate_plan(OVER_REACH, [1630.0, 0.0]), ["T"])
    assert not viol and (rep["over_in"], rep["over_out"], rep["stale_in"], rep["stale_out"]) == (1, 1, 1, 1)
    assert rep["worst"] == [[600.0, "T", "b", "onface_STALE", 600.0]]
    better, viol2 = X.band_reach_gate(_gate_plan(OVER_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [550.0, 0.0]), ["T"])
    assert not viol2 and (better["over_in"], better["over_out"]) == (1, 0)


def test_main_only_uses_frame_shift_names_that_exist():
    """main() binds its own local FS = frame_shift, while the module-level census helpers go through _frame_shift().  Mixing the
    two only shows up on a full row run (FS() inside main is the module, not the accessor), so check the names statically."""
    import inspect
    import re
    src = inspect.getsource(X.main)
    names = set(re.findall(r"\bFS\.([A-Za-z_][A-Za-z0-9_]*)", src))
    assert {"shift_type", "rigid_window", "bus_windows", "r6", "KEY"} <= names <= set(dir(X._frame_shift()))
    assert not re.search(r"\bFS\(\)", src) and X._frame_shift().__name__ == "frame_shift"


def test_band_reach_gate_skips_a_band_whose_window_nothing_resolves():
    raw = _gate_plan(OVER_REACH, [550.0, 0.0])
    raw["ports"] = []
    rep, viol = X.band_reach_gate(raw, raw, ["T"])
    assert not viol and (rep["measured"], rep["no_window"]) == (0, 1)


def test_collector_mask_child_count_is_not_a_point_list():
    side = {"collector": {"types": {"kv3_hub_C": {"mask": {"children": 4, "up_xy": [10.0, 1.0]}}}}}
    n = X.collector_piecewise(side, {"kv3_hub_C"}, lambda tn, x: x + 8.64)
    assert side["collector"]["types"]["kv3_hub_C"]["mask"] == {"children": 4, "up_xy": [18.64, 1.0]} and n["points"] == 1
