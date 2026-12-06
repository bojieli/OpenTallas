set corner ff
set odb_file /seed/legal.odb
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
estimate_parasitics -placement
set f [open /out/ff_violations.tsv w]
set paths [find_timing_paths -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 100000 -endpoint_path_count 1 -slack_max 0]
foreach p $paths {
 puts $f "[get_full_name [get_property $p startpoint]]\t[get_full_name [get_property $p endpoint]]\t[expr {[$p slack]*1e12}]"
}
close $f
report_checks -path_delay min -from [all_registers -clock_pins] -to [all_registers -data_pins] -group_path_count 10 -endpoint_path_count 1 -fields {cap slew fanout} -format full_clock_expanded > /out/ff_checks.rpt
