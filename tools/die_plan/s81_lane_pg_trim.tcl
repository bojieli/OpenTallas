# S81-DISPATCH (proven on leaf t42: 11 router markers -> 0, short scan 0, PG PASS): pull the die-PDN M5 stripe ends 0.6 um back from the
# faces of the ot_dsrom_su_hcpost_lane_pr lanes before routing, so their top-face M5 pins have an exit.  Idempotent.
proc s81d_lane_pg_trim {} {
set blk [ord::get_db_block]; set u [$blk getDbUnitsPerMicron]
  set gap [expr {int(0.6*$u)}]; set near [expr {int(0.6*$u)}]; set tol [expr {int(0.02*$u)}]
  set faces {}
  foreach i [$blk getInsts] {
    if {![string match *hcpost_lane* [[$i getMaster] getName]]} continue
    set b [$i getBBox]; lappend faces [list [$b xMin] [$b xMax] [$b yMin] [$b yMax]]
  }
  set ncut 0; set nvia 0
  foreach pg {VSS VDD} {
    foreach sw [[$blk findNet $pg] getSWires] {
      set cuts {}; set vias {}
      foreach sb [$sw getWires] {
        if {[$sb isVia]} { lappend vias $sb; continue }
        if {[[$sb getTechLayer] getName] ne "M5"} continue
        set x1 [$sb xMin]; set x2 [$sb xMax]; set y1 [$sb yMin]; set y2 [$sb yMax]
        foreach f $faces {
          lassign $f ix1 ix2 iy1 iy2
          if {$x2 <= $ix1 || $x1 >= $ix2} continue
          if {$y1 >= $iy2 - $tol && $y1 < $iy2 + $near} { lappend cuts [list $sb $x1 [expr {$iy2+$gap}] $x2 $y2 $x1 $y1 $x2 [expr {$iy2+$gap}]]; break }
          if {$y2 <= $iy1 + $tol && $y2 > $iy1 - $near} { lappend cuts [list $sb $x1 $y1 $x2 [expr {$iy1-$gap}] $x1 [expr {$iy1-$gap}] $x2 $y2]; break }
        }
      }
      set dead {}
      foreach c $cuts { lassign $c sb nx1 ny1 nx2 ny2 zx1 zy1 zx2 zy2; lappend dead [list $zx1 $zy1 $zx2 $zy2] }
      foreach v $vias {
        set cx [expr {([$v xMin]+[$v xMax])/2}]; set cy [expr {([$v yMin]+[$v yMax])/2}]
        # Only the center matters. Technology vias have no block-via handle.
        foreach z $dead {
          lassign $z zx1 zy1 zx2 zy2
          if {$cx >= $zx1 && $cx <= $zx2 && $cy >= $zy1 && $cy <= $zy2} { odb::dbSBox_destroy $v; incr nvia; break }
        }
      }
      foreach c $cuts {
        lassign $c sb nx1 ny1 nx2 ny2
        set lay [$sb getTechLayer]
        odb::dbSBox_destroy $sb
        if {$ny2 > $ny1} { odb::dbSBox_create $sw $lay $nx1 $ny1 $nx2 $ny2 "STRIPE" }
        incr ncut
      }
    }
  }
  puts "S81D lane faces [llength $faces] M5 PG ends pulled back $ncut vias removed $nvia"
}
s81d_lane_pg_trim
