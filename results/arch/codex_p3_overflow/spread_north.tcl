set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set moved [dict create ft 0 frame 0]
foreach inst [$block getInsts] {
  set name [$inst getName]
  if {[regexp {u_ft_ft0_o_[0-9]+/} $name]} {
    set family ft
    set offset_rows 112
  } elseif {[regexp {u_ist_frame_int_o0_[0-9]+/} $name]} {
    set family frame
    set offset_rows 40
  } else { continue }
  if {[$inst getPlacementStatus] ne "PLACED"} { continue }
  if {![regexp {^(INV|BUF)x} [[$inst getMaster] getName]]} { continue }
  lassign [$inst getLocation] x y
  if {$y < 1200*$dbu || $x < 300*$dbu || $x > 1050*$dbu} { continue }
  set clock 0
  foreach term [$inst getITerms] {
    set net [$term getNet]
    if {$net ne "NULL" && [$net getSigType] eq "CLOCK"} {set clock 1; break}
  }
  if {$clock} { continue }
  # Preserve the chain order in x. Offset families separately into open rows to the south.
  set oldrow [expr {round($y/(0.27*$dbu))}]
  set delta [expr {round(0.27*$dbu*($offset_rows + ($oldrow%24)))}]
  $inst setLocation $x [expr {$y-$delta}]
  dict incr moved $family
}
puts "CODEX_X_NORTH_SPREAD $moved"
if {[dict get $moved ft] == 0 || [dict get $moved frame] == 0} {error "No eligible buffers in one station family"}
detailed_placement -use_diamond_legalizer -max_displacement {1443 1279}
check_placement -verbose
