set base [lindex [glob /kit/run/results/asap7/*/base] 0]
read_db $base/3_place.odb
set blk [ord::get_db_block]
set plat /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach f [glob $plat/*_${vt}_TT*] {
    if {$vt ne "RVT" && [string match *SEQ* $f]} {continue}
    set alt /kit/nomcap/[file tail $f]
    if {[file exists $alt]} {set f $alt}
    read_liberty $f
  }
}
foreach f [glob /kit/macros/*_tt.lib] {read_liberty $f}
read_sdc $base/3_place.sdc
unset_propagated_clock [all_clocks]
source /kit/setRC_rcx.tcl
source /kit/rc_wire_cal.tcl
set sinkName {u_bound.u_u_suvm_u_vm8q_u_rsl1.q$_DFF_P_}
set sink [$blk findInst $sinkName]
set tap [$blk findInst place180993]
if {$sink eq "NULL" || $tap eq "NULL"} {error "checkpoint instance mismatch"}
proc reports {stage} {
  global sinkName
  estimate_parasitics -placement
  set target [get_pins -of_objects [get_cells $sinkName] -filter "name == D"]
  report_checks -to $target -path_delay max -digits 3 > /out/${stage}_capture.txt
  set launch [get_pins -of_objects [get_cells $sinkName] -filter "name == QN"]
  report_checks -from $launch -path_delay max -digits 3 > /out/${stage}_launch.txt
  report_checks -path_delay max -digits 3 > /out/${stage}_overall.txt
}
set pin [$sink findITerm D]
set net [$pin getNet]
set tapnet [[$tap findITerm Y] getNet]
# Check the bypassed logic is exclusively noninverting buffers, in actual net order.
set walk $net
set bypass {}
while {$walk ne $tapnet} {
  set drivers {}
  foreach it [$walk getITerms] {
    if {[$it getIoType] eq "OUTPUT"} {lappend drivers [$it getInst]}
  }
  if {[llength $drivers] != 1} {error "ambiguous driver"}
  set driver [lindex $drivers 0]
  if {![string match BUF* [[$driver getMaster] getName]] || [$driver getName] in $bypass} {error "non-buffer or cycle"}
  lappend bypass [$driver getName]
  set walk [[$driver findITerm A] getNet]
}
puts "BYPASS $bypass"
puts "SITES sink=[$sink getLocation] tap=[$tap getLocation] dbu=[$blk getDbUnitsPerMicron]"
$pin disconnect
$pin connect $tapnet
lassign [$tap getLocation] x y
$sink setPlacementStatus PLACED
$sink setLocation 508000 326000
set helper [odb::dbInst_create $blk [[$blk findInst wire272968] getMaster] codex_tap_buf]
set hnet [odb::dbNet_create $blk codex_tap_net]
[$helper findITerm A] connect $tapnet
[$helper findITerm Y] connect $hnet
$pin disconnect
$pin connect $hnet
$helper setLocation 450000 327000
$helper setPlacementStatus PLACED
set first [$blk findInst wire272968]
set gate [$first findITerm A]
set outnet [[$sink findITerm QN] getNet]
if {[$gate getNet] ne $outnet} {error "unexpected buffer branch"}
set master [$first getMaster]
set driverNet $outnet
set i 0
foreach {xx yy} {545000 326000 596000 320000 604000 250000 604000 185000 604000 120000 609000 55000 675000 55000 733000 55000} {
    incr i
    set cell [odb::dbInst_create $blk $master codex_rsl_buf_$i]
    set next [odb::dbNet_create $blk codex_rsl_net_$i]
    [$cell findITerm A] connect $driverNet
    [$cell findITerm Y] connect $next
    $cell setOrient R0
    $cell setLocation $xx $yy
    $cell setPlacementStatus PLACED
    puts "REPEATER $i $xx $yy"
    set driverNet $next
}
$gate disconnect
$gate connect $driverNet
set sc [$blk findInst {u_bound.u_u_suvm_u_vm8q_u_rsc.q$_DFF_P_}]
set scD [$sc findITerm D]
if {[[$scD getNet] getName] ne [[[[$blk findInst place180988] findITerm Y] getNet] getName]} {error "unexpected rsc fanin"}
lassign [$sc getLocation] lastX lastY
puts "RSC OLD $lastX $lastY"
$scD disconnect
$scD connect $hnet
$sc setPlacementStatus PLACED
$sc setLocation 508500 326000
set scQ [$sc findITerm QN]
set lastNet [$scQ getNet]
set drive [odb::dbNet_create $blk codex_sc_launch]
$scQ disconnect
$scQ connect $drive
set j 0
foreach {xx yy} {544000 326000 595000 320000 603000 250000 603000 185000 603000 120000 608000 55000} {
    incr j
    set b [odb::dbInst_create $blk $master codex_sc_buf_$j]
    set n [expr {$j == 6 ? $lastNet : [odb::dbNet_create $blk codex_sc_net_$j]}]
    [$b findITerm A] connect $drive
    [$b findITerm Y] connect $n
    $b setLocation $xx $yy
    $b setPlacementStatus PLACED
    set drive $n
}
detailed_placement
check_placement
reports repeat
set scCell [get_cells [$sc getName]]
report_checks -from [get_pins -of_objects $scCell -filter "name == QN"] -digits 3 > /out/sc_launch.txt
report_checks -to [get_pins -of_objects $scCell -filter "name == D"] -digits 3 > /out/sc_capture.txt
write_db /out/repeat.odb
