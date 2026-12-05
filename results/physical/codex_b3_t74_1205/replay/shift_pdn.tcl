set block [ord::get_db_block]
set macro [$block findInst u_bound.u_u_lf4_u_ve_u_m]
if {$macro eq "NULL"} {error "missing ve_m"}
set old_pos [$macro getLocation]
set old_status [$macro getPlacementStatus]
if {$old_pos ne {70308 103716}} {error "unexpected macro location $old_pos"}
$macro setPlacementStatus PLACED
$macro setLocation [expr {[lindex $old_pos 0]-4320}] [lindex $old_pos 1]
$macro setPlacementStatus $old_status
set bbox [$macro getBBox]
set left [$bbox xMin]
set bottom [$bbox yMin]
set top [$bbox yMax]
set repaired {}
foreach i [$block getInsts] {
    if {[[$i getMaster] isBlock]} continue
    set b [$i getBBox]
    if {[$b xMax]<=$left || [$b xMin]>=$left+4320 || [$b yMax]<=$bottom || [$b yMin]>=$top} continue
    set status [$i getPlacementStatus]
    lassign [$i getLocation] x y
    lappend repaired [list $i $status]
    $i setPlacementStatus PLACED
    $i setLocation [expr {$x-4320-([$b xMax]-[$b xMin])}] $y
}
puts "SHIFT macro [$macro getName] $old_pos -> [$macro getLocation]; displaced cells [llength $repaired]"
detailed_placement
check_placement
foreach rec $repaired {lassign $rec i old; $i setPlacementStatus $old}
proc obs_geometry {o} {
    set b [$o getBBox]
    return [list [[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
}
set old_ids {};set old_keys {}
foreach o [$block getObstructions] {
    dict set old_ids [$o getId] [obs_geometry $o]
    dict incr old_keys [obs_geometry $o]
}
set signal_nets_before [llength [$block getNets]]
pdngen -ripup
source [file join $::env(OT_T74_KIT) pdn.tcl]
set new_ids {}; set duplicate {}
foreach o [$block getObstructions] {
    set key [obs_geometry $o]
    if {[dict exists $old_ids [$o getId]]} {
        if {$key ne [dict get $old_ids [$o getId]]} {error "old obstruction changed"}
        dict set new_ids [$o getId] 1
    } elseif {[dict exists $old_keys $key]} {lappend duplicate $o}
}
if {[dict size $old_ids]!=[dict size $new_ids]} {error "missing original obstruction after PDN setup"}
foreach o $duplicate {odb::dbObstruction_destroy $o}
puts "SHIFT PDN existing obstructions [dict size $old_ids], duplicate generated shapes [llength $duplicate]"
pdngen -failed_via_report [file join $::env(OT_T74_OUT) pdn_failed_vias.rpt]
if {[llength [$block getNets]]!=$signal_nets_before} {error "net count changed during PDN reconstruction"}
set ::env(OUT) [file join $::env(OT_T74_OUT) pg_pin_check.tsv]
set ::env(BAND_UM) 80
set ::env(OT_PG_PIN_CHECK_WARN) 0
set ::pgpc_hook 1
source [file join $::env(OT_T74_KIT) pg_pin_check.tcl]
set ::env(OT_PG_RAIL_CHECK_JSON) [file join $::env(OT_T74_OUT) pg_rail_check.json]
set ::env(OT_PG_RAIL_CHECK_FAIL) 0
source [file join $::env(OT_T74_KIT) pg_rail_check.tcl]
write_db [file join $::env(OT_T74_OUT) shift_cts.odb]
