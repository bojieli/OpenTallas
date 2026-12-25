# ndr_column_spread.tcl (PV-CONG 12-05; generic form of the CODEX-Y v7e hand ECO): before global route, spread NDR clock
# repeaters that stack in one GCell column (GRT-0229: FastRoute weighs each NDR clock net ~ 100x past the column's
# capacity and aborts in the clock-only phase).  A "pair" is a 2-pin CLOCK NDR net whose driver and load instance sit in
# the same column (|dx| < col) with a vertical run; columns holding more than OT_NDRCOL_MAX (2) such pairs whose y spans
# overlap have the extra pairs shifted +x by whole columns to sites free of every other instance and macro halo.
# Placement of those buffers only; check_placement must pass.  Opt-out OT_NDRCOL=0.
# Opt-in: no generator sources this file.  Status 12-05: dry run on the kv3_pv_v7e c2100k 4_cts.odb (47 pairs, 16 shifted,
# 0 left stacked, check_placement passed); NOT yet global-routed.
# Modes (OT_NDRCOL_MODE; KV-PV2NE 12-15):
#   free      (default) the 12-05 body, unchanged: +x only, 16 steps of 0.864 um, only onto sites free of every instance and
#             macro halo; a packed column keeps its pairs ("left stacked").
#   legalize  kv3_pv_v2ne 4_cts: 294 stacked BUFx24 pairs in the one column at the east halo edge of the kv3_pv_pair macros,
#             inside a packed buffer pile (free mode: 46 shifted, 295 left stacked; GRT-0229 3647 > 3400).  Pairs shift +x or
#             -x (nearest first) by whole steps of the smallest site multiple >= one gcell, up to OT_NDRCOL_STEPS (64), onto a
#             target whose cell box lies inside one placement row segment of the kit (macro halos are the kit's own row cuts,
#             not a guessed width) and off every block master, placement blockage, FIRM / LOCKED / FIXED cell and earlier
#             shifted buffer.  Standard-cell overlaps are then removed by
#               detailed_placement -use_diamond_legalizer -max_displacement {OT_NDRCOL_DPL_DISP}   (default {30 10} um)
#             with the global padding set explicitly from CELL_PAD_IN_SITES_DETAIL_PLACEMENT (0 when unset) and the shifted
#             buffers held FIRM, so the legalizer moves the other cells, never the spread back into the pile.  The number of
#             moved cells and the largest displacement are reported.  The same-column pairs are then counted again on the
#             legalized placement: any column whose overlapping pairs exceed the cap is an error (it re-stacked), and
#             check_placement must pass.
namespace eval ot_ndrcol {
  # free mode: the 12-05 body, unchanged (the OT_NDRCOL=0 opt-out moved to proc run)
  proc run_free {} {
    set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
    set col [expr {int(0.570 * $dbu)}]
    set step [expr {int(0.864 * $dbu)}]
    set cap [expr {[info exists ::env(OT_NDRCOL_MAX)] ? $::env(OT_NDRCOL_MAX) : 2}]
    set minrun [expr {int(5.0 * $dbu)}]
    set bin [expr {int(10.0 * $dbu)}]
    set pairs {}; array set used {}
    foreach net [$blk getNets] {
      set r [$net getNonDefaultRule]
      if {$r eq "NULL" || $r eq "" || [$net getSigType] ne "CLOCK"} continue
      if {[llength [$net getBTerms]]} continue
      set its [$net getITerms]
      if {[llength $its] != 2} continue
      set a [[lindex $its 0] getInst]; set b [[lindex $its 1] getInst]
      if {[$a getPlacementStatus] ne "PLACED" || [$b getPlacementStatus] ne "PLACED"} continue
      if {[$a getMaster] ne "NULL" && ([[$a getMaster] isBlock] || [[$b getMaster] isBlock])} continue
      lassign [$a getLocation] ax ay; lassign [$b getLocation] bx by
      if {abs($ax - $bx) >= $col || abs($ay - $by) < $minrun} continue
      if {[info exists used([$a getName])] || [info exists used([$b getName])]} continue
      set used([$a getName]) 1; set used([$b getName]) 1
      lappend pairs [list [expr {$ax / $col}] [expr {min($ay,$by)}] [expr {max($ay,$by)}] $a $b [$net getName]]
    }
    # occupancy of everything placed, by 10 um bins
    array set occ {}
    set boxes {}
    foreach i [$blk getInsts] {
      set bb [$i getBBox]; set m [$i getMaster]; set h 0
      if {[$m isBlock]} { set h [expr {int(2.16 * $dbu)}] }
      set x0 [expr {[$bb xMin] - $h}]; set y0 [expr {[$bb yMin] - $h}]; set x1 [expr {[$bb xMax] + $h}]; set y1 [expr {[$bb yMax] + $h}]
      for {set ix [expr {$x0 / $bin}]} {$ix <= $x1 / $bin} {incr ix} {
        for {set iy [expr {$y0 / $bin}]} {$iy <= $y1 / $bin} {incr iy} { lappend occ($ix,$iy) [list $x0 $y0 $x1 $y1 [$i getName]] }
      }
    }
    set core [$blk getCoreArea]; set xmax [$core xMax]
    set free [list apply {{occName bin x0 y0 x1 y1 self} {
      upvar 1 $occName occ
      for {set ix [expr {$x0 / $bin}]} {$ix <= $x1 / $bin} {incr ix} {
        for {set iy [expr {$y0 / $bin}]} {$iy <= $y1 / $bin} {incr iy} {
          if {![info exists occ($ix,$iy)]} continue
          foreach o $occ($ix,$iy) {
            lassign $o a b c d n
            if {$n ne $self && $x0 < $c && $a < $x1 && $y0 < $d && $b < $y1} { return 0 }
          }
        }
      }
      return 1
    }}]
    array set load {}; set moved 0; set stuck 0
    foreach p [lsort -integer -index 1 [lsort -integer -index 0 $pairs]] {
      lassign $p c lo hi a b nn
      set done 0
      for {set k 0} {$k < 16 && !$done} {incr k} {
        set nc [expr {$c + ($k * $step) / $col}]
        set n 0
        if {[info exists load($nc)]} { foreach s $load($nc) { lassign $s l h; if {$lo < $h && $l < $hi} { incr n } } }
        if {$n >= $cap} continue
        if {$k > 0} {
          set ok 1; set new {}
          foreach i [list $a $b] {
            lassign [$i getLocation] x y; set bb [$i getBBox]
            set w [expr {[$bb xMax] - [$bb xMin]}]; set hh [expr {[$bb yMax] - [$bb yMin]}]
            set nx [expr {$x + $k * $step}]
            if {$nx + $w > $xmax || ![{*}$free occ $bin $nx $y [expr {$nx + $w}] [expr {$y + $hh}] [$i getName]]} { set ok 0; break }
            lappend new [list $i $nx $y $w $hh]
          }
          if {!$ok} continue
          foreach q $new {
            lassign $q i nx y w hh
            $i setLocation $nx $y
            for {set ix [expr {$nx / $bin}]} {$ix <= ($nx + $w) / $bin} {incr ix} {
              for {set iy [expr {$y / $bin}]} {$iy <= ($y + $hh) / $bin} {incr iy} { lappend occ($ix,$iy) [list $nx $y [expr {$nx + $w}] [expr {$y + $hh}] [$i getName]] }
            }
          }
          incr moved
        }
        lappend load($nc) [list $lo $hi]; set done 1
      }
      if {!$done} { incr stuck }
    }
    puts "OT_NDRCOL: [llength $pairs] same-column NDR clock pairs, $moved pairs shifted, $stuck left stacked (cap $cap per column)"
    if {$moved} { check_placement }
  }

  proc envv {k d} { if {[info exists ::env($k)] && $::env($k) ne ""} { return $::env($k) }; return $d }
  # same-column NDR 2-pin clock pairs of the current placement -> list {col lo hi a b net} (PLACED std-cell driver and load).
  # dedupe 1 = each cell in at most one pair (the move list); 0 = every pair (the count)
  proc pairs {blk col minrun {dedupe 1}} {
    set out {}; array set used {}
    foreach net [$blk getNets] {
      set r [$net getNonDefaultRule]
      if {$r eq "NULL" || $r eq "" || [$net getSigType] ne "CLOCK"} continue
      if {[llength [$net getBTerms]]} continue
      set its [$net getITerms]
      if {[llength $its] != 2} continue
      set a [[lindex $its 0] getInst]; set b [[lindex $its 1] getInst]
      if {[$a getPlacementStatus] ne "PLACED" || [$b getPlacementStatus] ne "PLACED"} continue
      if {[[$a getMaster] isBlock] || [[$b getMaster] isBlock]} continue
      lassign [$a getLocation] ax ay; lassign [$b getLocation] bx by
      if {abs($ax - $bx) >= $col || abs($ay - $by) < $minrun} continue
      if {$dedupe} {
        if {[info exists used([$a getName])] || [info exists used([$b getName])]} continue
        set used([$a getName]) 1; set used([$b getName]) 1
      }
      lappend out [list [expr {$ax / $col}] [expr {min($ay,$by)}] [expr {max($ay,$by)}] $a $b [$net getName]]
    }
    return $out
  }
  # peak number of pairs whose y spans overlap (open intervals), per column -> dict col peak
  proc peaks {ps} {
    array set ev {}
    foreach p $ps { lassign $p c lo hi; lappend ev($c) [list $lo 1] [list $hi -1] }
    set out [dict create]
    foreach c [array names ev] {
      set cur 0; set pk 0
      foreach e [lsort -integer -index 0 [lsort -integer -index 1 $ev($c)]] { incr cur [lindex $e 1]; if {$cur > $pk} { set pk $cur } }
      dict set out $c $pk
    }
    return $out
  }
  proc occ_add {occName bin o} {
    upvar 1 $occName occ
    lassign $o x0 y0 x1 y1
    for {set ix [expr {$x0 / $bin}]} {$ix <= $x1 / $bin} {incr ix} {
      for {set iy [expr {$y0 / $bin}]} {$iy <= $y1 / $bin} {incr iy} { lappend occ($ix,$iy) $o }
    }
  }
  # a target box is legal for a shift when it lies inside one row segment starting at its y and overlaps no obstacle
  proc target_ok {occName rsegName bin x0 y0 x1 y1} {
    upvar 1 $occName occ $rsegName rseg
    if {![info exists rseg($y0)]} { return 0 }
    set in 0
    foreach s $rseg($y0) { lassign $s a b; if {$x0 >= $a && $x1 <= $b} { set in 1; break } }
    if {!$in} { return 0 }
    for {set ix [expr {$x0 / $bin}]} {$ix <= $x1 / $bin} {incr ix} {
      for {set iy [expr {$y0 / $bin}]} {$iy <= $y1 / $bin} {incr iy} {
        if {![info exists occ($ix,$iy)]} continue
        foreach o $occ($ix,$iy) { lassign $o a b c d; if {$x0 < $c && $a < $x1 && $y0 < $d && $b < $y1} { return 0 } }
      }
    }
    return 1
  }
  proc run_legalize {} {
    set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
    set col [expr {int(0.570 * $dbu)}]
    set site 0
    array set rseg {}
    foreach row [$blk getRows] {
      set bb [$row getBBox]
      if {!$site} { set site [[$row getSite] getWidth] }
      lappend rseg([$bb yMin]) [list [$bb xMin] [$bb xMax]]
    }
    if {$site <= 0} { error "OT_NDRCOL legalize: no placement rows" }
    set step [expr {int(ceil(double($col) / $site)) * $site}]
    set kmax [envv OT_NDRCOL_STEPS 64]
    set cap [envv OT_NDRCOL_MAX 2]
    set minrun [expr {int(5.0 * $dbu)}]
    set bin [expr {int(10.0 * $dbu)}]
    set pk0 0; dict for {c v} [peaks [pairs $blk $col $minrun 0]] { if {$v > $pk0} { set pk0 $v } }
    set pad [envv CELL_PAD_IN_SITES_DETAIL_PLACEMENT 0]
    set disp [envv OT_NDRCOL_DPL_DISP "30 10"]
    set npass [envv OT_NDRCOL_PASSES 4]
    set held {}; set bad {}; array set isheld {}
    array set at {}
    foreach i [$blk getInsts] { if {[$i getPlacementStatus] eq "PLACED"} { set at($i) [$i getLocation] } }
    for {set pass 1} {$pass <= $npass} {incr pass} {
      # move list: each cell in at most one pair; every other same-column pair (a cell shared with a mover, or a buffer the
      # last legalization re-stacked) is pre-loaded into its column so the cap counts it
      set ps [pairs $blk $col $minrun]
      array unset inmove; array set inmove {}
      foreach p $ps { set inmove([lindex $p 5]) 1 }
      array unset load; array set load {}
      foreach p [pairs $blk $col $minrun 0] { if {![info exists inmove([lindex $p 5])]} { lappend load([lindex $p 0]) [lrange $p 1 2] } }
      # obstacles: block masters, placement blockages, every cell detailed_placement will not move, every buffer already shifted
      array unset occ; array set occ {}
      foreach i [$blk getInsts] {
        if {![[$i getMaster] isBlock] && [$i getPlacementStatus] in {PLACED UNPLACED NONE SUGGESTED} && ![info exists isheld($i)]} continue
        set bb [$i getBBox]
        occ_add occ $bin [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax] [$i getName]]
      }
      foreach bk [$blk getBlockages] { set bb [$bk getBBox]; occ_add occ $bin [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax] blockage] }
      set moved 0; set stuck 0
      foreach p [lsort -integer -index 1 [lsort -integer -index 0 $ps]] {
        lassign $p c lo hi a b nn
        set done 0
        for {set k 0} {$k <= $kmax && !$done} {incr k} {
          foreach dir [expr {$k == 0 ? {1} : {1 -1}}] {
            set dx [expr {$dir * $k * $step}]
            set nc [expr {([lindex [$a getLocation] 0] + $dx) / $col}]
            set n 0
            if {[info exists load($nc)]} { foreach s $load($nc) { lassign $s l h; if {$lo < $h && $l < $hi} { incr n } } }
            # a pair with one cell already shifted (its other net's pair) moves only its free cell: the net leaves the column
            set mv {}
            foreach i [list $a $b] { if {![info exists isheld($i)]} { lappend mv $i } }
            # both already shifted (two earlier pairs landed in line): from pass 2 the load cell moves alone
            if {![llength $mv] && $pass > 1} { set mv [list $b] }
            set solo [expr {[llength $mv] == 1}]
            if {$n >= $cap && !$solo} continue
            if {$k > 0} {
              if {![llength $mv]} continue
              set new {}
              foreach i $mv {
                lassign [$i getLocation] x y; set bb [$i getBBox]
                set w [expr {[$bb xMax] - [$bb xMin]}]; set ih [expr {[$bb yMax] - [$bb yMin]}]
                set nx [expr {$x + $dx}]
                if {![target_ok occ rseg $bin $nx $y [expr {$nx + $w}] [expr {$y + $ih}]]} { set new {}; break }
                lappend new [list $i $nx $y $w $ih]
              }
              if {![llength $new]} continue
              foreach q $new {
                lassign $q i nx y w ih
                $i setLocation $nx $y
                lappend held $i; set isheld($i) 1
                occ_add occ $bin [list $nx $y [expr {$nx + $w}] [expr {$y + $ih}] [$i getName]]
              }
              incr moved
              if {$solo} { set done 1; break }
            } elseif {$n >= $cap} {
              continue
            }
            lappend load($nc) [list $lo $hi]; set done 1
            break
          }
        }
        if {!$done} { incr stuck }
      }
      puts "OT_NDRCOL (legalize) pass $pass: [llength $ps] same-column NDR clock pairs (peak overlap $pk0), $moved pairs shifted, $stuck left stacked (cap $cap per column, step [expr {double($step) / $dbu}] um, $kmax steps)"
      if {!$moved} break
      set_placement_padding -global -left $pad -right $pad
      foreach i $held { $i setPlacementStatus FIRM }
      puts "OT_NDRCOL detailed_placement -use_diamond_legalizer -max_displacement {$disp} padding $pad ([llength $held] shifted buffers held FIRM)"
      set rc [catch {detailed_placement -use_diamond_legalizer -max_displacement $disp} err]
      foreach i $held { $i setPlacementStatus PLACED }
      if {$rc} { error "OT_NDRCOL detailed_placement failed: $err" }
      set pk0 0; set bad {}
      dict for {c v} [peaks [pairs $blk $col $minrun 0]] { if {$v > $pk0} { set pk0 $v }; if {$v > $cap} { lappend bad "$c:$v" } }
      puts "OT_NDRCOL re-count after pass $pass: peak overlap $pk0 (cap $cap), columns over cap [llength $bad]"
      if {![llength $bad]} break
    }
    if {![llength $held]} return
    set nmv 0; set dmax 0
    foreach i [array names at] {
      lassign $at($i) x0 y0; lassign [$i getLocation] x1 y1
      if {$x0 != $x1 || $y0 != $y1} { incr nmv; set d [expr {abs($x1 - $x0) + abs($y1 - $y0)}]; if {$d > $dmax} { set dmax $d } }
    }
    puts [format "OT_NDRCOL legalized: %d cells moved (%d shifted buffers included), max displacement %.3f um; same-column NDR pairs: peak overlap %d (cap %d), columns over cap %d" \
      $nmv [llength $held] [expr {double($dmax) / $dbu}] $pk0 $cap [llength $bad]]
    if {[llength $bad]} { error "OT_NDRCOL re-count after detailed_placement: columns over cap $cap (col:peak): [lrange $bad 0 9]" }
    check_placement
  }
  proc run {} {
    if {[info exists ::env(OT_NDRCOL)] && $::env(OT_NDRCOL) eq "0"} return
    set mode [envv OT_NDRCOL_MODE free]
    if {$mode eq "free"} { run_free } elseif {$mode eq "legalize"} { run_legalize } else { error "OT_NDRCOL_MODE $mode: expected free or legalize" }
  }
}
ot_ndrcol::run
