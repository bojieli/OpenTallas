# ECO on the completed global-route database. Keep every other instance in place.
# Pick the nearest free legal row site to each bit seat and reserve its full width.
proc aa_intersects {x w spans} {
  foreach {l r} $spans {
    if {$x < $r && $x + $w > $l} {return 1}
  }
  return 0
}
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set box [[$block findInst u_bound.u_u_r0_u_e1_u_w] getBBox]
set xmin [expr {[$box xMin]+100*$dbu}]
set xmax [expr {[$box xMin]+245*$dbu}]
set face [$box yMin]
set ymin [expr {$face-35*$dbu}]
set ymax [expr {$face-3*$dbu}]
foreach row [$block getRows] {
  lassign [$row getOrigin] rx ry
  if {$ry<$ymin || $ry>$ymax} continue
  set pitch [$row getSpacing]
  set rx1 [expr {$rx+$pitch*[$row getSiteCount]}]
  if {$rx1 <= $xmin || $rx >= $xmax} continue
  lappend rows($ry) [list $rx $rx1 $pitch [$row getOrient]]
  set occupied($ry) {}
}
proc aa_obstacle {box} {
  global xmin xmax ymin ymax occupied
  set x [$box xMin]; set y [$box yMin]; set r [$box xMax]; set t [$box yMax]
  if {$x >= $xmax || $r <= $xmin || $t <= $ymin || $y > $ymax} return
  foreach yy [array names occupied] {
    if {$yy >= $y && $yy < $t} {lappend occupied($yy) $x $r}
  }
}
foreach i [$block getInsts] {
  set name [string map [list "\\" ""] [$i getName]]
  if {[regexp {^u_bound\.u_y_xd_u_r0_u_e1_u_w_xs_q([01])_0_0\.q\[([0-9]+)\]\$_DFF_P_$} $name -> rank bit]} {
    if {$bit > 255 || [info exists target($rank,$bit)]} {error "bad rank $name"}
    set target($rank,$bit) $i
  } else {
    aa_obstacle [$i getBBox]
  }
}
foreach blockage [$block getBlockages] {aa_obstacle [$blockage getBBox]}
if {[array size target]!=512} {error "expected 512, have [array size target]"}
set ys [lsort -integer [array names rows]]
foreach key [lsort -dictionary [array names target]] {
  lassign [split $key ,] rank bit
  set inst $target($key)
  set w [[$inst getMaster] getWidth]
  set xt [expr {[$box xMin]+round((116+60*$rank+3.24*($bit/16))*$dbu)}]
  set yt [expr {$face-round((5.4+1.62*($bit%16))*$dbu)}]
  set costs {}
  foreach yy $ys {lappend costs [list [expr {abs($yy-$yt)}] $yy]}
  set best {}
  foreach pair [lsort -integer -index 0 $costs] {
    lassign $pair dy yy
    if {$best ne {} && $dy >= [lindex $best 0]} break
    foreach row $rows($yy) {
      lassign $row rx right pitch orient
      set x0 [expr {$rx+round(double($xt-$rx)/$pitch)*$pitch}]
      for {set k 0} {$k<=130} {incr k} {
        set cost [expr {$dy+$k*$pitch}]
        if {$best ne {} && $cost >= [lindex $best 0]} break
        foreach dx [list $k [expr {-$k}]] {
          set x [expr {$x0+$dx*$pitch}]
          if {$x<$rx || $x+$w>$right || $x<$xmin || $x+$w>$xmax} continue
          if {[aa_intersects $x $w $occupied($yy)]} continue
          set best [list $cost $x $yy $orient]
          break
        }
      }
    }
  }
  if {$best eq {}} {error "no legal site for $key"}
  lassign $best cost x y orient
  $inst setOrient $orient
  $inst setLocation $x $y
  lappend occupied($y) $x [expr {$x+$w}]
}
check_placement -verbose
puts "CODEX_AA local seating passed: 512 target registers"
