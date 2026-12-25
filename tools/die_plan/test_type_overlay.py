"""KIT-OVERLAY-1: positions-only per-type overlay (type_overlay.py, gen phys --type-overlay).
python3 -m pytest -q tools/die_plan/test_type_overlay.py"""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as GP  # noqa: E402
import gen_rtl as GR  # noqa: E402
import schema as S  # noqa: E402
import type_overlay as TO  # noqa: E402

LEF = ("MACRO tcore\n  SIZE 20 BY 10 ;\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n        RECT 3.0 1.0 3.2 9.0 ;\n"
       "    END\n  END VDD\n  PIN VSS\n    USE GROUND ;\n    PORT\n      LAYER M5 ;\n        RECT 6.0 1.0 6.2 9.0 ;\n"
       "    END\n  END VSS\nEND tcore\n")
LIB = "library(tcore) {\n cell(tcore) { area : 200; }\n}\n"
A, B = [86.4, 86.4], [302.4, 198.72]        # on the 8.64-um lattice


@pytest.fixture
def plan(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "tcore.lef").write_text(LEF)
    for c in ("tt", "ff"):
        (tmp_path / f"tcore_{c}.lib").write_text(LIB)
    raw["partition_types"]["mid"]["hard_cores"] = [dict(
        inst="u_hc", module="tcore", lef=str(tmp_path / "tcore.lef"), lib=str(tmp_path / "tcore_tt.lib"),
        origin_um=A, outline_um=[20.0, 10.0])]
    return raw


def kit(raw, out, **kw):
    GP.write_phys(copy.deepcopy(raw), out, trial=True, skip_ir=True, rc_cal=False, types=["mid"], **kw)
    return {str(p.relative_to(out)): p.read_bytes().replace(str(out).encode(), b"<OUT>")
            for p in out.rglob("*") if p.is_file()}


OV = {"format": TO.FORMAT, "type": "mid", "hard_cores": {"u_hc": {"origin_um": B, "orient": "MX"}}}


def test_no_overlay_is_byte_identical_and_null_overlay_adds_only_receipt(plan, tmp_path):
    a, b = kit(plan, tmp_path / "a"), kit(plan, tmp_path / "b")
    assert a == b and "mid/type_overlay.json" not in a
    null = {"format": TO.FORMAT, "type": "mid", "hard_cores": {"u_hc": {"origin_um": A}}}
    c = kit(plan, tmp_path / "c", type_overlay=null)
    assert set(c) - set(a) == {"mid/type_overlay.json"}
    assert {k: v for k, v in c.items() if k != "mid/type_overlay.json"} == a


def test_position_overlay_changes_only_the_types_placement_tcl(plan, tmp_path):
    a, b = kit(plan, tmp_path / "a"), kit(plan, tmp_path / "b", type_overlay=OV)
    assert set(b) - set(a) == {"mid/type_overlay.json"} and set(a) <= set(b)
    assert sorted(k for k in a if a[k] != b[k]) == ["mid/macro_place.tcl"]
    assert b"302.4" in b["mid/macro_place.tcl"] and b"MX" in b["mid/macro_place.tcl"]
    rec = json.loads(b["mid/type_overlay.json"])
    assert rec["changed"] == {"hard_cores": ["u_hc"]} and rec["base_plan_sha256"] != rec["overlaid_plan_sha256"]


def test_overlay_needs_exactly_its_type(plan, tmp_path):
    with pytest.raises(GR.GenError, match="requires exactly --types mid"):
        GP.write_phys(copy.deepcopy(plan), tmp_path / "x", trial=True, skip_ir=True, rc_cal=False, types=["src"],
                      type_overlay=OV)


@pytest.mark.parametrize("bad,match", [
    ({"ports": []}, "ports"),
    ({"lanes": []}, "lanes"),
    ({"latency": {}}, "latency"),
    ({"outline_um": [1, 1]}, "outline"),
    ({"hard_cores": {"u_hc": {"outline_um": [30.0, 10.0]}}}, "outline_um"),
    ({"hard_cores": {"u_hc": {"module": "x"}}}, "module"),
    ({"hard_cores": {"u_nobody": {"orient": "MX"}}}, "not a hard_cores instance"),
    ({"hard_cores": {"u_hc": {"orient": "R90"}}}, "orient"),
    ({"hard_cores": {"u_hc": {"origin_um": [900.0, 900.0]}}}, "leaves the type outline"),
    ({"internal_stations": {"0": {"regs_um": [[1.0, 1.0]]}}}, "no such station"),
    ({"base_plan_sha256": "00"}, "another bound plan"),
])
def test_non_positional_delta_rejected(plan, bad, match):
    with pytest.raises(TO.OverlayError, match=match):
        TO.apply_validated(plan, {**OV, **bad} if "hard_cores" not in bad else {**OV, "hard_cores": bad["hard_cores"]})


def test_station_count_and_keys_rejected(plan):
    plan["partition_types"]["mid"]["internal_stations"] = [dict(conn="bus:x", from_um=[10.0, 10.0], to_um=[100.0, 10.0],
                                                                regs_um=[[40.0, 10.0], [70.0, 10.0]])]
    for e, match in (({"regs_um": [[40.0, 10.0]]}, "shape"), ({"to_um": [1.0, 1.0]}, "rejected"),
                     ({"conn": "bus:y", "regs_um": [[1.0, 1.0], [2.0, 2.0]]}, "conn")):
        with pytest.raises(TO.OverlayError, match=match):
            TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "internal_stations": {"0": e}})
    new = TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid",
                                  "internal_stations": {"0": {"regs_um": [[50.0, 12.0], [80.0, 12.0]]}}})
    assert new["partition_types"]["mid"]["internal_stations"][0]["regs_um"] == [[50.0, 12.0], [80.0, 12.0]]


def test_diff_of_plans_roundtrips_and_rejects_ports_outline_lanes_latency(plan):
    new = TO.apply_overlay(plan, OV)
    ov = TO.overlay_from_plans(plan, new, "mid")
    assert ov["hard_cores"] == {"u_hc": {"origin_um": B, "orient": "MX"}} and TO.apply_overlay(plan, ov) == new
    for edit, match in ((lambda r: r["ports"][0].update(width=r["ports"][0]["width"] + 1), "ports"),
                        (lambda r: r["lanes"][0].update(ports=r["lanes"][0]["ports"][:-1]), "lanes"),
                        (lambda r: r["partition_types"]["mid"].update(outline_um=[800.0, 800.0]), "outline"),
                        (lambda r: r["latency"].update(x=1), "latency"),
                        (lambda r: r["partition_types"]["sink"]["contents"][0].update(origin_um=[1.0, 1.0]), "contents"),
                        (lambda r: r["partition_types"]["mid"]["hard_cores"][0].update(outline_um=[30.0, 10.0]), "hard_cores")):
        bad = copy.deepcopy(new)
        edit(bad)
        with pytest.raises(TO.OverlayError, match=match):
            TO.overlay_from_plans(plan, bad, "mid")


def test_validation_is_scoped_to_the_type(plan, tmp_path):
    """A broken OTHER type neither stops this type's overlay nor its kit; a broken SELECTED type does."""
    plan["partition_types"]["sink"]["contents"].append(copy.deepcopy(plan["partition_types"]["sink"]["contents"][0]))
    assert any("sink" in e for e in S.validate(plan))
    b = kit(plan, tmp_path / "ok", type_overlay=OV)
    assert "mid/macro_place.tcl" in b
    bad = copy.deepcopy(plan)
    bad["partition_types"]["mid"]["contents"].append(copy.deepcopy(bad["partition_types"]["mid"]["contents"][0]))
    with pytest.raises(GR.GenError, match="duplicate content"):
        GP.write_phys(bad, tmp_path / "bad", trial=True, skip_ir=True, rc_cal=False, types=["mid"], type_overlay=OV)


def test_rtl_projection_change_rejected(plan, monkeypatch):
    calls = []
    monkeypatch.setattr(TO, "rtl_projection", lambda raw, tn, pp=None: (calls.append(1), {"reset_gate_taps": {"u_hc": "t%d" % len(calls)}})[1])
    with pytest.raises(TO.OverlayError, match="RTL inputs change"):
        TO.apply_validated(plan, OV)


def test_collector_reach_and_seam_hop_on_the_type(plan, monkeypatch):
    import collector_reach as CR
    # the finding exists only on the overlaid plan (u_hc moved to B): new, rejected
    monkeypatch.setattr(CR, "type_findings", lambda tn, t, reach=CR.REACH_UM: [dict(
        type=tn, kind="edge", src="rst_n_t3", dst="rst_n_t1", hop_um=410.0)] if t["hard_cores"][0]["origin_um"] == B else [])
    with pytest.raises(TO.OverlayError, match="collector_reach"):
        TO.apply_validated(plan, OV)
    monkeypatch.undo()
    base_rows = TO.seam_rows(plan, "mid")
    worse = {k: dict(r, over=True, hop_um=r["hop_um"] + 500) for k, r in base_rows.items()}
    calls = []
    monkeypatch.setattr(TO, "seam_rows", lambda raw, tn, pp=None: base_rows if not calls.append(1) and len(calls) == 1 else worse)
    if base_rows:
        with pytest.raises(TO.OverlayError, match="seam_hop"):
            TO.apply_validated(plan, OV)


# BASE-RELATIVE-1215 (KV-PV5N): a real collector tree on `mid` (outline 864 x 864, limit 405).  One relay rst_n_t1 under the
# root at (432, 432); source src_a at (100, SRC_Y) reports to rst_n_t1.  With the relay at R0 = (100, 432) the source hop
# is 432 - SRC_Y and the edge t1 -> root is 332.
R0 = [100.0, 432.0]
RELAY = "clock.landing_contract.collector_tree.relays.0.xy"


def _collector(plan, src_y):
    plan["partition_types"]["mid"]["clock"]["landing_contract"] = {
        "collector_tree": {"root": [432.0, 432.0], "relays": [{"q": "rst_n_t1", "d": "rst_root_n", "xy": list(R0)}]},
        "collector_local_sources": [{"name": "src_a", "node": "rst_n_t1", "xy_um": [100.0, src_y]}]}
    return plan


def _move_relay(xy):
    return {"format": TO.FORMAT, "type": "mid", "type_positions": {RELAY: xy}}


def test_collector_reach_inherited_from_plan_passes_and_is_reported(plan, capsys):
    """(a) the bound plan already has the over-reach source hop (432 um > 405): an identical overlay passes, loudly"""
    _collector(plan, 0.0)
    import collector_reach as CR
    assert [r["hop_um"] for r in CR.type_findings("mid", plan["partition_types"]["mid"])] == [432.0]
    _new, rec = TO.apply_validated(plan, _move_relay(R0))
    assert rec["inherited_findings"] == [{"check": "collector_reach", "finding": "source src_a->rst_n_t1 432.000um exceeds 405",
                                          "base": "source src_a->rst_n_t1 432.000um exceeds 405"}]
    assert "collector_reach INHERITED from plan, not introduced by this overlay" in capsys.readouterr().err
    assert "collector_reach" in rec["checks"] and rec["checks_inherited"] == {"collector_reach": 1}
    # a better (still over) hop is inherited too, with the bound plan's value in the report
    _new, rec = TO.apply_validated(plan, _move_relay([100.0, 420.0]))
    assert [(x["finding"], x["base"]) for x in rec["inherited_findings"]] == [
        ("source src_a->rst_n_t1 420.000um exceeds 405", "source src_a->rst_n_t1 432.000um exceeds 405")]


def test_collector_reach_worse_than_plan_is_rejected(plan):
    """(b) the overlay lengthens the pre-existing over-reach hop (432 -> 452 um): rejected, by any amount"""
    _collector(plan, 0.0)
    with pytest.raises(TO.OverlayError, match=r"source src_a->rst_n_t1 452\.000um exceeds 405 \(worse than the bound plan's 432\.000um\)"):
        TO.apply_validated(plan, _move_relay([80.0, 432.0]))
    with pytest.raises(TO.OverlayError, match=r"432\.010um exceeds 405 \(worse"):
        TO.apply_validated(plan, _move_relay([99.99, 432.0]))


def test_collector_reach_new_violation_is_rejected_even_with_inherited_ones(plan):
    """(c) the plan's pre-existing hop gets better, but the overlay adds a NEW over-reach edge t1 -> root (464 um)"""
    _collector(plan, 0.0)
    with pytest.raises(TO.OverlayError) as ei:
        TO.apply_validated(plan, _move_relay([100.0, 300.0]))
    assert ei.value.errors == ["collector_reach: edge rst_n_t1->rst_root_n 464.000um exceeds 405 [new]"]


def test_collector_reach_clean_plan_unchanged(plan):
    """(d) clean plan: a legal move passes with the same receipt keys as before; an over-reach move fails as before"""
    _collector(plan, 400.0)
    import collector_reach as CR
    assert CR.type_findings("mid", plan["partition_types"]["mid"]) == []
    _new, rec = TO.apply_validated(plan, _move_relay([108.64, 432.0]))
    assert "inherited_findings" not in rec and "collector_reach" in rec["checks"]
    assert set(rec) == {"format", "type", "base_plan_sha256", "overlaid_plan_sha256", "changed", "checks",
                        "skipped_checks", "g0_metric_drift"}
    with pytest.raises(TO.OverlayError, match=r"collector_reach: edge rst_n_t1->rst_root_n 764\.000um exceeds 405 \[new\]"):
        TO.apply_validated(plan, _move_relay([100.0, 0.0]))


def test_schema_errors_stay_absolute(plan):
    """schema is NOT base-relative: a structural error stops S.validate before its semantic checks, so inheriting it would
    hide them, and gen re-validates the overlaid plan anyway.  A pre-existing error still rejects (untagged); a new one is [new]"""
    mid = plan["partition_types"]["mid"]
    mid["contents"].append(copy.deepcopy(mid["contents"][0]))
    with pytest.raises(TO.OverlayError) as ei:
        TO.apply_validated(plan, OV)
    assert any("duplicate content" in e and not e.endswith("[new]") for e in ei.value.errors)
    new = TO.apply_overlay(plan, {**OV, "place_regions": [{"name": "x", "inst_re": "a", "kind": "hard"}]})
    errs = TO.validate_overlay(plan, new, "mid")
    assert any(e.startswith("schema: ") and e.endswith(" [new]") for e in errs)


def test_collector_reach_children_are_matched_per_child_not_by_size(plan):
    """collector_children carry no name (src "?"): a child that newly over-reaches must not inherit ANOTHER child's
    pre-existing, longer finding.  Child A at 500 um (over), child B at 300 um (under) on rst_n_t1; the overlay swaps
    them (A 320, B 480): B is new and rejected although 480 < 500."""
    # root (100, 350); relay rst_n_t1 at R0 = (100, 432), edge 82 um; child A pin 500 um below it, child B 300 um above
    plan["partition_types"]["mid"]["clock"]["landing_contract"] = {
        "collector_tree": {"root": [100.0, 350.0], "relays": [{"q": "rst_n_t1", "d": "rst_root_n", "xy": list(R0)}]},
        "collector_children": [{"index": 0, "node": "rst_n_t1", "status_pins_xy_um": [[100.0, -68.0]]},
                               {"index": 1, "node": "rst_n_t1", "status_pins_xy_um": [[100.0, 732.0]]}]}
    import collector_reach as CR
    assert [(r["src"], r["sid"], r["hop_um"]) for r in CR.type_findings("mid", plan["partition_types"]["mid"])] == [
        ("?", "child[0]", 500.0)]
    # relay to (100, 252): edge 98, child A 320 (fixed), child B 480 (new)
    with pytest.raises(TO.OverlayError) as ei:
        TO.apply_validated(plan, _move_relay([100.0, 252.0]))
    assert ei.value.errors == ["collector_reach: source ?->rst_n_t1 480.000um exceeds 405 [new]"]


def test_collector_reach_without_sid_falls_back_to_absolute(plan, monkeypatch, capsys):
    """an older collector_reach.py (findings without sid) cannot tell children apart: absolute check, with a WARN"""
    _collector(plan, 0.0)
    import collector_reach as CR
    real = CR.type_findings
    monkeypatch.setattr(CR, "type_findings", lambda tn, t, reach=CR.REACH_UM: [
        {k: v for k, v in r.items() if k != "sid"} for r in real(tn, t, reach)])
    with pytest.raises(TO.OverlayError, match=r"432\.000um exceeds 405 \[new\]"):
        TO.apply_validated(plan, _move_relay(R0))
    assert "carry no sid" in capsys.readouterr().err


def test_base_relative_pairs_by_key_count_and_metric():
    k, m = (lambda f: f[0]), (lambda f: f[1])
    rej, inh = TO.base_relative([("a", 5.0), ("a", 3.0)], [("a", 5.0), ("a", 3.0)], k, m)
    assert rej == [] and len(inh) == 2
    rej, inh = TO.base_relative([("a", 5.0), ("a", 3.0)], [("a", 4.0), ("a", 4.0)], k, m)     # second pair worse
    assert rej == [(("a", 4.0), ("a", 3.0))] and inh == [(("a", 4.0), ("a", 5.0))]
    rej, _ = TO.base_relative([("a", 5.0)], [("a", 1.0), ("a", 1.0), ("b", 0.0)], k, m)       # count and key new
    assert sorted(rej) == [(("a", 1.0), None), (("b", 0.0), None)]


def test_scope_errors_typed_drops_other_types_rows_the_old_scope_kept(plan):
    parts = {p["name"]: p["type"] for p in plan["partitions"]}
    pn_sink = next(n for n, t in parts.items() if t == "sink")
    pn_mid = next(n for n, t in parts.items() if t == "mid")
    errs = ["partition type sink: id_strap x declared twice", "type sink slot s0: bad", "type sink: y",
            f"partition {pn_sink}: id_straps [] != type", f"partition {pn_mid}: id_straps [] != type",
            "partition type mid: z", "$.partition_types.sink.outline_um: bad", "die channel c: needs rect_um"]
    assert S.scope_errors(errs, ["mid"]) == [e for e in errs if e != "type sink: y"]
    assert S.scope_errors_typed(errs, ["mid"], plan) == [errs[4], errs[5], errs[7]]
    assert S.scope_errors_typed(errs, None, plan) == errs


def test_type_positions_apply_roundtrip_and_reject(plan):
    t = plan["partition_types"]["mid"]
    assert t["clock"]["tap_um"] == [432.0, 432.0]
    new = TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid",
                                  "type_positions": {"clock.tap_um": [400.0, 440.0]}})
    assert new["partition_types"]["mid"]["clock"]["tap_um"] == [400.0, 440.0] and t["clock"]["tap_um"] == [432.0, 432.0]
    ov = TO.overlay_from_plans(plan, new, "mid")
    assert ov["type_positions"] == {"clock.tap_um": [400.0, 440.0]} and TO.apply_overlay(plan, ov) == new
    for key, val, match in (("clock.period_ps", [1.0, 2.0], "rejected"),            # not a site key
                            ("clock.tap_um", [1.0], "shape"),
                            ("clock.tap_um", [5000.0, 1.0], "outside the type outline"),
                            ("clock.taps.9.xy", [1.0, 1.0], "no such site"),          # adding a site is a plan event
                            ("clock.tap_um", ["a", "b"], "expected")):
        with pytest.raises(TO.OverlayError, match=match):
            TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "type_positions": {key: val}})


def test_type_positions_note_ignored_and_other_type_rejected(plan):
    new = copy.deepcopy(plan)
    new["note"] = "x"
    new["partition_types"]["mid"]["clock"]["tap_um"] = [400.0, 440.0]
    assert TO.overlay_from_plans(plan, new, "mid")["type_positions"]
    other = copy.deepcopy(new)
    other["partition_types"]["sink"]["clock"]["tap_um"] = [1.0, 1.0]
    with pytest.raises(TO.OverlayError, match="clock"):
        TO.overlay_from_plans(plan, other, "mid")


def test_type_positions_that_change_the_reset_tree_are_rejected(plan, monkeypatch):
    """EQ guard also covers site coordinates: a projection that differs (reset relay names follow the tap) rejects."""
    seen = []
    monkeypatch.setattr(TO, "rtl_projection", lambda raw, tn, pp=None: {"reset_tree": raw["partition_types"][tn]["reset"].get("tap_um")})
    plan["partition_types"]["mid"]["reset"] = {"tap_um": [432.0, 432.0]}
    ov = {"format": TO.FORMAT, "type": "mid", "type_positions": {"reset.tap_um": [400.0, 400.0]}}
    with pytest.raises(TO.OverlayError, match="RTL inputs change"):
        TO.apply_validated(plan, ov)


def test_type_positions_kit_changes_only_clock_files(plan, tmp_path):
    a = kit(plan, tmp_path / "a")
    b = kit(plan, tmp_path / "b", type_overlay={"format": TO.FORMAT, "type": "mid",
                                               "type_positions": {"clock.tap_um": [432.0, 440.64]}})
    assert set(b) - set(a) == {"mid/type_overlay.json"}
    assert all(k.startswith("mid/") for k in a if a[k] != b[k])


def test_ft_slots_regs_um_positions_roundtrip_and_shape_guard(plan, tmp_path):
    t = plan["partition_types"]["mid"]
    slot = t["ft_slots"][0]
    slot["regs_um"] = [[100.0, 100.0], [200.0, 100.0], [300.0, 100.0]]      # slot fx: stations 3
    regs = slot["regs_um"]
    moved = [[x + 8.64, y] for x, y in regs]
    new = TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "type_positions": {"ft_slots.0.regs_um": moved}})
    assert new["partition_types"]["mid"]["ft_slots"][0]["regs_um"] == moved and slot["regs_um"] == regs
    new["partition_types"]["mid"]["ft_slots"][0]["note"] = "moved"               # a row note rides along, ignored
    ov = TO.overlay_from_plans(plan, new, "mid")
    assert ov["type_positions"] == {"ft_slots.0.regs_um": moved} and "ft_slots" not in ov
    with pytest.raises(TO.OverlayError, match="shape"):                        # station count is latency: plan event
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "type_positions": {"ft_slots.0.regs_um": moved[:-1]}})
    with pytest.raises(TO.OverlayError, match="rejected"):                     # other slot keys are not positions
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "type_positions": {"ft_slots.0.stations": [1, 1]}})
    # the kit follows: only the type's own files change
    a = kit(plan, tmp_path / "a")
    b = kit(plan, tmp_path / "b",
            type_overlay={"format": TO.FORMAT, "type": "mid", "type_positions": {"ft_slots.0.regs_um": moved}})
    assert set(b) - set(a) == {"mid/type_overlay.json"} and all(k.startswith("mid/") for k in a if a[k] != b[k])



def test_ft_slots_bit_sites_um_positions_roundtrip_and_shape_guard(plan):
    """S81-GEOM-OPUS 11-18: a core move re-sites ft registers AND their bit sites (core_place --ft-resite); both are
    positions of the same slot with the same shape, so the overlay carries them; a changed bit count stays a plan event"""
    slot = plan["partition_types"]["mid"]["ft_slots"][0]
    slot["regs_um"] = [[100.0, 100.0], [200.0, 100.0]]
    slot["bit_sites_um"] = [[[100.0, 104.32], [100.0, 108.64]], [[200.0, 104.32], [200.0, 108.64]]]
    moved = [[[x + 8.64, y] for x, y in run] for run in slot["bit_sites_um"]]
    new = TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "type_positions": {"ft_slots.0.bit_sites_um": moved}})
    assert new["partition_types"]["mid"]["ft_slots"][0]["bit_sites_um"] == moved
    ov = TO.overlay_from_plans(plan, new, "mid")
    assert ov["type_positions"] == {"ft_slots.0.bit_sites_um": moved} and "ft_slots" not in ov
    with pytest.raises(TO.OverlayError, match="shape"):
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid",
                                "type_positions": {"ft_slots.0.bit_sites_um": [moved[0], moved[1][:1]]}})

def test_missing_check_modules_warn_and_are_recorded(plan, monkeypatch, capsys):
    import builtins
    real = builtins.__import__

    def deny(name, *a, **k):
        if name in ("collector_reach", "seam_hop"):
            raise ImportError(name)
        return real(name, *a, **k)
    monkeypatch.setattr(builtins, "__import__", deny)
    _new, rec = TO.apply_validated(plan, OV)
    monkeypatch.undo()
    assert [x["check"] for x in rec["skipped_checks"] if x["check"] != "bind_owned"] == ["collector_reach", "seam_hop"]
    assert "collector_reach" not in rec["checks"] and "seam_hop" not in rec["checks"] and "rtl_projection" in rec["checks"]
    err = capsys.readouterr().err
    assert "WARN skipped check collector_reach" in err and "WARN skipped check seam_hop" in err
    _new, rec = TO.apply_validated(plan, OV)
    assert [x["check"] for x in rec["skipped_checks"]] == ["bind_owned"] and "seam_hop" in rec["checks"]


# PLACE-GROUP (FABLE-FIX-CONE-SCATTER 11-22): place_regions rides in the overlay (kit-only key, no rebind)
PR = [{"name": "ctr", "inst_re": r"u_c\.count_r", "kind": "soft", "radius_um": 20, "util": 0.5}]


def test_place_regions_overlay_roundtrip_and_kit_gets_only_the_region_files(plan, tmp_path):
    ov = {"format": TO.FORMAT, "type": "mid", "place_regions": PR}
    new = TO.apply_overlay(plan, ov)
    assert new["partition_types"]["mid"]["place_regions"] == PR and "place_regions" not in plan["partition_types"]["mid"]
    back = TO.overlay_from_plans(plan, new, "mid")
    assert back["place_regions"] == PR and TO.apply_overlay(plan, back) == new
    assert TO.apply_overlay(new, {"format": TO.FORMAT, "type": "mid", "place_regions": []}) == plan
    a, b = kit(plan, tmp_path / "a"), kit(plan, tmp_path / "b", type_overlay=ov)
    added = set(b) - set(a)
    assert {"mid/place_regions_data.tcl", "mid/place_regions.tcl", "mid/place_regions_release.tcl", "mid/type_overlay.json"} <= added
    assert b"ctr" in b["mid/place_regions_data.tcl"] and b" soft {} 20}" in b["mid/place_regions_data.tcl"]
    assert json.loads(b["mid/type_overlay.json"])["changed"] == {"place_regions": ["ctr"]}


def test_place_regions_overlay_bad_rows_rejected(plan):
    with pytest.raises(TO.OverlayError, match="place_regions"):
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "place_regions": {"x": 1}})
    new = TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "place_regions": [{"name": "x", "inst_re": "a", "kind": "hard"}]})
    assert TO.validate_overlay(plan, new, "mid")                  # schema (type-scoped) refuses kind hard


V1N = ("type kv3_pv_v1n core {c} port {p}: 32 pins on face N face away from its partner(s) station i_vport_E_N_vo, station "
       "i_vport_E_N_vo_d1: mean cos {cos}, 32 pins on the far side (re-pin to face E)")


def test_g0_metric_drift_is_not_new_v1nsite():
    """KV-OWN-PV V1NSITE (A5t6 kv3_pv_v1n): 5 pre-existing core_faces ERRORs re-print with a slightly better cos"""
    rows = [("pvg0_p3", "s0__pe2", "-0.20", "-0.19"), ("pvg0_p3", "s1__pe2", "-0.20", "-0.19"),
            ("pvg1_p3", "s0__pe2", "-0.34", "-0.33"), ("pvg1_p3", "s1__pe2", "-0.34", "-0.33"),
            ("pvg2_p3", "s0__pe2", "-0.66", "-0.64")]
    old = {("core_faces", V1N.format(c=c, p=p, cos=a)) for c, p, a, _ in rows}
    new = {("core_faces", V1N.format(c=c, p=p, cos=b)) for c, p, _, b in rows}
    nw, dr = TO.g0_new(old, new)
    assert nw == [] and len(dr) == 5


def test_g0_worse_metric_new_key_and_count_are_new():
    old = {("core_faces", V1N.format(c="pvg1_p3", p="s0__pe2", cos="-0.34"))}
    worse = {("core_faces", V1N.format(c="pvg1_p3", p="s0__pe2", cos="-0.45"))}
    nw, _ = TO.g0_new(old, worse)
    assert len(nw) == 1 and nw[0][2] is not None
    other = {("core_faces", V1N.format(c="pvg3_p3", p="s0__pe2", cos="-0.34"))}
    assert TO.g0_new(old, old | other)[0][0][2] is None              # new core/port key
    hop = {("geometry", "type t lane l3: hop 410.0 um over 405 um")}
    assert TO.g0_new(hop, {("geometry", "type t lane l3: hop 410.5 um over 405 um")})[0] == []
    assert len(TO.g0_new(hop, {("geometry", "type t lane l3: hop 440.0 um over 405 um")})[0]) == 1
    assert TO.g0_key("rs_n_hi_p[8] at 12 um")[0] == "rs_n_hi_p[8] at <um> um"


@pytest.fixture
def authored_ft_plan(plan):
    plan["budgets"][TO.FT_GROUP_TABLE] = {"mid": "u_bound.u_ft_dd_wo_dd_i_o_0"}
    plan["budgets"][TO.FT_SITE_TABLE] = {"mid": [[9, 86.4, 86.4], [4, 90.0, 90.0]]}
    return plan


def test_ft_polarity_coordinate_overlay_reuses_group_and_bit_order(authored_ft_plan):
    base = authored_ft_plan
    new = copy.deepcopy(base)
    new["budgets"][TO.FT_SITE_TABLE]["mid"][1][1] = 92.0
    overlay = TO.overlay_from_plans(base, new, "mid")
    assert overlay["ft_polarity_sites"] == {
        "group": "u_bound.u_ft_dd_wo_dd_i_o_0", "sites": [[4, 92.0, 90.0]],
    }
    result, receipt = TO.apply_validated(base, overlay)
    assert result == new
    assert receipt["changed"] == {"ft_polarity_sites": [4]}
    assert base["budgets"][TO.FT_SITE_TABLE]["mid"][1] == [4, 90.0, 90.0]


@pytest.mark.parametrize("change, match", [
    ({"group": "u_ft_other_s0"}, "group does not match"),
    ({"sites": [[5, 92.0, 90.0]]}, "absent from the bound plan"),
    ({"sites": [[4, 92.0, 90.0], [4, 93.0, 90.0]]}, "duplicate bit"),
    ({"sites": [[4, -1, 90.0]]}, "outside the type outline"),
    ({"sites": [[4, True, 90.0]]}, "expected"),
    ({"sites": [[4, float("inf"), 90.0]]}, "expected"),
    ({"type": "other"}, "expected only group and sites"),
])
def test_ft_polarity_overlay_refuses_group_bit_and_coordinate_mutants(authored_ft_plan, change, match):
    base = authored_ft_plan
    overlay = {"format": TO.FORMAT, "type": "mid", "base_plan_sha256": TO.plan_sha(base),
               "ft_polarity_sites": {"group": "u_bound.u_ft_dd_wo_dd_i_o_0",
                                     "sites": [[4, 92.0, 90.0]], **change}}
    with pytest.raises(TO.OverlayError, match=match):
        TO.apply_overlay(base, overlay)


def test_ft_polarity_overlay_requires_digest_and_rejects_selector_reordering(authored_ft_plan):
    base = authored_ft_plan
    new = copy.deepcopy(base)
    new["budgets"][TO.FT_SITE_TABLE]["mid"][1][1] = 92.0
    overlay = TO.overlay_from_plans(base, new, "mid")
    overlay.pop("base_plan_sha256")
    with pytest.raises(TO.OverlayError, match="exact base_plan_sha256"):
        TO.apply_overlay(base, overlay)
    new["budgets"][TO.FT_SITE_TABLE]["mid"].reverse()
    with pytest.raises(TO.OverlayError, match="not a positions-only"):
        TO.overlay_from_plans(base, new, "mid")


def test_ft_polarity_overlay_rejects_other_type_budget_and_bad_direct_delta(authored_ft_plan):
    base = authored_ft_plan
    new = copy.deepcopy(base)
    new["budgets"][TO.FT_SITE_TABLE]["src"] = [[4, 92.0, 90.0]]
    with pytest.raises(TO.OverlayError, match="not a positions-only"):
        TO.overlay_from_plans(base, new, "mid")
    del new["budgets"][TO.FT_SITE_TABLE]["src"]
    new["budgets"][TO.FT_SITE_TABLE]["mid"][1][2] = 1e12
    assert "outside the type outline" in TO.validate_overlay(base, new, "mid")[0]


def test_reuse_checked_overlay_in_same_kit_wave_launch(plan, tmp_path, monkeypatch):
    base = tmp_path / "base.json"
    overlay = tmp_path / "overlay.json"
    prepared = tmp_path / "plan_overlaid.json"
    receipt = tmp_path / "type_overlay_prepared.json"
    base.write_text(json.dumps(plan))
    overlay.write_text(json.dumps(OV))
    monkeypatch.setenv("OT_KIT_WAVE", "1")

    assert TO.main(["apply", str(base), str(overlay), "--out", str(prepared),
                    "--prepared-receipt", str(receipt)]) == 0
    ordinary = kit(plan, tmp_path / "direct", type_overlay=overlay, plan_path=base)
    checked = TO.read_prepared(plan, OV, base, overlay, receipt, tmp_path)
    assert checked is not None
    assert checked[1] == json.loads(ordinary["mid/type_overlay.json"])

    def unexpected(*args, **kwargs):
        pytest.fail("gen repeated exact prepared validation")

    monkeypatch.setattr(TO, "apply_validated", unexpected)
    reused = kit(plan, tmp_path / "gen", type_overlay=overlay, plan_path=base,
                 prepared_type_overlay=receipt)
    assert reused == ordinary

    with monkeypatch.context() as env:
        env.delenv("OT_KIT_WAVE")
        assert TO.read_prepared(plan, OV, base, overlay, receipt, tmp_path) is None
    with monkeypatch.context() as other:
        other.setenv("OT_RESET_HOP_CAP_UM", "1234")
        assert TO.read_prepared(plan, OV, base, overlay, receipt, tmp_path) is None
    with monkeypatch.context() as other:
        other.setattr(TO, "_PREPARED_TOOLS", TO._PREPARED_TOOLS + ("seam_hop.py",))
        assert TO.read_prepared(plan, OV, base, overlay, receipt, tmp_path) is None
    other_plan = tmp_path / "same_content_other_file.json"
    other_plan.write_bytes(base.read_bytes())
    assert TO.read_prepared(plan, OV, other_plan, overlay, receipt, tmp_path) is None
    assert TO.read_prepared(plan, {**OV, "type": "src"}, base, overlay, receipt, tmp_path) is None
    overlay.write_text(json.dumps(OV) + "\n")
    assert TO.read_prepared(plan, OV, base, overlay, receipt, tmp_path) is None


def test_fixed_regions_overlay_only_changes_place_inputs(plan, tmp_path):
    fixed = [{"name": "one", "kind": "fixed", "box_um": [15, 15, 20, 20],
              "fixed_sites": [{"instance": "u_c/q[0]", "master": "DFF", "reserve_rect_um": [16, 16, 18.16, 16.27]}]}]
    ov = {"format": TO.FORMAT, "type": "mid", "base_plan_sha256": TO.plan_sha(plan), "place_regions": fixed}
    original = kit(plan, tmp_path / "original")
    candidate = kit(plan, tmp_path / "candidate", type_overlay=ov)

    assert set(candidate) - set(original) == {
        "mid/place_fixed_sites_data.tcl", "mid/place_fixed_sites.tcl", "mid/type_overlay.json",
    }
    changes = {name for name in original if original[name] != candidate[name]}
    assert changes == {"mid/face_flops.tcl", "mid/face_flops_release.tcl"}
    assert b"{u_c/q[0]} {DFF}" in candidate["mid/place_fixed_sites_data.tcl"]


def test_relay_sites_move_existing_seats_only(plan):
    plan["partition_types"]["mid"]["relay_sites"] = {"u_a.r[0]": [1.0, 2.0], "u_a.r[1]": [3.0, 4.0]}
    ov = {"format": TO.FORMAT, "type": "mid", "relay_sites": {"u_a.r[1]": [5.0, 6.0]}}
    new = TO.apply_overlay(plan, ov)
    assert new["partition_types"]["mid"]["relay_sites"] == {"u_a.r[0]": [1.0, 2.0], "u_a.r[1]": [5.0, 6.0]}
    assert plan["partition_types"]["mid"]["relay_sites"]["u_a.r[1]"] == [3.0, 4.0]
    assert TO.overlay_from_plans(plan, new, "mid")["relay_sites"] == ov["relay_sites"]
    assert not [e for e in TO.validate_overlay(plan, new, "mid") if "allowlist" in e]
    for bad, match in (({"u_new": [1.0, 1.0]}, "no such seat"), ({"u_a.r[0]": [1e9, 1.0]}, "outside the type outline")):
        with pytest.raises(TO.OverlayError, match=match):
            TO.apply_overlay(plan, dict(ov, relay_sites=bad))


# PG-HALO-OVERLAY 12-16: hard_cores[].pg_halo_um is a gen_phys-only input (pdn.tcl -halo), so it rides in an overlay.
def _halo_ov(v):
    return {"format": TO.FORMAT, "type": "mid", "hard_cores": {"u_hc": {"pg_halo_um": v}}}


def test_pg_halo_overlay_accepted_and_reaches_pdn(plan, tmp_path):
    ov = _halo_ov(1.296)
    new = TO.apply_overlay(plan, ov)
    assert new["partition_types"]["mid"]["hard_cores"][0]["pg_halo_um"] == 1.296
    assert TO.overlay_from_plans(plan, new, "mid")["hard_cores"] == {"u_hc": {"pg_halo_um": 1.296}}
    assert TO.validate_overlay(plan, new, "mid") == []
    a, b = kit(plan, tmp_path / "a"), kit(plan, tmp_path / "b", type_overlay=ov)
    assert "-halo {1.296}" in b["mid/pdn.tcl"].decode() and "-halo {1.296}" not in a["mid/pdn.tcl"].decode()


@pytest.mark.parametrize("v", [-0.1, 10.5, float("nan"), float("inf"), "1.296", True, None, [1.0]])
def test_pg_halo_overlay_bad_value_refused(plan, v):
    with pytest.raises(TO.OverlayError, match="pg_halo_um"):
        TO.apply_overlay(plan, _halo_ov(v))


def test_pg_halo_overlay_unknown_macro_refused(plan):
    ov = {"format": TO.FORMAT, "type": "mid", "hard_cores": {"u_nobody": {"pg_halo_um": 1.0}}}
    with pytest.raises(TO.OverlayError, match="not a hard_cores instance"):
        TO.apply_overlay(plan, ov)


def test_pg_halo_overlay_keeps_other_fields_and_sha_exact(plan):
    with pytest.raises(TO.OverlayError, match="outline_um"):
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid",
                                "hard_cores": {"u_hc": {"pg_halo_um": 1.0, "outline_um": [30.0, 10.0]}}})
    with pytest.raises(TO.OverlayError, match="module"):
        TO.apply_overlay(plan, {"format": TO.FORMAT, "type": "mid", "hard_cores": {"u_hc": {"pg_halo_um": 1.0, "module": "x"}}})
    with pytest.raises(TO.OverlayError, match="another bound plan"):
        TO.apply_overlay(plan, {**_halo_ov(1.0), "base_plan_sha256": "00"})
    new = TO.apply_overlay(plan, _halo_ov(1.0))
    new["partition_types"]["mid"]["hard_cores"][0]["module"] = "other"      # a non-overlay field changed beside the halo
    assert any("outside the allowlist" in e for e in TO.validate_overlay(plan, new, "mid"))


def test_pg_halo_diff_path_guards(plan):
    new = TO.apply_overlay(plan, _halo_ov(1.0))
    bad = copy.deepcopy(new)
    bad["partition_types"]["mid"]["hard_cores"][0]["pg_halo_um"] = 500
    assert any("pg_halo_um" in e and "[0, 10]" in e for e in TO.validate_overlay(plan, bad, "mid"))
    bad = copy.deepcopy(plan)                                 # a hard-core key on a content row stays outside the allowlist
    bad["partition_types"]["sink"]["contents"][0]["pg_halo_um"] = 1.0
    assert any("outside the allowlist" in e for e in TO.validate_overlay(plan, bad, "sink"))
    gone = copy.deepcopy(new)
    del gone["partition_types"]["mid"]["hard_cores"][0]["pg_halo_um"]
    with pytest.raises(TO.OverlayError, match="removed"):
        TO.overlay_from_plans(new, gone, "mid")


# BIND-OWNED-1216: stations the strict bind places (asbuilt.internal_stations_types, OUT bus) are in kit_topology's native
# contract; moving one is a re-bind, not an overlay.  A KIT-owned station (type not selected) still overlays.
def _station_plan(plan, tmp_path, owned):
    plan["partition_types"]["mid"]["internal_stations"] = [dict(conn="bus:cfg_o", from_um=[10.0, 10.0], to_um=[100.0, 10.0],
                                                                regs_um=[[40.0, 10.0], [70.0, 10.0]])]
    ab = tmp_path / "asbuilt.json"
    ab.write_text(json.dumps({"internal_stations_types": ["mid"] if owned else []}))
    return str(ab)


STN_OV = {"format": TO.FORMAT, "type": "mid", "internal_stations": {"0": {"regs_um": [[50.0, 12.0], [80.0, 12.0]]}}}


def test_bind_owned_station_move_needs_rebind(plan, capsys, tmp_path):
    ab = _station_plan(plan, tmp_path, True)
    with pytest.raises(TO.NeedsRebind, match="NEEDS RE-BIND.*internal_stations\\[0\\] conn='bus:cfg_o'"):
        TO.apply_validated(plan, STN_OV, asbuilt=ab)
    p, o = tmp_path / "p.json", tmp_path / "o.json"
    p.write_text(json.dumps(plan))
    o.write_text(json.dumps(STN_OV))
    assert TO.main(["check", str(p), str(o), "--asbuilt", ab]) == 3
    assert "TYPE_OVERLAY NEEDS RE-BIND" in capsys.readouterr().out


def test_kit_owned_station_move_still_overlays(plan, tmp_path):
    ab = _station_plan(plan, tmp_path, False)
    new, rec = TO.apply_validated(plan, STN_OV, asbuilt=ab)
    assert "bind_owned" in rec["checks"] and new["partition_types"]["mid"]["internal_stations"][0]["regs_um"][0] == [50.0, 12.0]


def test_unreadable_explicit_asbuilt_fails_closed(plan, tmp_path):
    _station_plan(plan, tmp_path, True)
    with pytest.raises(TO.OverlayError, match="bind_owned: cannot compute"):
        TO.apply_validated(plan, STN_OV, asbuilt=str(tmp_path / "missing.json"))


def test_no_asbuilt_context_skips_with_warn(plan, tmp_path, capsys):
    """a die without canonical_topology_prepare gets no --asbuilt (kit_wave): kit_topology never runs, so the overlay passes"""
    _station_plan(plan, tmp_path, True)
    new, rec = TO.apply_validated(plan, STN_OV)
    assert "bind_owned" not in rec["checks"] and any(x["check"] == "bind_owned" for x in rec["skipped_checks"])
    assert "skipped check bind_owned" in capsys.readouterr().err


def test_moved_list_names_only_bind_owned_stations(plan, tmp_path):
    ab = _station_plan(plan, tmp_path, True)
    plan["partition_types"]["mid"]["internal_stations"].append(dict(conn="bus:cfg_i", from_um=[10.0, 20.0], to_um=[100.0, 20.0],
                                                                    regs_um=[[40.0, 20.0]]))
    ov = {"format": TO.FORMAT, "type": "mid", "internal_stations": {"0": STN_OV["internal_stations"]["0"],
                                                                    "1": {"regs_um": [[50.0, 20.0]]}}}
    with pytest.raises(TO.NeedsRebind) as ei:
        TO.apply_validated(plan, ov, asbuilt=ab)
    msg = ei.value.errors[0]
    assert "internal_stations[0]" in msg and "internal_stations[1]" not in msg
