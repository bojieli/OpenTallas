"""ROWLESS 12-24: plan key rowless_block -> three chained hooks.  The Tcl is run under tclsh against a small mock of the odb API (a core with one cut row)."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402

CFG = ("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\nexport PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl\n"
       "export POST_DETAIL_PLACE_TCL = /work/post_dpl_stnreach_chain.tcl\n")


def kit(tmp, cfg=CFG):
    (tmp / "config.mk").write_text(cfg)
    return tmp


def test_key_absent_writes_nothing_and_keeps_config_bytes(tmp_path):
    kit(tmp_path)
    before = (tmp_path / "config.mk").read_bytes()
    assert G.install_rowless_block(tmp_path, "t", {}) is None and G.install_rowless_block(tmp_path, "t", {"rowless_block": None}) is None
    assert (tmp_path / "config.mk").read_bytes() == before and sorted(p.name for p in tmp_path.iterdir()) == ["config.mk"]


def test_each_hook_chains_the_kits_own_hook_of_its_slot(tmp_path):
    kit(tmp_path)
    assert G.install_rowless_block(tmp_path, "t", {"rowless_block": {}}) == ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")
    pre, rel, post = [(tmp_path / n).read_text() for n in ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")]
    assert "source /work/face_flops.tcl" in pre and "source /work/dpl_unstick_chain.tcl" in rel and "source /work/post_dpl_stnreach_chain.tcl" in post
    assert "dpl_unstick" not in pre and "face_flops" not in rel and "@GBASE@" not in pre and "@DBASE@" not in rel and "@PCHAIN@" not in post and "@ENV@" not in pre + rel + post
    cfg = (tmp_path / "config.mk").read_text()
    for var, f in (("PRE_GLOBAL_PLACE_TCL", "pre"), ("PRE_DETAIL_PLACE_TCL", "release"), ("POST_DETAIL_PLACE_TCL", "post")):
        assert f"override export {var} = /work/rowless_block_{f}.tcl" in cfg
    assert "set ::env(OT_ROWLESS_MINW) 1.08" in pre and "set ::env(OT_ROWLESS_MAXN) 20000" in pre and "set ::env(OT_ROWLESS_FIXED) 1" in rel


def test_a_kit_without_hooks_has_nothing_to_chain_and_the_values_come_from_the_key(tmp_path):
    kit(tmp_path, "export X = 1\n")
    G.install_rowless_block(tmp_path, "t", {"rowless_block": {"minw_um": 2.16, "maxn": 50, "fixed": False}})
    pre, rel, post = [(tmp_path / n).read_text() for n in ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")]
    assert "source /work/" not in pre and "@GBASE@" not in pre and "@DBASE@" not in rel and "@PCHAIN@" not in post
    assert "OT_ROWLESS_MINW) 2.16" in pre and "OT_ROWLESS_MAXN) 50" in pre and "OT_ROWLESS_FIXED) 0" in rel


@pytest.mark.parametrize("bad", [{"minw_um": 0}, {"maxn": 0}, {"colour": 1}, "yes"])
def test_bad_values_are_refused(bad):
    with pytest.raises(ValueError):
        G.rowless_block_cfg({"rowless_block": bad})


MOCK = r"""
namespace eval ::ord {}
namespace eval ::odb {}
set ::created {}
set ::destroyed {}
set ::BLKS {}
set ::nbk 0
set ::PROP [dict create]
proc obj {name d} { set ::OBJ($name) $d; proc $name {m args} {
    set n [lindex [info level 0] 0]; if {[dict exists $::OBJ($n) $m]} { return [dict get $::OBJ($n) $m] }; error "$n: no method $m" } }
proc box {name x0 y0 x1 y1} { obj $name [list xMin $x0 xMax $x1 yMin $y0 yMax $y1] }
proc ::ord::get_db_block {} { return BLK }
proc BLK {m args} { switch -- $m {
  getDbUnitsPerMicron {return 1000} getCoreArea {return CORE} getRows {return $::ROWS} getInsts {return $::INSTS} getBlockages {return $::BLKS}
  default {error "BLK: no method $m"} } }
proc ::odb::dbBlockage_create {b x0 y0 x1 y1} { lappend ::created [list $x0 $y0 $x1 $y1]; set n BK[incr ::nbk]; box ${n}_bb $x0 $y0 $x1 $y1; obj $n [list getBBox ${n}_bb getId $::nbk]; lappend ::BLKS $n; return $n }
proc ::odb::dbBlockage_destroy {b} { lappend ::destroyed $b; set ::BLKS [lsearch -all -inline -not -exact $::BLKS $b] }
proc ::odb::dbStringProperty_find {b n} { if {[dict exists $::PROP $n]} { proc ::PROP_$n {m} "return \[dict get \$::PROP $n\]"; return ::PROP_$n }; return NULL }
proc ::odb::dbStringProperty_create {b n v} { dict set ::PROP $n $v; return ::PROP_$n }
proc ::odb::dbProperty_destroy {p} { dict unset ::PROP [string range $p 7 end] }
box CORE 0 0 100000 20000
proc row {name x0 y0 x1 y1} { box ${name}_bb $x0 $y0 $x1 $y1; obj $name [list getBBox ${name}_bb] }
row ROW0 0 0 40000 10000
row ROW1 60000 0 100000 10000
row ROW2 0 10000 100000 20000
set ::ROWS {ROW0 ROW1 ROW2}
set ::INSTS {}
proc check_placement {args} { puts "CHECK args=$args blks=[llength $::BLKS]"; if {[info exists ::CHECK_FAILS]} { error "DPL-0033" }; return 0 }
proc inst {name x0 y0 x1 y1 block status} { box ${name}_bb $x0 $y0 $x1 $y1; obj ${name}_m [list isBlock $block]
  obj $name [list getName $name getMaster ${name}_m getBBox ${name}_bb isPlaced 1 getPlacementStatus $status] }
"""


def run_tcl(script, tmp):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (tmp / "mock.tcl").write_text(MOCK + script)
    r = subprocess.run(["tclsh", str(tmp / "mock.tcl")], capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout, r.stderr


def run_ok(script, tmp):
    rc, out, err = run_tcl(script, tmp)
    assert rc == 0, out + err
    return out


def hooks(tmp, **key):
    kit(tmp, "export PRE_GLOBAL_PLACE_TCL = " + str(tmp / "kit_pre.tcl") + "\nexport PRE_DETAIL_PLACE_TCL = " + str(tmp / "kit_dpl.tcl")
        + "\nexport POST_DETAIL_PLACE_TCL = " + str(tmp / "kit_post.tcl") + "\n")
    for n in ("pre", "dpl", "post"):
        (tmp / f"kit_{n}.tcl").write_text(f'puts "KIT_{n.upper()}_RAN"\n')
    G.install_rowless_block(tmp, "t", {"rowless_block": key})
    return {n: (tmp / f"rowless_block_{n}.tcl").read_text().replace("/work/", str(tmp) + "/") for n in ("pre", "release", "post")}


def pre_run(tmp, minw=1.08, maxn=20000, setup=""):
    h = hooks(tmp, minw_um=minw, maxn=maxn)
    return run_ok(setup + h["pre"] + "\nputs \"CREATED $::created\"\n", tmp)


def test_pre_hook_blocks_exactly_the_cut_row_gap_and_runs_the_kits_hook_first(tmp_path):
    out = pre_run(tmp_path)
    assert out.index("KIT_PRE_RAN") < out.index("OT_ROWLESS core")
    assert "CREATED {40000 0 60000 10000}" in out and "created 1 blockage(s)" in out
    assert "core-rows-macros-blocked = 0.000 % of core" in out
    assert (tmp_path / "rowless_boxes.txt").read_text().split() == ["40000", "0", "60000", "10000"]


def test_a_row_segment_narrower_than_minw_counts_as_row_less(tmp_path):
    out = pre_run(tmp_path, minw=50.0)             # 50 um: the two 40 um row segments are too narrow to count, so the whole lower band is one blockage
    assert "CREATED {0 0 100000 10000}" in out and "created 1 blockage(s)" in out


@pytest.mark.parametrize("width,counts", [(1080, True), (1079, False), (1081, True)])
def test_a_row_of_exactly_minw_counts_as_rows_and_one_dbu_less_does_not(tmp_path, width, counts):
    """MINW 1.08 um = 1080 dbu: a row segment of exactly that width is a row, 1079 is not"""
    setup = f"row ROW0 0 0 {width} 10000\nrow ROW1 {width} 0 100000 10000\n"          # ROW0 is the segment under test, ROW1 the rest of the band
    out = pre_run(tmp_path, setup=setup)
    if counts:
        assert "created" not in out.replace("OT_ROWLESS created", "") and "CREATED \n" in out + "\n"
    else:
        assert "CREATED {0 0 1079 10000}" in out


CUT2 = "row ROW2 0 10000 40000 20000\n"      # the upper row is cut too: two blockages


def test_more_boxes_than_maxn_does_nothing_and_says_so(tmp_path):
    out = pre_run(tmp_path, maxn=2, setup=CUT2)
    assert "created 2 blockage(s)" in out and "{40000 0 60000 10000}" in out and "{40000 10000 100000 20000}" in out
    (tmp_path / "x").mkdir()
    out = pre_run(tmp_path / "x", maxn=1, setup=CUT2)
    assert "boxes exceeded: hook does nothing" in out and out.strip().endswith("CREATED")


MACRO = "inst M1 40000 0 60000 10000 1 PLACED\nset ::INSTS {M1}\n"


def test_area_under_a_macro_is_not_blocked(tmp_path):
    out = pre_run(tmp_path, setup=MACRO)
    assert "macros 200 " in out and out.strip().endswith("CREATED") and "core-rows-macros-blocked = 0.000 % of core" in out


def test_a_macro_sticking_out_of_the_core_is_clipped_on_every_side(tmp_path):
    # a macro 60000 wide centred on the gap and reaching beyond the core on the left, right, bottom and top: clipped to the core, so it covers the whole gap and nothing is blocked
    out = pre_run(tmp_path, setup="inst M1 -5000 -5000 105000 25000 1 PLACED\nset ::INSTS {M1}\n")
    assert out.strip().endswith("CREATED") and "macros 2000 " in out
    out = pre_run(tmp_path / "y" if (tmp_path / "y").mkdir() is None else tmp_path, setup="inst M1 50000 -5000 70000 25000 1 PLACED\nset ::INSTS {M1}\n")
    assert "CREATED {40000 0 50000 10000}" in out                      # macro covers x 50000-60000 of the gap (clipped in y to the core): the rest stays blocked


def test_a_macro_touching_a_band_edge_does_not_cover_the_neighbouring_band(tmp_path):
    # macro y 10000-20000 over the gap x 40000-60000: the lower band (y 0-10000) keeps its gap even though the macro's edge touches y = 10000
    out = pre_run(tmp_path, setup="inst M1 40000 10000 60000 20000 1 PLACED\nset ::INSTS {M1}\n")
    assert "CREATED {40000 0 60000 10000}" in out
    (tmp_path / "z").mkdir()
    out = pre_run(tmp_path / "z", setup="inst M1 40000 -10000 60000 0 1 PLACED\nset ::INSTS {M1}\n")        # below the core: no overlap with the band at y 0
    assert "CREATED {40000 0 60000 10000}" in out


def test_free_bands_with_the_same_x_extent_merge_into_one_blockage(tmp_path):
    out = pre_run(tmp_path, setup="row ROW2 0 10000 40000 20000\nrow ROW3 60000 10000 100000 20000\nset ::ROWS {ROW0 ROW1 ROW2 ROW3}\n")
    assert "CREATED {40000 0 60000 20000}" in out and "created 1 blockage(s)" in out          # one box over both bands, not two


def test_a_non_block_instance_is_not_a_macro(tmp_path):
    out = pre_run(tmp_path, setup="inst C1 40000 0 60000 10000 0 PLACED\nset ::INSTS {C1}\n")
    assert "CREATED {40000 0 60000 10000}" in out and "macros 0 " in out


def release_run(tmp, setup="", **key):
    h = hooks(tmp, **key)
    pre = run_ok(setup + h["pre"] + 'puts "PROP [dict get $::PROP ot_rowless_boxes]"\n', tmp)
    return h, pre


def test_the_record_of_the_pre_blockages_lives_in_the_database(tmp_path):
    h, out = release_run(tmp_path)
    assert "PROP 40000,0,60000,10000" in out


def test_release_destroys_only_its_own_blockages_then_runs_the_kits_hook(tmp_path):
    h = hooks(tmp_path, fixed=False)
    (tmp_path / "rowless_boxes.txt").write_text("40000 0 60000 10000\n")           # side file only (no property in this db)
    mock = "box BBB 1 3 2 4\nobj BKB {getBBox BBB getId 901}\nbox BBA 40000 0 60000 10000\nobj BKA {getBBox BBA getId 902}\nset ::BLKS {BKA BKB}\n"
    out = run_ok(mock + h["release"] + "\nputs \"DESTROYED $::destroyed\"\n", tmp_path)
    assert "released 1 blockage(s)" in out and "DESTROYED BKA" in out and "BKB" not in out.split("DESTROYED")[1]
    assert out.index("released") < out.index("KIT_DPL_RAN") and "off rows after global placement: 0 of 0" in out


def test_release_without_any_record_fails_loudly(tmp_path):
    """PR-REVIEW-2: a 3_5 run in a fresh kit dir (no side file) used to say 'released 0' and leave the blockages in the final db"""
    h = hooks(tmp_path, fixed=False)
    rc, out, err = run_tcl("box BBA 40000 0 60000 10000\nobj BKA {getBBox BBA getId 902}\nset ::BLKS {BKA}\n" + h["release"], tmp_path)
    assert rc != 0 and "no record of the ot_rowless_boxes blockages" in out + err and "KIT_DPL_RAN" not in out


def test_release_finds_the_record_in_the_database_when_the_side_file_is_gone(tmp_path):
    h = hooks(tmp_path)
    out = run_ok(h["pre"] + "\n" + "file delete -force " + str(tmp_path / "rowless_boxes.txt") + "\n" + h["release"] + '\nputs "BLKS [llength $::BLKS]"\n', tmp_path)
    assert "released 1 blockage(s)" in out


def test_a_blockage_that_cannot_be_destroyed_is_an_error(tmp_path):
    h = hooks(tmp_path, fixed=False)
    (tmp_path / "rowless_boxes.txt").write_text("40000 0 60000 10000\n")
    stuck = "box BBA 40000 0 60000 10000\nobj BKA {getBBox BBA getId 902}\nset ::BLKS {BKA}\nproc ::odb::dbBlockage_destroy {b} { }\n"
    rc, out, err = run_tcl(stuck + h["release"], tmp_path)
    assert rc != 0 and "remain after the release" in out + err


FIXED = ("inst TAP1 0 0 1000 1000 0 FIRM\ninst TAP2 0 1000 1000 2000 0 FIRM\ninst TAP3 5000 0 6000 1000 0 LOCKED\ninst FILL 9000 0 9500 1000 0 PLACED\n"
         "inst MAC 20000 0 30000 5000 1 FIRM\nset ::INSTS {TAP1 TAP2 TAP3 FILL MAC}\n")


def test_fixed_cells_become_merged_blockages_in_release_and_only_those_leave_in_post(tmp_path):
    h = hooks(tmp_path)
    out = run_ok(FIXED + h["pre"] + h["release"] + "\nputs \"AFTER_REL [llength $::BLKS]\"\n"
                 "box KIT 7 8 9 10\nobj KITBK {getBBox KIT getId 903}\nlappend ::BLKS KITBK\n" + h["post"] + "\nputs \"AFTER_POST $::BLKS\"\n", tmp_path)
    assert "fixed std cells 3 -> 2 blockage(s)" in out              # FIRM + LOCKED count, PLACED and block instances do not; TAP1+TAP2 merge vertically
    assert "{0 0 1000 2000} {5000 0 6000 1000}" in run_ok(FIXED + h["pre"] + h["release"] + '\nputs "CREATED $::created"\n', tmp_path)
    assert "AFTER_REL 2" in out and "removed 2 fixed-cell blockage(s)" in out
    assert "AFTER_POST KITBK" in out                                  # a blockage of the kit survives the post hook
    assert out.index("removed 2") < out.index("KIT_POST_RAN")


def test_fixed_off_makes_no_fixed_blockage_and_post_is_a_no_op(tmp_path):
    h = hooks(tmp_path, fixed=False)
    out = run_ok(FIXED + h["pre"] + h["release"] + h["post"], tmp_path)
    assert "fixed std cells" not in out and "removed 0 fixed-cell blockage(s)" in out


def test_post_without_a_record_fails_loudly_and_a_stuck_blockage_is_an_error(tmp_path):
    h = hooks(tmp_path)
    rc, out, err = run_tcl(h["post"], tmp_path)
    assert rc != 0 and "no record of the fixed-cell blockages" in out + err
    rc, out, err = run_tcl(FIXED + h["pre"] + h["release"] + "\nproc ::odb::dbBlockage_destroy {b} { }\n" + h["post"], tmp_path)
    assert rc != 0 and "remain after the post hook" in out + err


def test_the_last_band_is_clamped_to_the_core_top(tmp_path):
    # core 15000 high with a 10000 row pitch: the second band is only 5000 high, its blockage must end at the core top, not at 20000
    out = pre_run(tmp_path, setup="box CORE 0 0 100000 15000\nrow ROW2 0 10000 40000 15000\nrow ROW3 60000 10000 100000 15000\nset ::ROWS {ROW0 ROW1 ROW2 ROW3}\n")
    assert "CREATED {40000 0 60000 15000}" in out


# CHECK-ORDER 12-25: ORFS runs check_placement right after the legalizer, before the post hook; the old hook left its boxes over the fixed cells there (DPL-0033 with 0 violations)
def test_the_placement_check_sees_no_blockage_of_the_hook_and_runs_with_its_own_arguments_and_result(tmp_path):
    h = hooks(tmp_path)
    out = run_ok(FIXED + h["pre"] + h["release"] + '\nputs "RET [check_placement -verbose]"\nputs "AGAIN [check_placement]"\n' + h["post"], tmp_path)
    assert "CHECK args=-verbose blks=0" in out and "RET 0" in out and "CHECK args= blks=0" in out
    assert out.index("removed 2 fixed-cell blockage(s) before the placement check") < out.index("CHECK args=-verbose")
    assert out.count("before the placement check") == 1 and "removed 0 fixed-cell blockage(s) after detailed placement" in out


def test_a_real_placement_error_still_stops(tmp_path):
    h = hooks(tmp_path)
    rc, out, err = run_tcl(FIXED + "set ::CHECK_FAILS 1\n" + h["pre"] + h["release"] + "\ncheck_placement -verbose\nputs NOT_REACHED\n", tmp_path)
    assert rc != 0 and "DPL-0033" in err and "NOT_REACHED" not in out


def test_a_pin_register_released_by_the_kits_hook_gets_no_blockage_on_its_seat(tmp_path):
    h = hooks(tmp_path)
    (tmp_path / "kit_dpl.tcl").write_text('puts "KIT_DPL_RAN boxes=[llength $::BLKS]"\ninst TAP3 5000 0 6000 1000 0 PLACED\n')
    out = run_ok(FIXED + h["pre"] + "set ::created {}\n" + h["release"] + '\nputs "CREATED $::created"\n', tmp_path)
    assert "KIT_DPL_RAN boxes=0" in out and "CREATED {0 0 1000 2000}\n" in out


def test_a_foreign_blockage_with_the_box_of_a_fixed_cell_is_not_removed(tmp_path):
    h = hooks(tmp_path)
    foreign = "box FB 0 0 1000 2000\nobj FOREIGN {getBBox FB getId 950}\nlappend ::BLKS FOREIGN\n"
    out = run_ok(FIXED + foreign + h["pre"] + h["release"] + '\ncheck_placement\nputs "LEFT $::BLKS"\n' + h["post"], tmp_path)
    assert "LEFT FOREIGN\n" in out


def test_a_cell_fixed_or_released_after_the_boxes_were_laid_changes_nothing_in_what_is_removed(tmp_path):
    """the v2 hook derived the boxes again from the cells fixed at the end: boxes of cells released or moved since stayed in the database"""
    h = hooks(tmp_path)
    out = run_ok(FIXED + h["pre"] + h["release"] + "\ninst TAP3 7000 0 8000 1000 0 PLACED\ninst FILL 9000 0 9500 1000 0 FIRM\n" + h["post"] + '\nputs "LEFT [llength $::BLKS]"\n', tmp_path)
    assert "LEFT 0" in out


def test_a_blockage_that_vanished_or_stays_before_the_check_is_an_error(tmp_path):
    h = hooks(tmp_path)
    for broken in ("proc ::odb::dbBlockage_destroy {b} { }\n", "set ::BLKS [lrange $::BLKS 1 end]\n"):
        rc, out, err = run_tcl(FIXED + h["pre"] + h["release"] + "\n" + broken + "check_placement\nputs NOT_REACHED\n", tmp_path)
        assert rc != 0 and "NOT_REACHED" not in out and "OT_ROWLESS" in err
