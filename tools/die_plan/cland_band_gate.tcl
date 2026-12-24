# cland_band_gate.tcl: READ ONLY pre-placement check of every landing ring band (CLOSURE-SVC-LO bandprobe, 12-24).
# For each ring:* band of landing_placement.tcl: the band area, the row area in it, what macros / other placed cells / blockages cover, the FREE row area, and the
# kit's OWN demand for the cells of that group (cland_band_need of landing_placement.tcl: ceil(width / 0.4 * spacing / site) * site * row height, non-macro cells
# whose name carries the group prefix).  env: PROBE_ODB, PROBE_TCL (landing_placement.tcl), PROBE_OUT (tsv).
read_db $::env(PROBE_ODB)
set blk [ord::get_db_block]; set dbu [$blk getDbUnitsPerMicron]
set fh [open $::env(PROBE_TCL)]; set txt [read $fh]; close $fh
regexp {set cland_groups \{(.*?)\n\}} $txt -> body
set rows [$blk getRows]
set site [[lindex $rows 0] getSite]; set ff_sw [$site getWidth]; set ff_rh [$site getHeight]
set out [open $::env(PROBE_OUT) w]
puts $out "prefix\ttag\tx0\ty0\tx1\ty1\tband_um2\trow_sites_um2\tcovered_by_macro_um2\tcovered_by_other_um2\tfree_um2\tcells\tneed_um2"
foreach line [split $body "\n"] {
  if {![regexp {^\s*\{(\S+) \{([^\}]+)\} (\S+)\}} $line -> prefix rect tag]} continue
  if {![string match ring:* $tag]} continue
  lassign $rect ax ay bx by
  set x0 [expr {int(floor($ax*$dbu))}]; set y0 [expr {int(floor($ay*$dbu))}]; set x1 [expr {int(ceil($bx*$dbu))}]; set y1 [expr {int(ceil($by*$dbu))}]
  set rowa 0.0
  foreach r $rows {
    set bb [$r getBBox]
    set ox [expr {max(0,min($x1,[$bb xMax])-max($x0,[$bb xMin]))}]; set oy [expr {max(0,min($y1,[$bb yMax])-max($y0,[$bb yMin]))}]
    set rowa [expr {$rowa+double($ox)*$oy}]
  }
  set mac 0.0; set oth 0.0; set need 0.0; set n 0
  set sp 1.0; regexp {^ring:[^@]*@([0-9.]+)$} $tag -> sp
  foreach i [$blk getInsts] {
    if {[regexp [format {(^|[/.])%s[/.]} $prefix] [$i getName]] && ![[$i getMaster] isBlock]} {
      set rw [expr {int(ceil(double([[$i getMaster] getWidth])/0.4*$sp/$ff_sw))*$ff_sw}]
      set need [expr {$need+double($rw)*$ff_rh}]; incr n
    }
    if {![$i isPlaced]} continue
    set bb [$i getBBox]
    set ox [expr {max(0,min($x1,[$bb xMax])-max($x0,[$bb xMin]))}]; set oy [expr {max(0,min($y1,[$bb yMax])-max($y0,[$bb yMin]))}]
    if {$ox*$oy==0} continue
    if {[[$i getMaster] isBlock]} {set mac [expr {$mac+double($ox)*$oy}]} else {set oth [expr {$oth+double($ox)*$oy}]}
  }
  foreach b [$blk getBlockages] {
    set bb [$b getBBox]
    set ox [expr {max(0,min($x1,[$bb xMax])-max($x0,[$bb xMin]))}]; set oy [expr {max(0,min($y1,[$bb yMax])-max($y0,[$bb yMin]))}]
    set oth [expr {$oth+double($ox)*$oy}]
  }
  set d2 [expr {double($dbu)*$dbu}]
  set free [expr {max(0.0,$rowa-$mac-$oth)/$d2}]
  puts $out [format "%s\t%s\t%.2f\t%.2f\t%.2f\t%.2f\t%.1f\t%.1f\t%.1f\t%.1f\t%.1f\t%d\t%.1f" $prefix $tag $ax $ay $bx $by [expr {($bx-$ax)*($by-$ay)}] [expr {$rowa/$d2}] [expr {$mac/$d2}] [expr {$oth/$d2}] $free $n [expr {$need/$d2}]]
}
close $out; exit
