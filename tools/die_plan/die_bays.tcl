# die_bays (tools/die_plan/die_bays.py): reserve die clock / reset bays inside a block.  Sourced at POST_PDN.
# A bay is 3.24 x 0.81 um (3 rows, 6 die clock cells; fits between the M5 strap pairs) on a 69.12 um lattice: hard placement blockage plus routing
# obstructions through the block's top signal layer.  PG is not cut (the PG is already built; a bay avoids fixed
# cells, macros and PG metal above M2).  The followpin rails stay: they feed the die cells.
# ORFS sources stage hooks inside a proc (source_env_var_if_exists): run at global level, which the procs below need
if {[info level] > 0} { uplevel #0 [list source [info script]]; return }
set blk [ord::get_db_block]
set tech [ord::get_db_tech]
set dbu [$blk getDbUnitsPerMicron]
proc ot_um {v} { upvar #0 dbu d; return [expr {int(round($v * $d))}] }
set ot_top [expr {[info exists ::env(MAX_ROUTING_LAYER)] ? $::env(MAX_ROUTING_LAYER) : "M9"}]
set ot_topn [string range $ot_top 1 end]
# BAYS-M9 12-08 (LEAF-REFUSED): a kit capped at M8 here may be raised to M9 before global route: reserve through M9 always
if {$ot_topn < 9} { set ot_topn 9 }
if {$ot_topn > 11} { set ot_topn 11 }
set W [ot_um 3.24]; set H [ot_um 0.81]; set PX [ot_um 69.12]; set PY [ot_um 69.12]
set core [$blk getCoreArea]
set cx0 [$core xMin]; set cy0 [$core yMin]; set cx1 [$core xMax]; set cy1 [$core yMax]
set rows {}
foreach r [$blk getRows] { lappend rows [[$r getBBox] yMin] }
set rows [lsort -integer -unique $rows]
# obstacles: fixed instances (taps, end caps, macros with 2 um halo) and PG metal on M3 and above
set B [ot_um 20.0]
array unset ot_ob
proc ot_add {x0 y0 x1 y1} {
  upvar #0 ot_ob ob B B
  for {set j [expr {$y0 / $B}]} {$j <= $y1 / $B} {incr j} {
    for {set i [expr {$x0 / $B}]} {$i <= $x1 / $B} {incr i} { lappend ob($i,$j) [list $x0 $y0 $x1 $y1] } } }
foreach inst [$blk getInsts] {
  if {![$inst isFixed]} continue
  set b [$inst getBBox]
  set h [expr {[[$inst getMaster] isBlock] ? [ot_um 2.0] : 0}]
  ot_add [expr {[$b xMin] - $h}] [expr {[$b yMin] - $h}] [expr {[$b xMax] + $h}] [expr {[$b yMax] + $h}]
}
foreach net [$blk getNets] {
  if {![$net isSpecial]} continue
  foreach sw [$net getSWires] {
    foreach s [$sw getWires] {
      if {[$s isVia]} continue
      set l [[$s getTechLayer] getName]
      if {$l eq "M1" || $l eq "M2"} continue
      ot_add [$s xMin] [$s yMin] [$s xMax] [$s yMax]
    }
  }
}
# the kit's clock landing bands / windows (landing_placement.tcl, placed at global place, after this hook) and its fixed
# placement seats are obstacles too: a bay inside a ring band stops placement ("OT_CLAND band ... overlaps hard placement
# blockage", S81 leaves t54__cl501e5681 / t74), and a bay on a landing window or seat takes its sites
proc ot_kit_list {file name} {
  set f [open $file r]; set lines [split [read $f] "\n"]; close $f
  set i [lsearch -glob $lines "set $name \{*"]
  if {$i < 0} { error "OT_DIE_BAYS: $file has no '$name' list" }
  if {[string trim [lindex $lines $i]] eq "set $name \{\}"} { return {} }
  set j [lsearch -exact -start $i $lines "\}"]
  if {$j < 0} { error "OT_DIE_BAYS: $file list '$name' is not closed" }
  return [join [lrange $lines [expr {$i + 1}] [expr {$j - 1}]] "\n"]
}
set ot_kit [file dirname [info script]]
set ot_land [file join $ot_kit landing_placement.tcl]
set ot_nband 0; set ot_nseat 0
set ot_keep {}          ;# {what x0 y0 x1 y1}: a die relay rect on one of these is skipped and listed
proc ot_keepout {what x0 y0 x1 y1} {
  upvar #0 ot_keep k
  lappend k [list $what $x0 $y0 $x1 $y1]
  ot_add $x0 $y0 $x1 $y1
}
# a die relay rect inside a hard macro cannot be reserved by this block: skip and list it for the die planner
foreach inst [$blk getInsts] {
  if {![$inst isFixed] || ![[$inst getMaster] isBlock]} continue
  set b [$inst getBBox]
  ot_keepout "macro:[$inst getName]" [$b xMin] [$b yMin] [$b xMax] [$b yMax]
}
if {[file exists $ot_land]} {
  foreach name {cland_groups cland_optional_groups} {
    foreach spec [ot_kit_list $ot_land $name] {
      lassign [lindex $spec 1] a b c d
      ot_keepout "landing:[lindex $spec 0]" [ot_um $a] [ot_um $b] [ot_um $c] [ot_um $d]
      incr ot_nband
    }
  }
  foreach spec [ot_kit_list $ot_land cland_status] {
    lassign $spec net a b
    ot_keepout "status:$net" [ot_um [expr {$a - 2.16}]] [ot_um [expr {$b - 2.16}]] [ot_um [expr {$a + 2.16}]] [ot_um [expr {$b + 2.16}]]
    incr ot_nband
  }
}
set ot_seats [file join $ot_kit place_fixed_sites_data.tcl]
if {[file exists $ot_seats]} {
  source $ot_seats
  if {[info exists ot_fixed_sites]} {
    foreach row $ot_fixed_sites {
      lassign [lrange $row 2 5] a b c d
      ot_keepout fixed_seat [ot_um $a] [ot_um $b] [ot_um $c] [ot_um $d]
      incr ot_nseat
    }
  }
}
# FT-SEAT 12-08 (COL-FP, col_h10_r0_p1: an explicit feed-through register seat inside a die bay): face_flops.tcl seats the
# ft_bit_sites.tcl cells after this hook, so their footprints are obstacles here too
proc ot_ft_seats {file} {
  source $file          ;# sets ff_bit_sites / ff_bit_site_cells in this proc only; face_flops.tcl sources the file itself later
  set out {}
  if {![info exists ff_bit_sites] || ![info exists ff_bit_site_cells]} { return $out }
  dict for {key xy} $ff_bit_sites {
    lassign [dict get $ff_bit_site_cells [lindex [split $key ,] 0]] w h
    lassign $xy x y
    lappend out [list $x $y [expr {$x + $w}] [expr {$y + $h}]]
  }
  return $out
}
set ot_nft 0
set ot_ft [file join $ot_kit ft_bit_sites.tcl]
if {[file exists $ot_ft]} {
  foreach r [ot_ft_seats $ot_ft] {
    lassign $r a b c d
    ot_keepout ft_seat [ot_um $a] [ot_um $b] [ot_um $c] [ot_um $d]
    incr ot_nft
  }
}
puts "OT_DIE_BAYS keepout landing_rects=$ot_nband fixed_seats=$ot_nseat ft_seats=$ot_nft"
proc ot_free {x0 y0 x1 y1} {
  upvar #0 ot_ob ob B B
  set m 100
  for {set j [expr {$y0 / $B}]} {$j <= $y1 / $B} {incr j} {
    for {set i [expr {$x0 / $B}]} {$i <= $x1 / $B} {incr i} {
      if {![info exists ob($i,$j)]} continue
      foreach r $ob($i,$j) {
        lassign $r a b c d
        if {$a < $x1 + $m && $c > $x0 - $m && $b < $y1 + $m && $d > $y0 - $m} { return 0 }
      } } }
  return 1
}
set nrows [llength $rows]
set bays {}
set missed 0
set skipped {}          ;# {kind x0 y0 x1 y1 reason}, DBU: for the die planner to re-site
set site [ot_um 0.054]
# cells stay 2 sites away from a bay in x: a pin that abuts the bay's M1 / M2 obstruction routes closer than spacing to
# it (QC coll_s: 4 router violations, 13 nm, at bay edges)
set ot_halo [ot_um 0.108]
# row offsets tried, nearest first; beyond +-15 rows (4 um) a lattice point goes on to +-120 rows (32 um, under half the
# pitch), so a landing band or macro over the point moves the bay instead of losing it
set ot_dks {0 3 -3 6 -6 9 -9 12 -12 15 -15}
for {set d 18} {$d <= 120} {incr d 6} { lappend ot_dks $d [expr {-$d}] }
for {set py [expr {$cy0 + $PY / 2}]} {$py < $cy1} {incr py $PY} {
  set k [lsearch -integer -bisect $rows $py]
  if {$k < 0} { set k 0 }
  for {set px [expr {$cx0 + $PX / 4}]} {$px + $W < $cx1} {incr px $PX} {
    set found 0
    foreach dk $ot_dks {
      set kk [expr {$k + $dk}]
      if {$kk < 0 || $kk + 2 >= $nrows} continue
      set y0 [lindex $rows $kk]
      if {[lindex $rows [expr {$kk + 2}]] - $y0 != [ot_um 0.54]} continue
      for {set off 0} {$off < [ot_um 17.28]} {incr off [expr {$site * 5}]} {
        set x0 [expr {$cx0 + (($px + $off - $cx0) / $site) * $site}]
        if {$x0 + $W > $cx1} break
        if {[ot_free [expr {$x0 - $ot_halo}] $y0 [expr {$x0 + $W + $ot_halo}] [expr {$y0 + $H}]]} { set found 1; break }
      }
      if {$found} break
    }
    if {!$found} { incr missed; lappend skipped [list clock $px $py [expr {$px + $W}] [expr {$py + $H}] no_room]; continue }
    lappend bays [list $x0 $y0 [expr {$x0 + $W}] [expr {$y0 + $H}]]
    ot_add [expr {$x0 - $ot_halo}] $y0 [expr {$x0 + $W + $ot_halo}] [expr {$y0 + $H}]
  }
}
set row_h [ot_um 0.27]; set inset [ot_um 0.045]
foreach r $bays {
  lassign $r x0 y0 x1 y1
  odb::dbBlockage_create $blk [expr {$x0 - $ot_halo}] $y0 [expr {$x1 + $ot_halo}] $y1
  for {set n 1} {$n <= $ot_topn} {incr n} {
    set L [$tech findLayer M$n]
    if {$L eq "NULL"} continue
    if {$n <= 2} {
      for {set j 0} {$j < 3} {incr j} {
        set a [expr {$y0 + $j * $row_h + $inset}]
        odb::dbObstruction_create $blk $L $x0 $a $x1 [expr {$a + $row_h - 2 * $inset}]
      }
    } else {
      odb::dbObstruction_create $blk $L $x0 $y0 $x1 $y1
    }
  }
}
# die relay flop groups of this type (die plan; block coordinates): cells and M1 / M2 wires stay out; PG may cross
set relays {}
set ot_rin 0
if {[info exists ::env(DIE_BAYS_EXTRA)] && [file exists $::env(DIE_BAYS_EXTRA)]} {
  set f [open $::env(DIE_BAYS_EXTRA) r]
  set ot_lineno 0
  while {[gets $f line] >= 0} {
    incr ot_lineno
    set ot_f [regexp -all -inline {\S+} $line]
    if {![llength $ot_f] || [string index [lindex $ot_f 0] 0] eq "#"} continue
    lassign $ot_f a b c d
    if {![string is double -strict $a] || ![string is double -strict $b] || ![string is double -strict $c] || ![string is double -strict $d]} {
      # only the first line may be a header; a spot is never dropped silently
      if {$ot_lineno == 1} continue
      error "OT_DIE_BAYS: $::env(DIE_BAYS_EXTRA) line $ot_lineno is not 'x0 y0 x1 y1': $line"
    }
    incr ot_rin
    set x0 [ot_um $a]; set y0 [ot_um $b]; set x1 [ot_um $c]; set y1 [ot_um $d]
    set why {}
    foreach q $ot_keep {
      lassign $q what ka kb kc kd
      if {$x0 - $ot_halo < $kc && $ka < $x1 + $ot_halo && $y0 < $kd && $kb < $y1} { set why $what; break }
    }
    if {$why ne {}} { lappend skipped [list relay $x0 $y0 $x1 $y1 $why]; continue }
    odb::dbBlockage_create $blk [expr {$x0 - $ot_halo}] $y0 [expr {$x1 + $ot_halo}] $y1
    foreach n {1 2} { odb::dbObstruction_create $blk [$tech findLayer M$n] $x0 [expr {$y0 + $inset}] $x1 [expr {$y1 - $inset}] }
    lappend relays [list $x0 $y0 $x1 $y1]
  }
  close $f
}
set f [open $::env(RESULTS_DIR)/die_bays.tsv w]
puts $f "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind"
foreach {kind list top} [list clock $bays $ot_topn relay $relays 2] {
  foreach r $list {
    lassign $r x0 y0 x1 y1
    if {$kind eq "relay"} { set y0 [expr {$y0 + $inset}]; set y1 [expr {$y1 - $inset}] }
    puts $f [format "%.3f\t%.3f\t%.3f\t%.3f\tM%d\t%s" [expr {double($x0) / $dbu}] [expr {double($y0) / $dbu}] [expr {double($x1) / $dbu}] [expr {double($y1) / $dbu}] $top $kind]
  }
}
close $f
# what was NOT reserved (die planner: re-site these): clock = lattice point with no room, relay = rect on a landing keep-out
set f [open $::env(RESULTS_DIR)/die_bays_skipped.tsv w]
puts $f "kind\tx0_um\ty0_um\tx1_um\ty1_um\treason"
set ot_rskip 0
foreach r $skipped {
  lassign $r kind x0 y0 x1 y1 why
  if {$kind eq "relay"} { incr ot_rskip }
  puts $f [format "%s\t%.3f\t%.3f\t%.3f\t%.3f\t%s" $kind [expr {double($x0) / $dbu}] [expr {double($y0) / $dbu}] [expr {double($x1) / $dbu}] [expr {double($y1) / $dbu}] $why]
}
close $f
puts "OT_DIE_BAYS bays=[llength $bays] relay_rects=[llength $relays] relay_rects_skipped=$ot_rskip relay_input_rows=$ot_rin lattice_points_without_room=$missed top=M$ot_topn"
