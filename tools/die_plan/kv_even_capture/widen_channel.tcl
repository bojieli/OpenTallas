# Re-site the two macros bordering the measured east-channel hotspot.
foreach lib $::env(LIBS) {read_liberty $lib}
read_db /work/cor.odb
read_sdc /work/constraint.sdc
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set delta [expr {round(17.28 * $dbu)}]
set die [$block getDieArea]
write_verilog /work/pre-move.v
source /work/east_rows.tcl
foreach name {u_head2_e2 u_head2_e4} {
    set inst [$block findInst $name]
    if {$inst eq "NULL" || ![[$inst getMaster] isBlock]} {error "missing hard macro $name"}
    set old_box [$inst getBBox]
    set old_x [$old_box xMin]
    kv_shift_macro_row_edges $block $old_box $delta [expr {5 * $dbu}]
    set old_channel [expr {([$die xMax] - [$old_box xMax]) / double($dbu)}]
    lassign [$inst getLocation] x y
    $inst setPlacementStatus PLACED
    $inst setLocation [expr {$x - $delta}] $y
    $inst setPlacementStatus FIRM
    set box [$inst getBBox]
    if {[$box xMin] != $old_x - $delta} {error "macro move mismatch on $name"}
    set new_channel [expr {([$die xMax] - [$box xMax]) / double($dbu)}]
    puts "EA_CHANNEL $name east_channel_um=$old_channel->$new_channel"
}
detailed_placement -max_displacement {100 60}
if {[catch {check_placement -verbose} caught]} {
    foreach name {u_head2_e2 u_head2_e4} {
        set macro [$block findInst $name]
        set bb [$macro getBBox]
        foreach inst [$block getInsts] {
            if {[[$inst getMaster] isBlock]} continue
            set ib [$inst getBBox]
            if {[$ib xMin] >= [$bb xMax] || [$ib xMax] <= [$bb xMin] ||
                [$ib yMin] >= [$bb yMax] || [$ib yMax] <= [$bb yMin]} continue
            puts "EA_CHANNEL_CONFLICT [$inst getName] status=[$inst getPlacementStatus] macro=$name location=[$inst getLocation]"
        }
    }
    error $caught
}
pdngen -ripup
source /work/pdn.tcl
pdngen
source /work/pg_connect.tcl
ot_pg_connect_all east_channel
ot_pg_require_bound east_channel
foreach net {VDD VSS} { check_power_grid -net $net }
puts "EA_CHANNEL_PG both supply grids passed"
write_verilog /work/post-move.v
write_db /work/channel-placement.odb
source /work/setRC_rcx.tcl
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0.0
pin_access
global_route -allow_congestion -congestion_iterations 50 -congestion_report_iter_step 10 \
    -congestion_report_file /work/channel-congestion.rpt -verbose
write_guides /work/channel.guide
write_db /work/channel-grt.odb
