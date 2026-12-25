read_db /w/5_2_route.odb
drt::check_drc -output_file /w/B_standalone.rpt
puts "ARGS step_dr: [info args drt::step_dr]"
puts "CMDS: [lsort [info commands drt::*]]"
