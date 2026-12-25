"""pytest: TAPKEY-SITE tap_site re-key by site (renumber after a re-solve), diff report, gen_phys stamp hook."""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tap_site as TS  # noqa: E402

OLD = {"clk_t0": (10.0, 10.0), "clk_t1": (500.0, 10.0), "clk_t2": (900.0, 10.0)}
# re-solve: a new tap inserted at the left renumbers every later tap, clk_t2's old site is gone
NEW = {"clk_t0": (5.0, 5.0), "clk_t1": (10.0, 12.0), "clk_t2": (500.0, 10.0), "clk_t3": (700.0, 10.0)}


def _plan():
    return {"clock": {"tap_offset": {"per_port_ps": {"A": {"clk_t0": {"TT": 1}, "clk_t1": {"TT": 2}, "clk_t2": {"TT": 3},
                                                            "clk_c0": {"TT": 9}}}},
                      "tap_window": {"per_port_ps": {"A": {"clk_t1": 40}}}},
            "partition_types": {"A": {"clock": {"tap_sites_um": {p: list(xy) for p, xy in OLD.items()},
                                                "tap_pin_heights_um": {"clk_t1": 2.0},
                                                "tap_group": {"re": "(x)", "fixed_taps": {"g0": "clk_t0", "g2": "clk_t2"}}}},
                                "B": {"clock": {}}}}


def test_site_map_renumber_one_to_one():
    m, uns = TS.site_map(OLD, NEW)
    assert m == {"clk_t0": "clk_t1", "clk_t1": "clk_t2"} and uns == ["clk_t2"]


def test_rekey_renumber_moves_rows_with_their_site():
    raw = _plan()
    r = TS.rekey_type(raw, "A", NEW)
    off = raw["clock"]["tap_offset"]["per_port_ps"]["A"]
    assert off == {"clk_t1": {"TT": 1}, "clk_t2": {"TT": 2}, "clk_c0": {"TT": 9}}     # t2 row unsited -> dropped; core kept
    assert raw["clock"]["tap_window"]["per_port_ps"]["A"] == {"clk_t2": 40}
    tck = raw["partition_types"]["A"]["clock"]
    assert tck["tap_pin_heights_um"] == {"clk_t2": 2.0}
    assert tck["tap_group"]["fixed_taps"] == {"g0": "clk_t1"}
    assert tck["tap_sites_um"]["clk_t3"] == [700.0, 10.0] and r["renamed"] == 2 and r["unsited"] == ["clk_t2"]
    assert r["tables"]["clock.tap_offset.per_port_ps"] == {"renamed": 2, "dropped": 1}


def test_rekey_is_idempotent_and_unchanged_grid_is_noop():
    raw = _plan()
    TS.rekey_type(raw, "A", NEW)
    once = copy.deepcopy(raw)
    TS.rekey_type(raw, "A", NEW)
    assert raw == once
    raw2 = _plan()
    r = TS.rekey_type(raw2, "A", OLD)
    assert r["renamed"] == 0 and not r["unsited"] and raw2["clock"]["tap_offset"] == _plan()["clock"]["tap_offset"]


def test_unstamped_type_untouched_and_swap_does_not_collide():
    raw = _plan()
    assert TS.rekey_type(raw, "B", NEW) is None
    swap = {"clk_t0": (500.0, 10.0), "clk_t1": (10.0, 10.0), "clk_t2": (900.0, 10.0)}
    TS.rekey_type(raw, "A", swap)
    off = raw["clock"]["tap_offset"]["per_port_ps"]["A"]
    assert off["clk_t1"] == {"TT": 1} and off["clk_t0"] == {"TT": 2} and off["clk_t2"] == {"TT": 3}


def test_check_and_diff_report_moved_names_with_tables():
    raw = _plan()
    moved, n = TS.check_type(raw, "A", NEW)
    assert n == 3 and [(p, q) for p, q, _ in moved] == [("clk_t0", "clk_t1"), ("clk_t1", "clk_t2"), ("clk_t2", None)]
    d = TS.diff_type(raw, raw, "A", NEW, OLD)
    names = {q: set(t) for q, _d, t in d["moved"]}
    assert set(names) == {"clk_t0", "clk_t1", "clk_t2"}
    assert names["clk_t1"] == {"clock.tap_offset.per_port_ps", "clock.tap_window.per_port_ps", "tap_pin_heights_um"}
    assert names["clk_t2"] == {"clock.tap_offset.per_port_ps", "tap_group.fixed_taps"}
    assert d["new"] == 1 and d["gone"] == 0 and d["common"] == 3


def test_rekey_plan_skips_unevaluable_grid():
    raw = _plan()
    logs = []
    reps = TS.rekey_plan(raw, "p.json", P=object(), log=logs.append)       # schema.tap_grid raises on a bogus Plan
    assert reps == [] and "not evaluable" in logs[0] and raw == _plan()


def test_adv_tapkey_site_never_raises():
    import adv_tapkey_site as A
    assert A.findings(None, "p")[0].startswith("WARN ADV-TAPKEY-SITE")


def test_stamp_from_baseline_then_rekey_renumber(monkeypatch):
    import types as _ty
    grids = {"base": [("clk", 0.0, 0.0)] + [(n, x, y) for n, (x, y) in OLD.items()],
             "cur": [("clk", 0.0, 0.0)] + [(n, x, y) for n, (x, y) in NEW.items()]}

    class _P:
        def __init__(self, raw, path):
            self.tag = raw["tag"]
    monkeypatch.setitem(sys.modules, "schema", _ty.SimpleNamespace(Plan=_P, tap_grid=lambda P, tn: grids[P.tag]))
    raw = _plan()
    del raw["partition_types"]["A"]["clock"]["tap_sites_um"]           # c8 case: rows never stamped
    raw["tag"] = "cur"
    base = {"tag": "base", "partition_types": {"A": {"clock": {}}}}
    assert TS.stamp_from_baseline(raw, base, "b.json") == 1
    assert raw["partition_types"]["A"]["clock"]["tap_sites_um"]["clk_t2"] == [900.0, 10.0]
    reps = TS.rekey_plan(raw, "p.json", log=lambda m: None)
    assert reps[0]["renamed"] == 2 and reps[0]["unsited"] == ["clk_t2"]
    assert raw["clock"]["tap_offset"]["per_port_ps"]["A"] == {"clk_t1": {"TT": 1}, "clk_t2": {"TT": 2}, "clk_c0": {"TT": 9}}


def test_guard_refuses_unstamped_stale_and_missing_rows(monkeypatch):
    raw = _plan()
    raw["clock"]["tap_offset"]["sites_required"] = ["A"]
    monkeypatch.setattr(TS, "current_sites", lambda P, r, tn: dict(NEW))
    errs = TS.guard_errors(raw, None)
    assert any("not current taps" in e or "stamped site" in e for e in errs) and any("without a row" in e for e in errs)
    TS.rekey_type(raw, "A", NEW)
    errs = TS.guard_errors(raw, None)
    assert errs and all("without a row" in e for e in errs)          # t0/t3 of the new grid have no row
    off = raw["clock"]["tap_offset"]["per_port_ps"]["A"]
    off["clk_t0"], off["clk_t3"] = {"TT": 0}, {"TT": 0}
    assert TS.guard_errors(raw, None) == []
    del raw["partition_types"]["A"]["clock"]["tap_sites_um"]
    assert "site stamp" in TS.guard_errors(raw, None)[0]
    raw["clock"]["tap_offset"]["sites_required"] = []
    assert TS.guard_errors(raw, None) == []                           # opt-in: legacy plans unchanged


# ---- TAPSITE 12-25: the same lock for clock.tap_window rows, and in the plan gate
def _win(sites_required="*"):
    w = {"window_ps": 200, "per_port_ps": {"A": dict({p: 40 + i for i, p in enumerate(OLD)}, clk=39)}}
    if sites_required:
        w["sites_required"] = sites_required
    return {"clock": {"tap_window": w}, "partition_types": {"A": {"clock": {"tap_sites_um": dict({p: list(xy) for p, xy in OLD.items()}, clk=[0.0, 0.0])}}}}


def _gate(monkeypatch, tmp_path, raw, grid):
    import json
    import types as _ty
    monkeypatch.setitem(sys.modules, "schema", _ty.SimpleNamespace(
        Plan=lambda r, path: None, tap_grid=lambda P, tn: [("clk", 0.0, 0.0)] + [(n, x, y) for n, (x, y) in grid.items()]))
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(raw))
    return TS.gate(f)


def test_window_rows_on_their_own_taps_pass(monkeypatch, tmp_path):
    assert _gate(monkeypatch, tmp_path, _win(), OLD) == []


def test_one_window_row_on_a_moved_tap_is_red(monkeypatch, tmp_path):
    grid = dict(OLD, clk_t1=(541.0, 10.0))                        # 41 um: outside the tolerance, the row may not follow
    out = _gate(monkeypatch, tmp_path, _win(), grid)
    assert len(out) == 1 and out[0].startswith("FAIL TAPSITE A: 1 tap_window") and "clk_t1" in out[0]


def test_window_row_within_40_um_keeps_its_value(monkeypatch, tmp_path):
    grid = dict(OLD, clk_t1=(539.0, 10.0))
    assert _gate(monkeypatch, tmp_path, _win(), grid) == []
    raw = _win()
    assert TS.type_tol(raw, "A") == 40.0
    raw["clock"]["tap_offset"] = {"per_port_ps": {"A": {"clk_t1": {"TT": 1}}}}
    assert TS.type_tol(raw, "A") == TS.TOL_UM                     # an arrival offset stays a value of its place


def test_renumbered_window_rows_follow_their_place(monkeypatch, tmp_path):
    grid = {"clk_t0": OLD["clk_t1"], "clk_t1": OLD["clk_t0"], "clk_t2": OLD["clk_t2"]}
    assert _gate(monkeypatch, tmp_path, _win(), grid) == []
    raw = _win()
    TS.rekey_type(raw, "A", dict(grid, clk=(0.0, 0.0)), 40.0)
    assert raw["clock"]["tap_window"]["per_port_ps"]["A"] == {"clk": 39, "clk_t0": 41, "clk_t1": 40, "clk_t2": 42}


def test_window_rows_without_a_place_are_red_and_without_the_key_only_a_warning(monkeypatch, tmp_path):
    raw = _win()
    del raw["partition_types"]["A"]["clock"]["tap_sites_um"]
    assert _gate(monkeypatch, tmp_path, raw, OLD)[0].startswith("FAIL TAPSITE A: tap_window rows carry no")
    del raw["clock"]["tap_window"]["sites_required"]
    out = _gate(monkeypatch, tmp_path, raw, OLD)
    assert len(out) == 1 and out[0].startswith("WARN TAPSITE clock.tap_window")


def test_plan_gate_runs_the_check_and_a_crash_stops_a_plan_that_asks_for_it(monkeypatch, tmp_path):
    import json
    import plan_gate_pre as G
    assert "TAPSITE" in G.CLASSES
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_win()))
    monkeypatch.setattr(TS, "gate", lambda p: ["FAIL TAPSITE x"])
    assert G.check_tapsite(f) == ["FAIL TAPSITE x"]

    def boom(p):
        raise RuntimeError("boom")
    monkeypatch.setattr(TS, "gate", boom)
    assert G.check_tapsite(f)[0].startswith("FAIL TAPSITE-UNCHECKED")
    f.write_text(json.dumps(_win(None)))
    assert G.check_tapsite(f)[0].startswith("WARN TAPSITE-UNCHECKED")


def test_window_star_leaves_out_types_with_offsets():
    """their window rows are never read by name (gen_phys.tap_window_tcl), so a stale one is harmless (KV v1n, v3)"""
    raw = {"partition_types": {"a": {}, "b": {}},
           "clock": {"tap_offset": {"per_port_ps": {"b": {"clk_t0": 1}}},
                     "tap_window": {"sites_required": "*", "per_port_ps": {"a": {"clk_t0": 9}, "b": {"clk_t0": 9}}}}}
    assert TS.guard_tables(raw) == {"a": ["tap_window"]}
    raw["clock"]["tap_window"]["sites_required"] = ["b"]
    assert TS.guard_tables(raw) == {"b": ["tap_window"]}
