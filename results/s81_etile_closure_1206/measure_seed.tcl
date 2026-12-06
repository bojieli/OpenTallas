set fh [open /out/ends.txt r]
set targets [split [string trim [read $fh]] "\n"]
close $fh
set wanted {}
foreach target $targets {dict set wanted $target 1}
set blk [ord::get_db_block]
set ck_wanted {}
set fh [open /work/core_taps.txt r]
foreach row [split [read $fh] "\n"] {
  if {$row eq "" || [string index $row 0] eq "#"} {continue}
  lassign $row tap inst nominal early insertion
  set dbinst [$blk findInst $inst]
  if {$dbinst eq "NULL"} {error "Stale tap $tap missing $inst"}
  foreach pin [$dbinst getITerms] {
    if {[[$pin getMTerm] getSigType] eq "CLOCK"} {
      dict set ck_wanted "$inst/[[$pin getMTerm] getName]" $tap
    }
  }
}
close $fh
set ends {}
set taps {}
foreach p [get_pins -hierarchical *] {
  set name [get_full_name $p]
  if {[dict exists $wanted $name]} {dict set ends $name $p}
  if {[dict exists $ck_wanted $name]} {dict set taps $name $p}
}
set mode [expr {$::env(COLREP_CORNER) eq "tt" ? "max" : "min"}]
set fd [open /out/targeted.tsv w]
puts $fd "endpoint\tslack_ps"
foreach target $targets {
  if {![dict exists $ends $target]} {error "Missing endpoint $target"}
  set p [dict get $ends $target]
  set path [lindex [find_timing_paths -to $p -path_delay $mode -group_path_count 1 -endpoint_path_count 1 -sort_by_slack] 0]
  if {$path eq ""} {error "No $mode path to $target"}
  puts $fd "$target\t[get_property $path slack]"
  puts "COLREP_PATH $target"
  report_checks -to $p -path_delay $mode -group_path_count 1 -format full_clock_expanded -digits 5
}
close $fd
if {[dict size $taps] != [dict size $ck_wanted] || [dict size $taps] < 12} {
  error "Tap endpoint mismatch [dict size $taps]/[dict size $ck_wanted]"
}
set fd [open /out/tap_pin_arrivals.tsv w]
puts $fd "expected_tap\tendpoint\tmin_rise_ps\tmax_rise_ps\tmin_fall_ps\tmax_fall_ps"
dict for {name p} $taps {
  set vals {}
  foreach field {arrival_min_rise arrival_max_rise arrival_min_fall arrival_max_fall} {
    lappend vals [get_property $p $field]
  }
  puts $fd "[dict get $ck_wanted $name]\t$name\t[join $vals \t]"
}
close $fd
puts "COLREP_TAP_ROWS [dict size $taps]"
