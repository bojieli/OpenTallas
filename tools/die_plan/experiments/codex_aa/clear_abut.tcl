read_db /base/5_1_grt.odb
source /tools/abut_nets.tcl
set nfix 0
set previous 0
set removed [open /out/cleared.tsv w]
foreach n [ot_abut_nets] {
 set guides [$n getGuides]
 if {![llength $guides]} {incr previous;continue}
 if {[llength [$n getBTerms]] || [$n getITermCount]!=2} {error "Unexpected loads on direct master pins: [$n getName]"}
 puts $removed [join [list [$n getName] [llength $guides]] "\t"]
 $n clearGuides
 incr nfix
}
close $removed
if {$nfix!=419 || $previous!=823} {error "Wrong guide populations: $nfix/$previous"}
puts "CODEX_AA cleared stale GRT guides on $nfix reconnected physical macro pairs, $previous original abutted pairs already unguided"
check_placement -verbose
write_db /out/5_1_grt.odb
