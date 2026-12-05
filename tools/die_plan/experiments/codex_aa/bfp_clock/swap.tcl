read_db /src/5_1_grt.odb
set b [ord::get_db_block]
set a {}
foreach i [$b getInsts] {if {[[$i getMaster] getName] eq "ot_s81_cfg7_seq_bfp"} {lappend a $i}}
if {[llength $a]!=1} {error "Expected one BFP"}
set i [lindex $a 0]
set old [$i getMaster]
proc nets {i} {
 set result {}
 foreach t [$i getITerms] {
   set n [$t getNet]
   if {$n ne "NULL"} {lappend result [list [[$t getMTerm] getName] [$n getName]]}
 }
 return [lsort $result]
}
proc guides {inst} {
 set routes {}
 foreach t [$inst getITerms] {
   set n [$t getNet]
   if {$n eq "NULL" || [dict exists $routes [$n getName]]} continue
   set parts {}
   foreach g [$n getGuides] {set r [$g getBox];lappend parts [list [[$g getLayer] getName] [$r xMin] [$r yMin] [$r xMax] [$r yMax]]}
   dict set routes [$n getName] [lsort $parts]
 }
 set result {}
 dict for {n parts} $routes {lappend result [list $n $parts]}
 return [lsort $result]
}
set before [nets $i]
set before_guides [guides $i]
set before_pose [list [$i getLocation] [$i getOrient]]
if {[llength $before]<100} {error "Incomplete full-parent BFP bindings"}
read_lef -library /out/aa_bfp_real.lef
set new {}
foreach lib [[ord::get_db] getLibs] {
 set m [$lib findMaster ot_s81_cfg7_seq_bfp]
 if {$m ne "NULL"} {puts "BFP master [$lib getName]/[$m getName]";if {[$lib getName] ne [[$old getLib] getName]} {lappend new $m}}
}
if {[llength $new]!=1} {error "Missing distinct restricted BFP master"}
set new [lindex $new 0]
$i swapMaster $new
if {[[$i getMaster] getLib] ne [$new getLib] && [[[$i getMaster] getLib] getName] ne [[$new getLib] getName]} {error "Swap failed"}
if {[nets $i] ne $before} {error "BFP port net bindings changed"}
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
if {[guides $i] ne $before_guides} {error "Incident BFP guides changed"}
if {[list [$i getLocation] [$i getOrient]] ne $before_pose} {error "BFP pose changed"}
check_placement -verbose
puts "CODEX_AA unique physical BFP master with unchanged routes on [llength $before_guides] incident nets"
puts "CODEX_AA restricted BFP master with [llength $before] bound terminals preserved"
write_db /out/5_1_grt.odb
