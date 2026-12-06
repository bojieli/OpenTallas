source /work/logic_geom.tcl
puts [exec python3 /work/plan_logic.py moves]
source /work/logic_moves.tcl
detailed_placement
estimate_parasitics -placement
puts "CL92 spread TT [sta::worst_slack -max] tns [sta::total_negative_slack -max]"
report_checks -path_delay max -format full_clock_expanded -fields {capacitance slew fanout input_pin net} -group_path_count 30 -endpoint_path_count 1 -slack_max -42 > /work/logic_paths.txt
write_db /work/logic.odb
