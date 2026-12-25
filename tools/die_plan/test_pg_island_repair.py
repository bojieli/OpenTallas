"""S81-PG-REPAIR 2026-12-11: unit tests for pg_island_repair.py's pure geometry (no odb, no docker).

testdata/pg_island_repair/isl_col_pv858fb2ba_VDD.tsv is the same real island dump already committed as
tools/die_plan/testdata/pg_connectivity/isl_col_pv858fb2ba_VDD.tsv (col_h9_r2 pv858fb2ba, COL3 macro
ot_v41_bf_col3_c, both e13e/e13w VDD pins unreached): kept as a second copy here so this test file does not
depend on another module's testdata layout.  The synthetic dumps below exercise the shape-selection and
clearance-rejection logic directly, which the single real fixture does not (its macro pins have no signal
shape blocking the nearest strap)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_island_repair as PGR  # noqa: E402

DATA = HERE / "testdata" / "pg_island_repair"
REAL_COL3_VDD = (DATA / "isl_col_pv858fb2ba_VDD.tsv").read_text()


def _dump_header(dbu=1000):
    return f"DBU\t{dbu}\n"


# ---- synthetic fixture: one macro instance, pin VDD with 3 access shapes on M5, three straps on M7 ------------
# strap A at x=0..200 (far left, out of reach of every shape); strap B at x=5200..5400 (near shape 1, blocked by
# a signal wire sitting right on the jog path); strap C at x=9200..9400 (near shape 2, clear).
SYNTH = (
    _dump_header()
    + "I\tu_inst\tsome_macro\t1\n"
    # three VDD pin shapes (also the unconnected shapes: this net's whole comb is floating, same as the real class)
    + "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t1000\t900\t1100\t2100\n"
    + "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t6000\t900\t6100\t2100\n"
    + "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t10000\t900\t10100\t2100\n"
    + "U\tM5\t1000\t900\t1100\t2100\n"
    + "U\tM5\t6000\t900\t6100\t2100\n"
    + "U\tM5\t10000\t900\t10100\t2100\n"
    # block terminals on M7, full-height straps
    + "B\tM7\t0\t0\t200\t5000\n"
    + "B\tM7\t5200\t0\t5400\t5000\n"
    + "B\tM7\t9200\t0\t9400\t5000\n"
    # a foreign signal wire on M6 sitting exactly on the jog path from shape 1 (x 1100..6100) at the landing y
    + "S\tnet_foo\tM6\t3000\t1400\t3200\t1600\n"
    + "Z\tsignal=done\n"
)

NO_CLEAR_PATH = SYNTH.replace(
    "B\tM7\t9200\t0\t9400\t5000\n", "B\tM7\t9200\t0\t9400\t800\n"       # strap C no longer overlaps any shape's y
)

OUT_OF_REACH = (
    _dump_header()
    + "I\tu_inst\tsome_macro\t1\n"
    + "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t1000\t900\t1100\t2100\n"
    + "U\tM5\t1000\t900\t1100\t2100\n"
    + "B\tM7\t500000\t0\t500200\t5000\n"      # 500 um away: never in reach
    + "Z\tsignal=done\n"
)


# ---- read_dump ---------------------------------------------------------------------------------------------
def test_read_dump_parses_every_line_kind():
    d = PGR.read_dump(SYNTH)
    assert d["dbu"] == 1000
    assert len(d["pins"]) == 3 and len(d["unconnected"]) == 3 and len(d["bterms"]) == 3
    assert len(d["signals"]) == 1 and d["signals"][0] == ("net_foo", "M6", (3000, 1400, 3200, 1600))
    assert d["insts"] == [("u_inst", "some_macro", True)]
    assert d["scan"] == "signal=done"


def test_read_dump_rejects_a_dump_with_no_dbu_line():
    import pytest
    with pytest.raises(ValueError):
        PGR.read_dump("U\tM5\t0\t0\t1\t1\n")


def test_pin_shapes_filters_by_instance_and_pin_name():
    d = PGR.read_dump(SYNTH)
    assert PGR.pin_shapes(d, "u_inst", "VDD") == [
        ("M5", (1000, 900, 1100, 2100)), ("M5", (6000, 900, 6100, 2100)), ("M5", (10000, 900, 10100, 2100))]
    assert PGR.pin_shapes(d, "u_inst", "VSS") == []
    assert PGR.pin_shapes(d, "no_such_inst", "VDD") == []


# ---- nearest_terminal / within ---------------------------------------------------------------------------------
def test_nearest_terminal_picks_the_closest_reachable_strap():
    d = PGR.read_dump(SYNTH)
    hit = PGR.nearest_terminal((6000, 900, 6100, 2100), d["bterms"], "M7", max_reach_dbu=10_000)
    assert hit is not None and hit["r"] == (5200, 0, 5400, 5000) and hit["gap"] == 600   # 6000 - 5400


def test_nearest_terminal_none_when_y_ranges_do_not_overlap():
    d = PGR.read_dump(NO_CLEAR_PATH)
    # strap C's y range was dropped to 0..800 (no longer covers this shape's 900..2100); with a reach short
    # enough to exclude straps A and B (gaps 9800 / 4600) only strap C would qualify, and it does not.
    hit = PGR.nearest_terminal((10000, 900, 10100, 2100), d["bterms"], "M7", max_reach_dbu=1_000)
    assert hit is None


def test_within_is_symmetric_and_a_gap_of_exactly_margin_is_still_legal():
    a, b = (0, 0, 10, 10), (20, 0, 30, 10)        # 10 dbu apart in x
    assert not PGR.within(a, b, margin=5)          # 5 < 10: far enough, no violation
    assert not PGR.within(a, b, margin=10)         # exactly the margin apart: legal (DRC convention)
    assert PGR.within(a, b, margin=11)             # closer than the margin: a violation
    assert PGR.within(b, a, margin=11)             # symmetric
    assert PGR.within((0, 0, 10, 10), (10, 0, 20, 10), margin=1)   # touching edges: 0 apart, any margin > 0 flags it


# ---- build_bridge --------------------------------------------------------------------------------------------
def test_build_bridge_stacks_pin_to_terminal_through_one_mid_layer():
    shape = ("M5", (6000, 900, 6100, 2100))
    hit = dict(layer="M7", r=(5200, 0, 5400, 5000), gap=100, y0=900, y1=2100)
    br = PGR.build_bridge(shape, hit, ("M6",), land_height_dbu=300)
    assert br["vias"][0][:2] == ("M5", "M6") and br["vias"][-1][:2] == ("M6", "M7")
    assert br["jog"][0] == "M6"
    jx0, jy0, jx1, jy1 = br["jog"][1]
    assert jx0 <= 5300 <= jx1 and jx0 <= 6050 <= jx1          # the jog spans both the pin x and the strap x
    assert jy0 <= 1500 <= jy1                                  # landing y sits inside the pin's own y span


# ---- plan_defect: selection among several access shapes + clearance rejection ----------------------------------
def test_plan_defect_picks_the_nearest_shape_whose_own_nearest_strap_is_clear():
    # per-shape nearest terminal: shape0(x=1000)->strap A gap 800; shape1(x=6000)->strap B gap 600;
    # shape2(x=10000)->strap C gap 600.  Tried smallest gap first (ties keep file order): shape1 before shape2
    # before shape0.  shape1's jog (x ~5150..6200) does not reach the M6 signal at x 3000..3200, so it is
    # accepted on the first try.
    d = PGR.read_dump(SYNTH)
    r = PGR.plan_defect(d, "u_inst", "VDD", bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0,
                         spacing_nm=90, land_height_nm=300)
    assert r["ok"] is True and r["shapes_available"] == 3
    # "reachable" counts every shape that had a candidate terminal at all (all 3 here); "tried" counts the
    # attempts actually made, which stops at 1 since the first one tried (shape1) was already clear.
    assert r["chosen"] == 1 and r["gap_um"] == 0.6 and r["reachable"] == 3 and r["tried"] == 1 and r["rejected"] == []


def test_plan_defect_shape0_path_is_rejected_by_the_signal_then_shape1_accepted():
    # shape0 (x=1000) has only strap A (gap 800) in reach; shape1 (x=6000) has only strap B (gap 1000, placed
    # far enough right that shape1's own jog never crosses x 0..1200).  shape0's gap is smaller so it is tried
    # first; its jog toward strap A (x range about -50..1200) crosses the M6 signal at x 300..900 and is
    # rejected; shape1's jog toward strap B (x range about 5900..7350) does not, and is accepted next.
    dump_text = (
        _dump_header()
        + "I\tu_inst\tm\t1\n"
        + "P\tu_inst\tm\t1\tVDD\t1\tM5\t1000\t900\t1100\t2100\n"
        + "P\tu_inst\tm\t1\tVDD\t1\tM5\t6000\t900\t6100\t2100\n"
        + "U\tM5\t1000\t900\t1100\t2100\n"
        + "U\tM5\t6000\t900\t6100\t2100\n"
        + "B\tM7\t0\t0\t200\t5000\n"
        + "B\tM7\t7100\t0\t7300\t5000\n"
        + "S\tnet_foo\tM6\t300\t1400\t900\t1600\n"     # sits on shape0's jog, not on shape1's
        + "Z\tsignal=done\n"
    )
    d = PGR.read_dump(dump_text)
    r = PGR.plan_defect(d, "u_inst", "VDD", bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0,
                         spacing_nm=90, land_height_nm=300)
    assert r["ok"] is True and r["chosen"] == 1 and len(r["rejected"]) == 1
    assert r["rejected"][0]["shape_index"] == 0


def test_plan_defect_fails_closed_when_nothing_is_in_reach():
    d = PGR.read_dump(OUT_OF_REACH)
    r = PGR.plan_defect(d, "u_inst", "VDD", bterm_layer="M7", max_reach_um=10.0)
    assert r["ok"] is False and "no access shape" in r["reason"] and r["tried"] == 0


def test_plan_defect_fails_closed_on_an_unknown_pin():
    d = PGR.read_dump(SYNTH)
    r = PGR.plan_defect(d, "u_inst", "VSS", bterm_layer="M7")
    assert r["ok"] is False and r["reason"].startswith("no pin shapes")


# ---- plan(): the top-level entry point over several defects at once -------------------------------------------
def test_plan_combines_several_defects_and_ok_is_all_of_them():
    r = PGR.plan(SYNTH, "VDD", [("u_inst", "VDD")], bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0)
    assert r["net"] == "VDD" and r["ok"] is True and len(r["results"]) == 1
    r2 = PGR.plan(SYNTH, "VDD", [("u_inst", "VDD"), ("u_inst", "VSS")], bterm_layer="M7", max_reach_um=10.0)
    assert r2["ok"] is False and [x["ok"] for x in r2["results"]] == [True, False]


# ---- the real fixture: the measured col_h9_r2 COL3 defect, same dump already used by pg_connectivity's own tests
def test_real_col3_defect_has_a_clear_bridge_within_a_few_micrometers():
    r = PGR.plan_defect(PGR.read_dump(REAL_COL3_VDD), "u_bound.u_u_e13w.u_view.u_c", "VDD", bterm_layer="M7",
                         mid_layers=("M6",), max_reach_um=15.0, spacing_nm=90, land_height_nm=300)
    assert r["ok"] is True
    assert 0 < r["gap_um"] < 10          # measured 2.364 um edge-to-edge on 2026-12-11
    assert r["bridge"]["vias"][0][:2] == ("M5", "M6") and r["bridge"]["vias"][-1][:2] == ("M6", "M7")


def test_real_col3_other_macro_instance_and_net_also_resolve():
    d = PGR.read_dump(REAL_COL3_VDD)
    for inst in ("u_bound.u_u_e13w.u_view.u_c", "u_bound.u_u_e13e.u_view.u_c"):
        r = PGR.plan_defect(d, inst, "VDD", bterm_layer="M7", mid_layers=("M6",), max_reach_um=15.0)
        assert r["ok"] is True, (inst, r["reason"])


# ---- plan_all(): the VDD/VSS same-instance collision fix (measured 2026-12-11 on a real repaired ODB) --------
def test_plan_all_avoids_a_same_instance_cross_net_short():
    # VDD's only reachable shape is at x=6000 (strap B, gap 600): plan_all commits that bridge first.
    vdd_dump = SYNTH.replace(
        "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t10000\t900\t10100\t2100\n"
        "U\tM5\t10000\t900\t10100\t2100\n", "")   # drop the 3rd (x=10000) shape: VDD's only candidates are 1000/6000
    vss_dump = (
        _dump_header()
        + "I\tu_inst\tsome_macro\t1\n"
        + "P\tu_inst\tsome_macro\t1\tVSS\t1\tM5\t6000\t900\t6100\t2100\n"      # same spot as VDD's chosen bridge
        + "P\tu_inst\tsome_macro\t1\tVSS\t1\tM5\t10000\t900\t10100\t2100\n"    # a clear alternative
        + "U\tM5\t6000\t900\t6100\t2100\n"
        + "U\tM5\t10000\t900\t10100\t2100\n"
        + "B\tM7\t5200\t0\t5400\t5000\n"
        + "B\tM7\t9200\t0\t9400\t5000\n"
        + "Z\tsignal=done\n"
    )
    r = PGR.plan_all([(vdd_dump, "VDD", "u_inst", "VDD"), (vss_dump, "VSS", "u_inst", "VSS")],
                      bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0, spacing_nm=90, land_height_nm=300)
    assert r["ok"] is True
    vdd_r, vss_r = r["results"]
    assert vdd_r["net"] == "VDD" and vdd_r["ok"] and vdd_r["gap_um"] == 0.6
    assert vss_r["net"] == "VSS" and vss_r["ok"]
    # VSS must NOT have landed on the x=6000 shape (that would collide with VDD's committed bridge): it had to
    # fall back to the x=10000 one, and the rejection must name the collision, not a different cause.
    assert vss_r["gap_um"] == 0.6   # x=10000 to strap C (9200..9400): gap 600 too, same magnitude, different spot
    assert len(vss_r["rejected"]) == 1 and vss_r["rejected"][0]["shape_index"] == 0
    assert any(c["name"].startswith("committed:VDD:") for c in vss_r["rejected"][0]["conflicts"])


def test_plan_all_fails_closed_when_the_only_shape_collides_with_a_committed_bridge():
    vdd_dump = SYNTH.replace(
        "P\tu_inst\tsome_macro\t1\tVDD\t1\tM5\t10000\t900\t10100\t2100\n"
        "U\tM5\t10000\t900\t10100\t2100\n", "")
    vss_dump = (
        _dump_header()
        + "I\tu_inst\tsome_macro\t1\n"
        + "P\tu_inst\tsome_macro\t1\tVSS\t1\tM5\t6000\t900\t6100\t2100\n"   # the ONLY VSS shape, same spot as VDD
        + "U\tM5\t6000\t900\t6100\t2100\n"
        + "B\tM7\t5200\t0\t5400\t5000\n"
        + "Z\tsignal=done\n"
    )
    r = PGR.plan_all([(vdd_dump, "VDD", "u_inst", "VDD"), (vss_dump, "VSS", "u_inst", "VSS")],
                      bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0, spacing_nm=90, land_height_nm=300)
    assert r["ok"] is False
    vdd_r, vss_r = r["results"]
    assert vdd_r["ok"] is True and vss_r["ok"] is False
    assert "blocked by a foreign shape" in vss_r["reason"]


def test_plan_all_reuses_one_parsed_dump_per_distinct_text():
    # two defects sharing the same dump_text object must not disagree with each other's own plan() on that text
    r = PGR.plan_all([(SYNTH, "VDD", "u_inst", "VDD")], bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0)
    single = PGR.plan(SYNTH, "VDD", [("u_inst", "VDD")], bterm_layer="M7", mid_layers=("M6",), max_reach_um=10.0)
    assert r["results"][0]["chosen"] == single["results"][0]["chosen"]


# ---- command line + derived layers (S81-SLIVER-SHORTS: `plan` crashed on a missing bterm_layer) ----------------
def test_derive_layers_from_the_dump():
    d = PGR.read_dump(REAL_COL3_VDD)
    assert PGR.derive_layers(d, "M5") == ("M7", ("M6",))


def test_plan_defect_without_layers_matches_explicit_layers():
    d = PGR.read_dump(REAL_COL3_VDD)
    inst = "u_bound.u_u_e13w.u_view.u_c"
    a = PGR.plan_defect(d, inst, "VDD")
    b = PGR.plan_defect(d, inst, "VDD", bterm_layer="M7", mid_layers=("M6",))
    assert a["ok"] and a["chosen"] == b["chosen"] and a["gap_um"] == b["gap_um"]


def test_plan_mode_runs_from_the_command_line_on_the_real_fixture():
    import json
    import subprocess
    out = subprocess.run(
        [sys.executable, "-I", str(HERE / "pg_island_repair.py"), "plan", str(DATA / "isl_col_pv858fb2ba_VDD.tsv"), "VDD",
         "u_bound.u_u_e13e.u_view.u_c:VDD", "u_bound.u_u_e13w.u_view.u_c:VDD"],
        capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    r = json.loads(out.stdout)
    assert r["ok"] and r["net"] == "VDD" and len(r["results"]) == 2
    assert all(x["bridge"]["vias"][0][:2] == ["M5", "M6"] for x in r["results"])


def test_plan_mode_command_line_fails_closed_on_an_unknown_pin():
    import subprocess
    out = subprocess.run(
        [sys.executable, "-I", str(HERE / "pg_island_repair.py"), "plan", str(DATA / "isl_col_pv858fb2ba_VDD.tsv"), "VDD",
         "u_bound.u_u_e13e.u_view.u_c:NOPE"], capture_output=True, text=True)
    assert out.returncode == 1 and '"ok": false' in out.stdout
