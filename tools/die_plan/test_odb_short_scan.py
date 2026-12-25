"""ECO-SHORT 12-05: odb_short_scan (database-geometry short scan) and the FIXED-net detailed_route guard.

Negative control = the sle_hc0 pvcaa93304 c72dabec9742 case in small: a frozen (FIXED) clock leaf wire on an M2 track and a
data net's pin-access via enclosure / stub on the same track.  The router reported "violations = 0" for it; the scan must not."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import odb_short_scan as O  # noqa: E402

TECH = """
LAYER M1
  TYPE ROUTING ;
  WIDTH 0.018 ;
END M1
LAYER V1
  TYPE CUT ;
END V1
LAYER M2
  TYPE ROUTING ;
  WIDTH 0.018 ;
END M2
LAYER V2
  TYPE CUT ;
END V2
LAYER M3
  TYPE ROUTING ;
  WIDTH 0.018 ;
END M3
VIA VIA12 Default
  LAYER M1 ;
 RECT -0.009 -0.011 0.009 0.011 ;
  LAYER M2 ;
 RECT -0.014 -0.009 0.014 0.009 ;
  LAYER V1 ;
 RECT -0.009 -0.009 0.009 0.009 ;
END VIA12
VIA VIA23 Default
  LAYER M2 ;
 RECT -0.014 -0.009 0.014 0.009 ;
  LAYER M3 ;
 RECT -0.009 -0.014 0.009 0.014 ;
  LAYER V2 ;
 RECT -0.009 -0.009 0.009 0.009 ;
END VIA23
"""

# the real coordinates of the first c72dabec9742 pair (clknet_leaf_16_clk_t127 / net107931, M2 y = 11.385 um)
DEF = """VERSION 5.8 ;
DESIGN ctl ;
UNITS DISTANCE MICRONS 1000 ;
VIAS 1 ;
    - VIA23_1_3_36_36 + RECT M2 ( -50 -9 ) ( 50 9 ) + RECT M3 ( -45 -14 ) ( 45 14 ) + RECT V2 ( -9 -9 ) ( 9 9 ) ;
END VIAS
NONDEFAULTRULES 1 ;
    - CTS_NDR_0
      + LAYER M2 WIDTH 18 SPACING 36
    ;
END NONDEFAULTRULES
SPECIALNETS 1 ;
    - VDD ( PIN VDD ) + USE POWER
      + ROUTED M2 18 + SHAPE FOLLOWPIN ( 100000 10800 ) ( 200000 10800 )
    ;
END SPECIALNETS
NETS 4 ;
    - clknet_leaf_16_clk_t127 ( clkbuf Y ) ( ff CLK ) + USE CLOCK + NONDEFAULTRULE CTS_NDR_0
      + FIXED M2 ( 137853 11385 ) ( 139221 * )
      NEW M2 ( 139221 11295 ) ( 139383 * )
      NEW M2 ( 139221 11385 ) VIA23 ;
    - net107931 ( hold1 Y ) ( u1 A ) + USE SIGNAL
      + ROUTED M2 ( 138609 11025 ) ( 138717 * ) VIA23
      NEW M3 ( 138717 11025 ) ( * 11385 ) VIA23
      NEW M2 ( 138681 11385 ) ( 138717 * )
      NEW M1 ( 138681 11385 ) VIA12 ;
    - clean_neighbour ( a Y ) ( b A ) + USE SIGNAL
      + ROUTED M2 ( 137853 11421 ) ( 139221 * )
      NEW M2 ( 139300 11385 ) ( 139500 * ) ;
    - abutting ( c Y ) ( d A ) + USE SIGNAL
      + ROUTED M2 ( 136000 11385 0 ) ( 137844 * 0 ) ;
END NETS
END DESIGN
"""


def _files(tmp_path, text=DEF):
    (tmp_path / "tech.lef").write_text(TECH)
    (tmp_path / "x.def").write_text(text)
    return tmp_path / "x.def", tmp_path / "tech.lef"


def test_negative_control_clock_leaf_vs_data_net_on_the_same_m2_track(tmp_path):
    d, lef = _files(tmp_path)
    S, dbu, st, name = O.load_def(open(d), str(lef))
    rep = O.scan(S, dbu)
    assert name == "ctl" and st["fixed_wired"] == 1 and st["wired"] == 4 and st["unknown_vias"] == 0
    assert rep["shorts"] == 1 and rep["short_pairs"] == 1
    s = rep["sites"][0]
    assert (s["layer"], s["a"], s["b"]) == ("M2", "clknet_leaf_16_clk_t127", "net107931")
    # VIA12 enclosure from 138.667, stub and VIA23 enclosure to 138.731, on the clock wire's track: exactly the check_drc marker box
    assert s["bbox_um"] == [138.667, 11.376, 138.731, 11.394] and s["w_nm"] == 64 and s["h_nm"] == 18


def test_positive_control_same_design_without_the_data_stub_is_clean(tmp_path):
    clean = DEF.replace("      NEW M2 ( 138681 11385 ) ( 138717 * )\n      NEW M1 ( 138681 11385 ) VIA12 ;", "      NEW M2 ( 138717 11385 0 ) ( 138717 11385 0 ) ;").replace(
        "NEW M3 ( 138717 11025 ) ( * 11385 ) VIA23", "NEW M3 ( 138717 11025 ) ( * 11340 )")
    d, lef = _files(tmp_path, clean)
    S, dbu, st, _ = O.load_def(open(d), str(lef))
    rep = O.scan(S, dbu)
    assert rep["shorts"] == 0 and rep["shapes"] > 10      # neighbour track, abutting end and the power rail are not shorts


def test_abutting_same_owner_and_other_layer_are_not_shorts():
    S = O.Shapes()
    a, b = S.owner("a"), S.owner("b")
    S.add("M2", 0, 0, 100, 18, a)
    S.add("M2", 100, 0, 200, 18, b)          # shares an edge: zero area
    S.add("M2", 50, 0, 150, 18, a)           # same owner
    S.add("M3", 0, 0, 100, 18, b)            # other layer
    assert O.scan(S)["shorts"] == 1          # only a's second piece against b (100..150)
    S2 = O.Shapes()
    S2.add("M2", 0, 0, 100, 18, S2.owner("a"))
    S2.add("M2", 100, 0, 200, 18, S2.owner("b"))
    assert O.scan(S2)["shorts"] == 0


def test_vertical_layer_long_wires_and_cross_track_overlap():
    S = O.Shapes()
    a, b, c = S.owner("a"), S.owner("b"), S.owner("c")
    S.add("M3", 0, 0, 18, 50000, a)          # long vertical wire across many bands
    S.add("M3", 9, 20000, 27, 20100, b)      # half-track offset: overlaps a by 9 nm
    S.add("M3", 36, 0, 54, 50000, c)         # next track: clean
    rep = O.scan(S)
    assert rep["shorts"] == 1 and rep["sites"][0]["w_nm"] == 9 and rep["sites"][0]["h_nm"] == 100


def test_overlap_spanning_negative_band_boundaries_is_emitted_once():
    shapes = O.Shapes()
    first, second, filler = (shapes.owner(name) for name in ("a", "b", "filler"))
    shapes.add("M3", 50, -5, 150, 15, second)
    shapes.add("M3", 0, -9, 100, 11, first)
    shapes.add("M3", 10, 11, 20, 12, filler)  # exact edge-touch with the first shape
    for offset in (200, 300, 400):
        shapes.add("M3", offset, 40, offset + 80, 41, filler)
    assert O.layer_overlaps(shapes.lay["M3"]) == {(first, second): [(50, -5, 100, 11)]}


def test_macro_shapes_are_a_separate_class_and_a_net_on_its_own_pin_is_not_reported():
    S = O.Shapes()
    n, o = S.owner("net145045"), S.owner("net2")
    obs, pin = S.owner("inst:u_s13:OBS"), S.owner("inst:u_s13:PIN:net145045")
    S.add("M4", 0, 0, 1000, 1000, obs)
    S.add("M4", 1000, 400, 1100, 424, pin)
    S.add("M4", 954, 400, 1200, 424, n)      # the net's wire reaches 46 nm into the obstruction beside its own pin
    S.add("M4", 1050, 380, 1074, 500, o)     # another net across that pin: a short to the pin's net
    vdd = S.owner("VDD")
    S.special.add(vdd)
    S.add("M4", 0, 600, 1000, 700, vdd)      # power mesh over the macro: not compared
    rep = O.scan(S)
    assert rep["macro_overlaps"] == 2 and {(s["a"], s["b"]) for s in rep["macro_sites"]} == {
        ("net145045", "inst:u_s13:OBS"), ("net2", "inst:u_s13:PIN:net145045")}
    assert [s for s in rep["macro_sites"] if s["b"].endswith("OBS")][0]["w_nm"] == 46
    assert rep["shorts"] == 1 and (rep["sites"][0]["a"], rep["sites"][0]["b"]) == ("net145045", "net2")


def _landing(wire, foreign=None):
    """a macro whose abstract blocks the metal behind its pin P (x 100..292, y 40..64): `wire` is the parent's wire end"""
    S = O.Shapes()
    n, obs, pin = S.owner("ci[103]"), S.owner("inst:u_e1:OBS"), S.owner("inst:u_e1:PIN:ci[103]")
    S.add("M4", -1800, -8, 292, 112, obs)
    S.add("M4", 100, 40, 292, 64, pin)
    S.cover = {(obs, foreign and S.owner(foreign) or n, "M4"): [(100, 40, 292, 64)]}
    S.add("M4", *wire, n)
    return O.scan(S)


def test_the_end_of_a_wire_on_its_own_macro_pin_is_listed_apart():
    rep = _landing((89, 40, 135, 64))                       # S81 column d53b346e4e5e: 46 nm long, 11 nm past the pin
    assert rep["macro_overlaps"] == 0 and rep["shorts"] == 0 and rep["own_pin_end"] == 1
    assert rep["own_pin_end_sites"][0]["cls"] == "own_pin_end" and rep["own_pin_end_sites"][0]["w_nm"] == 46


@pytest.mark.parametrize("wire", ((82, 40, 135, 64),        # 18 nm past the pin: another net's metal could be there
                                  (89, 39, 135, 64),        # outside the pin's long edge
                                  (89, 41, 135, 65),
                                  (90, 40, 100, 64),        # only abuts the pin
                                  (280, 40, 310, 64 + 24)))
def test_any_other_wire_over_the_obstruction_stays_an_overlap(wire):
    rep = _landing(wire)
    assert rep["macro_overlaps"] >= 1 and rep["own_pin_end"] == 0


def test_the_end_of_a_wire_on_another_nets_pin_stays_an_overlap():
    rep = _landing((89, 40, 135, 64), foreign="ci[104]")
    assert rep["macro_overlaps"] >= 1 and rep["own_pin_end"] == 0


def test_cli_on_def_writes_the_report_and_an_unreadable_input_is_not_zero(tmp_path):
    d, lef = _files(tmp_path)
    out = tmp_path / "r.json"
    p = subprocess.run([sys.executable, "-I", str(HERE / "odb_short_scan.py"), "--def", str(d), "--tech-lef", str(lef), "--out", str(out)],
                       capture_output=True, text=True)
    assert p.returncode == 0 and "shorts 1" in p.stdout and "SHORT M2 clknet_leaf_16_clk_t127 | net107931" in p.stdout
    r = json.loads(out.read_text())
    assert r["schema"] == O.SCHEMA and r["source"] == "def" and r["shorts"] == 1 and r["stats"]["fixed_wired"] == 1
    p = subprocess.run([sys.executable, "-I", str(HERE / "odb_short_scan.py"), "--def", str(tmp_path / "missing.def"), "--tech-lef", str(lef)],
                       capture_output=True, text=True)
    assert p.returncode == 2 and "ODB_SHORT_SCAN FAILED" in p.stdout


def test_undefined_via_is_counted_never_silently_dropped(tmp_path):
    d, lef = _files(tmp_path, DEF.replace("NEW M1 ( 138681 11385 ) VIA12 ;", "NEW M1 ( 138681 11385 ) VIA_UNKNOWN ;"))
    _, _, st, _ = O.load_def(open(d), str(lef))
    assert st["unknown_vias"] == 1 and st["unknown_via_names"] == {"VIA_UNKNOWN": 1}


def test_detailed_route_ends_before_neardrc_when_nets_are_fixed():
    """DRT 6cb3f2b704 re-routes FIXED nets in its NEARDRC iterations (first: 23) and never writes them back: every ECO route on a
    frozen clock asks clk_freeze.tcl for its end iteration"""
    cf = (HERE / "clk_freeze.tcl").read_text()
    assert "proc ot_drt_fixed_end_iter {want}" in cf and "set last 22" in cf and '[$dec getWireType] eq "FIXED"' in cf
    assert "OT_DRT_FIXED_NEARDRC" in cf
    e2 = (HERE / "eco2" / "eco2_session.tcl").read_text()
    assert "[ot_drt_fixed_end_iter [env_or OT_ECO2_DRT_END_ITER 64]]" in e2 and "-droute_end_iter $::drt_end_iter" in e2
    assert "-droute_end_iter [env_or OT_ECO2_DRT_END_ITER 64]" not in e2
    pre = (HERE / "post_route_drv" / "eco_drt_pre.tcl").read_text()
    assert "ot_drt_fixed_end_iter" in pre and "::env(DETAILED_ROUTE_END_ITERATION)" in pre
    er = HERE.parent / "physloop" / "actions" / "eco_reroute.tcl"
    if er.is_file():
        assert "ot_drt_fixed_end_iter $er_end" in er.read_text()


def test_unrouted_database_is_never_a_clean_scan():
    assert O.wired_verdict(dict(nets=1468679, wired=0), "odb").startswith("0 of 1468679 nets are wired")
    assert O.wired_verdict(dict(nets=10, wired=10), "odb") is None
    assert O.wired_verdict(dict(nets=1468679, wired=300000), "odb").startswith("300000 of 1468679 nets are wired, under")
    assert O.wired_verdict(dict(nets=10, wired=5), "odb") is None and O.wired_verdict(dict(nets=10, wired=4), "odb") is not None
    assert O.MIN_WIRED_FRAC == 0.5
    assert O.wired_verdict(dict(nets=10, wired=4), "def", min_frac=0.5) == "4 of 10 nets are wired, under --min-wired-frac 0.5"
    assert O.wired_verdict(dict(nets=10, wired=0), "odb", allow_unrouted=True) is None
    assert O.wired_verdict({}, "rects") is None and O.wired_verdict(dict(nets=0, wired=0), "odb") is not None and O.wired_verdict(dict(nets=0, wired=0), "odb").startswith("the database has 0 nets")
