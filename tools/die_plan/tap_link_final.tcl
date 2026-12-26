# LAST tap assignment pass over the real short register links (opt-in OT_TAP_LINK_FINAL=1), after every other tap step.
# A register Q that reaches a register D over at most two cells within OT_TAP_LINK_UM (64) pays the tap window on hold when both sit
# on different taps.  tap_pair_affinity.tcl runs early and with chain / ring bonds of any length: qwen sle_su_c kept 2,200 such links
# across taps, 918 of its 1,084 failing internal hold ends.  This pass takes the final assignment and those links only, uses the same planner
# (whole groups move, no link inside a tap is ever cut) and then COUNTS what is left: more than OT_TAP_LINK_MAX (20) links stop the step
# before the clock trees are built.  Clock pins only; no data, reset or cell change.
source [file join [file dirname [info script]] tap_pair_plan.tcl]
namespace eval ::ot_tap_link {
 proc opt {name default} { if {[info exists ::env($name)] && $::env($name) ne ""} { return $::env($name) }; return $default }
 proc fixed {inst} { return [regexp {(^|[/.])(u_rsync_t[0-9]+|u_rst_root|u_rst_in|u_run_root|u_run_in|u_[rs]rl_[0-9]+(_[rgb])?)[/.]} $inst] }
 proc cross {regs links} {
  set n 0
  foreach e $links { lassign $e d a b; if {[lindex [dict get $regs $a] 3] ne [lindex [dict get $regs $b] 3]} {incr n} }
  return $n
 }
 proc run {} {
  global ct_taps
  # the groups of these passes are unknown here: a chain with hops above OT_TAP_LINK_UM could be pulled apart without a word
  foreach v {OT_TAP_CHAIN_AFFINITY OT_TAP_RELAY_COHORT OT_PINREG_TAPS} {
   if {[string trim [opt $v 0]] ne "0"} { error "OT_TAP_LINK cannot run together with $v" }
  }
  set blk [ord::get_db_block]; set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set um [opt OT_TAP_LINK_UM 64]; set cap [opt OT_TAP_LINK_CAP [opt OT_TAP_MAX_SINKS 1300]]; set rad [opt OT_TAP_LINK_RADIUS_UM 400]
  set limit [opt OT_TAP_LINK_GROUP 256]; set max [opt OT_TAP_LINK_MAX 20]
  set tapxy {}; set load {}; set regs {}; set nfix 0
  foreach tp $ct_taps {
   set net [lindex $tp 1]; set nm [$net getName]; dict set tapxy $nm [list [lindex $tp 2] [lindex $tp 3]]; set n 0
   foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    incr n; set inst [$it getInst]; set m [$inst getMaster]
    if {[$m isBlock] || ![string match {DFF*} [$m getName]] || [[$it getMTerm] getName] ni {CLK CLKN}} continue
    if {[fixed [$inst getName]]} {incr nfix; continue}
    set bb [$inst getBBox]
    dict set regs [$inst getName] [list $it [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}] $nm]
   }
   dict set load $nm $n
  }
  set links {}
  dict for {name row} $regs {
   lassign $row it x y t; set front {}; set seen {}
   foreach o [[$it getInst] getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} {lappend front [$o getNet]} }
   for {set d 0} {$d<=2 && [llength $front]} {incr d} {
    set next {}
    foreach net $front {
     if {[dict exists $seen [$net getName]]} continue
     dict set seen [$net getName] 1
     if {[llength [$net getITerms]]>64} continue
     foreach s [$net getITerms] {
      if {![$s isInputSignal]} continue
      set si [$s getInst]; if {[[$si getMaster] isBlock]} continue
      if {[[$si getMaster] isSequential]} {
       set sn [$si getName]
       if {$sn eq $name || ![dict exists $regs $sn]} continue
       lassign [dict get $regs $sn] sit sx sy st; set dd [expr {abs($sx-$x)+abs($sy-$y)}]
       if {$dd<=$um*$dbu} {lappend links [list $dd $name $sn]}
      } else {
       foreach o [$si getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} {lappend next [$o getNet]} }
      }
     }
    }
    set front $next
   }
  }
  set before [cross $regs $links]
  set r [::ot_tap_pair::plan $regs $links $tapxy $load $cap [expr {$rad*$dbu}] $limit 12 [expr {2*$limit}]]
  set moved 0
  dict for {name row} [dict get $r regs] {
   lassign $row it x y t; if {$t eq [lindex [dict get $regs $name] 3]} continue
   $it disconnect; $it connect [$blk findNet $t]; incr moved
  }
  # counted again from the database, not from the planner
  set now {}
  dict for {name row} $regs { lset row 3 [[[lindex $row 0] getNet] getName]; dict set now $name $row }
  set after [cross $now $links]; set big 0
  foreach tp $ct_taps { set n 0; foreach it [[lindex $tp 1] getITerms] {if {[$it isInputSignal]} {incr n}}; if {$n>$big} {set big $n} }
  puts "OT_TAP_LINK registers [dict size $regs] fixed $nfix links [llength $links] (<= $um um) across taps $before -> $after, clock pins moved $moved, biggest tap $big, cap $cap radius_um $rad group $limit max $max"
  if {$after>$max} { error "OT_TAP_LINK $after short register links across taps, limit $max: raise OT_TAP_LINK_CAP / OT_TAP_LINK_RADIUS_UM or move the taps" }
 }
}
::ot_tap_link::run
