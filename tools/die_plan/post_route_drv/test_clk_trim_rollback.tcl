# Run the real growth, final trim and routing manifest writer against a small
# in-memory clock tree. Arrival samples stand in for successive STA updates.
lassign $argv script scenario
foreach k [array names ::env S2_*] { unset ::env($k) }
set ::env(S2_TEST_ONLY) 1
source $script
set ::env(RESULTS_DIR) [pwd]
set ::env(OT_PRD_HOLD_PLAN) plan.tsv
set ::env(S2_MENU) HB4xp67_ASAP7_75t_R:18
set fh [open plan.tsv w]
puts $fh "a\t85\nb\t85\nc\t85"
close $fh

namespace eval ord {
  proc get_db_block {} { return block }
  proc get_db_tech {} { return block }
}
namespace eval sta { proc sta_to_db_pin {p} { return $p } }
proc block {method args} {
  switch $method {
    getDbUnitsPerMicron { return 1000 }
    findNet { return [lindex $args 0] }
    isBlock - xMin - xMax - yMin - yMax { return 0 }
    getMaster - getBBox - getInst { return block }
    default { error $method }
  }
}
proc pin {name method args} {
  global wire
  switch $method {
    connect { set wire($name) [lindex $args 0] }
    disconnect { unset wire($name) }
    getNet { return $wire($name) }
    getInst { return block }
    getMTerm { return $name }
    getSigType { return SIGNAL }
    isInputSignal { return [expr {![string match */Y $name]}] }
    isOutputSignal { return [string match */Y $name] }
    default { error $method }
  }
}
proc net {name method} {
  switch $method {
    getITerms { return [lmap p [array names ::wire] { if {$::wire($p) ne $name} continue; set p }] }
    getName { return $name }
    default { error $method }
  }
}
proc inst {name method} {
  switch $method {
    getITerms { return [list $name/A $name/Y] }
    getName { return $name }
    getMaster { return $::master($name) }
    getBBox { return block }
    getOrient { return R0 }
    default { error $method }
  }
}
namespace eval odb {
  proc dbInst_destroy {name} {
    foreach it [$name getITerms] { $it disconnect; rename $it {} }
    unset ::master($name)
    rename $name {}
  }
  proc dbNet_destroy {name} {
    if {[llength [$name getITerms]]} { error "still connected: $name" }
    rename $name {}
  }
}
proc ::s2::cell {m name in cx cy rad} {
  set ::master($name) $m
  interp alias {} $name {} inst $name
  interp alias {} ${name}_n {} net ${name}_n
  foreach it [list $name/A $name/Y] { interp alias {} $it {} pin $it }
  $name/A connect $in
  $name/Y connect ${name}_n
  return [list $name ${name}_n]
}
proc ::s2::master {name} {
  if {![llength [info commands ::$name]]} { interp alias {} $name {} inst $name }
  return $name
}
proc get_pins {opt p} { return $p }
foreach cmd {read_sdc all_clocks set_propagated_clock ::s2::wire_rc ::s2::occ_build} { proc $cmd args {} }
foreach p {a b c} leaf {clk clk other} {
  interp alias {} $leaf {} net $leaf
  interp alias {} $p {} pin $p
  $p connect $leaf
}
# t56 i3 group 230: after popping d2 the residual d1 -> d0 -> driver
# is still over target at 116.9 ps. Other samples exercise the two exits.
switch $scenario {
  undo { set samples {0 10 28 46 135 116.9 102 98} }
  keep { set samples {0 10 28 46 135 116.9 85} }
  retry {
    # The calibrated HB4 (85 ps) still fits exactly at 6 ps, but is banned.
    append ::env(S2_MENU) " BUFx2_ASAP7_75t_R:10"
    set samples {0 10 95 6 85}
  }
  final { set samples {0 10 28 85 116.9 85} }
  default { error $scenario }
}
set round -1
proc estimate_parasitics {opt} { incr ::round }
proc ::s2::arrivals {pins prop} {
  if {$pins eq "c"} { return [expr {$::round ? 85 : 0}] }
  set delay [lindex $::samples [expr {min($::round, [llength $::samples]-1)}]]
  return [lrepeat [llength $pins] $delay]
}
::s2::run
if {$scenario eq "retry" && $master(clktrim_0_d0) ne "BUFx2_ASAP7_75t_R"} { error "retried banned cell" }
set manifest {}
set fh [open hold_eco_internal_cells.tsv]
gets $fh
while {[gets $fh line] >= 0} { lappend manifest [lindex [split $line \t] 2] }
close $fh
if {[lsort [array names master]] ne [lsort $manifest]} {
  error "live cells [array names master] disagree with route manifest $manifest"
}
set expected {clktrim_1_drv}
set wiring {c clktrim_1_drv_n clktrim_1_drv/A other clktrim_1_drv/Y clktrim_1_drv_n}
if {$scenario eq "undo"} {
  lappend wiring a clk b clk
} else {
  lappend expected clktrim_0_d0 clktrim_0_drv
  lappend wiring a clktrim_0_drv_n b clktrim_0_drv_n clktrim_0_drv/A clktrim_0_d0_n \
    clktrim_0_drv/Y clktrim_0_drv_n clktrim_0_d0/A clk clktrim_0_d0/Y clktrim_0_d0_n
}
if {[lsort $manifest] ne [lsort $expected]} { error "wrong routed cells: $manifest" }
if {[lsort [info commands clktrim_*_n]] ne [lsort [lmap i $expected {format %s_n $i}]]} { error "wrong live nets" }
foreach {pin net} $wiring { if {[$pin getNet] ne $net} { error "wrong connection: $pin" } }
