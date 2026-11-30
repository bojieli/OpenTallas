set ::env(SP_ODB) /kit/run/results/asap7/dp_sle_ctl__cla4f6f12f/base/4_cts.odb
set ::env(SP_OUT) /rev
set ::env(SP_NPATH) 1
read_db $::env(SP_ODB)
source /rev/stage_paths.tcl
puts "CRPR enabled=[sta::crpr_enabled] mode=[sta::crpr_mode]"
set a [get_pins -hierarchical -filter {full_name =~ *chd_q*/CLK}]
puts "npins [llength $a]"
proc show {tag} {
  puts "=== $tag"
  set blk [ord::get_db_block]
  foreach pe [find_timing_paths -path_delay max -through [get_nets -of_objects [get_ports clk_t350]] -group_path_count 1] {}
}
# same-tap pair: flops clocked from clk_t350
set ffs [get_fanout -from [get_ports clk_t350] -flat -endpoints_only -trace_arcs all]
set ck {}
foreach p $ffs { if {[string match */CLK [get_full_name $p]]} { lappend ck $p } }
puts "t350 sinks [llength $ck]"
set cells {}
foreach p $ck { lappend cells [$p instance] }
report_checks -path_delay max -from $cells -to $cells -format full_clock_expanded -digits 2 -fields {capacitance slew fanout}
puts "=== crpr off"
set sta_crpr_enabled 0
report_checks -path_delay max -from $cells -to $cells -format full_clock_expanded -digits 2
set sta_crpr_enabled 1
puts "=== mode same_transition / same_pin"
foreach m {same_pin same_transition} { set sta_crpr_mode $m; puts "mode $m"; report_checks -path_delay max -from $cells -to $cells -format full_clock_expanded -digits 2 }
puts "=== hold"
report_checks -path_delay min -from $cells -to $cells -format full_clock_expanded -digits 2
