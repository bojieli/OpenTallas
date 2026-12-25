"""ABUT-NET (S81-COL-SEAMPAD): nets connected by abutting hard-macro pins are dont_touch, never padded; the ECO heal undoes a split."""
import shutil
import subprocess
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parent

# a mock block: two abutting macros A (R0 at x 0) and B (MY at x 100); pin boxes in master coordinates; std buffers u*
STUB = r"""
namespace eval ord {}
namespace eval odb {}
array set M {A {block 1 w 100 h 50} B {block 1 w 100 h 50} HB4xp67 {block 0 w 1 h 1}}
set ::I {A {A 0 0 R0} B {B 100 0 MY}}
# iterm id -> inst dir net {layer x0 y0 x1 y1 (master coords)}
set ::T {
  A/q {A OUTPUT n1 {M4 92 10 100 12}}   B/d {B INPUT n1 {M4 92 10 100 12}}
  A/far {A OUTPUT n2 {M4 40 20 48 22}}  B/far {B INPUT n2 {M4 40 20 48 22}}
  A/s {A OUTPUT s0 {M4 92 30 100 32}}   B/s {B INPUT s1 {M4 92 30 100 32}}
  A/m3 {A OUTPUT n3 {M3 92 40 100 42}}  B/m3 {B INPUT n3 {M5 92 40 100 42}}
}
set ::BUF {u0 {s0 s0b} u1 {s0b s1}}
set ::DNT [dict create]; set ::gone {}
foreach {u v} $::BUF { dict set ::T $u/A [list $u INPUT [lindex $v 0] {M1 0 0 1 1}]; dict set ::T $u/Y [list $u OUTPUT [lindex $v 1] {M1 0 0 1 1}]; dict set ::I $u {HB4xp67 5 5 R0} }
proc ord::get_db_block {} { return blk }
proc blk {m args} { switch $m { getInsts { return [lmap i [dict keys $::I] {inst_ $i}] } findInst { set n [lindex $args 0]; return [expr {[dict exists $::I $n] ? [inst_ $n] : "NULL"}] } } }
proc inst_ {n} { set c i:$n; if {![llength [info commands $c]]} { interp alias {} $c {} inst $n }; return $c }
proc it_ {n} { set c t:$n; if {![llength [info commands $c]]} { interp alias {} $c {} iterm $n }; return $c }
proc net_ {n} { set c n:$n; if {![llength [info commands $c]]} { interp alias {} $c {} net $n }; return $c }
proc inst {n m args} {
  lassign [dict get $::I $n] mst x y o
  switch $m {
    getName { return $n } getMaster { return [mst_ $mst] } getOrient { return $o }
    getBBox { return [box_ $x $y [expr {$x + 100}] 50] } setDoNotTouch { return }
    getITerms { set r {}; dict for {k v} $::T { if {[lindex $v 0] eq $n} { lappend r [it_ $k] } }; return $r }
  }
}
proc box_ {a b c d} { set n box:$a,$b,$c,$d; if {![llength [info commands $n]]} { interp alias {} $n {} box $a $b $c $d }; return $n }
proc box {a b c d m} { switch $m { xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
proc mst_ {n} { set c m:$n; if {![llength [info commands $c]]} { interp alias {} $c {} master $n }; return $c }
proc master {n m} { array set d $::M($n); switch $m { isBlock {return $d(block)} getWidth {return $d(w)} getHeight {return $d(h)} getName {return ${n}_ASAP7} } }
proc iterm {k m args} {
  lassign [dict get $::T $k] i dir net g
  switch $m {
    getInst { return [inst_ $i] } getNet { return [expr {$net eq "" ? "NULL" : [net_ $net]}] } isOutputSignal { return [expr {$dir eq "OUTPUT"}] }
    isInputSignal { return [expr {$dir eq "INPUT"}] } getMTerm { return [mt_ $k] }
    disconnect { dict set ::T $k [lreplace [dict get $::T $k] 2 2 ""] }
    connect { dict set ::T $k [lreplace [dict get $::T $k] 2 2 [[lindex $args 0] getName]] }
  }
}
proc mt_ {k} { set c mt:$k; if {![llength [info commands $c]]} { interp alias {} $c {} mterm $k }; return $c }
proc mterm {k m} { switch $m { getSigType {return SIGNAL} getName {return [lindex [split $k /] 1]} getMPins {return [list [mp_ $k]]} } }
proc mp_ {k} { set c mp:$k; if {![llength [info commands $c]]} { interp alias {} $c {} mpin $k }; return $c }
proc mpin {k m} { set c g:$k; if {![llength [info commands $c]]} { interp alias {} $c {} geo $k }; return [list $c] }
proc geo {k m} { lassign [lindex [dict get $::T $k] 3] l a b c d; switch $m { getTechLayer {set n ly:$l; interp alias {} $n {} layer $l; return $n} xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
proc layer {l m} { return $l }
proc net {n m args} {
  switch $m {
    getName {return $n} getSigType {return SIGNAL} getBTerms {return {}}
    setDoNotTouch { dict set ::DNT $n [lindex $args 0] } isDoNotTouch { return [expr {[dict exists $::DNT $n] && [dict get $::DNT $n]}] }
    getITerms { set r {}; dict for {k v} $::T { if {[lindex $v 2] eq $n} { lappend r [it_ $k] } }; return $r }
  }
}
proc odb::dbInst_destroy {i} { set n [$i getName]; dict unset ::I $n; foreach k [dict keys $::T $n/*] { dict unset ::T $k }; lappend ::gone $n }
proc odb::dbNet_destroy {n} { lappend ::gone [$n getName] }
"""


def run(tmp_path, body):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (tmp_path / "t.tcl").write_text(STUB + (HERE / "abut_nets.tcl").read_text() + body)
    r = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout.splitlines()


def test_only_nets_with_touching_same_layer_pins_are_marked(tmp_path):
    # n1 abuts (B mirrored: master x 92..100 lands on 100..108); n2 far apart; s0/s1 split; n3 same place, other layer
    out = run(tmp_path, "\nputs \"N [lmap n [ot_abut_nets] {$n getName}]\"\not_abut_dont_touch t\nputs \"D $::DNT\"\n")
    assert "N n1" in out and "D n1 1" in out
    assert any(x.startswith("OT_ABUT_DT t abutted_nets 1 macro_pins 2 mixed_nets 0") for x in out)


def test_off_switch(tmp_path):
    out = run(tmp_path, "\nset ::env(OT_ABUT_DT) 0\nputs \"R [ot_abut_dont_touch t]\"\n")
    assert "R 0" in out


def test_heal_reconnects_a_split_abutment_and_removes_the_buffers(tmp_path):
    out = run(tmp_path, "\nputs \"H [ot_abut_heal]\"\nputs \"B [[it_ B/s] getNet]\"\nputs \"G [lsort $::gone]\"\n"
                        "puts \"N [lsort [lmap n [ot_abut_nets] {$n getName}]]\"\n")
    assert "H 1 2 0" in out and "B n:s0" in out and "G s0b s1 u0 u1" in out and "N n1 s0" in out


def test_hold_pad_and_flows_use_it():
    pad = (HERE / "hold_pad.tcl").read_text()
    assert "ot_abut_net" in pad and "skipped_abut" in pad
    for f in ("hold_repair_pre.tcl", "eco2/eco2_session.tcl"):
        assert "ot_abut_dont_touch" in (HERE / f).read_text()
    import pregrt_ff_hold as PG
    t = PG.tail_text()
    assert t.index("proc ot_abut_dont_touch") < t.index("proc ot_hold_pad") < t.index("ot_abut_dont_touch pregrt")


GAP = ("\nrename blk blk0\nproc blk {m args} { if {$m eq \"getDbUnitsPerMicron\"} { return 1 }; blk0 $m {*}$args }\n"
       "set ::env(OT_ABUT_GAP_UM) %s\n")


def test_gapped_seam_is_guarded_only_when_the_gap_is_declared(tmp_path):
    # n2: A/far at x 40..48 and B/far (MY) at x 152..160, same y, same layer = facing pins 104 apart (the gapped form)
    out = run(tmp_path, GAP % "104" + "puts \"N [lsort [lmap n [ot_abut_nets] {$n getName}]]\"\not_abut_dont_touch t\n")
    assert "N n1 n2" in out
    assert any(x.startswith("OT_ABUT_DT t abutted_nets 2 macro_pins 4 mixed_nets 0 gap_um 104 ") for x in out)
    out = run(tmp_path, GAP % "103" + "puts \"N [lsort [lmap n [ot_abut_nets] {$n getName}]]\"\n")
    assert "N n1" in out                                    # one unit short of the gap: not a seam net
    out = run(tmp_path, GAP % "0" + "puts \"N [lsort [lmap n [ot_abut_nets] {$n getName}]]\"\not_abut_dont_touch t\n")
    assert "N n1" in out and not any("gap_um" in x for x in out)      # default: touching pins only, same line as before


def test_gapped_seam_other_layer_or_offset_track_is_not_a_seam(tmp_path):
    # n3 has its two pins on different layers; a pin pair that does not overlap across the gap is not facing
    out = run(tmp_path, GAP % "500" + "puts \"T [ot_abut_touch {{M4 0 0 8 2}} {{M4 50 3 58 5}} 500] [ot_abut_touch {{M4 0 0 8 2}} {{M4 50 1 58 3}} 500]\"\n"
                        "puts \"N [lsort [lmap n [ot_abut_nets] {$n getName}]]\"\n")
    assert "T 0 1" in out and "N n1 n2" in out


def test_heal_finds_a_padded_gapped_pair(tmp_path):
    # s0 -> u0 -> u1 -> s1 between touching pins is healed as before with a gap declared
    out = run(tmp_path, GAP % "104" + "puts \"H [ot_abut_heal]\"\n")
    assert "H 1 2 0" in out

