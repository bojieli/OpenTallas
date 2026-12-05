# Physical ECO for the two 256-bit west ROM landing ranks of pvee6f8140.
# Keep bit groups in increasing x order, interleaving sixteen access rows.
set block [ord::get_db_block]
set anchor [$block findInst u_bound.u_u_r0_u_e1_u_w]
if {$anchor eq "NULL"} {error "missing west ROM"}
set box [$anchor getBBox]
set dbu [$block getDbUnitsPerMicron]
set moved 0
foreach inst [$block getInsts] {
  set name [string map [list "\\" ""] [$inst getName]]
  if {![regexp {^u_bound\.u_y_xd_u_r0_u_e1_u_w_xs_q([01])_0_0\.q\[([0-9]+)\]\$_DFF_P_$} $name -> rank bit]} continue
  if {$bit > 255 || [info exists seen($rank,$bit)]} {error "unexpected rank bit $name"}
  set seen($rank,$bit) 1
  set x [expr {[$box xMin] + round((116 + 60*$rank + 3.24*($bit/16))*$dbu)}]
  set y [expr {[$box yMin] - round((5.4 + 1.62*($bit%16))*$dbu)}]
  $inst setPlacementStatus PLACED
  $inst setLocation $x $y
  incr moved
}
if {$moved != 512} {error "expected 512 ROM-face registers, found $moved"}
detailed_placement -use_diamond_legalizer
check_placement -verbose
puts "CODEX_AA seated $moved rank registers"
