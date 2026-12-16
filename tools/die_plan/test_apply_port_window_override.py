"""tests for apply_port_window_override.py (KV-PV-REBUILD b3): the receipted shared-cut port-window patch."""
import importlib.util
import json
import sys
import types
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


# --- refusal shape (no KeyError / TypeError tracebacks) ---------------------------------------------------------------------

def test_duplicate_patch_id_refuses():
    rows = patch(("L1", 64, (10.0, 20.0), (10.0, 28.0)), ("L1", 64, (10.0, 20.0), (10.0, 28.0)))
    with pytest.raises(ValueError, match=r"REFUSED:[\s\S]*duplicate patch id L1"):
        M.apply_patch(plan(), rows)


@pytest.mark.parametrize("key", ["id", "width", "old_window_um", "new_window_um"])
def test_missing_key_row_refuses_cleanly(key):
    rows = patch(("L1", 64, (10.0, 20.0), (10.0, 28.0)), ("L2", 64, (22.0, 32.0), (28.5, 46.5)))
    del rows[1][key]
    with pytest.raises(ValueError, match=rf"REFUSED:[\s\S]*patch row 1 .*missing required key\(s\) {key}"):
        M.apply_patch(plan(), rows)


def test_empty_or_non_list_patch_refuses():
    for bad in ([], {"id": "L1"}):
        with pytest.raises(ValueError, match="REFUSED"):
            M.apply_patch(plan(), bad)


def test_nan_or_reversed_windows_refuse():
    with pytest.raises(ValueError, match="old_window_um .*finite"):
        M.apply_patch(plan(), patch(("L1", 64, (float("nan"), float("nan")), (10.0, 28.0))))
    p = plan()
    p["ports"][2]["window_um"] = [152.0, 150.0]                              # reversed unpatched window: overlap uncheckable
    with pytest.raises(ValueError, match="L3 on the same cut has no resolvable window_um"):
        M.apply_patch(p, patch(("L1", 64, (10.0, 20.0), (140.0, 151.0))))


def test_integral_float_width_accepted():
    out, _ = M.apply_patch(plan(), patch(("L1", 64.0, (10.0, 20.0), (10.0, 21.0))))
    assert out["ports"][0]["window_um"] == [10.0, 21.0]


def test_resolved_window_overlap_refuses_naming_the_resolved_window():
    p = plan()
    del p["ports"][2]["window_um"]                                           # L3: window comes from the type bus declaration
    resolve = lambda q: [150.0, 152.0] if q["id"] == "L3" else None
    with pytest.raises(ValueError, match=r"overlaps unpatched port L3 resolved window \[150\.0, 152\.0\]"):
        M.apply_patch(p, patch(("L1", 64, (10.0, 20.0), (140.0, 151.0))), resolve=resolve)
    out, _ = M.apply_patch(p, GOOD, resolve=resolve)                         # no overlap -> accepted
    assert "window_um" not in out["ports"][2]


def test_unresolvable_unpatched_window_refuses():
    p = plan()
    del p["ports"][2]["window_um"]

    def boom(q):
        raise KeyError("bus")
    for resolve in (None, boom):
        with pytest.raises(ValueError, match="L3 on the same cut has no resolvable window_um"):
            M.apply_patch(p, GOOD, resolve=resolve)


# --- main(): schema.py replaced by a stub (a synthetic plan does not satisfy the full schema) --------------------------------

class _StubPlan:
    def __init__(self, plan, path):
        self.plan = plan

    def _resolve_port(self, q):
        return {"window_um": q.get("window_um")}


@pytest.fixture
def stub_schema(monkeypatch):
    stub = types.ModuleType("schema")
    stub.validate = lambda plan: []
    stub.Plan = _StubPlan
    monkeypatch.setitem(sys.modules, "schema", stub)
    return stub


def _files(tmp_path, p=None, rows=None):
    pin, pp = tmp_path / "plan_in.json", tmp_path / "patch.json"
    pin.write_text(json.dumps(p or plan()))
    pp.write_text(json.dumps(rows or GOOD))
    return pin, pp, tmp_path / "out.json"


def test_main_refuses_existing_out(stub_schema, tmp_path):
    pin, pp, out = _files(tmp_path)
    out.write_text("KEEP\n")
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t"]) == 2
    assert out.read_text() == "KEEP\n"
    assert not Path(str(out) + ".receipt.json").exists()


def test_main_writes_out_and_receipt(stub_schema, tmp_path):
    pin, pp, out = _files(tmp_path)
    before = pin.read_bytes()
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "widen"]) == 0
    assert pin.read_bytes() == before                                         # PLAN_IN untouched
    w = {q["id"]: q["window_um"] for q in json.loads(out.read_text())["ports"]}
    assert w["L1"] == [10.0, 28.0] and w["L2"] == [28.5, 46.5]
    r = json.loads(Path(str(out) + ".receipt.json").read_text())
    assert r["plan_in_sha256"] == M.sha256_file(pin)
    assert r["patch_sha256"] == M.sha256_file(pp)
    assert r["out_sha256"] == M.sha256_file(out)
    assert r["why"] == "widen"
    assert [x["id"] for x in r["report"]["links"]] == ["L1", "L2"]


def test_main_port_without_id_elsewhere_is_fine(stub_schema, tmp_path):
    p = plan()
    p["ports"].append({"face": "E", "width": 8, "window_um": [60.0, 62.0], "src": {"part": "b"}, "dst": {"part": "c"}})
    pin, pp, out = _files(tmp_path, p)
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t"]) == 0


def test_main_bad_json_or_plan_refuses(stub_schema, tmp_path):
    pin, pp, out = _files(tmp_path)
    pp.write_text("[{\"id\": ")                                              # truncated patch
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t"]) == 2
    pp.write_text(json.dumps(GOOD))
    pin.write_text(json.dumps({"ports": plan()["ports"]}))                   # no partitions
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t"]) == 2
    assert not out.exists()


def test_main_dry_writes_nothing(stub_schema, tmp_path):
    pin, pp, out = _files(tmp_path)
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t", "--dry"]) == 0
    assert sorted(x.name for x in tmp_path.iterdir()) == ["patch.json", "plan_in.json"]


def test_main_segmented_port_needs_drop_segments(stub_schema, tmp_path):
    p = plan()
    segs = [{"pins": 40, "window_um": [10.0, 14.0]}, {"pins": 24, "window_um": [17.0, 20.0]}]
    p["ports"][0]["segments"] = segs
    pin, pp, out = _files(tmp_path, p)
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t"]) == 2
    assert sorted(x.name for x in tmp_path.iterdir()) == ["patch.json", "plan_in.json"]
    assert M.main([str(pin), str(out), "--patch", str(pp), "--why", "t", "--drop-segments"]) == 0
    assert "segments" not in json.loads(out.read_text())["ports"][0]
    r = json.loads(Path(str(out) + ".receipt.json").read_text())
    assert r["report"]["links"][0]["segments_dropped"] == segs
    assert r["out_sha256"] == M.sha256_file(out)
