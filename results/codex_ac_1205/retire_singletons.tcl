set ac_singletons 0
set ac_retired_guides 0
set ac_b [ord::get_db_block]
foreach ac_net [$ac_b getNets] {
 if {[$ac_net isSpecial] || [$ac_net getSigType] in {POWER GROUND} || [$ac_net getWire] ne "NULL"} continue
 if {[expr {[llength [$ac_net getITerms]]+[llength [$ac_net getBTerms]]}]!=1} continue
 set ac_guides [$ac_net getGuides]
 if {![llength $ac_guides]} continue
 incr ac_singletons
 incr ac_retired_guides [llength $ac_guides]
 foreach ac_guide $ac_guides {odb::dbGuide_destroy $ac_guide}
}
puts "AC_SINGLETONS unwired_single_terminal_nets=$ac_singletons retired_stale_guides=$ac_retired_guides"
