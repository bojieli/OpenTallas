# seam_tip_final.tcl (HEAD-FULL-DIE/HOSTE 12-03): THE LAST GEOMETRY STEP after the final detailed route of a block that holds hard macros.
# Deck M4/M5.S.5: two shapes on adjacent tracks may not run in parallel for 1..43 nm.  DRT's line-end / min-area RECT patches overlap the tip of
# a macro pin or obstruction on the adjacent track by 1 nm; the tech LEF has no such rule, so the router cannot see it, and any further DRT puts
# the patches back (hd_host_e: a seam ECO trimmed 15 shapes, its own re-route restored all 30 markers).  Marker free: every parent RECT patch
# whose projection overlaps the tip of an abstract shape (pin or OBS) of a BLOCK instance on the adjacent track by 1..MAX_NM nm is pulled back to
# that tip.  Nothing else moves; clock (non plain ROUTED) wires are never edited.  No detailed_route may run afterwards.
# MEASURED 12-03: OFF in every flow.  On hd_host_e all 15 cuts violate tech-LEF M5 corner spacing (a parent end level with or just short of a pin\n# tip on the adjacent track needs >= 32 nm along-track gap); the router adds the 1 nm overlap to satisfy it.  Diagnostic / opt-in only.\n#   POST_DETAIL_ROUTE_TCL, or standalone: read_db, source this file, write_db.   env OT_SEAM_TIP_REPORT=file  OT_SEAM_TIP_MAX_NM=4
if {![llength [info procs ot_clk_wire_ops]]} { source [file join [file dirname [info script]] clk_freeze.tcl] }

# macro abstract shape tips: ::ot_tip($layer,lo|hi,coord) = list of {t0 t1} across-track spans; M4 runs in x, M5 in y
proc ot_seam_tip_index {} {
  array unset ::ot_tip
  set n 0
  foreach inst [[ord::get_db_block] getInsts] {
    set m [$inst getMaster]
    if {![$m isBlock]} continue
    # placed shape = master shape mirrored by the orientation inside the instance box (odb::dbTransform apply does not dispatch from Tcl here)
    set o [$inst getOrient]
    if {$o ni {R0 MX MY R180}} { error "OT_SEAM_TIP: macro [$inst getName] orientation $o not handled" }
    set bb [$inst getBBox]; set ix0 [$bb xMin]; set iy0 [$bb yMin]; set ix1 [$bb xMax]; set iy1 [$bb yMax]
    set boxes [$m getObstructions]
    foreach t [$m getMTerms] { foreach p [$t getMPins] { lappend boxes {*}[$p getGeometry] } }
    foreach b $boxes {
      set l [$b getTechLayer]
      if {$l eq "NULL"} continue
      set ln [$l getName]
      if {$ln ne "M4" && $ln ne "M5"} continue
      if {$o eq "MY" || $o eq "R180"} { set x0 [expr {$ix1 - [$b xMax]}]; set x1 [expr {$ix1 - [$b xMin]}] } else { set x0 [expr {$ix0 + [$b xMin]}]; set x1 [expr {$ix0 + [$b xMax]}] }
      if {$o eq "MX" || $o eq "R180"} { set y0 [expr {$iy1 - [$b yMax]}]; set y1 [expr {$iy1 - [$b yMin]}] } else { set y0 [expr {$iy0 + [$b yMin]}]; set y1 [expr {$iy0 + [$b yMax]}] }
      if {$ln eq "M4"} { set a0 $x0; set a1 $x1; set t0 $y0; set t1 $y1 } else { set a0 $y0; set a1 $y1; set t0 $x0; set t1 $x1 }
      lappend ::ot_tip($ln,lo,$a0) [list $t0 $t1]
      lappend ::ot_tip($ln,hi,$a1) [list $t0 $t1]
      incr n
    }
  }
  return $n
}

# rect {x0 y0 x1 y1} of a parent patch -> the trimmed rect, or the same rect.  A patch that ends 1..max nm past a tip is cut at the tip; a patch
# lying wholly past it (DRT stacks a separate 1 nm rect on the line-end patch) is slid back so it ends at the tip, inside the metal below it.
proc ot_seam_tip_rect {ln r max} {
  lassign $r x0 y0 x1 y1
  if {$ln eq "M4"} { set a0 $x0; set a1 $x1; set t0 $y0; set t1 $y1 } else { set a0 $y0; set a1 $y1; set t0 $x0; set t1 $x1 }
  set h [expr {$a1 - $a0}]
  set new0 $a0; set new1 $a1
  for {set o $max} {$o >= 1} {incr o -1} {
    set c [expr {$new1 - $o}]
    if {[ot_seam_tip_near $ln lo $c $t0 $t1]} { set new1 $c; if {$new0 >= $c} { set new0 [expr {$c - $h}] }; break }
  }
  for {set o $max} {$o >= 1} {incr o -1} {
    set c [expr {$new0 + $o}]
    if {[ot_seam_tip_near $ln hi $c $t0 $t1]} { set new0 $c; if {$new1 <= $c} { set new1 [expr {$c + $h}] }; break }
  }
  if {$new0 == $a0 && $new1 == $a1} { return $r }
  if {$ln eq "M4"} { return [list $new0 $y0 $new1 $y1] }
  return [list $x0 $new0 $x1 $new1]
}
proc ot_seam_tip_near {ln side c t0 t1} {
  if {![info exists ::ot_tip($ln,$side,$c)]} { return 0 }
  foreach s $::ot_tip($ln,$side,$c) { set g [expr {max([lindex $s 0] - $t1, $t0 - [lindex $s 1])}]; if {$g > 0 && $g < 25} { return 1 } }
  return 0
}

# -> list of {rect_index old_offsets new_offsets layer abs_old abs_new} for one net
proc ot_seam_tip_scan {net max} {
  set w [$net getWire]
  if {$w eq "NULL" || $w eq ""} { return {} }
  set dec [odb::dbWireDecoder]
  $dec begin $w
  set END $odb::dbWireDecoder_END_DECODE
  set pt {}; set k -1; set out {}
  # Defense in depth: unrecognized ops are rejected below instead of silently looping;
  # this additionally bounds any other way a wire's decode could fail to reach
  # END_DECODE. A correctness trip-wire, not a build/sim budget -- see the rationale in
  # tools/die_plan/clk_freeze.tcl's ot_clk_wire_ops. [$w length] self-calibrates the cap
  # to this wire's own already-materialized size (not a guessed global constant);
  # OT_WIRE_DECODE_MAX_OPS is shared by every odb::dbWireDecoder loop in this tool family.
  set max_ops [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$w length] + 16)}]
  set iters 0
  while {1} {
    incr iters
    if {$iters > $max_ops} {
      error "OT_SEAM_TIP: wire decode of [$net getName] did not reach END_DECODE after $max_ops ops; stuck decode loop"
    }
    set op [$dec next]
    if {$op == $END} break
    if {$op == 4} { set pt [$dec getPoint] } elseif {$op == 5} { set pt [$dec getPoint_ext] } elseif {$op == 8} {
      incr k
      set ln [[$dec getLayer] getName]
      if {($ln ne "M4" && $ln ne "M5") || ![llength $pt]} continue
      set j [$dec getJunctionId]
      set d [list [$w getData $j] [$w getData [expr {$j+1}]] [$w getData [expr {$j+2}]] [$w getData [expr {$j+3}]]]
      lassign $d a b c e
      lassign $pt x y
      set r [list [expr {$x + min($a,$c)}] [expr {$y + min($b,$e)}] [expr {$x + max($a,$c)}] [expr {$y + max($b,$e)}]]
      set n [ot_seam_tip_rect $ln $r $max]
      if {$n eq $r} continue
      set new $d
      foreach i {0 1 2 3} {
        set delta [expr {[lindex $n $i] - [lindex $r $i]}]
        if {!$delta} continue
        # the stored offset that formed bbox side i (corners are stored in either order)
        set s [expr {$i == 0 ? ($a <= $c ? 0 : 2) : $i == 2 ? ($a <= $c ? 2 : 0) : $i == 1 ? ($b <= $e ? 1 : 3) : ($b <= $e ? 3 : 1)}]
        lset new $s [expr {[lindex $new $s] + $delta}]
      }
      lappend out [list $k $d $new $ln $r $n]
    } elseif {$op ni {0 1 2 3 6 7 9 10 11}} {
      error "OT_SEAM_TIP: unrecognized wire decode op $op on [$net getName]"
    }
  }
  return $out
}

proc ot_seam_tip_apply {net edits} {
  set nm [$net getName]
  set ops [ot_clk_wire_ops $net]
  set rects [lsearch -all -index 0 $ops addRect]
  foreach e $edits {
    lassign $e k old new
    set i [lindex $rects $k]
    if {$i eq "" || [lrange [lindex $ops $i] 1 end] ne $old} { error "OT_SEAM_TIP: rect $k of $nm is not $old" }
    lset ops $i [list addRect {*}$new]
  }
  set w [$net getWire]; set len [$w length]
  set nw [odb::dbWire_create [$net getBlock]]
  set enc [odb::dbWireEncoder]
  $enc begin $nw
  set props {}
  foreach a $ops {
    if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2]; continue }
    if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; lset a $j ROUTED }
    $enc {*}$a
  }
  $enc end
  foreach p $props { if {![$nw setProperty {*}$p]} { error "OT_SEAM_TIP: property lost on $nm" } }
  odb::dbWire_destroy $w
  $nw attach $net
  if {[$nw length] != $len} { error "OT_SEAM_TIP: $nm re-encode changed length $len -> [$nw length]" }
}

proc ot_seam_tip_final {} {
  set max 4
  if {[info exists ::env(OT_SEAM_TIP_MAX_NM)]} { set max $::env(OT_SEAM_TIP_MAX_NM) }
  if {[[ord::get_db_block] getDbUnitsPerMicron] != 1000} { error "OT_SEAM_TIP: expect 1000 DBU per um" }
  set shapes [ot_seam_tip_index]
  set rows {}; set nets 0; set count 0; set skipped {}
  if {$shapes} {
    foreach net [[ord::get_db_block] getNets] {
      set edits [ot_seam_tip_scan $net $max]
      if {![llength $edits]} continue
      set nm [$net getName]
      if {[ot_clk_wire_types $net] ne {96}} { lappend skipped $nm; continue }
      ot_seam_tip_apply $net $edits
      if {[llength [ot_seam_tip_scan $net $max]]} { error "OT_SEAM_TIP: $nm still overlaps after the trim" }
      incr nets; incr count [llength $edits]
      foreach e $edits { lappend rows [format "%s\t%s\t%s\t%s" $nm [lindex $e 3] [lindex $e 4] [lindex $e 5]] }
    }
  }
  puts "OT_SEAM_TIP macro shapes $shapes: trimmed $count patch(es) on $nets net(s), skipped [llength $skipped] non-plain-ROUTED net(s) $skipped"
  if {[info exists ::env(OT_SEAM_TIP_REPORT)]} {
    set f [open $::env(OT_SEAM_TIP_REPORT) w]; puts $f [join $rows "\n"]; close $f
  }
  array unset ::ot_tip
  return $count
}
if {![info exists ::ot_seam_tip_no_run]} { ot_seam_tip_final }
