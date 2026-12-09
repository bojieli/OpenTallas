# KV-DISPATCH 12-07: pull M5 PG stripes back from the north/south faces of kv_cland *_ns landing macros so their M5 pins can
# escape (hg stack14 example: 18 M5 shorts in one pin row 96 nm below the stripe start).  Rails stay fed by the neighbour stripes.
# env OT_CLAND_PB_MATCH = glob on instance names (default: every kv_cland _ns macro)
set blk [ord::get_db_block]; set u [$blk getDbUnitsPerMicron]
set pb_near [expr {int(0.5*$u)}]; set pb_len [expr {int(0.85*$u)}]
set pb_match [expr {[info exists ::env(OT_CLAND_PB_MATCH)] ? $::env(OT_CLAND_PB_MATCH) : "*"}]
set pb_m {}
foreach i [$blk getInsts] {
  if {![[$i getMaster] isBlock] || ![string match "kv_cland_*_ns_*" [[$i getMaster] getName]] || ![string match $pb_match [$i getName]]} continue
  set b [$i getBBox]; lappend pb_m [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
}
set pb_cut 0; set pb_via 0
foreach nn {VDD VSS} {
  set net [$blk findNet $nn]; if {$net eq "NULL"} continue
  foreach sw [$net getSWires] {
    set boxes [$sw getWires]; set trims {}; set vias {}
    foreach s $boxes {
      if {[$s isVia]} continue
      if {[[$s getTechLayer] getName] ne "M5"} continue
      set x0 [$s xMin]; set y0 [$s yMin]; set x1 [$s xMax]; set y1 [$s yMax]
      if {$y1 - $y0 <= $x1 - $x0} continue
      foreach m $pb_m {
        lassign $m mx0 my0 mx1 my1
        if {$x1 <= $mx0 || $x0 >= $mx1} continue
        if {$y0 >= $my1 && $y0 < $my1 + $pb_near && $y1 > $my1 + $pb_len} { lappend trims [list $s $x0 [expr {$my1 + $pb_len}] $x1 $y1 $y0 [expr {$my1 + $pb_len}]]; break }
        if {$y1 <= $my0 && $y1 > $my0 - $pb_near && $y0 < $my0 - $pb_len} { lappend trims [list $s $x0 $y0 $x1 [expr {$my0 - $pb_len}] [expr {$my0 - $pb_len}] $y1]; break }
      }
    }
    if {![llength $trims]} continue
    foreach s $boxes {
      if {![$s isVia]} continue
      set cx [expr {([$s xMin] + [$s xMax]) / 2}]; set cy [expr {([$s yMin] + [$s yMax]) / 2}]
      set ly {}
      foreach vb [list [$s getTechVia] [$s getBlockVia]] { if {$vb ne "NULL" && $vb ne ""} { set ly [list [[$vb getBottomLayer] getName] [[$vb getTopLayer] getName]]; break } }
      if {[lsearch -exact $ly M5] < 0} continue
      foreach t $trims {
        lassign $t b x0 ny0 x1 ny1 gy0 gy1
        if {$cx >= $x0 && $cx <= $x1 && $cy >= $gy0 - int(0.2*$u) && $cy <= $gy1} { lappend vias $s; break }
      }
    }
    foreach v $vias { odb::dbSBox_destroy $v; incr pb_via }
    foreach t $trims {
      lassign $t s x0 ny0 x1 ny1
      set lay [$s getTechLayer]
      odb::dbSBox_create $sw $lay $x0 $ny0 $x1 $ny1 "STRIPE"
      odb::dbSBox_destroy $s; incr pb_cut
    }
  }
}
puts "OT_CLAND_PULLBACK macros [llength $pb_m] (match $pb_match): M5 stripe ends trimmed $pb_cut, vias removed $pb_via"
