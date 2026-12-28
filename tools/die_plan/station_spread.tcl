# STATION-SPREAD (STATION-FIX-TOOL 12-26, POST_GLOBAL_PLACE hook; installed by station_spread_install.py / gen_phys): every WIDE
# register rank of a bus station (u_ist_*) or landing pad (u_lpad_*) is opened ACROSS its hop after global placement (in bit order),
# instead of the compact blob it ends in.  Why: is_place seats all bits of a station
# round one point (ff_put_near spiral: a ~15 x 100 um blob for 550 bits), and on kits without station seats (OT_ISTATIONS 0,
# svc_lo) GPL pulls the stations and pads of several 600-1900-bit buses to the point where the buses cross (svc_lo t7 3_4:
# 6,715 cells in one 57 um window, pack_check 722 hot / 1455 vertical bins, PACKED-SEVERE).  Each hop then runs as a ribbon a few
# um high with more nets than all M2+M4 tracks.  GRT reports overflow 0 there; detail route does not route it.
#
# Per rank (instances whose name, without escapes and the $_DFF suffix, is <base>[<bit>] and whose base matches OT_STSPREAD_RE,
# default (^|[./])u_(ist|lpad)_ ; ranks of at least OT_STSPREAD_MIN_BITS bits, default 64):
#   travel  = mean position of the D-side drivers -> mean position of the Q/QN-side loads, dominant axis (nets over
#             OT_STSPREAD_MAX_FANOUT 16 loads, the clock and the rank's own bits are not counted; a per-bit INV/BUF on the D or QN
#             side is looked through)
#   rule    = no two bits of the rank closer than 1 / OT_STSPREAD_BITS_PER_UM (3.0 -> 0.33 um) ACROSS the travel direction: a 1-D
#             pool-adjacent-violators pass over the bits sorted by (across coordinate, bit index) puts each pile at s + k * pitch
#             round its own centre, bit order inside a pile kept; bits that already keep the pitch do not move, the along-hop
#             coordinate never changes.  So a blob of 1,000 bits opens into a ~330 um band across its hop, and a rank that GPL or
#             a RANK-SEAT line already spread is left exactly where it is (a kit without piles is unchanged).
#   macros  = a target inside a hard macro (+ OT_STSPREAD_HALO_UM 2) slides to the near macro edge along the travel axis; core clip.
# A per-bit INV/BUF on QN (asap7 DFFHQN + INV) and a per-bit INV/BUF driving D (output fanout 1) move with their bit.  Moved
# cells become PLACED (a FIRM point seat too: detail placement legalises).  No netlist change.
# Reach: every moved bit's longest Manhattan leg to its D driver / Q loads is measured before and after (OT_STSPREAD_REACH_UM,
# default 405, the station hop bound); a bit whose move would make that leg longer AND over the bound stays put (counted).
# Report: one OT_STSPREAD line per rank moved / skipped, a summary line, $RESULTS_DIR/station_spread.json when RESULTS_DIR is set.
# Knobs: OT_STSPREAD=0 off (the hook only chains the previous one); OT_STSPREAD_DRY=1 report only; OT_STSPREAD_PREV_POST_GPL =
# the kit's earlier POST_GLOBAL_PLACE_TCL, sourced first.
if {[info exists ::env(OT_STSPREAD_PREV_POST_GPL)] && $::env(OT_STSPREAD_PREV_POST_GPL) ne ""} {
  source $::env(OT_STSPREAD_PREV_POST_GPL)
}
proc ot_ss_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc ot_ss_ctr {inst} { set b [$inst getBBox]; return [list [expr {([$b xMin] + [$b xMax]) / 2.0}] [expr {([$b yMin] + [$b yMax]) / 2.0}]] }
proc ot_ss_movable {inst} { return [expr {![$inst isFixed] && [$inst getPlacementStatus] ne "FIRM" && ![[$inst getMaster] isBlock]}] }
proc ot_ss_is_bi {inst} { return [regexp {^(BUF|INV|HB)} [[$inst getMaster] getName]] }
# signal nets of one instance pin direction (in = inputs, out = outputs), clock pins left out
proc ot_ss_nets {inst dir} {
  set out {}
  foreach it [$inst getITerms] {
    set n [$it getNet]
    if {$n eq "NULL"} continue
    set st [$n getSigType]
    if {$st eq "CLOCK" || $st eq "POWER" || $st eq "GROUND"} continue
    if {[string match -nocase "CLK*" [[$it getMTerm] getName]]} continue
    if {$dir eq "in" && [$it isInputSignal]} { lappend out $n }
    if {$dir eq "out" && [$it isOutputSignal]} { lappend out $n }
  }
  return $out
}
# positions on a net other than the instance itself: drivers (side in) or loads (side out), BTerms included
proc ot_ss_far {net self side maxfo} {
  set pts {}
  set its [$net getITerms]
  if {[llength $its] + [llength [$net getBTerms]] > $maxfo + 1} { return {} }
  foreach it $its {
    set i [$it getInst]
    if {$i eq $self} continue
    if {$side eq "in" && ![$it isOutputSignal]} continue
    if {$side eq "out" && ![$it isInputSignal]} continue
    lappend pts [list $i [ot_ss_ctr $i]]
  }
  foreach bt [$net getBTerms] {
    set b [$bt getBBox]
    lappend pts [list "" [list [expr {([$b xMin] + [$b xMax]) / 2.0}] [expr {([$b yMin] + [$b yMax]) / 2.0}]]]
  }
  return $pts
}
# per-bit companion cells (move with the bit) and the far points of the bit (for travel and reach)
proc ot_ss_bit {inst maxfo} {
  set comp {}; set ins {}; set outs {}
  foreach n [ot_ss_nets $inst in] {
    foreach p [ot_ss_far $n $inst in $maxfo] {
      lassign $p d xy
      if {$d ne "" && [ot_ss_is_bi $d] && [ot_ss_movable $d] && [llength [$n getITerms]] == 2 && ![llength [$n getBTerms]]} {
        lappend comp $d
        foreach n2 [ot_ss_nets $d in] { foreach q [ot_ss_far $n2 $d in $maxfo] { lappend ins [lindex $q 1] } }
      } else { lappend ins $xy }
    }
  }
  foreach n [ot_ss_nets $inst out] {
    set far [ot_ss_far $n $inst out $maxfo]
    if {[llength $far] == 1 && ![llength [$n getBTerms]]} {
      set l [lindex $far 0 0]
      if {$l ne "" && [ot_ss_is_bi $l] && [ot_ss_movable $l]} {
        lappend comp $l
        foreach n2 [ot_ss_nets $l out] { foreach q [ot_ss_far $n2 $l out $maxfo] { lappend outs [lindex $q 1] } }
        continue
      }
    }
    foreach p $far { lappend outs [lindex $p 1] }
  }
  return [list $comp $ins $outs]
}
proc ot_ss_mean {pts} {
  set n [llength $pts]
  if {!$n} { return "" }
  set sx 0.0; set sy 0.0
  foreach p $pts { set sx [expr {$sx + [lindex $p 0]}]; set sy [expr {$sy + [lindex $p 1]}] }
  return [list [expr {$sx / $n}] [expr {$sy / $n}]]
}
# longest Manhattan leg from (x, y) to any point of pts
proc ot_ss_leg {x y pts} {
  set m 0.0
  foreach p $pts { set m [expr {max($m, abs([lindex $p 0] - $x) + abs([lindex $p 1] - $y))}] }
  return $m
}
proc ot_station_spread {} {
  set block [ord::get_db_block]
  set u [expr {double([$block getDbUnitsPerMicron])}]
  set re [ot_ss_env OT_STSPREAD_RE {(^|[./])u_(ist|lpad)_}]
  set minb [ot_ss_env OT_STSPREAD_MIN_BITS 64]
  set pitch [expr {$u / double([ot_ss_env OT_STSPREAD_BITS_PER_UM 3.0])}]
  set halo [expr {[ot_ss_env OT_STSPREAD_HALO_UM 2] * $u}]
  set maxfo [ot_ss_env OT_STSPREAD_MAX_FANOUT 16]
  set reach [expr {[ot_ss_env OT_STSPREAD_REACH_UM 405] * $u}]
  set dry [expr {[ot_ss_env OT_STSPREAD_DRY 0] eq "1"}]
  set core [$block getCoreArea]
  set cx0 [$core xMin]; set cy0 [$core yMin]; set cx1 [$core xMax]; set cy1 [$core yMax]
  set t0 [clock seconds]
  # ranks: base -> {bit inst}
  set ranks [dict create]
  foreach i [$block getInsts] {
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    regsub {\$_[A-Za-z0-9_]*$} [string map {\\ {} / .} [$i getName]] {} k
    if {![regexp {^(.*)\[([0-9]+)\]$} $k -> base b]} continue
    if {![regexp -- $re $base]} continue
    dict lappend ranks $base [list $b $i]
  }
  set macros {}
  foreach i [$block getInsts] {
    if {![[$i getMaster] isBlock]} continue
    set b [$i getBBox]
    lappend macros [list [expr {[$b xMin] - $halo}] [expr {[$b yMin] - $halo}] [expr {[$b xMax] + $halo}] [expr {[$b yMax] + $halo}]]
  }
  set rows {}; set n_moved 0; set n_bits 0; set n_skip 0; set n_back 0
  dict for {base bits} $ranks {
    set n [llength $bits]
    if {$n < $minb} continue
    set bits [lsort -integer -index 0 $bits]
    set ins {}; set outs {}; set per {}; set pos {}
    foreach e $bits {
      set i [lindex $e 1]
      lassign [ot_ss_bit $i $maxfo] comp bi bo
      foreach p $bi { lappend ins $p }
      foreach p $bo { lappend outs $p }
      lappend per [list $i $comp $bi $bo]
      lappend pos [ot_ss_ctr $i]
    }
    set pin [ot_ss_mean $ins]; set pout [ot_ss_mean $outs]
    if {$pin eq "" || $pout eq ""} { incr n_skip; lappend rows [list $base $n skip "no driver or load side"]; continue }
    set tx [expr {[lindex $pout 0] - [lindex $pin 0]}]; set ty [expr {[lindex $pout 1] - [lindex $pin 1]}]
    if {hypot($tx, $ty) < $u} { incr n_skip; lappend rows [list $base $n skip "travel under 1 um"]; continue }
    # axis-aligned travel (Manhattan routing): the dominant axis; across = its left normal
    if {abs($tx) >= abs($ty)} { set ux [expr {$tx > 0 ? 1 : -1}]; set uy 0 } else { set ux 0; set uy [expr {$ty > 0 ? 1 : -1}] }
    set lx [expr {-$uy}]; set ly $ux
    # 1-D unclump across the hop (pool-adjacent-violators): sorted by (across, bit), every bit at least p from the next; a cluster of
    # m bits sits at s + k p with s = mean(a_k - k p), so bits that already keep the pitch do not move and a pile opens round its centre
    set srt {}; set k 0
    foreach p $pos { lappend srt [list [expr {[lindex $p 0] * $lx + [lindex $p 1] * $ly}] $k]; incr k }
    set srt [lsort -real -index 0 [lsort -integer -index 1 $srt]]
    set stk {}
    foreach e $srt {
      set cl [list [lindex $e 0] 1 [lindex $e 0]]
      while {[llength $stk]} {
        lassign [lindex $stk end] s1 m1 sum1
        lassign $cl s2 m2 sum2
        if {$s1 + $m1 * $pitch <= $s2} break
        set sum [expr {$sum1 + $sum2 - $m1 * $pitch * $m2}]
        set m [expr {$m1 + $m2}]
        set cl [list [expr {$sum / $m}] $m $sum]
        set stk [lrange $stk 0 end-1]
      }
      lappend stk $cl
    }
    set na [dict create]; set q 0
    foreach cl $stk {
      lassign $cl s m
      for {set r 0} {$r < $m} {incr r} { dict set na [lindex $srt $q 1] [expr {$s + $r * $pitch}]; incr q }
    }
    set moves {}; set worse 0; set lb 0.0; set la 0.0; set k 0; set amin 1e99; set amax -1e99; set bmin 1e99; set bmax -1e99
    foreach e $per p $pos {
      lassign $e i comp bi bo
      lassign $p ox oy
      set a0 [expr {$ox * $lx + $oy * $ly}]; set a1 [dict get $na $k]; incr k
      set amin [expr {min($amin, $a0)}]; set amax [expr {max($amax, $a0)}]
      if {abs($a1 - $a0) < 0.01 * $u} continue
      set px [expr {$ox + $lx * ($a1 - $a0)}]; set py [expr {$oy + $ly * ($a1 - $a0)}]
      foreach m $macros {
        lassign $m x0 y0 x1 y1
        if {$px <= $x0 || $px >= $x1 || $py <= $y0 || $py >= $y1} continue
        if {$ux != 0} { set px [expr {abs($px - $x0) < abs($x1 - $px) ? $x0 - $u : $x1 + $u}] } else { set py [expr {abs($py - $y0) < abs($y1 - $py) ? $y0 - $u : $y1 + $u}] }
      }
      set px [expr {max($cx0, min($cx1 - $u, $px))}]; set py [expr {max($cy0, min($cy1 - $u, $py))}]
      set far [concat $bi $bo]
      set l0 [ot_ss_leg $ox $oy $far]; set l1 [ot_ss_leg $px $py $far]
      if {$l1 > $reach && $l1 > $l0} { incr worse; continue }
      set lb [expr {max($lb, $l0)}]; set la [expr {max($la, $l1)}]
      set a1 [expr {$px * $lx + $py * $ly}]
      set bmin [expr {min($bmin, $a1)}]; set bmax [expr {max($bmax, $a1)}]
      lappend moves [list $i $comp [expr {$px - $ox}] [expr {$py - $oy}]]
    }
    incr n_back $worse
    if {![llength $moves]} { incr n_skip; lappend rows [list $base $n skip [format "keeps the %.2f um pitch (%d held by the reach bound)" [expr {$pitch / $u}] $worse]]; continue }
    if {!$dry} {
      foreach mv $moves {
        lassign $mv i comp dx dy
        foreach x [concat [list $i] $comp] {
          set b [$x getBBox]
          set st [$x getPlacementStatus]
          if {$st eq "FIRM" || $st eq "LOCKED"} { $x setPlacementStatus PLACED }
          $x setLocation [expr {int(round([$b xMin] + $dx))}] [expr {int(round([$b yMin] + $dy))}]
          if {$st eq "NONE" || $st eq "UNPLACED"} { $x setPlacementStatus PLACED }
        }
      }
    }
    incr n_moved; incr n_bits [llength $moves]
    lappend rows [list $base $n [expr {$dry ? "dry" : "moved"}] [format "%d bits moved across (%s travel), span %.1f um, moved bits now %.1f-%.1f, %d held by the reach bound, max leg of moved %.0f -> %.0f um" \
      [llength $moves] [expr {$ux != 0 ? "x" : "y"}] [expr {($amax - $amin) / $u}] [expr {$bmin / $u}] [expr {$bmax / $u}] $worse [expr {$lb / $u}] [expr {$la / $u}]]]
  }
  foreach r $rows { puts "OT_STSPREAD [lindex $r 2] [lindex $r 0] bits=[lindex $r 1] [lindex $r 3]" }
  puts "OT_STSPREAD summary ranks=[dict size $ranks] moved=$n_moved bits=$n_bits skipped=$n_skip bits_held_by_reach=$n_back min_bits=$minb dry=$dry [expr {[clock seconds] - $t0}] s"
  if {[info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)]} {
    set fh [open $::env(RESULTS_DIR)/station_spread.json w]
    puts $fh "\{\"tool\": \"station_spread.tcl\", \"moved\": $n_moved, \"bits\": $n_bits, \"skipped\": $n_skip, \"bits_held_by_reach\": $n_back, \"dry\": $dry, \"ranks\": \["
    set sep ""
    foreach r $rows {
      puts -nonewline $fh "$sep \{\"rank\": \"[string map {\" \\\"} [lindex $r 0]]\", \"bits\": [lindex $r 1], \"action\": \"[lindex $r 2]\", \"note\": \"[string map {\" \\\"} [lindex $r 3]]\"\}"
      set sep ",\n"
    }
    puts $fh "\n\]\}"
    close $fh
  }
  return $n_moved
}
if {[ot_ss_env OT_STSPREAD 1] ne "0"} { ot_station_spread }
