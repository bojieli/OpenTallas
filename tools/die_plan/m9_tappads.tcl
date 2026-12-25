# S81B_TAPPADS: M8 / M9 keepout over every clock-tap and reset pin of the die (odb_short_scan die_pads_of: 0.4 um square on each
# M7 pin box more than 1 um inside the block).  m9stack.tcl only kept the PG sites: records failed "die_pads ... clock / reset pad(s)".
proc s81b_tap_rects {} {
  set blk [ord::get_db_block]; set u [$blk getDbUnitsPerMicron]; set die [$blk getDieArea]
  set m [expr {int(round(1.0*$u))}]; set h [expr {int(round(0.2*$u))}]
  set out {}
  foreach bt [$blk getBTerms] {
    set n [$bt getName]
    if {[string match strap_* $n]} continue
    if {![regexp {^(clk|ck)(_[tc]\d+)?(\[\d+\])?$} $n] && ![regexp -nocase {(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o} $n]} continue
    foreach bp [$bt getBPins] {
      foreach b [$bp getBoxes] {
        set l [$b getTechLayer]
        if {$l eq "NULL" || [$l getName] ne "M7"} continue
        if {[$b xMin] > [$die xMin]+$m && [$b xMax] < [$die xMax]-$m && [$b yMin] > [$die yMin]+$m && [$b yMax] < [$die yMax]-$m} {
          set x [expr {([$b xMin]+[$b xMax])/2}]; set y [expr {([$b yMin]+[$b yMax])/2}]
          lappend out [list [expr {$x-$h}] [expr {$y-$h}] [expr {$x+$h}] [expr {$y+$h}]]
        }
      }
    }
  }
  return $out
}
proc s81b_tap_obs {} {
  set blk [ord::get_db_block]; set tech [ord::get_db_tech]; set r [s81b_tap_rects]
  foreach L {M8 M9} { set lay [$tech findLayer $L]; foreach q $r { lassign $q a b c d; odb::dbObstruction_create $blk $lay $a $b $c $d } }
  puts "S81B_TAPPADS obstructions on M8 M9 over [llength $r] clock / reset pin pads"
  return $r
}
