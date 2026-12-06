set f [open /eco/ff.libs]; set libs [read $f]; close $f
foreach lib $libs {read_liberty $lib}
read_db /work/parent.odb
read_sdc /work/constraint.sdc
read_sdc /work/core_taps_ff.sdc
set_propagated_clock [all_clocks]
read_spef /work/final.spef
report_worst_slack -min -digits 3
set f [open /eco/census.tsv w]
puts $f "scope\tstart\tend\thold_slack_ps\tstart_port\tend_port"
foreach scope {all reg} {
 set opts {}
 if {$scope eq "reg"} {set opts [list -from [all_registers -clock_pins]]}
 foreach pe [find_timing_paths {*}$opts -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
  set s [get_property $pe startpoint]
  set e [get_property $pe endpoint]
  puts $f "$scope\t[get_full_name $s]\t[get_full_name $e]\t[get_property $pe slack]\t[$s is_top_level_port]\t[$e is_top_level_port]"
 }
 flush $f
}
close $f
puts COLREP_CENSUS_COMPLETE
