"""PLACE-REGION (lever 5): plan key partition_types.<type>.place_regions -> place_regions_data.tcl + place_regions.tcl in the kit."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402
import schema  # noqa: E402

ROW = {"name": "core", "inst_re": r"(^|[./])u_core\.", "util": 0.55, "near_re": r"u_core\.u_gi\.g_op"}


def test_absent_key_writes_nothing(tmp_path):
    assert gen_phys.install_place_regions(tmp_path, None) == []
    assert gen_phys.install_place_regions(tmp_path, []) == []
    assert list(tmp_path.iterdir()) == []


def test_kit_gets_data_and_hook(tmp_path):
    cfg = gen_phys.install_place_regions(tmp_path, [ROW, {"name": "rows", "inst_re": r"u_x\.(tt_pw|dh_prog)\[", "centre_um": [550, 955.5]}])
    assert len(cfg) == 1 and cfg[0].startswith("#") and "core, rows" in cfg[0]
    data = (tmp_path / "place_regions_data.tcl").read_text()
    assert "set ::ot_place_regions {" in data
    assert r"  {core {(^|[./])u_core\.} 0.55 {} {} {u_core\.u_gi\.g_op}}" in data
    assert r"  {rows {u_x\.(tt_pw|dh_prog)\[} 0.55 550 955.5 {}}" in data
    assert (tmp_path / "place_regions_cone.tcl").is_file() and (tmp_path / "place_regions_inherit.tcl").is_file()
    hook = (tmp_path / "place_regions.tcl").read_text()
    assert "dbRegion_create" in hook and "OT_PLACE_REGION" in hook
    assert hook == (Path(gen_phys.__file__).resolve().parent / "place_regions.tcl").read_text()


def test_face_flops_sources_the_hook_only_with_data():
    t = (Path(gen_phys.__file__).resolve().parent / "face_flops.tcl").read_text()
    assert "if {[file exists /work/place_regions_data.tcl] && [file exists /work/place_regions.tcl]} { source /work/place_regions_data.tcl; source /work/place_regions.tcl }" in t
    assert t.index("place_regions.tcl") < t.index("OT_GPL_GUARD begin")      # regions exist before the GPL guard / global_placement


@pytest.mark.parametrize("bad", [dict(ROW, util=0.95), dict(ROW, name="1x"), dict(ROW, inst_re="a{b"), dict(ROW, inst_re=""),
                                 dict(ROW, centre_um=[1, 2]), dict(ROW, inst_re="(")])
def test_bad_rows_are_refused(tmp_path, bad):
    with pytest.raises(Exception):
        gen_phys.install_place_regions(tmp_path, [bad])
    assert not (tmp_path / "place_regions_data.tcl").exists()


def test_repeated_name_is_refused(tmp_path):
    with pytest.raises(ValueError):
        gen_phys.install_place_regions(tmp_path, [ROW, ROW])


def test_schema_has_the_key():
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["place_regions"]
    item = p["items"]
    assert item["required"] == ["name"] and item["else"]["required"] == ["inst_re"]
    assert item["additionalProperties"] is False
    assert set(item["properties"]) == {"name", "inst_re", "util", "centre_um", "near_re", "note", "kind", "box_um", "radius_um", "cone", "fixed_sites"}


def test_region_box_is_snapped_to_the_placement_grid():
    """DPL-0033 (glue kit H, leaf t27fence): an off-grid box edge fails the region check; the hook snaps outward to site / row"""
    hook = (Path(gen_phys.__file__).resolve().parent / "place_regions.tcl").read_text()
    assert "getSite" in hook and "$pr_sw) * $pr_sw" in hook and "$pr_rh) * $pr_rh" in hook
    assert "ot_pr_cut [list $pr_bx0 $pr_by0 $pr_bx1 $pr_by1]" in hook and "odb::dbBox_create $pr_r {*}$pr_pc" in hook
    assert "int($pr_x0*$pr_dbu)}] [expr {int($pr_y0*$pr_dbu)}]" not in hook      # the unsnapped box is gone


import shutil  # noqa: E402
import subprocess  # noqa: E402

HERE = Path(gen_phys.__file__).resolve().parent


def _tcl(body):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    r = subprocess.run(["tclsh"], input=f"source {HERE / 'place_regions_cone.tcl'}\n" + body, text=True, capture_output=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


# a synthetic netlist: flops f0..f2 (members) fed by gates g0..g3 and feeding g4; g5 hangs on a flop of another cone (stops at it)
NET = """
array set drv {f0 {g0 g1} f1 {g1 g2} f2 {g3} g0 {} g1 {} g2 {} g3 {g0} g4 {f0} g5 {x9}}
array set ld  {f0 {g4} f1 {} f2 {} g0 {f0 g3} g1 {f0 f1} g2 {f1} g3 {f2} g4 {} g5 {} x9 {g5}}
proc nin {i} { global drv; if {[info exists drv($i)]} { return $drv($i) } else { return {} } }
proc nout {i} { global ld; if {[info exists ld($i)]} { return $ld($i) } else { return {} } }
proc cand {i} { return [expr {[string index $i 0] eq "g"}] }
"""


def test_cone_adds_the_combinational_cells_around_the_members_and_stops_at_flops():
    out = _tcl(NET + 'puts [lsort [ot_pr_cone {f0 f1 f2} nin nout cand 8]]')
    assert out == "g0 g1 g2 g3 g4"                                     # g5 belongs to another cone (reached only through x9, not a candidate)


def test_coverage_under_half_is_detected_and_a_runaway_cone_is_refused():
    assert _tcl('puts [ot_pr_coverage 5926 5975]') == "0.49626996891689974" or float(_tcl('puts [ot_pr_coverage 5926 5975]')) < 0.5
    assert float(_tcl('puts [ot_pr_coverage 5 5]')) == 0.5 and float(_tcl('puts [ot_pr_coverage 9 1]')) == 0.9
    out = _tcl(NET + 'if {[catch {ot_pr_cone {f0 f1 f2} nin nout cand 1} e]} { puts "REFUSED $e" } else { puts OK }')
    assert out.startswith("REFUSED") and "not separable" in out


def test_kit_hooks_are_wired():
    t = (HERE / "place_regions.tcl").read_text()
    assert "OT_PLACE_REGION_EXTEND" in t and "ot_pr_cone" in t and "< 0.5" in t
    f = (HERE / "face_flops_release.tcl").read_text()
    assert "place_regions_inherit.tcl" in f and "place_regions_data.tcl" in f
    i = (HERE / "place_regions_inherit.tcl").read_text()
    assert "addInst" in i and "OT_PLACE_REGION_INHERIT" in i and "BUF|INV|HB|DLY" in i


def test_unseparable_cone_drops_its_region_instead_of_stopping_the_kit():
    t = (HERE / "place_regions.tcl").read_text()
    assert "catch {ot_pr_cone" in t and "OT_PLACE_REGION_DROP" in t
    i = t.index("puts \"OT_PLACE_REGION_DROP"); assert "continue" in t[i:i + 200]
    assert t.index("catch {ot_pr_cone") < t.index("odb::dbRegion_create")
    # only the separability refusal is caught; any other cone error still stops the kit
    assert 'string match "cone has more than*"' in t and "error $pr_extra" in t


# PLACE-GROUP (FABLE-FIX-CONE-SCATTER 11-22, class LOCAL-CONE-SCATTER): kind fence|soft, box_um, radius_um
def test_place_group_fields_write_the_long_row_and_old_rows_stay_byte_identical(tmp_path):
    gen_phys.install_place_regions(tmp_path, [ROW, {"name": "ctr", "inst_re": r"g_address\[1\]\.count_r", "kind": "soft", "radius_um": 20},
                                              {"name": "bx", "inst_re": r"u_q\.", "box_um": [10, 20, 50, 40], "util": 0.4}])
    data = (tmp_path / "place_regions_data.tcl").read_text()
    assert r"  {core {(^|[./])u_core\.} 0.55 {} {} {u_core\.u_gi\.g_op}}" in data
    assert r"  {ctr {g_address\[1\]\.count_r} 0.55 {} {} {} soft {} 20}" in data
    assert r"  {bx {u_q\.} 0.4 {} {} {} fence {10 20 50 40} {}}" in data
    assert (tmp_path / "place_regions_release.tcl").is_file()


@pytest.mark.parametrize("bad", [dict(ROW, kind="hard"), dict(ROW, near_re="", box_um=[0, 0, 1, 1], radius_um=3),
                                 {"name": "b", "inst_re": "x", "box_um": [5, 0, 1, 1]}, {"name": "b", "inst_re": "x", "box_um": [0, 0, 1]},
                                 dict(ROW, box_um=[0, 0, 10, 10]), dict(ROW, radius_um=0)])
def test_bad_place_group_fields_are_refused(tmp_path, bad):
    with pytest.raises(Exception):
        gen_phys.install_place_regions(tmp_path, [bad])


def test_soft_release_hook_is_wired_after_inheritance_and_only_for_soft_rows():
    f = (HERE / "face_flops_release.tcl").read_text()
    assert f.index("place_regions_inherit.tcl") < f.index("place_regions_release.tcl")
    r = (HERE / "place_regions_release.tcl").read_text()
    assert 'if {$prr_kind ne "soft"} continue' in r and "odb::dbRegion_destroy" in r and "removeInst" in r
    t = (HERE / "place_regions.tcl").read_text()
    assert "pr_kind pr_box pr_rad" in t and 'set pr_how "plan box"' in t and "4.0*$pr_rad*$pr_rad" in t


def test_precheck_parses_short_and_long_rows(tmp_path):
    import place_precheck as PP
    gen_phys.install_place_regions(tmp_path, [ROW, {"name": "ctr", "inst_re": "cnt_q", "kind": "soft", "radius_um": 20}])
    cells = {"u.cnt_q[0]": ("DFFHQNx1_ASAP7_75t_R", {"D": "n1"}), "g1": ("AND2x2_ASAP7_75t_R", {"Y": "n1"})}
    out = PP.cone_regions(tmp_path, cells, {"n1": [("u.cnt_q[0]", 0), ("g1", 1)]})
    names = {f["key"] for f in out}
    assert "core" in names and "ctr" not in names          # core matches nothing; ctr is parsed and matches its flop


def test_cone_between_row_and_tcl():
    import tempfile
    d = Path(tempfile.mkdtemp())
    gen_phys.install_place_regions(d, [{"name": "ctr", "inst_re": "count_r", "cone": "between"}])
    assert r"  {ctr {count_r} 0.55 {} {} {} fence {} {} between}" in (d / "place_regions_data.tcl").read_text()
    with pytest.raises(ValueError):
        gen_phys.place_regions_tcl([{"name": "c", "inst_re": "x", "cone": "all"}])
    t = (HERE / "place_regions.tcl").read_text()
    assert "pr_rad pr_cone" in t and "ot_pr_cone_between" in t and "OT_PLACE_REGION_BETWEEN" in t


def test_between_cone_is_only_the_member_to_member_cells():
    # f0 -> g0 -> g1 -> f1 (between); f0 -> g2 -> x (to a non-member flop: forward only); y -> g3 -> f1 (backward only)
    net = """
array set fo {f0 {g0 g2} g0 {g1} g1 {f1} g2 {x} g3 {f1} y {g3}}
array set fi {f1 {g1 g3} g1 {g0} g0 {f0} g3 {y} g2 {f0} x {g2}}
proc nout {i} { global fo; if {[info exists fo($i)]} { return $fo($i) } else { return {} } }
proc nin {i} { global fi; if {[info exists fi($i)]} { return $fi($i) } else { return {} } }
proc cand {i} { return [expr {[string index $i 0] eq "g"}] }
"""
    assert _tcl(net + "puts [lsort [ot_pr_cone_between {f0 f1} nin nout cand 64]]") == "g0 g1"
    # the walk caps at LIMIT x members and never errors
    assert _tcl(net + "puts [llength [ot_pr_cone_between {f0 f1} nin nout cand 1]]") in ("0", "1", "2")

def test_exact_regions_require_a_box_and_precheck_checks_the_named_members(tmp_path):
    import place_precheck
    with pytest.raises(ValueError, match="explicit box_um"):
        gen_phys.place_regions_tcl([{"name": "word", "inst_re": "sram_mask", "cone": "exact"}])
    row = {"name": "word", "inst_re": "sram_mask", "cone": "exact", "box_um": [24, 25, 32, 34]}
    gen_phys.install_place_regions(tmp_path, [row])
    text = (tmp_path / "place_regions_data.tcl").read_text()
    assert "{word {sram_mask} 0.55 {} {} {} fence {24 25 32 34} {} exact}" in text
    missing = place_precheck.cone_regions(tmp_path, {}, {})
    assert len(missing) == 1 and "matches no movable" in missing[0]["msg"]


FIXED = {
    "name": "core",
    "kind": "fixed",
    "box_um": [10, 20, 40, 50],
    "fixed_sites": [
        {"instance": "u_core/q[2]", "master": "DFF", "reserve_rect_um": [11, 22, 13.16, 22.27]},
    ],
}


def test_fixed_sites_attach_to_place_hooks_only(tmp_path):
    import place_fixed_sites

    for hook in ("face_flops.tcl", "face_flops_release.tcl"):
        (tmp_path / hook).write_text("existing_hook\n")
    assert gen_phys.install_place_regions(tmp_path, [FIXED]) == []
    place_fixed_sites.install(tmp_path, [FIXED])
    assert not (tmp_path / "place_regions_data.tcl").exists()
    assert "{u_core/q[2]} {DFF} 11 22 13.16 22.27" in (tmp_path / place_fixed_sites.SITE_DATA).read_text()
    assert (tmp_path / "face_flops.tcl").read_text().endswith("ot_fixed_sites::seed\n")
    assert (tmp_path / "face_flops_release.tcl").read_text().endswith("ot_fixed_sites::check\n")


def test_fixed_sites_refuse_stale_or_unsafe_members(tmp_path):
    import place_fixed_sites

    site = FIXED["fixed_sites"][0]
    with pytest.raises(ValueError, match="exceeds region"):
        place_fixed_sites.install(tmp_path, [dict(FIXED, fixed_sites=[dict(site, reserve_rect_um=[1, 2, 3, 4])])])
    with pytest.raises(ValueError, match="duplicate fixed-site instance"):
        place_fixed_sites.install(tmp_path, [dict(FIXED, fixed_sites=[site, site])])
    with pytest.raises(ValueError, match="invalid fixed-site instance"):
        place_fixed_sites.install(tmp_path, [dict(FIXED, fixed_sites=[dict(site, instance="bad}")])])
    assert list(tmp_path.iterdir()) == []


# DPL-HANG-2 12-18 (C13): the region fence is cut around hard placement blockages (die bays): no fence edge inside a bay site
def _cut(body):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    t = (HERE / "place_regions.tcl").read_text()
    i = t.index("proc ot_pr_cut")
    j = t.index("\n}\n", t.index("proc ot_pr_capacity", i)) + 3
    r = subprocess.run(["tclsh"], input=t[i:j] + "\n" + body, text=True, capture_output=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def _area(rects):
    return sum((r[2] - r[0]) * (r[3] - r[1]) for r in rects)


def test_cut_removes_the_bay_and_keeps_the_rest():
    # box 0..1000 x 0..1000, bay 400..600 x 400..600, site 54 x row 270 from origin 0 (bay snapped outward to 378..648 x 270..810)
    out = _cut("puts [ot_pr_cut {0 0 1080 1080} {{400 400 600 600}} 0 0 54 270]")
    rects = [tuple(int(v) for v in r.split()) for r in out.replace("{", "").split("}") if r.strip()]
    assert _area(rects) == 1080 * 1080 - (648 - 378) * (810 - 270)
    for r in rects:                                              # no piece overlaps the snapped bay
        assert r[2] <= 378 or r[0] >= 648 or r[3] <= 270 or r[1] >= 810


def test_cut_edge_overlapping_by_one_site_is_removed():
    # the C13 case: a member site 54 wide overlapping the bay edge by exactly one site must lie outside every piece
    out = _cut("puts [ot_pr_cut {0 0 2000 270} {{1000 0 1620 270}} 0 0 54 270]")
    rects = [tuple(int(v) for v in r.split()) for r in out.replace("{", "").split("}") if r.strip()]
    assert (0, 0, 972, 270) in rects and (1620, 0, 2000, 270) in rects
    assert all(r[2] <= 972 or r[0] >= 1620 for r in rects)


def test_cut_without_blockage_or_miss_is_identity():
    assert _cut("puts [ot_pr_cut {0 0 100 100} {} 0 0 54 270]") == "{0 0 100 100}"
    assert _cut("puts [ot_pr_cut {0 0 100 100} {{500 500 600 600}} 0 0 54 270]") == "{0 0 100 100}"
    assert _cut("puts [ot_pr_cut {0 0 100 100} {{-50 -50 150 150}} 0 0 54 270]") == ""     # wholly covered: no boxes


def test_hook_cuts_only_hard_blockages_and_can_be_switched_off():
    t = (HERE / "place_regions.tcl").read_text()
    assert "$pr_k isSoft" in t and "OT_PLACE_REGION_BAYCUT" in t and 'env(OT_PLACE_REGION_BAYCUT) ne "0"' in t
    assert t.index("ot_pr_cut [list") < t.index("odb::dbBox_create $pr_r {*}$pr_pc")
    assert "foreach pr_pc $pr_pieces { odb::dbBox_create" in t


def test_region_growth_counts_the_blockage_area_the_cut_removes():
    t = (HERE / "place_regions.tcl").read_text()
    assert t.index("set pr_pieces [ot_pr_cut") < t.index("set pr_free [expr {[ot_pr_capacity $pr_pieces")
    assert t.index("set pr_free [expr {[ot_pr_capacity") < t.index("$pr_free >= $pr_need")


def test_capacity_snapped_union_at_nonzero_origin():
    # 10 x 4 sites. Two intersecting bays remove four columns (1..4).
    # A macro partially inside the bays removes two more (5..6), once.
    out = _cut("""
set pieces [ot_pr_cut {5 7 105 87} {{16 7 34 87} {32 7 54 87}} 5 7 10 20]
puts [ot_pr_capacity $pieces {} 5 7 10 20]
puts [ot_pr_capacity $pieces {{42 7 72 87} {42 7 72 87}} 5 7 10 20]
""")
    assert out.splitlines() == ["4800", "3200"]


@pytest.mark.skipif(not shutil.which("openroad"), reason="OpenROAD unavailable")
def test_overlapping_bays_real_dpl(tmp_path):
    # Both cells start inside the snapped union. Two 1 x 0.8 um strips remain.
    (tmp_path / "tiny.lef").write_text("""VERSION 5.8 ;
UNITS
 DATABASE MICRONS 1000 ;
END UNITS
LAYER M1
 TYPE ROUTING ;
 DIRECTION HORIZONTAL ;
 PITCH 0.05 ;
 WIDTH 0.02 ;
END M1
SITE core
 CLASS CORE ;
 SYMMETRY Y ;
 SIZE 0.1 BY 0.2 ;
END core
MACRO BUF
 CLASS CORE ;
 ORIGIN 0 0 ;
 SIZE 0.2 BY 0.2 ;
 SYMMETRY X Y ;
 SITE core ;
END BUF
END LIBRARY
""")
    (tmp_path / "tiny.def").write_text("""VERSION 5.8 ;
DESIGN mini ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 10000 4000 ) ;
ROW R1 core 0 0 N DO 100 BY 1 STEP 100 0 ;
ROW R2 core 0 200 FS DO 100 BY 1 STEP 100 0 ;
ROW R3 core 0 400 N DO 100 BY 1 STEP 100 0 ;
ROW R4 core 0 600 FS DO 100 BY 1 STEP 100 0 ;
COMPONENTS 2 ;
- cell0 BUF + PLACED ( 4100 200 ) FS ;
- cell1 BUF + PLACED ( 5400 400 ) N ;
END COMPONENTS
BLOCKAGES 2 ;
- PLACEMENT RECT ( 4001 0 ) ( 5201 800 ) ;
- PLACEMENT RECT ( 4601 0 ) ( 5999 800 ) ;
END BLOCKAGES
END DESIGN
""")
    (tmp_path / "real.tcl").write_text("""read_lef tiny.lef
read_def tiny.def
set ::ot_place_regions {{a ^cell 0.5 {} {} {} fence {3 0 7 0.8} {} exact}}
source place_regions.tcl
puts "FREE $pr_free PIECES $pr_pieces"
detailed_placement
check_placement -verbose
puts VERIFIED
""")
    shutil.copyfile(HERE / "place_regions.tcl", tmp_path / "place_regions.tcl")
    run = subprocess.run(["openroad", "-no_init", "-threads", "1", "-exit", "real.tcl"],
                         cwd=tmp_path, capture_output=True, text=True, timeout=60)
    assert run.returncode == 0, run.stdout + run.stderr
    assert "FREE 1.6 PIECES {3000 0 4000 800} {6000 0 7000 800}" in run.stdout
    assert "VERIFIED" in run.stdout
