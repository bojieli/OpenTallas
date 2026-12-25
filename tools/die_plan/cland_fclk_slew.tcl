# TOOL-CLANDLIB/slew 12-03 (end of cts_post.tcl; KV-HGLAND 14:44 caveat 2): fail-closed slew check of every hard-macro
# input pin fed by a forwarded clock port fclk_in_*.
#
# The clock-landing macro .lib arcs are scalars characterised at an ideal (0 ps) edge on fclk, so a slow edge there is
# outside what the macro was characterised with.  Before CTS the one-sink net port -> macro pin is bare (KV HG placed
# kits: 303 um, 538 ps against the 320 ps limit).  The chain is built by the stock CTS: TritonCTS -repair_clock_nets
# repeats every long port clock net (measured on eleven HG kit stages: <= 132 ps after CTS, <= 83 ps at GRT), although it
# then skips the one-sink net for tree building (CTS-0041).  Nothing checked the result; a CTS recipe without that repair
# (CTS_ARGS override, a spine frame) would pass a bare net on silently.  This reads the post-CTS slew at each such pin and
# stops the kit: OT_CLAND_FCLK_SLEW_FAIL.  Limit OT_CLAND_FCLK_SLEW_PS, else OT_PLACE_MAX_TRANSITION, else 320.
# OT_CLAND_FCLK_SLEW_CHECK=0 reports only.  Read only: no netlist change; clocks it sets propagated are restored.
# tools/die_plan/cland_fclk_slew.py is the static precheck from plan lengths.

# ---- pure helpers (tclsh-testable) ----------------------------------------------------------------------------------
proc ot_cfs_knob {name default} {
  if {[info exists ::env($name)] && $::env($name) ne ""} { return $::env($name) }
  return $default
}
proc ot_cfs_parse_slew {txt} {
  # largest number of every "min:max" pair of report_slews text, "" when none
  set w ""
  foreach {all a b} [regexp -all -inline {([0-9]+\.?[0-9]*):([0-9]+\.?[0-9]*)} $txt] {
    foreach v [list $a $b] { if {$w eq "" || $v > $w} { set w $v } }
  }
  return $w
}

# ---- OpenROAD part ----------------------------------------------------------------------------------------------------
proc ot_cfs_driver {net} {
  foreach bt [$net getBTerms] { if {[$bt getIoType] eq "INPUT"} { return $bt } }
  foreach t [$net getITerms] { if {[$t isOutputSignal]} { return $t } }
  return ""
}
proc ot_cfs_root {net} {
  # the fclk_in_* input port this net walks back to through single-input non-macro cells, else ""
  for {set i 0} {$i < 256 && $net ne "NULL"} {incr i} {
    set d [ot_cfs_driver $net]
    if {$d eq ""} { return "" }
    if {[string match *dbBTerm* $d]} {
      set n [$d getName]
      return [expr {[regexp [ot_cfs_knob OT_CFS_PORT_RE {^fclk_in_}] $n] ? $n : ""}]
    }
    set inst [$d getInst]
    if {[[$inst getMaster] isBlock]} { return "" }
    set ins {}
    foreach t [$inst getITerms] { if {[$t isInputSignal]} { lappend ins $t } }
    if {[llength $ins] != 1} { return "" }
    set net [[lindex $ins 0] getNet]
  }
  return ""
}
proc ot_cfs_pins {block} {
  # {iterm port} of every hard-macro input pin on a forwarded clock, in name order
  set out {}
  foreach inst [$block getInsts] {
    if {![[$inst getMaster] isBlock]} continue
    foreach it [$inst getITerms] {
      if {![$it isInputSignal]} continue
      set net [$it getNet]
      if {$net eq "NULL"} continue
      set port [ot_cfs_root $net]
      if {$port ne ""} { lappend out [list "[$inst getName]/[[$it getMTerm] getName]" $it $port] }
    }
  }
  return [lsort -index 0 $out]
}
proc ot_cfs_slew {name} {
  set n [string map {\\ {}} $name]
  set p [get_pins -quiet [string map {\[ \\\[ \] \\\]} $n]]
  if {[llength $p] != 1} { set p [get_pins -quiet $n] }
  if {[llength $p] != 1} { return "" }
  sta::redirect_string_begin
  set e [catch {report_slews $p} m]
  set s [sta::redirect_string_end]
  if {$e} { error "OT_CFS: report_slews $n: $m" }
  return [ot_cfs_parse_slew $s]
}
proc ot_cfs_propagate {} {
  # every sourced clock of every mode propagated; -> {mode clocks} that were ideal
  set original [sta::cmd_mode_name]
  set changed {}
  foreach mode [get_modes *] {
    set name [get_property $mode name]
    set_mode $name
    set ideal {}
    foreach c [all_clocks] { if {[llength [get_property $c sources]] && ![get_property $c is_propagated]} { lappend ideal $c } }
    if {[llength $ideal]} { set_propagated_clock $ideal; dict set changed $name $ideal }
  }
  set_mode $original
  return $changed
}
proc ot_cfs_restore {changed} {
  set original [sta::cmd_mode_name]
  dict for {mode clocks} $changed { set_mode $mode; unset_propagated_clock $clocks }
  set_mode $original
}
proc ot_cfs_check {} {
  set block [ord::get_db_block]
  set lim [ot_cfs_knob OT_CLAND_FCLK_SLEW_PS [ot_cfs_knob OT_PLACE_MAX_TRANSITION 320]]
  set rows [ot_cfs_pins $block]
  if {![llength $rows]} { puts "OT_CLAND_FCLK_SLEW SUMMARY pins=0 (no hard-macro pin on a forwarded clock)"; return 0 }
  set changed [ot_cfs_propagate]
  estimate_parasitics -placement
  set bad {}; set worst 0.0
  foreach r $rows {
    lassign $r name it port
    set s [ot_cfs_slew $name]
    if {$s eq ""} { lappend bad "$name unread"; continue }
    puts [format "OT_CLAND_FCLK_SLEW %s port %s slew %.1f ps limit %s" $name $port $s $lim]
    set worst [expr {max($worst, $s)}]
    if {$s > $lim} { lappend bad "$name $s" }
  }
  ot_cfs_restore $changed
  puts [format "OT_CLAND_FCLK_SLEW SUMMARY pins=%d over=%d worst=%.1f limit=%s" [llength $rows] [llength $bad] $worst $lim]
  if {[llength $bad]} {
    set msg "OT_CLAND_FCLK_SLEW_FAIL [llength $bad] of [llength $rows] hard-macro forwarded-clock pins over $lim ps (or unread): [join [lrange $bad 0 4] {; }]"
    if {[ot_cfs_knob OT_CLAND_FCLK_SLEW_CHECK 1] eq "0"} { puts "WARNING $msg (OT_CLAND_FCLK_SLEW_CHECK=0)" } else { error $msg }
  }
  return [llength $rows]
}
