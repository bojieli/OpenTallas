# prects_views.tcl: run by prects_views.py inside the kit's flow environment; see there.  Reads the database, writes only to /out.
source $::env(SCRIPTS_DIR)/load.tcl
set step $::env(PV_STEP)
if {$step eq "cts"} { load_design 4_1_cts.odb 4_cts.sdc } else { load_design 3_place.odb 3_place.sdc }
estimate_parasitics -placement
set pv_ports {}; set pv_pins {}
source /out/core_taps.tcl
# a core tap port that does not feed its block yet (older kits: pre_cts.tcl moves the pin there) needs no correction: the block then has the registers' latency, which includes its tree
set pv_own {}; set pv_blk [ord::get_db_block]
foreach x $pv_pins {
  set i [$pv_blk findInst [lindex $x 0]]
  if {$i eq "NULL"} { puts "PRECTS_VIEWS WARN block [lindex $x 0] is not in the database"; continue }
  set n [[$i findITerm [lindex $x 1]] getNet]
  if {$n ne "NULL" && [lindex $x 2] in [lmap b [$n getBTerms] {$b getName}]} { lappend pv_own [lindex $x 2] }
}
set pv_all [llength $pv_ports]
set pv_ports [lmap x $pv_ports { if {[lindex $x 0] ni $pv_own} continue; set x }]
puts "PRECTS_VIEWS core tap ports $pv_all, of these [llength $pv_ports] feed their block already (only those are corrected)"
proc pv_slack {args} { set p [lindex [find_timing_paths {*}$args -path_delay max -group_path_count 1] 0]; if {$p eq ""} { return - }; return [format %.1f [get_property $p slack]] }
# latest arrival of the rising clock at the block's pin
proc pv_clk {pin} { if {[catch { format %.1f [get_property [get_pins $pin] actual_max_rise_arrival] } v]} { return - }; return $v }
proc pv_view {name} {
  global pv_pins
  set r [list [format %.1f [sta::worst_slack -max]] [format %.0f [sta::total_negative_slack -max]] [sta::endpoint_violation_count max]]
  puts "PRECTS_VIEWS $name: worst setup [lindex $r 0] ps, total negative slack [lindex $r 1] ps, failing ends [lindex $r 2]"
  report_checks -path_delay max -format full_clock_expanded -fields {slew cap net} -group_path_count 3 > /out/worst_$name.rpt
  set f [open /out/blocks_$name.tsv w]
  puts $f "block\tworst_from_outputs_ps\tworst_to_inputs_ps\tclock_at_pin_ps"
  foreach x $pv_pins {
    set c [get_cells [lindex $x 0]]
    puts $f "[lindex $x 0]\t[pv_slack -from $c]\t[pv_slack -to $c]\t[pv_clk [lindex $x 0]/[lindex $x 1]]"
  }
  close $f
  return "\"$name\": {\"wns_ps\": [lindex $r 0], \"tns_ps\": [lindex $r 1], \"failing_ends\": [lindex $r 2]}"
}
if {$step eq "cts"} {
  set j [pv_view cts]
} else {
  set j [pv_view plain]
  foreach x $pv_ports {
    set_clock_latency -source -early -clock clk [lindex $x 1] [get_ports [lindex $x 0]]
    set_clock_latency -source -late -clock clk [lindex $x 2] [get_ports [lindex $x 0]]
  }
  append j ", [pv_view corrected]"
}
set f [open /out/views_$step.json w]
puts $f "{\"schema\": \"opentallas.prects_views.v1\", \"core_tap_ports\": [llength $pv_ports], $j}"
close $f
exit
