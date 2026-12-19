set base /work/run/results/asap7/dp_UNIT/base
set ::env(RESULTS_DIR) $base
set cap [expr {[info exists ::env(DPLH_CAP)] ? $::env(DPLH_CAP) : "200"}]
read_db $base/3_4_place_resized.odb
puts "DPLH read_db done [clock seconds]"
source /work/face_flops_release.tcl
source /work/[expr {[info exists ::env(DPLH_UNSTICK)] ? $::env(DPLH_UNSTICK) : "dpl_unstick.tcl"}]
puts "DPLH unstick done [clock seconds]"
if {[info exists ::env(DPLH_DEBUG)]} { foreach {g l} $::env(DPLH_DEBUG) { set_debug_level DPL $g $l } }
set mode [expr {[info exists ::env(DPLH_MODE)] ? $::env(DPLH_MODE) : "-use_diamond_legalizer"}]
puts "DPLH detailed_placement $mode cap=$cap [clock seconds]"
if {$cap eq "full"} { detailed_placement {*}$mode } else { detailed_placement {*}$mode -max_displacement "$cap $cap" }
puts "DPLH done [clock seconds]"
# the placement is written BEFORE the check so a failed check (DPL-0033 after a non-converged negotiation) does not lose 4-5 h of work;
# the unchecked odb is evidence only, never a kit input.  S81-SVC-OWNER 12-19: gw_t1 ran 17,379 s, DPL-0701, then check failed and nothing was written.
write_db $base/3_5_place_dp_UNCHECKED.odb
puts "DPLH unchecked written [clock seconds]"
check_placement -verbose
puts "DPLH check done [clock seconds]"
write_db $base/3_5_place_dp.odb
puts "DPLH written [clock seconds]"
exit
