read_db $::env(AO_DB)
set block [ord::get_db_block]
set fp [open $::env(AO_GEOMETRY) w]
puts $fp "DBU [$block getDbUnitsPerMicron]"
proc boxes {fp top name it boxes} {
 foreach box $boxes {
  set layer [$box getTechLayer]
  if {$layer eq "NULL"} continue
  puts $fp [join [list $top $name $it [$layer getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]] "\t"]
 }
}
if {[string match slw* [$block getName]]} {
 foreach inst [$block getInsts] {
  set m [$inst getMaster]
  if {![string match qfd_qc_su_lane_w_l? [$m getName]]} continue
  puts $fp "MASTER [$inst getName] [$m getName] [$m getWidth] [$m getHeight]"
  foreach term [$m getMTerms] {
   if {[$term getSigType] in {POWER GROUND}} continue
   foreach pin [$term getMPins] {boxes $fp [$m getName] [$term getName] [$term getIoType] [$pin getGeometry]}
  }
 }
} else {
 set da [$block getDieArea]
 puts $fp "DIE [$da xMin] [$da yMin] [$da xMax] [$da yMax]"
 foreach term [$block getBTerms] {
  if {[$term getSigType] in {POWER GROUND}} continue
  foreach pin [$term getBPins] {boxes $fp [$block getName] [$term getName] [$term getIoType] [$pin getBoxes]}
 }
}
close $fp
puts AO_GEOMETRY_COMPLETE
exit
