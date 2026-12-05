set pdk /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach kind {AO OA SIMPLE} {
  read_liberty $pdk/asap7sc7p5t_${kind}_${vt}_FF_nldm_211120.lib.gz
 }
 foreach f [glob /nomcap/*_${vt}_FF*] {read_liberty $f}
}
read_liberty /libs/ot_sram_1r1w2c_128x64_m1_ff.lib
foreach lane {2 3} {read_liberty /work/qfd_qc_su_lane_w_l${lane}_ff.lib}
read_verilog /work/parent9/6_final.v
foreach lane {0 1} {read_verilog [lindex [glob /work/qfd_qc_su_lane_w_l${lane}__*/6_final.v] 0]}
link_design slw_su_l0__cl1a1c1f8f
read_spef /work/parent9/6_final.spef
foreach lane {0 1} {read_spef -path u_bound.u_lane$lane [lindex [glob /work/qfd_qc_su_lane_w_l${lane}__*/6_final.spef] 0]}
read_sdc /work/parent9/constraint.sdc
read_sdc /work/parent9/core_taps_ff.sdc
set_propagated_clock [all_clocks]
foreach lane {0 1} {
 set pins [get_pins -of_objects [get_cells u_bound.u_lane$lane] -filter {name =~ c_i*}]
 puts "AF bus lane=$lane pins=[llength $pins]"
 if {[llength $pins]!=760} {error "incomplete c_i bus"}
 report_checks -through $pins -path_delay min -group_path_count 1 -format full_clock_expanded -digits 4
}
exit
