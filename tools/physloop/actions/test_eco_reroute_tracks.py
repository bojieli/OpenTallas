"""ER-TRACKS (STACK-TOOLS 12-12): eco_reroute.tcl widens guides that hold no track of their layer (QC tile databases: DRT-0406
"No vertical tracks found in (a, b) for layer M13", 569 nm windows, M13 pitch 720 nm).  The procs between the ER-TRACKS markers run in
tclsh on mock odb objects."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("eco_reroute.tcl")

MOCK = r"""
proc mklayer {name level dir} {
  set ::L($name) [list $name $level $dir]
  proc ::lay_$name {op args} [string map [list @N $name] {
    lassign $::L(@N) n lv d
    switch $op { getName {return $n} getRoutingLevel {return $lv} getDirection {return $d} }
  }]
}
mklayer M3 3 VERTICAL
mklayer M13 13 VERTICAL
mklayer M12 12 HORIZONTAL
# M13: one vertical pattern, 100 tracks, pitch 720; M3: none; M12 horizontal: pitch 500 from 0
proc ::grid13 {op args} { switch $op { getNumGridPatternsX {return 1} getNumGridPatternsY {return 0} getGridPatternX {return {0 100 720}} } }
proc ::grid12 {op args} { switch $op { getNumGridPatternsX {return 0} getNumGridPatternsY {return 1} getGridPatternY {return {0 100 500}} } }
proc ::blk {op args} {
  switch $op {
    findTrackGrid { set n [[lindex $args 0] getName]; if {$n eq "M13"} {return ::grid13}; if {$n eq "M12"} {return ::grid12}; return NULL }
    getNets {return ::net1}
  }
}
proc mkrect {name x0 y0 x1 y1} { set ::R($name) [list $x0 $y0 $x1 $y1]; proc ::$name {op} {
  upvar 0 ::R([lindex [info level 0] 0]) r
  switch $op { xMin {return [lindex $r 0]} yMin {return [lindex $r 1]} xMax {return [lindex $r 2]} yMax {return [lindex $r 3]} } } }
set ::guides {}
proc mkguide {name layer x0 y0 x1 y1} {
  mkrect box_$name $x0 $y0 $x1 $y1
  set ::GL($name) $layer; set ::GB($name) box_$name
  proc ::$name {op args} [string map [list @G $name] {
    switch $op { getLayer {return ::lay_$::GL(@G)} getBox {return $::GB(@G)} getViaLayer {return ::lay_$::GL(@G)} isCongested {return 0} } }]
  lappend ::guides ::$name
}
mkguide g_narrow M13 100 0 669 5000
mkguide g_ok M13 700 0 800 5000
mkguide g_none M3 100 0 150 5000
mkguide g_h M12 0 1100 5000 1190
proc ::net1 {op args} { switch $op { getGuides {return $::guides} } }
namespace eval odb {
  proc new_Rect {a b c d} { return [list $a $b $c $d] }
  proc dbGuide_create {net l v r c} { lappend ::created [list [$l getName] $r] }
  proc dbGuide_destroy {g} { lappend ::destroyed $g }
}
set ::created {}; set ::destroyed {}
"""


def _procs():
    s = TCL.read_text()
    m = re.search(r"# ER-TRACKS BEGIN.*?# ER-TRACKS END", s, re.S)
    assert m, "ER-TRACKS block missing in eco_reroute.tcl"
    return m.group(0)


def _run(tmp_path, body):
    f = tmp_path / "t.tcl"
    f.write_text(MOCK + _procs() + "\n" + body)
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout.splitlines()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_track_in_window(tmp_path):
    out = _run(tmp_path, r"""
set p [er_track_patterns ::blk ::lay_M13]
puts [er_track_in_window $p 100 669]
puts [er_track_in_window $p 700 800]
puts [er_track_in_window $p 721 1439]
puts [er_track_in_window {} 0 10]
""")
    assert out[0] == "0 720"        # 569 nm window between tracks 0 and 720: nearest is 720
    assert out[1] == "1 {}"         # the track at 720 lies inside 700..800
    assert out[2] == "0 720" or out[2] == "0 1440"
    assert out[3] == "0 {}"


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_widen_only_trackless_guides(tmp_path):
    out = _run(tmp_path, r"""
puts [er_widen_trackless_guides ::blk]
puts $::created
puts $::destroyed
""")
    assert out[0] == "2"            # the narrow M13 guide and the horizontal M12 guide (1100..1190 has no track of pitch 500)
    assert "::g_narrow" in out[2] and "::g_h" in out[2]
    assert "::g_ok" not in out[2] and "::g_none" not in out[2]      # a guide with a track inside / on a layer without tracks stays
    assert "M13 {100 0 721 5000}" in out[1]


def test_session_widens_before_detailed_route():
    s = TCL.read_text()
    assert s.index("er_widen_trackless_guides $blk") < s.index("detailed_route -droute_end_iter")
    assert "ER-TRACKS: $er_widened guides held no track" in s
