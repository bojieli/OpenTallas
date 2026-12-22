"""CKPT-BLOCKS: a resumed ECO route must not write the checkpoint's temporary block rects into hei_routed.odb.

Measured failure (hd_lep0N i0_setup, resumed with --die-spots): 628 spots x 9 layers = 5652 obstructions left in the routed
database, REFUSED "pg_obstructions_left input 381553 output 387205" after the route had finished.

The resume branch of hold_eco_internal_route.tcl is RUN here (tclsh, the real script text, OpenROAD commands replaced by a small
obstruction model), so a mutant of the script is judged by what it writes, not by the words it contains.
"""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROUTE = HERE / "post_route_drv/hold_eco_internal_route.tcl"
GUARD = "source [file join [file dirname [info script]] eco_drt_guard.tcl]\n"

# the model: ::obs(id) = "layer x0 y0 x1 y1"; getObstructions lists ids ascending (database order)
MODEL = r"""
proc mk {id row} {
  set ::obs($id) $row
  proc o$id {m} "switch -- \$m { getBBox {return b$id} getId {return $id} default {error \"obstruction method \$m\"} }"
  proc b$id {m} "lassign \$::obs($id) l x0 y0 x1 y1; switch -- \$m { getTechLayer {return ly_\$l} xMin {return \$x0} yMin {return \$y0} xMax {return \$x1} yMax {return \$y1} default {error \"box method \$m\"} }"
}
foreach l {M2 M3 M4 M5 M8} { proc ly_$l {m} "if {\$m eq {getName}} { return $l }; error {layer method}" }
proc blk {m args} {
  switch -- $m {
    getObstructions { set r {}; foreach id [lsort -integer [array names ::obs]] { lappend r o$id }; return $r }
    findNet { return net_a }
    default { error "block method $m" }
  }
}
proc net_a {m} { switch -- $m { getGuides {return guide} getSigType {return SIGNAL} getName {return a} default {error "net method $m"} } }
proc tech {m} { if {$m eq "getLayers"} { return {} }; error "tech method $m" }
namespace eval odb { proc dbObstruction_destroy {o} { unset ::obs([string range $o 1 end]) } }
namespace eval ord { proc get_db_block {} { return blk }; proc get_db_tech {} { return tech } }
foreach cmd {read_liberty set_thread_count set_routing_layers set_global_routing_layer_adjustment} { proc $cmd {args} {} }
proc read_db {path} { source [file rootname $path].model }
proc write_db {path} {
  set fh [open $path w]
  foreach id [lsort -integer [array names ::obs]] { puts $fh "$id $::obs($id)" }
  close $fh
}
proc ot_eco_detailed_route {args} {
  puts "DRT-RAN"
  if {[info exists ::env(TEST_DRT_LEAVES)]} { mk 99 $::env(TEST_DRT_LEAVES) }
}
"""

# base: 1 and 2; temporary: 3 (same box and layer as base 2) and 4
CKPT_MODEL = "mk 1 {M8 0 100 500 140}\nmk 2 {M2 10 20 30 40}\nmk 3 {M2 10 20 30 40}\nmk 4 {M3 50 60 70 80}\n"
CKPT_FILE = "#base_obs 2\n#ckpt_obs 4\n3 M2 10 20 30 40\n4 M3 50 60 70 80\n"
BASE = ["1 M8 0 100 500 140", "2 M2 10 20 30 40"]


def run_resume(tmp_path, route=None, blocks=CKPT_FILE, model=CKPT_MODEL, env=None):
    """run the script's resume branch on a model checkpoint; -> (returncode, stdout, stderr, written rows or None)"""
    if shutil.which("tclsh") is None:
        pytest.skip("tclsh not installed")
    route = ROUTE.read_text() if route is None else route
    assert route.count(GUARD) == 1
    work = Path(tempfile_dir(tmp_path))
    (work / "ck").mkdir()
    (work / "out").mkdir()
    (work / "ck/hei_grt.model").write_text(model)
    (work / "ck/selected_nets.txt").write_text("a\n")
    if blocks is not None:
        (work / "ck/hei_blocks.tsv").write_text(blocks)
    (work / "libs").write_text("")
    (work / "cells").write_text("h\n")
    (work / "route.tcl").write_text(route.replace(GUARD, MODEL))
    e = {k: v for k, v in os.environ.items() if not k.startswith("OT_HEI_") and not k.startswith("TEST_DRT")}
    e.update(OT_HEI_IN="in.odb", OT_HEI_CELLS="cells", OT_HEI_OUT="out", OT_HEI_LIBS="libs", OT_HEI_GRT_IN="ck/hei_grt.odb")
    e.update(env or {})
    p = subprocess.run(["tclsh", "route.tcl"], cwd=work, capture_output=True, text=True, env=e)
    out = work / "out/hei_routed.odb"
    return p.returncode, p.stdout, p.stderr, (out.read_text().splitlines() if out.exists() else None)


_n = [0]


def tempfile_dir(tmp_path):
    _n[0] += 1
    d = tmp_path / ("run%d" % _n[0])
    d.mkdir()
    return d


def resume_failures(tmp_path, route=None):
    """every expectation on the resume branch; -> the list of those the given script text does not meet"""
    bad = []
    rc, out, err, rows = run_resume(tmp_path, route)
    if rc != 0 or rows != BASE:
        bad.append("good checkpoint: must write exactly the base objects %s, wrote %s (rc %s %s)" % (BASE, rows, rc, err.strip()[-200:]))
    elif "DRT-RAN" not in out or out.index("checkpoint block rects present") > out.index("DRT-RAN"):
        bad.append("good checkpoint: the rects must be judged before the detail route")
    rc, out, err, rows = run_resume(tmp_path, route, blocks=None)
    if rc == 0 or rows is not None or "DRT-RAN" in out or "no hei_blocks.tsv" not in err:
        bad.append("a checkpoint without hei_blocks.tsv must be refused before the detail route (rc %s rows %s)" % (rc, rows))
    rc, out, err, rows = run_resume(tmp_path, route, blocks="#base_obs 2\n#ckpt_obs 4\n3 M2 10 20 30 40\n4 M3 50 60 70 81\n")
    if rc == 0 or rows is not None or "DRT-RAN" in out:
        bad.append("a listed rect that differs from the object of that id must be refused before the detail route")
    rc, out, err, rows = run_resume(tmp_path, route, blocks="#base_obs 2\n#ckpt_obs 4\n3 M2 10 20 30 40\n7 M3 50 60 70 80\n")
    if rc == 0 or rows is not None or "DRT-RAN" in out:
        bad.append("a listed id that is not in the database must be refused before the detail route")
    rc, out, err, rows = run_resume(tmp_path, route, blocks="#base_obs 2\n#ckpt_obs 5\n3 M2 10 20 30 40\n4 M3 50 60 70 80\n")
    if rc == 0 or rows is not None or "DRT-RAN" in out:
        bad.append("a database whose obstruction count is not the one the file was written for must be refused before the detail route")
    rc, out, err, rows = run_resume(tmp_path, route, blocks="#base_obs 3\n#ckpt_obs 4\n3 M2 10 20 30 40\n4 M3 50 60 70 80\n")
    if rc == 0 or rows is not None or "DRT-RAN" in out:
        bad.append("a file whose counts cannot hold (ckpt - rects < base) must be refused before the detail route")
    rc, out, err, rows = run_resume(tmp_path, route, env={"TEST_DRT_LEAVES": "M4 1 2 3 4"})
    if rc == 0 or rows is not None or "obstruction count 3 != base 2" not in err:
        bad.append("an obstruction left behind by the detail route must fail the final count, nothing written (rc %s rows %s)" % (rc, rows))
    rc, out, err, rows = run_resume(tmp_path, route, blocks="#ckpt_obs 4\n3 M2 10 20 30 40\n4 M3 50 60 70 80\n")
    if rc == 0 or rows is not None or "DRT-RAN" in out:
        bad.append("a file without both counts must be refused")
    return bad


def test_resume_branch_meets_every_expectation(tmp_path):
    assert resume_failures(tmp_path) == []


def test_identical_base_obstruction_keeps_its_object(tmp_path):
    """temporary id 3 has the box and layer of base id 2: id 2 (the base OBJECT) must be the one that stays"""
    rc, out, err, rows = run_resume(tmp_path)
    assert rc == 0, err
    assert "2 M2 10 20 30 40" in rows and not any(r.startswith("3 ") for r in rows)


def _mut(route, old, new):
    assert route.count(old) == 1, old
    return route.replace(old, new)


@pytest.mark.parametrize("name,old,new", [
    ("strip off (the pre-fix resume)", "  set hei_ck_n [ot_hei_blocks_strip $blk $hei_ck_rows]\n", "  set hei_ck_n 0\n"),
    ("hei_blocks.tsv ignored", "  lassign [ot_hei_blocks_load $hei_ck] hei_ck_base hei_ck_obs hei_ck_rows\n",
     "  lassign [ot_hei_blocks_load $hei_ck] hei_ck_base hei_ck_obs hei_ck_rows\n  set hei_ck_rows {}\n"),
    ("final count check off", "  if {$hei_left != $hei_ck_base} { error", "  if {0} { error"),
    ("missing file accepted", "  if {![file exists $hei_ck]} {\n    error", "  if {0} {\n    error"),
    ("rect presence not judged before the route", "  ot_hei_blocks_match $blk $hei_ck_rows\n  puts \"OT_HEI_ROUTE checkpoint block rects present",
     "  puts \"OT_HEI_ROUTE checkpoint block rects present"),
    ("checkpoint count not judged", "  if {$hei_ck_have != $hei_ck_obs} { error", "  if {0} { error"),
    ("count arithmetic not judged", "  if {$hei_ck_obs - [llength $hei_ck_rows] < $hei_ck_base} { error", "  if {0} { error"),
    ("box and layer of the id not verified", "    if {[ot_hei_obs_key $byid($id)] ne [join [lrange $r 1 end] \" \"]} { error", "    if {0} { error"),
    ("takes the first object of that box instead of the id", "    lappend objs $byid($id)\n",
     "    foreach o2 [$blk getObstructions] { if {[ot_hei_obs_key $o2] eq [join [lrange $r 1 end] \" \"]} { lappend objs $o2; break } }\n"),
    ("counts optional in the file", "  if {$base eq \"\" || $ckpt eq \"\"} { error", "  if {0} { error"),
])
def test_resume_mutants_go_red(tmp_path, name, old, new):
    assert resume_failures(tmp_path, _mut(ROUTE.read_text(), old, new)), name


# ------------------------------------------------------------------------------------------------ the checkpoint side (non-resume route)
def test_save_writes_ids_and_both_counts(tmp_path):
    if shutil.which("tclsh") is None:
        pytest.skip("tclsh not installed")
    route = ROUTE.read_text()
    (tmp_path / "t.tcl").write_text(MODEL + route[:route.index(GUARD)] + CKPT_MODEL + "ot_hei_blocks_save ck.tsv 2 [llength [blk getObstructions]] {o3 o4}\n")
    p = subprocess.run(["tclsh", "t.tcl"], cwd=tmp_path, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert (tmp_path / "ck.tsv").read_text() == CKPT_FILE      # the file the resume tests read is the file the route writes


def check_checkpoint_wiring(route):
    try:
        i_save = route.index("ot_hei_blocks_save $out/hei_blocks.tsv $hei_base_obs [llength [$blk getObstructions]] $hei_blocks\n")
        i_ck = route.index("write_db $out/hei_grt.odb\n")
        i_drt = route.index("ot_eco_detailed_route", i_ck)
        i_base = route.index("set hei_base_obs [llength [$blk getObstructions]]")
        i_create = route.index("odb::dbObstruction_create")
    except ValueError as e:
        return ["missing step: %s" % e]
    bad = []
    if not i_base < i_create:
        bad.append("the base count must be taken before any temporary rect is laid")
    if not i_create < i_save < i_ck < i_drt:
        bad.append("hei_blocks.tsv must be written after the rects exist and BEFORE the checkpoint database (a checkpoint never exists without it)")
    return bad


def test_checkpoint_wiring():
    route = ROUTE.read_text()
    assert check_checkpoint_wiring(route) == []
    save = "ot_hei_blocks_save $out/hei_blocks.tsv $hei_base_obs [llength [$blk getObstructions]] $hei_blocks\n"
    assert check_checkpoint_wiring(_mut(route, save, ""))                                                   # never written
    assert check_checkpoint_wiring(_mut(route, save + "write_db $out/hei_grt.odb\n", "write_db $out/hei_grt.odb\n" + save))   # written after the database
