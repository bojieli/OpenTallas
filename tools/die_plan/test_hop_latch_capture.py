"""HOPLATCH-CAPTURE-SIDE (TOOL-STAGEBAL 11-29, FABLE-KV-PV-CLKRST Row F): hop_latch_leaf.tcl seats a hop lockup latch at the
capture end, on the capture flop's leaf, when launch -> capture exceeds OT_HOP_LATCH_CAPTURE_UM.  The seat choice (hll_capture)
runs in plain tclsh against mock odb objects.
    python3 -m pytest -q tools/die_plan/test_hop_latch_capture.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "hop_latch_leaf.tcl"

MOCK = r'''
# mock odb: objects are procs dispatching on a method name; state in ::o($obj,$field)
proc mk {name fields} { foreach {k v} $fields { set ::o($name,$k) $v }; proc $name {m args} "mcall $name \$m \$args" }
proc mcall {obj m a} {
  switch $m {
    getITerms { return $::o($obj,iterms) } getBTerms { return $::o($obj,bterms) } getMTerm { return $::o($obj,mterm) }
    getName { return $::o($obj,name) } getInst { return $::o($obj,inst) } getNet { return $::o($obj,net) }
    getMaster { return $::o($obj,master) } isBlock { return $::o($obj,block) } getLocation { return $::o($obj,loc) }
    isInputSignal { return [expr {$::o($obj,dir) eq "in"}] } isOutputSignal { return [expr {$::o($obj,dir) eq "out"}] }
    getAvgXY { return [list 1 {*}$::o($obj,loc)] } getBBox { return $::o($obj,bbox) }
    xMin { return [lindex $::o($obj,r) 0] } yMin { return [lindex $::o($obj,r) 1] } xMax { return [lindex $::o($obj,r) 2] } yMax { return [lindex $::o($obj,r) 3] }
  }
}
foreach m {DFF BUF DLL MAC} { mk M$m [list name [string map {DFF DFFHQNx2 BUF BUFx2 DLL DLLx2 MAC sram} $m] block [expr {$m eq "MAC"}]] }
foreach t {Q CLK D A Y} { mk T$t [list name $t] }
proc flop {n x y ck} { mk $n [list name $n master MDFF loc [list $x $y] iterms [list $n.D $n.CLK]]
  mk $n.D [list mterm TD inst $n dir in net NULL loc [list $x $y]]; mk $n.CLK [list mterm TCLK inst $n dir in net $ck loc [list $x $y]] }
proc net {n iterms {bterms {}}} { mk $n [list iterms $iterms bterms $bterms] }
mk CK1 {name ck1}; mk CK2 {name ck2}; mk CK3 {name ck3}
flop F 0 0 CK1
mk L {name u_fl_x master MDLL loc {0 0} iterms {L.Q L.CLK}}
mk L.Q {mterm TQ inst L dir out net NQ loc {0 0}}
mk L.CLK {mterm TCLK inst L dir in net CK1 loc {0 0}}
proc case {body} { uplevel #0 $body; puts [hll_capture L F $::lim $::spread] }
set lim 150000; set spread 150000
'''


def run(script):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    src = TCL.read_text()
    body = src[src.index("proc hll_clk"):src.index("proc hop_latch_leaf")]
    r = subprocess.run(["tclsh"], input=MOCK + body + script, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.split("\n")


def test_far_capture_flop_takes_capture_seat_and_leaf():
    out = run("flop C 400000 0 CK2\nnet NQ {C.D}\nset ::o(C.D,net) NQ\ncase {}\n")
    assert out[0].split() == ["400000", "0", "CK2"]


def test_near_capture_keeps_launch_seat():
    out = run("flop C 100000 0 CK2\nnet NQ {C.D}\ncase {}\n")
    assert out[0] == ""


def test_off_by_default_limit_zero():
    out = run("flop C 400000 0 CK2\nnet NQ {C.D}\nset lim 0\ncase {}\n")
    assert out[0] == ""


def test_through_buffers():
    out = run("flop C 500000 10 CK2\nmk B {name b1 master MBUF loc {200000 0} iterms {B.A B.Y}}\n"
              "mk B.A {mterm TA inst B dir in net NQ}\nmk B.Y {mterm TY inst B dir out net N2}\n"
              "net NQ {B.A}\nnet N2 {C.D}\ncase {}\n")
    assert out[0].split() == ["500000", "10", "CK2"]


def test_spread_captures_keep_launch_seat():
    out = run("flop C 400000 0 CK2\nflop E 400000 600000 CK3\nnet NQ {C.D E.D}\ncase {}\n")
    assert out[0] == ""


def test_clustered_captures_pick_the_central_sink():
    out = run("flop C 400000 0 CK2\nflop E 400000 20000 CK3\nflop G 400000 40000 CK2\nnet NQ {C.D E.D G.D}\ncase {}\n")
    assert out[0].split() == ["400000", "20000", "CK3"]


def test_port_only_keeps_launch_seat():
    out = run("mk P {name p bbox PB}\nmk PB {r {400000 0 400000 0}}\nnet NQ {} {P}\ncase {}\n")
    assert out[0] == ""


def test_macro_capture_uses_nearest_flop_leaf():
    # nearest-flop grid needs the block: mock ord::get_db_block / tech for hll_grid_build
    out = run("namespace eval ord { proc get_db_block {} { return BLK }; proc get_db_tech {} { return TECH } }\n"
              "mk TECH {}; proc TECH {m args} { return 1000 }\n"
              "flop N 390000 5000 CK3\nmk BLK {}; proc BLK {m args} { return {N F} }\n"
              "mk R {name ram master MMAC loc {400000 0} iterms {R.D}}\nmk R.D {mterm TD inst R dir in net NQ loc {400000 0}}\n"
              "net NQ {R.D}\nset ::env(OT_HOP_LATCH_CAPTURE_MACRO) 1\ncase {}\nunset ::env(OT_HOP_LATCH_CAPTURE_MACRO)\ncase {}\n")
    assert out[0].split() == ["400000", "0", "CK3"]
    assert out[1] == ""          # default: a macro capture keeps the launch seat (hg_v1p5 hold)


def test_flow_wiring():
    s = TCL.read_text()
    assert "OT_HOP_LATCH_CAPTURE_UM" in s and "hll_capture $li $fi $clim $cspread" in s
    assert 'if {($::hll_moved_all || $cap) && $tag eq "after_leaf_affinity"' in s and "repair_design" in s


def test_flow_default_is_150_flop_captures_only():
    s = TCL.read_text()
    assert "[hll_um OT_HOP_LATCH_CAPTURE_UM 150.0]" in s and "[hll_um OT_HOP_LATCH_CAPTURE_MACRO 0] == 0" in s
