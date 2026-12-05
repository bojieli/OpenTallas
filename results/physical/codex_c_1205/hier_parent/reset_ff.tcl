foreach f $::env(LIBS) {read_liberty $f}
read_db $::env(INPUT_DB)
read_sdc /base/constraint.sdc
source /base/core_taps_ff.sdc
source /base/setRC_rcx.tcl
estimate_parasitics -placement
set ends [get_pins {u_west.u_cland_ft6_i/rst_xn*}]
if {[llength $ends]!=35} {error "recognized [llength $ends] ft6 targets"}
puts "FT6_RAW_BEGIN $::env(TAG)"
report_checks -to $ends -path_delay min -fields {slew cap fanout} -digits 3 -format full_clock_expanded
puts "FT6_RAW_END $::env(TAG)"
