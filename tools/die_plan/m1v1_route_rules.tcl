# Pre-detail-route: the router does not know ASAP7's M1 / V1 spacing rules (tech LEF says 18 nm); raise them on the loaded
# database so via pads keep M1.S.2/S.6 and V1.S.4 from cell pins and each other. Source before detailed_route. lane DRC-FIX
set t [ord::get_db_tech]; set u [$t getDbUnitsPerMicron]
# a kit whose database loses pin access with these values (DRT-1231) sets ::m1v1_nm first (m1v1_wire.py --fallback); 0 = keep
if {![info exists ::m1v1_nm]} {set ::m1v1_nm {M1 25 V1 27}}
foreach {name nm} $::m1v1_nm {
  if {$nm == 0} { puts "M1V1-RULES $name left at the tech value (fallback)"; continue }
  set l [$t findLayer $name]; set d [expr {round($nm * $u / 1000.0)}]; set n 0
  if {[$l getSpacing] > 0 && [$l getSpacing] < $d} { $l setSpacing $d; incr n }
  foreach r [$l getV54SpacingRules] { if {[$r getSpacing] < $d} { $r setSpacing $d; incr n } }
  if {$n == 0 && [$l getSpacing] < $d} { error "M1V1-RULES: no spacing rule of $name was raised to $nm nm" }
  puts "M1V1-RULES $name spacing [$l getSpacing] ($n rule(s) raised) v54 [llength [$l getV54SpacingRules]]"
}
