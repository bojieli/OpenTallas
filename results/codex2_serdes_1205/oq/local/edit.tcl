set b [ord::get_db_block]
set db [ord::get_db]
set seatfile [open /out/seats.tsv r]; set seats [split [string trim [read $seatfile]] \n]; close $seatfile
set planfile [open /out/plan.tsv r]; set plan [split [string trim [read $planfile]] \n]; close $planfile
if {[llength $seats]!=[llength $plan]} {error "seat-count mismatch"}
set want {}
foreach row $plan {dict set want [lindex [split $row \t] 1] 1}
set instances {}
foreach i [$b getInsts] {
 set name [regsub -all {\\([][/])} [$i getName] {\1}]
 if {![dict exists $want $name]} {continue}
 if {[dict exists $instances $name]} {error "ambiguous target $name"}
 dict set instances $name $i
}
set changed 0
global_route -start_incremental
foreach row $plan seat $seats {
 lassign [split $row \t] action target term master
 lassign [split $seat \t] newname x y orient
 set inst [dict get $instances $target]
 set it [$inst findITerm $term]
 set net [$it getNet]
 if {$net eq "NULL"} {error "open $target/$term"}
 if {$action eq "MOVE"} {
    set item [$b findInst _172850_]
    if {[[$item getMaster] getName] ne $master || [[$item findITerm A] getNet] ne $net} {error "setup-path inverter mismatch"}
    set old [$item getLocation]
 } elseif {$action eq "PAD"} {
    if {[$net getSigType] ne "SIGNAL" || [$net getBTermCount] != 0} {error "invalid hold branch $target/$term"}
    set item [odb::dbInst_create $b [$db findMaster $master] $newname]
    set out [odb::dbNet_create $b ${newname}_n]
    if {$item eq "NULL" || $out eq "NULL"} {error "name collision"}
    [$item findITerm A] connect $net; [$item findITerm Y] connect $out
    $it disconnect; $it connect $out
    $item setSourceType TIMING
    set old new
 } else {error "unknown operation: $action"}
 $item setOrient $orient; $item setLocation $x $y; $item setPlacementStatus PLACED
 puts "$action [$item getName] $old -> [$item getLocation] for $target/$term"
 incr changed
}
source /work/pg_connect.tcl
ot_pg_connect_all oqrf_repair
ot_pg_require_bound oqrf_repair
check_placement -verbose
global_route -end_incremental -congestion_report_file /out/repair_congestion.rpt
write_db /out/clock_repair.odb
puts "LOCAL_GRT_DONE $changed"
