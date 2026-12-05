proc aa_intersects {x w spans} {
  foreach {l r} $spans {
    if {$x < $r && $x + $w > $l} {return 1}
  }
  return 0
}
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set box [[$block findInst u_bound.u_u_r0_u_e1_u_w] getBBox]
set xmin [expr {980*$dbu}]
set xmax [expr {1116*$dbu}]
set face [$box yMin]
set ymin [expr {109*$dbu}]
set ymax [expr {161*$dbu}]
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

set f [open /out/targets.tsv]
while {[gets $f line] >= 0} {
  lassign [split $line "\t"] name xt yt
  if {[info exists targets($name)]} {error "duplicate $name"}
  set targets($name) [list $xt $yt]
}
close $f
set aa_ff 0
foreach name [array names targets] {
 if {[string match {*$_DFF_P_} $name]} {incr aa_ff}
}
if {$aa_ff!=549} {error "Expected both BS1 stage ranks; found $aa_ff flops"}
foreach i [$block getInsts] {
  if {![info exists targets([$i getName])]} {aa_obstacle [$i getBBox]}
}
foreach blockage [$block getBlockages] {aa_obstacle [$blockage getBBox]}
set ys [lsort -integer [array names rows]]
set f [open /out/moves.tsv w]
foreach key [lsort -dictionary [array names targets]] {
  set inst [$block findInst $key]
  if {$inst eq "NULL"} {error "missing target $key"}
  set w [[$inst getMaster] getWidth]
  lassign $targets($key) xt yt
  lassign [$inst getLocation] oldx oldy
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
  puts $f [join [list $key $oldx $oldy $x $y] "\t"]
  lappend occupied($y) $x [expr {$x+$w}]
}
close $f
check_placement -verbose
puts "CODEX_AA [array size targets] BS1 corridor cells checked"
