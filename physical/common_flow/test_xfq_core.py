"""xfq_core.tcl oxq_place under a router box density cap: every lane box it takes must be fillable (c1x t3, GPL-0301 at 485%)."""
import shutil
import subprocess
from pathlib import Path

import pytest

CORE = Path(__file__).with_name("xfq_core.tcl")

# Stub database, 400 x 400 um router box capped at 20 %.  5 x 5 um fixed cells on a 10 um pitch (25 % cover) fill x < 300, where the
# sources are; beyond that the box is clear.  Each lane has 276 um2 of registers.
STUB = r"""
source {%(core)s}
set ::oxq_u 1.0; set ::oxq_b block; set ::oxq_box {0 0 400 400}
proc box {a b c d m} { switch $m { xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
set insts {}
proc inst {name a b c d fixed} { interp alias {} $name {} instm $a $b $c $d $fixed; return $name }
proc instm {a b c d fixed m} { switch $m { getBBox { set n bb_${a}_${b}_${c}_${d}; interp alias {} $n {} box $a $b $c $d; return $n } isFixed {return $fixed} getMaster {return master} } }
proc master {m} { switch $m { getWidth {return 1.0} getHeight {return %(h)s} isBlock {return 0} } }
for {set x 0} {$x < 300} {incr x 10} { for {set y 0} {$y < 400} {incr y 10} { lappend insts [inst f${x}_$y $x $y [expr {$x+5}] [expr {$y+5}] 1] } }
proc capm {m} { switch $m { isSoft {return 0} getMaxDensity {return 20.0} getBBox { interp alias {} capbb {} box 0 0 400 400; return capbb } } }
proc block {m} { switch $m { getBlockages {return capm} getInsts {return $::insts} } }
for {set l 0} {$l < 5} {incr l} {
  set ::oxq_s($l) [inst s$l 50 [expr {60+70*$l}] 51 [expr {61+70*$l}] 0]
  set ::oxq_m($l) {}; for {set k 0} {$k < 276} {incr k} { lappend ::oxq_m($l) [inst m${l}_$k 0 0 1 1 0] }
}
oxq_place
set fx {}; foreach i $::insts { set q [$i getBBox]; lappend fx [list [$q xMin] [$q yMin] [$q xMax] [$q yMax]] }
for {set l 0} {$l < 5} {incr l} {
  lassign $::oxq_pl($l) a b c d; set a2 [expr {($c-$a)*($d-$b)}]; set fa 0.0
  foreach q $fx { lassign $q p0 p1 p2 p3; set fa [expr {$fa+max(0.0,min($c,$p2)-max($a,$p0))*max(0.0,min($d,$p3)-max($b,$p1))}] }
  puts "UTIL [expr {276*%(h)s/max(1e-9,0.2*$a2-$fa)}]"
}
"""


def run(tmp_path, height):
    tcl = shutil.which("tclsh")
    if not tcl:
        pytest.skip("no tclsh")
    script = tmp_path / "t.tcl"
    script.write_text(STUB % {"core": CORE, "h": height})
    return subprocess.run([tcl, str(script)], capture_output=True, text=True, timeout=120)


def test_lane_boxes_fit_under_the_density_cap(tmp_path):
    r = run(tmp_path, 1.0)
    assert r.returncode == 0, r.stderr
    util = [float(line.split()[1]) for line in r.stdout.splitlines() if line.startswith("UTIL")]
    assert len(util) == 5 and max(util) <= 1.0, util


def test_stops_when_nothing_fits(tmp_path):
    r = run(tmp_path, 300.0)    # registers larger than what the capped router box can hold
    assert r.returncode != 0 and "OT_XFQ STOP no free place" in r.stderr
