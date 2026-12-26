# db_master.tcl : dump the macro masters that a database holds (env DBM_IN, DBM_LIST = master names, DBM_OUT).  Read only.
read_db $::env(DBM_IN)
set h [open $::env(DBM_LIST)]; set names [split [string trim [read $h]] "\n"]; close $h
set o [open $::env(DBM_OUT) w]
set count [dict create]
foreach i [[ord::get_db_block] getInsts] { dict incr count [[$i getMaster] getName] }
proc box {b} { return "[[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]" }
foreach mn $names {
  set m [[ord::get_db] findMaster $mn]
  if {$m eq "NULL"} continue
  set n [expr {[dict exists $count $mn] ? [dict get $count $mn] : 0}]
  puts $o "M $mn [[$m getLib] getDbUnitsPerMicron] [$m getWidth] [$m getHeight] $n"
  foreach b [$m getObstructions] { puts $o "O - [box $b]" }
  foreach t [$m getMTerms] { foreach p [$t getMPins] { foreach b [$p getGeometry] { puts $o "P [$t getName] [box $b]" } } }
}
puts $o "END"
close $o
