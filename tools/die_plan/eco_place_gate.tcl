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

# FIXED ROUTE CAP (DRC-FIX 12-25): the same scripts then call detailed_route.  From its first NEARDRC iteration (23) the router re-routes nets with
# FIXED wires (the frozen clock) in memory and never writes them back (clk_freeze.tcl, ECO-SHORT 12-05), so its marker count describes a layout
# that is not in the database: QC nl r2 on 12-25 went 721 -> 236 markers at iteration 23 and -> 23 at iteration 30, with real clock shorts in the
# written file.  Sourcing this file therefore puts a wrapper around detailed_route: with FIXED-wired nets in the db it ends at iteration 22 at the
# latest and stops when a FIXED wire is not the same afterwards.  Without FIXED wires nothing changes.
# The count at iteration 22 is still NOT a DRC result: the router also misses a FIXED wire that lies on a blockage, from iteration 0 on (small
# example 12-25).  The strict DRC of the written file decides.
# OT_DRT_FIXED_NEARDRC=1 (as in clk_freeze.tcl) switches the wrapper off, for diagnosis only.
proc ot_epg_fixed_wires {} {
  set snap [dict create]
  set dec [odb::dbWireDecoder]
  foreach net [[ord::get_db_block] getNets] {
    if {[$net isSpecial]} continue
    set w [$net getWire]
    if {$w eq "NULL" || $w eq ""} continue
    $dec begin $w
    $dec next
    if {[$dec getWireType] ne "FIXED"} continue
    set l {}
    set n [$w length]
    for {set i 0} {$i < $n} {incr i} { lappend l [$w getOpcode $i] [$w getData $i] }
    # one checksum per net, not the list: a repair freezes several hundred thousand nets
    dict set snap [$net getName] "$n [zlib crc32 $l] [zlib adler32 $l]"
  }
  return $snap
}
proc ot_epg_detailed_route {args} {
  set snap [ot_epg_fixed_wires]
  set nfix [dict size $snap]
  if {!$nfix || ([info exists ::env(OT_DRT_FIXED_NEARDRC)] && $::env(OT_DRT_FIXED_NEARDRC) eq "1")} {
    return [uplevel 1 [list ot_epg_router {*}$args]]
  }
  set i [lsearch -glob $args -droute_end*]
  set want [expr {$i >= 0 ? [lindex $args [expr {$i + 1}]] : 64}]
  if {$i >= 0} { set args [lreplace $args $i [expr {$i + 1}]] }
  set end [expr {$want > 22 ? 22 : $want}]
  puts "FIXED ROUTE CAP: $nfix FIXED-wired nets, detailed_route ends at iteration $end (asked $want)"
  set r [uplevel 1 [list ot_epg_router -droute_end_iter $end {*}$args]]
  set now [ot_epg_fixed_wires]
  set bad {}
  dict for {nm ops} $snap { if {![dict exists $now $nm] || [dict get $now $nm] ne $ops} { lappend bad $nm } }
  if {[llength $bad]} { error "FIXED ROUTE CAP FAIL: [llength $bad] FIXED-wired nets changed in detailed_route: [lrange $bad 0 9]" }
  return $r
}
if {[llength [info commands ::detailed_route]] && ![llength [info commands ::ot_epg_router]]} {
  rename ::detailed_route ::ot_epg_router
  interp alias {} ::detailed_route {} ::ot_epg_detailed_route
}
