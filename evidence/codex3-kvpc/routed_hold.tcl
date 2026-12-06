# Run before the sign-off session clears clock uncertainty for the pair-skew census.
set paths [find_timing_paths -path_delay min -from [all_registers -clock_pins] \
    -to [all_registers -data_pins] -group_path_count 1 -endpoint_path_count 1]
if {![llength $paths]} {error "KVPC internal FF path set is empty"}
set min_slack Inf
foreach p $paths {
    set slack [get_property $p slack]
    if {$slack >= $min_slack} continue
    set min_slack $slack
    set launch [get_full_name [get_property $p startpoint]]
    set capture [get_full_name [get_property $p endpoint]]
}
puts [format "KVPC_FF_REGISTER_WNS_PS %.9f %s %s" $min_slack $launch $capture]
