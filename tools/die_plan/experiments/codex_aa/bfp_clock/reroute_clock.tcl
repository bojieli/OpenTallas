# PRE_DETAIL_ROUTE_TCL for a private copy of the already routed pvee6f8140 column.
# Place the output of restrict_lef.py at /work/aa_bfp_real.lef and the repository's
# post_route_drv/eco_drt_pre.tcl at /work/eco_drt_pre.tcl. The next ORFS
# detailed_route step reads all retained wires and routes the disconnected clock.
set b [ord::get_db_block]
set a {}
foreach i [$b getInsts] {if {[[$i getMaster] getName] eq "ot_s81_cfg7_seq_bfp"} {lappend a $i}}
if {[llength $a]!=1} {error "Expected one BFP"}
set i [lindex $a 0]
set old [$i getMaster]
proc aa_bfp_net_bindings {i} {
 set result {}
 foreach t [$i getITerms] {
   set n [$t getNet]
   if {$n ne "NULL"} {lappend result [list [[$t getMTerm] getName] [$n getName]]}
 }
 return [lsort $result]
}
set target [$b findNet u_bound_u_u_r0_u_s4_clk_0__ce0_tree]
if {$target eq "NULL" || [$target isSpecial] || [$target getWire] eq "NULL"} {error "Expected a normally routed parent clock"}
set before [aa_bfp_net_bindings $i]
# Clear routed access points while their original master pins still exist.
foreach it [$i getITerms] {$it clearPrefAccessPoints}
$i setPinAccessIdx -1
source /work/eco_drt_pre.tcl
if {[llength [$b getAccessPoints]]} {error "Block access points remain before BFP master replacement"}
read_lef -library /work/aa_bfp_real.lef
set new {}
foreach lib [[ord::get_db] getLibs] {
 set m [$lib findMaster ot_s81_cfg7_seq_bfp]
 if {$m ne "NULL"} {puts "BFP master [$lib getName]/[$m getName]";if {[$lib getName] ne [[$old getLib] getName]} {lappend new $m}}
}
if {[llength $new]!=1} {error "Missing distinct restricted BFP master"}
set new [lindex $new 0]
$i swapMaster $new
if {[[$i getMaster] getLib] ne [$new getLib] && [[[$i getMaster] getLib] getName] ne [[$new getLib] getName]} {error "Swap failed"}
if {[aa_bfp_net_bindings $i] ne $before} {error "BFP port net bindings changed"}
set oldlib [$old getLib]
if {[llength [$oldlib getMasters]]!=1 || [llength [$oldlib getSites]]} {error "Old macro library has other contents"}
foreach inst [$b getInsts] {
 if {[[[$inst getMaster] getLib] getName] eq [$oldlib getName]} {error "Original library remains in use"}
}
odb::dbLib_destroy $oldlib
set count 0
foreach lib [[ord::get_db] getLibs] {
 if {[$lib findMaster ot_s81_cfg7_seq_bfp] ne "NULL"} {incr count}
}
if {$count!=1} {error "Ambiguous BFP master list: $count"}
puts "CODEX_AA unique physical BFP master"
puts "CODEX_AA restricted BFP master with [llength $before] bound terminals preserved"
if {[llength $before]!=637} {error "Unexpected BFP binding census"}
odb::dbWire_destroy [$target getWire]
check_placement -verbose
puts "CODEX_AA post-route ECO prepared for canonical ORFS DRT; rerouting [$target getName]"
