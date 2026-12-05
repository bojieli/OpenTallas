set base /work/run/results/asap7/codex_hier_tiles/base
read_db $base/2_1_floorplan.odb
source /work/macro_place.tcl
set blk [ord::get_db_block]
set dbu [$blk getDbUnitsPerMicron]
set box [$blk getCoreArea]
set xs {}
set n 0
foreach name {u_west u_a u_b u_c u_d} {
    set inst [$blk findInst $name]
    set bb [$inst getBBox]
    if {[$bb xMin]<[$box xMin] || [$bb yMin]<[$box yMin] || [$bb xMax]>[$box xMax] || [$bb yMax]>[$box yMax]} {error "raw macro outside core $name"}
    if {[llength $xs] && [$bb xMin]!=[lindex $xs end]} {error "macro gap or overlap $name"}
    if {[$bb yMin]!=0 || [$bb yMax]!=round(1520.64*$dbu)} {error "bad macro height $name"}
    lappend xs [$bb xMax]
    incr n
    puts "HIER_LEGAL $name [$inst getOrient] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]"
}
if {$n!=5 || [lindex $xs end]!=round(1391.04*$dbu)} {error "invalid macro composition"}
write_db $base/2_2_floorplan_macro.odb
write_macro_placement $base/2_2_floorplan_macro.tcl
