set t [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow DESIGN_CONFIG=/work/config.mk print-BC_LIB_FILES}]
foreach line [split $t \n] {
  if {[regexp {^BC_LIB_FILES\s*[:=]\s*(.*)$} $line -> libs]} {
    foreach l $libs {read_liberty $l}
  }
}
read_db $::env(ODB)
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set fh [open /work/config.mk]
foreach line [split [read $fh] \n] {
  if {[regexp {^export (OT_VCLK_FF|OT_VCLK_TT) = (\S+)} $line -> k v]} {set ::env($k) $v}
}
close $fh
source /work/vclk_corner.tcl
ot_vclk_bind ff
source /work/setRC_rcx.tcl
source /work/rc_wire_cal.tcl
estimate_parasitics -placement
puts [format "CL92 calibrated placement FF raw %.3f tns %.3f" [sta::worst_slack -min] [sta::total_negative_slack -min]]
set_false_path -hold -from [all_inputs]
set_false_path -hold -to [all_outputs]
puts [format "CL92 calibrated placement FF internal %.3f tns %.3f" [sta::worst_slack -min] [sta::total_negative_slack -min]]
report_checks -path_delay min -format full_clock_expanded -group_path_count 2 > /work/$::env(FF_REPORT)
