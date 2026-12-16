# ndr_column_spread.tcl (PV-CONG 12-05; generic form of the CODEX-Y v7e hand ECO): before global route, spread NDR clock
# repeaters that stack in one GCell column (GRT-0229: FastRoute weighs each NDR clock net ~ 100x past the column's
# capacity and aborts in the clock-only phase).  A "pair" is a 2-pin CLOCK NDR net whose driver and load instance sit in
# the same column (|dx| < col) with a vertical run; columns holding more than OT_NDRCOL_MAX (2) such pairs whose y spans
# overlap have the extra pairs shifted by whole steps to other columns.
# Placement of those buffers only; check_placement must pass.  Opt-out OT_NDRCOL=0.
# Modes (OT_NDRCOL_MODE):
#   free      (default, the 12-05 form) shift +x only, up to OT_NDRCOL_STEPS (16) steps of 0.864 um, only onto sites free of
#             every other instance and macro halo.  A packed column keeps its pairs (reported as "left stacked").
#   legalize  (KV-PV2NE 12-15: kv3_pv_v2ne 4_cts had 294 stacked BUFx24 pairs in the one column at the east halo edge of the
#             kv3_pv_pair macros, all inside a packed buffer pile, so free mode shifted 46 and left 295): shift +x or -x
#             (nearest first) up to OT_NDRCOL_STEPS (64) steps of one gcell-or-more site multiple, onto any target whose
#             cell box stays inside the core and off every block-master halo and placement blockage; overlaps with standard
#             cells are then removed by detailed_placement (OT_NDRCOL_DPL_ARGS, default -use_diamond_legalizer) with the shifted
#             buffers held FIRM (so the legalizer moves the other cells, not the spread back into the pile), before check_placement.
#             Shifted buffers never overlap each other or a FIRM / FIXED cell.  FIXED / FIRM cells are never moved (only PLACED pairs are candidates).
# Opt-in: no generator sources this file.  Status 12-05: dry run on the kv3_pv_v7e c2100k 4_cts.odb (47 pairs, 16 shifted,
# 0 left stacked, check_placement passed); NOT yet global-routed.
namespace eval ot_ndrcol {
  proc env {k d} { return [expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d}] }
  proc run {} {
    if {[info exists ::env(OT_NDRCOL)] && $::env(OT_NDRCOL) eq "0"} return
    set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
    set mode [env OT_NDRCOL_MODE free]
    if {$mode ni {free legalize}} { error "OT_NDRCOL_MODE $mode: expected free or legalize" }
    set col [expr {int(0.570 * $dbu)}]
    set step [expr {int(0.864 * $dbu)}]
    set kmax [env OT_NDRCOL_STEPS [expr {$mode eq "legalize" ? 64 : 16}]]
    if {$mode eq "legalize"} {
      # smallest whole-site multiple >= one gcell column, so every step lands in another column
      set site 0
      foreach row [$blk getRows] { set site [[$row getSite] getWidth]; break }
      if {$site <= 0} { error "OT_NDRCOL legalize: no placement rows" }
      set step [expr {int(ceil(double($col) / $site)) * $site}]
    }
    set cap [env OT_NDRCOL_MAX 2]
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
    # occupancy by 10 um bins: free mode = everything placed (block masters with a 2.16 um halo); legalize mode = block
    # masters (+ halo) and placement blockages only (standard-cell overlaps are left to detailed_placement)
    array set occ {}
    set h [expr {int(2.16 * $dbu)}]
    set obs {}
    foreach i [$blk getInsts] {
      set m [$i getMaster]
      # legalize mode: block masters, and every instance detailed_placement will not move (FIRM / LOCKED / FIXED / COVER)
      if {$mode eq "legalize" && ![$m isBlock] && [$i getPlacementStatus] in {PLACED UNPLACED NONE SUGGESTED}} continue
      set bb [$i getBBox]; set hh [expr {[$m isBlock] ? $h : 0}]
      lappend obs [list [expr {[$bb xMin] - $hh}] [expr {[$bb yMin] - $hh}] [expr {[$bb xMax] + $hh}] [expr {[$bb yMax] + $hh}] [$i getName]]
    }
    if {$mode eq "legalize"} {
      foreach bk [$blk getBlockages] {
        set bb [$bk getBBox]
        lappend obs [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax] "blockage"]
      }
    }
    foreach o $obs {
      lassign $o x0 y0 x1 y1
      for {set ix [expr {$x0 / $bin}]} {$ix <= $x1 / $bin} {incr ix} {
        for {set iy [expr {$y0 / $bin}]} {$iy <= $y1 / $bin} {incr iy} { lappend occ($ix,$iy) $o }
      }
    }
    set core [$blk getCoreArea]; set xmin [$core xMin]; set xmax [$core xMax]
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
    set dirs [expr {$mode eq "legalize" ? {1 -1} : {1}}]
    array set load {}; set moved 0; set stuck 0; set movers {}
    foreach p [lsort -integer -index 1 [lsort -integer -index 0 $pairs]] {
      lassign $p c lo hi a b nn
      set done 0
      for {set k 0} {$k <= $kmax && !$done} {incr k} {
        foreach dir [expr {$k == 0 ? {1} : $dirs}] {
          set dx [expr {$dir * $k * $step}]
          set nc [expr {([lindex [$a getLocation] 0] + $dx) / $col}]
          set n 0
          if {[info exists load($nc)]} { foreach s $load($nc) { lassign $s l hh; if {$lo < $hh && $l < $hi} { incr n } } }
          if {$n >= $cap} continue
          if {$k > 0} {
            set ok 1; set new {}
            foreach i [list $a $b] {
              lassign [$i getLocation] x y; set bb [$i getBBox]
              set w [expr {[$bb xMax] - [$bb xMin]}]; set ih [expr {[$bb yMax] - [$bb yMin]}]
              set nx [expr {$x + $dx}]
              if {$nx < $xmin || $nx + $w > $xmax || ![{*}$free occ $bin $nx $y [expr {$nx + $w}] [expr {$y + $ih}] [$i getName]]} { set ok 0; break }
              lappend new [list $i $nx $y $w $ih]
            }
            if {!$ok} continue
            foreach q $new {
              lassign $q i nx y w ih
              $i setLocation $nx $y
              lappend movers [$i getName]
              # both modes: a shifted buffer is an obstacle to the next one (legalize mode pins them FIRM for detailed_placement)
              for {set ix [expr {$nx / $bin}]} {$ix <= ($nx + $w) / $bin} {incr ix} {
                for {set iy [expr {$y / $bin}]} {$iy <= ($y + $ih) / $bin} {incr iy} { lappend occ($ix,$iy) [list $nx $y [expr {$nx + $w}] [expr {$y + $ih}] [$i getName]] }
              }
            }
            incr moved
          }
          lappend load($nc) [list $lo $hi]; set done 1
          break
        }
      }
      if {!$done} { incr stuck }
    }
    puts "OT_NDRCOL ($mode): [llength $pairs] same-column NDR clock pairs, $moved pairs shifted, $stuck left stacked (cap $cap per column, step [expr {double($step) / $dbu}] um, $kmax steps)"
    if {$moved && $mode eq "legalize"} {
      set dargs [env OT_NDRCOL_DPL_ARGS "-use_diamond_legalizer"]
      puts "OT_NDRCOL detailed_placement $dargs ([llength $movers] buffers moved, held FIRM while the other cells legalize)"
      set held {}
      foreach nm $movers { set i [$blk findInst $nm]; if {$i ne "NULL"} { $i setPlacementStatus FIRM; lappend held $i } }
      set rc [catch {detailed_placement {*}$dargs} err]
      foreach i $held { $i setPlacementStatus PLACED }
      if {$rc} { error "OT_NDRCOL detailed_placement failed: $err" }
    }
    if {$moved} { check_placement }
  }
}
ot_ndrcol::run
