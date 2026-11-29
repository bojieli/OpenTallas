"""TOOL-RESET T2 (FABLE-TOOLING 11-28): rst_tree.tcl, the placement-driven reset tree synthesiser (opt-in OT_RST_TREE=1).

Functional tests on an OpenDB mock run by tclsh: a pin register P (FIRM) -> INV -> launcher L -> INV -> reset source S
(DFFHQN, QN) -> INV + 2 BUF repair tree -> 60 async RESETN sinks over 1,200 um on 3 clock taps, 5 inverted D loads, and a
downstream relay source R (its RESETN on S's tree, its QN on 20 more RESETN sinks).  After the pass every load must still see
the SAME register value at the SAME polarity (driver S or an S copy, L or an L copy), every async leg must be local, every
async copy must share its sinks' tap, the old buffer tree must be gone and R must have been treed before S.  Mutation tests
check that each of these checks catches the bug it is there for."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
HOOK = HERE / "rst_tree.tcl"
TCLSH = shutil.which("tclsh")
pytestmark = pytest.mark.skipif(TCLSH is None, reason="tclsh not installed")

MOCK = r'''
namespace eval ord {}
namespace eval odb {}
set ::NID 0
proc ord::get_db_block {} {return blk}
proc ord::get_db {} {return db}
proc estimate_parasitics {args} {}
proc repair_design {args} {incr ::REPAIRS}
set ::REPAIRS 0
# masters: name -> {pin dir ...}
array set ::MPINS {
  DFFHQNx1_ASAP7_75t_R {D in CLK in QN out}
  DFFASRHQNx1_ASAP7_75t_R {D in CLK in RESETN in SETN in QN out}
  INVx2_ASAP7_75t_R {A in Y out}
  INVx1_ASAP7_75t_R {A in Y out}
  BUFx6f_ASAP7_75t_R {A in Y out}
  TIEHIx1_ASAP7_75t_R {H out}
}
proc masterp {name m args} {switch $m {getName {return $name} isBlock {return 0}}}
foreach mn [array names ::MPINS] {interp alias {} M_$mn {} masterp $mn}
proc db {m args} {
  switch $m {findMaster {set n [lindex $args 0]; if {[info exists ::MPINS($n)]} {return M_$n}; return NULL}}
}
proc blk {m args} {
  switch $m {
    getDefUnits {return 1000}
    getInsts {return $::INSTS}
    getRows {return {}}
    findInst {set n [lindex $args 0]; if {[info exists ::IBYN($n)]} {return $::IBYN($n)}; return NULL}
    findNet {set n [lindex $args 0]; if {[info exists ::NBYN($n)]} {return $::NBYN($n)}; return NULL}
  }
}
proc mtp {name m} {switch $m {getName {return $name}}}
proc bbp {id m} {
  lassign $::LOC($id) x y
  switch $m {xMin {return $x} xMax {return [expr {$x+200}]} yMin {return $y} yMax {return [expr {$y+270}]}}
}
proc netp {id m args} {
  switch $m {
    getName {return $::NNAME($id)}
    getITerms {return $::MEM($id)}
    getBTerms {return $::NBT($id)}
    isDoNotTouch {return $::NDNT($id)}
    isSpecial {return 0}
  }
}
proc itp {id m args} {
  switch $m {
    getMTerm {return $::ITM($id)}
    getInst {return $::ITI($id)}
    getNet {return $::ITN($id)}
    isOutputSignal {return [expr {$::ITD($id) eq "out"}]}
    isInputSignal {return [expr {$::ITD($id) eq "in"}]}
    disconnect {
      set n $::ITN($id)
      if {$n ne "NULL"} {set k [lsearch -exact $::MEM($n) $id]; set ::MEM($n) [lreplace $::MEM($n) $k $k]}
      set ::ITN($id) NULL
    }
    connect {
      set n [lindex $args 0]
      if {$::ITN($id) ne "NULL"} {error "connect on connected iterm $id"}
      set ::ITN($id) $n; lappend ::MEM($n) $id
    }
  }
}
proc instp {id m args} {
  switch $m {
    getName {return $::INAME($id)}
    getMaster {return $::IM($id)}
    getITerms {return $::II($id)}
    getBBox {return bb_$id}
    getLocation {return $::LOC($id)}
    setLocation {set ::LOC($id) [list [lindex $args 0] [lindex $args 1]]}
    getPlacementStatus {return $::IPS($id)}
    setPlacementStatus {set ::IPS($id) [lindex $args 0]}
    isDoNotTouch {return $::IDNT($id)}
    findITerm {set p [lindex $args 0]; foreach t $::II($id) {if {[$::ITM($t) getName] eq $p} {return $t}}; return NULL}
  }
}
proc mknet {name} {
  set id n[incr ::NID]
  set ::NNAME($id) $name; set ::MEM($id) {}; set ::NBT($id) {}; set ::NDNT($id) 0; set ::NBYN($name) $id
  interp alias {} $id {} netp $id
  return $id
}
proc odb::dbNet_create {b name} {return [mknet $name]}
proc odb::dbNet_destroy {n} {
  if {[llength $::MEM($n)]} {error "destroying net with iterms"}
  unset ::NBYN($::NNAME($n)); lappend ::DEADNETS $::NNAME($n)
}
proc mkinst {name master x y {ps PLACED}} {
  set id i[incr ::NID]
  set ::INAME($id) $name; set ::IM($id) M_$master; set ::II($id) {}; set ::LOC($id) [list $x $y]
  set ::IPS($id) $ps; set ::IDNT($id) 0; set ::IBYN($name) $id; lappend ::INSTS $id
  interp alias {} $id {} instp $id
  interp alias {} bb_$id {} bbp $id
  foreach {p d} $::MPINS($master) {
    set t t[incr ::NID]
    set ::ITM($t) mt_$p; set ::ITI($t) $id; set ::ITN($t) NULL; set ::ITD($t) $d; lappend ::II($id) $t
    interp alias {} $t {} itp $t
    interp alias {} mt_$p {} mtp $p
  }
  return $id
}
proc odb::dbInst_create {b m name} {return [mkinst $name [$m getName] 0 0]}
proc odb::dbInst_destroy {i} {
  foreach t $::II($i) {if {$::ITN($t) ne "NULL"} {$t disconnect}}
  set k [lsearch -exact $::INSTS $i]; set ::INSTS [lreplace $::INSTS $k $k]
  unset ::IBYN($::INAME($i))
}
proc pin {inst p} {return [$inst findITerm $p]}
proc con {inst p net} {[pin $inst $p] connect $net}
set ::INSTS {}
# ---- netlist (um * 1000 = dbu) ----
set clk0 [mknet clk_t2]
set taps {}
foreach t {clk_t1 clk_t3} {set n [mknet $t]}
set ::ct_taps [list [list 0 $::NBYN(clk_t1)] [list 0 $::NBYN(clk_t2)] [list 0 $::NBYN(clk_t3)]]
proc tapof {x} {if {$x < 500000} {return $::NBYN(clk_t1)}; if {$x < 900000} {return $::NBYN(clk_t2)}; return $::NBYN(clk_t3)}
set tie [mkinst tie0 TIEHIx1_ASAP7_75t_R 700000 1350000]
set nt [mknet tie_h]; con $tie H $nt
set P [mkinst lpad.r0 DFFHQNx1_ASAP7_75t_R 700000 1340000 FIRM]
set npin [mknet pin_in]
con $P D $npin; con $P CLK $clk0
set np [mknet lpad.r0_qn]; con $P QN $np
set ip [mkinst _ip_ INVx1_ASAP7_75t_R 700000 1320000]; con $ip A $np
set npi [mknet lpad.r0_q]; con $ip Y $npi
set L [mkinst lpad.r1 DFFHQNx1_ASAP7_75t_R 700000 1000000]
con $L D $npi; con $L CLK $clk0
set nl [mknet lpad.r1_qn]; con $L QN $nl
set il [mkinst _il_ INVx1_ASAP7_75t_R 700000 990000]; con $il A $nl
set nli [mknet lpad.r1_q]; con $il Y $nli
set S [mkinst lpad.q0 DFFHQNx1_ASAP7_75t_R 692000 950000]
con $S D $nli; con $S CLK $clk0
set ns [mknet lpad.q0_qn]; con $S QN $ns
set i2 [mkinst _i2_ INVx2_ASAP7_75t_R 692000 940000]; con $i2 A $ns
set n2 [mknet rst_q]; con $i2 Y $n2
set b1 [mkinst place1 BUFx6f_ASAP7_75t_R 400000 800000]; con $b1 A $n2
set nb1 [mknet net_b1]; con $b1 Y $nb1
set b2 [mkinst place2 BUFx6f_ASAP7_75t_R 1000000 800000]; con $b2 A $n2
set nb2 [mknet net_b2]; con $b2 Y $nb2
set i3 [mkinst _i3_ INVx1_ASAP7_75t_R 692000 900000]; con $i3 A $n2
set n3 [mknet rst_qn2]; con $i3 Y $n3
# 60 async sinks over x 100..1300 um, y 600..700 um, clock by x region
set ::ORIG {}
for {set k 0} {$k < 60} {incr k} {
  set x [expr {100000 + $k * 20000}]; set y [expr {600000 + ($k % 5) * 25000}]
  set f [mkinst u_rr.rst$k DFFASRHQNx1_ASAP7_75t_R $x $y]
  con $f CLK [tapof $x]; con $f D $nt
  set fn [mknet u_rr.rst${k}_qn]; con $f QN $fn
  if {$x < 700000} {con $f RESETN $nb1} else {con $f RESETN $nb2}
  lappend ::ORIG [list [pin $f RESETN] 1]
}
# 5 D loads behind a second INV (parity 0 relative to S's QN)
for {set k 0} {$k < 5} {incr k} {
  set x [expr {200000 + $k * 250000}]
  set f [mkinst cst.d$k DFFHQNx1_ASAP7_75t_R $x 650000]
  con $f CLK [tapof $x]; con $f D $n3
  set fn [mknet cst.d${k}_qn]; con $f QN $fn
  lappend ::ORIG [list [pin $f D] 0]
}
# downstream relay source R: RESETN on S's tree, QN drives 20 RESETN sinks over x 200..1150
set R [mkinst u_rr.relay DFFASRHQNx1_ASAP7_75t_R 600000 500000]
con $R CLK $clk0; con $R D $nt; con $R RESETN $nb1
set nr [mknet u_rr.relay_qn]; con $R QN $nr
set ::RORIG {}
for {set k 0} {$k < 20} {incr k} {
  set x [expr {200000 + $k * 50000}]
  set f [mkinst v.reg$k DFFASRHQNx1_ASAP7_75t_R $x 300000]
  con $f CLK [tapof $x]; con $f D $nt; con $f RESETN $nr
  set fn [mknet v.reg${k}_qn]; con $f QN $fn
  lappend ::RORIG [pin $f RESETN]
}
# ---- helpers for the checks ----
proc drv_of {net} {foreach t $::MEM($net) {if {[$t isOutputSignal]} {return $t}}; return {}}
# walk back from an input iterm through INV/BUF to a DFF -> {dffname parity hops}
proc back {it} {
  set par 0; set n [$it getNet]; set hops 0
  while 1 {
    if {$n eq "NULL"} {return [list NONE 0 $hops]}
    set d [drv_of $n]
    if {$d eq {}} {return [list NONE 0 $hops]}
    set i [$d getInst]; set mn [[$i getMaster] getName]
    if {[string match DFF* $mn]} {return [list [$i getName] $par $hops]}
    if {[string match INV* $mn]} {set par [expr {1-$par}]}
    incr hops
    set n [[$i findITerm A] getNet]
  }
}
proc clkname {i} {set n [[$i findITerm CLK] getNet]; return [$n getName]}
proc dist {a b} {
  lassign $::LOC($a) ax ay; lassign $::LOC($b) bx by
  return [expr {abs($ax-$bx) + abs($ay-$by)}]
}
proc fam {name base} {
  if {![info exists ::IBYN($name)] || ![string match DFF* [[$::IBYN($name) getMaster] getName]]} {return 0}
  return [expr {$name eq $base || [string match "${base}_rtap_*" $name]}]
}
proc snapshot {} {
  set s {}
  foreach i [lsort $::INSTS] {foreach t $::II($i) {lappend s "$t=$::ITN($t)"}}
  return $s
}
'''

CHECKS = r'''
set bad {}
# (1) function: every original S load sees S (or an S copy) at its original parity
foreach o $::ORIG {
  lassign $o it par
  lassign [back $it] dn dp hops
  if {![fam $dn lpad.q0]} {lappend bad "load [$it getInst] driven by $dn"}
  if {$dp != $par} {lappend bad "load [[$it getInst] getName] parity $dp want $par"}
  if {$hops > 1} {lappend bad "load [[$it getInst] getName] $hops transparent cells (old tree kept)"}
}
# (2) every async leg from its driver is local (half-perimeter cap 300 um + site steps)
foreach o $::ORIG {
  lassign $o it par
  set dn [lindex [back $it] 0]
  if {$dn eq "NONE"} continue
  set d [dist $::IBYN($dn) [$it getInst]]
  if {$d > 320000} {lappend bad "leg $dn -> [[$it getInst] getName] [expr {$d/1000}] um"}
}
# (3) async copies share their sinks' tap
foreach o $::ORIG {
  lassign $o it par
  if {[[$it getMTerm] getName] ne "RESETN"} continue
  set dn [lindex [back $it] 0]
  if {$dn eq "NONE"} continue
  if {[clkname $::IBYN($dn)] ne [clkname [$it getInst]]} {lappend bad "tap $dn [clkname $::IBYN($dn)] vs [[$it getInst] getName] [clkname [$it getInst]]"}
}
# (4) the S family's D pins still see L (or an L copy) at parity 1; L copies keep L's D
foreach i $::INSTS {
  set n [$i getName]
  if {[fam $n lpad.q0]} {
    lassign [back [$i findITerm D]] dn dp
    if {![fam $dn lpad.r1] || $dp != 1} {lappend bad "S-family $n D from $dn parity $dp"}
    if {[[$i getMaster] getName] ne "DFFHQNx1_ASAP7_75t_R"} {lappend bad "S-family $n master"}
  }
  if {[fam $n lpad.r1]} {
    lassign [back [$i findITerm D]] dn dp
    if {$dn ne "lpad.r0" || $dp != 1} {lappend bad "L-family $n D from $dn parity $dp"}
  }
}
# (5) R family: every RESETN is fed by the S family; R's own loads see R or an R copy (R treed first)
foreach i $::INSTS {
  set n [$i getName]
  if {[fam $n u_rr.relay]} {
    lassign [back [$i findITerm RESETN]] dn dp
    if {![fam $dn lpad.q0] || $dp != 1} {lappend bad "R-family $n RESETN from $dn parity $dp"}
    if {[fam $dn lpad.q0] && [dist $::IBYN($dn) $i] > 320000} {lappend bad "R-family $n RESETN leg [expr {[dist $::IBYN($dn) $i]/1000}] um"}
  }
}
set rcopies 0
foreach it $::RORIG {
  lassign [back $it] dn dp
  if {![fam $dn u_rr.relay] || $dp != 0} {lappend bad "R load [[$it getInst] getName] from $dn"}
  if {$dn ne "u_rr.relay"} {incr rcopies}
}
if {$rcopies == 0} {lappend bad "R was not treed"}
# (6) the repair buffers are gone, copies follow the lec.py TAP_CLONE name form, S was copied, L was copied (launch)
foreach b {place1 place2} {if {[info exists ::IBYN($b)]} {lappend bad "buffer $b kept"}}
set nS 0; set nL 0
foreach i $::INSTS {
  set n [$i getName]
  if {[string match "lpad.q0_rtap_*" $n]} {incr nS; if {![regexp {_rtap_[A-Za-z0-9_]+$} $n]} {lappend bad "name $n"}}
  if {[string match "lpad.r1_rtap_*" $n]} {incr nL}
  if {[string match "lpad.r0_rtap_*" $n]} {lappend bad "pin register copied: $n"}
}
if {$nS < 3} {lappend bad "only $nS S copies"}
if {$nL < 1} {lappend bad "no launch copy of L"}
# (7) every pin of a live instance that was connected before is still connected (no dangling input)
foreach i $::INSTS {foreach t $::II($i) {if {[$t isInputSignal] && $::ITN($t) eq "NULL" && [[$t getMTerm] getName] ne "SETN"} {lappend bad "open [$i getName]/[[$t getMTerm] getName]"}}}
# (8) unique seats among the new instances
set seen {}
foreach i $::INSTS {set n [$i getName]; if {[string match *_rt* $n]} {set k [join $::LOC($i) ,]; if {[dict exists $seen $k]} {lappend bad "same seat $n [dict get $seen $k]"}; dict set seen $k $n}}
puts "BAD [llength $bad]"
foreach b [lrange $bad 0 20] {puts "  $b"}
'''


def run_tcl(body, tmp_path, hook=HOOK):
    f = tmp_path / "t.tcl"
    f.write_text(MOCK + body.replace("@HOOK@", str(hook)))
    r = subprocess.run([TCLSH, str(f)], capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def full(tmp_path, hook=HOOK, extra=""):
    body = (f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_JSON) {tmp_path}/rt.json\n{extra}"
            "proc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n" + CHECKS)
    return run_tcl(body, tmp_path, hook)


def test_tree_keeps_function_and_localises_every_leg(tmp_path):
    rc, out = full(tmp_path)
    assert rc == 0, out
    assert "BAD 0" in out, out
    m = re.search(r"OT_RST_TREE_SUMMARY candidates (\d+) sources (\d+) launch (\d+) copies (\d+)", out)
    assert m and int(m[1]) == 2 and int(m[3]) >= 1 and int(m[4]) >= 4, out
    # downstream first: R's line comes before S's
    assert out.index("OT_RST_TREE src u_rr.relay ") < out.index("OT_RST_TREE src lpad.q0 "), out
    j = json.loads((tmp_path / "rt.json").read_text())
    assert j["schema"] == "opentallas.rst_tree.v1" and j["report_only"] == 0
    s = [r for r in j["sources"] if r["src"] == "lpad.q0"][0]
    assert s["max_leg_before_um"] > 900 and s["max_leg_after_um"] <= 320 and s["depth_need"] == 0


def test_launch_legs_shrink_and_depth_need_reports(tmp_path):
    rc, out = full(tmp_path, extra="set ::env(OT_RST_TREE_REACH_UM) 100\n")
    assert rc == 0 and "BAD 0" in out, out
    assert "DEPTH_NEED" in out
    j = json.loads((tmp_path / "rt.json").read_text())
    assert any(r["depth_need"] for r in j["sources"])
    lv1 = [r for r in j["sources"] if r["level"] == 1]
    assert lv1 and lv1[0]["src"] == "lpad.r1" and lv1[0]["clusters"] >= 2


def test_report_only_changes_nothing(tmp_path):
    body = ("set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPORT_ONLY) 1\nset before [snapshot]\nset n0 [llength $::INSTS]\n"
            "source @HOOK@\nputs \"SAME [expr {[snapshot] eq $before && [llength $::INSTS] == $n0}] REPAIRS $::REPAIRS\"\n")
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "SAME 1 REPAIRS 0" in out, out
    assert "report_only 1" in out


def test_disabled_is_a_noop(tmp_path):
    body = "set before [snapshot]\nsource @HOOK@\nputs \"SAME [expr {[snapshot] eq $before}] NS [namespace exists ::ot_rst_tree]\"\n"
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "SAME 1" in out and "OT_RST_TREE_SUMMARY" not in out, out


def test_dont_touch_tree_is_left_alone(tmp_path):
    body = ("set ::NDNT($::NBYN(net_b1)) 1\nset ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\n"
            "set keep [lsort [lmap o $::ORIG {[lindex $o 0] getNet}]]\nsource @HOOK@\n"
            "puts \"SAME [expr {[lsort [lmap o $::ORIG {[lindex $o 0] getNet}]] eq $keep}]\"\n")
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "SAME 1" in out and "OT_RST_TREE skip lpad.q0" in out, out


PORT_BODY = ("set ::IPS($::IBYN(lpad.r0)) PLACED\nlappend ::NBT($::NBYN(pin_in)) bt_pin\nset ::env(OT_RST_TREE) 1\n"
            "set ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_LAUNCH_DEPTH) 3\nsource @HOOK@\n"
            "set n 0; foreach i $::INSTS {if {[string match lpad.r0_rtap_* [$i getName]]} {incr n}}\nputs \"R0COPIES $n\"\n")


def test_port_fed_register_is_never_copied(tmp_path):
    # P PLACED but its D is a port net: the launch walk must stop at it (boundary capture register)
    body = PORT_BODY
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "R0COPIES 0" in out, out
    rc, out = run_tcl(body.replace("lappend ::NBT($::NBYN(pin_in)) bt_pin\n", ""), tmp_path)
    assert rc == 0 and "R0COPIES 0" not in out, out   # without the port the same register IS a launch stage


def test_repair_runs_once_after_edits(tmp_path):
    body = "set ::env(OT_RST_TREE) 1\nsource @HOOK@\nputs \"REPAIRS $::REPAIRS\"\n"
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "REPAIRS 1" in out and "OT_RST_TREE_REPAIR buffers" in out, out


# Each mutant breaks one property; the functional check must catch it.
MUTANTS = {
    "parity": ("set p2 [expr {[is_inv $inst] ? 1 - $par : $par}]", "set p2 $par"),
    "no_order": ("if {$ln ne $n && [dict exists $cand $ln] && ![dict exists $done $ln]} {set ready 0; break}", ""),
    "no_seat": ("    seat $drv {*}$m\n    incr ncopy", "    incr ncopy"),
    "no_tap": ("    if {$lc ne {} && [dict exists $taps [$lc getName]]} {set key [$lc getName]}", ""),
    "no_launch": ("if {$L ne {} && [$L getPlacementStatus] eq \"PLACED\" && ![const_d $L] && ![port_fed $L]} { lappend work [list [$L getName] [expr {$lv+1}]] }", ""),
    "port_launch": ("&& ![port_fed $L]}", "}"),
    "no_cleanup": ("    if {$loads == 0} {", "    if {0} {"),
    "no_split": ("if {[llength $items] <= $fan && ($x1-$x0)+($y1-$y0) <= $hp} {return [list $items]}", "return [list $items]"),
    "firm_launch": ("[$L getPlacementStatus] eq \"PLACED\"", "1"),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_mutants_are_caught(tmp_path, name):
    a, b = MUTANTS[name]
    src = HOOK.read_text()
    assert src.count(a) == 1, name
    m = tmp_path / "rst_tree_mut.tcl"
    m.write_text(src.replace(a, b))
    if name == "port_launch":
        rc, out = run_tcl(PORT_BODY, tmp_path, hook=m)
        assert rc != 0 or "R0COPIES 0" not in out, f"mutant {name} survived:\n{out}"
        return
    rc, out = full(tmp_path, hook=m)
    assert rc != 0 or "BAD 0" not in out, f"mutant {name} survived:\n{out}"


def test_gen_phys_wires_the_hook_opt_in(tmp_path):
    import gen_phys as G
    assert G.rst_tree_cfg({}, {}) == ([], "")
    cfg, hook = G.rst_tree_cfg({"clock": {"rst_tree": True}}, {})
    assert cfg[0] == "export OT_RST_TREE = 1" and "source /work/rst_tree.tcl" in hook
    cfg, hook = G.rst_tree_cfg({"clock": {"rst_tree": {"fanout": 24, "radius_um": 120, "launch_depth": 1}}}, {})
    assert "export OT_RST_TREE_FANOUT = 24" in cfg and "export OT_RST_TREE_RADIUS_UM = 120" in cfg and "export OT_RST_TREE_LAUNCH_DEPTH = 1" in cfg
    cfg, hook = G.rst_tree_cfg({}, {"OT_RST_TREE": "1"})
    assert cfg == ["export OT_RST_TREE = 1"] and hook
    assert G.rst_tree_cfg({"clock": {"rst_tree": False}}, {"OT_RST_TREE": "1"}) == ([], "")
    g = (HERE / "gen_phys.py").read_text()
    assert "leaf_check + rst_hook + group_hook" in g and '"rst_tree.tcl"' in g


def test_schema_and_resume_know_the_key():
    import schema
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    assert "rst_tree" in p
    disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert "rst_tree" in disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_resume as KR
    for v in ("OT_RST_TREE", "OT_RST_TREE_FANOUT", "OT_RST_TREE_RADIUS_UM", "OT_RST_TREE_LAUNCH_DEPTH"):
        assert KR.VAR_STAGE.get(v) == "cts", v
