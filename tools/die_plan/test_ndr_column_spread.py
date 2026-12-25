"""ndr_column_spread.tcl (PV-CONG 12-05 free mode; KV-PV2NE 12-15 legalize mode): static checks, and a synthetic stacked-column
database run in OpenROAD (asap7 platform of the ORFS image; skipped without docker / the image).
    python3 -m pytest -q tools/die_plan/test_ndr_column_spread.py"""
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

D = Path(__file__).resolve().parent
TCL = D / "ndr_column_spread.tcl"
IMAGE = os.environ.get("OT_TEST_ORFS_IMAGE", "openroad/orfs:asap7lock")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef"


def test_tcl_parses_and_free_body_is_the_12_05_body():
    src = TCL.read_text()
    if shutil.which("tclsh"):
        r = subprocess.run(["tclsh"], input="puts [info complete [read [open %s]]]\n" % TCL, capture_output=True, text=True)
        assert r.stdout.strip() == "1", r.stdout + r.stderr
    free = src[src.index("proc run_free {} {"):src.index("proc envv")]
    # the 12-05 free-mode semantics: 0.864 um steps, k < 16, +x only, the original report tag
    assert "set step [expr {int(0.864 * $dbu)}]" in free and "$k < 16" in free
    assert "set nc [expr {$c + ($k * $step) / $col}]" in free
    assert 'puts "OT_NDRCOL: [llength $pairs] same-column NDR clock pairs' in free


def test_env_values_are_taken_as_text_and_no_hardcoded_halo_in_legalize():
    src = TCL.read_text()
    leg = src[src.index("proc envv"):]
    assert "proc envv {k d} { if {[info exists ::env($k)] && $::env($k) ne \"\"} { return $::env($k) }; return $d }" in leg
    assert "2.16" not in leg                               # halos come from the kit's row segments
    assert "getRows" in leg and "rseg" in leg
    assert "-max_displacement $disp" in leg and "set_placement_padding -global -left $pad -right $pad" in leg
    assert "CELL_PAD_IN_SITES_DETAIL_PLACEMENT" in leg
    assert "re-count after detailed_placement" in leg and "check_placement" in leg
    assert "OT_S1" not in src


# ------------------------------------------------------------------------------------------------ synthetic OpenROAD database
SYNTH = r'''
read_lef %(plat)s/asap7_tech_1x_201209.lef
read_lef %(plat)s/asap7sc7p5t_28_R_1x_220121a.lef
set db [ord::get_db]; set tech [$db getTech]
set chip [odb::dbChip_create $db $tech]
set blk [odb::dbBlock_create $chip top]
set dbu [$tech getDbUnitsPerMicron]
proc u {x} { return [expr {int(round($x * $::dbu))}] }
$blk setDieArea [odb::new_Rect 0 0 [u 60] [u 60]]
set lib [lindex [$db getLibs] 0]
set site ""
foreach l [$db getLibs] { foreach s [$l getSites] { if {[$s getName] eq "asap7sc7p5t"} { set site $s } } }
set sw [$site getWidth]; set sh [$site getHeight]
set nsite [expr {[u 60] / $sw}]
for {set r 0} {$r < [u 60] / $sh} {incr r} {
  odb::dbRow_create $blk row$r $site 0 [expr {$r * $sh}] [expr {$r % 2 ? "MX" : "R0"}] HORIZONTAL $nsite $sw
}
$blk setCoreArea [odb::new_Rect 0 0 [expr {$nsite * $sw}] [expr {([u 60] / $sh) * $sh}]]
set buf [$db findMaster BUFx24_ASAP7_75t_R]
set fill [$db findMaster BUFx2_ASAP7_75t_R]
set ndr [odb::dbTechNonDefaultRule_create $blk ot_test_ndr]
proc mk {name m x row st} {
  set i [odb::dbInst_create $::blk $m $name]
  $i setOrient [expr {$row % 2 ? "MX" : "R0"}]
  $i setLocation [expr {int($x / $::sw) * $::sw}] [expr {$row * $::sh}]
  $i setPlacementStatus $st
  return $i
}
proc pair {n x r0 r1 st} {
  set a [mk a$n $::buf $x $r0 $st]; set b [mk b$n $::buf $x $r1 $st]
  set net [odb::dbNet_create $::blk n$n]; $net setSigType CLOCK; $net setNonDefaultRule $::ndr
  [$a findITerm Y] connect $net; [$b findITerm A] connect $net
}
# 10 stacked same-column NDR pairs at x = 20 um, spans rows 2k .. 2k+40 (all overlap: peak 10)
for {set k 0} {$k < 10} {incr k} { pair $k [u 20] [expr {2 * $k}] [expr {2 * $k + 40}] PLACED }
# one FIRM stacked pair in the same column: never moved
pair 99 [u 20] 30 60 FIRM
# packed filler right of the column (free mode has no free site within 16 x 0.864 um there)
for {set r 0} {$r < 80} {incr r} {
  set x [expr {int([u 20] / $sw) * $sw + [$buf getWidth]}]
  while {$x < [u 36]} {
    mk f${r}_$x $fill $x $r PLACED
    set x [expr {$x + [$fill getWidth]}]
  }
}
write_db /work/synth.odb
exit
'''

RUN = r'''
read_lef %(plat)s/asap7_tech_1x_201209.lef
read_lef %(plat)s/asap7sc7p5t_28_R_1x_220121a.lef
read_db /work/synth.odb
set blk [ord::get_db_block]
set firm0 [[$blk findInst a99] getLocation]
%(pre)s
if {[catch {source /work/ndr_column_spread.tcl} err]} { puts "SPREAD_ERROR $err" }
puts "FIRM_SAME [expr {[[$blk findInst a99] getLocation] eq $firm0}]"
exit
'''


def _docker_ok():
    if not shutil.which("docker"):
        return False
    r = subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True)
    return r.returncode == 0


needs_or = pytest.mark.skipif(not _docker_ok(), reason="docker or %s not available" % IMAGE)


def _run(tmp_path, env, pre=""):
    w = tmp_path / "w"
    if not (w / "synth.odb").exists():
        w.mkdir(exist_ok=True)
        shutil.copy(TCL, w / "ndr_column_spread.tcl")
        (w / "synth.tcl").write_text(SYNTH.replace("%(plat)s", PLAT))
        r = subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/work" % w, IMAGE,
                            OPENROAD, "-no_init", "-exit", "/work/synth.tcl"], capture_output=True, text=True, timeout=600)
        assert (w / "synth.odb").exists(), r.stdout[-3000:] + r.stderr[-3000:]
    (w / "run.tcl").write_text(RUN.replace("%(plat)s", PLAT).replace("%(pre)s", pre))
    args = ["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/work" % w]
    for k, v in env.items():
        args += ["-e", "%s=%s" % (k, v)]
    r = subprocess.run(args + [IMAGE, OPENROAD, "-no_init", "-exit", "/work/run.tcl"], capture_output=True, text=True, timeout=600)
    return r.stdout + r.stderr


@needs_or
def test_free_mode_keeps_a_packed_column(tmp_path):
    out = _run(tmp_path, {})
    m = re.search(r"OT_NDRCOL: (\d+) same-column NDR clock pairs, (\d+) pairs shifted, (\d+) left stacked \(cap 2 per column\)", out)
    assert m, out[-3000:]
    assert int(m[1]) == 10 and int(m[3]) > 0              # packed: free mode cannot spread it all
    assert "FIRM_SAME 1" in out and "SPREAD_ERROR" not in out


@needs_or
def test_legalize_mode_spreads_and_recounts(tmp_path):
    out = _run(tmp_path, {"OT_NDRCOL_MODE": "legalize"})
    m = re.search(r"OT_NDRCOL \(legalize\) pass 1: (\d+) same-column NDR clock pairs \(peak overlap (\d+)\), (\d+) pairs shifted, (\d+) left stacked", out)
    assert m, out[-3000:]
    assert int(m[1]) == 10 and int(m[2]) == 10 and int(m[4]) == 0      # the FIRM pair is neither moved nor counted
    assert "SPREAD_ERROR" not in out, out[-3000:]
    m = re.search(r"OT_NDRCOL legalized: \d+ cells moved \(\d+ shifted buffers included\), max displacement [\d.]+ um; "
                  r"same-column NDR pairs: peak overlap (\d+) \(cap 2\), columns over cap 0", out)
    assert m and int(m[1]) <= 2, out[-3000:]
    assert "FIRM_SAME 1" in out


@needs_or
def test_legalize_mode_errors_when_legalization_restacks(tmp_path):
    # a legalizer that puts every held (shifted) buffer back into the x = 20 um column: the re-count must refuse it
    pre = r'''
rename detailed_placement ot_test_dpl_orig
proc detailed_placement {args} {
  foreach i [[ord::get_db_block] getInsts] {
    if {[$i getPlacementStatus] eq "FIRM" && [string match {[ab][0-9]} [$i getName]]} {
      lassign [$i getLocation] x y; $i setPlacementStatus PLACED; $i setLocation [lindex [[[ord::get_db_block] findInst a99] getLocation] 0] $y; $i setPlacementStatus FIRM
    }
  }
}
'''
    out = _run(tmp_path, {"OT_NDRCOL_MODE": "legalize", "OT_NDRCOL_PASSES": "1"}, pre)
    assert "SPREAD_ERROR OT_NDRCOL re-count after detailed_placement: columns over cap 2" in out, out[-3000:]
