foreach f [glob pdk/asap7sc7p5t_{AO,OA,SIMPLE}_{RVT,LVT,SLVT}_TT_*.lib.gz ../CODEX-AF/norm_nomcap/*_TT_*.lib.gz] { read_liberty $f }
read_liberty ../CODEX-AF/n3libs/ot_sram_1r1w2c_128x64_m1_tt.lib
read_verilog {kit/slw_su_l0__cl1a1c1f8f/6_final.v}
read_verilog {kit/qfd_qc_su_lane_w_l0/6_final.v}
read_verilog {kit/qfd_qc_su_lane_w_l1/6_final.v}
read_verilog {kit/qfd_qc_su_lane_w_l2/6_final.v}
read_verilog {kit/qfd_qc_su_lane_w_l3/6_final.v}
link_design slw_su_l0__cl1a1c1f8f
read_spef -path {u_bound.u_lane0} {stitch/qfd_qc_su_lane_w_l0.core.spef}
read_spef -path {u_bound.u_lane1} {stitch/qfd_qc_su_lane_w_l1.core.spef}
read_spef -path {u_bound.u_lane2} {stitch/qfd_qc_su_lane_w_l2.core.spef}
read_spef -path {u_bound.u_lane3} {stitch/qfd_qc_su_lane_w_l3.core.spef}
read_spef {stitch/die.core.spef}
read_spef {stitch/stitch.spef}
read_sdc kit/slw_su_l0__cl1a1c1f8f/constraint.sdc
set_clock_uncertainty -setup 0 [all_clocks]
set_propagated_clock [all_clocks]
set delay max
# A diagnostic copy of the fully constrained session: remove top-level IO-start and
# IO-end checks, retaining every register-to-register timing path and clock edge.
set_false_path -from [all_inputs -no_clocks]
set_false_path -to [all_outputs]
puts "AO_REGS [llength [all_registers]]"
proc measure {tag args} {
 global delay
 set p [lindex [find_timing_paths {*}$args -path_delay $delay -group_path_count 1 -sort_by_slack] 0]
 set sp [get_property $p startpoint]
 set ep [get_property $p endpoint]
 if {[$sp is_top_level_port] || [$ep is_top_level_port]} {error "non-internal $tag"}
 puts "AO_SLACK $tag [get_property $p slack] [get_full_name $sp] [get_full_name $ep]"
}
foreach lane {0 1 2 3} {
 set pins [get_pins -of_objects [get_cells u_bound.u_lane$lane] -filter {name =~ c_i*}]
 if {[llength $pins]!=760} {error "missing lane $lane pins"}
 measure DATA$lane -through $pins
}
measure INTERNAL
report_checks -path_delay $delay -sort_by_slack -group_path_count 4 -format full_clock_expanded -digits 4
set failing [find_timing_paths -path_delay $delay -slack_max 0 -group_path_count 100000 -endpoint_path_count 1 -sort_by_slack]
foreach p $failing {
 set s [get_property $p slack]
 if {$s>=0} continue
 puts "AO_VIOL $s [get_full_name [get_property $p startpoint]] [get_full_name [get_property $p endpoint]]"
}
puts AO_STA_COMPLETE
exit
