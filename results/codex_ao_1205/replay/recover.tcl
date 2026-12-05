read_db kit/qfd_qc_su_lane_w_l1/6_final.odb
write_verilog -remove_cells {TAPCELL* FILLER*} kit/qfd_qc_su_lane_w_l1/6_final.v
extract_parasitics -ext_model_file pdk/rcx_patterns.rules
write_spef kit/qfd_qc_su_lane_w_l1/6_final.spef
puts AO_EXTRACT_COMPLETE
exit
