import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hgstrip as R  # noqa: E402


def _side():
    t = {"bands": {"p": {"rect_um": [10.0, 1.0, 20.0, 2.0]}},
         "bus_geometry": {"n": {"face": "N", "window_um": [100.0, 101.0]}, "s": {"face": "S", "window_um": [50.0, 51.0]},
                          "e": {"face": "E", "window_um": [7.0, 8.0]}, "w": {"face": "W", "window_um": [7.0, 8.0]}},
         "local_sources": [{"name": "p", "xy_um": [200.0, 5.0], "pin_xy_um": [200.0, 5.0], "band": {"rect_um": [190.0, 1.0, 200.0, 2.0]}}],
         "children": [{"xy_um": [30.0, 3.0]}], "mask": {"children": [{"xy_um": [30.0, 3.0]}], "up_xy": [8.0, 9.0]},
         "collector_root_xy": [8.0, 9.0], "reset_entry_um": [8.0, 9.0], "tree": {"relays": [{"xy": [1.0, 1.0]}]}}
    return {"collector": {"types": {"a": t, "b": copy.deepcopy(t)}, "edges": [{"hop_um": 5.0}]}}


BASE = {"partition_types": {"a": {"clock": {"landing_contract": {
    "collector_local_sources": [{"name": "p", "xy_um": [200.0, 5.0], "pin_xy_um": [200.0, 5.0]}], "collector_root_xy": [8.0, 9.0]}}}}}


def test_collector_geometry_moves_with_grown_types_only():
    side, before = _side(), _side()
    r, viol = R.shift_collector_geometry(side, {"a"}, 112.32, BASE)
    t = side["collector"]["types"]
    assert not viol and t["b"] == before["collector"]["types"]["b"]
    a = t["a"]
    assert a["bands"]["p"]["rect_um"] == [122.32, 1.0, 132.32, 2.0]
    g = a["bus_geometry"]
    assert g["n"]["window_um"] == [212.32, 213.32] and g["s"]["window_um"] == [162.32, 163.32]
    assert g["e"]["window_um"] == [7.0, 8.0] and g["w"]["window_um"] == [7.0, 8.0]
    assert a["local_sources"][0]["xy_um"] == a["local_sources"][0]["pin_xy_um"] == [312.32, 5.0]
    assert a["local_sources"][0]["band"]["rect_um"] == [302.32, 1.0, 312.32, 2.0]
    assert a["children"][0]["xy_um"] == a["mask"]["children"][0]["xy_um"] == [142.32, 3.0]
    assert a["mask"]["up_xy"] == a["collector_root_xy"] == a["reset_entry_um"] == [120.32, 9.0]
    assert a["tree"] == before["collector"]["types"]["a"]["tree"] and side["collector"]["edges"] == [{"hop_um": 5.0}]
    assert (r["types"], r["ns_windows"], r["checked"]) == (1, 2, 4)


def test_int_mask_children_count_is_skipped_and_dict_case_unchanged():
    # kv3_pv* sidecar types carry mask.children as an INT count (no coordinates): no exception, nothing else changes
    side, ref = _side(), _side()
    side["collector"]["types"]["a"]["mask"]["children"] = 1
    r, viol = R.shift_collector_geometry(side, {"a"}, 112.32, BASE)
    r2, _ = R.shift_collector_geometry(ref, {"a"}, 112.32, BASE)
    a, a2 = side["collector"]["types"]["a"], ref["collector"]["types"]["a"]
    assert not viol and a["mask"]["children"] == 1
    assert a["children"] == a2["children"] and a["mask"]["up_xy"] == a2["mask"]["up_xy"]
    assert r["mask_points"] == r2["mask_points"] - 1
