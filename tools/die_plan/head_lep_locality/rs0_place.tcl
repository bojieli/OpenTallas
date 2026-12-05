# Apply generated paired pin moves to a private placement checkpoint.
read_db $::env(INPUT_ODB)
set block [ord::get_db_block]
set units [$block getDbUnitsPerMicron]
set moved 0
array set requested {}
proc move_bit {port name layer x y delta} {
    global block units moved requested
    set term [$block findBTerm $port]
    if {$term eq "NULL"} {error "Missing port $port"}
    set inst [$block findInst $name]
    if {$inst eq "NULL"} {error "Missing boundary register $name"}
    set size [expr {$layer eq "M4" ? "0.192 0.024" : "0.192 0.032"}]
    place_pin -pin_name $port -layer $layer -location [list $x $y] -pin_size $size
    lassign [$inst getLocation] old_x old_y
    $inst setPlacementStatus PLACED
    set dest_y [expr {$old_y + round($delta * $units)}]
    $inst setLocation $old_x $dest_y
    set requested($name) [list $old_x $dest_y]
    incr moved
}
source $::env(MOVES)
if {$moved < 1} {error "Empty move list"}
detailed_placement -use_diamond_legalizer -max_displacement {856 1409}
check_placement
set worst 0
foreach name [array names requested] {
    lassign $requested($name) tx ty
    lassign [[$block findInst $name] getLocation] x y
    set dist [expr {(abs($x - $tx) + abs($y - $ty)) / double($units)}]
    puts [list RS0_SEAT $name $x $y $dist]
    set worst [expr {max($dist, $worst)}]
}
puts [list RS0_PLACED $moved max_legalization_displacement_um $worst]
write_db $::env(OUTPUT_ODB)
