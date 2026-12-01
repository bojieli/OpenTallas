# wire_pipe_paths.tcl (TOOL-WIREPIPE, FABLE-TOOLING T7): placed setup-path extract for the stage-count solver.
# Appended to the TT setup frame (tt_setup_repair.tcl lines up to ot_tt_wns, which opens ODB with the TC libraries, the kit
# SDC and placement or GRT RC).  Writes WP_OUT.rpt (the full report of the WP_N worst endpoints with slack <= WP_SLACK_MAX)
# and WP_OUT.geo (one line per path: GEO <idx> path_um span_um hop_um stages sx sy ex ey), read by wire_pipe.py paths.
# Read-only on the DB: nothing is written back.
proc wp_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
lassign [ot_tt_wns measure] wp_w wp_t
set wp_n [wp_env WP_N 2000]
set wp_smax [wp_env WP_SLACK_MAX -42]
set wp_out [wp_env WP_OUT /out/wp]
sta::redirect_string_begin
report_checks -path_delay max -group_path_count $wp_n -endpoint_path_count 1 -slack_max $wp_smax -format full -fields {input_pins} -digits 2
set wp_rep [sta::redirect_string_end]
set fh [open $wp_out.rpt w]; puts $fh $wp_rep; close $fh
set blk [ord::get_db_block]
set dbu [expr {double([$blk getDbUnitsPerMicron])}]
set gh [open $wp_out.geo w]
set idx -1; set path {}
# the launch flop's own final loads (through BUF / INV / HB trees): what register duplication (TOOL-REGDUP) can split.
# The endpoints a start point reaches through logic are cone fan-out, which duplicating the flop does not touch.
proc wp_leaves {net depth} {
  set out {}
  if {$depth > 40} { return $out }
  foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    set i [$it getInst]
    if {[regexp {^(BUF|INV|HB)} [[$i getMaster] getName]]} {
      foreach o [$i getITerms] {
        if {[$o getSigType] ne "SIGNAL" || ![$o isOutputSignal]} continue
        set n [$o getNet]
        if {$n ne "NULL"} { lappend out {*}[wp_leaves $n [expr {$depth + 1}]] }
      }
    } else { lappend out $it }
  }
  return $out
}
set wp_loads_memo [dict create]
proc wp_loads {term dbu} {
  set net [$term getNet]
  if {$net eq "NULL"} { return {0 0.0} }
  set key [$net getName]
  if {[dict exists $::wp_loads_memo $key]} { return [dict get $::wp_loads_memo $key] }
  set xs {}; set ys {}
  foreach it [wp_leaves $net 0] {
    lassign [$it getAvgXY] ok x y
    if {$ok} { lappend xs $x; lappend ys $y }
  }
  set n [llength $xs]; set hp 0.0
  if {$n} { set hp [expr {([tcl::mathfunc::max {*}$xs] - [tcl::mathfunc::min {*}$xs] + [tcl::mathfunc::max {*}$ys] - [tcl::mathfunc::min {*}$ys]) / $dbu}] }
  dict set ::wp_loads_memo $key [list $n $hp]
  return [list $n $hp]
}
proc wp_geo {gh blk dbu idx path} {
  if {[catch {lassign [ot_postplace_path_geometry $blk $path] hop len span n} e]} {
    puts $gh "GEO $idx ERR [string map {"\n" " "} $e]"; return
  }
  # first and last placed pin of the data path
  set first {}; set last {}; set launch {}
  foreach line $path {
    if {[string match "*data arrival time*" $line]} break
    if {![regexp {^\s*(?:[-+0-9.eE]+\s+)+[\^v]\s+(\S+)\s+\(([^)]+)\)} $line -> pin kind]} continue
    if {$kind in {in out}} {
      set term [ot_postplace_db_terminal $blk findBTerm $pin]
      if {$term eq "NULL"} continue
      set b [$term getBBox]; set xy [list [$b xCenter] [$b yCenter]]
    } else {
      set term [ot_postplace_db_iterm $blk $pin]
      if {$term eq "NULL"} continue
      if {$launch eq {} && [$term isOutputSignal]} { set launch [wp_loads $term $dbu] }
      lassign [$term getAvgXY] ok x y
      if {!$ok} continue
      set xy [list $x $y]
    }
    if {$first eq {}} { set first $xy }
    set last $xy
  }
  if {$first eq {}} { set first {0 0}; set last {0 0} }
  set extra [expr {$launch eq {} ? "" : [format " LOADS %d %.1f" [lindex $launch 0] [lindex $launch 1]]}]
  puts $gh [format "GEO %d %.1f %.1f %.1f %d %.1f %.1f %.1f %.1f%s" $idx $len $span $hop $n \
    [expr {[lindex $first 0] / $dbu}] [expr {[lindex $first 1] / $dbu}] [expr {[lindex $last 0] / $dbu}] [expr {[lindex $last 1] / $dbu}] $extra]
}
foreach line [split $wp_rep "\n"] {
  if {[regexp {^\s*Startpoint:} $line]} {
    if {$path ne {}} { wp_geo $gh $blk $dbu $idx $path }
    incr idx; set path [list $line]; continue
  }
  if {$path ne {}} { lappend path $line }
}
if {$path ne {}} { wp_geo $gh $blk $dbu $idx $path }
close $gh
puts [format "WIREPIPE_PATHS paths %d wns %.2f tns %.2f out %s" [expr {$idx + 1}] $wp_w $wp_t $wp_out]
exit 0
