"""CKPT-BLOCKS: a resumed ECO route must not write the checkpoint's temporary block rects into hei_routed.odb.

Measured failure (hd_lep0N i0_setup, resumed with --die-spots): 628 spots x 9 layers = 5652 obstructions left in the routed
database, REFUSED "pg_obstructions_left input 381553 output 387205" after the route had finished.
The procs are run for real in tclsh against a small obstruction model; the wiring of the route script is checked with mutants.
"""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROUTE = HERE / "post_route_drv/hold_eco_internal_route.tcl"
GUARD = "source [file join [file dirname [info script]] eco_drt_guard.tcl]\n"

MODEL = r"""
# obstruction model: ::obs(id) = "layer x0 y0 x1 y1"
proc mk {id row} {
  set ::obs($id) $row
  proc o$id {m} "switch -- \$m { getBBox {return b$id} default {error \"obstruction method \$m\"} }"
  proc b$id {m} "lassign \$::obs($id) l x0 y0 x1 y1; switch -- \$m { getTechLayer {return ly_\$l} xMin {return \$x0} yMin {return \$y0} xMax {return \$x1} yMax {return \$y1} default {error \"box method \$m\"} }"
}
foreach l {M2 M3 M4 M5 M8} { proc ly_$l {m} "if {\$m eq {getName}} { return $l }; error {layer method}" }
proc blk {m} {
  if {$m eq "getObstructions"} { set r {}; foreach id [lsort -integer [array names ::obs]] { lappend r o$id }; return $r }
  if {$m eq "getDbUnitsPerMicron"} { return 1000 }
  error "block method $m"
}
namespace eval odb { proc dbObstruction_destroy {o} { unset ::obs([string range $o 1 end]) } }
"""


def procs(text=None):
    """the proc block of the route script (everything above the eco_drt_guard source line)"""
    text = ROUTE.read_text() if text is None else text
    return text[:text.index(GUARD)]


def tcl(tmp_path, body, text=None, env=None):
    if shutil.which("tclsh") is None:
        pytest.skip("tclsh not installed")
    script = tmp_path / "t.tcl"
    script.write_text(MODEL + procs(text) + body)
    import os
    e = dict(os.environ)
    for k in list(e):
        if k.startswith("OT_HEI_"):
            del e[k]
    e.update(env or {})
    return subprocess.run(["tclsh", str(script)], cwd=tmp_path, capture_output=True, text=True, env=e)


# base: one permanent obstruction that is IDENTICAL to a temporary spot rect, plus an unrelated one; temporary: 2 spots x 2 layers
BASE_AND_TEMP = """
mk 1 {M8 0 100 500 140}
mk 2 {M2 10 20 30 40}
mk 3 {M2 10 20 30 40}
mk 4 {M3 10 20 30 40}
mk 5 {M2 50 60 70 80}
mk 6 {M3 50 60 70 80}
"""


def test_save_then_strip_restores_the_base_set(tmp_path):
    p = tcl(tmp_path, BASE_AND_TEMP + """
ot_hei_blocks_save ck.tsv 2 {o3 o4 o5 o6}
lassign [ot_hei_blocks_load ck.tsv] base rects
puts "base $base rects [llength $rects]"
puts "removed [ot_hei_blocks_strip blk $rects]"
foreach id [lsort -integer [array names ::obs]] { puts "left $id $::obs($id)" }
""")
    assert p.returncode == 0, p.stderr
    out = p.stdout.splitlines()
    assert out[0] == "base 2 rects 4" and out[1] == "removed 4"
    # exactly the base count is left, and the permanent twin of the spot rect is still there
    assert sorted(l.split(" ", 2)[2] for l in out[2:]) == ["M2 10 20 30 40", "M8 0 100 500 140"]
    assert (tmp_path / "ck.tsv").read_text().splitlines() == ["#base_obs 2", "M2 10 20 30 40", "M3 10 20 30 40", "M2 50 60 70 80", "M3 50 60 70 80"]


def test_strip_fails_closed_and_removes_nothing_when_a_rect_is_absent(tmp_path):
    p = tcl(tmp_path, BASE_AND_TEMP + """
if {[catch {ot_hei_blocks_strip blk {{M2 50 60 70 80} {M4 1 2 3 4}}} msg]} { puts "ERR $msg" }
puts "left [llength [blk getObstructions]]"
""")
    assert p.returncode == 0, p.stderr
    assert "ERR OT_HEI_ROUTE 1 temporary block rect(s) of the checkpoint are not in its database" in p.stdout
    assert p.stdout.strip().endswith("left 6")


def test_old_checkpoint_rows_come_from_the_block_inputs(tmp_path):
    (tmp_path / "spots.tsv").write_text("x0\ty0\tx1\ty1\n0.010 0.020 0.030 0.040\n0.050\t0.060\t0.070\t0.080\n")
    d = tmp_path / "blk"
    d.mkdir()
    (d / "block_M5.tsv").write_text("1.0 2.0 3.0 4.0\n")
    (d / "notes.txt").write_text("9 9 9 9\n")
    p = tcl(tmp_path, BASE_AND_TEMP + """
mk 7 {M5 1000 2000 3000 4000}
set rects [ot_hei_block_rects [blk getDbUnitsPerMicron]]
puts "rows [llength $rects]"
puts "removed [ot_hei_blocks_strip blk $rects] left [llength [blk getObstructions]]"
""", env={"OT_HEI_BLOCK_TSV": str(tmp_path / "spots.tsv"), "OT_HEI_BLOCK_LAYERS": "M2 M3", "OT_HEI_BLOCK_DIR": str(d)})
    assert p.returncode == 0, p.stderr
    assert p.stdout.splitlines() == ["rows 5", "removed 5 left 2"]


def test_unreadable_checkpoint_row_is_refused(tmp_path):
    (tmp_path / "ck.tsv").write_text("#base_obs 2\nM2 10 20 30\n")
    p = tcl(tmp_path, "ot_hei_blocks_load ck.tsv\n")
    assert p.returncode != 0 and "unreadable row" in p.stderr


def test_leaky_strip_goes_red(tmp_path):
    """the behaviour test must notice a strip that destroys nothing (the pre-fix resume)"""
    text = ROUTE.read_text().replace("foreach o $kill { odb::dbObstruction_destroy $o }", "")
    p = tcl(tmp_path, BASE_AND_TEMP + """
ot_hei_blocks_strip blk {{M2 10 20 30 40} {M3 10 20 30 40} {M2 50 60 70 80} {M3 50 60 70 80}}
puts "left [llength [blk getObstructions]]"
""", text=text)
    assert p.stdout.strip() == "left 6"      # the mutant leaks all four; the real proc leaves 2 (first test)


# ------------------------------------------------------------------------------------------------ the route script wiring
def check_wiring(route):
    bad = []
    try:
        i_ck = route.index("write_db $out/hei_grt.odb\n")
        i_save = route.index("ot_hei_blocks_save $out/hei_blocks.tsv $hei_base_obs $hei_blocks\n", i_ck)
        i_drt = route.index("ot_eco_detailed_route", i_ck)
        resume = route[route.index("if {$resume} {"):route.index("set fh [open $::env(OT_HEI_CELLS) r]")]
        r_drt = resume.index("ot_eco_detailed_route")
        r_strip = resume.index("set hei_ck_n [ot_hei_blocks_strip $blk $hei_ck_rects]")
        r_write = resume.index("write_db $out/hei_routed.odb")
    except ValueError as e:
        return ["missing step: %s" % e]
    if not i_ck < i_save < i_drt:
        bad.append("the checkpoint's block rects must be written right after hei_grt.odb, before the detail route can fail")
    if not r_drt < r_strip < r_write:
        bad.append("the resume must remove the checkpoint's block rects after its detail route and before the final write")
    if "lassign [ot_hei_blocks_load $hei_ck] hei_ck_base hei_ck_rects" not in resume:
        bad.append("the resume must read hei_blocks.tsv of the checkpoint")
    if "set hei_ck_rects [ot_hei_block_rects [$blk getDbUnitsPerMicron]]" not in resume:
        bad.append("a checkpoint without hei_blocks.tsv must get its rects from the run's block inputs")
    if 'if {$hei_ck_base ne "" && $hei_left != $hei_ck_base} { error' not in resume:
        bad.append("the resumed database must hold exactly the base obstruction count")
    return bad


def test_wiring_is_complete():
    assert check_wiring(ROUTE.read_text()) == []


def test_wiring_mutants_go_red():
    route = ROUTE.read_text()

    def mutate(old, new):
        assert route.count(old) == 1, old
        return route.replace(old, new)
    assert check_wiring(mutate("ot_hei_blocks_save $out/hei_blocks.tsv $hei_base_obs $hei_blocks\n", ""))            # checkpoint names no rects
    assert check_wiring(mutate("  set hei_ck_n [ot_hei_blocks_strip $blk $hei_ck_rects]\n", "  set hei_ck_n 0\n"))    # the pre-fix resume
    assert check_wiring(mutate('  if {$hei_ck_base ne "" && $hei_left != $hei_ck_base} { error', "  if {0} { error"))  # count never judged
    assert check_wiring(mutate("    set hei_ck_rects [ot_hei_block_rects [$blk getDbUnitsPerMicron]]\n", "    set hei_ck_rects {}\n"))  # old checkpoints leak
