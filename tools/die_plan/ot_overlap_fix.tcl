# ot_overlap_fix.tcl  (QC-PIPE-RTL 12-24, COORD): no stage may hand a db with overlapping cells to the router.
#
# Class (glue g2, 12-24): tt_setup_repair.tcl rounds in GRT-RC mode inserted wire* repair buffers whose placement overlapped locked
# TAPCELLs (4) and each other (2).  The router does not repair overlaps, the stage ran detailed_placement (which leaves an overlapped
# cell where it is) and no check_placement, so the db carried them to detailed route.  The flow's own 5_1 (hold repair, detailed_placement,
# check_placement) was clean: the same db before the TT rounds gave check_placement rc 0.
#
# ot_overlap_fix STAGE ?-grt 0|1? ?-fail_db PATH?
#   1. finds every overlap of single-row cells in the db (own per-row sweep: the check_placement -verbose text does not come back through catch);
#      (scope: cells up to 300 dbu high, never macros: a two-row cell or a macro on a cell is NOT found here; pinned by test_ot_overlap_fix.py)
#   2. moves ONLY a movable cell of each pair: placement status PLACED (never FIRM / LOCKED / FIXED / COVER), not a TAPCELL / FILL / DECAP / macro,
#      not on a clock net;  nearest free site (same row, else +-6 rows; a tie keeps the first found = lower row, lower x), site aligned, the row's
#      orientation (the cell is put by its lower-left corner: an MX row's origin is its top);  no other cell is touched;
#   3. -grt 1: the incremental global route is started BEFORE the moves and ended after, so the moved cells' nets are routed again;
#   4. re-runs the sweep and check_placement: anything left = the stage STOPS: it writes -fail_db (when given) and errors with
#      'OT_OVERLAP_FIX FAIL ...'.
#   A db without overlaps is not touched (no route call, no db change).  Prints one OT_OVERLAP_FIX line per call.
proc ::ot_ov_kind_fixed {i} {
  set m [$i getMaster]; set n [$m getName]
  return [expr {[$m isBlock] || [string match TAPCELL* $n] || [string match FILL* $n] || [string match DECAP* $n] || [string match TAP* $n]}]
}
proc ::ot_ov_on_clock {i} {
  foreach it [$i getITerms] {
    set nn [$it getNet]
    if {$nn ne "NULL" && [$nn getSigType] eq "CLOCK"} { return 1 }
  }
  return 0
}
proc ::ot_ov_movable {i} {
  if {[::ot_ov_kind_fixed $i]} { return 0 }
  if {[$i getPlacementStatus] ne "PLACED"} { return 0 }
  if {[::ot_ov_on_clock $i]} { return 0 }
  return 1
}
# check_placement as (rc, error count): the count is the sum of the "<check> failed (N)" figures of its -verbose text (read through the string redirect;
# an OpenROAD without it gives rc and count 1 when rc != 0)
proc ::ot_ov_cp {} {
  if {[catch {sta::redirect_string_begin}]} {
    set rc [catch {check_placement -verbose}]
    return [list $rc [expr {$rc != 0}]]
  }
  set rc [catch {check_placement -verbose}]
  set txt [sta::redirect_string_end]
  set n 0
  foreach {all c} [regexp -all -inline {check failed \((\d+)\)} $txt] { incr n $c }
  if {$rc != 0 && $n == 0} { set n 1 }
  return [list $rc $n]
}
proc ::ot_ov_find {blk} {
  set rows [dict create]
  foreach i [$blk getInsts] {
    set mm [$i getMaster]; if {[$mm isBlock] || [$mm getHeight] > 300} continue
    if {[$i getPlacementStatus] eq "NONE"} continue
    set bb [$i getBBox]
    dict lappend rows [$bb yMin] [list [$bb xMin] [$bb xMax] $i]
  }
  set out {}
  dict for {y l} $rows {
    set l [lsort -integer -index 0 $l]; set curx -1; set cur {}
    foreach c $l {
      lassign $c x0 x1 i
      if {$cur ne "" && $x0 < $curx} { lappend out [list $cur $i] }
      if {$x1 > $curx} { set curx $x1; set cur $i }
    }
  }
  return $out
}
# the mover of one overlapping pair: the only movable cell; between two movable cells the wire* repair buffer, else the later one; "" = none movable
proc ::ot_ov_pick {a b} {
  set ma [::ot_ov_movable $a]; set mb [::ot_ov_movable $b]
  if {$ma && !$mb} { return $a }
  if {$mb && !$ma} { return $b }
  if {!$ma && !$mb} { return "" }
  if {[string match *wire* [$b getName]]} { return $b }
  if {[string match *wire* [$a getName]]} { return $a }
  return $b
}
# nearest free site of the same row, +-rows; occupancy = every other cell, macros as blockages; the mover's own footprint is free
proc ::ot_ov_free_move {blk movers {rowsrange 6}} {
  set rowd [dict create]
  foreach r [$blk getRows] { lassign [$r getOrigin] rx ry; dict set rowd $ry [list $rx [$r getOrient] [[$r getSite] getWidth] [$r getBBox] [[$r getSite] getHeight]] }
  set occ [dict create]
  set mn {}; foreach i $movers { lappend mn [$i getName] }
  foreach i [$blk getInsts] {
    if {[$i getName] in $mn} continue
    if {[$i getPlacementStatus] eq "NONE"} continue
    set bb [$i getBBox]; set mm [$i getMaster]
    if {[$mm isBlock] || [$mm getHeight] > 300} {
      dict for {ry v} $rowd { set rh [lindex $v 4]; if {$ry < [$bb yMax] && $ry + $rh > [$bb yMin]} { dict lappend occ $ry [list [$bb xMin] [$bb xMax]] } }
      continue
    }
    dict lappend occ [$bb yMin] [list [$bb xMin] [$bb xMax]]
  }
  set res {}
  foreach i $movers {
    set bb [$i getBBox]; set w [expr {[$bb xMax]-[$bb xMin]}]; set x0 [$bb xMin]; set y0 [$bb yMin]
    set rh [lindex [dict get $rowd [lindex [dict keys $rowd] 0]] 4]
    set best {}; set bestd -1
    for {set k -$rowsrange} {$k <= $rowsrange} {incr k} {
      set ry [expr {$y0 + $k*$rh}]; if {![dict exists $rowd $ry]} continue
      lassign [dict get $rowd $ry] rx ror sw rbb
      set l [expr {[dict exists $occ $ry] ? [lsort -integer -index 0 [dict get $occ $ry]] : {}}]
      set gaps {}; set cur [$rbb xMin]
      foreach iv $l { lassign $iv a b; if {$a > $cur} { lappend gaps [list $cur $a] }; if {$b > $cur} { set cur $b } }
      if {[$rbb xMax] > $cur} { lappend gaps [list $cur [$rbb xMax]] }
      foreach g $gaps {
        lassign $g g0 g1
        set lo [expr {$rx + int(ceil(double($g0-$rx)/$sw))*$sw}]; set hi [expr {$rx + int(floor(double($g1-$w-$rx)/$sw))*$sw}]
        if {$hi < $lo} continue
        set x [expr {$rx + int(round(double($x0-$rx)/$sw))*$sw}]
        if {$x < $lo} {set x $lo}; if {$x > $hi} {set x $hi}
        set d [expr {abs($x-$x0)+abs($ry-$y0)}]
        if {$bestd < 0 || $d < $bestd} { set bestd $d; set best [list $x $ry $ror] }
      }
    }
    if {$best eq ""} { error "OT_OVERLAP_FIX FAIL no free site within $rowsrange rows for [$i getName]" }
    lassign $best x y ror
    $i setOrient $ror; $i setLocation $x $y; $i setPlacementStatus PLACED
    set bb2 [$i getBBox]; dict lappend occ $y [list [$bb2 xMin] [$bb2 xMax]]
    lappend res [$i getName]
  }
  return $res
}
proc ::ot_overlap_fix {stage args} {
  set grt 0; set faildb ""
  foreach {k v} $args { switch -- $k { -grt {set grt $v} -fail_db {set faildb $v} default {error "ot_overlap_fix: unknown option $k"} } }
  set blk [ord::get_db_block]; set dbu [$blk getDbUnitsPerMicron]
  set ov [::ot_ov_find $blk]
  if {![llength $ov]} {
    # nothing of this helper's scope found: the db is only called untouched when check_placement agrees (two-row cells and macros are not swept here)
    lassign [::ot_ov_cp] crc cn
    if {$crc != 0} { puts "OVERLAP NOT COVERED: $cn"; puts "OT_OVERLAP_FIX $stage overlaps 0 (db untouched, but check_placement rc $crc: not covered by this helper)"; return 0 }
    puts "OT_OVERLAP_FIX $stage overlaps 0 (db untouched)"; return 0
  }
  set movers {}; set stuck 0
  foreach p $ov {
    lassign $p a b
    set m [::ot_ov_pick $a $b]
    if {$m eq ""} { incr stuck; if {$stuck <= 10} { puts "OT_OVERLAP_FIX $stage no movable cell: [$a getName] ([[$a getMaster] getName] [$a getPlacementStatus]) x [$b getName] ([[$b getMaster] getName] [$b getPlacementStatus])" } } else { lappend movers $m }
  }
  set movers [lsort -unique $movers]
  set fail ""
  if {$stuck} { set fail "$stuck overlap(s) with no movable cell (FIRM / locked / tap / clock only)" }
  set old [dict create]; foreach i $movers { dict set old [$i getName] [$i getLocation] }
  if {$fail eq "" } {
    # every cell but the movers is frozen for the move; the incremental route starts before the edit so the moved cells' nets are the dirty ones
    if {$grt} { global_route -allow_congestion -start_incremental }
    set before [dict create]
    foreach i [$blk getInsts] { dict set before [$i getName] [list [$i getOrigin] [$i getPlacementStatus]] }
    if {[catch {::ot_ov_free_move $blk $movers} err]} { set fail $err } else {
      set other 0
      foreach i [$blk getInsts] {
        set n [$i getName]; if {[dict exists $old $n]} continue
        lassign [dict get $before $n] xy st
        if {[$i getOrigin] ne $xy || [$i getPlacementStatus] ne $st} { incr other }
      }
      if {$other} { set fail "$other other cells changed" }
    }
    if {$grt} { catch {global_route -allow_congestion -end_incremental} gerr; if {$fail eq "" && [string match *rror* $gerr]} { set fail "incremental route: $gerr" } }
  }
  set maxd 0
  foreach i $movers {
    lassign [dict get $old [$i getName]] x0 y0; lassign [$i getLocation] x1 y1
    set d [expr {(abs($x1-$x0)+abs($y1-$y0))/double($dbu)}]; if {$d > $maxd} { set maxd $d }
    puts [format "OT_OVERLAP_FIX $stage moved [$i getName] old %.3f %.3f new %.3f %.3f disp %.3f um" [expr {$x0/double($dbu)}] [expr {$y0/double($dbu)}] [expr {$x1/double($dbu)}] [expr {$y1/double($dbu)}] $d]
  }
  set left [llength [::ot_ov_find $blk]]
  lassign [::ot_ov_cp] rc cn
  puts "OT_OVERLAP_FIX $stage overlaps [llength $ov] moved [llength $movers] max_disp_um $maxd left $left check_placement_rc $rc"
  if {$fail eq "" && ($left != 0 || $rc != 0)} { set fail "$left overlap(s) left, check_placement rc $rc" }
  if {$fail ne ""} {
    puts "OVERLAP LEFT $left"
    if {$faildb ne ""} { catch {write_db $faildb}; puts "OT_OVERLAP_FIX $stage failed db saved: $faildb" }
    error "OT_OVERLAP_FIX FAIL $stage: $fail"
  }
  return [llength $movers]
}
