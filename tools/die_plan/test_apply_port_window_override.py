"""tests for apply_port_window_override.py (KV-PV-REBUILD b3): the receipted shared-cut port-window patch."""
import importlib.util
import json
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pwo", HERE / "apply_port_window_override.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def plan():
    """two 100 x 200 instances abutting on a vertical cut at x = 100 (shared y span 0..200), plus a third on the far side"""
    return {
        "partition_types": {"TA": {"outline_um": [100.0, 200.0]}, "TB": {"outline_um": [100.0, 200.0]}},
        "partitions": {"a": {"type": "TA", "origin_um": [0.0, 0.0]}, "b": {"type": "TB", "origin_um": [100.0, 0.0]},
                       "c": {"type": "TB", "origin_um": [200.0, 0.0]}},
        "ports": [
            {"id": "L1", "face": "E", "width": 64, "window_um": [10.0, 20.0], "src": {"part": "a"}, "dst": {"part": "b"}},
            {"id": "L2", "face": "W", "width": 64, "window_um": [22.0, 32.0], "src": {"part": "b"}, "dst": {"part": "a"}},
            {"id": "L3", "face": "E", "width": 8, "window_um": [150.0, 152.0], "src": {"part": "a"}, "dst": {"part": "b"}},
            {"id": "X1", "face": "E", "width": 8, "window_um": [40.0, 42.0], "src": {"part": "b"}, "dst": {"part": "c"}},
        ]}


def patch(*rows):
    return [{"id": i, "width": w, "old_window_um": list(o), "new_window_um": list(n)} for i, w, o, n in rows]


GOOD = patch(("L1", 64, (10.0, 20.0), (10.0, 28.0)), ("L2", 64, (22.0, 32.0), (28.5, 46.5)))


def test_widens_windows_and_reports():
    p = plan()
    out, rep = M.apply_patch(p, GOOD)
    w = {q["id"]: q["window_um"] for q in out["ports"]}
    assert w["L1"] == [10.0, 28.0] and w["L2"] == [28.5, 46.5]
    assert w["L3"] == [150.0, 152.0] and w["X1"] == [40.0, 42.0]          # untouched
    assert rep["cut"] == ["a", "b"] and rep["axis"] == "y" and rep["shared_span_um"] == [0.0, 200.0]
    assert rep["links"][0]["bits_per_um_old"] == 6.4 and rep["links"][0]["bits_per_um_new"] == pytest.approx(3.556, abs=1e-3)
    assert p["ports"][0]["window_um"] == [10.0, 20.0]                        # PLAN_IN not mutated


def test_stale_patch_refuses():
    with pytest.raises(ValueError, match="stale patch"):
        M.apply_patch(plan(), patch(("L1", 64, (11.0, 20.0), (10.0, 28.0))))


def test_width_mismatch_refuses():
    with pytest.raises(ValueError, match="width"):
        M.apply_patch(plan(), patch(("L1", 32, (10.0, 20.0), (10.0, 28.0))))


def test_links_of_two_cuts_refuse():
    with pytest.raises(ValueError, match="one shared cut"):
        M.apply_patch(plan(), patch(("L1", 64, (10.0, 20.0), (10.0, 28.0)), ("X1", 8, (40.0, 42.0), (40.0, 44.0))))


def test_window_outside_shared_span_refuses():
    with pytest.raises(ValueError, match="leaves the shared"):
        M.apply_patch(plan(), patch(("L1", 64, (10.0, 20.0), (190.0, 205.0))))


def test_overlapping_new_windows_refuse():
    with pytest.raises(ValueError, match="overlap"):
        M.apply_patch(plan(), patch(("L1", 64, (10.0, 20.0), (10.0, 30.0)), ("L2", 64, (22.0, 32.0), (29.0, 40.0))))


def test_order_change_refuses():
    with pytest.raises(ValueError, match="link order"):
        M.apply_patch(plan(), patch(("L1", 64, (10.0, 20.0), (60.0, 70.0)), ("L2", 64, (22.0, 32.0), (30.0, 40.0))))


def test_collision_with_unpatched_port_on_the_cut_refuses():
    with pytest.raises(ValueError, match="overlaps unpatched port L3"):
        M.apply_patch(plan(), patch(("L1", 64, (10.0, 20.0), (140.0, 151.0))))


def test_segmented_port_refused_without_flag_and_dropped_with_it():
    p = plan()
    p["ports"][0]["segments"] = [{"pins": 40, "window_um": [10.0, 14.0]}, {"pins": 24, "window_um": [17.0, 20.0]}]
    with pytest.raises(ValueError, match="drop-segments"):
        M.apply_patch(p, GOOD)
    out, rep = M.apply_patch(p, GOOD, drop_segments=True)
    assert "segments" not in out["ports"][0]
    assert rep["links"][0]["segments_dropped"] == p["ports"][0]["segments"]   # recorded, so it can be reversed
    assert "segments" in p["ports"][0]                                       # PLAN_IN not mutated


def test_diff_paths_reports_only_window_changes():
    p = plan()
    out, _ = M.apply_patch(p, GOOD)
    d = M.diff_paths(p, out)
    assert d and all(".window_um" in x for x in d)
    assert json.dumps(p) != json.dumps(out)
