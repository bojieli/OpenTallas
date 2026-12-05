# ndr_column_spread.tcl (PV-CONG 12-05; generic form of the CODEX-Y v7e hand ECO): before global route, spread NDR clock
# repeaters that stack in one GCell column (GRT-0229: FastRoute weighs each NDR clock net ~ 100x past the column's
# capacity and aborts in the clock-only phase).  A "pair" is a 2-pin CLOCK NDR net whose driver and load instance sit in
# the same column (|dx| < col) with a vertical run; columns holding more than OT_NDRCOL_MAX (2) such pairs whose y spans
# overlap have the extra pairs shifted +x by whole columns to sites free of every other instance and macro halo.
# Placement of those buffers only; check_placement must pass.  Opt-out OT_NDRCOL=0.
# Opt-in: no generator sources this file.  Status 12-05: dry run on the kv3_pv_v7e c2100k 4_cts.odb (47 pairs, 16 shifted,
# 0 left stacked, check_placement passed); NOT yet global-routed.
namespace eval ot_ndrcol {
  proc run {} {
    if {[info exists ::env(OT_NDRCOL)] && $::env(OT_NDRCOL) eq "0"} return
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
}
ot_ndrcol::run
