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
proc estimate_parasitics {args} {incr ::ESTS}
set ::ESTS 0
# KEEP-BETTER: OpenDB ECO journal = a snapshot of the mock netlist state; STA = a pin lookup + a slack model
set ::ECOVARS {INAME IM II LOC IPS IDNT IBYN INSTS ITM ITI ITN ITD NNAME MEM NBT NDNT NBYN DEADNETS}
proc odb::dbDatabase_beginEco {b} {
  set ::ECO {}
  foreach v $::ECOVARS {
    if {[array exists ::$v]} {lappend ::ECO [list $v a [array get ::$v]]} elseif {[info exists ::$v]} {lappend ::ECO [list $v s [set ::$v]]}
  }
}
proc odb::dbDatabase_endEco {b} {}
proc odb::dbDatabase_undoEco {b} {
  incr ::UNDOS
  foreach e $::ECO {lassign $e v k val; unset -nocomplain ::$v; if {$k eq "a"} {array set ::$v $val} else {set ::$v $val}}
}
set ::UNDOS 0
namespace eval sta {}
proc sta::find_pin {nm} {
  set k [string last / $nm]; set i [string range $nm 0 [expr {$k-1}]]; set m [string range $nm [expr {$k+1}] end]
  if {![info exists ::IBYN($i)]} {return NULL}
  return [$::IBYN($i) findITerm $m]
}
proc sta::find_net {nm} {if {[info exists ::NBYN($nm)]} {return $::NBYN($nm)}; return NULL}
namespace eval rsz {}
set ::REPAIRED {}
proc rsz::repair_net_cmd {n ml sm cm} {lappend ::REPAIRED $::NNAME($n)}
# with ::SLACKPEN_UNREP a copy pin is that much worse until one of the copy's nets has been locally repaired
proc unrep_pen {i} {
  foreach t $::II($i) {set n $::ITN($t); if {$n ne "NULL" && [lsearch -exact $::REPAIRED $::NNAME($n)] >= 0} {return 0}}
  return $::SLACKPEN_UNREP
}
# slack model: 0 everywhere; with ::SLACKPEN a pin of a copy (<src>_rtap_* / *_rt<k>) is ::SLACKPEN ps worse
proc get_property {p prop} {
  # ::CHAINPEN (chain move): stock far sinks are 50 ps late until lpad.q0 has copies near them; those copies' D legs are
  # 100 ps late for as long as the launcher lpad.r1 stays where it was, so level 0 alone loses and level 0 + launcher wins
  if {[info exists ::CHAINPEN]} {
    set i $::ITI($p); set nm [$i getName]; set mt [$::ITM($p) getName]
    if {[string match u_rr.rst* $nm] && $mt eq "RESETN"} {
      foreach c $::INSTS {if {[string match lpad.q0_rtap_* [$c getName]]} {return 0}}
      return -50
    }
    if {[string match lpad.q0_rtap_* $nm] && $mt eq "D" && [$::IBYN(lpad.r1) getLocation] eq {700000 1000000}} {return -100}
    return 0
  }
  if {[info exists ::SLACKPEN] && [string match *_rt* [$::ITI($p) getName]]} {return [expr {-$::SLACKPEN}]}
  if {[info exists ::SLACKPEN_MIN] && $prop eq "slack_min" && [string match *_rt* [$::ITI($p) getName]]} {return [expr {-$::SLACKPEN_MIN}]}
  if {[info exists ::SLACKPEN_UNREP] && [string match *_rt* [$::ITI($p) getName]]} {return [expr {-[unrep_pen $::ITI($p)]}]}
  return 0
}
proc repair_design {args} {
  incr ::REPAIRS; set ::RARGS $args; set ::FREE {}
  foreach n [array names ::NNAME] {if {[info exists ::NBYN($::NNAME($n))] && !$::NDNT($n)} {lappend ::FREE $::NNAME($n)}}
}
set ::ROWS {}
set ::REPAIRS 0
# masters: name -> {pin dir ...}
array set ::MPINS {
  DFFHQNx1_ASAP7_75t_R {D in CLK in QN out}
  DFFASRHQNx1_ASAP7_75t_R {D in CLK in RESETN in SETN in QN out}
  INVx2_ASAP7_75t_R {A in Y out}
  INVx1_ASAP7_75t_R {A in Y out}
  BUFx6f_ASAP7_75t_R {A in Y out}
  TIEHIx1_ASAP7_75t_R {H out}
  HB4xp67_ASAP7_75t_R {A in Y out}
  NAND2xp33_ASAP7_75t_R {A in B in Y out}
  DHLx1_ASAP7_75t_R {D in CLK in Q out}
  MACRO_X {}
}
set ::MBLOCK(MACRO_X) 1
proc masterp {name m args} {switch $m {getName {return $name} isBlock {return [info exists ::MBLOCK($name)]}}}
# rows: {ylow xlow xhigh}
proc rowp {r m args} {switch $m {getBBox {return rb_$r} getSite {return site54}}}
proc rbp {r m} {lassign $r y x0 x1; switch $m {xMin {return $x0} xMax {return $x1} yMin {return $y} yMax {return [expr {$y+27000}]}}}
proc site54 {m} {switch $m {getWidth {return 54}}}
# rows split like a real floorplan around macros: per y a left segment 0..600 um and a right one 700..1500 um
proc mkrows {} {
  set ::ROWS {}
  for {set k 0} {$k < 56} {incr k} {
    foreach {x0 x1} {0 600048 700002 1500006} {
      set r [list [expr {$k*27000}] $x0 $x1]
      set id row${k}_$x0; interp alias {} $id {} rowp $r; interp alias {} rb_$r {} rbp $r; lappend ::ROWS $id
    }
  }
}
foreach mn [array names ::MPINS] {interp alias {} M_$mn {} masterp $mn}
proc db {m args} {
  switch $m {findMaster {set n [lindex $args 0]; if {[info exists ::MPINS($n)]} {return M_$n}; return NULL}}
}
proc blk {m args} {
  switch $m {
    getDefUnits {return 1000}
    getInsts {return $::INSTS}
    getRows {return $::ROWS}
    getNets {set r {}; foreach n [array names ::NNAME] {if {[info exists ::NBYN($::NNAME($n))]} {lappend r $n}}; return $r}
    findInst {set n [lindex $args 0]; if {[info exists ::IBYN($n)]} {return $::IBYN($n)}; return NULL}
    findNet {set n [lindex $args 0]; if {[info exists ::NBYN($n)]} {return $::NBYN($n)}; return NULL}
  }
}
proc mtp {name m} {switch $m {getName {return $name}}}
proc bbp {id m} {
  lassign $::LOC($id) x y
  set w 200; set h 270
  if {[info exists ::BBSZ($id)]} {lassign $::BBSZ($id) w h}
  switch $m {xMin {return $x} xMax {return [expr {$x+$w}]} yMin {return $y} yMax {return [expr {$y+$h}]}}
}
proc netp {id m args} {
  switch $m {
    getName {return $::NNAME($id)}
    setDoNotTouch {set ::NDNT($id) [lindex $args 0]}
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
set lg [mkinst core_logic NAND2xp33_ASAP7_75t_R 700000 1360000]; con $lg Y $npin
con $lg A $nt; con $lg B $nt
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
con $R CLK $clk0; con $R D $npi; con $R RESETN $nb1
set nr [mknet u_rr.relay_qn]; con $R QN $nr
set ::RORIG {}
for {set k 0} {$k < 20} {incr k} {
  set x [expr {200000 + $k * 50000}]
  set f [mkinst v.reg$k DFFASRHQNx1_ASAP7_75t_R $x 300000]
  con $f CLK [tapof $x]; con $f D $nt; con $f RESETN $nr
  set fn [mknet v.reg${k}_qn]; con $f QN $fn
  lappend ::RORIG [pin $f RESETN]
}
# original sink box per tap (centres), for check (11)
foreach tn {clk_t1 clk_t2 clk_t3} {
  set n $::NBYN($tn); set xs {}; set ys {}
  foreach t $::MEM($n) {set i $::ITI($t); lassign $::LOC($i) x y; lappend xs [expr {$x+100}]; lappend ys [expr {$y+135}]}
  set ::TAPBOX($tn) [list [tcl::mathfunc::min {*}$xs] [tcl::mathfunc::min {*}$ys] [tcl::mathfunc::max {*}$xs] [tcl::mathfunc::max {*}$ys]]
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
# (9) every S copy launches on its own tap: its D driver (L family) is on the same clock net
foreach i $::INSTS {
  set n [$i getName]
  if {[fam $n lpad.q0]} {
    set dn [lindex [back [$i findITerm D]] 0]
    if {[fam $dn lpad.r1] && [clkname $::IBYN($dn)] ne [clkname $i]} {lappend bad "cross-tap D $dn [clkname $::IBYN($dn)] -> $n [clkname $i]"}
  }
}
# (10) S copies are seated by lower-left: on the row of an existing register (the medoid leaf), not half a cell above it
set ys {}
foreach i $::INSTS {if {![string match *_rt* [$i getName]]} {dict set ys [lindex $::LOC($i) 1] 1}}
foreach i $::INSTS {set n [$i getName]; if {[string match "lpad.q0_rtap_*" $n] && ![dict exists $ys [lindex $::LOC($i) 1]]} {lappend bad "seat $n y [lindex $::LOC($i) 1] not a leaf row"}}
# (11) every new driver on a tap sits inside that tap's original sink box (CTS never gets a far sink)
foreach i $::INSTS {
  set n [$i getName]
  if {![string match *_rt* $n] || ![string match DFF* [[$i getMaster] getName]]} continue
  set c [clkname $i]
  if {![info exists ::TAPBOX($c)]} continue
  lassign $::TAPBOX($c) x0 y0 x1 y1
  lassign $::LOC($i) x y
  set cx [expr {$x+100}]; set cy [expr {$y+135}]
  if {$cx < $x0-60000 || $cx > $x1+60000 || $cy < $y0-30000 || $cy > $y1+30000} {lappend bad "outside tap $c: $n at $cx,$cy box $::TAPBOX($c)"}
}
puts "BAD [llength $bad]"
foreach b [lrange $bad 0 20] {puts "  $b"}
'''


def run_tcl(body, tmp_path, hook=HOOK):
    f = tmp_path / "t.tcl"
    f.write_text(MOCK + body.replace("@HOOK@", str(hook)))
    r = subprocess.run([TCLSH, str(f)], capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def full(tmp_path, hook=HOOK, extra="", legtap="set ::env(OT_RST_TREE_LEG_TAP) 0\n"):
    # the same-tap D contract of CHECKS holds only without LEG TAP (default on); test_default_leg_tap_* covers the default
    body = (f"set ::env(OT_RST_TREE) 1\n{legtap}set ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_JSON) {tmp_path}/rt.json\n{extra}"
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
    assert j["schema"] == "opentallas.rst_tree.v2" and j["report_only"] == 0
    s = [r for r in j["sources"] if r["src"] == "lpad.q0"][0]
    assert s["max_leg_before_um"] > 900 and s["max_leg_after_um"] <= 320 and s["depth_need"] == 0


def test_default_leg_tap_only_trades_the_same_tap_d_contract(tmp_path):
    """default (LEG TAP on): function, parity, local legs and async-on-tap all hold; the only findings are cross-tap D legs"""
    rc, out = full(tmp_path, legtap="")
    assert rc == 0 and re.search(r"^BAD \d+", out, re.M), out
    found = [l.strip() for l in out.split("\n") if l.startswith("  ") and "OT_RST" not in l]
    assert all(l.startswith("cross-tap D ") for l in found), found
    assert len(found) == int(re.search(r"^BAD (\d+)", out, re.M)[1]), out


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


DNT_B1 = "set ::NDNT($::NBYN(net_b1)) 1\n"


def dnt_pin_ok(tmp_path, hook=None):
    # net_b1 dont-touch: place1 (its driver) and everything on net_b1 stay exactly as they were; place1's input is a
    # pinned leaf still fed by S at the original parity; the other branch is treed; every load keeps S's function.
    body = (DNT_B1 + "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\n"
            "set onb1 {}; foreach o $::ORIG {set it [lindex $o 0]; if {[$it getNet] eq $::NBYN(net_b1)} {lappend onb1 $it}}\n"
            "source @HOOK@\nset bad 0; set moved 0\n"
            "foreach it $onb1 {if {[$it getNet] ne $::NBYN(net_b1)} {incr bad}}\n"
            "foreach o $::ORIG {lassign $o it par; lassign [back $it] dn dp; if {![fam $dn lpad.q0] || $dp != $par} {incr bad}; if {[lsearch $onb1 $it] < 0 && [$it getNet] ne $::NBYN(net_b1)} {incr moved}}\n"
            "puts \"KEPT [llength $onb1] BAD $bad MOVED $moved B1 [info exists ::IBYN(place1)] B2 [info exists ::IBYN(place2)]\"\n")
    rc, out = run_tcl(body, tmp_path, hook=hook) if hook else run_tcl(body, tmp_path)
    m = re.search(r"KEPT (\d+) BAD (\d+) MOVED (\d+) B1 (\d) B2 (\d)", out)
    ok = (rc == 0 and m is not None and int(m[1]) >= 20 and m[2] == "0" and int(m[3]) > 0 and m[4] == "1" and m[5] == "0"
          and "OT_RST_TREE pinned lpad.q0" in out and "dont_touch net net_b1" in out)
    return ok, out


def test_dont_touch_net_pins_its_driver_rest_is_treed(tmp_path):
    ok, out = dnt_pin_ok(tmp_path)
    assert ok, out


def test_dont_touch_source_net_is_skipped(tmp_path):
    body = ("set ::NDNT($::NBYN(lpad.q0_qn)) 1\nset ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\n"
            "set keep [lsort [lmap o $::ORIG {[lindex $o 0] getNet}]]\nsource @HOOK@\n"
            "puts \"SAME [expr {[lsort [lmap o $::ORIG {[lindex $o 0] getNet}]] eq $keep}]\"\n")
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "SAME 1" in out and "OT_RST_TREE skip lpad.q0 level 0: dont_touch net lpad.q0_qn" in out, out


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


# C-LPAD-RESET-LONG-PATH (S81-INT-R3-BITORDER FIXSPEC 11-29): a third launch stage M between the pin register P and L, seated
# next to P (t12: the two lane-pad stages sat 108 um apart).  Chain per S copy: P -> M family -> L family -> S family.
EQ_BODY = ("set M [mkinst lpad.rm DFFHQNx1_ASAP7_75t_R 700000 1310000]\n[pin $::IBYN(lpad.r1) D] disconnect\n"
           "con $M D $::NBYN(lpad.r0_q); con $M CLK $::NBYN(clk_t2)\nset nm [mknet lpad.rm_qn]; con $M QN $nm\n"
           "set im [mkinst _im_ INVx1_ASAP7_75t_R 700000 1300000]; con $im A $nm\nset nmi [mknet lpad.rm_q]; con $im Y $nmi\n"
           "con $::IBYN(lpad.r1) D $nmi\n@EXTRA@"
           "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
           "proc nld {i} {set n 0; foreach t $::II($i) {if {$::ITD($t) eq \"out\" && $::ITN($t) ne \"NULL\"} {foreach x $::MEM($::ITN($t)) "
           "{if {$::ITD($x) eq \"in\"} {set j $::ITI($x); if {[string match DFF* [[$j getMaster] getName]]} {incr n} else {incr n [nld $j]}}}}}; return $n}\n"
           "set P $::IBYN(lpad.r0); set worst 0; set nch 0; set mf 0; set bad 0\n"
           "foreach i $::INSTS {set n [$i getName]; if {[fam $n lpad.r1] || [fam $n lpad.rm]} {set f [nld $i]; if {$f > $mf} {set mf $f}}\n"
           " if {![fam $n lpad.q0]} continue\n"
           " lassign [back [$i findITerm D]] l lp; if {![fam $l lpad.r1] || $lp != 1} {incr bad; continue}\n"
           " lassign [back [$::IBYN($l) findITerm D]] m mp; if {![fam $m lpad.rm] || $mp != 1} {incr bad; continue}\n"
           " if {[lindex [back [$::IBYN($m) findITerm D]] 0] ne \"lpad.r0\"} {incr bad; continue}\n"
           " set legs [list [dist $P $::IBYN($m)] [dist $::IBYN($m) $::IBYN($l)] [dist $::IBYN($l) $i]]; incr nch\n"
           " set mx [tcl::mathfunc::max {*}$legs]; if {$mx > $worst} {set worst $mx}}\n"
           "puts \"NCH $nch BADCHAIN $bad WORSTLEG [expr {$worst/1000}] MAXLFAN $mf MLOC [join $::LOC($::IBYN(lpad.rm)) ,]\"\n")


def eq_run(tmp_path, hook=None, extra=""):
    rc, out = run_tcl(EQ_BODY.replace("@EXTRA@", extra), tmp_path, hook or HOOK)
    m = re.search(r"NCH (\d+) BADCHAIN (\d+) WORSTLEG (\d+) MAXLFAN (\d+) MLOC (\S+)", out)
    return rc, out, m


def eq_ok(tmp_path, hook=None):
    """EQUAL LEGS + LEG TAP (default): anchor P, 3 launch legs; halfway seating gives a 769 um leg, the tap-box clamp alone 859"""
    rc, out, m = eq_run(tmp_path, hook)
    return (rc == 0 and m is not None and int(m[1]) >= 15 and m[2] == "0" and int(m[3]) <= 650
            and "OT_RST_TREE src lpad.rm level 2" in out and "launch_depth 3 launch_fanout 4" in out), out


def test_launch_legs_are_equal_up_to_the_anchor(tmp_path):
    ok, out = eq_ok(tmp_path)
    assert ok, out


def taper_ok(tmp_path, hook=None):
    """TAPER: with the reach out of the way, every launch-stage driver feeds at most OT_RST_TREE_LAUNCH_FANOUT (4) registers"""
    rc, out, m = eq_run(tmp_path, hook, "set ::env(OT_RST_TREE_REACH_UM) 5000\n")
    return (rc == 0 and m is not None and m[2] == "0" and 1 <= int(m[4]) <= 4), out


def test_launch_stages_taper(tmp_path):
    ok, out = taper_ok(tmp_path)
    assert ok, out


def reseat_ok(tmp_path, hook=None):
    """a one-cluster launch stage (M, 3 loads) is not split but re-seated off the pin register toward its loads"""
    rc, out, m = eq_run(tmp_path, hook, "set ::env(OT_RST_TREE_LAUNCH_FANOUT) 64\nset ::env(OT_RST_TREE_REACH_UM) 5000\n")
    if m is None:
        return False, out
    x, y = (int(v) for v in m[5].split(","))
    return (rc == 0 and m[2] == "0" and re.search(r"OT_RST_TREE src lpad.rm level 2 round 1 leaves \d+ async 0 clusters 1 ", out) is not None
            and abs(x - 700000) + abs(y - 1310000) >= 100000), out


def test_one_cluster_launch_stage_is_reseated(tmp_path):
    ok, out = reseat_ok(tmp_path)
    assert ok, out


def latch_ok(tmp_path, hook=None):
    """LATCH: a latch driving 3 async pins (through an INV) is reported for the bind (lockup false), never treed"""
    body = ("set lk [mkinst u_lk.rst DHLx1_ASAP7_75t_R 300000 200000]\ncon $lk CLK $::NBYN(clk_t1); con $lk D $::NBYN(tie_h)\n"
            "set nk [mknet u_lk.q]; con $lk Q $nk\nset iv [mkinst _ilk_ INVx1_ASAP7_75t_R 300000 190000]; con $iv A $nk\n"
            "set nki [mknet u_lk.qn]; con $iv Y $nki\n"
            "for {set k 0} {$k < 3} {incr k} {set f [mkinst w.reg$k DFFASRHQNx1_ASAP7_75t_R [expr {100000+$k*400000}] 150000]; "
            "con $f CLK $::NBYN(clk_t1); con $f D $::NBYN(tie_h); con $f RESETN $nki; set q [mknet w.reg${k}_qn]; con $f QN $q}\n"
            f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_JSON) {tmp_path}/lk.json\nsource @HOOK@\n")
    rc, out = run_tcl(body, tmp_path, hook or HOOK)
    ok = rc == 0 and "OT_RST_TREE latch_async u_lk.rst async_loads 3 LOCKUP_FALSE" in out and "latch_async 1" in out
    if ok:
        j = json.loads((tmp_path / "lk.json").read_text())
        ok = j.get("latch_async") == [{"latch": "u_lk.rst", "async_loads": 3}]
    return ok, out


def test_latch_driving_async_pins_is_reported(tmp_path):
    ok, out = latch_ok(tmp_path)
    assert ok, out


def keep_ok(tmp_path, hook=None):
    """KEEP-BETTER (COORD 506f8ff): with every copy pin 100 ps worse, every source edit is undone and the netlist is the stock one"""
    body = (f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::SLACKPEN 100\n"
            "set before [snapshot]\nproc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
            "puts \"SAME [expr {[snapshot] eq $before}] UNDOS $::UNDOS\"\n")
    rc, out = run_tcl(body, tmp_path, hook or HOOK)
    return rc == 0 and "SAME 1" in out and "UNDOS 0" not in out and "keep_stock" in out, out


def hold_floor_ok(tmp_path, hook=None):
    """HOLD FLOOR: an edit that only costs hold/removal down to -60 ps is kept (repairable); down to -150 ps it is undone"""
    outs = []
    for pen, want in ((60, False), (150, True)):
        body = (f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::SLACKPEN_MIN {pen}\n"
                "set before [snapshot]\nproc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
                "puts \"SAME [expr {[snapshot] eq $before}] UNDOS $::UNDOS\"\n")
        rc, out = run_tcl(body, tmp_path, hook or HOOK)
        outs.append(out)
        if rc != 0 or (("SAME 1" in out and "keep_stock" in out) != want) or (not want and "UNDOS 0" not in out):
            return False, "\n".join(outs)
    return True, "\n".join(outs)


def test_hold_only_loss_within_floor_is_kept(tmp_path):
    ok, out = hold_floor_ok(tmp_path)
    assert ok, out


def test_tree_never_makes_a_net_worse(tmp_path):
    ok, out = keep_ok(tmp_path)
    assert ok, out


def local_ok(tmp_path, hook=None):
    """LOCAL REPAIR (COORD: judge after incremental repair): copies are 100 ps worse only while unrepaired -> with the per-edit
    repair every edit is kept (nothing undone), and only the edits' own nets were repaired (never an unrelated net)"""
    body = (f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::SLACKPEN_UNREP 100\n"
            "set ::PRE [array names ::NBYN]\nproc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
            "set own $::ot_rst_tree::newnets; foreach i $::INSTS {if {[string match *_rt* [$i getName]] || [string match *lpad* [$i getName]] || [string match *u_rr* [$i getName]]} {foreach t $::II($i) {if {$::ITD($t) eq \"out\" && $::ITN($t) ne \"NULL\"} {dict set own $::NNAME($::ITN($t)) 1}}}}\n"
            "set foreign 0; foreach n [lsort -unique $::REPAIRED] {if {![dict exists $own $n]} {incr foreign; puts \"FOREIGN $n\"}}\n"
            "puts \"UNDOS $::UNDOS REPAIRED [llength $::REPAIRED] FOREIGN $foreign\"\n")
    rc, out = run_tcl(body, tmp_path, hook or HOOK)
    ok = rc == 0 and "UNDOS 0 " in out and "keep_stock" not in out and "REPAIRED 0 " not in out and "FOREIGN 0" in out
    return ok, out


def test_edits_are_judged_after_local_repair(tmp_path):
    ok, out = local_ok(tmp_path)
    assert ok, out


def test_keep_better_off_keeps_old_behaviour(tmp_path):
    rc, out = full(tmp_path, extra="set ::env(OT_RST_TREE_KEEP_BETTER) 0\nset ::SLACKPEN 100\n")
    assert rc == 0 and "BAD 0" in out and "keep_stock" not in out, out


def test_repair_runs_once_after_edits(tmp_path):
    body = "set ::env(OT_RST_TREE) 1\nsource @HOOK@\nputs \"REPAIRS $::REPAIRS\"\n"
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "REPAIRS 1" in out and "OT_RST_TREE_REPAIR buffers" in out, out


def chain_run(tmp_path, extra="", hook=None):
    body = (f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::CHAINPEN 1\n{extra}"
            "set L0 [$::IBYN(lpad.r1) getLocation]\n"
            "proc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
            "set n 0; foreach i $::INSTS {if {[string match lpad.q0_rtap_* [$i getName]]} {incr n}}\n"
            "puts \"SCOPIES $n LMOVED [expr {[$::IBYN(lpad.r1) getLocation] ne $L0}]\"\n")
    return run_tcl(body, tmp_path, hook or HOOK)


def test_chain_move_commits_when_level0_alone_loses(tmp_path):
    rc, out = chain_run(tmp_path)
    assert rc == 0, out
    assert "keep_stock lpad.q0 level 0" in out and "OT_RST_TREE chain lpad.q0 kept" in out, out
    assert re.search(r"SCOPIES [1-9]\d* LMOVED 1", out) and "OT_RST_TREE_CHAIN committed 1" in out, out


def test_chain_move_off_keeps_stock(tmp_path):
    rc, out = chain_run(tmp_path, extra="set ::env(OT_RST_TREE_CHAIN) 0\n")
    assert rc == 0 and "chain lpad.q0" not in out and "SCOPIES 0" in out, out


def test_chain_move_without_gain_is_undone(tmp_path):
    body = ("set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::SLACKPEN 100\n"
            "set before [snapshot]\nproc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
            "puts \"SAME [expr {[snapshot] eq $before}]\"\n")
    rc, out = run_tcl(body, tmp_path)
    assert rc == 0 and "SAME 1" in out and "chain lpad.q0 undone" in out, out


# LOCAL ESTIMATE (12-25): the mock above plus what OpenROAD's estimator and timer keep.  A net is DIRTY after any change of its pins or of a cell on it, until a full estimate
# or an estimate of exactly that net after the timer was told; a slack read while a net is dirty is a stale one.  After a full estimate the estimator listens to netlist edits and
# repair_net then stops with EST-0104; repair_net ends the listening and empties the driver cache, without which a single estimate reads old drivers.
MOCK_EST = r'''
set ::LISTEN 0; set ::PEND 0; set ::DIRTY {}; set ::TOLD {}; set ::CACHE_OLD 0; set ::STALE 0; set ::SINGLE 0; set ::EST104 0
proc touch {n pend} {if {$n eq "NULL"} return; dict set ::DIRTY $n 1; if {$pend} {set ::CACHE_OLD 1; if {$::LISTEN} {set ::PEND 1}}}
array set ::SIZE {_ 0}; lappend ::ECOVARS SIZE
proc old_net {} {foreach n [dict keys $::DIRTY] {if {[info exists ::NBYN($::NNAME($n))] && [drv_of $n] ne {} && ![string match clk_* $::NNAME($n)]} {return $::NNAME($n)}}; return {}}
proc estimate_parasitics {args} {incr ::ESTS; if {$::ESTS > 1 && $::ot_rst_tree::local && [old_net] ne {}} {incr ::STALE; puts "LEFT [old_net]"}; set ::DIRTY {}; set ::PEND 0; set ::LISTEN 1; set ::CACHE_OLD 0}
rename itp itp0
proc itp {id m args} {
  if {$m eq "disconnect"} {touch $::ITN($id) 1}
  if {$m eq "is_driver"} {return [itp0 $id isOutputSignal]}
  set r [itp0 $id $m {*}$args]
  if {$m eq "connect"} {touch $::ITN($id) 1}
  return $r
}
rename instp instp0
proc instp {id m args} {
  if {$m eq "setLocation"} {foreach t $::II($id) {touch $::ITN($t) 0}}
  return [instp0 $id $m {*}$args]
}
rename netp netp0
proc netp {id m args} {
  if {$m eq "getSigType"} {return [expr {[string match clk_* $::NNAME($id)] ? "CLOCK" : "SIGNAL"}]}
  if {$m eq "connected_pin_iterator"} {set ::PIT $::MEM($id); return pit}
  return [netp0 $id $m {*}$args]
}
proc pit {m} {switch $m {has_next {return [llength $::PIT]} next {set p [lindex $::PIT 0]; set ::PIT [lrange $::PIT 1 end]; return $p} finish {}}}
proc netstate {} {set d {}; foreach n [array names ::NNAME] {if {[info exists ::NBYN($::NNAME($n))]} {set v {}; foreach t $::MEM($n) {set i $::ITI($t); lappend v $t $::LOC($i) [expr {[info exists ::SIZE($i)] ? $::SIZE($i) : 0}]}; dict set d $n $v}}; return $d}
rename odb::dbDatabase_undoEco undo0
proc odb::dbDatabase_undoEco {b} {
  set a [netstate]; undo0 $b; set c [netstate]
  dict for {n v} $c {if {![dict exists $a $n] || [dict get $a $n] ne $v} {touch $n 1}}
  foreach n [dict keys $::DIRTY] {if {![dict exists $c $n]} {dict unset ::DIRTY $n}}
}
rename odb::dbNet_destroy ndes0
proc odb::dbNet_destroy {n} {ndes0 $n; dict unset ::DIRTY $n}
rename rsz::repair_net_cmd rep0
proc rsz::repair_net_cmd {n ml sm cm} {
  if {$::PEND} {incr ::EST104; error "EST-0104"}
  set ::LISTEN 0; set ::CACHE_OLD 0
  # a repair may resize the driver; its guard estimates the nets it changed, an undo of it does not
  if {$::NNAME($n) ne "quiet_n"} {rep0 $n $ml $sm $cm; set d [drv_of $n]; if {$d ne {}} {incr ::SIZE($::ITI($d))}} elseif {[info exists ::QUIETBAD]} {mkinst extra BUFx6f_ASAP7_75t_R 0 0}
}
proc sta::set_pi_model_cmd {p rf mm a b c} {
  if {$rf ni {rise fall} || $mm ne "all"} {error "STA-2151"}
  dict set ::TOLD $::ITN($p) $rf 1
}
namespace eval est {}
proc est::estimate_parasitic_net {n} {
  incr ::SINGLE
  if {$::CACHE_OLD} {error "old driver cache"}
  if {[dict exists $::TOLD $n rise] && [dict exists $::TOLD $n fall]} {dict unset ::DIRTY $n}
  dict unset ::TOLD $n
}
rename get_property gp0
proc get_property {p prop} {
  if {[old_net] ne {}} {incr ::STALE; if {$::STALE < 9} {puts "STALEREAD [old_net]"}}
  return [gp0 $p $prop]
}
if {![info exists ::NOQUIET]} {
  set q [mkinst quiet_ff DFFHQNx1_ASAP7_75t_R 700000 1300000]; con $q CLK $clk0; con $q D $nt
  set ql [mkinst quiet_ld NAND2xp33_ASAP7_75t_R 705000 1300000]; con $ql B $nt
  set qn [mknet quiet_n]; con $q QN $qn; con $ql A $qn
}
set ::DIRTY {}; set ::CACHE_OLD 0
'''
SCENES = {"kept": "", "undone": "set ::SLACKPEN 100\n", "repair": "set ::SLACKPEN_UNREP 100\n", "chain": "set ::CHAINPEN 1\n"}
EST_LINE = re.compile(r"OT_RST_TREE_EST mode \w+ steps (\d+) nets (\d+) full (\d+) ")


def est_run(tmp_path, mode, scene, hook=None, pre=""):
    body = (pre + MOCK_EST + f"set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_EST) {mode}\n{SCENES[scene]}"
            "proc wrap {} {uplevel #0 {source @HOOK@}}\nwrap\n"
            "puts \"FULLS $::ESTS SINGLES $::SINGLE STALE $::STALE E104 $::EST104 DIRTYEND [dict size $::DIRTY]\"\nputs \"SNAP [snapshot]\"\n")
    return run_tcl(body, tmp_path, hook or HOOK)


def _decisions(out):
    return [ln for ln in out.splitlines() if ln.startswith(("SNAP", "OT_RST_TREE")) and not ln.startswith("OT_RST_TREE_EST")]


def est_ok(tmp_path, hook=None):
    outs = []
    for scene in SCENES:
        rc, ref = est_run(tmp_path, "full", scene, hook)
        outs.append(ref)
        m = EST_LINE.search(ref)
        if rc or not m or m[1] != m[3] or "SINGLES 0 " not in ref or "STALE 0 " not in ref:
            return False, "\n".join(outs)
        rc, out = est_run(tmp_path, "local", scene, hook)
        outs.append(out)
        m = EST_LINE.search(out)
        if rc or not m or int(m[1]) < 2 or m[3] != "0" or " STALE 0 E104 0 DIRTYEND 0" not in out or "FULLS 2 " not in out or _decisions(out) != _decisions(ref):
            return False, "\n".join(outs)
    return True, ""


def test_local_estimate_decides_like_the_full_one_and_never_reads_an_old_slack(tmp_path):
    ok, out = est_ok(tmp_path)
    assert ok, out[-6000:]


def test_local_is_the_default_and_check_compares_every_judgement(tmp_path):
    _rc, a = est_run(tmp_path, "local", "undone")
    rc, b = est_run(tmp_path, "{}", "undone")
    assert rc == 0 and "mode local" in b and _decisions(a) == _decisions(b), b
    rc, c = est_run(tmp_path, "check", "undone")
    assert rc == 0 and re.search(r"OT_RST_TREE_EST_CHECK compared [1-9]\d* largest_difference_ps 0", c) and _decisions(a) == _decisions(c) and " E104 0 " in c, c


@pytest.mark.parametrize("pre,what", [("set ::NOQUIET 1\n", "no quiet net"), ("rename sta::find_net fn0\nproc sta::find_net {n} {if {[lindex [info level -1] 0] eq {est}} {return NULL}; return [fn0 $n]}\n", "the timer has no net")])
def test_anything_unexpected_falls_back_to_full_estimates(tmp_path, pre, what):
    _rc, ref = est_run(tmp_path, "full", "undone")
    rc, out = est_run(tmp_path, "local", "undone", pre=pre)
    m = EST_LINE.search(out)
    assert rc == 0 and f"full from here on: {what}" in out and "STALE 0 " in out and int(m[3]) >= int(m[1]) - 1 and m[3] != "0", out
    assert [x for x in _decisions(out) if not x.startswith("SNAP")] == [x for x in _decisions(ref) if not x.startswith("SNAP")]


def test_a_quiet_net_that_changes_stops_the_stage(tmp_path):
    rc, out = est_run(tmp_path, "local", "kept", pre="set ::QUIETBAD 1\n")
    assert rc != 0 and "repair_net changed the net quiet_n" in out, out


# Each mutant breaks one property; the functional check must catch it.
def tree_ok(body, tmp_path, hook=None):
    rc, out = run_tcl(body, tmp_path, hook=hook) if hook else run_tcl(body, tmp_path)
    return rc, out


def sync_ok(tmp_path, hook=None, stage=1):
    # stage 1: S's D tied (S is a synchroniser first stage); stage 2: L's D tied (S samples a first stage)
    rew = ("[pin $::IBYN(lpad.q0) D] disconnect\ncon $::IBYN(lpad.q0) D $::NBYN(tie_h)\n" if stage == 1 else
           "[pin $::IBYN(lpad.r1) D] disconnect\ncon $::IBYN(lpad.r1) D $::NBYN(tie_h)\n")
    body = (rew + "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
            "set n 0; foreach i $::INSTS {if {[string match lpad.q0_rtap_* [$i getName]]} {incr n}}\nputs \"SCOPIES $n\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    want = "synchroniser first stage" if stage == 1 else "synchroniser second stage"
    return (rc == 0 and "SCOPIES 0" in out and f"OT_RST_TREE skip lpad.q0 level 0: {want}" in out), out


@pytest.mark.parametrize("stage", [1, 2])
def test_synchroniser_stages_are_never_copied(tmp_path, stage):
    ok, out = sync_ok(tmp_path, stage=stage)
    assert ok, out


def sync_launch_ok(tmp_path, hook=None):
    # P's D tied: L samples a first stage, so L is a second stage and must never be launched (S still is treed)
    body = ("[pin $::IBYN(lpad.r0) D] disconnect\ncon $::IBYN(lpad.r0) D $::NBYN(tie_h)\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
            "set n 0; set s 0; foreach i $::INSTS {if {[string match lpad.r1_rtap_* [$i getName]]} {incr n}; if {[string match lpad.q0_rtap_* [$i getName]]} {incr s}}\n"
            "puts \"LCOPIES $n SCOPIES $s\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"LCOPIES (\d+) SCOPIES (\d+)", out)
    return (rc == 0 and m is not None and m[1] == "0" and int(m[2]) >= 3), out


def test_synchroniser_second_stage_is_never_launched(tmp_path):
    ok, out = sync_launch_ok(tmp_path)
    assert ok, out


def sync_name_ok(tmp_path, hook=None):
    # a flop named like ot_rst_relay's async_reg chain is never copied, whatever its D
    body = ("set ::INAME($::IBYN(lpad.q0)) u_rr.sync_q_1; set ::IBYN(u_rr.sync_q_1) $::IBYN(lpad.q0)\nset ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
            "set s 0; foreach i $::INSTS {if {[string match u_rr.sync_q_1_rtap_* [$i getName]]} {incr s}}\nputs \"SCOPIES $s\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "SCOPIES 0" in out and "synchroniser stage (async_reg chain u_rr.sync_q_1)" in out), out


def test_sync_named_flop_is_never_copied(tmp_path):
    ok, out = sync_name_ok(tmp_path)
    assert ok, out


def sync3_ok(tmp_path, hook=None):
    # SYNC_STAGES=3: P's D tied, so P, L and S are stages 1-3; S must be skipped as stage 3
    body = ("[pin $::IBYN(lpad.r0) D] disconnect\ncon $::IBYN(lpad.r0) D $::NBYN(tie_h)\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_SYNC_STAGES) 3\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
            "set s 0; foreach i $::INSTS {if {[string match lpad.q0_rtap_* [$i getName]]} {incr s}}\nputs \"SCOPIES $s\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "SCOPIES 0" in out and "OT_RST_TREE skip lpad.q0 level 0: synchroniser stage 3" in out), out


def test_deeper_synchroniser_chain_is_never_copied(tmp_path):
    ok, out = sync3_ok(tmp_path)
    assert ok, out


GUARD_SYNC = '  if {$ss ne ""} {return $ss}'


def audit_ok(tmp_path, hook=None):
    # the guard's sync line removed: the independent audit must refuse the stage (non-zero exit, REFUSE lines)
    src = (hook or HOOK).read_text()
    assert src.count(GUARD_SYNC) == 1
    m = tmp_path / "rst_tree_noguard.tcl"
    m.write_text(src.replace(GUARD_SYNC, ""))
    body = ("[pin $::IBYN(lpad.q0) D] disconnect\ncon $::IBYN(lpad.q0) D $::NBYN(tie_h)\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n")
    rc, out = tree_ok(body, tmp_path, m)
    return (rc != 0 and "OT_RST_TREE_REFUSE sync-chain copy lpad.q0_rtap_" in out), out


def test_sync_audit_refuses_a_copied_stage(tmp_path):
    ok, out = audit_ok(tmp_path)
    assert ok, out


def hb_ok(tmp_path, hook=None):
    body = ("set ::IM($::IBYN(place2)) M_HB4xp67_ASAP7_75t_R\nset ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\n"
            "set onb2 {}; foreach o $::ORIG {set it [lindex $o 0]; if {[$it getNet] eq $::NBYN(net_b2)} {lappend onb2 $it}}\n"
            "source @HOOK@\nset bad 0\n"
            "foreach it $onb2 {if {[$it getNet] ne $::NBYN(net_b2)} {incr bad}}\n"
            "foreach o $::ORIG {lassign $o it par; lassign [back $it] dn dp; if {![fam $dn lpad.q0] || $dp != $par} {incr bad}}\n"
            "puts \"HB [info exists ::IBYN(place2)] N [llength $onb2] BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"HB (\d) N (\d+) BAD (\d+)", out)
    return (rc == 0 and m is not None and m[1] == "1" and int(m[2]) >= 20 and m[3] == "0" and "hold cell place2" in out), out


def test_hold_cells_and_their_loads_are_kept(tmp_path):
    ok, out = hb_ok(tmp_path)
    assert ok, out


def rounds_ok(tmp_path, hook=None):
    # U drives only R's RESETN when the census is taken; R's copies take R's RESETN net, so U only becomes a wide source
    # through the pass's own edits: round 2 must tree it (every R-family RESETN leg local again)
    body = ("set U [mkinst u.up DFFHQNx1_ASAP7_75t_R 600000 100000]\ncon $U CLK $::NBYN(clk_t2); con $U D $::NBYN(lpad.r0_q)\n"
            "set nu [mknet u.up_qn]; con $U QN $nu\n[pin $::IBYN(u_rr.relay) RESETN] disconnect\ncon $::IBYN(u_rr.relay) RESETN $nu\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\nset bad 0; set nr 0\n"
            "foreach i $::INSTS {set n [$i getName]; if {[fam $n u_rr.relay]} {incr nr; lassign [back [$i findITerm RESETN]] dn dp;"
            " if {![fam $dn u.up]} {incr bad} elseif {[dist $::IBYN($dn) $i] > 320000} {incr bad}}}\n"
            "puts \"NR $nr BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"NR (\d+) BAD (\d+)", out)
    return (rc == 0 and m is not None and int(m[1]) >= 3 and m[2] == "0" and "OT_RST_TREE src u.up level 0 round 2" in out), out


def test_upstream_source_widened_by_the_pass_is_treed_next_round(tmp_path):
    ok, out = rounds_ok(tmp_path)
    assert ok, out


def dleg_ok(tmp_path, hook=None):
    body = "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_LAUNCH_DEPTH) 0\nsource @HOOK@\n"
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"depth_need_d (\d+)", out)
    return (rc == 0 and "OT_RST_TREE dleg lpad.q0 max_um" in out and m is not None and int(m[1]) >= 1), out


def test_long_d_leg_is_reported(tmp_path):
    ok, out = dleg_ok(tmp_path)
    assert ok, out


def names_ok(tmp_path, hook=None):
    # S on a gated, non-tap clock with a hierarchical name: copies stay on it, and their names keep the lec.py form
    body = ("set g [mknet {u.g[0]$gclk}]\n[pin $::IBYN(lpad.q0) CLK] disconnect\ncon $::IBYN(lpad.q0) CLK $g\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_LAUNCH_DEPTH) 0\nsource @HOOK@\n"
            "set n 0; set bad 0; foreach i $::INSTS {set nm [$i getName]; if {[string match lpad.q0_rtap_* $nm] && [string match DFF* [[$i getMaster] getName]]} {incr n;"
            " if {![regexp {_rtap_[A-Za-z0-9_]+$} $nm]} {incr bad}; if {[clkname $i] ne {u.g[0]$gclk}} {incr bad}}}\n"
            "puts \"N $n BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"N (\d+) BAD (\d+)", out)
    return (rc == 0 and m is not None and int(m[1]) >= 2 and m[2] == "0"), out


def test_copy_names_are_lec_safe_on_any_clock(tmp_path):
    ok, out = names_ok(tmp_path)
    assert ok, out


def stuck_ok(tmp_path, hook=None):
    # a dont-touch sink may not be re-pointed: it keeps its net, so that net's driver (place1) stays and still sees S
    body = ("set ::IDNT($::IBYN(u_rr.rst0)) 1\nset ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\n"
            "set bad 0\nforeach o $::ORIG {lassign $o it par; lassign [back $it] dn dp; if {![fam $dn lpad.q0] || $dp != $par} {incr bad}}\n"
            "set onb1 [expr {[[pin $::IBYN(u_rr.rst0) RESETN] getNet] eq $::NBYN(net_b1)}]\n"
            "puts \"ONB1 $onb1 P1 [info exists ::IBYN(place1)] BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "ONB1 1 P1 1 BAD 0" in out and "dont_touch load u_rr.rst0/RESETN" in out), out


def test_dont_touch_load_keeps_its_net(tmp_path):
    ok, out = stuck_ok(tmp_path)
    assert ok, out


def seat_ok(tmp_path, hook=None):
    # rows of 27 um (mock) on a 54-dbu site grid, and a macro over sinks 10..20: every new cell is on a row, on the grid,
    # and not inside the macro
    body = ("mkrows\nset mac [mkinst mac0 MACRO_X 300000 550000 FIRM]\nset ::BBSZ($mac) {200000 250000}\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\nset bad 0; set n 0\n"
            "foreach i $::INSTS {set nm [$i getName]; if {![string match *_rt* $nm]} continue; incr n; lassign $::LOC($i) x y;"
            " if {$y % 27000 || $x % 54} {incr bad; puts \"OFFGRID $nm $x $y\"};"
            " set cx [expr {$x+100}]; set cy [expr {$y+135}];"
            " if {$cx > 300000 && $cx < 500000 && $cy > 550000 && $cy < 800000} {incr bad; puts \"INMACRO $nm $x $y\"}}\n"
            "foreach o $::ORIG {lassign $o it par; set dn [lindex [back $it] 0]; if {$dn ne \"NONE\" && [dist $::IBYN($dn) [$it getInst]] > 400000} {incr bad; puts \"FAR $dn\"}}\n"
            "puts \"N $n BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"N (\d+) BAD (\d+)", out)
    return (rc == 0 and m is not None and int(m[1]) >= 5 and m[2] == "0"), out


def test_seats_are_on_rows_and_out_of_macros(tmp_path):
    ok, out = seat_ok(tmp_path)
    assert ok, out


def margin_ok(tmp_path, hook=None):
    # plain by default (the repair is design-wide): no margins (kv_leaf t4: +3,937 unrelated buffers) and no wire cap
    # (kv_leaf t3: dont-touch hold chains, RSZ-3006); each only on request
    body = "set ::env(OT_RST_TREE) 1\nset ::env(CAP_MARGIN) 20\nsource @HOOK@\nputs \"RARGS <$::RARGS>\"\n"
    rc, out = tree_ok(body, tmp_path, hook)
    ok = rc == 0 and "RARGS <>" in out
    body3 = ("set ::env(OT_RST_TREE) 1\nset ::env(CAP_MARGIN) 20\nset ::env(OT_RST_TREE_REPAIR_MARGINS) 1\nsource @HOOK@\n"
             "puts \"RARGS $::RARGS\"\n")
    rc3, out3 = tree_ok(body3, tmp_path, hook)
    ok = ok and rc3 == 0 and "RARGS -cap_margin 20" in out3
    out += out3
    body2 = "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR_WIRE_UM) 250\nsource @HOOK@\nputs \"RARGS $::RARGS\"\n"
    rc2, out2 = tree_ok(body2, tmp_path, hook)
    return ok and rc2 == 0 and "-max_wire_length 250" in out2, out + out2


def test_repair_uses_the_flow_margins(tmp_path):
    ok, out = margin_ok(tmp_path)
    assert ok, out


def order_ok(tmp_path, hook=None):
    rc, out = full(tmp_path, hook=hook) if hook else full(tmp_path)
    ok = rc == 0 and "BAD 0" in out and "OT_RST_TREE src u_rr.relay " in out and "OT_RST_TREE src lpad.q0 " in out
    return ok and out.index("OT_RST_TREE src u_rr.relay ") < out.index("OT_RST_TREE src lpad.q0 "), out


def scope_ok(tmp_path, hook=None):
    # the repair sees only the tree's own nets (rt names); every other net is dont-touch during it and restored after
    body = ("set ::NDNT($::NBYN(net_b2)) 1\nset ::env(OT_RST_TREE) 1\nsource @HOOK@\n"
            "set bad 0; foreach n $::FREE {if {[string match *_rt* $n]} continue; set rl 0;"
            " foreach t $::MEM($::NBYN($n)) {if {[string match *_rt* [$::ITI($t) getName]]} {set rl 1}}; if {!$rl} {incr bad; puts \"FREE $n\"}}\n"
            "foreach n {lpad.r1_qn tie_h pin_in u_rr.relay_qn} {if {[info exists ::NBYN($n)] && $::NDNT($::NBYN($n))} {incr bad; puts \"STUCK $n\"}}\n"
            "if {[info exists ::NBYN(net_b2)] && !$::NDNT($::NBYN(net_b2))} {incr bad; puts \"LOST net_b2\"}\n"
            "puts \"NFREE [llength $::FREE] BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    m = re.search(r"NFREE (\d+) BAD (\d+)", out)
    return (rc == 0 and m is not None and int(m[1]) >= 3 and m[2] == "0"), out


def test_repair_is_scoped_to_the_tree_nets(tmp_path):
    ok, out = scope_ok(tmp_path)
    assert ok, out


def copy_inputs_ok(tmp_path, hook=None):
    # without launch the S copies hang on S's own D net (lpad.r1_q): that net gained loads, so it must be repaired too
    body = ("set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_LAUNCH_DEPTH) 0\nset ::env(OT_RST_TREE_BUFNET_MIN) 0\nsource @HOOK@\n"
            "puts \"INSCOPE [expr {[lsearch -exact $::FREE lpad.r1_q] >= 0}]\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "INSCOPE 1" in out), out


def bufnet_ok(tmp_path, hook=None):
    # a logic-driven net feeding >= BUFNET_MIN tap copies joins the repair scope (QC coll_core u_rrl_300), no copy made
    body = ("set nq [mknet qc_rrl]; set g [mkinst u_rrl_300 NAND2xp33_ASAP7_75t_R 100000 100000]; con $g Y $nq\n"
            "for {set k 0} {$k < 4} {incr k} {set f [mkinst u_x$k/q_rtap_clk_t1 DFFASRHQNx1_ASAP7_75t_R [expr {100000+$k*300000}] 1000000]; con $f RESETN $nq}\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_BUFNET_MIN) 4\nsource @HOOK@\n"
            "puts \"INSCOPE [expr {[lsearch -exact $::FREE qc_rrl] >= 0}]\"\n"
            "set c 0; foreach i $::INSTS {if {[string match u_rrl_300_* [$i getName]]} {incr c}}; puts \"RRLCOPIES $c\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "INSCOPE 1" in out and "RRLCOPIES 0" in out and "OT_RST_TREE bufnet qc_rrl tap_copy_loads 4" in out), out


def test_net_driving_many_tap_copies_is_buffered(tmp_path):
    ok, out = bufnet_ok(tmp_path)
    assert ok, out


def test_nets_that_gain_copy_loads_are_repaired(tmp_path):
    ok, out = copy_inputs_ok(tmp_path)
    assert ok, out


def xtap_ok(tmp_path, hook=None):
    # a small, local async source on clk_t1 whose three loads sit within 40 um, one of them clocked by clk_t3: no span or
    # radius reason to tree it, but its arc to the clk_t3 flop crosses taps - it must get a clk_t3 driver
    body = ("set Q [mkinst q.src DFFHQNx1_ASAP7_75t_R 100000 100000]\ncon $Q CLK $::NBYN(clk_t1); con $Q D $::NBYN(lpad.r0_q)\n"
            "set nq [mknet q.src_qn]; con $Q QN $nq\n"
            "foreach {nm x tp} {q.a 110000 clk_t1 q.b 120000 clk_t1 q.c 130000 clk_t3} {set f [mkinst $nm DFFASRHQNx1_ASAP7_75t_R $x 110000];"
            " con $f CLK $::NBYN($tp); con $f D $::NBYN(tie_h); con $f RESETN $nq; set fn [mknet ${nm}_qn]; con $f QN $fn}\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nsource @HOOK@\nset bad 0\n"
            "foreach nm {q.a q.b q.c} {lassign [back [pin $::IBYN($nm) RESETN]] dn dp; if {![fam $dn q.src] || $dp != 0} {incr bad; puts \"FN $nm $dn $dp\"} elseif {[clkname $::IBYN($dn)] ne [clkname $::IBYN($nm)]} {incr bad; puts \"XT $nm $dn\"}}\n"
            "puts \"BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "BAD 0" in out), out


def test_cross_tap_async_leaf_gets_a_driver_on_its_tap(tmp_path):
    ok, out = xtap_ok(tmp_path)
    assert ok, out


def stray_ok(tmp_path, hook=None):
    # KV-RESET 12-05 (kv3_hg_v1p2 u_rrl_340 -> u_ft_ft1_o_3/RESETN): a FIRM source with ONE async load whose polarity INV and
    # repair buffer sit ~900 um away from both FIRM ends is rebuilt (INV at the load, detour gone, same register, same
    # polarity); a lone-load source whose INV is next to its load (q.near) is left byte-as-is
    body = ("set Q [mkinst q.stray DFFHQNx1_ASAP7_75t_R 100000 100000 FIRM]\ncon $Q CLK $::NBYN(clk_t1); con $Q D $::NBYN(lpad.r0_q)\n"
            "set nq [mknet q.stray_qn]; con $Q QN $nq\n"
            "set iv [mkinst q.stray_inv INVx2_ASAP7_75t_R 1000000 300000]; con $iv A $nq; set nv [mknet q.stray_y]; con $iv Y $nv\n"
            "set bf [mkinst q.stray_buf BUFx6f_ASAP7_75t_R 1000000 320000]; con $bf A $nv; set nb [mknet q.stray_b]; con $bf Y $nb\n"
            "set f [mkinst q.leaf DFFASRHQNx1_ASAP7_75t_R 110000 110000 FIRM]; con $f CLK $::NBYN(clk_t1); con $f D $::NBYN(tie_h); con $f RESETN $nb\n"
            "set fn [mknet q.leaf_qn]; con $f QN $fn\n"
            "set Q2 [mkinst q.near DFFHQNx1_ASAP7_75t_R 100000 400000 FIRM]\ncon $Q2 CLK $::NBYN(clk_t1); con $Q2 D $::NBYN(lpad.r0_q)\n"
            "set nq2 [mknet q.near_qn]; con $Q2 QN $nq2\n"
            "set iv2 [mkinst q.near_inv INVx2_ASAP7_75t_R 105000 405000]; con $iv2 A $nq2; set nv2 [mknet q.near_y]; con $iv2 Y $nv2\n"
            "set f2 [mkinst q.nleaf DFFASRHQNx1_ASAP7_75t_R 110000 410000 FIRM]; con $f2 CLK $::NBYN(clk_t1); con $f2 D $::NBYN(tie_h); con $f2 RESETN $nv2\n"
            "set fn2 [mknet q.nleaf_qn]; con $f2 QN $fn2\n"
            "set ::env(OT_RST_TREE) 1\nset ::env(OT_RST_TREE_REPAIR) 0\nset ::env(OT_RST_TREE_LAUNCH_DEPTH) 0\nsource @HOOK@\nset bad 0\n"
            "lassign [back [pin $::IBYN(q.leaf) RESETN]] dn dp hops\n"
            "if {$dn ne {q.stray} || $dp != 1 || $hops != 1} {incr bad; puts \"FN $dn $dp $hops\"}\n"
            "set t [[pin $::IBYN(q.leaf) RESETN] getNet]; set d [drv_of $t]; if {$d eq {} || [dist [$d getInst] $::IBYN(q.leaf)] > 100000} {incr bad; puts \"INV not at the load\"}\n"
            "if {[info exists ::IBYN(q.stray_buf)] || [info exists ::IBYN(q.stray_inv)]} {incr bad; puts \"old leg kept\"}\n"
            "if {![info exists ::IBYN(q.near_inv)]} {incr bad; puts \"near INV removed\"}\n"
            "puts \"BAD $bad\"\n")
    rc, out = tree_ok(body, tmp_path, hook)
    return (rc == 0 and "BAD 0" in out and "OT_RST_TREE_STRAY fixed 1 " in out), out


def test_lone_load_source_with_a_stray_inverter_is_rebuilt(tmp_path):
    ok, out = stray_ok(tmp_path)
    assert ok, out


SPECIAL = {
    "no_order": order_ok,
    "sync1": lambda t, m: sync_ok(t, m, 1),
    "sync3": sync3_ok,
    "sync_name": lambda t, m: sync_name_ok(t, m),
    "no_sync_audit": audit_ok,
    "sync2": lambda t, m: sync_launch_ok(t, m),
    "no_guard_lv0": lambda t, m: sync_ok(t, m, 2),
    "no_hb_pin": hb_ok,
    "no_rounds": rounds_ok,
    "no_sanitize": names_ok,
    "no_stuck": stuck_ok,
    "no_dleg": dleg_ok,
    "no_macro": seat_ok,
    "row_y_only": seat_ok,
    "no_margin": margin_ok,
    "wire_default": margin_ok,
    "margins_default": margin_ok,
    "no_scope": scope_ok,
    "no_copy_inputs": copy_inputs_ok,
    "no_bufnet": bufnet_ok,
    "no_xtap_trigger": xtap_ok,
    "no_stray_trigger": stray_ok,
    "stray_off_by_default": stray_ok,
    "no_restore": scope_ok,
    "no_keep": keep_ok,
    "no_local_repair": local_ok,
    "repair_after_eco": local_ok,
    "no_undo": keep_ok,
    "keep_no_new_pins": keep_ok,
    "half_leg": eq_ok,
    "no_legtap": eq_ok,
    "legtap_default_off": eq_ok,
    "depth2": eq_ok,
    "no_taper": taper_ok,
    "no_reseat": reseat_ok,
    "no_latch": latch_ok,
    "no_hold_floor": hold_floor_ok,
    "hold_floor_ignored": hold_floor_ok,
}


MUTANTS = {
    "est_untold": ("foreach p $drv {foreach rf {rise fall} {sta::set_pi_model_cmd $p $rf all 0 0 0}}", ""),
    "est_no_guard_first": ("if {$local && ![quiet_guard]}", "if {0}"),
    "est_no_guard": ("if {![quiet_guard]} {est_full \"no quiet net\"; return}", ""),
    "est_undo_run": ("       est $tn\n       puts", "       puts"),
    "est_undo_chain": ("   est $tn\n   return", "   return"),
    "est_before": ("set mine [list $S]; set tn [touched $mine]", "set mine [list $S]; set tn {}"),
    "est_before_chain": ("  set tn [touched $mine]\n  odb::dbDatabase_beginEco $blk", "  set tn {}\n  odb::dbDatabase_beginEco $blk"),
    "est_new_cells": ("lappend mine [lindex $d 1]}", "}"),
    "est_no_final": ("if {$nest > $nestfull} {estimate_parasitics -placement}", ""),
    "no_local_repair": ('if {[env OT_RST_TREE_LOCAL_REPAIR 1] eq "1"} {', "if {0} {"),
    "repair_after_eco": ("   if {[catch {rsz::repair_net_cmd $n 0 0 0} e]}", "   if {[catch {expr 0} e]}"),
    "no_keep": (' proc worse {b a eps} { return [expr {$b ne "" && $a ne "" && $a < $b - $eps}] }', ' proc worse {b a eps} { return 0 }'),
    "no_undo": ("       odb::dbDatabase_undoEco $blk\n", ""),
    "keep_no_new_pins": ("lappend sn {*}[inst_names [lindex $d 1]]; ", ""),
    "parity": ("set p2 [expr {[is_inv $inst] ? 1 - $par : $par}]", "set p2 $par"),
    "no_order": ("if {$ln ne $n && [dict exists $cand $ln] && ![dict exists $done $ln]} {set ready 0; break}", ""),
    "no_seat": ("    seat $drv {*}$m\n    incr ncopy", "    incr ncopy"),
    "no_tap": ("    if {$lc ne {} && [dict exists $taps [$lc getName]]} {set key [$lc getName]}", ""),
    "no_launch": ("if {$L ne {} && [guard $L] eq \"\"} { lappend work [list [$L getName] [expr {$lv+1}]] }", ""),
    "port_launch": ('if {$k eq "port"} {return "port-fed D"}', ""),
    "sync1": ('if {$k == 1} {return "synchroniser first stage (constant D)"}', ""),
    "sync2": ('set n [env OT_RST_TREE_SYNC_STAGES 2]', 'set n [env OT_RST_TREE_SYNC_STAGES 1]'),
    "sync3": ('return "synchroniser stage $k (D chain to a constant through [$cur getName])"', 'return ""'),
    "sync_name": ('if {[string match *sync_q* [$inst getName]]} {return', 'if {0} {return'),
    "no_sync_audit": ('   error "OT_RST_TREE refused: [llength $sbad] cop(ies) inside a synchroniser chain"', ""),
    "no_guard_lv0": ("   set g [guard $inst]", "   set g \"\""),
    "no_hb_pin": ('   if {[is_hb $inst]} {lappend whys "hold cell [$inst getName]"; lappend leaves [list $it $par]; continue}', ""),
    "no_rounds": ("for {set round 1} {$round <= $nrounds} {incr round} {", "for {set round 1} {$round <= 1} {incr round} {"),
    "no_sanitize": ("regsub -all {[^A-Za-z0-9_]} $k _ ks", "set ks $k"),
    "no_stuck": ("  if {[ploads $net $par $depth leaves tree whys]} {return 0}", "  ploads $net $par $depth leaves tree whys"),
    "launch_notap": ("[analyse $blk $S $taps $lfan [expr {max($hp, $reach)}] 1]", "[analyse $blk $S $taps $lfan [expr {max($hp, $reach)}] 0]"),
    "no_dleg": ("   if {$len > $reach} {\n    incr ndn", "   if {0} {\n    incr ndn"),
    "seat_center": ("set lx [expr {$x - $w/2}]; set ly [expr {$y - $h/2}]", "set lx $x; set ly $y"),
    "no_macro": ("if {$x > $mx0 && $x < $mx1 && $y > $my0 && $y < $my1} {", "if {0} {"),
    "row_y_only": ("if {$bd < 0 || $dy+$dx < $bd} {set bd [expr {$dy+$dx}]; set best [list $ry $sx0 $sx1]}\n    }\n   }\n   for", "if {$bd < 0 || $dy < $bd} {set bd $dy; set best [list $ry $sx0 $sx1]}\n    }\n   }\n   for"),
    "no_margin": ("if {[env CAP_MARGIN \"\"] ne \"\"} {lappend args -cap_margin $::env(CAP_MARGIN)}", ""),
    "wire_default": ("set wl [env OT_RST_TREE_REPAIR_WIRE_UM 0]", "set wl [env OT_RST_TREE_REPAIR_WIRE_UM 300]"),
    "margins_default": ('if {[env OT_RST_TREE_REPAIR_MARGINS 0] eq "1"} {', "if {1} {"),
    "no_scope": ("    if {[catch {$n setDoNotTouch 1}]} continue", "    continue"),
    "no_bufnet": ("   foreach bn $bufnets {dict set newnets $bn 1}", ""),
    "no_copy_inputs": ("[$drv findITerm $mt] connect [$it getNet]; dict set newnets [[$it getNet] getName] 1}", "[$drv findITerm $mt] connect [$it getNet]}"),
    "no_tapbox": ("    set m [inbox $k $m]\n    seat $drv {*}$m", "    seat $drv {*}$m"),
    "no_xtap_trigger": ("   if {!$xt && ($x1-$x0)+($y1-$y0) < $minspan && $far <= $rad} continue", "   if {($x1-$x0)+($y1-$y0) < $minspan && $far <= $rad} continue"),
    "no_stray_trigger": ("   if {!$stray} continue", "   if {0} continue"),
    "stray_off_by_default": ("[env OT_RST_TREE_STRAY 1] ne \"1\"", "[env OT_RST_TREE_STRAY 0] ne \"1\""),
    "no_restore": ("   foreach n $held { $n setDoNotTouch 0 }", ""),
    "no_pin": ("    lappend leaves [list $it $par]\n   }\n  }\n  return $stuck\n }", "    lappend leaves {}\n   }\n  }\n  return $stuck\n }"),
    "no_cleanup": ("    if {$loads == 0} {", "    if {0} {"),
    "no_split": ("if {[llength $items] <= $fan && ($x1-$x0)+($y1-$y0) <= $hp} {return [list $items]}", "return [list $items]"),
    "half_leg": ("set nleg [expr {max(2, $al - $lv + 1)}]", "set nleg 2"),
    "no_legtap": ("if {$lv > 0} {set k [legtap $k $m]}", ""),
    "depth2": ("set ldepth [env OT_RST_TREE_LAUNCH_DEPTH 3]", "set ldepth [env OT_RST_TREE_LAUNCH_DEPTH 2]"),
    "no_taper": ("[analyse $blk $S $taps $lfan [expr {max($hp, $reach)}] 1]", "[analyse $blk $S $taps $fan [expr {max($hp, $reach)}] 1]"),
    "no_reseat": ("($ronly || ![reseat_far $S $a $lv $dbu])", "1"),
    "legtap_default_off": ('if {[env OT_RST_TREE_LEG_TAP 1] ne "1"', 'if {[env OT_RST_TREE_LEG_TAP 0] ne "1"'),
    "no_hold_floor": ("([worse $b_min $a_min $keps] && $a_min < -$khf)", "[worse $b_min $a_min $keps]"),
    "hold_floor_ignored": ("([worse $b_min $a_min $keps] && $a_min < -$khf)", "0"),
    "no_latch": ("[regexp {^(DHL|DLL)} [mname $u]]", "0"),
    "firm_launch": ("if {[$S getPlacementStatus] in {FIRM LOCKED COVER}} {return \"fixed source ([$S getPlacementStatus])\"}", ""),
}


SPECIAL.update({n: est_ok for n in MUTANTS if n.startswith("est_")})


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
    if name in SPECIAL:
        ok, out = SPECIAL[name](tmp_path, m)
        assert not ok, f"mutant {name} survived:\n{out}"
        return
    if name == "no_pin":
        ok, out = dnt_pin_ok(tmp_path, hook=m)
        assert not ok, f"mutant {name} survived:\n{out}"
        return
    rc, out = full(tmp_path, hook=m)
    assert rc != 0 or "BAD 0" not in out, f"mutant {name} survived:\n{out}"


def test_gen_phys_wires_the_hook_opt_in(tmp_path):
    import gen_phys as G
    cfg, hook = G.rst_tree_cfg({}, {})          # DEFAULT ON (COORD 506f8ff): tree + removal repair
    assert cfg == ["export OT_RST_TREE = 1", "export OT_RST_REMOVAL = 1"] and "source /work/rst_tree.tcl" in hook
    assert G.rst_tree_cfg({}, {"OT_RST_TREE": "0"}) == ([], "")
    assert G.rst_tree_cfg({}, {"OT_RST_REMOVAL": "0"})[0] == ["export OT_RST_TREE = 1"]
    cfg, hook = G.rst_tree_cfg({"clock": {"rst_tree": True}}, {})
    assert cfg[0] == "export OT_RST_TREE = 1" and "source /work/rst_tree.tcl" in hook
    cfg, hook = G.rst_tree_cfg({"clock": {"rst_tree": {"fanout": 24, "radius_um": 120, "launch_depth": 1}}}, {})
    assert "export OT_RST_TREE_FANOUT = 24" in cfg and "export OT_RST_TREE_RADIUS_UM = 120" in cfg and "export OT_RST_TREE_LAUNCH_DEPTH = 1" in cfg
    cfg, hook = G.rst_tree_cfg({}, {"OT_RST_TREE": "1"})
    assert cfg[0] == "export OT_RST_TREE = 1" and hook
    c = (HERE / "cts_post.tcl").read_text()
    assert c.index("rst_removal.tcl") < c.index("pg_connect.tcl]]") and '"rst_removal.tcl"' in (HERE / "gen_phys.py").read_text()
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
