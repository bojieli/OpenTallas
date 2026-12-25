# die_pg_build_gc: second step of die_pg_build.py.  Stores the VDD / VSS global-connect rules in the die database, connects
# every supply ITerm (dont_touch lifted only for the connect) and writes the die database (and DEF).  Exit 1 when a supply
# ITerm is still open or on a net of the wrong type (the database is written first, for inspection).
#   PG_GC_IN=pg_geom.odb PG_GC_OUT=die_pg.odb [PG_GC_DEF=die_pg.def] openroad -no_init -exit die_pg_build_gc.tcl
read_db $::env(PG_GC_IN)
set b [ord::get_db_block]
add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power
add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground
# die.pg.domains supplies written by die_pg_build.py (special POWER nets other than VDD: VDDPHY ...): one rule each
foreach n [$b getNets] {
  if {[$n isSpecial] && [$n getSigType] eq "POWER" && [$n getName] ne "VDD"} {
    add_global_connection -net [$n getName] -inst_pattern {.*} -pin_pattern "^[$n getName]\$" -power
  }
}
set prot {}
foreach i [$b getInsts] { if {[$i isDoNotTouch]} { lappend prot $i; $i setDoNotTouch 0 } }
global_connect
foreach i $prot { $i setDoNotTouch 1 }
set open 0
foreach i [$b getInsts] {
  foreach it [$i getITerms] {
    set st [[$it getMTerm] getSigType]
    if {$st eq "POWER" || $st eq "GROUND"} { set n [$it getNet]; if {$n eq "NULL" || [$n getSigType] ne $st} { incr open } }
  }
}
puts "PGB GC unprotected=[llength $prot] rules=[llength [$b getGlobalConnects]] open_supply_iterms=$open"
write_db $::env(PG_GC_OUT)
if {[info exists ::env(PG_GC_DEF)]} { write_def $::env(PG_GC_DEF) }
if {$open != 0} { puts "PGB ERROR: $open supply ITerms are open"; exit 1 }
puts PG_GC_DONE
