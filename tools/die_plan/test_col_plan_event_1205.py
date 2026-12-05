"""COL-PLAN 12-05: the column plan event composes the ROM-input flop rows, the col3_c pin-sliver view and the COL3 power check."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import col_plan_event_1205 as E  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO ot_v41_bf_col3_c
  CLASS BLOCK ;
  SIZE 10 BY 10 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.000 1.000 0.084 1.024 ;
        RECT 0.130 1.048 0.132 1.072 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 1.000 1.000 2.000 1.024 ;
  END
END ot_v41_bf_col3_c
END LIBRARY
"""
REL = "physical/die_plan/s81/v/ot_v41_bf_col3_c/aaaa/ot_v41_bf_col3_c.lef"


def tree(tmp_path, lef=LEF):
    d = (tmp_path / REL).parent
    d.mkdir(parents=True)
    (tmp_path / REL).write_text(lef)
    (d / "ot_v41_bf_col3_c.gds").write_bytes(b"gds")
    (d / "receipt.json").write_text(json.dumps({"source_db": {"sha256": "db"}}))
    return tmp_path


def plan(pg=True):
    core = lambda inst, mod, x, o: {"inst": inst, "module": mod, "lef": REL, "origin_um": [x, 0.0], "orient": o, "outline_um": [200.0, 100.0]}  # noqa: E731
    t = {"core_pg_connect": pg, "outline_um": [1000, 100],
         "hard_cores": [core("u_r.u_w.u_view.u_ha", E.HALF, 10.0, "R0"), core("u_r.u_w.u_view.u_c", E.COL3, 250.0, "R0"),
                        core("u_r.u_e.u_view.u_ha", E.HALF, 900.0, "MY"), core("u_r.u_e.u_view.u_c", E.COL3, 700.0, "MY")],
         "clock": {"tap_clear_um": 8.64, "added_taps": [{"name": "clk_t82", "xy": [695.0, 50.0]}, {"name": "clk_t83", "xy": [600.0, 50.0]}],
                   "taps": [{"name": "u_r.u_w.u_view.u_c.clk", "xy": [300.0, 5.0]}, {"name": "u_r.u_e.u_view.u_c.clk", "xy": [750.0, 5.0]},
                            {"name": "clk_t1", "xy": [1.0, 1.0]}]},
         "relay_depth": [{"D": 1, "inst": "u_w", "port": "cfg_d", "side": "sink", "lockup": True, "lockup_cycles": 1},
                         {"D": 2, "inst": "u_e", "port": "cfg_d", "side": "sink"},
                         {"D": 1, "inst": "u_x", "port": "q", "side": "sink", "lockup": True}]}
    return {"partition_types": {"col_a__t1": t, "svc_b": copy.deepcopy(t)}}


def test_event_composes_rows_view_and_power(tmp_path):
    p = plan()
    rep = E.apply(p, tree(tmp_path), gap_um=0.0)
    t = p["partition_types"]["col_a__t1"]
    assert rep["types"] == 1 and rep["geometry"] == "abutted" and rep["romin_flop"]["rows"] == 1
    assert t["relay_depth"][0]["D"] == 2 and "lockup" not in t["relay_depth"][0]       # latch + 1 cycle -> two flops
    assert t["relay_depth"][2].get("lockup") is True                                   # a plain lockup latch is kept
    new = t["hard_cores"][1]["lef"]
    assert new.startswith(E.VIEWS_REL + "/ot_v41_bf_col3_c/") and rep["col3_pointers_moved"] == 2
    assert t["hard_cores"][0]["lef"] == REL                                            # the half keeps its view
    text = (tmp_path / new).read_text()
    pin_part, obs_part = text.split("OBS")
    assert "0.132 1.072" in obs_part and "0.132 1.072" not in pin_part and "RECT 0.000 1.000 0.084 1.024" in pin_part
    rec = json.loads((tmp_path / new).with_name("receipt.json").read_text())
    assert rec["source_db"] == {"sha256": "db"} and rec["demoted"] and (tmp_path / new).with_name("ot_v41_bf_col3_c.gds").read_bytes() == b"gds"
    assert p["partition_types"]["svc_b"] == plan()["partition_types"]["svc_b"]         # other families untouched
    assert t["hard_cores"][1]["origin_um"] == [250.0, 0.0] and rep["wave_env"] == E.WAVE_ENV
    assert (tmp_path / REL).read_text() == LEF                                         # the base view is never edited


def test_check_writes_nothing_and_clean_view_keeps_its_pointer(tmp_path):
    p = plan()
    rep = E.apply(p, tree(tmp_path), gap_um=0.0, write=False)
    assert rep["col3_pointers_moved"] == 2 and not (tmp_path / E.VIEWS_REL).exists()
    clean = tree(tmp_path / "c", LEF.replace("        RECT 0.130 1.048 0.132 1.072 ;\n", ""))
    p = plan()
    rep = E.apply(p, clean)
    assert rep["col3_pointers_moved"] == 0 and p["partition_types"]["col_a__t1"]["hard_cores"][1]["lef"] == REL


def test_unpowered_col3_is_refused(tmp_path):
    with pytest.raises(SystemExit, match="without core_pg_connect"):
        E.apply(plan(pg=False), tree(tmp_path))


def test_gap_form_moves_col3_and_its_taps_away_from_the_halves(tmp_path):
    p = plan()
    rep = E.apply(p, tree(tmp_path))                                                   # the default is the gapped form
    t = p["partition_types"]["col_a__t1"]
    assert rep["col3_moved"] == 2 and rep["wave_env"]["OT_ABUT_GAP_UM"] == "44.744" and rep["geometry"] == "gapped 39.744 um"
    assert t["hard_cores"][1]["origin_um"][0] == 289.744 and t["hard_cores"][3]["origin_um"][0] == 660.256
    assert [x["xy"][0] for x in t["clock"]["taps"]] == [339.744, 710.256, 1.0]
    assert abs(E.GAP_UM / 0.048 - round(E.GAP_UM / 0.048)) < 1e-9 and abs(E.GAP_UM / 0.054 - round(E.GAP_UM / 0.054)) < 1e-9
    assert t["hard_cores"][0]["origin_um"] == [10.0, 0.0]
    assert rep["added_taps_moved"] == {}                                               # no plan path: taps are left to the caller


def test_covered_added_tap_steps_away_from_the_core(monkeypatch, tmp_path_factory):
    class FakeATR:
        MODES = ("grid+explicit",)
        _mode = staticmethod(lambda P, tn: "grid+explicit")
        covered = staticmethod(lambda P, tn: ["clk_t82"] if P["t"]["clock"]["added_taps"][0]["xy"][0] > 650 else [])
        _table = staticmethod(lambda raw, P, tn: raw["partition_types"][tn]["clock"]["added_taps"])
        legal = staticmethod(lambda P, tn, x, y, name: x <= 651.0)
        S_reset_cache = staticmethod(lambda P: None)
    import types as _t
    monkeypatch.setitem(sys.modules, "added_tap_recentre", FakeATR)
    monkeypatch.setitem(sys.modules, "schema", _t.SimpleNamespace(Plan=lambda raw, path: {"t": raw["partition_types"]["col_a__t1"]}))
    p = plan()
    E.gap(p["partition_types"]["col_a__t1"], 39.744)
    mv, failed = E.resite_covered_taps(p, "x.json", ["col_a__t1"])
    assert failed == {}
    # the MY col3_c centre is east of the tap: it steps west in 0.54-um steps to the first legal site
    assert mv == {"col_a__t1": [["clk_t82", [695.0, 50.0], [650.72, 50.0]]]}
    monkeypatch.setattr(FakeATR, "legal", staticmethod(lambda *a: False))
    # a type whose tap finds no site keeps the abutted geometry; rows, view and power still apply to it
    p = plan()
    rep = E.apply(p, tree(tmp_path_factory.mktemp("t")), plan_path="x.json")
    t = p["partition_types"]["col_a__t1"]
    assert "no legal site" in rep["gap_deferred"]["col_a__t1"] and rep["col3_moved"] == 0 and rep["added_taps_moved"] == {}
    assert t["hard_cores"][1]["origin_um"] == [250.0, 0.0] and t["clock"]["added_taps"][0]["xy"] == [695.0, 50.0]
    assert t["hard_cores"][1]["lef"].startswith(E.VIEWS_REL) and t["relay_depth"][0]["D"] == 2


def test_tap_search_reads_the_grid_once_per_type_and_restores_it(monkeypatch):
    """the R4 grid read costs 0.11 s on a column type and legal() asks for it on every candidate (2 h for 216 types)"""
    import types as _t
    reads = []

    def grid(P, tn):
        reads.append(tn)
        return [("clk", 1.0, 1.0)]

    S = _t.SimpleNamespace(Plan=lambda raw, path: raw, _grid_taps=grid)

    class FakeATR:
        MODES = ("grid+explicit",)
        _mode = staticmethod(lambda P, tn: "grid+explicit")
        covered = staticmethod(lambda P, tn: [n for _ in range(5) for n, _x, _y in S._grid_taps(P, tn) if n == "none"])

    monkeypatch.setitem(sys.modules, "added_tap_recentre", FakeATR)
    monkeypatch.setitem(sys.modules, "schema", S)
    p = plan()
    p["partition_types"] = {"col_a__t1": p["partition_types"]["col_a__t1"]}
    assert E.resite_covered_taps(p, "x.json", ["col_a__t1"]) == ({}, {})
    assert reads == ["col_a__t1"] and S._grid_taps is grid


def test_tap_boxed_within_the_near_reach_takes_a_far_site(monkeypatch):
    """h9_r2 clk_t39: the 11-um gutter has no site within 60 um, the next legal one is 144 um away"""
    import types as _t
    S = _t.SimpleNamespace(Plan=lambda raw, path: {"t": raw["partition_types"]["col_a__t1"]})

    class FakeATR:
        MODES = ("grid+explicit",)
        _mode = staticmethod(lambda P, tn: "grid+explicit")
        covered = staticmethod(lambda P, tn: ["clk_t82"])
        _table = staticmethod(lambda raw, P, tn: raw["partition_types"][tn]["clock"]["added_taps"])
        legal = staticmethod(lambda P, tn, x, y, name: x >= 839.0 and y == 50.0)
        S_reset_cache = staticmethod(lambda P: None)

    monkeypatch.setitem(sys.modules, "added_tap_recentre", FakeATR)
    monkeypatch.setitem(sys.modules, "schema", S)
    p = plan()
    E.gap(p["partition_types"]["col_a__t1"], 39.744)
    mv, failed = E.resite_covered_taps(p, "x.json", ["col_a__t1"])
    assert failed == {}
    (name, old, new), = mv["col_a__t1"]
    assert old == [695.0, 50.0] and 839.0 <= new[0] <= 840.0 and new[1] == 50.0
