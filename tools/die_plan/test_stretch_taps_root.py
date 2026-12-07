"""STRETCH 12-06: one injective old -> new tap map, the plan tree of a second gate row, fail-fast stale rows, stale_derived"""
import json

import pytest

import channel_stretch as CS
import die_frame_stretch as D
import schema as S
import stale_derived as SD


def test_tap_index_map_is_one_to_one_when_the_grid_grows():
    old = [("clk", 0.0, 0.0), ("clk_t1", 100.0, 0.0), ("clk_t2", 104.0, 0.0)]          # t1 and t2 both nearest to new tap 1
    new = [("clk", 0.0, 0.0), ("clk_t1", 102.0, 0.0), ("clk_t2", 200.0, 0.0), ("clk_t3", 300.0, 0.0)]
    idx, collapsed = CS.tap_index_map(old, new, 2)
    assert collapsed == [] and len(set(idx.values())) == len(idx) == 5
    assert idx[0] == 0 and {idx[1], idx[2]} == {1, 2} and idx[3] == 4 and idx[4] == 5  # added taps keep their rows behind the grid


def test_tap_index_map_reports_a_smaller_grid():
    idx, collapsed = CS.tap_index_map([("clk", 0.0, 0.0), ("clk_t1", 10.0, 0.0)], [("clk", 0.0, 0.0)], 1)
    assert collapsed == [1] and idx == {0: 0, 1: 0, 2: 1}


def _plans():
    t = {"outline_um": [400.0, 100.0], "clock": {"tap_mode": "grid+explicit",
                                                 "added_taps": [{"name": "clk_t3", "xy": [50.0, 50.0]}],
                                                 "taps": [{"name": "clk_t1", "xy": [100.0, 0.0]}, {"name": "clk_t2", "xy": [104.0, 0.0]},
                                                          {"name": "clk_t3", "xy": [50.0, 50.0]}],
                                                 "win": {"clk_t1": 1, "clk_t2": 2, "clk_t3": 3}}}
    old = {"partition_types": {"t": t}, "clock": {"tap_window": {"per_port_ps": {"t": {"clk_t1": 11, "clk_t2": 12, "clk_t3": 13}, "u": {"clk_t1": 7}}}}}
    return old, json.loads(json.dumps(old))


def test_rederive_taps_renames_type_and_die_tables_through_one_map(monkeypatch):
    old, new = _plans()
    grids = {id(old): [("clk", 0.0, 0.0), ("clk_t1", 100.0, 0.0), ("clk_t2", 104.0, 0.0)],
             id(new): [("clk", 0.0, 0.0), ("clk_t1", 102.0, 0.0), ("clk_t2", 200.0, 0.0), ("clk_t3", 300.0, 0.0)]}
    monkeypatch.setattr(S, "Plan", lambda raw, path=None: raw)
    monkeypatch.setattr(S, "_grid_taps", lambda P, tn: grids[id(P)])
    rep = CS.rederive_taps(old, new, "t", None, "x.json", mpt_fn=lambda q: q)
    ck = new["partition_types"]["t"]["clock"]
    names = [e["name"] for e in ck["taps"]]
    assert ck["added_taps"][0]["name"] == "clk_t4" and sorted(names) == ["clk_t1", "clk_t2", "clk_t4"] and len(set(names)) == 3
    assert ck["win"]["clk_t4"] == 3 and len(ck["win"]) == 3                             # no dict row overwritten
    rows = new["clock"]["tap_window"]["per_port_ps"]
    assert rows["t"]["clk_t4"] == 13 and sorted(rows["t"]) == ["clk_t1", "clk_t2", "clk_t4"] and rows["u"] == {"clk_t1": 7}
    assert rep["collapsed"] == [] and rep["die_tables"] == 1 and rep["dropped_duplicate_rows"] == []
    assert not [f for f in SD.findings(new, grid_fn=lambda tn: 4) if f["class"] in ("TAPDUP", "TAPNAME", "TAPKEY", "TAPREF")]


def test_resolve_root_of_the_second_gate_row(tmp_path, monkeypatch):
    launch = tmp_path / "gate" / "launch"
    (launch / "physical" / "die_plan").mkdir(parents=True)
    plan = tmp_path / "lane" / "RAD9" / "RDA100" / "work" / "apply_0.json"
    plan.parent.mkdir(parents=True)
    assert D.resolve_root(str(plan), environ={}, cwd=str(launch)) == (str(launch.resolve()), "working directory")
    assert D.resolve_root(str(plan), environ={"OT_REPO_ROOT": str(launch)}, cwd=str(tmp_path))[1] == "$OT_REPO_ROOT"
    assert D.resolve_root(str(plan), environ={}, cwd=str(tmp_path))[0] is None
    assert D.resolve_root(str(plan), str(tmp_path))[1] == "--repo-root"
    tree = tmp_path / "tree"
    p2 = tree / "physical" / "die_plan" / "s81" / "plan.json"
    p2.parent.mkdir(parents=True)
    assert D.resolve_root(str(p2), environ={}, cwd=str(tmp_path)) == (str(tree.resolve()), "3 levels above the plan")
    with pytest.raises(SystemExit, match="needs the plan tree"):
        monkeypatch.chdir(tmp_path)
        monkeypatch.delenv("OT_REPO_ROOT", raising=False)
        D.apply({"partition_types": {}, "partitions": [], "die": {"outline_um": [1, 1]}}, "x", plan_path=str(plan), reset_post=True)


def test_reset_post_errors_lists_every_failure():
    rp = {"resite": {"errors": ["a: ResetError: x"], "types": {"b": {"unresolved": ["rst_rl_3"]}, "c": {"unresolved": []}}},
          "die_relays": {"error": "ResetError: y"}, "tap_rows": {"rows": 236, "types": 236}}     # the real tap_rows shape: types is a count
    e = D.reset_post_errors(rp)
    assert len(e) == 3 and any("die_relays" in x for x in e) and any("rst_rl_3" in x for x in e)


def test_main_refuses_stale_rows_unless_provisional(tmp_path, monkeypatch):
    import test_die_frame_stretch as T
    src = tmp_path / "in.json"
    src.write_text(json.dumps(T.plan()))
    real = D.apply

    def fake(*a, **k):
        new, rep = real(*a, **k)
        rep["reset_post_errors"] = ["resite: t: ResetError: no"]
        return new, rep
    monkeypatch.setattr(D, "apply", fake)
    with pytest.raises(SystemExit, match="1 stale derived row"):
        D.main([str(src), str(tmp_path / "o1.json"), "--types", "^col_", "--gap-um", "50", "--grid-um", "10", "--no-retap", "--report", str(tmp_path / "r1.json")])
    assert not (tmp_path / "o1.json").exists() and json.loads((tmp_path / "r1.json").read_text())["provisional"] is True
    D.main([str(src), str(tmp_path / "o2.json"), "--types", "^col_", "--gap-um", "50", "--grid-um", "10", "--no-retap", "--provisional"])
    assert (tmp_path / "o2.json").exists()


def test_stale_derived_classes():
    raw = {"die": {"outline_um": [1000.0, 1000.0]},
           "partition_types": {"t": {"outline_um": [400.0, 100.0], "hard_cores": [{"inst": "m", "origin_um": [350.0, 0.0], "outline_um": [100.0, 50.0]}],
                                     "clock": {"tap_mode": "grid+explicit",
                                               "added_taps": [{"name": "clk_t2", "xy": [50.0, 50.0]}, {"name": "clk_t2", "xy": [60.0, 150.0]}],
                                               "landing_reader_start": {"raw": "rst_rl_9"}, "x": "rr_t40",
                                               "reset_tree_anchor": {"inputs": {}, "relays": {"rst_rl_1": {"depth": 1, "xy": [0, 0]}}}}}},
           "partitions": [{"name": "p", "type": "t", "origin_um": [700.0, 0.0]}], "ports": [],
           "clock": {"tap_window": {"per_port_ps": {"t": {"clk_t1": 1, "clk_t77": 2}}}},
           "reset": {"die_relays": {"a": {"parent": "nope", "site": 0, "sites_um": [[2000.0, 5.0]]}}}}
    fs = SD.findings(raw, grid_fn=lambda tn: 3)
    cls = {f["class"] for f in fs}
    assert {"TAPDUP", "TAPNAME", "TAPREF", "TAPKEY", "TAPROW", "ANCHORREF", "DIERELAY", "OUTSIDE"} <= cls
    assert sum(1 for f in fs if f["class"] == "OUTSIDE") == 3 and sum(1 for f in fs if f["class"] == "DIERELAY") == 2
    assert SD.summary(fs)["TAPDUP"] == {"n": 1, "types": 1}
