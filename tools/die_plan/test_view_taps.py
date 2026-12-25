import sys
import pytest
import view_taps as V

LEF = """MACRO m
  SIZE 10 BY 10 ;
  PIN clk_t2
    PORT
      LAYER M7 ;
        RECT 4 4 4.032 4.4 ;
    END
  END clk_t2
  PIN clk[0]
    PORT
      LAYER M7 ;
        RECT 1 1 1.032 1.4 ;
    END
  END clk[0]
  PIN clk_ref_i
  END clk_ref_i
  OBS
  END
END m
"""


def test_clock_pins_ordered_and_only_taps(tmp_path):
    p = tmp_path / "a.lef"
    p.write_text(LEF)
    assert V.clock_pins(p) == [["clk", 1.016, 1.2], ["clk_t2", 4.016, 4.2]]


def test_apply_sets_view_taps_and_keeps_others(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "m.lef").write_text(LEF)
    plan = {"partition_types": {"a": {"module": "m"}, "b": {"module": "n", "clock": {"tap_um": [1, 1]}}}}
    changed, missing, taps = V.apply(plan, tmp_path)
    assert changed == ["a"] and missing == ["b"] and taps == 2
    assert plan["partition_types"]["a"]["clock"]["view_taps"][0][0] == "clk"
    assert "view_taps" not in plan["partition_types"]["b"]["clock"]


# ---- DIE-QC2 12-22: early core taps (clk_c<k>) follow the view as well -------------------------------------------------
import json  # noqa: E402
import pytest  # noqa: E402
import schema as S  # noqa: E402
from test_corelat import pair_with_core  # noqa: E402

CORE_LEF = """MACRO m
  SIZE 622.08 1339.2 ;
  PIN clk
    PORT
      LAYER M7 ;
        RECT 1 1 1.032 1.4 ;
    END
  END clk
  PIN clk_c0
    PORT
      LAYER M7 ;
        RECT 340 1000 340.032 1000.4 ;
    END
  END clk_c0
  OBS
  END
END m
"""


def _plan_with_view(tmp_path, lef=CORE_LEF, plan_xy=(300.0, 900.0)):
    raw = pair_with_core()
    raw["partition_types"]["fa"]["clock"]["taps"][0]["xy"] = list(plan_xy)
    mod = raw["partition_types"]["fa"]["module"]
    (tmp_path / "fa").mkdir(exist_ok=True)
    (tmp_path / "fa" / (mod + ".lef")).write_text(lef)
    return raw


def test_core_pins_ordered_and_only_core(tmp_path):
    p = tmp_path / "a.lef"
    p.write_text(CORE_LEF)
    assert V.core_pins(p) == [["clk_c0", 340.016, 1000.2]]


def test_core_tap_off_by_43um_is_corrected(tmp_path):
    raw = _plan_with_view(tmp_path, plan_xy=(340.016 - 43.0, 1000.2))     # plan 43 um left of the view pin
    P0 = S.Plan(json.loads(json.dumps(raw)))
    assert abs(S.core_taps(P0, "fa")[0][1] - 340.016) == pytest.approx(43.0)                             # before: the plan point
    V.apply(raw, tmp_path)
    assert raw["partition_types"]["fa"]["clock"]["view_core_taps"] == [["clk_c0", 340.016, 1000.2]]
    P = S.Plan(raw)                                                                       # loads: returned unchanged
    port, x, y, tp = S.core_taps(P, "fa")[0]
    assert (port, x, y) == ("clk_c0", 340.016, 1000.2)
    assert tp["name"] == "u_c"                                                            # the tap row itself is untouched


def test_core_tap_view_point_is_type_frame_under_MX(tmp_path):
    raw = _plan_with_view(tmp_path)
    V.apply(raw, tmp_path)
    parts = raw["partitions"]
    for part in (parts.values() if isinstance(parts, dict) else parts):
        part["orient"] = "MX"
    P = S.Plan(raw)
    n = next(iter(P.parts))
    S_orient = P.orient(n)
    assert S_orient == "MX"
    _, x, y, _ = S.core_taps(P, P.parts[n]["type"])[0]
    # the corrected point is a TYPE-frame point; the mirror is applied by to_die, exactly as for the view pin
    w, h = P.ptype(n)["outline_um"]
    X, Y = P.to_die(n, (x, y))
    o = P.parts[n]["origin_um"]
    want = {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[S_orient]
    assert (round(X - o[0], 6), round(Y - o[1], 6)) == (round(want[0], 6), round(want[1], 6))
    assert (x, y) == (340.016, 1000.2)


def test_missing_core_pin_is_refused(tmp_path):
    lef = CORE_LEF.replace("PIN clk_c0", "PIN clk_x0").replace("END clk_c0", "END clk_x0")
    raw = _plan_with_view(tmp_path, lef=lef)
    with pytest.raises(ValueError, match="no clk_c<k> pin"):
        V.apply(raw, tmp_path)


def test_core_tap_without_view_pin_in_plan_is_refused_at_use(tmp_path):
    raw = _plan_with_view(tmp_path)
    raw["partition_types"]["fa"]["clock"]["view_core_taps"] = [["clk_c7", 1.0, 2.0]]
    with pytest.raises(ValueError, match="no pin in clock.view_core_taps"):
        S.core_taps(S.Plan(raw), "fa")


def test_ambiguous_core_pin_is_refused(tmp_path):
    dup = "  PIN clk_c0[0]\n    PORT\n      LAYER M7 ;\n        RECT 9 9 9.032 9.4 ;\n    END\n  END clk_c0[0]\n"
    lef = CORE_LEF.replace("  OBS", dup + "  OBS", 1)
    p = tmp_path / "dup.lef"
    p.write_text(lef)
    with pytest.raises(ValueError, match="ambiguous"):
        V.core_pins(p)


def test_types_without_early_core_taps_unchanged(tmp_path):
    raw = _plan_with_view(tmp_path)
    raw["partition_types"]["fa"]["clock"].pop("core_taps")
    V.apply(raw, tmp_path)
    assert "view_core_taps" not in raw["partition_types"]["fa"]["clock"]


EDGE_LEF = CORE_LEF.replace("  OBS", """  PIN fclk_in_b_hw_i
    PORT
      LAYER M7 ;
        RECT 140.176 1.0 140.208 1.864 ;
    END
  END fclk_in_b_hw_i
  PIN cland_x[0]
    PORT
      LAYER M7 ;
        RECT 10 20 10.032 20.4 ;
    END
  END cland_x[0]
  OBS""", 1)


def _edge_plan(tmp_path):
    raw = _plan_with_view(tmp_path, lef=EDGE_LEF)
    ck = raw["partition_types"]["fa"]["clock"]
    ck["edge_clocks"] = [{"port": "fclk_in_b_hw_i", "tap_um": [206.624, 1.422245]}]
    ck["landing_contract"] = {"pins": [{"name": "cland_x", "xy_um": [11.0, 21.0]}]}
    return raw


def test_phy_edge_clock_66um_off_and_landing_pin_are_corrected(tmp_path):
    raw = _edge_plan(tmp_path)
    V.REPORT.clear()
    V.apply(raw, tmp_path)
    ck = raw["partition_types"]["fa"]["clock"]
    assert ck["edge_clocks"][0]["tap_um"] == [140.192, 1.432]
    assert ck["landing_contract"]["pins"][0]["xy_um"] == [10.016, 20.2]
    assert V.REPORT == {"edge_clocks": 1, "landing_pins": 1, "core_taps": 1}
    S.Plan(raw)                                                                           # still a valid plan


def test_edge_clock_without_view_pin_is_refused(tmp_path):
    raw = _edge_plan(tmp_path)
    raw["partition_types"]["fa"]["clock"]["edge_clocks"][0]["port"] = "fclk_in_missing"
    with pytest.raises(ValueError, match="edge clock fclk_in_missing has no pin"):
        V.apply(raw, tmp_path)


def test_landing_pin_without_view_pin_is_refused(tmp_path):
    raw = _edge_plan(tmp_path)
    raw["partition_types"]["fa"]["clock"]["landing_contract"]["pins"][0]["name"] = "cland_gone"
    with pytest.raises(ValueError, match="landing pin cland_gone has no pin"):
        V.apply(raw, tmp_path)


def test_unknown_clock_table_is_a_stop(tmp_path):
    raw = _edge_plan(tmp_path)
    raw["partition_types"]["fa"]["clock"]["child_root_taps"] = {"parent_ffs": 0, "rule": "x"}
    with pytest.raises(ValueError, match="child_root_taps is not read"):
        V.apply(raw, tmp_path)


def test_added_tap_without_view_pin_is_reported_not_a_stop(tmp_path):
    raw = _edge_plan(tmp_path)
    raw["partition_types"]["fa"]["clock"]["added_taps"] = [{"name": "clk_t116", "xy": [1.0, 2.0]}]
    V.ABSENT.clear()
    V.apply(raw, tmp_path)                                       # view_taps supersedes added taps: no stop
    assert V.ABSENT == [("fa", "clk_t116")]


def test_unfix_leaves_a_named_view_pin_movable(tmp_path, monkeypatch):
    import view_taps as VT
    monkeypatch.setattr(VT, "UNFIX", {("t", "b")})
    monkeypatch.setattr(VT, "pin_centres", lambda f: {"a": (1.0, 2.0), "b": (3.0, 4.0)})
    monkeypatch.setattr(VT, "pin_boxes", lambda f: {"a": ["M7", 0.9, 1.9, 1.1, 2.1], "b": ["M7", 2.9, 3.9, 3.1, 4.1]})
    t = {"clock": {"landing_contract": {"pins": [{"name": "a", "xy_um": [0, 0]}, {"name": "b", "xy_um": [0, 0]}]}}}
    VT.sync_plan_clock_pins("t", t, "x.lef")
    assert t["clock"]["view_fixed_pins"] == ["a"]
    monkeypatch.setattr(VT, "UNFIX", set())
    VT.sync_plan_clock_pins("t", t, "x.lef")
    assert t["clock"]["view_fixed_pins"] == ["a", "b"]


def test_check_loaded_reports_a_moved_edge_clock_tap(monkeypatch, tmp_path):
    from types import SimpleNamespace
    import schema as S
    import view_taps as VT
    (tmp_path / "t").mkdir()
    monkeypatch.setattr(VT, "pin_centres", lambda f: {"fclk": (5.0, 6.0)})
    t = {"module": "m", "clock": {"view_fixed_pins": ["fclk"], "edge_clocks": [{"port": "fclk", "tap_um": [5.0, 9.0]}]}}
    monkeypatch.setattr(S, "Plan", lambda raw, path: SimpleNamespace(types={"t": t}))
    monkeypatch.setattr(S, "load", lambda p: {})
    assert [b[:2] for b in VT.check_loaded("x.json", tmp_path)] == [("t", "fclk")]
    t["clock"]["edge_clocks"][0]["tap_um"] = [5.0, 6.0]
    assert VT.check_loaded("x.json", tmp_path) == []


def test_check_cli_exit_code_follows_the_differences(monkeypatch, capsys):
    import view_taps as VT
    monkeypatch.setattr(sys, "argv", ["view_taps.py", "check", "p.json", "views"])
    monkeypatch.setattr(VT, "check_loaded", lambda p, v: [("t", "a", [1, 1], [2, 2])])
    with pytest.raises(SystemExit) as e:
        VT.main()
    assert e.value.code == 1 and "differences 1" in capsys.readouterr().out
    monkeypatch.setattr(VT, "check_loaded", lambda p, v: [])
    with pytest.raises(SystemExit) as e:
        VT.main()
    assert e.value.code == 0


def test_pin_boxes_reads_layer_and_the_real_rect(tmp_path):
    import view_taps as VT
    lef = tmp_path / "m.lef"
    lef.write_text("MACRO m\n PIN a\n  PORT\n   LAYER M7 ;\n    RECT 1.0 2.0 1.08 2.432 ;\n  END\n END a\nEND m\n")
    assert VT.pin_boxes(lef) == {"a": ["M7", 1.0, 2.0, 1.08, 2.432]}
