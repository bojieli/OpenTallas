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
# DIE-BAYS-HALO 12-09: clearance of the bays to every fixed macro face; plan key clock.die_bays_macro_halo_um -> DIE_BAYS_MACRO_HALO_UM (gen_phys).
# Unset = 2.0 um, byte-identical to the earlier behaviour.
set ot_mh 2.0
if {[info exists ::env(DIE_BAYS_MACRO_HALO_UM)] && [string trim $::env(DIE_BAYS_MACRO_HALO_UM)] ne ""} {
  set ot_mh [string trim $::env(DIE_BAYS_MACRO_HALO_UM)]
  if {![string is double -strict $ot_mh] || $ot_mh <= 0} { error "OT_DIE_BAYS: DIE_BAYS_MACRO_HALO_UM '$ot_mh' is not a positive number" }
}
set B [ot_um 20.0]
set row_h [ot_um 0.27]
# TAP-STATION-OBS (OWNER request 12-23, svc_lo t7: all 101 capacity-0 GRT edges lie inside these obstructions): OT_TAP_STATION_OBS
#   unset / "" / full  = the full-rectangle obstruction on M1..top below (default, byte-identical to the script before this switch)
#   cell+stack         = cell layers M1 / M2 keep exactly what they keep today; M3..top keep only the die via columns of the cell pins
#                        plus the layer spacing.  The die clock cell is 1.62 x 0.27 um (BUFx24 / CKINVDCx16); its two pins (A, Y) sit on the
#                        M1 bars at the two cell ends (x 0.018..0.036 and 1.584..1.602 um, either mirror), and the die reaches them through a
#                        0.162 x 0.180 um via column per pin (clock_free_bays COL_W x COL_H) up to the die clock layer.  A column is centred on
#                        its pin bar (0.027 um from the cell end) and centred in the row (0.135 um); it is grown by the layer spacing on every side
#                        (clock_bay_openings SPACING_HALO_NM: M3 36, M4-M7 72, M8-M9 40 nm; M10-M11 62 nm = stack13 FINE_W, its width = spacing).
#                        Windows of neighbouring cells / rows that touch are merged.  A rect that is not a whole number of 1.62 x 0.27 cell
#                        bodies keeps the full rectangle (no guess).  Why the full stack is blocked by default: the die drops that via column from
#                        its clock wire through every block layer to the cell pin, and the rectangle covers the column wherever the die later seats the cell.
set ot_stn full
if {[info exists ::env(OT_TAP_STATION_OBS)] && [string trim $::env(OT_TAP_STATION_OBS)] ne ""} {
  set ot_stn [string trim $::env(OT_TAP_STATION_OBS)]
  if {$ot_stn ni {full cell+stack}} { error "OT_DIE_BAYS: OT_TAP_STATION_OBS '$ot_stn' is not full or cell+stack" }
}
array set ot_halo_nm {3 36 4 72 5 72 6 72 7 72 8 40 9 40 10 62 11 62}
set ot_col_w [ot_um 0.162]; set ot_col_h [ot_um 0.18]; set ot_body_w [ot_um 1.62]; set ot_pin_cx [ot_um 0.027]
set ot_nstack 0
proc ot_merge_iv {ivs} {
  set out {}
  foreach iv [lsort -integer -index 0 $ivs] {
    if {[llength $out] && [lindex $iv 0] <= [lindex $out end 1]} {
      if {[lindex $iv 1] > [lindex $out end 1]} { lset out end 1 [lindex $iv 1] }
    } else { lappend out $iv }
  }
  return $out
}
# via-column windows of layer n inside the cell-body grid rect x0 y0 x1 y1 (dbu); {} rows use the whole rect (not a whole number of bodies)
proc ot_stack_rects {n x0 y0 x1 y1} {
  upvar #0 ot_halo_nm hn ot_col_w cw ot_col_h ch ot_body_w bw ot_pin_cx pcx row_h rh
  set h [ot_um [expr {$hn($n) / 1000.0}]]
  if {($x1 - $x0) % $bw != 0 || ($y1 - $y0) % $rh != 0 || $x1 <= $x0 || $y1 <= $y0} { return [list [list $x0 $y0 $x1 $y1]] }
  set xs {}
  for {set bx $x0} {$bx < $x1} {incr bx $bw} {
    foreach c [list [expr {$bx + $pcx}] [expr {$bx + $bw - $pcx}]] {
      set a [expr {max($x0, $c - $cw / 2 - $h)}]; set b [expr {min($x1, $c + $cw / 2 + $h)}]
      lappend xs [list $a $b]
    }
  }
  set ys {}
  for {set by $y0} {$by < $y1} {incr by $rh} {
    set c [expr {$by + $rh / 2}]
    lappend ys [list [expr {max($y0, $c - $ch / 2 - $h)}] [expr {min($y1, $c + $ch / 2 + $h)}]]
  }
  set out {}
  foreach xi [ot_merge_iv $xs] { foreach yi [ot_merge_iv $ys] { lappend out [list [lindex $xi 0] [lindex $yi 0] [lindex $xi 1] [lindex $yi 1]] } }
  return $out
}
# the obstruction of layer n over a reserved rect that is above the cell layers (M3..top bays, M2..top spots handled by the caller)
proc ot_station_obs {blk L n x0 y0 x1 y1} {
  upvar #0 ot_stn stn ot_nstack ns
  if {$stn eq "full" || $n < 3} { odb::dbObstruction_create $blk $L $x0 $y0 $x1 $y1; return }
  foreach r [ot_stack_rects $n $x0 $y0 $x1 $y1] { odb::dbObstruction_create $blk $L {*}$r; incr ns }
}
array unset ot_ob
array unset ot_taps
proc ot_add {x0 y0 x1 y1} {
  upvar #0 ot_ob ob B B
  for {set j [expr {$y0 / $B}]} {$j <= $y1 / $B} {incr j} {
    for {set i [expr {$x0 / $B}]} {$i <= $x1 / $B} {incr i} { lappend ob($i,$j) [list $x0 $y0 $x1 $y1] } } }
foreach inst [$blk getInsts] {
  if {![$inst isFixed]} continue
  set b [$inst getBBox]
  set master [$inst getMaster]
  set h [expr {[$master isBlock] ? [ot_um $ot_mh] : 0}]
  if {[string match TAPCELL_* [$master getName]]} {      ;# R34: always built; read only by the relay / die-spot reservation below (no other kit path reads it)
    set tap [list [$b xMin] [$b yMin] [$b xMax] [$b yMax] [$inst getName]]
    for {set j [expr {[$b yMin] / $row_h}]} {$j <= ([$b yMax] - 1) / $row_h} {incr j} {
      lappend ot_taps($j) $tap
    }
  }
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
# BAY-PIN 12-15 (KV-PC-STUCK, kv3_pc_v1__cl23f6a148: GRT-0183 "boxed in" on clk_t159, gcell capacity 0 / usage 300): an
# interior block pin (io.tcl "interior: die spine tap", M7) is an obstacle.  A bay's M1..top obstruction sat right on it and
# left its gcell no track to leave by.  Every pin shape that does not touch the die edge keeps DIE_BAYS_PIN_CLEAR_UM (default
# 1.0 um) of free space to every bay; edge pins are unchanged (the bays live in the core).  DIE_BAYS_PIN_CLEAR_UM=0 = old flow.
# POWER / GROUND terms are skipped: their pin shapes are PG straps, and PG metal above M2 is already an obstacle (above).
# The listed die rects below (DIE_BAYS_SPOTS die clock spots, DIE_BAYS_EXTRA relay rects) are fixed by the die, so they cannot
# move: one that overlaps an interior signal pin shape itself (a spot: any layer, its via column crosses them all; a relay:
# M1 / M2 only, the layers it blocks) is skipped and listed with reason pin:<name>, like a rect on a landing band.
set ot_pclr 1.0
set ot_pins {}          ;# {name layer x0 y0 x1 y1}: interior signal pin shapes (unpadded), for the listed die rects
if {[info exists ::env(DIE_BAYS_PIN_CLEAR_UM)] && [string trim $::env(DIE_BAYS_PIN_CLEAR_UM)] ne ""} {
  set ot_pclr [string trim $::env(DIE_BAYS_PIN_CLEAR_UM)]
  if {![string is double -strict $ot_pclr] || $ot_pclr < 0} { error "OT_DIE_BAYS: DIE_BAYS_PIN_CLEAR_UM '$ot_pclr' is not a number >= 0" }
}
set ot_npin 0
# PR #20 review r3 (six signed HEAD kits, 42 of 43 spot-on-pin hits on clk / clk_t* tap pins): the die's clock spot ON the kit's
# own die spine CLOCK tap pin (clock taps, early core taps, edge clocks: io.tcl "interior: die spine tap") is the die tree's
# intended landing, so a clock tap pin is never a spot conflict (it stays a bay obstacle).  Tap names come from the kit's io.tcl;
# a kit without io.tcl falls back to the clock tap names clk / clk_t<N> (source printed).  io.tcl also tags the reset IN pin
# (arst_n) and the start broadcast IN pin (start_i): a die CLOCK spot on those would short reset / start, so they stay conflicts.
set ot_tapn {}
set ot_tap_src "io.tcl"
set ot_io [file join [file dirname [info script]] io.tcl]
if {[file exists $ot_io]} {
  set f [open $ot_io r]
  while {[gets $f line] >= 0} {
    if {[string first "interior: die spine tap" $line] < 0} continue
    if {[regexp {\-pin_name \{?([^\s\}]+)\}?} $line -> n]} { dict set ot_tapn $n 1 }
  }
  close $f
} else {
  set ot_tap_src "name clk|clk_t<N> (no io.tcl)"
}
proc ot_is_tap {n} {
  upvar #0 ot_tapn t ot_tap_src s
  if {$n in {arst_n start_i}} { return 0 }
  if {$s eq "io.tcl"} { return [dict exists $t $n] }
  return [regexp {^clk(_t[0-9]+)?$} $n]
}
set ot_ntap 0
if {$ot_pclr > 0} {
  set ot_pc [ot_um $ot_pclr]
  set ot_da [$blk getDieArea]
  set ot_dx0 [$ot_da xMin]; set ot_dy0 [$ot_da yMin]; set ot_dx1 [$ot_da xMax]; set ot_dy1 [$ot_da yMax]
  foreach bt [$blk getBTerms] {
    if {[$bt getSigType] in {POWER GROUND}} continue
    foreach bp [$bt getBPins] {
      foreach bx [$bp getBoxes] {
        set a [$bx xMin]; set b [$bx yMin]; set c [$bx xMax]; set d [$bx yMax]
        if {$a <= $ot_dx0 || $b <= $ot_dy0 || $c >= $ot_dx1 || $d >= $ot_dy1} continue
        ot_add [expr {$a - $ot_pc}] [expr {$b - $ot_pc}] [expr {$c + $ot_pc}] [expr {$d + $ot_pc}]
        incr ot_npin
        if {[ot_is_tap [$bt getName]]} { incr ot_ntap; continue }
        set L [$bx getTechLayer]
        lappend ot_pins [list [$bt getName] [expr {$L eq "NULL" ? "-" : [$L getName]}] $a $b $c $d]
      }
    }
  }
}
puts "OT_DIE_BAYS_PIN_KEEPOUT interior_pin_shapes=$ot_npin clear_um=$ot_pclr die_tap_shapes=$ot_ntap (spot landings, from $ot_tap_src)"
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
# WINDOW-FILL 12-10 (DIE-S81-KV; DIE_BAYS_WINDOW_FILL=0 turns both additions off): die_bay_window_check tiles the type with 100 x 100 um windows from
# the type origin and wants a bay centre in every window that has free area.  (1) The 69.12 um lattice can step over the partial last row / column
# of windows: add ONE extra lattice row (column) in the middle of that strip when no regular row (column) has a bay in it.  (2) After the lattice,
# every window still without a bay gets the free site nearest to its centre (below).  Same bay size, same free-site test (ot_free): macro halo, taps,
# PG, landing bands, seats, earlier bays; a window with no free site is listed in die_bays_skipped.tsv (window_no_free_site), not hidden.
set ot_wf [expr {![info exists ::env(DIE_BAYS_WINDOW_FILL)] || [string trim $::env(DIE_BAYS_WINDOW_FILL)] ne "0"}]
set ot_die [$blk getDieArea]
set ot_win [ot_um 100.0]
set ot_pys {}
for {set py [expr {$cy0 + $PY / 2}]} {$py < $cy1} {incr py $PY} { lappend ot_pys $py }
set ot_sy0 [expr {([$ot_die yMax] / $ot_win) * $ot_win}]
if {$ot_wf && [$ot_die yMax] - $ot_sy0 > 0} {
  set ot_have 0
  foreach py $ot_pys { if {$py >= $ot_sy0 && $py + $H <= [$ot_die yMax]} { set ot_have 1 } }
  if {!$ot_have} { lappend ot_pys [expr {($ot_sy0 + [$ot_die yMax]) / 2}] }
}
set ot_pxs {}
for {set px [expr {$cx0 + $PX / 4}]} {$px + $W < $cx1} {incr px $PX} { lappend ot_pxs $px }
set ot_sx0 [expr {([$ot_die xMax] / $ot_win) * $ot_win}]
if {$ot_wf && [$ot_die xMax] - $ot_sx0 > 0} {
  set ot_have 0
  foreach px $ot_pxs { if {$px >= $ot_sx0 && $px + $W <= [$ot_die xMax]} { set ot_have 1 } }
  if {!$ot_have} { lappend ot_pxs [expr {($ot_sx0 + [$ot_die xMax]) / 2}] }
}
foreach py $ot_pys {
  set k [lsearch -integer -bisect $rows $py]
  if {$k < 0} { set k 0 }
  foreach px $ot_pxs {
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
set ot_wfill 0; set ot_wmiss 0
set ot_dx [$ot_die xMax]; set ot_dy [$ot_die yMax]
for {set wy 0} {$ot_wf && $wy < $ot_dy} {incr wy $ot_win} {
  for {set wx 0} {$wx < $ot_dx} {incr wx $ot_win} {
    set wx1 [expr {min($wx + $ot_win, $ot_dx)}]; set wy1 [expr {min($wy + $ot_win, $ot_dy)}]
    set have 0
    foreach b $bays { lassign $b bx0 by0 bx1 by1
      set cx [expr {($bx0 + $bx1) / 2}]; set cy [expr {($by0 + $by1) / 2}]
      if {$cx >= $wx && $cx < $wx1 && $cy >= $wy && $cy < $wy1} { set have 1; break } }
    if {$have} continue
    set wcx [expr {($wx + $wx1) / 2}]; set wcy [expr {($wy + $wy1) / 2}]
    set cands {}
    foreach ry $rows {
      if {$ry < $wy || $ry + $H > $wy1} continue
      set kk [lsearch -integer -exact $rows $ry]
      if {$kk + 2 >= $nrows || [lindex $rows [expr {$kk + 2}]] - $ry != [ot_um 0.54]} continue
      for {set x [expr {(($wx + $site - 1) / $site) * $site}]} {$x + $W <= $wx1 && $x + $W <= $cx1} {incr x [expr {$site * 5}]} {
        if {$x < $cx0} continue
        lappend cands [list [expr {abs($x + $W / 2 - $wcx) + abs($ry + $H / 2 - $wcy)}] $x $ry]
      }
    }
    set done 0
    foreach c [lsort -integer -index 0 $cands] {
      lassign $c d x0 y0
      if {[ot_free [expr {$x0 - $ot_halo}] $y0 [expr {$x0 + $W + $ot_halo}] [expr {$y0 + $H}]]} {
        lappend bays [list $x0 $y0 [expr {$x0 + $W}] [expr {$y0 + $H}]]
        ot_add [expr {$x0 - $ot_halo}] $y0 [expr {$x0 + $W + $ot_halo}] [expr {$y0 + $H}]
        incr ot_wfill; set done 1; break
      }
    }
    # a window the macros cover completely holds no bay by rule: only a window with candidate rows counts as missed
    if {!$done && [llength $cands]} { incr ot_wmiss; lappend skipped [list clock $wx $wy $wx1 $wy1 window_no_free_site] }
  }
}
puts "OT_DIE_BAYS_WINDOW_FILL added=$ot_wfill windows_without_free_site=$ot_wmiss"
set inset [ot_um 0.045]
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
      ot_station_obs $blk $L $n $x0 $y0 $x1 $y1
    }
  }
}
# die relay flop groups of this type (die plan; block coordinates): cells and M1 / M2 wires stay out; PG may cross
set relays {}
set ot_rin 0
set ot_tap_halos 0
# DIE_BAYS_EXTRA = die relay flop groups (cells + M1 / M2 stay out).  DIE_BAYS_SPOTS = die CLOCK cell spots: the die drops
# a via column through them, so cells AND signal wires on every block layer stay out (HEAD-FIX 12-08: given as relay
# rects, hd_tile af7d64cb7bea routed M3-M8 over 2451 of its 3756 spots and its check passed)
set dclk {}
foreach {ot_var ot_kind} {DIE_BAYS_EXTRA relay DIE_BAYS_SPOTS die_clock} {
if {[info exists ::env($ot_var)]} {
  if {![file exists $::env($ot_var)]} { error "OT_DIE_BAYS: $ot_var file $::env($ot_var) is missing" }
  set f [open $::env($ot_var) r]
  set ot_lineno 0
  while {[gets $f line] >= 0} {
    incr ot_lineno
    set ot_f [regexp -all -inline {\S+} $line]
    if {![llength $ot_f] || [string index [lindex $ot_f 0] 0] eq "#"} continue
    lassign $ot_f a b c d
    if {![string is double -strict $a] || ![string is double -strict $b] || ![string is double -strict $c] || ![string is double -strict $d]} {
      # only the first line may be a header; a spot is never dropped silently
      if {$ot_lineno == 1} continue
      error "OT_DIE_BAYS: $::env($ot_var) line $ot_lineno is not 'x0 y0 x1 y1': $line"
    }
    incr ot_rin
    set x0 [ot_um $a]; set y0 [ot_um $b]; set x1 [ot_um $c]; set y1 [ot_um $d]
    set why {}
    foreach q $ot_keep {
      lassign $q what ka kb kc kd
      if {$x0 - $ot_halo < $kc && $ka < $x1 + $ot_halo && $y0 < $kd && $kb < $y1} { set why $what; break }
    }
    if {$why eq {}} {
      foreach q $ot_pins {
        lassign $q pn pl ka kb kc kd
        if {$ot_kind eq "relay" && $pl ni {M1 M2}} continue
        if {$x0 < $kc && $ka < $x1 && $y0 < $kd && $kb < $y1} { set why pin:$pn; break }
      }
    }
    # a die clock spot on a pin is NOT carried as a die_clock row (the spot count then mismatches) and fails the stage below
    if {$why ne {}} { lappend skipped [list $ot_kind $x0 $y0 $x1 $y1 $why]; if {$ot_kind eq "die_clock" && ![string match pin:* $why]} { lappend dclk [list $x0 $y0 $x1 $y1] }; continue }
    # An abutting fixed tap spanning the relay row supplies its placement halo.
    # Keep the exact relay rectangle and its routing obstructions.
    set left [expr {$x0 - $ot_halo}]
    set right [expr {$x1 + $ot_halo}]
    set ot_hit {}          ;# a fixed tap under the rect itself: skip and list it (COORD ruling 12-08), the die re-seats it
    for {set j [expr {$y0 / $row_h}]} {$j <= ($y1 - 1) / $row_h} {incr j} {
      if {![info exists ot_taps($j)]} continue
      foreach tap $ot_taps($j) {
        lassign $tap tx0 ty0 tx1 ty1 tap_name
        if {$tx0 >= $right || $tx1 <= $left || $ty0 >= $y1 || $ty1 <= $y0} continue
        if {$tx0 < $x1 && $tx1 > $x0} {
          set ot_hit $tap_name
          continue
        }
        if {$ty0 > $y0 || $ty1 < $y1} continue
        if {$tx1 <= $x0 && $tx1 > $left} {
          set left $tx1
          incr ot_tap_halos
        }
        if {$tx0 >= $x1 && $tx0 < $right} {
          set right $tx0
          incr ot_tap_halos
        }
      }
    }
    if {$ot_hit ne {}} { lappend skipped [list $ot_kind $x0 $y0 $x1 $y1 tap:$ot_hit]; if {$ot_kind eq "die_clock"} { lappend dclk [list $x0 $y0 $x1 $y1] }; continue }
    odb::dbBlockage_create $blk $left $y0 $right $y1
    if {$ot_kind eq "relay"} {
      foreach n {1 2} { odb::dbObstruction_create $blk [$tech findLayer M$n] $x0 [expr {$y0 + $inset}] $x1 [expr {$y1 - $inset}] }
      lappend relays [list $x0 $y0 $x1 $y1]
    } else {
      odb::dbObstruction_create $blk [$tech findLayer M1] $x0 [expr {$y0 + $inset}] $x1 [expr {$y1 - $inset}]
      for {set n 2} {$n <= $ot_topn} {incr n} {
        set L [$tech findLayer M$n]
        if {$L ne "NULL"} { ot_station_obs $blk $L $n $x0 $y0 $x1 $y1 }
      }
      lappend dclk [list $x0 $y0 $x1 $y1]
    }
  }
  close $f
}
}
set f [open $::env(RESULTS_DIR)/die_bays.tsv w]
puts $f "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind"
foreach {kind list top} [list clock $bays $ot_topn relay $relays 2 die_clock $dclk $ot_topn] {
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
# PR #20 review: the die drops a via column through every listed die clock spot; one on an interior signal pin would short the
# pin's metal, and no kit readback sees block pin shapes.  Fail the stage LOUDLY (both tsv files are written first) so the die
# planner re-sites the spot or the plan moves the pin.
set ot_spin {}
foreach r $skipped { lassign $r kind x0 y0 x1 y1 why; if {$kind eq "die_clock" && [string match pin:* $why]} { lappend ot_spin [format "%s %.3f %.3f %.3f %.3f" $why [expr {double($x0) / $dbu}] [expr {double($y0) / $dbu}] [expr {double($x1) / $dbu}] [expr {double($y1) / $dbu}]] } }
if {[llength $ot_spin]} {
  puts "OT_DIE_BAYS_SPOT_ON_PIN FAIL [llength $ot_spin] die clock spot(s) on an interior signal pin: [join $ot_spin {; }]"
  error "OT_DIE_BAYS: [llength $ot_spin] die clock spot(s) on an interior signal pin (die_bays_skipped.tsv reason pin:*): re-site the spot in the die plan or move the pin"
}
puts "OT_DIE_BAYS_TAP_HALO clipped=$ot_tap_halos"
if {$ot_stn ne "full"} { puts "OT_DIE_BAYS_STATION_OBS mode=$ot_stn stack_obstructions=$ot_nstack" }
puts "OT_DIE_BAYS bays=[llength $bays] relay_rects=[llength $relays] relay_rects_skipped=$ot_rskip relay_input_rows=$ot_rin lattice_points_without_room=$missed top=M$ot_topn"
# DIE-BAYS-HALO record (kit side): how many bays stand within OT_REF (4.0 um, the COORD margin) of a fixed macro, listed in die_bays_halo.tsv with the gap
# (the die_keepout mark input).  A kit built at the default 2.0 um lists the bays a 4.0 um halo would have moved or lost; a kit built with the key lists none.
set ot_ref [ot_um 4.0]
set ot_near {}
foreach bay $bays {
  lassign $bay bx0 by0 bx1 by1
  foreach k $ot_keep {
    lassign $k what mx0 my0 mx1 my1
    if {![string match macro:* $what]} continue
    if {$bx1 > $mx0 - $ot_ref && $bx0 < $mx1 + $ot_ref && $by1 > $my0 - $ot_ref && $by0 < $my1 + $ot_ref} {
      set gx [expr {max($mx0 - $bx1, $bx0 - $mx1, 0)}]
      set gy [expr {max($my0 - $by1, $by0 - $my1, 0)}]
      lappend ot_near [list $bx0 $by0 $bx1 $by1 [expr {max($gx, $gy) / double($dbu)}] $what]
      break
    }
  }
}
set ot_hf [open $::env(RESULTS_DIR)/die_bays_halo.tsv w]
puts $ot_hf "x0\ty0\tx1\ty1\tgap_um\tmacro"
foreach n $ot_near { lassign $n a b c d g w; puts $ot_hf [format "%.3f\t%.3f\t%.3f\t%.3f\t%.3f\t%s" [expr {$a / double($dbu)}] [expr {$b / double($dbu)}] [expr {$c / double($dbu)}] [expr {$d / double($dbu)}] $g $w] }
close $ot_hf
puts "OT_DIE_BAYS_HALO macro_halo_um=$ot_mh bays=[llength $bays] bays_within_4um_of_macro=[llength $ot_near]"
