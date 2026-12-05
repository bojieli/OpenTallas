source [file join [file dirname [info script]] marker_repair.tcl]
set here [file dirname [info script]]
set fixtures [list [file join $here slw-50.rpt] 1 [file join $here cbf-50.rpt] 2]
foreach {file expected} $fixtures {
  set rows [marker_records $file]
  if {[llength $rows] != $expected} {error "$file parsed [llength $rows] markers, expected $expected"}
  foreach row $rows {
    lassign $row names layer box
    if {[llength $names] != 2 || [llength $box] != 4} {error "Bad marker $row"}
  }
  puts "$file: $expected marker records"
}
namespace eval odb {}
namespace eval ord {}
proc ord::get_db_block {} {return block}
proc ord::get_db_tech {} {return tech}
proc tech {op layer} {return $layer}
proc block {op args} {
  if {$op eq "getDbUnitsPerMicron"} {return 1000}
  set name [lindex $args 0]
  if {[string match {*\\*} $name]} {return NULL}
  if {$name in {VSS VDD}} {return powernet}
  interp alias {} net:$name {} signalnet $name
  return net:$name
}
proc powernet {op} {return POWER}
proc signalnet {name op} {return [dict get [list getSigType SIGNAL getWire wire:$name getGuides guide1] $op]}
proc odb::dbObstruction_create {args} {incr ::boxes}
proc odb::dbWire_destroy {wire} {if {![string match wire:* $wire]} {error "Bad wire"}; incr ::cuts}
foreach {report expected} $fixtures {
  set boxes 0
  set cuts 0
  repair_markers $report
  if {$boxes != $expected || $cuts != $expected} {error "Unexpected edits: $boxes boxes, $cuts wires"}
}
