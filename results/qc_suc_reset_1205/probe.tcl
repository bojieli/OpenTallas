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
set tap [$blk findInst place180997]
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
reports base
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
$sink setLocation $x $y
detailed_placement
check_placement
puts "LEGALIZED sink=[$sink getLocation]"
reports eco
