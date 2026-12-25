read_liberty /home/ubuntu/.cache/opentallas/asap7_nldm/asap7sc7p5t_AO_RVT_FF_nldm_211120.lib.gz
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/tools/die_plan/nomcap_libs/asap7sc7p5t_INVBUF_RVT_FF_nldm_220122.lib.gz
read_liberty /home/ubuntu/.cache/opentallas/asap7_nldm/asap7sc7p5t_OA_RVT_FF_nldm_211120.lib.gz
read_liberty /home/ubuntu/.cache/opentallas/asap7_nldm/asap7sc7p5t_SIMPLE_RVT_FF_nldm_211120.lib.gz
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/tools/die_plan/nomcap_libs/asap7sc7p5t_SEQ_RVT_FF_nldm_220123.lib.gz
read_liberty /home/ubuntu/.cache/opentallas/asap7_nldm/asap7sc7p5t_DFFHQNH2V2X_RVT_FF_nldm_FAKE.lib
read_liberty /home/ubuntu/.cache/opentallas/asap7_nldm/asap7sc7p5t_DFFHQNV2X_RVT_FF_nldm_FAKE.lib
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/lanelibs/qfd_qc_su_lane_w_l4_ff.lib
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/lanelibs/qfd_qc_su_lane_w_l5_ff.lib
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/lanelibs/qfd_qc_su_lane_w_l6_ff.lib
read_liberty /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/lanelibs/qfd_qc_su_lane_w_l7_ff.lib
read_verilog /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/sle_su_l1__clc6d66f5b__ax_99885276b8/6_final.v
link_design sle_su_l1__clc6d66f5b
read_spef /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/sle_su_l1__clc6d66f5b__ax_99885276b8/6_final.spef
source /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcviews/sle_su_l1__clc6d66f5b__ax_99885276b8/6_final.sdc
set_propagated_clock [all_clocks]
set cores [get_cells {u_bound.u_lane*}]
set pins {}
foreach c $cores { foreach p [get_pins [get_full_name $c]/*] { if {[get_property $p direction] == "input"} { lappend pins $p } } }
puts "LANE_INPUT_PINS [llength $pins]"
report_checks -path_delay min -to $pins -slack_max 100 -format end -group_path_count 200000 -endpoint_path_count 1 > /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/sle_su_l1__clc6d66f5b__ax_99885276b8/lane_hold_ends.rpt
report_checks -path_delay min -to $pins -slack_max 0 -format full_clock_expanded -group_path_count 3 > /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/sle_su_l1__clc6d66f5b__ax_99885276b8/lane_hold_worst3.rpt
report_checks -path_delay min -slack_max 0 -format end -group_path_count 3000 -endpoint_path_count 1 > /srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/sle_su_l1__clc6d66f5b__ax_99885276b8/all_hold_neg_ends.rpt
report_wns -min
puts DONE
