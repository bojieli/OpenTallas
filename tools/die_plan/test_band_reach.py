"""BANDREACH 12-16 (KV-PV2NE, COORD): a landing ring band's far hop to its REAL port window, and a stale recorded entry pin."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import band_reach as BR  # noqa: E402
import pre_diff as PD  # noqa: E402

W, H = 2000.0, 1000.0


def _plan(rect, window=(100.0, 200.0), face="S", recorded=None, bits=1056, rects=None, band="i_b"):
    """one type, one bus with a type-local window (so no _fill_* pass is needed), one band"""
    b = dict(rect_um=rect, max_pin_to_band_hop_um=12.5)
    if rects:
        b["rects_um"] = rects
    src = [dict(name=band, pin_xy_um=list(recorded))] if recorded else []
    return dict(partitions=[dict(name="p", type="t")],
                partition_types=dict(t=dict(
                    outline_um=[W, H],
                    buses=[dict(name=band, width=bits, face=face, window_um=list(window))],
                    clock=dict(landing_contract=dict(bands={band: b}, collector_local_sources=src)))))


def _run(tmp_path, plan, name="p.json"):
    f = tmp_path / name
    f.write_text(json.dumps(plan))
    return BR.findings(str(f))


def test_far_hop_is_to_the_far_corner():
    # S-face window 100-200 -> pin (150, 0).  x corners 140/160: max |dx| = 10; y corners 0/30: max |dy| = 30
    assert BR.far_hop([140.0, 0.0, 160.0, 30.0], [150.0, 0.0]) == 40.0
    # the FAR corner, not the near one: a band starting beyond the pin still measures to its far edge
    assert BR.far_hop([500.0, 0.0, 600.0, 10.0], [150.0, 0.0]) == 460.0


def test_a_band_in_reach_has_no_finding(tmp_path):
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0]))
    assert [x for x in out if x.startswith("FAIL")] == []
    assert any(x.startswith("LIST BANDREACH-SUMMARY 1 band(s) measured, 0 over 402.84 um") for x in out)


def test_a_band_over_reach_fails_with_the_type_and_band_as_subject(tmp_path):
    out = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]))                # far hop 460
    fails = [x for x in out if x.startswith("FAIL BANDREACH ")]
    assert len(fails) == 1
    assert PD.subject(fails[0]) == ("BANDREACH", "t/i_b")                  # PRE-DIFF subject: type/band, unique per band
    assert "far hop 460 um" in fails[0] and "> 402.84 um by 57.2" in fails[0] and "1056 bits" in fails[0]
    assert "max_pin_to_band_hop_um 12.5" in fails[0]                       # the under-reporting record, as context


def test_the_hop_is_in_the_text_so_pre_diff_sees_a_worse_hop_as_changed(tmp_path):
    a = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "a.json") if x.startswith("FAIL BANDREACH ")][0]
    b = [x for x in _run(tmp_path, _plan([500.0, 0.0, 700.0, 10.0]), "b.json") if x.startswith("FAIL BANDREACH ")][0]
    assert a != b and PD.subject(a) == PD.subject(b)    # same class + subject, other text -> CHANGED, blocks
    c = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "c.json") if x.startswith("FAIL BANDREACH ")][0]
    assert a == c                                       # an unchanged hop is byte-identical -> INHERITED, never blocks


def test_many_rect_band_takes_the_worst_rect(tmp_path):
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], rects=[[140.0, 0.0, 160.0, 30.0], [500.0, 0.0, 600.0, 10.0]]))
    assert any("far hop 460 um" in x for x in out if x.startswith("FAIL BANDREACH "))


def test_stale_on_face_pin_is_its_own_finding(tmp_path):
    # recorded pin on the S face (y 0) but outside the 100-200 window: stale
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(60.0, 0.0)))
    pin = [x for x in out if x.startswith("FAIL BANDREACH-PIN ")]
    assert len(pin) == 1 and PD.subject(pin[0]) == ("BANDREACH-PIN", "t/i_b")
    assert "outside the port window 100-200" in pin[0]
    assert [x for x in out if x.startswith("FAIL BANDREACH ")] == []        # the hop itself is fine: separate findings


def test_an_in_window_pin_and_an_interior_pin_do_not_fail(tmp_path):
    inside = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(150.0, 0.0)), "in.json")
    assert [x for x in inside if x.startswith("FAIL")] == []
    # interior pins are LEGAL: filtering on stale pins alone under-counted 4 of 17 PV bands (KV-PV-REBUILD)
    interior = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(150.0, 400.0)), "int.json")
    assert [x for x in interior if x.startswith("FAIL")] == []
    assert any("1 interior pin(s)" in x for x in interior)


def test_an_interior_pin_does_not_hide_an_over_reach_band(tmp_path):
    out = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], recorded=(150.0, 400.0)))
    assert any(x.startswith("FAIL BANDREACH t/i_b") for x in out)
    assert [x for x in out if x.startswith("FAIL BANDREACH-PIN ")] == []


def test_pin_class_on_each_face():
    assert BR.pin_class(None, "S", (W, H), (100.0, 200.0)) == "none"
    assert BR.pin_class([150.0, 0.0], "S", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([60.0, 0.0], "S", (W, H), (100.0, 200.0)) == "onface_STALE"
    assert BR.pin_class([150.0, H], "N", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([0.0, 150.0], "W", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([W, 150.0], "E", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([W, 650.0], "E", (W, H), (100.0, 200.0)) == "onface_STALE"
    assert BR.pin_class([500.0, 400.0], "S", (W, H), (100.0, 200.0)) == "interior"


def test_monitor_bands_and_rectless_bands_are_skipped(tmp_path):
    p = _plan([500.0, 0.0, 600.0, 10.0], band="monitor_0")
    assert [x for x in _run(tmp_path, p, "m.json") if x.startswith("FAIL")] == []
    p2 = _plan([500.0, 0.0, 600.0, 10.0])
    p2["partition_types"]["t"]["clock"]["landing_contract"]["bands"]["i_b"].pop("rect_um")
    assert [x for x in _run(tmp_path, p2, "r.json") if x.startswith("FAIL")] == []


def test_unused_types_are_skipped_unless_all_types(tmp_path):
    p = _plan([500.0, 0.0, 600.0, 10.0])
    p["partitions"] = [dict(name="p", type="other")]
    f = tmp_path / "u.json"
    f.write_text(json.dumps(p))
    assert [x for x in BR.findings(str(f)) if x.startswith("FAIL")] == []
    assert any(x.startswith("FAIL BANDREACH t/i_b") for x in BR.findings(str(f), all_types=True))


def test_the_plan_file_is_not_mutated(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_plan([500.0, 0.0, 600.0, 10.0])))
    before = f.read_bytes()
    BR.findings(str(f))
    assert f.read_bytes() == before


def test_gate_wiring_registers_the_class_and_blocks():
    import gate_policy as GP
    import plan_gate_pre as PGP
    assert "BANDREACH" in PGP.CLASSES
    assert GP.token_class("BANDREACH") is None          # not report-only: it BLOCKS
    assert GP.token_class("BANDREACH-PIN") is None      # the sub-token belongs to the same blocking class
    assert GP.demote(["FAIL BANDREACH t/i_b: x"]) == ["FAIL BANDREACH t/i_b: x"]


def test_pre_diff_inherits_a_base_hop_and_blocks_a_worse_one(tmp_path):
    """the load-bearing claim: C5 itself carries 213 over-reach bands, so a lane building on it must inherit them"""
    base = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "base.json") if x.startswith("FAIL")]
    same = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "row_same.json") if x.startswith("FAIL")]
    worse = [x for x in _run(tmp_path, _plan([500.0, 0.0, 700.0, 10.0]), "row_worse.json") if x.startswith("FAIL")]
    fresh = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], band="i_c"), "row_new.json") if x.startswith("FAIL")]
    d = PD.diff(same, base)
    assert d["inherited"] and not d["new"] and not d["changed"]        # unchanged: listed, never a failure
    d2 = PD.diff(worse, base)
    assert d2["changed"] and not d2["inherited"]                       # a grown hop blocks
    d3 = PD.diff(fresh, base)
    assert d3["new"] and not d3["inherited"]                           # a band the base does not have blocks
