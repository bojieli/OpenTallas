# Post-CTS, before routing. Reconnect one exact register clock pin to a
# non-inverting clock buffer's input net. Call once per desired stage.
# Re-estimate parasitics, verify both corners, and reroute before export.
proc ot_clock_sink_advance {pin_name} {
  set pins [get_pins -quiet [list $pin_name]]
  if {[llength $pins] != 1 || [get_full_name [lindex $pins 0]] ne $pin_name} {
    error "expected one exact clock sink: $pin_name"
  }
  set pin [lindex $pins 0]
  if {[llength [get_property $pin clocks]] != 1 ||
      [lsearch -exact [all_registers -clock_pins] $pin] < 0} {
    error "expected a single-clock register clock pin: $pin_name"
  }
  set sink [sta::sta_to_db_pin $pin]
  set net [$sink getNet]
  if {$net eq "NULL" || [llength [$net getBTerms]]} {error "no internal clock net: $pin_name"}
  set drivers {}
  foreach it [$net getITerms] {
    switch -- [[$it getMTerm] getIoType] {
      OUTPUT {lappend drivers [$it getInst]}
      INPUT {}
      default {error "ambiguous clock net direction"}
    }
  }
  if {[llength $drivers] != 1} {error "expected one clock driver: [$net getName]"}
  set driver [lindex $drivers 0]
  set master [[$driver getMaster] getName]
  # Explicit ASAP7 non-inverting buffer families. Never cross gates, muxes,
  # inverters, hierarchy, or an uncharacterized cell.
  if {![regexp {^(BUFx[0-9]+f?|HB[1-4]xp67)_ASAP7_75t_(R|L|SL)$} $master]} {
    error "unsupported clock driver $master at [$driver getName]"
  }
  set inputs {}
  foreach it [$driver getITerms] {
    if {[[$it getMTerm] getIoType] eq "INPUT" && [[$it getMTerm] getSigType] ni {POWER GROUND}} {
      lappend inputs [$it getNet]
    }
  }
  if {[llength $inputs] != 1 || [lindex $inputs 0] in [list NULL $net]} {
    error "invalid buffer input: [$driver getName]"
  }
  set upstream [lindex $inputs 0]
  if {[$net getWire] ne "NULL" || [$upstream getWire] ne "NULL"} {
    error "clock_sink_advance requires unrouted clock nets"
  }
  $sink disconnect
  $sink connect $upstream
  puts "OT_CLOCK_ADVANCE $pin_name [$net getName] -> [$upstream getName] bypass [$driver getName] $master"
}
