# Pre-detail-route: the router does not know ASAP7's M1 / V1 spacing rules (tech LEF says 18 nm); raise them on the loaded
# database so via pads keep M1.S.2/S.6 and V1.S.4 from cell pins and each other. Source before detailed_route. lane DRC-FIX
# M1: only the V54 rules are raised, the default spacing stays 18 (raising it gives DRT-1231 on flop CLK pins in full
# re-routes and does nothing for M1.S.2/S.6; S81-LINK 12-27).  V1: default spacing and V54.
# The raised values are for the router only.  Left in the saved database they change later steps (a regenerated supply grid picks
# other via arrays), so detailed_route is wrapped: raised for each call, put back to the PDK's 18 nm when it returns.
proc m1v1_raise {} {
  set t [ord::get_db_tech]; set u [$t getDbUnitsPerMicron]
  set exact [info exists ::m1v1_nm]
  foreach {name nm} [expr {$exact ? $::m1v1_nm : {M1 25 V1 27}}] {
    if {$nm == 0} { set nm 18 }
    set l [$t findLayer $name]; set d [expr {round($nm * $u / 1000.0)}]; set n 0
    if {$name eq "M1" && $exact && [$l getSpacing] > 18 * $u / 1000} { $l setSpacing [expr {round(18 * $u / 1000.0)}]; incr n }
    if {$name ne "M1" && [$l getSpacing] > 0 && ([$l getSpacing] < $d || ($exact && [$l getSpacing] != $d))} { $l setSpacing $d; incr n }
    foreach r [$l getV54SpacingRules] { if {[$r getSpacing] < $d || ($exact && [$r getSpacing] != $d)} { $r setSpacing $d; incr n } }
    # the value the router now obeys: the smallest V54 rule of M1, the default spacing of V1
    set got [$l getSpacing]
    if {$name eq "M1"} { set got [lindex [lsort -integer [lmap r [$l getV54SpacingRules] {$r getSpacing}]] 0] }
    if {$got eq "" || $got < $d} { error "M1V1-RULES: no spacing rule of $name was raised to $nm nm" }
    puts "M1V1-RULES $name spacing $got ($n rule(s) changed[expr {$exact ? ", fallback" : ""}]) v54 [llength [$l getV54SpacingRules]] default [$l getSpacing]"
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
# supply vias with V6 cuts 34 nm apart (the tech LEF's value; 45 nm by the manual) are re-spaced before routing, so no new
# database carries them: pg_v6_spacing.tcl beside this file (m1v1_wire.py copies both)
set ::ot_pg_v6 [file join [file dirname [file normalize [info script]]] pg_v6_spacing.tcl]
if {![file exists $::ot_pg_v6]} { puts "OT_PG_V6 MISSING $::ot_pg_v6: supply vias not re-spaced"
} elseif {[info commands ::ord::get_db_block] ne ""} { source $::ot_pg_v6 }
if {[info commands ::detailed_route] ne "" && [info commands ::m1v1_detailed_route] eq ""} {
  rename ::detailed_route ::m1v1_detailed_route
  proc ::detailed_route {args} {
    m1v1_raise
    set rc [catch {uplevel 1 [list ::m1v1_detailed_route {*}$args]} result options]
    m1v1_restore
    return -options $options $result
  }
}
# TRIAL (off by default): `export OT_M13_EOL = 1` in the kit config adds the manual's M1-M3 line-end rules around detailed_route
if {[info exists ::env(OT_M13_EOL)] && $::env(OT_M13_EOL) eq "1"} {
  source [file join [file dirname [file normalize [info script]]] m13_eol_route_rules.tcl]
}
