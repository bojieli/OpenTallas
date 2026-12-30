# TRIAL, off unless the kit says `export OT_M13_EOL = 1` (m1v1_route_rules.tcl sources this file then). lane DRC-FIX
# ASAP7 DRM table 3.12.1 (M1 rules, also M2 and M3): S.2 side to line end 25 nm, S.3..S.5 line end to line end 27 / 31 / 31 nm.
# The tech LEF carries these only in part (M2/M3 only beside a parallel edge; M1 only a tip keep-out).  One LEF58 ENDOFLINE rule
# per layer is added around each detailed_route call and destroyed afterwards, so the saved database keeps the PDK tech:
#   SPACING 0.025 ENDOFLINE 0.037 WITHIN 0.0 ENDTOEND 0.031
# (edges up to 36 nm count as line ends; one tip-to-tip value, so S.3 is held to 31 instead of 27).
proc m13eol_add {} {
  set t [ord::get_db_tech]; set u [$t getDbUnitsPerMicron]
  set ::m13eol_rules {}
  foreach name {M1 M2 M3} {
    set r [odb::dbTechLayerSpacingEolRule_create [$t findLayer $name]]
    $r setEolSpace [expr {round(25 * $u / 1000.0)}]
    $r setEolWidth [expr {round(37 * $u / 1000.0)}]
    $r setEolWithin 0
    $r setEndToEndValid 1
    $r setEndToEndSpace [expr {round(31 * $u / 1000.0)}]
    lappend ::m13eol_rules $r
    puts "M13EOL-RULES $name space 25 width 37 within 0 end-to-end 31"
  }
}
proc m13eol_remove {} {
  foreach r $::m13eol_rules { odb::dbTechLayerSpacingEolRule_destroy $r }
  puts "M13EOL-RESTORE [llength $::m13eol_rules] rules removed"
  set ::m13eol_rules {}
}
if {[info commands ::detailed_route] ne "" && [info commands ::m13eol_detailed_route] eq ""} {
  rename ::detailed_route ::m13eol_detailed_route
  proc ::detailed_route {args} {
    m13eol_add
    set rc [catch {uplevel 1 [list ::m13eol_detailed_route {*}$args]} result options]
    m13eol_remove
    return -options $options $result
  }
}
