"""DIE-QC-67 PINDUP 11-03: tt_ctlm GRT-0031/GRT-0080 "Invalid pin placement": two landing pins of a type on one site.
12 QC types on plan_qc52 and plan_qc52_ucie1103: cland_fstart_out_<a> / fclk_out_<b> buses 8.64 um apart, and two
children at one seam point (cland_dn_ready_0 / _1)."""
import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as GP  # noqa: E402
import landing_contract as LC  # noqa: E402
import schema as S  # noqa: E402

QC = Path(__file__).resolve().parents[2] / "physical/die_plan/qwen_compute/plan_of_record/plan_qc52.json"
LAYERS = {"M7": {"dir": "V", "pitch_um": 0.064, "offset_um": 0.032}, "M6": {"dir": "H", "pitch_um": 0.064, "offset_um": 0.032}}


def _plan(pins, edge=()):
    t = {"outline_um": [777.6, 518.4], "clock": {"landing_contract": {"pins": pins}, "edge_clocks": list(edge)}}
    return SimpleNamespace(types={"t": t}, layers=LAYERS, layer_budget={"partition_signal_max": "M7"})


def _pin(name, x, y, kind="ctl", d="out"):
    return dict(name=name, dir=d, kind=kind, layer="M7", xy_um=[x, y], epoch=False)


def test_tt_ctlm_pair_separates_along_its_face_and_clock_keeps_site():
    pins = [_pin("cland_fstart_out_cal_descriptor_obs", 20.064, 2.656), _pin("fclk_out_cal_image_ready", 20.064, 2.656, "clock")]
    P = _plan(pins)
    before = copy.deepcopy(P.types)
    t = LC.separate_pins(P, "t")
    assert P.types == before                                 # the input is untouched
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["fclk_out_cal_image_ready"] == [20.064, 2.656]
    x, y = got["cland_fstart_out_cal_descriptor_obs"]
    assert y == pytest.approx(2.656, abs=0.04) and abs(x - 20.064) >= 2.0 and abs(x - 20.064) < 3.0
    assert not LC.overlapping_pins(SimpleNamespace(types={"t": t}, layers=LAYERS), t)


def test_moved_clock_input_takes_its_edge_clock_tap():
    pins = [_pin("fclk_in_cland_dn_0", 611.296, 1173.984, "clock", "in"), _pin("fclk_in_cland_dn_1", 611.296, 1173.984, "clock", "in")]
    edge = [dict(port=p["name"], tap_um=list(p["xy_um"]), period_mult=1) for p in pins]
    P = _plan(pins, edge)
    P.types["t"]["outline_um"] = [613.44, 1339.2]
    t = LC.separate_pins(P, "t")
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["fclk_in_cland_dn_0"] == [611.296, 1173.984] and got["fclk_in_cland_dn_1"] != got["fclk_in_cland_dn_0"]
    assert abs(got["fclk_in_cland_dn_1"][0] - 611.296) < 0.1                  # E face: slides in y
    assert {e["port"]: e["tap_um"] for e in t["clock"]["edge_clocks"]} == got
    assert edge[1]["tap_um"] == [611.296, 1173.984]


def test_slide_skips_sites_already_taken():
    pins = [_pin("a", 20.064, 2.656), _pin("b", 20.064, 2.656), _pin("c", 22.24, 2.656), _pin("d", 17.888, 2.656)]
    t = LC.separate_pins(_plan(pins), "t")
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["a"] == [20.064, 2.656] and got["c"] == [22.24, 2.656] and got["d"] == [17.888, 2.656]
    assert min(abs(got["b"][0] - got[n][0]) for n in "acd") >= 0.12


def test_no_duplicate_returns_none():
    assert LC.separate_pins(_plan([_pin("a", 20.064, 2.656), _pin("b", 24.416, 2.656)]), "t") is None


def test_overlap_on_one_track_is_separated():
    # coll_ucie fclk_out_shr_r_rx / cland_up_fault: same M7 track, 0.128 um apart in y, 0.432-um rectangles
    pins = [_pin("fclk_out_shr_r_rx", 775.456, 1154.976, "clock"), _pin("cland_up_fault", 775.456, 1155.104)]
    P = _plan(pins)
    P.types["t"]["outline_um"] = [777.6, 1468.8]
    t = LC.separate_pins(P, "t")
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["fclk_out_shr_r_rx"] == [775.456, 1154.976] and abs(got["cland_up_fault"][1] - 1154.976) >= 0.472


@pytest.mark.skipif(not QC.is_file(), reason="plan_qc52.json not in this checkout")
def test_plan_qc52_has_no_duplicate_site_and_raw_is_as_read(monkeypatch):
    # QC52 predates the 300 um reset cap. Keep its archived reset contract
    # while checking landing pin separation and raw-plan preservation.
    monkeypatch.setenv("OT_RESET_HOP_CAP_UM", "405")
    raw = json.loads(QC.read_text())
    keep = json.dumps(raw, sort_keys=True)
    P = S.Plan(raw, str(QC))
    assert json.dumps(P.raw, sort_keys=True) == keep          # plan digests do not move
    assert {tn: LC.overlapping_pins(P, t) for tn, t in P.types.items() if LC.overlapping_pins(P, t)} == {}
    moved = [tn for tn in P.types if P.types[tn] is not raw["partition_types"][tn]]
    assert {"tt_ctlm", "coll_ucie"} <= set(moved) and len(moved) == 13
    for tn in moved:
        for e in P.types[tn]["clock"].get("edge_clocks", []):
            pin = next((p for p in P.types[tn]["clock"]["landing_contract"]["pins"] if p["name"] == e["port"]), None)
            assert pin is None or pin["xy_um"] == e["tap_um"]
    # a separated pin also stays clear of every other pin io.tcl places (clock taps, reset outs, bus pins)
    for tn in moved:
        recs = GP.plan_pin_records(P, tn, GP.type_pins(P, tn))
        recs = recs if isinstance(recs, list) else list(recs.values())
        sites = [(r["layer"], round(r["x"], 4), round(r["y"], 4)) for r in recs]
        assert len(sites) == len(set(sites)), tn
    assert not LC.check(P)["errors"] or LC.check(P)["errors"] == LC.check(S.Plan(json.loads(keep), str(QC)))["errors"]


def test_corner_pin_slides_on_the_face_it_sits_on():
    # DIE-QC-68: KV plan_c kv3_hub_C, y 0.416 from N is inside the edge margin and x 2.144 from W: sliding along N never fits
    pins = [_pin("a", 2.144, 1675.744, "clock", "in"), _pin("b", 2.144, 1675.744, "ctl", "in")]
    P = _plan(pins)
    P.types["t"]["outline_um"] = [2160.0, 1676.16]
    t = LC.separate_pins(P, "t")
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["a"] == [2.144, 1675.744]
    assert got["b"] != got["a"] and got["b"][0] == pytest.approx(2.144, abs=4.0)  # a near free site, same corner
    assert not LC.overlapping_pins(SimpleNamespace(types={"t": t}, layers=LAYERS), t)


def test_full_band_keeps_the_site_and_does_not_raise(capsys):
    pins = [_pin("a", 1.0, 1.0, "clock", "in"), _pin("b", 1.0, 1.0, "ctl", "in")]
    P = _plan(pins)
    P.types["t"]["outline_um"] = [1.2, 1.2]            # no other legal site inside the edge margin
    t = LC.separate_pins(P, "t")
    assert {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}["b"] == [1.0, 1.0]
    assert "LANDING_PIN_SITE_FULL t.b" in capsys.readouterr().err


def test_tall_edge_clock_pin_overlap_is_seen():
    """KV-PIN-TALL: an edge clock is 0.768 um tall; a scalar 0.576 um above it overlaps (it did not at 0.432 um)."""
    typ = {"clock": {"edge_clocks": [{"port": "fclk_in_a", "tap_um": [10.0, 100.0]}]}}
    h = LC._pin_h(typ, "fclk_in_a")
    assert h == pytest.approx(0.768) and LC._pin_h(typ, "cland_fstart_b") == pytest.approx(0.432)
    assert not LC._rects_overlap((10.0, 100.0), (10.0, 100.576))
    assert LC._rects_overlap((10.0, 100.0), (10.0, 100.576), h, 0.432)
    assert not LC._site_clear((10.0, 100.0), (10.0, 100.6), h, 0.432)
    assert LC._site_clear((10.0, 100.0), (10.0, 100.7), h, 0.432)


def test_pin_tall_rule_is_opt_in():
    typ = {"clock": {"edge_clocks": [{"port": "fclk_in_a"}]}}
    assert LC._pin_h(typ, "fclk_in_a", False) == pytest.approx(0.432)
    assert not LC.pin_tall(SimpleNamespace(die={}), typ)
    assert LC.pin_tall(SimpleNamespace(die={"pin_tall_rule": True}), typ)
    assert not LC.pin_tall(SimpleNamespace(die={"pin_tall_rule": True}), dict(typ, pin_tall_rule=False))


def test_tall_rule_moves_a_pin_that_clears_only_by_nanometres():
    """QC sle_fw_v3: planned 0.613 um apart (heights 0.432 / 0.768 need 0.600), placed shorted after snapping."""
    a, b = (2.144, 814.47391), (2.144, 815.086658)
    assert LC._pins_touch(a, b, 0.432, 0.768, True)
    assert not LC._pins_touch(a, b, 0.432, 0.768, False)
    assert not LC._pins_touch(a, (2.144, 815.12), 0.432, 0.768, True)


def test_s81_t7_split_start_is_fixed_once_for_all_consumers(tmp_path, monkeypatch):
    # S3c: the E-face START centre was exactly on the north outline. T8 uses a different slot.
    name = "cland_fstart_in_sid_i0"
    def typ(x, y):
        return dict(outline_um=[1442.88, 1226.88],
                    clock=dict(landing_contract=dict(pins=[_pin(name, x, y, d="in")])))
    a, b = "dsdv_slice_c1x_C__t7", "dsdv_slice_c1x_C__t8"
    types = {a: typ(1440.736, 1226.88), b: typ(2.144, 505.632)}
    raw = dict(die=dict(name="t7_pin_fixture", outline_um=[33030.72, 25980.48], reach_um=405),
               partition_types=types, partitions=[], ports=[], lanes=[])
    before = copy.deepcopy(raw)
    P = S.Plan(raw)
    assert raw == before and P.types[b] is types[b]
    assert LC.separate_pins(P, a) is None and LC.separate_pins(P, b) is None
    xy = [1440.736, 1226.464]
    assert GP.landing_contract_metadata(P, a)["pins"][0]["xy_um"] == xy
    io = LC.io_tcl(P, a)
    assert "-location {1440.7360 1226.4640} -pin_size {0.0800 0.4320}" in io
    monkeypatch.setattr(GP, "tap_pins", lambda *_: [])
    monkeypatch.setattr(GP, "reset_out_pins", lambda *_: [])
    recs = GP.plan_pin_records(P, a, [])
    assert recs == [dict(name=name, layer="M7", x=xy[0], y=xy[1])]
    (tmp_path / "io.tcl").write_text(io)
    assert GP.write_partition_freeze(P, a, tmp_path, recs)["pins"] == 1


@pytest.mark.parametrize("x,y", [(0.04, 20), (777.56, 20), (10, 0), (10, 518.4)])
def test_check_emitted_rectangle_after_track_snap(x, y):
    # At .040 the requested rectangle fits, but the nearest M7 track is .032.
    P = _plan([_pin("ctrl", x, y)])
    assert LC.overlapping_pins(P, P.types["t"]) == ["ctrl"]
    P.types["t"] = LC.separate_pins(P, "t")
    pin = P.types["t"]["clock"]["landing_contract"]["pins"][0]
    x, y = pin["xy_um"]
    assert 0.04 <= x <= 777.56 and .216 <= y <= 518.184
    assert LC.separate_pins(P, "t") is None


def test_outside_never_uses_occupied_inset_or_bad_pg_snap(monkeypatch):
    P = _plan([_pin("a", 20.064, 0), _pin("b", 20.064, .416)])
    snap = GP._snap_tap
    attempts = []
    def shift(*args, **kwargs):
        attempts.append(args)
        return (24.416, .1) if len(attempts) == 2 else snap(*args, **kwargs)
    monkeypatch.setattr(GP, "_snap_tap", shift)
    t = LC.separate_pins(P, "t")
    a, b = t["clock"]["landing_contract"]["pins"]
    assert len(attempts) >= 3 and b["xy_um"] == [20.064, .416]
    assert LC._site_clear(a["xy_um"], b["xy_um"]) and a["xy_um"][1] >= .216


def test_extended_edge_tap_rectangle_moves_even_without_tall_overlap_policy():
    p = _pin("fclk_in_a", 20.064, .416, "clock", "in")
    P = _plan([p], [dict(port=p["name"], tap_um=p["xy_um"])])
    P.types["t"]["clock"]["tap_pin_heights_um"] = {p["name"]: 1.2}
    t = P.types["t"] = LC.separate_pins(P, "t")
    xy = t["clock"]["landing_contract"]["pins"][0]["xy_um"]
    assert t["clock"]["edge_clocks"][0]["tap_um"] == xy
    assert GP.edge_clock_pins(P, "t")[0][1:3] == tuple(xy) and xy[1] >= .6
    assert LC.separate_pins(P, "t") is None


def test_no_legal_rectangle_cannot_be_emitted():
    P = _plan([_pin("outside", .032, .1)])
    P.types["t"]["outline_um"] = [.064, .2]
    P.types["t"] = LC.separate_pins(P, "t")
    with pytest.raises(ValueError, match="t.outside: placed pin rectangle"):
        LC.io_tcl(P, "t")


@pytest.mark.parametrize("layer", ["M6", "M7"])
@pytest.mark.parametrize("clock_at_edge", [False, True])
def test_forwarded_clock_uses_spine_layer_for_fixed_and_candidate_sites(layer, clock_at_edge):
    # A forwarded input always occupies the top routing layer, even with an M6 landing declaration.
    clk = _pin("fclk_in_a", 20.064, 0. if clock_at_edge else .416, "clock", "in")
    clk["layer"] = layer
    ctrl = _pin("ctrl", 20.064, .416 if clock_at_edge else 0.)
    t = _plan([ctrl, clk], [dict(port=clk["name"], tap_um=clk["xy_um"])]).types
    P = S.Plan(dict(die=dict(name="fixture", outline_um=[777.6, 518.4], reach_um=405),
                    partition_types=t, partitions=[], ports=[], lanes=[]))
    scalar = P.types["t"]["clock"]["landing_contract"]["pins"][0]
    c = LC.on_track(P, "M7", *scalar["xy_um"])
    f = GP.edge_clock_pins(P, "t")[0][1:3]
    assert LC._site_clear(c, f, .432, .768)
    assert LC.separate_pins(P, "t") is None


def test_forwarded_clock_declared_on_m6_does_not_repeat_pg_moves():
    clk = _pin("fclk_in_a", 23.584, 27.36, "clock", "in")
    clk["layer"] = "M6"
    t = _plan([clk], [dict(port=clk["name"], tap_um=clk["xy_um"])]).types
    t["t"]["pg_pin_rule"] = True
    P = S.Plan(dict(die=dict(name="fixture", outline_um=[777.6, 518.4], reach_um=405),
                    partition_types=t, partitions=[], ports=[], lanes=[]))
    xy = GP.edge_clock_pins(P, "t")[0][1:3]
    assert LC.pg_pin_ok(P, P.types["t"], "M7", xy)
    assert not LC.pg_bad_pins(P, P.types["t"])
    assert LC.separate_pins(P, "t") is None


def test_view_fixed_pin_keeps_site_the_other_moves():
    """DIE-QC2 12-22 PR-REVIEW-2: the loader moved sle_fe_v2 landing pins that sit at their counted view position (1.7-4.3 um)."""
    pins = [_pin("a_ctl_fixed", 20.064, 2.656), _pin("fclk_out_b", 20.064, 2.656, "clock")]
    P = _plan(pins)
    t0 = LC.separate_pins(P, "t")                      # without the mark the (ctl, name-first) pin... the clock keeps its site
    assert {p["name"]: p["xy_um"] for p in t0["clock"]["landing_contract"]["pins"]}["a_ctl_fixed"] != [20.064, 2.656]
    P.types["t"]["clock"]["view_fixed_pins"] = ["a_ctl_fixed"]
    t = LC.separate_pins(P, "t")
    got = {p["name"]: p["xy_um"] for p in t["clock"]["landing_contract"]["pins"]}
    assert got["a_ctl_fixed"] == [20.064, 2.656] and got["fclk_out_b"] != [20.064, 2.656]


def _fixed_pair(gap_um, waived=False):
    """two view-fixed M7 pins whose NOMINAL boxes touch but whose REAL view boxes are gap_um apart in y (tip to tip)"""
    P = _plan([_pin("a", 20.064, 2.656), _pin("b", 20.064, 2.656)])
    ck = P.types["t"]["clock"]
    ck["view_fixed_pins"] = ["a", "b"]
    ck["view_fixed_boxes"] = {"a": ["M7", 20.024, 2.0, 20.104, 2.432], "b": ["M7", 20.024, 2.432 + gap_um, 20.104, 2.432 + gap_um + 0.432]}
    ck["view_fixed_waived_pairs"] = [["a", "b"]] if waived else []
    return P


def test_two_view_fixed_pins_with_real_gap_under_the_rule_stop_by_name():
    with pytest.raises(ValueError, match=r"gap 33 nm.*< 40 nm"):
        LC.separate_pins(_fixed_pair(0.033), "t")


def test_two_view_fixed_pins_with_real_gap_at_the_rule_stay_put():
    assert LC.separate_pins(_fixed_pair(0.040), "t") is None


def test_named_pair_waiver_lets_a_trial_kit_through():
    assert LC.separate_pins(_fixed_pair(0.033, waived=True), "t") is None


def test_view_fixed_pin_flagged_only_by_pg_is_left_in_place(monkeypatch):
    P = _plan([_pin("a", 20.064, 2.656)])
    P.types["t"]["clock"]["view_fixed_pins"] = ["a"]
    monkeypatch.setattr(LC, "overlapping_pins", lambda P_, t_: ["a"])
    monkeypatch.setattr(LC, "pg_bad_pins", lambda P_, t_: ["a"])
    assert LC.separate_pins(P, "t") is None                 # PG-bad exception: the block's pin does not move, no stop
    monkeypatch.setattr(LC, "pg_bad_pins", lambda P_, t_: [])
    with pytest.raises(ValueError, match="no view box"):
        LC.separate_pins(P, "t")


def test_loaded_plan_check_reports_a_moved_fixed_pin(monkeypatch, tmp_path):
    import view_taps as VT
    lef = tmp_path / "t" / "m.lef"
    lef.parent.mkdir()
    monkeypatch.setattr(VT, "pin_centres", lambda f: {"a": (20.064, 2.656)})
    P = _plan([_pin("a", 22.0, 2.656)])
    P.types["t"]["module"] = "m"
    P.types["t"]["clock"]["view_fixed_pins"] = ["a"]
    monkeypatch.setattr(S, "Plan", lambda raw, path: P)
    monkeypatch.setattr(S, "load", lambda p: {})
    bad = VT.check_loaded("x.json", tmp_path)
    assert [b[:2] for b in bad] == [("t", "a")]
    P.types["t"]["clock"]["landing_contract"]["pins"][0]["xy_um"] = [20.064, 2.656]
    assert VT.check_loaded("x.json", tmp_path) == []


def test_plan_load_keeps_a_type_whose_flagged_pairs_are_all_waived():
    """PR-REVIEW-2: separate_pins returned None for a fully waived type and _separate_landing_pins stored None in P.types"""
    P = _fixed_pair(0.033, waived=True)
    P.types["t"]["clock"]["landing_contract"]["pins"][1]["name"] = "b"
    before = P.types["t"]
    S.Plan._separate_landing_pins(P)
    assert P.types["t"] is before and P.types["t"] is not None


def test_pins_of_different_layers_are_not_judged_against_each_other():
    # flagged nominally (same layer, same site) but the REAL boxes are on different layers: not a gap violation of one rule
    P2 = _fixed_pair(0.0)
    P2.types["t"]["clock"]["view_fixed_boxes"]["b"][0] = "M6"
    assert LC.separate_pins(P2, "t") is None
    with pytest.raises(ValueError, match="gap"):
        LC.separate_pins(_fixed_pair(0.0), "t")
