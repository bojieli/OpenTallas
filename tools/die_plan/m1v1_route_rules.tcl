# Pre-detail-route: the router does not know ASAP7's M1 / V1 spacing rules (tech LEF says 18 nm); raise them on the loaded
# database so via pads keep M1.S.2/S.6 and V1.S.4 from cell pins and each other. Source before detailed_route. lane DRC-FIX
set t [ord::get_db_tech]; set u [$t getDbUnitsPerMicron]
# A kit whose database loses pin access with these values (DRT-1231) sets ::m1v1_nm first (m1v1_wire.py --fallback).  Then the
# rules are set to exactly those values, 0 = the tech value 18: the database may already carry 25 / 27 from global route.
set exact [info exists ::m1v1_nm]
foreach {name nm} [expr {$exact ? $::m1v1_nm : {M1 25 V1 27}}] {
  if {$nm == 0} { set nm 18 }
  set l [$t findLayer $name]; set d [expr {round($nm * $u / 1000.0)}]; set n 0
  if {[$l getSpacing] > 0 && ([$l getSpacing] < $d || ($exact && [$l getSpacing] != $d))} { $l setSpacing $d; incr n }
  foreach r [$l getV54SpacingRules] { if {[$r getSpacing] < $d || ($exact && [$r getSpacing] != $d)} { $r setSpacing $d; incr n } }
  if {$n == 0 && [$l getSpacing] < $d} { error "M1V1-RULES: no spacing rule of $name was raised to $nm nm" }
  puts "M1V1-RULES $name spacing [$l getSpacing] ($n rule(s) changed[expr {$exact ? ", fallback" : ""}]) v54 [llength [$l getV54SpacingRules]]"
}
