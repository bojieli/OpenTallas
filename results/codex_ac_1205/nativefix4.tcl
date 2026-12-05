foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/nativefix3-grt.odb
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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_r4_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_r4_net_$n]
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
set f [open /work/nativefix3-grt-ff.tsv]
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack>=0} continue
 set pin [term $ep]
 if {$pin eq "NULL" || [[$pin getMTerm] getName] ne "D"} {error "unexpected hold endpoint $ep"}
 set src [$pin getNet]
 lassign [[$pin getInst] getLocation] x y
 for {set j 0} {$j<($slack < -20 ? 3 : 1)} {incr j} {
  set add [cell HB4xp67_ASAP7_75t_R $x $y]
  [$add findITerm A] connect $src
  set src [outnet $add Y]
 }
 $pin disconnect
 $pin connect $src
}
close $f
puts "AC_R4 targeted_hold_cells=$n"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all nativefix4
ot_pg_require_bound nativefix4
write_db /work/nativefix4-pre.odb
global_route -end_incremental -resistance_aware -allow_congestion -congestion_iterations 40 -congestion_report_file /work/nativefix4-congestion.rpt -verbose
estimate_parasitics -global_routing
puts "AC_R4_STA tt=[worst_slack -max]"
write_guides /work/nativefix4.guide
write_db /work/nativefix4-grt.odb
