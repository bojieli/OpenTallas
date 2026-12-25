"""tests for apply_hard_core_move_override.py (KV-PV-REBUILD a3): TAP-NAME CHECK and the plan-level rider rules."""
import importlib.util
import os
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


# ---------------------------------------------------------------------------------------------------- --displace-riders (KV-PV2NE)
def test_no_displace_keeps_the_old_refusal():
    with pytest.raises(ValueError, match="inside the new footprint"):
        M.apply_moves(plan(points={"r0": [30.0, 140.0]}), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)


def test_displaced_rider_lands_legally_and_is_receipted():
    # A moves 20..60 x 150..180 -> 20..60 x 123..153; relay site (30, 140) is covered; +x steps of 5.4 reach x 62.4 > 60.5
    out, rep = M.apply_moves(plan(points={"r0": [30.0, 140.0]}), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                             displace=(5.4, 0.0), max_unmodeled=40.0)
    assert out["partition_types"]["T"]["relay_sites"]["r0"] == [62.4, 140.0]
    assert rep["riders_displaced"] == [{"core": "A", "path": "relay_sites.r0", "from": [30.0, 140.0], "to": [62.4, 140.0], "k": 6,
                                        "unmodeled_shift_um": 32.4}]


def test_rider_with_no_legal_spot_refuses():
    # one -x step of 27 um from (30, 140) lands at x 3.0, outside the outline less the 4.32 edge: no legal spot
    with pytest.raises(ValueError, match="no legal spot"):
        M.apply_moves(plan(points={"r0": [30.0, 140.0]}), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                      displace=(-27.0, 0.0))


def test_non_rider_point_still_refuses_with_displace():
    p = plan(points={"r0": [100.0, 100.0]})
    p["partition_types"]["T"]["pins"] = {"x": [30.0, 140.0]}            # not a rider class
    with pytest.raises(ValueError, match="inside the new footprint"):
        M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))


def test_displacement_reach_limit_refuses():
    p = plan(points={"r0": [100.0, 100.0]})
    p["partition_types"]["T"]["clock"]["landing_contract"] = {"collector_tree": {"relays": [
        {"name": "u0", "xy": [30.0, 140.0], "d": "a", "q": "b"},
        {"name": "u1", "xy": [30.0, 100.0], "d": "b", "q": "c"}]}}
    out, rep = M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))
    assert rep["displaced_hops_max_um"] == pytest.approx(72.4)          # |62.4-30| + |140-100|
    with pytest.raises(ValueError, match="REACH"):
        M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0), max_hop=50.0)


def test_no_rider_move_is_unchanged_by_displace():
    a, ra = M.apply_moves(plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    b, rb = M.apply_moves(plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))
    assert a == b and rb["riders_displaced"] == [] and ra["riders_moved"] == rb["riders_moved"]


def test_off_grid_displace_refuses():
    with pytest.raises(ValueError, match="site grid"):
        M.apply_moves(plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.41, 0.0))


# ---------------------------------------------------------------------------------------------------- --stable-tap-names (KV-PV2NE)
def frozen_plan():
    p = plan()
    p["partition_types"]["T"]["clock"] = {"tap_mode": "density", "added_taps": [{"name": "clk_t2", "xy": [150.0, 150.0]}],
                                          "taps": [{"kind": "core", "xy": [30.0, 160.0]}]}
    return p


BEFORE = [("clk", 100.0, 100.0), ("clk_t1", 30.0, 130.0), ("clk_t2", 150.0, 150.0)]   # clk_t1 lies under A once A moves to y 123


def test_freeze_keeps_every_name_and_order_and_shifts_only_covered_taps():
    out, rep = M.apply_moves(frozen_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    moved = [tuple(m["new_rect_um"]) for m in rep["moves"]]
    sm = M.freeze_taps(out, "plan.json", "T", BEFORE, moved, (5.4, 0.0), validate=False)
    ck = out["partition_types"]["T"]["clock"]
    assert ck["tap_mode"] == "explicit" and "added_taps" not in ck
    rows = [p for p in ck["taps"] if p.get("kind") != "core"]
    assert [r["name"] for r in rows] == ["clk", "clk_t1", "clk_t2"]                 # names and order unchanged
    assert rows[0]["xy"] == [100.0, 100.0] and rows[2]["xy"] == [150.0, 150.0]      # uncovered taps keep their sites
    assert len(sm) == 1 and sm[0]["name"] == "clk_t1" and sm[0]["from"] == [30.0, 130.0]
    assert sm[0]["to"][0] > 60.0 + 8.64 and sm[0]["to"][1] == 130.0               # past A (x 60) + 8.64 clearance, same y
    assert rows[1]["xy"] == sm[0]["to"]
    assert [p for p in ck["taps"] if p.get("kind") == "core"] == [{"kind": "core", "xy": [30.0, 133.0]}]   # core tap rode with A


def test_freeze_without_offset_refuses_a_covered_tap():
    out, rep = M.apply_moves(frozen_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    with pytest.raises(ValueError, match="lies under a moved core"):
        M.freeze_taps(out, "plan.json", "T", BEFORE, [tuple(m["new_rect_um"]) for m in rep["moves"]], None, validate=False)


def test_freeze_with_no_legal_site_refuses():
    out, rep = M.apply_moves(frozen_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    with pytest.raises(ValueError, match="no legal site"):
        M.freeze_taps(out, "plan.json", "T", BEFORE, [tuple(m["new_rect_um"]) for m in rep["moves"]], (-27.0, 0.0), validate=False)


def test_freeze_with_nothing_covered_moves_no_site():
    out, rep = M.apply_moves(frozen_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    before = [("clk", 100.0, 100.0), ("clk_t1", 150.0, 100.0)]
    assert M.freeze_taps(out, "plan.json", "T", before, [tuple(m["new_rect_um"]) for m in rep["moves"]], None, validate=False) == []


def test_rider_classes():
    for p in ("clock.landing_contract.collector_tree.relays[12].xy", "clock.landing_raw_branches[3].stages[4].xy_um",
              "internal_stations[19].regs_um[2]", "relay_sites.u_pv_u_T1Q0_6_r0.b[256]", "reset.consumer_sites_um[13]"):
        assert M.rider_class(p), p
    for p in ("clock.taps[11].xy", "pins.x", "reset.tap_um", "internal_stations[19].from_um"):
        assert not M.rider_class(p), p


# ---------------------------------------------------------------------------------------------------- main() (PR #60 follow-up 3a)
import hashlib
import json
import types


def stub_schema(moving):
    """schema stand-in for main(): tap_grid = clk (100, 100) fixed, clk_t2 (70, 150) fixed, and clk_t1 = 50 um east of core A's
    origin + 5 when `moving` (outside A, so a move rebinds it without riding), else fixed at (150, 50)"""
    m = types.ModuleType("schema")

    class Plan:
        def __init__(self, raw, path=None):
            self.raw, self.types = raw, raw["partition_types"]
    m.Plan = Plan

    def tap_grid(P, tn):
        a = next(h for h in P.types[tn]["hard_cores"] if h["inst"] == "A")
        x, y = a["origin_um"]
        t1 = (x + 50.0, y + 5.0) if moving else (150.0, 50.0)
        return [("clk", 100.0, 100.0), ("clk_t1", t1[0], t1[1]), ("clk_t2", 70.0, 150.0)]
    m.tap_grid = tap_grid
    m.validate = lambda *a, **k: []
    return m


def run_main(tmp_path, monkeypatch, extra=(), moving=False, out_name="out.json"):
    monkeypatch.setitem(sys.modules, "schema", stub_schema(moving))
    pin = tmp_path / "plan.json"
    pin.write_text(json.dumps(plan()))
    out = tmp_path / out_name
    rc = M.main([str(pin), str(out), "--type", "T", "--move", "A=0,-27", "--why", "test", *extra])
    return rc, pin, out


def test_main_dry_writes_nothing(tmp_path, monkeypatch):
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--dry"])
    assert rc == 0 and not out.exists() and not (tmp_path / "out.json.receipt.json").exists()


def test_main_refuses_an_existing_out(tmp_path, monkeypatch):
    (tmp_path / "out.json").write_text("{}")
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 2 and out.read_text() == "{}"


def test_main_writes_plan_and_receipt(tmp_path, monkeypatch):
    rc, pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 0
    new = json.loads(out.read_text())
    assert new["partition_types"]["T"]["hard_cores"][0]["origin_um"] == [20.0, 123.0]
    rcpt = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rcpt["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert rcpt["plan_in_sha256"] == hashlib.sha256(pin.read_bytes()).hexdigest()
    assert rcpt["report"]["moves"][0]["inst"] == "A" and rcpt["report"]["tap_check"]["rebound"] == []


def test_main_tap_name_rebind_refuses_with_exit_2(tmp_path, monkeypatch, capsys):
    rc, _pin, out = run_main(tmp_path, monkeypatch, moving=True)
    assert rc == 2 and not out.exists()
    assert "TAP-NAME CHECK" in capsys.readouterr().err


def test_main_self_remap_fails_the_gate_judge(tmp_path, monkeypatch, capsys):
    # clk_t1 moves (70, 155) -> (70, 128); the after tap nearest its old site is clk_t2 (70, 150): OLD: OLD is no valid remap
    rm = tmp_path / "remap.json"
    rm.write_text(json.dumps({"clk_t1": "clk_t1"}))
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--tap-remap", str(rm)], moving=True)
    assert rc == 2 and not out.exists()
    assert "tap_rebind.judge" in capsys.readouterr().err


def test_main_remap_to_the_nearest_tap_passes_the_judge(tmp_path, monkeypatch):
    rm = tmp_path / "remap.json"
    rm.write_text(json.dumps({"clk_t1": "clk_t2"}))
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--tap-remap", str(rm)], moving=True)
    assert rc == 0 and out.exists()
    rcpt = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rcpt["report"]["tap_check"]["remap"] == {"clk_t1": "clk_t2"}


# ---------------------------------------------------------------------------------------------------- PR #61 review fixes
def test_unmodeled_rider_refuses_without_a_stated_bound():
    with pytest.raises(ValueError, match="no hop model"):
        M.apply_moves(plan(points={"r0": [30.0, 140.0]}), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                      displace=(5.4, 0.0))


def test_displaced_riders_never_share_a_site_unless_they_started_on_one():
    pts = {"r0": [30.0, 140.0], "r1": [35.4, 140.0], "r2": [30.0, 140.0]}       # r0 / r2 co-sited, r1 lands where r0 would
    out, rep = M.apply_moves(plan(points=pts), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                             displace=(5.4, 0.0), max_unmodeled=60.0)
    rs = out["partition_types"]["T"]["relay_sites"]
    assert rs["r0"] == rs["r2"]                                                   # co-sited points move together
    assert rs["r1"] != rs["r0"]                                                   # a different point steps past the taken site
    assert all(v[0] > 60.5 for v in rs.values())


def test_displaced_rider_never_lands_on_a_staying_point():
    pts = {"r0": [30.0, 140.0], "keep": [62.4, 140.0]}                            # (62.4, 140) is the first legal step for r0
    out, _rep = M.apply_moves(plan(points=pts), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                              displace=(5.4, 0.0), max_unmodeled=60.0)
    assert out["partition_types"]["T"]["relay_sites"]["r0"] == [67.8, 140.0]


def test_station_end_hop_is_reach_checked():
    p = plan(points={"r0": [100.0, 100.0]})
    p["partition_types"]["T"]["internal_stations"] = [{"from_um": [10.0, 140.0], "to_um": [190.0, 190.0], "regs_um": [[30.0, 140.0]]}]
    _out, rep = M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))
    assert rep["displaced_hops_max_um"] == pytest.approx(max(62.4 - 10.0, (190 - 62.4) + 50.0))
    with pytest.raises(ValueError, match="REACH"):
        M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0), max_hop=100.0)


def test_driver_relay_without_xy_is_not_a_crash():
    p = plan(points={"r0": [100.0, 100.0]})
    p["partition_types"]["T"]["clock"]["landing_contract"] = {"collector_tree": {"relays": [
        {"name": "u0", "d": "a", "q": "b"}, {"name": "u1", "xy": [30.0, 140.0], "d": "b", "q": "c"}]}}
    _out, rep = M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))
    assert rep["riders_displaced"][0]["path"] == "clock.landing_contract.collector_tree.relays[1].xy"


def test_freeze_steps_past_a_site_too_close_to_another_tap():
    out, rep = M.apply_moves(frozen_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    moved = [tuple(m["new_rect_um"]) for m in rep["moves"]]
    free = M.freeze_taps(json.loads(json.dumps(out)), "plan.json", "T", BEFORE, moved, (5.4, 0.0), validate=False)[0]["to"]
    before = BEFORE + [("clk_t3", free[0] + 2.0, 130.0)]                         # an existing tap 2 um from that first site
    sm = M.freeze_taps(out, "plan.json", "T", before, moved, (5.4, 0.0), validate=False)
    assert sm[0]["to"][0] >= free[0] + 2.0 + 8.64 - 1e-6                         # stepped past clk_t3's 8.64 um clearance


def test_freeze_refuses_view_taps():
    p = frozen_plan()
    p["partition_types"]["T"]["clock"]["view_taps"] = [["clk", 100.0, 100.0]]
    out, rep = M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    with pytest.raises(ValueError, match="view_taps"):
        M.freeze_taps(out, "plan.json", "T", BEFORE, [tuple(m["new_rect_um"]) for m in rep["moves"]], (5.4, 0.0), validate=False)


def test_tap_rebind_judge_accepts_only_the_receipted_site_move():
    import importlib.util as IU
    spec_ = IU.spec_from_file_location("tap_rebind_t", HERE / "tap_rebind.py")
    TRB = IU.module_from_spec(spec_)
    spec_.loader.exec_module(TRB)
    before = {"clk": (100.0, 100.0), "clk_t1": (30.0, 130.0)}
    after = {"clk": (100.0, 100.0), "clk_t1": (70.2, 130.0)}
    ok = TRB.judge("T", before, after, [], {}, site_moves={"clk_t1": ((30.0, 130.0), (70.2, 130.0))})
    assert ok["rebound"] == [] and [x[0] for x in ok["site_moved"]] == ["clk_t1"]
    other = TRB.judge("T", before, after, [], {}, site_moves={"clk_t1": ((30.0, 130.0), (80.0, 130.0))})
    assert [x[0] for x in other["rebound"]] == ["clk_t1"]                         # a different site move does not cover it
    assert [x[0] for x in TRB.judge("T", before, after, [], {})["rebound"]] == ["clk_t1"]


# ---------------------------------------------------------------------------------------------------- PR #61 independent review
def test_freeze_keeps_the_density_cts_recipe():
    import importlib
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    GP = importlib.import_module("gen_phys")
    p = frozen_plan()
    p["partition_types"]["T"]["clock"]["tap_radius_um"] = 250.0
    t0 = json.loads(json.dumps(p["partition_types"]["T"]))
    out, rep = M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)
    M.freeze_taps(out, "plan.json", "T", BEFORE, [tuple(m["new_rect_um"]) for m in rep["moves"]], (5.4, 0.0), validate=False)
    t1 = out["partition_types"]["T"]
    assert t1["clock"]["tap_mode"] == "explicit" and t1["clock"]["tap_recipe"] == "density"
    for f in (GP._density, GP._tap_cap, GP._density_cfg):
        assert f(t0) == f(t1), f.__name__                                     # same CTS env before and after the freeze
    assert GP._tap_cap(t1) == 1500 and GP._density_cfg(t1)                     # the density defaults, not the 3000 grid cap


def collector_plan(root, src_pin):
    p = plan(points={"r0": [100.0, 100.0]})
    t = p["partition_types"]["T"]
    t["outline_um"] = [1000.0, 1000.0]
    t["clock"]["landing_contract"] = {
        "collector_tree": {"root": root, "relays": [{"name": "u0", "xy": [30.0, 140.0], "d": "rst_root_n", "q": "rst_n_t0"}]},
        "collector_local_sources": [{"name": "s0", "node": "rst_n_t0", "xy_um": src_pin}]}
    return p


def test_relay_driven_by_the_root_is_reach_checked():
    # root (30, 520): 380 um before; the relay displaced to (62.4, 140) is 412.4 um from it (> 405): refused by collector_reach
    with pytest.raises(ValueError, match="collector_reach edge"):
        M.apply_moves(collector_plan([30.0, 520.0], [30.0, 140.0]), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                      displace=(5.4, 0.0))


def test_collector_source_pin_hop_is_reach_checked():
    # source pin (30, 545): 405 um before (at the limit); after the displacement 437.4 um: a new finding refuses
    with pytest.raises(ValueError, match="collector_reach source"):
        M.apply_moves(collector_plan([62.4, 140.0], [30.0, 545.0]), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32,
                      displace=(5.4, 0.0))


def test_collector_reach_inside_the_limit_passes():
    _out, rep = M.apply_moves(collector_plan([100.0, 140.0], [100.0, 140.0]), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5,
                              edge=4.32, displace=(5.4, 0.0))
    assert rep["collector_reach_new"] == [] and rep["riders_displaced"][0]["to"] == [62.4, 140.0]


def test_displaced_rider_refuses_a_keepout():
    p = plan(points={"r0": [100.0, 100.0]})
    p["partition_types"]["T"]["clock"]["landing_contract"] = {"collector_tree": {"relays": [{"name": "u0", "xy": [30.0, 140.0]}]}}
    p["partition_types"]["T"]["clock"]["keepouts_um"] = [[61.0, 135.0, 64.0, 145.0]]
    with pytest.raises(ValueError, match="keepouts_um"):
        M.apply_moves(p, "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, displace=(5.4, 0.0))


# ---------------------------------------------------------------------------------------------------- DERIVEDNAME before OUT
def stub_dd(lines, base_lines=()):
    """derived_drop stand-in: `lines` for the output (called with a base), `base_lines` for PLAN_IN itself (called without one)"""
    m = types.ModuleType("derived_drop")
    m.findings = lambda raw, plan_path, tree=None, classes=(), **k: list(lines if k.get("base") else base_lines)
    return m


def test_derivedname_fail_refuses_and_writes_nothing(tmp_path, monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(["FAIL DERIVEDNAME T: stale landing_raw_branches -- 13 chain(s)"]))
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 2 and not out.exists() and not (tmp_path / "out.json.receipt.json").exists()
    err = capsys.readouterr().err
    assert "DERIVEDNAME" in err and "landing_remap.py" in err and "--resets rstnode" in err


def test_derivedname_not_checked_refuses(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(["WARN DERIVEDNAME not checked: KeyError: 'x'"]))
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 2 and not out.exists()


def test_derivedname_dry_also_refuses(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(["FAIL DERIVEDNAME T: x"]))
    rc, _pin, _out = run_main(tmp_path, monkeypatch, ["--dry"])
    assert rc == 2


def test_derivedname_clean_is_receipted(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(["WARN RSTREACH other: info"]))
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 0 and out.exists()
    rcpt = json.loads((tmp_path / "out.json.receipt.json").read_text())
    dn = rcpt["report"]["derivedname"]
    assert dn["lines"] == ["WARN RSTREACH other: info"] and dn["refused"] is False


def test_derivedname_real_not_checked_and_budget_formats_refuse(tmp_path, monkeypatch):
    for line in ("WARN DERIVEDNAME T: RESETCHAIN not checked (KeyError: 'x')",
                 "WARN DERIVED summary: 0 of 1 type(s) checked, 1 not checked (budget 900 s; OT_DERIVED_BUDGET_S)"):
        d = tmp_path / str(abs(hash(line)))
        d.mkdir()
        monkeypatch.setitem(sys.modules, "derived_drop", stub_dd([line]))
        rc, _pin, out = run_main(d, monkeypatch)
        assert rc == 2 and not out.exists(), line
    assert M.derivedname_refusals(["WARN DERIVED summary: 1 of 1 type(s) checked, 0 not checked"]) == []


def test_derivedname_fail_already_in_plan_in_does_not_refuse(tmp_path, monkeypatch):
    # a die-wide relay FAIL that PLAN_IN already carries is not caused by the move
    pre = ["FAIL DERIVEDNAME die: reset.die_relays stale (pre-existing)"]
    monkeypatch.setitem(sys.modules, "derived_drop", stub_dd(pre, pre))
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 0 and out.exists()


def test_derivedname_clears_ot_derived_types(tmp_path, monkeypatch):
    seen = []
    m = types.ModuleType("derived_drop")

    def findings(raw, plan_path, tree=None, classes=(), **k):
        seen.append(os.environ.get("OT_DERIVED_TYPES"))
        return []
    m.findings = findings
    monkeypatch.setitem(sys.modules, "derived_drop", m)
    monkeypatch.setenv("OT_DERIVED_TYPES", "io_cor")
    rc, _pin, _out = run_main(tmp_path, monkeypatch)
    assert rc == 0 and seen == [None] and os.environ["OT_DERIVED_TYPES"] == "io_cor"


def test_repair_rstnode_runs_the_remap_and_judges_again(tmp_path, monkeypatch):
    calls = {"n": 0}
    m = types.ModuleType("derived_drop")

    def findings(raw, plan_path, tree=None, classes=(), **k):
        calls["n"] += 1
        if not k.get("base"):
            return []                                       # PLAN_IN itself is clean
        return [] if raw.get("_repaired") else ["FAIL DERIVEDNAME T: stale landing_raw_branches"]
    m.findings = findings
    lr = types.ModuleType("landing_remap")

    def remap_plan(old, new, root, plan_dir, types_=None, *a, **k):
        new["_repaired"] = True
        return {"rstnodes": [{"type": "T", "finals_renamed": 0, "chains": [1, 2]}], "rstnode_unresolved": []}
    lr.remap_plan = remap_plan
    monkeypatch.setitem(sys.modules, "derived_drop", m)
    monkeypatch.setitem(sys.modules, "landing_remap", lr)
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--repair-rstnode"])
    assert rc == 0 and out.exists()
    rcpt = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rcpt["report"]["derivedname"]["repair"]["rstnodes"][0]["chains"] == [1, 2]
    assert rcpt["report"]["derivedname"]["refused"] is False


def test_derivedname_crash_is_a_clean_refusal(tmp_path, monkeypatch, capsys):
    m = types.ModuleType("derived_drop")

    def findings(*a, **k):
        raise RuntimeError("solver blew up")
    m.findings = findings
    monkeypatch.setitem(sys.modules, "derived_drop", m)
    rc, _pin, out = run_main(tmp_path, monkeypatch)
    assert rc == 2 and not out.exists() and "could not be checked" in capsys.readouterr().err


# ---------------------------------------------------------------------------------------------------- the whole chain (PR #66 review)
def chain_stubs(monkeypatch, repair_edit=None):
    """schema / derived_drop / landing_remap stand-ins for a full --stable-tap-names --displace-riders --repair-rstnode run;
    repair_edit(new) is what the rstnode repair does to the plan besides fixing the names"""
    sch = stub_schema(False)
    sch.tap_grid = lambda P, tn: ([(r.get("name"), r["xy"][0], r["xy"][1]) for r in P.types[tn]["clock"]["taps"]
                                   if r.get("kind") != "core"] or list(BEFORE))
    sch.type_tap_clear = lambda t: 8.64
    monkeypatch.setitem(sys.modules, "schema", sch)
    real = M.freeze_taps
    monkeypatch.setattr(M, "freeze_taps", lambda *a, **k: real(*a, **{**k, "validate": False}))
    dd = types.ModuleType("derived_drop")
    dd.findings = lambda raw, pp, tree=None, classes=(), **k: ([] if (raw.get("_repaired") or not k.get("base"))
                                                               else ["FAIL DERIVEDNAME T: stale"])
    lr = types.ModuleType("landing_remap")

    def remap_plan(old, new, *a, **k):
        new["_repaired"] = True
        if repair_edit:
            repair_edit(new)
        return {"rstnodes": [], "rstnode_unresolved": []}
    lr.remap_plan = remap_plan
    monkeypatch.setitem(sys.modules, "derived_drop", dd)
    monkeypatch.setitem(sys.modules, "landing_remap", lr)


def run_chain(tmp_path):
    pin = tmp_path / "plan.json"
    pin.write_text(json.dumps(frozen_plan()))
    out = tmp_path / "out.json"
    rc = M.main([str(pin), str(out), "--type", "T", "--move", "A=0,-27", "--why", "t", "--stable-tap-names",
                 "--displace-riders", "5.4,0", "--repair-rstnode"])
    return rc, out


def test_repair_keeps_site_moves_bound_to_the_final_sha(tmp_path, monkeypatch):
    """--stable-tap-names + --displace-riders + --repair-rstnode in one run: the repair rewrites the plan after the tap freeze,
    and tap_rebind still reads the name-kept site moves from the receipt that binds the FINAL bytes (the P7r case)."""
    chain_stubs(monkeypatch)
    rc, out = run_chain(tmp_path)
    assert rc == 0
    final = out.read_bytes()
    assert json.loads(final).get("_repaired")
    rcpt = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rcpt["out_sha256"] == hashlib.sha256(final).hexdigest()
    assert rcpt["report"]["derivedname"]["refused"] is False and "repair" in rcpt["report"]["derivedname"]
    spec_ = importlib.util.spec_from_file_location("trb_chain", HERE / "tap_rebind.py")
    TRB = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(TRB)
    chain = TRB.receipt_chain(str(out))
    assert chain, "receipt chain empty"
    assert TRB.chain_site_moves(chain).get("T")
    assert rcpt["report"]["tap_check"]["after_repair"] == "unchanged"


def test_repair_that_moves_a_tap_refuses(tmp_path, monkeypatch, capsys):
    """the receipt's tap_check must describe the final bytes: a repair that moves a judged tap refuses, nothing written"""
    def move_a_tap(new):
        tap = next(r for r in new["partition_types"]["T"]["clock"]["taps"] if r.get("kind") != "core")
        tap["xy"] = [tap["xy"][0] + 50.0, tap["xy"][1]]
    chain_stubs(monkeypatch, move_a_tap)
    rc, out = run_chain(tmp_path)
    assert rc == 2 and not out.exists() and not (tmp_path / "out.json.receipt.json").exists()
    assert "rstnode repair changed taps" in capsys.readouterr().err


def test_tree_is_exported_as_ot_repo_root(tmp_path, monkeypatch):
    """--tree reaches derived_drop and the rstnode repair, also code that reads $OT_REPO_ROOT itself; the caller's value
    comes back afterwards"""
    seen = []
    m = types.ModuleType("derived_drop")

    def findings(raw, plan_path, tree=None, classes=(), **k):
        seen.append(("dd", tree, os.environ.get("OT_REPO_ROOT")))
        return [] if (raw.get("_repaired") or not k.get("base")) else ["FAIL DERIVEDNAME T: stale"]
    m.findings = findings
    lr = types.ModuleType("landing_remap")

    def remap_plan(old, new, root, *a, **k):
        seen.append(("lr", root, os.environ.get("OT_REPO_ROOT")))
        new["_repaired"] = True
        return {"rstnodes": [], "rstnode_unresolved": []}
    lr.remap_plan = remap_plan
    monkeypatch.setitem(sys.modules, "derived_drop", m)
    monkeypatch.setitem(sys.modules, "landing_remap", lr)
    monkeypatch.setenv("OT_REPO_ROOT", "/elsewhere")
    tree = tmp_path / "tree"
    tree.mkdir()
    rc, _pin, _out = run_main(tmp_path, monkeypatch, ["--tree", str(tree), "--repair-rstnode"])
    t = str(tree.resolve())
    assert rc == 0 and {s[0] for s in seen} == {"dd", "lr"} and all(s[1] == t and s[2] == t for s in seen)
    assert os.environ["OT_REPO_ROOT"] == "/elsewhere"


def test_tree_must_exist(tmp_path, monkeypatch, capsys):
    rc, _pin, out = run_main(tmp_path, monkeypatch, ["--tree", str(tmp_path / "typo")])
    assert rc == 2 and not out.exists() and "not a directory" in capsys.readouterr().err


# ---------------------------------------------------------------------------------------------------- tap re-site: nearest site + move limit (DIE-QC2 12-24)
def band_plan():
    """200 x 200: lower core L y 40..80, core M moves down to y 110..150.  A tap at y 105 lies under M's grown box; the only legal
    band is y 88.64..101.36 (12.7 um).  A k x (0, -29.97) stepping lands at y 75.03, 45.06 (both inside L's grown box), then 15.09: 90 um away."""
    cores = [{"inst": "L", "origin_um": [10.0, 40.0], "outline_um": [180.0, 40.0], "orient": "R0"},
             {"inst": "M", "origin_um": [10.0, 140.0], "outline_um": [180.0, 40.0], "orient": "R0"}]
    p = plan(cores=cores)
    p["partition_types"]["T"]["clock"] = {"tap_mode": "density", "taps": []}
    out, rep = M.apply_moves(p, "T", {"M": (0.0, -29.97)}, min_gap=10.8, halo=0.5, edge=4.32)
    return out, [tuple(m["new_rect_um"]) for m in rep["moves"]]


BAND_TAP = [("clk", 100.0, 105.0)]


def test_stepping_jumps_a_legal_band_and_the_limit_refuses_it():
    out, moved = band_plan()
    with pytest.raises(ValueError, match=r"would move .* over the 50.0 um limit"):
        M.freeze_taps(json.loads(json.dumps(out)), "plan.json", "T", BAND_TAP, moved, (0.0, -29.97), validate=False, max_tap_move_um=50.0)
    sm = M.freeze_taps(json.loads(json.dumps(out)), "plan.json", "T", BAND_TAP, moved, (0.0, -29.97), validate=False, max_tap_move_um=None)
    assert abs(sm[0]["to"][1] - 105.0) > 80.0                     # the old stepping silently put the tap ~90 um away


def test_nearest_site_stays_in_the_legal_band():
    out, moved = band_plan()
    sm = M.freeze_taps(out, "plan.json", "T", BAND_TAP, moved, (0.0, -29.97), validate=False, nearest_um=30.0)
    y = sm[0]["to"][1]
    assert 88.64 - 1e-6 <= y <= 101.36 + 1e-6 and abs(y - 105.0) < 12.0       # inside the band, a few um from where it was


def test_default_limit_refuses_a_move_over_405_um():
    out, moved = band_plan()
    out["partition_types"]["T"]["outline_um"] = [200.0, 2000.0]
    with pytest.raises(ValueError, match="over the 405.0 um limit"):
        M.freeze_taps(out, "plan.json", "T", BAND_TAP, moved, (0.0, 450.09), validate=False)


def test_cli_has_the_tap_flags():
    import argparse
    src = (HERE / "apply_hard_core_move_override.py").read_text()
    assert '"--tap-nearest-um"' in src and '"--max-tap-move-um"' in src and "nearest_um=a.tap_nearest_um" in src


# ---------------------------------------------------------------------------------------------------- --ride-strip (DIE-QC2 12-24)
def strip_plan():
    p = plan(points={"r0": [100.0, 100.0], "in_strip": [30.0, 140.0], "edge_strip": [30.0, 123.0], "halo_strip": [30.0, 122.7], "far": [70.0, 140.0]})
    p["partition_types"]["T"]["contents"] = [{"origin_um": [20.0, 150.0], "name": "c0"}]
    return p


def test_strip_point_refuses_without_ride_strip():
    with pytest.raises(ValueError, match="inside the new footprint"):
        M.apply_moves(strip_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32)


def test_ride_strip_moves_the_strip_and_the_contents_origin_with_the_core():
    out, rep = M.apply_moves(strip_plan(), "T", {"A": (0.0, -27.0)}, min_gap=10.8, halo=0.5, edge=4.32, ride_strip=True)
    t = out["partition_types"]["T"]
    assert t["relay_sites"]["in_strip"] == [30.0, 113.0]            # in the strip the core moves into: rides by the same offset
    assert t["relay_sites"]["edge_strip"] == [30.0, 96.0]           # on the new footprint's lower edge (inclusive): rides
    assert t["relay_sites"]["halo_strip"] == [30.0, 95.7]           # inside the 0.5 um halo below the new footprint: rides
    assert t["relay_sites"]["far"] == [70.0, 140.0] and t["relay_sites"]["r0"] == [100.0, 100.0]   # outside footprint + halo: stays
    assert t["contents"][0]["origin_um"] == [20.0, 123.0]           # the core's own contents origin rides
    assert {r["path"] for r in rep["riders_moved"]} >= {"relay_sites.in_strip", "contents[0].origin_um"}



def test_main_ride_strip_flag_reaches_apply_moves(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "schema", stub_schema(False))
    pin = tmp_path / "plan.json"
    pin.write_text(json.dumps(strip_plan()))
    args = [str(pin), None, "--type", "T", "--move", "A=0,-27", "--why", "test"]
    args[1] = str(tmp_path / "no.json")
    assert M.main(args) == 2 and not (tmp_path / "no.json").exists()           # without the flag the strip point refuses
    args[1] = str(tmp_path / "yes.json")
    assert M.main(args + ["--ride-strip"]) == 0
    new = json.loads((tmp_path / "yes.json").read_text())
    assert new["partition_types"]["T"]["relay_sites"]["in_strip"] == [30.0, 113.0]
