# latch_flop_probe.tcl (LATCH-FLOP): in-DB probe.  Swap every falling-edge flop (DFFLQN*) whose instance name matches LF_MATCH
# for the same-size rising-edge flop (DFFHQN*, identical pins / footprint) = a half-cycle capture becomes a full-cycle
# capture, then re-time in the same frame.  Placement unchanged.  Reports before / after TT setup and hold (placement RC).
set blk [ord::get_db_block]; set db [ord::get_db]
set re $::env(LF_MATCH)
proc lf_nums {tag} {
  set ws [sta::worst_slack -max]; set wh [sta::worst_slack -min]
  puts "LF_NUM $tag worst_setup_ps [format %.2f $ws] worst_hold_ps [format %.2f $wh] tns_setup_ps [format %.1f [sta::total_negative_slack -max]] tns_hold_ps [format %.1f [sta::total_negative_slack -min]]"
}
lf_nums base
acl_dump /out base 1
set mode [expr {[info exists ::env(LF_MODE)] ? $::env(LF_MODE) : "swap"}]
proc lf_find_master {k} {
  foreach lib [[ord::get_db] getLibs] { set c [$lib findMaster $k]; if {$c ne "NULL"} { return $c } }
  return NULL
}
# relay arm: a rising-edge flop (DFFHQx4, Q output) on the D net of the falling-edge capture flop, same clock net, placed at the
# midpoint of the net driver and the capture flop.  The capture flop keeps its falling edge (hold form kept): +1 cycle.
proc lf_relay {blk inst} {
  set dit [$inst findITerm D]; set cit [$inst findITerm CLK]
  if {$dit eq "NULL" || $cit eq "NULL"} { return 0 }
  set net [$dit getNet]; set cnet [$cit getNet]
  if {$net eq "NULL" || $cnet eq "NULL"} { return 0 }
  set m [lf_find_master DFFHQx4_ASAP7_75t_R]
  if {$m eq "NULL"} { return 0 }
  set b [$inst getBBox]; set fx [expr {([$b xMin] + [$b xMax]) / 2}]; set fy [expr {([$b yMin] + [$b yMax]) / 2}]
  set dx $fx; set dy $fy
  foreach it [$net getITerms] { if {[$it isOutputSignal]} { set bb [[$it getInst] getBBox]; set dx [expr {([$bb xMin] + [$bb xMax]) / 2}]; set dy [expr {([$bb yMin] + [$bb yMax]) / 2}]; break } }
  foreach bt [$net getBTerms] { set bb [$bt getBBox]; if {$bb ne "NULL"} { set dx [$bb xCenter]; set dy [$bb yCenter] }; break }
  set nm [$inst getName]
  set r [odb::dbInst_create $blk $m "lfr_$nm"]
  set n2 [odb::dbNet_create $blk "lfr_n_$nm"]
  $dit disconnect; $dit connect $n2
  [$r findITerm D] connect $net; [$r findITerm CLK] connect $cnet; [$r findITerm Q] connect $n2
  $r setLocation [expr {int(($fx + $dx) / 2 - [$m getWidth] / 2)}] [expr {int(($fy + $dy) / 2 - [$m getHeight] / 2)}]
  $r setPlacementStatus PLACED
  return 1
}
set n 0; set miss 0; array set cnt {}
foreach i [$blk getInsts] {
  set nm [$i getName]
  if {![regexp $re $nm]} continue
  set mn [[$i getMaster] getName]
  if {![regexp {^DFFLQN(x[0-9]+)_ASAP7_75t_([A-Z]+)$} $mn -> sz vt]} continue
  if {$mode eq "relay"} { if {[lf_relay $blk $i]} { incr n } else { incr miss }; continue }
  set k DFFHQN${sz}_ASAP7_75t_$vt
  set tgt NULL
  foreach lib [$db getLibs] { set c [$lib findMaster $k]; if {$c ne "NULL"} { set tgt $c; break } }
  if {$tgt eq "NULL" || [catch {$i swapMaster $tgt}]} { incr miss; continue }
  incr n
}
puts "LF_SWAP matched_swapped $n failed $miss"
ot_tt_est
lf_nums after
acl_dump /out after 1
write_db /out/lf.odb
puts "LF_DONE"
exit 0
