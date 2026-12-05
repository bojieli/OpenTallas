foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/nativefix-grt.odb
read_sdc /work/constraint.sdc
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -start_incremental -allow_congestion
set b [ord::get_db_block]
set db [ord::get_db]
set regs {}
foreach i [$b getInsts] {dict set regs [string map {\\ {}} [$i getName]] $i}
proc term {name} {
 global regs
 set ix [string last / $name]
 if {![dict exists $regs [string range $name 0 [expr {$ix-1}]]]} {return NULL}
 return [[dict get $regs [string range $name 0 [expr {$ix-1}]]] findITerm [string range $name [expr {$ix+1}] end]]
}
proc driver {net} {
 set out {}
 foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend out $t}}
 if {[llength $out]!=1} {error "expected single driver [$net getName]"}
 return [lindex $out 0]
}
proc cell {master x y} {
 global b db n
 set i [odb::dbInst_create $b [$db findMaster $master] ac_r2_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_r2_net_$n]
 [$i findITerm $pin] connect $q
 return $q
}
proc buffered {src x y {inv 0}} {
 set name [expr {$inv?"INVx5_ASAP7_75t_R":"BUFx16f_ASAP7_75t_R"}]
 set i [cell $name $x $y]
 [$i findITerm A] connect $src
 return [outnet $i Y]
}
proc via_bay {src x y0 y1} {
 set count [expr {int(abs($y0-$y1)/100000)}]
 for {set t 1} {$t<=$count} {incr t} {
  set y [expr {int($y0+($y1-$y0)*$t/double($count+1))}]
  set src [buffered $src $x $y]
 }
 return $src
}
proc clock_root {net} {
 set visited {}
 set polarity 0
 while {1} {
  if {[dict exists $visited $net]} {error "cyclic clock net"}
  dict set visited $net 1
  set ports [$net getBTerms]
  if {[llength $ports]} {return [list [[lindex $ports 0] getName] $polarity]}
  set buf [[driver $net] getInst]
  set typ [[$buf getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $typ]} {return [list [$net getName] $polarity]}
  if {[string match INV* $typ]} {set polarity [expr {!$polarity}]}
  set net [[$buf findITerm A] getNet]
 }
}
set n 0
set leaves {}
foreach net [$b getNets] {
 if {![regexp {^clknet_leaf_} [$net getName]]} continue
 set buf [[driver $net] getInst]
 lassign [$buf getLocation] x y
 dict lappend leaves [clock_root $net] [list $net $x $y]
}
if {![llength $leaves]} {error "no t2 leaves"}
set f [open /work/nativefix-grt-ff.tsv]
set h 0
set pads 0
set visited {}
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=3 || [dict exists $visited $ep]} continue
 set dp [term $ep]
 if {$dp eq "NULL" || [[$dp getMTerm] getName] ne "D"} continue
 dict set visited $ep 1
 set cap [$dp getInst]
 set orig [$dp getNet]
 lassign [$cap getLocation] x y
 if {[string match ac_clone_* [$cap getName]] && [string match DFFH* [[$cap getMaster] getName]]} {
  set latch [cell DFFLQx4_ASAP7_75t_R $x $y]
  [$latch findITerm CLK] connect [[$cap findITerm CLK] getNet]
  [$latch findITerm D] connect $orig
  set q [outnet $latch Q]
  incr h
 } else {
  if {$slack>=0} continue
  set buf [cell HB4xp67_ASAP7_75t_R $x $y]
  [$buf findITerm A] connect $orig
  set q [outnet $buf Y]
  incr pads
 }
 $dp disconnect
 $dp connect $q
}
close $f
puts "AC_R2 falling=$h single_delays=$pads"
set dp [term {u_head3_e0/u_kt__gf_in[12]}]
set lp [term {lkf_nk_head3_e0_u_kt_gf_in[10]$_DFF_P_/QN}]
if {$lp eq "NULL" || $dp eq "NULL"} {error "GF pins"}
set src [$lp getInst]
set itk [driver [$dp getNet]]
set parity 0
while {$itk ne $lp} {
 set gi [$itk getInst]
 set master [[$gi getMaster] getName]
 if {![regexp {^(INV|BUF|HB)} $master]} {error "GF combinational path $master"}
 if {[string match INV* $master]} {set parity [expr {!$parity}]}
 set itk [driver [[$gi findITerm A] getNet]]
}
# The two target M5 pins are along the mirrored e0 top edge at y=233.28 um.
# Use a legal standard-cell row adjacent to that edge for the new launch.
set x 208000
set y 236000
set orig_clock [[$src findITerm CLK] getNet]
set root [clock_root $orig_clock]
set best 100000000
set ck $orig_clock
foreach leaf [dict get $leaves $root] {
 lassign $leaf net lx ly
 set dist [expr {abs($x-$lx)+abs($y-$ly)}]
 if {$dist<$best} {set ck $net;set best $dist}
}
set inv [driver $ck]
set ck [[[$inv getInst] findITerm A] getNet]
set gf [cell [[$src getMaster] getName] $x $y]
[$gf findITerm D] connect [[$src findITerm D] getNet]
[$gf findITerm CLK] connect $ck
set q [outnet $gf QN]
set q [buffered $q $x $y $parity]
$dp disconnect
$dp connect $q
puts "AC_R2_GF parity=$parity oldloc=[$src getLocation] clock=[$ck getName]"
set cp [term {u_head3_u_score.u_rof.q[0]$_DFF_PN0_/CLK}]
if {$cp eq "NULL"} {error "score clock"}
set old [$cp getNet]
lassign [[$cp getInst] getLocation] x y
set buf [cell BUFx12f_ASAP7_75t_R $x $y]
[$buf findITerm A] connect $old
set q [outnet $buf Y]
$q setSigType CLOCK
$cp disconnect
$cp connect $q
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all nativefix2
ot_pg_require_bound nativefix2
write_db /work/nativefix2-pre.odb
global_route -end_incremental -resistance_aware -allow_congestion -congestion_iterations 40 -congestion_report_file /work/nativefix2-congestion.rpt -verbose
estimate_parasitics -global_routing
puts "AC_R2_STA tt=[worst_slack -max]"
write_guides /work/nativefix2.guide
write_db /work/nativefix2-grt.odb
