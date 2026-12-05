foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/aperture-grt.odb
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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_clone_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_clone_net_$n]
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
set f [open /work/aperture-grt-tt.tsv]
set count 0
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack>=-25 || ![string match *ti_b* $sp] || ![string match lkf_* $ep]} continue
 set dst [term $ep]
 set launch [term $sp]
 set orig [$launch getInst]
 set master [[$orig getMaster] getName]
 if {![regexp {^DFFHQNx[0-9]+_ASAP7_75t_R$} $master]} {puts "AC_SKIP $sp $master";continue}
 set root [clock_root [[$orig findITerm CLK] getNet]]
 if {![dict exists $leaves $root]} {error "no leaf for $root $sp"}
 set it [driver [$dst getNet]]
 set parity 0
 while {$it ne $launch} {
  set g [$it getInst]
  set master [[$g getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $master]} {error "unexpected $master in $ep"}
  if {[string match INV* $master]} {set parity [expr {!$parity}]}
  set it [driver [[$g findITerm A] getNet]]
 }
 lassign [$orig getLocation] sx sy
 lassign [[$dst getInst] getLocation] dx dy
 set dnet [[$orig findITerm D] getNet]
 lassign [[[driver $dnet] getInst] getLocation] ux uy
 set offset [expr {3500+($count*787)%7500}]
 set opts [list [expr {73440-$offset}] [expr {289440+$offset}]]
 lassign $opts x1 x2
 set x [expr {abs($ux-$x1)+abs($dx-$x1)<abs($ux-$x2)+abs($dx-$x2)?$x1:$x2}]
 set y [expr {int(($sy+$dy)*0.5)}]
 set near ""
 set best 10000000
 foreach leaf [dict get $leaves $root] {
  lassign $leaf net lx ly
  set dist [expr {abs($x-$lx)+abs($y-$ly)}]
  if {$dist<$best} {set best $dist;set near $net}
 }
 set input [via_bay $dnet $x $uy $y]
 set clone [cell [[$orig getMaster] getName] $x $y]
 [$clone findITerm D] connect $input
 [$clone findITerm CLK] connect $near
 set q [outnet $clone QN]
 set q [buffered $q $x $y $parity]
 set q [via_bay $q $x $y $dy]
 $dst disconnect
 $dst connect $q
 puts "AC_DUP $sp $ep [$clone getName] parity=$parity clk=[$near getName] distance=$best"
 incr count
}
close $f
puts "AC_CLONED paths=$count added=$n"
set f [open /work/aperture-grt-ff.tsv]
set nh 0
set done {}
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack>=15 || ![string match u_head3_e*/* $ep]} continue
 set dp [term $ep]
 set lp [term $sp]
 if {$dp eq "NULL" || $lp eq "NULL" || [dict exists $done $dp]} continue
 set li [$lp getInst]
 if {![string match DFFH* [[$li getMaster] getName]]} continue
 # Interpose only on an original face-flop launch. An existing low-lockup path is left intact.
 set old [$dp getNet]
 set d [driver $old]
 if {[string match ac_lk_* [[$d getInst] getName]]} continue
 set ck [$li findITerm CLK]
 lassign [$li getLocation] x y
 set l [odb::dbInst_create $b [$db findMaster DLLx2_ASAP7_75t_R] ac_fix_lk_$nh]
 set q [odb::dbNet_create $b ac_fix_lq_$nh]
 [$l findITerm D] connect $old
 [$l findITerm CLK] connect [$ck getNet]
 [$l findITerm Q] connect $q
 $dp disconnect
 $dp connect $q
 $l setLocation $x $y
 $l setPlacementStatus PLACED
 dict set done $dp 1
 incr nh
}
close $f
puts "AC_NEW_HOLD $nh"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all nativefix
ot_pg_require_bound nativefix
write_db /work/nativefix-pre.odb
global_route -end_incremental -resistance_aware -allow_congestion -congestion_iterations 50 -congestion_report_file /work/nativefix-congestion.rpt -verbose
estimate_parasitics -global_routing
puts "AC_NATIVEFIX tt=[worst_slack -max]"
write_guides /work/nativefix.guide
write_db /work/nativefix-grt.odb
