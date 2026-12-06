read_db /base/quant.odb
set block [ord::get_db_block]
set master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
set planned {}
set f [open /out/plan.tsv]
while {[gets $f line] >= 0} {
 lassign [split $line "\t"] name pin count
 dict set planned $name [list $pin $count]
}
close $f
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
 set box [$dest getBBox]
 set cx [expr {([$box xMin]+[$box xMax])/2}]
 set cy [expr {([$box yMin]+[$box yMax])/2}]
 incr n
 for {set j 1} {$j <= $count} {incr j} {
  set cell [odb::dbInst_create $block $master kvclk_r2_${n}_$j]
  $cell setLocation [expr {$cx+($j-1)*[$master getWidth]}] $cy
  $cell setPlacementStatus PLACED
  [$cell findITerm A] connect $net
  set net [odb::dbNet_create $block kvclk_r2_net_${n}_$j]
  $net setSigType CLOCK
  [$cell findITerm Y] connect $net
 }
 $dest disconnect
 $dest connect $net
}
if {$n != [dict size $planned]} {error "matched $n of [dict size $planned]"}
puts "APPLIED $n sinks"
global_connect
detailed_placement -incremental -use_diamond_legalizer -max_displacement {120 120}
check_placement -verbose
write_db /out/residual.odb
puts QUANT_PLACEMENT_PASS
