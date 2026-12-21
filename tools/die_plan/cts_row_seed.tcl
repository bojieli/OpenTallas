# Run after any original PRE_CTS_TCL. Preserve the caller's detailed_placement
# command (including the OT_CTS_DPL_ARGS wrapper) and restore it before use.
namespace eval ::ot_cts_seed {variable old {}}
if {[llength [info commands ::ot_cts_seed::original]] || ![llength [info commands ::detailed_placement]]} {
  error "OT_CTS_ROW_SEED expected a single detailed_placement command"
}
foreach i [[ord::get_db_block] getInsts] {
  dict set ::ot_cts_seed::old [$i getName] 1
}
proc ::ot_cts_seed::candidate {i} {
  variable old
  set name [$i getName]
  if {[dict exists $old $name] || ![regexp {^(clkbuf|delaybuf)_} $name]} {return 0}
  set m [$i getMaster]
  if {[$i isDoNotTouch] || [$i getGroup] ne "NULL" || ![$m isCore] ||
      ![regexp {^BUFx[0-9]+[a-z]*_ASAP7_} [$m getName]]} {return 0}
  foreach pin {A Y} {
    set term [$i findITerm $pin]
    if {$term eq "NULL"} {return 0}
    set net [$term getNet]
    if {$net eq "NULL" || [$net getSigType] ne "CLOCK"} {return 0}
  }
  return 1
}
set ::ot_unstick_cts_loading 1
@ROWS@
unset ::ot_unstick_cts_loading
rename ::detailed_placement ::ot_cts_seed::original
proc ::detailed_placement {args} {
  rename ::detailed_placement {}
  rename ::ot_cts_seed::original ::detailed_placement
  try {
    puts "OT_CTS_ROW_SEED preparing new clock buffers"
    ::ot_unstick::seed_rows [ord::get_db_block] ::ot_cts_seed::candidate
  } finally {
    unset ::ot_cts_seed::old
  }
  return [uplevel 1 [list ::detailed_placement {*}$args]]
}
