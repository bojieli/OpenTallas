set block [ord::get_db_block]
set target [$block findInst u_bound.u_u_e13]
set pin [$target findITerm io_e]
set old [$pin getNet]
set master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
set buf [odb::dbInst_create $block $master codex_io_e_launch_clock]
set net [odb::dbNet_create $block codex_io_e_launch_clock_out]
$net setSigType CLOCK
set locked [$old isDoNotTouch]
if {$locked} {$old setDoNotTouch 0}
$pin disconnect
$pin connect $net
[$buf findITerm A] connect $old
[$buf findITerm Y] connect $net
if {$locked} {$old setDoNotTouch 1}
foreach supply {VDD VSS} {[$buf findITerm $supply] connect [$block findNet $supply]}
set box [$pin getBBox]
set bbox [$target getBBox]
set x [expr {[$bbox xMax] + 2000}]
set y [expr {([$box yMin]+[$box yMax])/2}]
$buf setLocation $x $y
$buf setPlacementStatus PLACED
puts "CODEX_CLOCK [$old getName] -> [$buf getName] -> [$target getName]/io_e"
