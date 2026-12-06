set clocks [all_registers -clock_pins]
if {![llength $clocks]} {error "No clocked register launch pins"}
set paths [find_timing_paths -from $clocks -path_delay min -group_path_count 100000 -endpoint_path_count 1 -sort_by_slack]
if {[llength $paths] >= 100000} {error "Internal minimum path query truncated"}
set best Inf
set result {}
foreach p $paths {
  set begin [get_property $p startpoint]
  set end [get_property $p endpoint]
  if {[$begin is_top_level_port] || [$end is_top_level_port]} continue
  set v [get_property $p slack]
  if {$v < $best} {
    set best $v
    set result [list [get_full_name $begin] [get_full_name $end] $v]
  }
}
if {![llength $result]} {error "No internal FF hold path"}
set f [open /out/worst_internal_ff.tsv w]
puts $f "startpoint\tendpoint\tslack_ps"
puts $f [join $result \t]
close $f
puts "ETILE_INTERNAL_FF $result"
