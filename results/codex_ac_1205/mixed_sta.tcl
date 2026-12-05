foreach lib $::env(LIBS) {read_liberty $lib}
read_db $::env(AC_FINAL_ODB)
read_sdc /work/constraint.sdc
if {$::env(C) eq "ff"} {source /work/vclk_ff.sdc}
set_clock_uncertainty 60 -setup [all_clocks]
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
read_spef $::env(AC_FINAL_SPEF)
set mode [expr {$::env(C) eq "ff" ? "min" : "max"}]
report_checks -path_delay $mode -group_path_count 2 -format full_clock_expanded > /work/$::env(DB)-$::env(C).rpt
puts "AC_MIXED_PREDICTED_STA $::env(C) worst [worst_slack -$mode]"
set f [open /work/$::env(DB)-$::env(C).tsv w]
foreach e [find_timing_paths -path_delay $mode -group_path_count 200000 -endpoint_path_count 1 -slack_max 100] {
 puts $f "[sta::time_sta_ui [$e slack]]\t[get_full_name [$e pin]]\t[get_full_name [get_property $e startpoint]]"
}
close $f
