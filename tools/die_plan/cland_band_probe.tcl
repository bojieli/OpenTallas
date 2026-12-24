# cland_band_probe.tcl: READ ONLY measurement of every landing ring band on the kit's floorplan database 2_4_floorplan_pdn.odb (COORD 12-24).
# Per ring:* band of landing_placement.tcl: the band area, the row area in it and the FREE row area = row sites in the band minus what the floorplan
# itself takes away: macros WITH their halo and blockages, as the UNION per row (no double count).  Standard cells are movable and never count as cover.
# The kit's own demand (cland_band_need of landing_placement.tcl: ceil(width / 0.4 * spacing / site) * site * row height over the non-macro cells whose name
# carries the group prefix) is measured on the same database.  env: PROBE_ODB, PROBE_TCL (landing_placement.tcl), PROBE_OUT (tsv).
read_db $::env(PROBE_ODB)
set blk [ord::get_db_block]; set dbu [$blk getDbUnitsPerMicron]
set fh [open $::env(PROBE_TCL)]; set txt [read $fh]; close $fh
regexp {set cland_groups \{(.*?)\n\}} $txt -> body
set rows [$blk getRows]
if {[llength $rows] == 0} { puts "BANDPROBE no rows in the database"; exit 2 }
set site [[lindex $rows 0] getSite]; set ff_sw [$site getWidth]; set ff_rh [$site getHeight]
# blocking boxes: macros grown by their halo, blockages
set blocks {}
foreach i [$blk getInsts] {
  if {![[$i getMaster] isBlock]} continue
  set bb [$i getBBox]; set x0 [$bb xMin]; set y0 [$bb yMin]; set x1 [$bb xMax]; set y1 [$bb yMax]
  set h [$i getHalo]
  if {$h ne "NULL"} { set x0 [expr {$x0-[$h xMin]}]; set y0 [expr {$y0-[$h yMin]}]; set x1 [expr {$x1+[$h xMax]}]; set y1 [expr {$y1+[$h yMax]}] }
  lappend blocks [list $x0 $y0 $x1 $y1]
}
foreach b [$blk getBlockages] { set bb [$b getBBox]; lappend blocks [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]] }
proc free_len {rx0 rx1 ry0 ry1 blocks} {
  set iv {}
  foreach b $blocks {
    lassign $b bx0 by0 bx1 by1
    if {$by1 <= $ry0 || $by0 >= $ry1} continue
    set a [expr {max($bx0,$rx0)}]; set c [expr {min($bx1,$rx1)}]
    if {$c > $a} { lappend iv [list $a $c] }
  }
  set cov 0; set end -1
  foreach p [lsort -integer -index 0 $iv] {
    lassign $p a c
    if {$a > $end} { incr cov [expr {$c-$a}]; set end $c } elseif {$c > $end} { incr cov [expr {$c-$end}]; set end $c }
  }
  return [expr {($rx1-$rx0)-$cov}]
}
set out [open $::env(PROBE_OUT) w]
puts $out "prefix\ttag\tx0\ty0\tx1\ty1\tband_um2\trow_sites_um2\tcovered_by_macro_um2\tcovered_by_other_um2\tfree_um2\tcells\tneed_um2"
foreach line [split $body "\n"] {
  if {![regexp {^\s*\{(\S+) \{([^\}]+)\} (\S+)\}} $line -> prefix rect tag]} continue
  if {![string match ring:* $tag]} continue
  lassign $rect ax ay bx by
  set x0 [expr {int(floor($ax*$dbu))}]; set y0 [expr {int(floor($ay*$dbu))}]; set x1 [expr {int(ceil($bx*$dbu))}]; set y1 [expr {int(ceil($by*$dbu))}]
  set rowa 0.0; set freea 0.0
  foreach r $rows {
    set bb [$r getBBox]
    set rx0 [expr {max($x0,[$bb xMin])}]; set rx1 [expr {min($x1,[$bb xMax])}]
    set ry0 [expr {max($y0,[$bb yMin])}]; set ry1 [expr {min($y1,[$bb yMax])}]
    if {$rx1 <= $rx0 || $ry1 <= $ry0} continue
    set rowa [expr {$rowa+double($rx1-$rx0)*($ry1-$ry0)}]
    set freea [expr {$freea+double([free_len $rx0 $rx1 $ry0 $ry1 $blocks])*($ry1-$ry0)}]
  }
  set need 0.0; set n 0
  set sp 1.0; regexp {^ring:[^@]*@([0-9.]+)$} $tag -> sp
  foreach i [$blk getInsts] {
    if {[regexp [format {(^|[/.])%s[/.]} $prefix] [$i getName]] && ![[$i getMaster] isBlock]} {
      set rw [expr {int(ceil(double([[$i getMaster] getWidth])/0.4*$sp/$ff_sw))*$ff_sw}]
      set need [expr {$need+double($rw)*$ff_rh}]; incr n
    }
  }
  set d2 [expr {double($dbu)*$dbu}]
  puts $out [format "%s\t%s\t%.2f\t%.2f\t%.2f\t%.2f\t%.1f\t%.1f\t%.1f\t%.1f\t%.1f\t%d\t%.1f" $prefix $tag $ax $ay $bx $by [expr {($bx-$ax)*($by-$ay)}] [expr {$rowa/$d2}] [expr {($rowa-$freea)/$d2}] 0.0 [expr {$freea/$d2}] $n [expr {$need/$d2}]]
}
close $out; exit
