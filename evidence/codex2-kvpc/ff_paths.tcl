set fd [open /work/postcts_gate.tcl];set full [read $fd];close $fd
set marker "set arr {}\ndict for"
set stop [string first $marker $full]
if {$stop<0} {error "unexpected post-CTS gate"}
eval [string range $full 0 [expr {$stop-1}]]
set from [all_registers -clock_pins]
set to [all_registers -data_pins]
set paths [find_timing_paths -path_delay min -from $from -to $to -group_path_count 1]
if {![llength $paths]} {error "empty internal FF path set"}
set worst 1e9
foreach pe $paths {set worst [expr {min($worst,[$pe slack]*1e12)}]}
puts "FF internal worst $worst all [sta::worst_slack -min]"
set fd [open /work/negative.tsv w]
set epworst {}
foreach pe [find_timing_paths -path_delay min -from $from -to $to -group_path_count 10000 -slack_max 0 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
    set ps [expr {[$pe slack]*1e12}]
    if {$ps >= 0} continue
    set tar [get_full_name [$pe pin]]
    if {[dict exists $epworst $tar] && [dict get $epworst $tar] <= $ps} continue
    dict set epworst $tar $ps
    puts $fd "$ps\t[get_full_name [get_property $pe startpoint]]\t$tar"
}
close $fd
puts "FF unique negative register-to-register endpoints [dict size $epworst]"
