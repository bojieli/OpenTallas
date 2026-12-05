foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/routed_seed.odb
read_sdc /work/constraint.sdc
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0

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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_mfix_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_mfix_net_$n]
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
set prior_loc {}
set prior_conn {}
foreach inst [$b getInsts] {
 dict set prior_loc [$inst getId] [$inst getLocation]
 foreach it [$inst getITerms] {
  if {[$it getSigType] in {POWER GROUND}} continue
  dict set prior_conn [$it getId] [$it getNet]
 }
}
set n 0
set f [open /work/measured-tt.tsv]
set targets 0
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=-25 || ![string match ac_drcf_*/QN $sp] || ![string match lkf_*/D $ep]} continue
 set launch [term $sp]
 set dst [term $ep]
 set src [$launch getNet]
 set cursor [driver [$dst getNet]]
 set parity 0
 while {$cursor ne $launch} {
  set gate [$cursor getInst]
  set m [[$gate getMaster] getName]
  if {![regexp {^(INV|BUF|HB)} $m]} {error "unexpected pure-path arc: $m $sp -> $ep"}
  if {[string match INV* $m]} {set parity [expr {!$parity}]}
  set cursor [driver [[$gate findITerm A] getNet]]
 }
 lassign [[$launch getInst] getLocation] sx sy
 lassign [[$dst getInst] getLocation] dx dy
 set bx [expr {abs($sx-69000)+abs($dx-69000)<abs($sx-294000)+abs($dx-294000)?69000:294000}]
 set q [buffered $src $sx $sy $parity]
 set q [buffered $q $bx $sy]
 set hops [expr {int(abs($dy-$sy)/65000)}]
 for {set j 1} {$j<=$hops} {incr j} {
  set q [buffered $q $bx [expr {int($sy+($dy-$sy)*$j/double($hops+1))}]]
 }
 set q [buffered $q $bx $dy]
 $dst disconnect
 $dst connect $q
 incr targets
}
close $f
puts "AC_MID_SHORTCUT repaired_links=$targets buffers=$n"
set f [open /work/measured-ff.tsv]
set hold 0
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=2 || ![string match */D $ep]} continue
 set pin [term $ep]
 if {$pin eq "NULL" || ![$pin isInputSignal]} continue
 set old [$pin getNet]
 if {$old eq "NULL"} continue
 set inst [$pin getInst]
 if {[[$inst getMaster] isBlock]} {set inst [[driver $old] getInst]}
 set depth [expr {$slack < -20 ? 3 : ($slack < -8 ? 2 : 1)}]
 for {set j 0} {$j<$depth} {incr j} {
  set buf [cell HB4xp67_ASAP7_75t_R {*}[$inst getLocation]]
  [$buf findITerm A] connect $old
  set old [outnet $buf Y]
 }
 $pin disconnect
 $pin connect $old
 incr hold
}
close $f
detailed_placement
check_placement
set changed {}
set moves 0
foreach inst [$b getInsts] {
 set id [$inst getId]
 set added [expr {![dict exists $prior_loc $id]}]
 set moved [expr {!$added && [$inst getLocation] ne [dict get $prior_loc $id]}]
 if {$moved} {incr moves}
 foreach it [$inst getITerms] {
  if {[$it getSigType] in {POWER GROUND}} continue
  set net [$it getNet]
  if {$added || $moved} {
   if {$net ne "NULL"} {dict set changed $net 1}
  }
  if {!$added} {
   set old [dict get $prior_conn [$it getId]]
   if {$old ne $net} {
    if {$old ne "NULL"} {dict set changed $old 1}
    if {$net ne "NULL"} {dict set changed $net 1}
   }
  }
 }
}
set reopened 0
dict for {net dummy} $changed {
 if {[$net isSpecial] || [$net getSigType] in {POWER GROUND}} continue
 set w [$net getWire]
 if {$w ne "NULL"} {odb::dbWire_destroy $w; incr reopened}
 grt::add_net_to_route $net
}
source /work/pg_connect.tcl
ot_pg_connect_all measured
ot_pg_require_bound measured
puts "AC_EXTRACTED_ECO hold_endpoints=$hold hold_cells=$n moved=$moves touched=[dict size $changed] reopened=$reopened"
write_db /work/measured-pre.odb
pin_access
global_route -allow_congestion -resistance_aware -critical_nets_percentage 20 -congestion_iterations 45 -verbose -congestion_report_file /work/measured-congestion.rpt
source /work/retire_singletons.tcl
write_db /work/measured-grt.odb
