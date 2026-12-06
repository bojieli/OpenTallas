# OpenROAD probe of the physical grid and fixed macros around a GRT-0229 edge.
# Inputs: ODB, X_INDEX, Y_INDEX. Coordinates in the output are in DBU.
read_db $::env(ODB)
set block [ord::get_db_block]
set grid [$block getGCellGrid]
if {$grid eq "NULL"} {error "No routing grid in the supplied ODB"}
set xs [$grid getGridX]
set ys [$grid getGridY]
set x $::env(X_INDEX)
set y $::env(Y_INDEX)
foreach {index gridlines} [list $x $xs $y $ys] {
  if {![string is integer -strict $index] || $index < 0 || $index+1 >= [llength $gridlines]} {
    error "Expected an interior GCell grid index, got $index"
  }
}
set x0 [lindex $xs $x]
set x1 [lindex $xs $x+1]
set y0 [lindex $ys $y]
set y1 [lindex $ys $y+1]
puts [list TILE [$block getName] $x $y $x0 $y0 $x1 $y1 dbu_per_um [$block getDbUnitsPerMicron]]
set nearest {}
foreach inst [$block getInsts] {
  if {![[$inst getMaster] isBlock]} continue
  set r [$inst getBBox]
  set gap [expr {max(0,[$r xMin]-$x1,$x0-[$r xMax])+max(0,[$r yMin]-$y1,$y0-[$r yMax])}]
  lappend nearest [list $gap [$inst getName] [$r xMin] [$r yMin] [$r xMax] [$r yMax]]
}
foreach row [lrange [lsort -integer -index 0 $nearest] 0 2] {puts "MACRO $row"}
