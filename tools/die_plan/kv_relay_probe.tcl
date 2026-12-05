# kv_relay_probe.tcl: one probe ARM on one kit stage database; prints  KVR_ARM <arm> wns tns nfail relays links
# Env: ODB SDC OUT ARM (base | relay<L> | mc<N> (setup N to macro inputs) | bm<N> (u_boot self-test regs) | combos with _)  KVR_SINK (macro|all, default macro)  KVR_ROOT_RE (default .*)
# Frame = kv_path_census.tcl (kit TT libs, setRC_rcx.tcl, placement parasitics); repair_design after relays so the new hops are buffered.
source [file join [file dirname [info script]] kv_relay_insert.tcl]
proc pc_tt_libs {} {
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-TC_LIB_FILES"}]
  foreach line [split $output \n] { if {[regexp {^TC_LIB_FILES\s*[:=]\s*(.*)$} $line -> v]} { return [regexp -all -inline {\S+} $v] } }
  error "missing TC_LIB_FILES"
}
foreach f [pc_tt_libs] { read_liberty $f }
read_db $::env(ODB)
read_sdc $::env(SDC)
source /work/setRC_rcx.tcl
set arm $::env(ARM)
set sink [expr {[info exists ::env(KVR_SINK)] ? $::env(KVR_SINK) : "macro"}]
set rre [expr {[info exists ::env(KVR_ROOT_RE)] ? $::env(KVR_ROOT_RE) : ".*"}]
set nrel 0; set nl 0
if {[regexp {relay(\d+)} $arm -> L]} {
  lassign [ot_kvr_insert [ord::get_db_block] $L $sink $rre 60] nl nrel
  puts "KVR_INSERT links $nl relays $nrel"
  estimate_parasitics -placement
  catch {repair_design}
}
estimate_parasitics -placement
if {[regexp {mc(\d+)} $arm -> N]} {
  set cells {}
  foreach i [[ord::get_db_block] getInsts] {
    if {![[$i getMaster] isBlock]} continue
    foreach c [get_cells -quiet [$i getName]] { lappend cells $c }
  }
  if {[llength $cells]} { set_multicycle_path $N -setup -to $cells; puts "KVR_MCP $N macros [llength $cells]" }
}
if {[regexp {bm(\d+)} $arm -> N]} {
  # slow control: the boot self-test registers (u_boot*) are written once per boot, N-cycle setup between them
  set cells {}
  foreach i [[ord::get_db_block] getInsts] {
    if {[string match "*.u_boot.*" [$i getName]] && [string match "*DFF*" [[$i getMaster] getName]]} { foreach c [get_cells -quiet [$i getName]] { lappend cells $c } }
  }
  if {[llength $cells]} { set_multicycle_path $N -setup -from $cells -to $cells; puts "KVR_BMC $N regs [llength $cells]" }
}
set wns [sta::worst_slack -max]; set tns [sta::total_negative_slack -max]
set nf [llength [find_timing_paths -path_delay max -group_path_count 100000 -slack_max -42 -unique_paths_to_endpoint]]
puts [format "KVR_ARM %s wns %.2f tns %.2f nfail %d relays %d links %d" $arm $wns $tns $nf $nrel $nl]
foreach pe [find_timing_paths -path_delay max -group_path_count 6 -unique_paths_to_endpoint -sort_by_slack] {
  puts [format "KVR_WORST %.1f %s -> %s" [sta::time_sta_ui [$pe slack]] [get_full_name [get_property $pe startpoint]] [get_full_name [$pe pin]]]
}
exit 0
