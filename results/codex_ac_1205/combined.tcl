foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/ret.odb
read_sdc /work/constraint.sdc
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
pin_access
set_global_routing_layer_adjustment M4-M7 0.0
global_route -resistance_aware -critical_nets_percentage 20 -congestion_iterations 50 -congestion_report_iter_step 10 -congestion_report_file /work/combined-base-congestion.rpt -verbose -allow_congestion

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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_retfix_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_retfix_net_$n]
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
set seen {}
set f [open /work/ret-grt-ff.tsv]
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack>=1 || [dict exists $seen $ep]} continue
 set p [term $ep]
 if {$p eq "NULL"} continue
 dict set seen $ep 1
 set old [$p getNet]
 set li [[term $sp] getInst]
 if {[[$p getInst] getMaster] eq "NULL"} {error "missing master"}
 if {[[[$p getInst] getMaster] isBlock]} {set anchor $li} else {set anchor [$p getInst]}
 lassign [$anchor getLocation] x y
 if {$slack < -35} {
  set add [cell DLLx2_ASAP7_75t_R $x $y]
  [$add findITerm CLK] connect [[$li findITerm CLK] getNet]
  [$add findITerm D] connect $old
  set q [outnet $add Q]
 } else {
  set add [cell HB4xp67_ASAP7_75t_R $x $y]
  [$add findITerm A] connect $old
  set q [outnet $add Y]
 }
 $p disconnect
 $p connect $q
}
close $f
set f [open /work/ret-grt-tt.tsv]
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack>=-41 || [dict exists $seen $ep]} continue
 dict set seen $ep 1
 set i [[term $ep] getInst]
 set p [$i findITerm CLK]
 set old [$p getNet]
 set add [cell BUFx12f_ASAP7_75t_R {*}[$i getLocation]]
 [$add findITerm A] connect $old
 set q [outnet $add Y]
 $q setSigType CLOCK
 $p disconnect
 $p connect $q
}
close $f
puts "AC_COMBINED edits=$n"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all retfix
ot_pg_require_bound retfix
write_db /work/combined-pre.odb
global_route -end_incremental -resistance_aware -allow_congestion -congestion_iterations 40 -congestion_report_file /work/combined-congestion.rpt -verbose
estimate_parasitics -global_routing
puts "AC_COMBINED_STA tt=[worst_slack -max]"
write_guides /work/combined.guide
write_db /work/combined-grt.odb

write_global_route_segments /work/combined-grt.segments
