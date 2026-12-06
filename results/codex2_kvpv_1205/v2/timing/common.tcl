set c [string tolower $corner]
set rows [exec python3 -c {
import json,sys
r=json.load(open("/work/postcts_gate_"+sys.argv[1]+".libraries.json"))
print("\n".join(f["path"]+" "+f["sha256"] for f in r["libraries"]))
} $c]
foreach line [split $rows \n] {
 lassign $line lib checksum
 if {[lindex [exec sha256sum $lib] 0] ne $checksum} {error "lib mismatch $lib"}
 set fit [file join /work/.busfit [file tail $lib]]
 if {[file exists $fit]} {
  set f [open $fit]; set hdr [gets $f]; close $f
  if {[string first $checksum $hdr] >= 0} {set lib $fit}
 }
 read_liberty $lib
}
read_db $odb_file
read_sdc /work/constraint.sdc
if {$c eq "ff"} {
 set f [open /work/constraint.sdc]; set s [read $f]; close $f
 if {[string match "*# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc*" $s]} {read_sdc /work/core_taps_ff.sdc}
}
set virtual {}; set real {}
foreach clk [all_clocks] {if {[llength [get_property $clk sources]]} {lappend real $clk} else {lappend virtual $clk}}
if {[llength $virtual] != 1} {error "unexpected vclks"}
set_clock_latency -source [expr {$c eq "ff" ? 202.5 : 250.0}] $virtual
set_propagated_clock $real
set ::env(LAYER_PARASITICS_FILE) /work/setRC_rcx.tcl
set ::env(OT_RC_SIGNAL_SCALE) 1.1
source /work/setRC_rcx.tcl
source /work/rc_signal_adjust.tcl
proc measure {stage} {
 global c
 if {![grt::have_routes]} {error "Missing routes"}
 estimate_parasitics -global_routing
 ot_rc_signal_table
 set ws [expr {[sta::worst_slack_cmd max]*1e12}]
 set internal {}
 foreach pe [find_timing_paths -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 1] {lappend internal [expr {[$pe slack]*1e12}]}
 if {![llength $internal]} {error "no internal endpoints"}
 set f [open /eco/${stage}_${c}.tsv w]; puts $f "setup_ps\tinternal_hold_ps"; puts $f "$ws\t[tcl::mathfunc::min {*}$internal]"; close $f
 puts "KVPV measured $stage $c setup $ws internal_hold $internal"
 if {$c eq "tt"} {
  source /work/tt_path_dump.tcl
  ot_tt_path_dump /eco/${stage}_paths.tsv 500
 }
}
