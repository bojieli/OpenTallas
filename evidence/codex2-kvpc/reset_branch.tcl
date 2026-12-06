read_db /seed/4_cts.odb
set block [ord::get_db_block]
set db [ord::get_db]
set units [$block getDbUnitsPerMicron]
set new {}
proc center {pin} {
    set box [$pin getBBox]
    return [list [expr {([$box xMin]+[$box xMax])/2}] [expr {([$box yMin]+[$box yMax])/2}]]
}
proc driver {net} {
    set outputs {}
    foreach pin [$net getITerms] {
        if {[[$pin getMTerm] getIoType] eq "OUTPUT"} {lappend outputs $pin}
    }
    if {[llength $outputs] != 1} {error "ambiguous driver [$net getName]"}
    return [lindex $outputs 0]
}
set gate [$block findInst {u_bound.u_lrg_slg_8/_0_}]
set sink [$gate findITerm B]
set wire [$sink getNet]
set depth 0
while {1} {
    set pin [driver $wire]
    set cell [$pin getInst]
    if {![string match BUFx* [[$cell getMaster] getName]]} break
    set wire [[$cell findITerm A] getNet]
    incr depth
}
if {[$cell getName] ne "_221474_" || $depth < 10} {error "unexpected host reset branch"}
lassign [center $pin] sx sy
lassign [center $sink] tx ty
set length [expr {double(abs($tx-$sx)+abs($ty-$sy))/$units}]
set count [expr {max(1,int(ceil($length/110.0)))}]
puts "host_reset buffers_bypassed $depth direct_um $length new_buffers $count from_xy $sx,$sy to_xy $tx,$ty"
set master [$db findMaster BUFx16f_ASAP7_75t_SL]
for {set j 0} {$j<$count} {incr j} {
    set f [expr {($j+0.1)/$count}]
    set name kvpc_host_reset_buf_$j
    set inst [odb::dbInst_create $block $master $name]
    set next [odb::dbNet_create $block ${name}_Y]
    [$inst findITerm A] connect $wire
    [$inst findITerm Y] connect $next
    $inst setLocation [expr {int($sx+$f*($tx-$sx))}] [expr {int($sy+$f*($ty-$sy))}]
    $inst setPlacementStatus PLACED
    dict set new [$inst getId] 1
    set wire $next
}
$sink connect $wire
set fixed {}
foreach inst [$block getInsts] {
    if {[$inst getPlacementStatus] eq "PLACED" && ![dict exists $new [$inst getId]]} {
        $inst setPlacementStatus FIRM
        lappend fixed $inst
    }
}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach inst $fixed {$inst setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all kvpc_host_reset
ot_pg_require_bound kvpc_host_reset
write_db /work/reset_branch.odb
