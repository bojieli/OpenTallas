source /out/base.tcl
set block [ord::get_db_block]
set db [ord::get_db]
set master [$db findMaster BUFx2_ASAP7_75t_R]
set unit [$block getDbUnitsPerMicron]
set n 0
set f [open /out/phy.tsv]
foreach line [split [string trim [read $f]] "\n"] {
    lassign [split $line "\t"] port slack
    set term [$block findBTerm $port]
    if {$term eq "NULL"} {error "missing port $port"}
    set net [$term getNet]
    set loads [$net getITerms]
    if {[llength $loads] == 0} {error "empty port $port"}
    set loc [[lindex $loads 0] getInst]
    lassign [$loc getLocation] x y
    set last $net
    set stages [expr {int(ceil((5.0-$slack)/12.0))}]
    for {set k 0} {$k < $stages} {incr k} {
        set name g3_phy_${n}_${k}
        set inst [odb::dbInst_create $block $master $name]
        set out [odb::dbNet_create $block ${name}_y]
        $inst setLocation $x $y
        $inst setPlacementStatus PLACED
        [$inst findITerm A] connect $last
        [$inst findITerm Y] connect $out
        set last $out
    }
    foreach pin $loads {$pin connect $last}
    incr n
}
close $f
puts "PHY_PORTS_EDITED $n"
detailed_placement -max_displacement {1150 1521}
check_placement
estimate_parasitics -placement
write_db /out/phy.odb
