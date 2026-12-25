# S81-R0HOP 11-30 (FABLE-RC-S81 problem 4): hold margin for the private reset copy chains (reset_replicate copy_depth:
# <driver>_r<k>_s0 -> _s1 -> ... -> <driver>_r<k>, zero logic between).  reset_chain_spread.tcl puts the stages hundreds of um
# apart, so two stages of one chain land on different clock taps and the tap-to-tap skew is a hold failure (col_h9_r0_p4
# routed: s0 on clk_t39, s1 on clk_t30 / clk_t10, FF -12.4 ps).  Per chain (PRE_CTS, from clock_taps.tcl after reset
# affinity; on when OT_RESET_CHAIN_SPREAD=1, OT_RESET_CHAIN_HOLD=0 = off):
#   1. every earlier stage takes the clock tap of the last stage when it is within OT_RESET_CHAIN_TAP_UM (default 400) of it
#      (clock pin only), so launch and capture share one insertion delay;
#   2. one HB4xp67 delay cell goes in front of the D pin of every stage that is fed by another stage of its chain (a buffer:
#      no logic, no register, no cycle).
namespace eval ::ot_rst_chain {
 proc pin {inst names} {
  foreach it [$inst getITerms] {if {[[$it getMTerm] getName] in $names} {return $it}}
  return {}
 }
 proc run {} {
  global ct_taps
  set blk [ord::get_db_block]
  set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set lim [expr {[info exists ::env(OT_RESET_CHAIN_TAP_UM)] ? $::env(OT_RESET_CHAIN_TAP_UM) : 400.0}]
  set cell HB4xp67_ASAP7_75t_R
  set master [[ord::get_db] findMaster $cell]
  if {$master eq "NULL" || $master eq ""} {error "OT_RESET_CHAIN_HOLD: no master $cell"}
  set tapnets {}
  foreach tp $ct_taps {dict set tapnets [[lindex $tp 1] getName] 1}
  set grp {}
  foreach inst [$blk getInsts] {
   if {![string match DFF* [[$inst getMaster] getName]]} continue
   set n [string map {\\ {}} [$inst getName]]
   if {![regexp {^(.*u_d[0-9]+_[^/]*_r[0-9]+)(_s([0-9]+))?[/.]q(\[0\])?\$_DFF} $n -> base suf stage]} continue
   if {$suf eq ""} {dict set grp $base last $inst} else {dict set grp $base stage $stage $inst}
  }
  set chains 0; set cells 0; set moved 0; set far 0
  dict for {base g} $grp {
   if {![dict exists $g stage] || ![dict exists $g last]} continue
   incr chains
   set last [dict get $g last]
   set lck [pin $last {CLK CLKN}]
   lassign [$last getLocation] lx ly
   set members {}
   foreach k [lsort -integer [dict keys [dict get $g stage]]] {lappend members [dict get $g stage $k]}
   if {$lck ne {} && [$lck getNet] ne "NULL" && [dict exists $tapnets [[$lck getNet] getName]]} {
    set dst [$lck getNet]
    foreach i $members {
     set ck [pin $i {CLK CLKN}]
     if {$ck eq {} || [$ck getNet] eq "NULL" || ![dict exists $tapnets [[$ck getNet] getName]] || [[$ck getNet] getName] eq [$dst getName]} continue
     lassign [$i getLocation] x y
     if {(abs($x - $lx) + abs($y - $ly)) / $dbu > $lim} {incr far; continue}
     $ck disconnect; $ck connect $dst; incr moved
    }
   }
   # delay cells: stage j >= 1 and the last stage are fed by the stage before them (stage 0 is fed by the common flop)
   foreach i [concat [lrange $members 1 end] [list $last]] {
    set d [pin $i {D}]
    if {$d eq {} || [$d getNet] eq "NULL"} continue
    set old [$d getNet]
    set name "ot_rschain_hb_$cells"
    set buf [odb::dbInst_create $blk $master $name]
    set net [odb::dbNet_create $blk "ot_rschain_n_$cells"]
    $net setSigType SIGNAL
    $d disconnect
    $d connect $net
    [$buf findITerm Y] connect $net
    [$buf findITerm A] connect $old
    lassign [$i getLocation] x y
    $buf setLocation $x $y
    $buf setPlacementStatus PLACED
    incr cells
   }
  }
  puts "OT_RESET_CHAIN_HOLD chains $chains delay_cells $cells clock_pins_moved_to_last_stage_tap $moved kept_far $far"
 }
}
::ot_rst_chain::run
