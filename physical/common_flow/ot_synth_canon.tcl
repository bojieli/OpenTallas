# NETLIST-CANON-1129 (C-PLACE-NONDETERMINISM): the kit's SYNTH_SCRIPT.  Runs the flow's own synth.tcl unchanged, then
# rewrites $RESULTS_DIR/1_2_yosys.v canonically (ot_netlist_canon.py: auto names from structure, sorted statements),
# so the same RTL + settings give a byte-identical netlist and global placement starts from the same point.
# OT_NETLIST_CANON=0 keeps the raw yosys netlist.  The canonicalizer never fails synthesis (NETLIST-CANON SKIPPED line).
# LSG-BG: the LEC guidance emitter runs beside synthesis (detached), not inside canonicalize
set ot_lsgbg_tcl [file join [file dirname [file normalize [info script]]] ot_lec_synth_guidance_bg.tcl]
set ot_lsgbg_on [file isfile $ot_lsgbg_tcl]
if {$ot_lsgbg_on} { source $ot_lsgbg_tcl; ot_lsgbg_start }
source $::env(SCRIPTS_DIR)/synth.tcl
if {![info exists ::env(OT_NETLIST_CANON)] || $::env(OT_NETLIST_CANON) ne "0"} {
  set ot_nc_py [expr {[info exists ::env(PYTHON_EXE)] && $::env(PYTHON_EXE) ne "" ? $::env(PYTHON_EXE) : "python3"}]
  set ot_nc_tool [file join [file dirname [file normalize [info script]]] ot_netlist_canon.py]
  if {[catch {exec $ot_nc_py $ot_nc_tool $::env(RESULTS_DIR)/1_2_yosys.v} ot_nc_out]} {
    puts "NETLIST-CANON SKIPPED: $ot_nc_out"
  } else {
    puts $ot_nc_out
  }
}
if {$ot_lsgbg_on} { ot_lsgbg_join }
