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
 set i [odb::dbInst_create $b [$db findMaster $master] ac_drcf_[incr n]]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc outnet {i pin} {
 global b n
 set q [odb::dbNet_create $b ac_drcf_net_$n]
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
set leaves {}
foreach net [$b getNets] {
 if {![regexp {^clknet_leaf_} [$net getName]]} continue
 set buf [[driver $net] getInst]
 lassign [$buf getLocation] x y
 dict lappend leaves [clock_root $net] [list $net $x $y]
}
if {![llength $leaves]} {error "no t2 leaves"}

# Plan on the original netlist so a later shared branch cannot change an earlier trace.
set cuts {}
set npaths 0
set f [open /work/measured-tt.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=35 || ![string match *ti_b* $sp] || ![string match lkf_* $ep]} continue
 set launch [term $sp]
 set dest [term $ep]
 set gates {}
 set cursor [driver [$dest getNet]]
 while {$cursor ne $launch} {
  set cell_i [$cursor getInst]
  set m [[$cell_i getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $m]} {error "non-buffer arc in $sp -> $ep at $m"}
  lappend gates $cell_i
  set cursor [driver [[$cell_i findITerm A] getNet]]
 }
 set gates [lreverse $gates]
 set steps [llength $gates]
 if {$steps<2} {error "short chain $sp -> $ep"}
 set idx [expr {int(($steps-1)*0.56)}]
 set pivot [lindex $gates $idx]
 set par 0
 foreach g [lrange $gates 0 [expr {$idx-1}]] {
  if {[string match INV* [[$g getMaster] getName]]} {set par [expr {!$par}]}
 }
 if {[dict exists $cuts $pivot] && [dict get $cuts $pivot] ne [list $launch $par]} {error "two functions assigned to [$pivot getName]"}
 dict set cuts $pivot [list $launch $par]
 incr npaths
}
close $f
set shared {}
set nc 0
dict for {pivot bits} $cuts {
 lassign $bits launch par
 set org [$launch getInst]
 set root [clock_root [[$org findITerm CLK] getNet]]
 set dnet [[$org findITerm D] getNet]
 lassign [[[driver $dnet] getInst] getLocation] ux uy
 lassign [$pivot getLocation] x y
 set k [list [$org getId] [expr {$x/20000}] [expr {$y/30000}]]
 if {![dict exists $shared $k]} {
  set best 10000000
  foreach tap [dict get $leaves $root] {
   lassign $tap net tx ty
   set dist [expr {abs($tx-$x)+abs($ty-$y)}]
   if {$dist<$best} {set best $dist; set clk $net}
  }
  set bx [expr {abs($x-68000)+abs($ux-68000)<abs($x-296000)+abs($ux-296000)?68000:296000}]
  set input [via_bay $dnet $bx $uy $y]
  set dup [cell [[$org getMaster] getName] $x $y]
  [$dup findITerm D] connect $input
  [$dup findITerm CLK] connect $clk
  dict set shared $k [outnet $dup QN]
  incr nc
 }
 set q [dict get $shared $k]
 if {$par} {set q [buffered $q $x $y 1]}
 set p [$pivot findITerm A]
 $p disconnect
 $p connect $q
}
puts "AC_MID_CUT targets=$npaths selected_existing_buffers=[dict size $cuts] shared_flops=$nc"
set f [open /work/measured-tt.tsv]
set count 0
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 set kp [expr {$slack < -42 && [string match u_head3_e0/u_kt__kp_in* $ep]}]
 if {!$kp} continue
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
 if {$kp} {
  set bb [[$dst getInst] getBBox]
  lassign [lrange [$dst getAvgXY] end-1 end] px py
  set side [lindex [lsort -integer -index 0 [list [list [expr {abs($px-[$bb xMin])}] left] [list [expr {abs($px-[$bb xMax])}] right] [list [expr {abs($py-[$bb yMin])}] bottom] [list [expr {abs($py-[$bb yMax])}] top]]] 0 1]
  set x $px; set y $py
  switch $side {left {set x [expr {[$bb xMin]-2800}]} right {set x [expr {[$bb xMax]+2800}]} bottom {set y [expr {[$bb yMin]-2800}]} top {set y [expr {[$bb yMax]+2800}]}}
 }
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
 if {!$kp} {set q [via_bay $q $x $y $dy]}
 $dst disconnect
 $dst connect $q
 puts "AC_DUP $sp $ep [$clone getName] parity=$parity clk=[$near getName] distance=$best"
 incr count
}
close $f
puts "AC_CLONED paths=$count added=$n"
set taps {}
foreach net [$b getNets] {
 if {![regexp {^clknet_} [$net getName]]} continue
 set buf [[driver $net] getInst]
 lassign [$buf getLocation] x y
 dict lappend taps [clock_root $net] [list $net $x $y]
}
set groups {}
set cluster_size {}
foreach reg [$b getInsts] {
 if {![string match ac_drcf_* [$reg getName]] || ![string match DFF* [[$reg getMaster] getName]]} continue
 set pin [$reg findITerm CLK]
 lassign [$reg getLocation] x y
 set area [list [clock_root [$pin getNet]] [expr {$x/20000}] [expr {$y/28000}]]
 dict incr cluster_size $area
 dict lappend groups [concat $area [expr {([dict get $cluster_size $area]-1)/12}]] $pin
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
set f [open /work/measured-ff.tsv]
set hold 0
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=1} continue
 set pin [term $ep]
 if {$pin eq "NULL" || ![$pin isInputSignal]} continue
 set old [$pin getNet]
 if {$old eq "NULL"} continue
 set inst [$pin getInst]
 if {[[$inst getMaster] isBlock]} {set inst [[driver $old] getInst]}
 set buf [cell HB4xp67_ASAP7_75t_R {*}[$inst getLocation]]
 [$buf findITerm A] connect $old
 set q [outnet $buf Y]
 $pin disconnect
 $pin connect $q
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
puts "AC_EXTRACTED_ECO clones=$count hold_cells=$hold clock_groups=[dict size $groups] moved=$moves touched=[dict size $changed] reopened=$reopened"
write_db /work/measured-pre.odb
pin_access
global_route -allow_congestion -resistance_aware -critical_nets_percentage 20 -congestion_iterations 45 -verbose -congestion_report_file /work/measured-congestion.rpt
source /work/retire_singletons.tcl
write_db /work/measured-grt.odb
