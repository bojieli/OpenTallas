set f [open /work/postcts_gate.tcl];set s [read $f];close $f
set cut [string first {set per [get_property [get_clocks clk] period]} $s]
if {$cut<0} {error "cannot identify native measurement boundary"}
eval [string range $s 0 [expr {$cut-1}]]
if {abs([get_property [get_clocks clk] period]-833)>0.01} {error "unexpected root clock period"}
set clks [all_registers -clock_pins];set data [all_registers -data_pins]
foreach frame {native calibrated} {
 if {$frame eq "calibrated"} {source /work/rc_wire_cal.tcl;estimate_parasitics -placement}
 set paths [find_timing_paths -path_delay min -from $clks -to $data -group_path_count 40000 -endpoint_path_count 1 -slack_max 0 -unique_paths_to_endpoint]
 set w 1e20
 set total 0.0
 set f [open /work/ff_fit_${frame}.tsv w]
 foreach p $paths {set slack [expr {[$p slack]*1e12}];set w [expr {min($w,$slack)}];set total [expr {$total+$slack}];puts $f "$slack\t[get_full_name [get_property $p startpoint]]\t[get_full_name [$p pin]]"}
 close $f
 if {![llength $paths]} {
 set best [find_timing_paths -path_delay min -from $clks -to $data -group_path_count 1 -endpoint_path_count 1 -sort_by_slack]
 set w [expr {1e12*[[lindex $best 0] slack]}]
 }
 puts "CL19_FIT_SINGLE_FF $frame placement internal WNS $w TNS $total endpoints [llength $paths] period [get_property [get_clocks clk] period]"
}
