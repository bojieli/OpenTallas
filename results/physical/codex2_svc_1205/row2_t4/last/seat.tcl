proc mark_rect {x0 y0 x1 y1} {
 global rowy rh obs
 set j [expr {int(floor(double($y0-$rowy)/$rh))}]
 set k [expr {int(ceil(double($y1-$rowy)/$rh))-1}]
 for {} {$j<=$k} {incr j} {lappend obs($j) [list $x0 $x1]}
}
proc seat_init {blk} {
 global rowy rh obs rowgeom
 set rows [$blk getRows]
 set rowy 2147483647
 foreach row $rows {set b [$row getBBox]; set rowy [expr {min($rowy,[$b yMin])}]}
 set rh [[[lindex $rows 0] getSite] getHeight]
 foreach row $rows {
  set b [$row getBBox]; set sh [[$row getSite] getHeight]
  if {$sh!=$rh} {error "multiple row heights unsupported"}
  set j [expr {([$b yMin]-$rowy)/$rh}]
  lappend rowgeom($j) [list [$b xMin] [$b xMax] [[$row getSite] getWidth] [$row getOrient]]
 }
 foreach i [$blk getInsts] {set b [$i getBBox]; mark_rect [$b xMin] [$b yMin] [$b xMax] [$b yMax]}
 foreach a [$blk getBlockages] {if {[$a isSoft]} continue; set b [$a getBBox]; mark_rect [$b xMin] [$b yMin] [$b xMax] [$b yMax]}
}
proc free_candidate {x a b origin pitch width} {
 set lo [expr {$origin + int(ceil(double($a-$origin)/$pitch))*$pitch}]
 set hi [expr {$origin + int(floor(double($b-$width-$origin)/$pitch))*$pitch}]
 if {$hi<$lo} {return {}}
 return [expr {max($lo,min($hi,$origin+int(round(double($x-$origin)/$pitch))*$pitch))}]
}
proc seat {x y w h} {
 global rowy rh rowgeom obs
 if {$h!=$rh} {error "cell height $h unsupported"}
 set j0 [expr {int(round(double($y-$rowy)/$rh))}]
 set bd 2000000; set best {}
 for {set n 0} {$n*$rh<=$bd+$rh} {incr n} {
  if {$n==0} {set js [list $j0]} else {set js [list [expr {$j0+$n}] [expr {$j0-$n}]]}
  foreach j $js {
   if {![info exists rowgeom($j)]} continue
   set cy [expr {$rowy+$j*$rh}]
   set blocked {}
   if {[info exists obs($j)]} {set blocked [lsort -integer -index 0 $obs($j)]}
   foreach geom $rowgeom($j) {
    lassign $geom l r pitch orient
    set p $l
    foreach span [concat $blocked [list [list $r $r]]] {
     lassign $span a b
     if {$b<=$p && $a!=$r} continue
     if {$a>$p} {
      set cx [free_candidate $x $p [expr {min($a,$r)}] $l $pitch $w]
      if {$cx ne ""} {
       set d [expr {abs($cx-$x)+abs($cy-$y)}]
       if {$d<$bd} {set bd $d;set best [list $cx $cy $orient]}
      }
     }
     set p [expr {max($p,$b)}]; if {$p>=$r} break
    }
   }
  }
 }
 if {![llength $best]} {error "no legal seat at $x,$y"}
 lassign $best cx cy orient; mark_rect $cx $cy [expr {$cx+$w}] [expr {$cy+$h}]
 return $best
}
