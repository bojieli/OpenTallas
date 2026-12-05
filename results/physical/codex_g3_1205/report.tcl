report_checks -path_delay $mode -group_path_count 1 -fields {slew cap input_pin} -digits 3
set paths [find_timing_paths -path_delay $mode -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint -slack_max 0 -sort_by_slack]
set f [open /out/negative_$c.tsv w]
foreach path $paths {
    puts $f "[get_full_name [get_property $path startpoint]]\t[get_full_name [get_property $path endpoint]]\t[get_property $path slack]"
}
close $f
report_worst_slack -$mode -digits 4
puts "NEGATIVE_PATHS [llength $paths]"
