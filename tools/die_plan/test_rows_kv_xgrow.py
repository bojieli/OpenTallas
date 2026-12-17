"""KV-GATES 12-06: rows_kv_xgrow takes the whole Plan for a recentred type (AttributeError '_P' has no attribute 'parts' on kv3_hub_C /
kv3_sys_c) and keeps the two-attribute view otherwise."""
import copy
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
OVER_REACH = [900.0, 100.0, 1000.0, 150.0]       # far hop 600.0 um, and the SAME 100 x 50 size, so the reach half is tested
STRETCHED = [500.0, 100.0, 1000.0, 150.0]        # alone and the area half (which this one trips: 5000 -> 25000 um2) alone


def test_band_census_measures_from_the_real_window_not_the_recorded_pin():
    raw = _gate_plan(OVER_REACH, [975.0, 0.0])
    got = X.band_census(raw, "T", X._frame_shift().bus_windows(raw)["T"])
    assert got["b"][0] == 600.0 and got["b"][1] == "onface_STALE" and got["b"][3] == [500.0, 600.0]
    # the stale pin is exactly what makes the plan's own check pass: measured from (975, 0) the same band is only 225 um away,
    # because the pin the contract records sits 375 um outside the window it is supposed to be the centre of
    assert X.band_census(_gate_plan(IN_REACH, [550.0, 0.0]), "T", X._frame_shift().bus_windows(_gate_plan(IN_REACH, [550.0, 0.0]))["T"])["b"][:2] \
        == (200.0, "onface_inside")


def test_band_reach_gate_lists_an_over_reach_band_but_does_not_refuse_it():
    """REACH is report-only (COORD 12-16): the quantity cannot separate a real defect from a sound band, because kv3_hg
    i_kvs_hroot_Q_o_cN and kv3_hg_v1p6's copy of it score identically at 1547.1 um off a copied rect and a copied window, yet
    the netlist trace proves one real and one sound.  The list is still produced, in full, for the traced run to block on."""
    rep, viol = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(OVER_REACH, [550.0, 0.0]), ["T"])
    assert viol == [] and "report-only" in rep["reach_class"]
    assert rep["broke"] == [dict(type="T", band="b", far_hop_um=600.0, was_um=200.0, window_um=[500.0, 600.0],
                                 recorded_pin_xy_um=[550.0, 0.0], pin_class="onface_inside")]
    assert (rep["measured"], rep["over_in"], rep["over_out"], rep["no_window"]) == (1, 0, 1, 0)


def test_band_reach_gate_lists_a_stale_pin_but_does_not_refuse_it():
    rep, viol = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [1630.0, 0.0]), ["T"])
    assert viol == []          # report-only: 60 of 74 such refusals were ft*_i pins 3.5-8.4 um off a narrow window
    assert rep["pins"] == [dict(type="T", band="b", recorded_pin_xy_um=[1630.0, 0.0], window_um=[500.0, 600.0],
                                far_hop_um=200.0, far_hop_from_recorded_pin_um=1280.0)]
    assert (rep["stale_in"], rep["stale_out"]) == (0, 1)


def test_band_reach_gate_reports_but_never_refuses_what_the_row_was_handed():
    """the KV base of this row carries 73 bands already over reach (REFLOOR census, 49 types): an absolute gate could not pass,
    so the row is judged on its own damage only -- unchanged, and improved, bands are counted and let through."""
    rep, viol = X.band_reach_gate(_gate_plan(OVER_REACH, [1630.0, 0.0]), _gate_plan(OVER_REACH, [1630.0, 0.0]), ["T"])
    assert not viol and (rep["over_in"], rep["over_out"], rep["stale_in"], rep["stale_out"]) == (1, 1, 1, 1)
    assert rep["worst"] == [[600.0, "T", "b", "onface_STALE", 600.0]]
    better, viol2 = X.band_reach_gate(_gate_plan(OVER_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [550.0, 0.0]), ["T"])
    assert not viol2 and (better["over_in"], better["over_out"]) == (1, 0)


def test_band_area_half_refuses_a_stretched_band_and_needs_no_window():
    """shift_type is the row's only writer of landing band geometry and a rigid move preserves area, so ANY area change is the
    row's own damage.  Measured: the corrected map leaves all 1,471 bands of the 49 cut types at exactly 1.0x."""
    rep, viol = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(STRETCHED, [550.0, 0.0]), ["T"])
    assert any("resized by a row that may only translate them" in v for v in viol)
    assert rep["resized"] == [dict(type="T", band="b", area_um2=25000.0, was_um2=5000.0, factor=5.0,
                                   area_reserve_um2=None, over_reserve_x=None)]
    # a pure translation of the same body passes both halves
    ok, okv = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(OVER_REACH, [550.0, 0.0]), ["T"])
    assert ok["resized"] == [] and ok["areas"] == 1 and not any("resized" in v for v in okv)


def test_band_area_half_covers_the_monitor_rings_the_reach_half_must_skip():
    """kv3_hub_C monitor_3: an 8.64 x 25.92 um body the per-corner map blew to 1088.64 x 25.92.  It has no bus window and no
    collector_local_sources entry, so the reach half can only count it as no_window -- KV-PV-REBUILD's point that a monitor
    band's placement is still PROPOSED, with no mapped anchor to measure a hop from.  The area half still catches it."""
    base, out = _gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [550.0, 0.0])
    for raw, rect in ((base, [539.352, 43.2, 547.992, 69.12]), (out, [539.352, 43.2, 1627.992, 69.12])):
        raw["partition_types"]["T"]["clock"]["landing_contract"]["bands"]["monitor_3"] = dict(
            rect_um=list(rect), area_reserve_um2=216.513, placement="PROPOSED legal macro-free band; mapped anchoring pending")
    rep, viol = X.band_reach_gate(base, out, ["T"])
    assert rep["no_window"] == 1 and rep["areas"] == 2        # the monitor band is unmeasurable for reach, measured for area
    assert [(d["band"], d["factor"]) for d in rep["resized"]] == [("monitor_3", 126.0)]
    assert any("monitor_3" in v for v in viol)


def test_the_stale_half_records_the_hop_both_ways():
    """KV-PV-REBUILD 12-16: a band whose window resolves but whose recorded pin is stale may be physically fine (kv3_pv_v3
    i_vport_W_N_vo_d2 is 402.316 from the window, in reach by 0.52 um, but 443.713 from its own pin), so the gate reports both
    and a later tool can tell which number refused it."""
    rep, _ = X.band_reach_gate(_gate_plan(IN_REACH, [550.0, 0.0]), _gate_plan(IN_REACH, [975.0, 0.0]), ["T"])
    assert rep["pins"] == [dict(type="T", band="b", recorded_pin_xy_um=[975.0, 0.0], window_um=[500.0, 600.0],
                                far_hop_um=200.0, far_hop_from_recorded_pin_um=625.0)]


def test_main_only_uses_frame_shift_names_that_exist():
    """main() binds its own local FS = frame_shift, while the module-level census helpers go through _frame_shift().  Mixing the
    two only shows up on a full row run (FS() inside main is the module, not the accessor), so check the names statically."""
    import inspect
    import re
    src = inspect.getsource(X.main)
    names = set(re.findall(r"\bFS\.([A-Za-z_][A-Za-z0-9_]*)", src))
    assert {"shift_type", "rigid_window", "bus_windows", "r6", "KEY"} <= names <= set(dir(X._frame_shift()))
    assert not re.search(r"\bFS\(\)", src) and X._frame_shift().__name__ == "frame_shift"


def test_the_reach_half_skips_a_band_whose_window_nothing_resolves_but_the_area_half_still_measures_it():
    """with no ports and no type-local window every band resolves no_window, so the REACH census measures nothing.  That must
    not read as a pass (COORD 12-16: the earlier version of this very test asserted the vacuous pass).  The area half needs no
    window, so it still compares the band and the gate still has something to say."""
    raw = _gate_plan(OVER_REACH, [550.0, 0.0])
    raw["ports"] = []
    rep, viol = X.band_reach_gate(raw, raw, ["T"])
    assert (rep["measured"], rep["no_window"]) == (0, 1)
    assert (rep["bands_seen"], rep["areas"]) == (1, 1) and viol == []      # measured for area, unchanged, so nothing to refuse


def test_a_gate_that_compared_no_band_at_all_refuses_instead_of_passing():
    """VACUOUS-PASS: zero bands compared means the gate did not run.  A row whose bands it cannot see is unexamined, not clean."""
    raw = _gate_plan(OVER_REACH, [550.0, 0.0])
    raw["ports"] = []
    empty = copy.deepcopy(raw)
    empty["partition_types"]["T"]["clock"]["landing_contract"]["bands"] = {}
    rep, viol = X.band_reach_gate(raw, empty, ["T"])
    assert (rep["bands_seen"], rep["areas"], rep["measured"]) == (0, 0, 0)
    assert len(viol) == 1 and "the gate did not run" in viol[0] and "BAND-AREA measured 0" in viol[0]


def test_collector_mask_child_count_is_not_a_point_list():
    side = {"collector": {"types": {"kv3_hub_C": {"mask": {"children": 4, "up_xy": [10.0, 1.0]}}}}}
    n = X.collector_piecewise(side, {"kv3_hub_C"}, lambda tn, x: x + 8.64)
    assert side["collector"]["types"]["kv3_hub_C"]["mask"] == {"children": 4, "up_xy": [18.64, 1.0]} and n["points"] == 1


# ---- the gate WIRING in main() (review of #89: `viol += brv` and the SystemExit after it were inert -- 49 passed) ----

def _main_args(tmp_path, monkeypatch, gate=None):
    """a plan that grows nothing, so the only way a band violation reaches the exit is through the gate's return value being
    added to viol by main()"""
    import json
    plan = {"partitions": [], "partition_types": {}, "ports": [], "latency": {"lanes": {}},
            "die": {"outline_um": [1000.0, 1000.0], "io": [], "pg": {"domains": []}},
            "clock": {"spine": {"root_um": [0.0, 0.0]}, "landing_network": {"edges": []}}}
    pin, pout, rep = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "rep.json"
    pin.write_text(json.dumps(plan))
    X._frame_shift()                                  # import the real frame_shift BEFORE faking schema, so it never binds the fake
    monkeypatch.setenv("OT_KVS_TOOLS", str(Path(__file__).resolve().parent))
    # the geometry collaborators are stubbed to "nothing wrong": this exercises main()'s wiring of the band gate, not them
    monkeypatch.setitem(sys.modules, "rigid_refloor", SimpleNamespace(
        new_hop_overs=lambda b, p, lim: [], new_station_overs=lambda b, p, lim: [], stations_in_core=lambda p, b: [],
        drop_stale_die_relays=lambda p: [], content_outside=lambda p, b, g: {}))
    monkeypatch.setitem(sys.modules, "schema", SimpleNamespace(Plan=lambda raw, path=None: SimpleNamespace(raw=raw),
                                                               validate_structure=lambda p: []))
    monkeypatch.setitem(sys.modules, "rows_kv_hgstrip", SimpleNamespace(widen_die_ft_bands=lambda *a: ({}, []),
                                                                        refit_insert=lambda *a: None))
    if gate is not None:
        monkeypatch.setattr(X, "band_reach_gate", gate)
    return [str(pin), str(pout), str(rep), "--grow-x", "8.64"], rep


def test_main_refuses_when_the_band_gate_returns_a_violation(tmp_path, monkeypatch):
    import pytest
    argv, _ = _main_args(tmp_path, monkeypatch, gate=lambda base, plan, gtypes, bw=None: ({"stub": 1}, ["BAND-GATE-MARK"]))
    with pytest.raises(SystemExit) as e:
        X.main(argv)
    assert "KV_PCGROW SELF-GATE FAIL" in str(e.value) and "BAND-GATE-MARK" in str(e.value), str(e.value)


def test_main_does_not_report_a_band_violation_the_gate_did_not_return(tmp_path, monkeypatch):
    """the negative control: the mark comes from the gate's return value, and the gate's report lands in the row's report"""
    import json
    argv, rep = _main_args(tmp_path, monkeypatch, gate=lambda base, plan, gtypes, bw=None: ({"stub": 1}, []))
    try:
        X.main(argv)
        msg = ""
    except SystemExit as e:
        msg = str(e.code)
    assert "BAND-GATE-MARK" not in msg
    assert json.loads(rep.read_text())["band_reach"] == {"stub": 1}


def test_main_with_the_real_gate_refuses_a_row_that_compared_no_band(tmp_path, monkeypatch):
    """the unstubbed path: comparing zero bands is the gate's own violation, and main() must carry it to the exit"""
    import pytest
    argv, _ = _main_args(tmp_path, monkeypatch)
    with pytest.raises(SystemExit) as e:
        X.main(argv)
    assert "the gate did not run" in str(e.value), str(e.value)
