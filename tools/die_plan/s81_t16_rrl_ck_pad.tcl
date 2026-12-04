# S81-SERDES-R3 12-03 (t16 reset legs, TT -113.99): local capture-clock pads on the six half-cycle reset-relay state
# flops whose capture tap arrives ~235 ps before the negedge launcher.  Gate-frame A/B on 5_1_grt.odb: TT -113.99 ->
# -39.94, hold 25.25 unchanged.  Zero cycles, no netlist function change.  Then the stock pre-GRT hook.
set ot_rrl_block [ord::get_db_block]
set ot_rrl_master ""
foreach l [[ord::get_db] getLibs] {
  set m [$l findMaster BUFx2_ASAP7_75t_R]
  if {$m ne "NULL"} {set ot_rrl_master $m; break}
}
if {$ot_rrl_master eq ""} {error "OT_RRL_CK_PAD: BUFx2 missing"}
set ot_rrl_new {}
foreach {id count} {80 7 73 6 103 6 253 4 32 3 110 3} {
  set name [format {u_bound.u_rrl_%d/state$_DFF_P_} $id]
  set s [$ot_rrl_block findInst $name]
  if {$s eq "NULL"} {error "OT_RRL_CK_PAD: missing $name"}
  if {[$ot_rrl_block findInst "reset_local_pad_${id}_0"] ne "NULL"} continue
  set ck [$s findITerm CLK]
  set prior [$ck getNet]
  for {set j 0} {$j < $count} {incr j} {
    set n "reset_local_pad_${id}_${j}"
    set b [odb::dbInst_create $ot_rrl_block $ot_rrl_master $n]
    $b setSourceType TIMING
    set xy [$ck getAvgXY]
    $b setLocation [lindex $xy 1] [lindex $xy 2]
    $b setPlacementStatus PLACED
    set wire [odb::dbNet_create $ot_rrl_block "${n}_n"]
    $wire setSigType CLOCK
    foreach t [$b getITerms] {
      if {[$t isInputSignal]} {$t connect $prior}
      if {[$t isOutputSignal]} {$t connect $wire}
    }
    set prior $wire
    lappend ot_rrl_new $n
  }
  $ck disconnect
  $ck connect $prior
  puts "OT_RRL_CK_PAD $name pads $count"
}
if {[llength $ot_rrl_new]} {
  global_connect
  detailed_placement
  check_placement
  foreach n $ot_rrl_new {[$ot_rrl_block findInst $n] setDoNotTouch 1}
}
puts "OT_RRL_CK_PAD added [llength $ot_rrl_new]"
source [file join [file dirname [file normalize [info script]]] grt_pre_nonport.tcl]
