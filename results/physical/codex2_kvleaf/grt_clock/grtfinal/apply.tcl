source /tools/timing_libs.tcl
ot_lib_load TT /out/libs_TT.json /work/config.mk
read_db /base/clock.odb
read_sdc /input.sdc
set_propagated_clock [all_clocks]
set block [ord::get_db_block]
set master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
set planned {}
set f [open /out/plan.tsv]
while {[gets $f line] >= 0} {
 lassign [split $line "\t"] name pin count
 dict set planned $name [list $pin $count]
}
close $f
set existing {}
set dirty {}
foreach i [$block getInsts] {
 if {[$i getPlacementStatus] eq "PLACED"} {lappend existing $i; $i setPlacementStatus FIRM}
}
set n 0
foreach inst [$block getInsts] {
 set nm [string map [list "\\" ""] [$inst getName]]
 if {![dict exists $planned $nm]} continue
 lassign [dict get $planned $nm] term count
 set dest ""
 foreach pin [$inst getITerms] {
  if {[string map [list "\\" ""] [[$pin getMTerm] getName]] eq $term} {set dest $pin; break}
 }
 if {$dest eq ""} {error "clock pin unavailable $nm $term"}
 set net [$dest getNet]
 dict set dirty [$net getName] 1
 set box [$dest getBBox]
 set cx [expr {([$box xMin]+[$box xMax])/2}]
 set cy [expr {([$box yMin]+[$box yMax])/2}]
 incr n
 for {set j 1} {$j <= $count} {incr j} {
  set cell [odb::dbInst_create $block $master kvclk_r3_${n}_$j]
  $cell setLocation [expr {$cx+($j-1)*[$master getWidth]}] $cy
  $cell setPlacementStatus PLACED
  [$cell findITerm A] connect $net
  set net [odb::dbNet_create $block kvclk_r3_net_${n}_$j]
  $net setSigType CLOCK
  dict set dirty [$net getName] 1
  [$cell findITerm Y] connect $net
 }
 $dest disconnect
 $dest connect $net
}
if {$n != [dict size $planned]} {error "matched $n of [dict size $planned]"}
puts "APPLIED $n sinks"
source /pg.tcl
ot_pg_connect_all clock_eco
ot_pg_require_bound clock_eco
detailed_placement -incremental -use_diamond_legalizer -max_displacement {120 120}
foreach i $existing {$i setPlacementStatus PLACED}
check_placement -verbose
puts "PLACEMENT_PASS_FULL frozen_existing [llength $existing]"
set file [open /out/dirty.txt w]
puts $file [join [lsort [dict keys $dirty]] "\n"]
close $file
write_db /out/placed.odb
foreach name [dict keys $dirty] {grt::add_net_to_route [$block findNet $name]}
global_route -allow_congestion -congestion_iterations 30 -congestion_report_file /out/congestion.rpt
write_guides /out/clock.guide
write_db /out/clock.odb
puts CLOCK_ROUTE_COMPLETE
