source /helpers/libs.tcl
read_db /src/5_1_grt.odb
read_sdc /work/constraint.sdc
set_routing_layers -signal M2-M8
set b [ord::get_db_block]
set f [open /out/all_names.txt];set names [split [string trim [read $f]] "\n"];close $f
set seen {}
set f [open /out/selected.seg]
while {[gets $f line]>=0} {
 if {$line eq "(" || $line eq ")" || [llength [split $line]]!=1 || $line eq ""} continue
 lappend seen $line
}
close $f
if {[lsort $seen] ne [lsort $names]} {error "Selected segment names differ from requested nets"}
global_route -start_incremental -allow_congestion
if {![grt::have_routes]} {error "Saved full route map unavailable"}
read_global_route_segments /out/selected.seg
global_route -end_incremental -allow_congestion -verbose -congestion_report_file /out/whole_congestion.rpt
check_placement -verbose
write_guides /out/route.guide
write_db /out/5_1_grt.odb
puts "CODEX_AA merged [llength $names] physically re-routed nets into complete column"
