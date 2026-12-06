
# Restrict WEN sites to the exact declared ring band, using the ordinary legal-site
# search and its shared occupancy state. Querying with a temporary row-segment map
# preserves the legal orientation, pitch and x-phase of each original row.
proc cland_build_bands {xlo ylo xhi yhi} {
 global rowgeom rowy rh cland_band_rows
 array unset cland_band_rows
 foreach j [array names rowgeom] {
    set y [expr {$rowy+$j*$rh}]
    if {$y<$ylo || $y+$rh>$yhi} continue
    foreach g $rowgeom($j) {
      lassign $g l r pitch orient
      set x [expr {max($l,$l+$pitch*int(ceil(double($xlo-$l)/$pitch)))}]
      set xmax [expr {min($r,$l+$pitch*int(floor(double($xhi-$l)/$pitch)))}]
      if {$x<$xmax} {lappend cland_band_rows($j) [list $x $xmax $pitch $orient]}
    }
 }
 if {![array size cland_band_rows]} {error "Empty CLAND placement band"}
}
proc cland_fstart_compact {fraction manifest} {
  set blk [ord::get_db_block]
  set center [[$blk findInst u_bound.u_cland_attn_i2/_00152_] getLocation]
  set center_y [lindex $center 1]
  set targets {}
  foreach inst [$blk getInsts] {
    set name [$inst getName]
    if {[string match {u_bound.u_cland_attn_i2/*u_wen/q$*} $name]} {dict set targets $name $inst}
  }
  set f [open $manifest r]
  while {[gets $f row] >= 0} {
    set name [lindex [split $row "\t"] 0]
    if {[regexp {/wire[0-9]+$} $name]} {dict set targets $name [$blk findInst $name]}
  }
  close $f
  global rowgeom cland_band_rows
  set rect {49680 272160 66852 871560}
  cland_build_bands {*}$rect
  set whole_grid [array get rowgeom]
  array unset rowgeom
  array set rowgeom [array get cland_band_rows]
  set using_band 1
  set moved 0; set maxdelta 0
  dict for {name inst} $targets {
    set is_wen [string match {*u_wen/q$*} $name]
    if {!$is_wen && $using_band} {array unset rowgeom; array set rowgeom $whole_grid; set using_band 0}
    if {$is_wen && !$using_band} {error "Unexpected WEN iteration order"}
    set master [$inst getMaster]
    lassign [$inst getLocation] x y
    if {abs($y-$center_y)<40000} continue
    set target_y [expr {round($center_y + (1.0-$fraction)*($y-$center_y))}]
    lassign [seat $x $target_y [$master getWidth] [$master getHeight]] sx sy orient
    set status [$inst getPlacementStatus]; $inst setPlacementStatus PLACED
    $inst setOrient $orient
    $inst setLocation $sx $sy
    $inst setPlacementStatus $status
    if {$is_wen} {
      lassign $rect xl yl xh yh
      set bb [$inst getBBox]
      if {[$bb xMin]<$xl || [$bb yMin]<$yl || [$bb xMax]>$xh || [$bb yMax]>$yh} {error "WEN outside band: $name"}
    }
    set maxdelta [expr {max($maxdelta,abs($x-$sx)+abs($y-$sy))}]
    incr moved
  }
  if {$using_band} {array unset rowgeom; array set rowgeom $whole_grid}
  puts "CLAND_COMPACT fraction=$fraction targets=[dict size $targets] moved=$moved max_dbu=$maxdelta"
}
