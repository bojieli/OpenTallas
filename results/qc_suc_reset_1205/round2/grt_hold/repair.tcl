set base [lindex [glob /kit/run/results/asap7/*/base] 0]
set plat /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach f [glob $plat/*_${vt}_FF*] {
    if {$vt ne "RVT" && [string match *SEQ* $f]} { continue }
    set alt /kit/nomcap/[file tail $f]
    if {[file exists $alt]} { set f $alt }
    read_liberty $f
  }
}
foreach f [glob /kit/macros/*_ff.lib] {read_liberty $f}
read_db $base/5_1_grt.odb
read_sdc $base/5_1_grt.sdc
set_propagated_clock [all_clocks]
source /kit/vclk_corner.tcl
ot_vclk_bind ff
source /kit/setRC_rcx.tcl
set blk [ord::get_db_block]
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
set config {
  {u_bound.u_rst_in/q$_DFF_P_} 4
  {u_bound.u_run_in/q$_DFF_P_} 4
  {u_bound.u_cland_origin/s0$_SDFF_PN0_} 2
}
proc timing {stage} {
  global config
  estimate_parasitics -global_routing
  foreach {sink num} $config {
    set p [get_pins -of_objects [get_cells $sink] -filter "name == D"]
    if {[llength $p]!=1} {error "missing target $sink"}
    set id [string map {/ _} $sink]
    report_checks -to $p -path_delay min -digits 3 > /out/${stage}_${id}.txt
  }
  report_checks -path_delay min -digits 3 > /out/${stage}_all.txt
}
read_guides $base/route.guide
timing before
set dirty {}
set frozen {}
foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] eq "PLACED"} {lappend frozen $i; $i setPlacementStatus FIRM}
}
set n 0
foreach {sink count} $config {
    incr n
    set i [$blk findInst $sink]
    set pin [$i findITerm D]
    set drive [$pin getNet]
    lappend dirty [$drive getName]
    lassign [$i getLocation] x y
    for {set j 0} {$j<$count} {incr j} {
        set b [odb::dbInst_create $blk $master codex_hb_${n}_$j]
        set net [odb::dbNet_create $blk codex_hn_${n}_$j]
        [$b findITerm A] connect $drive
        [$b findITerm Y] connect $net
        $b setOrient [$i getOrient]
        $b setLocation [expr {$x+($j+1)*700}] $y
        $b setPlacementStatus PLACED
        lappend dirty [$net getName]
        set drive $net
    }
    $pin disconnect
    $pin connect $drive
}
detailed_placement
check_placement
foreach i $frozen {$i setPlacementStatus PLACED}
global_connect
write_db /out/hold_placed.odb
puts "LOCAL_GUIDES $dirty"
set_nets_to_route $dirty
global_route -allow_congestion
set bad {}
foreach name $dirty {
    set net [$blk findNet $name]
    if {![llength [$net getGuides]]} {lappend bad $name}
}
puts "LOCAL_ZERO_GUIDES $bad"
write_guides /out/route.guide
write_db /out/hold_grt.odb
timing after
