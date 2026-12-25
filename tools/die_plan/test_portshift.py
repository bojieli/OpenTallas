"""Tests for portshift.py (PORT-SHIFT precheck).   python3 -m pytest -q tools/die_plan/test_portshift.py"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import portshift as PS  # noqa: E402


def plan():
    return dict(partitions=[dict(name="a", origin_um=[0.0, 0.0]), dict(name="b", origin_um=[100.0, 0.0]),
                            dict(name="c", origin_um=[0.0, 500.0])],
                ports=[dict(id="ab", face="E", src=dict(part="a"), dst=dict(part="b"), window_um=[10.0, 20.0]),
                       dict(id="ac", face="N", src=dict(part="a"), dst=dict(part="c"), window_um=[30.0, 40.0]),
                       dict(id="nowin", face="E", src=dict(part="a"), dst=dict(part="b"))])


def moved(dy=432.0, dx=0.0):
    n = copy.deepcopy(plan())
    for p in n["partitions"]:
        p["origin_um"] = [p["origin_um"][0] + dx, p["origin_um"][1] + dy]
    for q in n["ports"]:
        if "window_um" in q:
            sh = dy if q["face"] in ("E", "W") else dx
            q["window_um"] = [q["window_um"][0] + sh, q["window_um"][1] + sh]
    return n


def test_rigid_shift_is_ok():
    r = PS.compare(plan(), moved())
    assert r["unexplained"] == [] and r["ok"] == 2


def test_stray_grid_step_is_found():
    n = moved()
    n["ports"][0]["window_um"][0] += 8.64
    n["ports"][0]["window_um"][1] += 8.64
    r = PS.compare(plan(), n)
    assert [b["id"] for b in r["unexplained"]] == ["ab"]
    assert r["unexplained"][0]["window_shift"] == 440.64 and r["unexplained"][0]["src_shift"] == 432.0


def test_width_change_is_found():
    n = moved()
    n["ports"][0]["window_um"][1] += 1.2
    assert [b["id"] for b in PS.compare(plan(), n)["unexplained"]] == ["ab"]


def test_ends_moved_differently_is_found():
    n = moved()
    n["partitions"][1]["origin_um"][1] += 8.64      # dst moved 8.64 more than src
    assert "ab" in [b["id"] for b in PS.compare(plan(), n)["unexplained"]]


def test_intended_list_accepts_change_and_added_ports():
    n = moved()
    n["ports"][0]["window_um"] = [0.0, 5.0]
    n["ports"].append(dict(id="new", face="E", src=dict(part="a"), dst=dict(part="b"), window_um=[1.0, 2.0]))
    r = PS.compare(plan(), n)
    assert [b["id"] for b in r["unexplained"]] == ["ab"] and r["added_not_intended"] == ["new"]
    r = PS.compare(plan(), n, ["ab", "new"])
    assert r["unexplained"] == [] and r["added_not_intended"] == [] and r["intended"] == 1


def test_removed_port_is_found():
    n = moved()
    n["ports"] = n["ports"][1:]
    assert PS.compare(plan(), n)["removed_not_intended"] == ["ab"]


def test_exit_code(tmp_path):
    import json
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps(plan()))
    n = moved()
    b.write_text(json.dumps(n))
    assert PS.main(["x", str(a), str(b)]) == 0
    n["ports"][1]["window_um"][0] += 8.64
    b.write_text(json.dumps(n))
    assert PS.main(["x", str(a), str(b)]) == 1


def test_window_gained_or_lost_is_found():
    n = moved()
    del n["ports"][0]["window_um"]
    assert [b["id"] for b in PS.compare(plan(), n)["unexplained"]] == ["ab"]
    n2 = moved()
    n2["ports"][2]["window_um"] = [1.0, 2.0]            # 'nowin' gains a window
    r = PS.compare(plan(), n2)
    assert [b["id"] for b in r["unexplained"]] == ["nowin"] and "gained" in r["unexplained"][0]["why"]


def test_face_change_is_found():
    n = moved()
    n["ports"][0]["face"] = "W"
    r = PS.compare(plan(), n)
    assert [b["id"] for b in r["unexplained"]] == ["ab"] and r["unexplained"][0]["why"] == "face changed"


def test_repointed_dst_or_bus_is_found():
    n = moved()
    n["ports"][0]["dst"] = dict(part="c")
    n["ports"][1]["src"] = dict(part="a", bus="other")
    r = PS.compare(plan(), n)
    assert sorted(b["id"] for b in r["unexplained"]) == ["ab", "ac"]
    assert all(b["why"] == "re-pointed" for b in r["unexplained"])


def test_structure_changes_accepted_when_intended():
    n = moved()
    n["ports"][0]["face"] = "W"
    n["ports"][1]["dst"] = dict(part="b")
    r = PS.compare(plan(), n, ["ab", "ac"])
    assert r["unexplained"] == [] and r["intended"] == 2


def test_skipped_count_is_reported(capsys, tmp_path):
    import json
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps(plan()))
    b.write_text(json.dumps(moved()))
    assert PS.compare(plan(), moved())["skipped"] == 1
    PS.main(["x", str(a), str(b)])
    assert "skipped (no window on either side) 1" in capsys.readouterr().out
