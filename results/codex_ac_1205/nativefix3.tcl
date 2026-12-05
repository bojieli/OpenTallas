foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/nativefix2-grt.odb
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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_r3_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_r3_net_$n]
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
set taps {}
foreach net [$b getNets] {
 if {![regexp {^clknet_} [$net getName]]} continue
 set buf [[driver $net] getInst]
 lassign [$buf getLocation] x y
 dict lappend taps [clock_root $net] [list $net $x $y]
}
set groups {}
foreach reg [$b getInsts] {
 if {![regexp {^ac_(clone|r2)_} [$reg getName]] || ![string match DFF* [[$reg getMaster] getName]]} continue
 set pin [$reg findITerm CLK]
 lassign [$reg getLocation] x y
 dict lappend groups [list [clock_root [$pin getNet]] [expr {$x/20000}] [expr {$y/28000}]] $pin
}
proc ckbuf {net x y} {
 set i [cell BUFx24_ASAP7_75t_R $x $y]
 [$i findITerm A] connect $net
 set out [outnet $i Y]
 $out setSigType CLOCK
 return $out
}
dict for {group pins} $groups {
 lassign $group root gx gy
 set x 0
 set y 0
 foreach p $pins {lassign [[$p getInst] getLocation] px py; incr x $px; incr y $py}
 set x [expr {$x/[llength $pins]}]
 set y [expr {$y/[llength $pins]}]
 set best 100000000
 foreach tap [dict get $taps $root] {
  lassign $tap net xx yy
  set cost [expr {abs($x-$xx)+abs($y-$yy)}]
  if {[string match *leaf* [$net getName]]} {incr cost 35000}
  if {$cost<$best} {set best $cost;set source $net;set sx $xx;set sy $yy}
 }
 # Enter the receiver's side bay and follow it along the long dimension.
 set dist [expr {abs($x-$sx)+abs($y-$sy)}]
 if {$dist>70000} {
  set source [ckbuf $source $sx $sy]
  if {abs($sx-$x)>90000} {
   # Cross a macro on an upper metal layer without placing cells inside it.
   set source [ckbuf $source $x $sy]
  }
  set steps [expr {int(abs($y-$sy)/68000)}]
  for {set j 1} {$j<=$steps} {incr j} {
   set source [ckbuf $source $x [expr {int($sy+($y-$sy)*$j/double($steps+1))}]]
  }
 }
 set source [ckbuf $source $x $y]
 foreach p $pins {$p disconnect; $p connect $source}
}
set p [term {u_head3_u_score.u_rof.q[0]$_DFF_PN0_/CLK}]
lassign [[$p getInst] getLocation] x y
set q [ckbuf [$p getNet] $x $y]
$p disconnect
$p connect $q
puts "AC_R3 clock_groups=[dict size $groups] added_buffers=$n"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all nativefix3
ot_pg_require_bound nativefix3
write_db /work/nativefix3-pre.odb
global_route -end_incremental -resistance_aware -allow_congestion -congestion_iterations 40 -congestion_report_file /work/nativefix3-congestion.rpt -verbose
estimate_parasitics -global_routing
puts "AC_R3_STA tt=[worst_slack -max]"
write_guides /work/nativefix3.guide
write_db /work/nativefix3-grt.odb
