# Pre-detail-route: the router does not know ASAP7's M1 / V1 spacing rules (tech LEF says 18 nm); raise them on the loaded
# database so via pads keep M1.S.2/S.6 and V1.S.4 from cell pins and each other. Source before detailed_route. lane DRC-FIX
# The raised values are for the router only.  Left in the saved database they change later steps (a regenerated supply grid picks
# other via arrays), so detailed_route is wrapped: raised for each call, put back to the PDK's 18 nm when it returns.
proc m1v1_raise {} {
  set t [ord::get_db_tech]; set u [$t getDbUnitsPerMicron]
  set exact [info exists ::m1v1_nm]
  foreach {name nm} [expr {$exact ? $::m1v1_nm : {M1 25 V1 27}}] {
    if {$nm == 0} { set nm 18 }
    set l [$t findLayer $name]; set d [expr {round($nm * $u / 1000.0)}]; set n 0
    if {[$l getSpacing] > 0 && ([$l getSpacing] < $d || ($exact && [$l getSpacing] != $d))} { $l setSpacing $d; incr n }
    foreach r [$l getV54SpacingRules] { if {[$r getSpacing] < $d || ($exact && [$r getSpacing] != $d)} { $r setSpacing $d; incr n } }
    if {$n == 0 && [$l getSpacing] < $d} { error "M1V1-RULES: no spacing rule of $name was raised to $nm nm" }
    puts "M1V1-RULES $name spacing [$l getSpacing] ($n rule(s) changed[expr {$exact ? ", fallback" : ""}]) v54 [llength [$l getV54SpacingRules]]"
  }
}
proc m1v1_restore {} {
  set t [ord::get_db_tech]; set d [expr {round(18 * [$t getDbUnitsPerMicron] / 1000.0)}]
  foreach name {M1 V1} {
    set l [$t findLayer $name]
    if {[$l getSpacing] > $d} { $l setSpacing $d }
    foreach r [$l getV54SpacingRules] { if {[$r getSpacing] > $d} { $r setSpacing $d } }
    puts "M1V1-RESTORE $name spacing [$l getSpacing]"
  }
}
m1v1_raise
if {[info commands ::detailed_route] ne "" && [info commands ::m1v1_detailed_route] eq ""} {
  rename ::detailed_route ::m1v1_detailed_route
  proc ::detailed_route {args} {
    m1v1_raise
    set rc [catch {uplevel 1 [list ::m1v1_detailed_route {*}$args]} result options]
    m1v1_restore
    return -options $options $result
  }
}
