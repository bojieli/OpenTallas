# ECO PLACE GATE (TOOLFIX 12-25): between "cells inserted / legalized" and detailed_route, stop the flow when the placement is illegal
# or when a cell the ECO added has no power/ground connection.  nk_t4: 38 hold-pad cells sat off the rows (DPL-0004 "Placed in rows check
# failed (38)", 344 short_scan overlaps) and the flow went on to route.
#
#   source tools/die_plan/eco_place_gate.tcl
#   ot_eco_place_gate ?existing? ?tag?                  existing = list of instance names that were in the INPUT db (e.g. [dict keys $loc0]);
#                                                       every other instance is a new ECO cell and gets the power/ground check.
#                                                       Empty/absent: only the placement check runs (a note is printed).
# Output:  "ECO PLACE GATE OK ..."  or  "ECO PLACE GATE FAIL ..." followed by exit 1 (no route).
# Fails on: check_placement -verbose raising an error or printing any "... check failed (N)" line (DPL-0004 rows, DPL-0005 overlap,
# DPL-0006 site alignment ...), and on any new instance whose power/ground iterm is unconnected or on a signal net AFTER the db's declared
# global-connect rules were applied (global_connect inside the gate; skipped with a NOTE when the db declares none).
proc ot_eco_place_gate {{existing {}} {tag ECO}} {
  set blk [ord::get_db_block]
  set fails {}
  # 1. placement legality
  set rpt "[expr {[info exists ::env(OT_OUT)] ? $::env(OT_OUT) : "/tmp"}]/eco_place_gate_[pid].json"
  sta::redirect_string_begin
  set rc [catch {check_placement -verbose -report_file_name $rpt} msg]
  set out [sta::redirect_string_end]
  puts -nonewline $out
  set bad {}
  foreach l [split $out "\n"] { if {[regexp {check failed} $l]} { lappend bad [string trim $l] } }
  if {$rc || [llength $bad]} {
    set first {}
    foreach l [split $out "\n"] { if {![regexp {^\s*\[} $l] && [string trim $l] ne ""} { lappend first [string trim $l] } }
    lappend fails "check_placement rc=$rc [join $bad {; }] first: [lrange $first 0 9]"
  }
  catch {file delete $rpt}
  # 2. power/ground connections of the new cells
  set have [dict create]
  foreach n $existing { dict set have $n 1 }
  set nnew 0; set offs {}; set noff 0; set pgmsg "new-cell PG connected"
  # the flow runs global_connect later anyway: apply the DECLARED add_global_connection rules now, so new cells (insert_buffer etc.) are connected
  # exactly as they will be; nothing is connected that a rule does not name.  No declared rule: the PG check is skipped with a NOTE (not a failure).
  set nrules [llength [$blk getGlobalConnects]]
  if {$nrules && [llength $existing]} { global_connect }
  if {!$nrules} {
    puts "ECO PLACE GATE note: the db declares no add_global_connection rule, power/ground check of new cells skipped"
    set pgmsg "PG check skipped (no rule)"
  } elseif {[llength $existing]} {
    foreach i [$blk getInsts] {
      if {[dict exists $have [$i getName]]} continue
      incr nnew
      foreach it [$i getITerms] {
        if {[$it getSigType] ni {POWER GROUND}} continue
        set nt [$it getNet]
        if {$nt eq "NULL" || [$nt getSigType] ni {POWER GROUND}} {
          incr noff
          if {[llength $offs] < 10} { lappend offs "[$i getName]/[[$it getMTerm] getName]([[$i getMaster] getName]) [expr {$nt eq "NULL" ? "unconnected" : "on [$nt getName]"}]" }
        }
      }
    }
    if {$noff} { lappend fails "$noff new-cell power/ground iterms not connected to a PG net, first: $offs" }
  } else {
    puts "ECO PLACE GATE note: no existing-instance list given, power/ground check of new cells skipped"
    set pgmsg "PG check skipped (no list)"
  }
  if {[llength $fails]} {
    puts "ECO PLACE GATE FAIL ($tag) [join $fails { | }]"
    exit 1
  }
  puts "ECO PLACE GATE OK ($tag) new $nnew placement legal, $pgmsg"
}
