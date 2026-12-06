proc col3_ops_named {net} {
 set result {}
 foreach op [ot_clk_wire_ops $net] {
  if {[lindex $op 0] in {newPath addTechVia}} {lset op 1 [[lindex $op 1] getName]}
  lappend result $op
 }
 return $result
}
proc update_col3_arch {} {
 set b [ord::get_db_block];set t [ord::get_db_tech];set n [$b findNet net158294]
 set orig [col3_ops_named $n]
 set required {{newPath M3 FIXED} {addPoint 497277 1142055} {addPoint 497277 1142145} {newPath M2 FIXED} {addPoint 497277 1142145} {addPoint 497421 1142145} {newPath M2 FIXED} {addPoint 492741 1142055} {addPoint 497277 1142055} {newPath M5 FIXED} {addPoint 467448 1090392} {addPoint 467448 1090400} {newPath M5 FIXED} {addPoint 467448 1090344} {addPoint 467448 1090400} {newPath M4 FIXED} {addPoint 467448 1090344} {addPoint 492741 1090344} {newPath M3 FIXED} {addPoint 492741 1090344} {addPoint 492741 1142055} {newPath M2 FIXED} {addPoint 497277 1142055} {addTechVia VIA23} {newPath M2 FIXED} {addPoint 497277 1142145} {addTechVia VIA23} {newPath M1 FIXED} {addPoint 497421 1142145} {addTechVia VIA12} {newPath M2 FIXED} {addPoint 492741 1142055} {addTechVia VIA23} {newPath M4 FIXED} {addPoint 467448 1090392} {addTechVia VIA45} {newPath M5 FIXED} {addPoint 467448 1090400} {addTechVia VIA56} {newPath M4 FIXED} {addPoint 467448 1090344} {addTechVia VIA45} {newPath M3 FIXED} {addPoint 492741 1090344} {addTechVia VIA34} {newPath M5 FIXED} {addPoint 467448 1090400} {addRect -12 0 12 53} {newPath M5 FIXED} {addPoint 467448 1090400} {addRect -12 27 12 66}}
 set expected {{newPath M3 FIXED} {addPoint 497277 1142055} {addPoint 497277 1142145} {newPath M2 FIXED} {addPoint 497277 1142145} {addPoint 497421 1142145} {newPath M2 FIXED} {addPoint 492741 1142055} {addPoint 497277 1142055} {newPath M5 FIXED} {addPoint 467544 1090392} {addPoint 467544 1090400} {newPath M6 FIXED} {addPoint 467544 1090400} {addPoint 467448 1090400} {newPath M5 FIXED} {addPoint 467448 1090344} {addPoint 467448 1090400} {newPath M4 FIXED} {addPoint 467448 1090344} {addPoint 492741 1090344} {newPath M3 FIXED} {addPoint 492741 1090344} {addPoint 492741 1142055} {newPath M2 FIXED} {addPoint 497277 1142055} {addTechVia VIA23} {newPath M2 FIXED} {addPoint 497277 1142145} {addTechVia VIA23} {newPath M1 FIXED} {addPoint 497421 1142145} {addTechVia VIA12} {newPath M2 FIXED} {addPoint 492741 1142055} {addTechVia VIA23} {newPath M4 FIXED} {addPoint 467544 1090392} {addTechVia VIA45} {newPath M5 FIXED} {addPoint 467544 1090400} {addTechVia VIA56} {newPath M5 FIXED} {addPoint 467448 1090400} {addTechVia VIA56} {newPath M4 FIXED} {addPoint 467448 1090344} {addTechVia VIA45} {newPath M3 FIXED} {addPoint 492741 1090344} {addTechVia VIA34} {newPath M5 FIXED} {addPoint 467544 1090400} {addRect -12 0 12 53} {newPath M5 FIXED} {addPoint 467448 1090400} {addRect -12 27 12 66}}
 if {[ot_clk_wire_types $n] ne {96} || $orig ne $required} {error "net158294 input differs from cut-disjoint +144 source"}
 set nw [odb::dbWire_create $b];set e [odb::dbWireEncoder];$e begin $nw
 foreach op $expected {
  set m [lindex $op 0]
  if {$m eq "newPath"} {lset op 1 [$t findLayer [lindex $op 1]];lset op 2 ROUTED}
  if {$m eq "addTechVia"} {lset op 1 [$t findVia [lindex $op 1]]}
  $e {*}$op
 }
 $e end
 odb::dbWire_destroy [$n getWire];$nw attach $n
 if {[col3_ops_named $n] ne $expected} {error "raw bridge reconstruction failed"}
 puts "NET158294_ARCH existing_144 -> 240 native graph verified"
}
