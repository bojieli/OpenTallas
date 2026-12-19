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
exit
