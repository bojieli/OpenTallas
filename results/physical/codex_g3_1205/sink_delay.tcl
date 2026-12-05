source /out/base.tcl
set block [ord::get_db_block]
set db [ord::get_db]
set master [$db findMaster BUFx2_ASAP7_75t_R]
set insts {}
foreach i [$block getInsts] {dict set insts [string map {\\ ""} [$i getName]] $i}
set n 0
set stages_total 0
set f [open /out/targets.tsv]
foreach line [split [string trim [read $f]] "\n"] {
    lassign [split $line "\t"] launch endpoint slack
    set k [string last / $endpoint]
    if {$k < 0} {
        set pin [$block findBTerm $endpoint]
        if {$pin eq "NULL" || [$pin getIoType] ne "OUTPUT"} {error "not an output $endpoint"}
        set bb [$pin getBBox]
    } else {
        set i [dict get $insts [string range $endpoint 0 $k-1]]
        set term [string range $endpoint $k+1 end]
        set pin [$i findITerm $term]
        if {$pin eq "NULL" || [[$pin getMTerm] getIoType] ne "INPUT"} {error "not an input $endpoint"}
        set bb [$pin getBBox]
    }
    set x [$bb xMin]; set y [$bb yMin]
    set last [$pin getNet]
    set stages [expr {int(ceil((8.0-$slack)/12.0))}]
    for {set j 0} {$j < $stages} {incr j} {
        set name g3_sink_${n}_${j}
        set inst [odb::dbInst_create $block $master $name]
        set out [odb::dbNet_create $block ${name}_y]
        $inst setLocation $x $y
        $inst setPlacementStatus PLACED
        [$inst findITerm A] connect $last
        [$inst findITerm Y] connect $out
        set last $out
    }
    $pin connect $last
    incr stages_total $stages
    incr n
}
close $f
puts "SINKS $n BUFFERS $stages_total"
detailed_placement -max_displacement {1150 1521}
check_placement
write_db /out/fixed.odb
