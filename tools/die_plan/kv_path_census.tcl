# Read-only STA replay of one kit stage database for tools/die_plan/kv_path_census.py.
# Env: ODB, SDC, OUT (prefix).  Frame as the kit reports: kit TT libs, stage SDC, setRC_rcx.tcl, placement parasitics.
proc pc_tt_libs {} {
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-TC_LIB_FILES"}]
  foreach line [split $output \n] { if {[regexp {^TC_LIB_FILES\s*[:=]\s*(.*)$} $line -> v]} { return [regexp -all -inline {\S+} $v] } }
  error "missing TC_LIB_FILES"
}
foreach f [pc_tt_libs] {
  set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
  if {[file exists $g]} { set c [open $g]; gets $c h; close $c; if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} { set f $g } }
  read_liberty $f
}
read_db $::env(ODB)
read_sdc $::env(SDC)
source /work/setRC_rcx.tcl
estimate_parasitics -placement
set OUT $::env(OUT)
puts [format "PC_WNS %.2f TNS %.2f" [sta::worst_slack -max] [sta::total_negative_slack -max]]
report_checks -path_delay max -format end -group_path_count 400000 -slack_max -42 > $OUT.end.rpt
report_checks -path_delay max -group_path_count 1 -fields {slew cap fanout input_pins} -digits 2 > $OUT.worst.rpt
report_checks -path_delay max -group_path_count 1500 -unique_paths_to_endpoint -slack_max -42 -fields {slew cap fanout input_pins} -digits 2 > $OUT.viol.rpt
# pin locations of every pin that appears on a reported path
set want [dict create]
foreach r {worst viol} {
  set fh [open $OUT.$r.rpt r]
  while {[gets $fh line] >= 0} {
    if {[regexp {\s[\^v]\s+(\S+)\s+\(([^)]*)\)\s*$} $line -> pin cell]} { dict set want $pin $cell }
  }
  close $fh
}
set blk [ord::get_db_block]
set u [$blk getDbUnitsPerMicron]
set byinst [dict create]
dict for {pin cell} $want {
  set p [string map {\\ ""} $pin]
  set k [string last / $p]
  if {$k < 0} { dict lappend byinst "" [list $p $pin] } else { dict lappend byinst [string range $p 0 $k-1] [list [string range $p $k+1 end] $pin] }
}
set fh [open $OUT.loc.tsv w]
foreach i [$blk getInsts] {
  set n [string map {\\ ""} [$i getName]]
  if {![dict exists $byinst $n]} continue
  set bb [$i getBBox]
  set cx [expr {([$bb xMin]+[$bb xMax])/2.0/$u}]; set cy [expr {([$bb yMin]+[$bb yMax])/2.0/$u}]
  set its [dict create]
  foreach it [$i getITerms] { dict set its [string map {\\ ""} [[$it getMTerm] getName]] $it }
  set macro [[$i getMaster] isBlock]
  foreach rec [dict get $byinst $n] {
    lassign $rec term pin
    set x $cx; set y $cy
    if {$macro && [dict exists $its $term]} {
      set b [[dict get $its $term] getBBox]
      set x [expr {([$b xMin]+[$b xMax])/2.0/$u}]; set y [expr {([$b yMin]+[$b yMax])/2.0/$u}]
    }
    puts $fh "$pin\t[format %.2f $x]\t[format %.2f $y]\t[$i getPlacementStatus]\t$macro"
  }
}
if {[dict exists $byinst ""]} {
  foreach rec [dict get $byinst ""] {
    lassign $rec term pin
    foreach bt [$blk getBTerms] {
      if {[string map {\\ ""} [$bt getName]] eq $term} {
        set b [$bt getBBox]
        puts $fh "$pin\t[format %.2f [expr {([$b xMin]+[$b xMax])/2.0/$u}]]\t[format %.2f [expr {([$b yMin]+[$b yMax])/2.0/$u}]]\tPORT\t0"
        break
      }
    }
  }
}
close $fh
puts "PC_DONE"
exit 0
