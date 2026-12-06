read_db /work/north_margin.odb
set blk [ord::get_db_block]
set fp [open /work/east_seats.tsv]
set n 0
while {[gets $fp line] >= 0} {
    lassign [split $line "\t"] name x y orient
    set inst [$blk findInst $name]
    if {$inst eq "NULL" || [$inst getPlacementStatus] ne "PLACED"} {error "unexpected input $name"}
    $inst setOrient $orient
    $inst setLocation $x $y
    $inst setPlacementStatus FIRM
    set box [$inst getBBox]
    if {[$box xMin]!=$x || [$box yMin]!=$y} {error "location mismatch $name"}
    incr n
}
close $fp
if {$n != 2050} {error "Expected 2050 placements, read $n"}
detailed_placement -use_diamond_legalizer
check_placement -verbose
write_db /work/east_first.odb
puts "EAST_ACCESS legal readback next, $n cells"
