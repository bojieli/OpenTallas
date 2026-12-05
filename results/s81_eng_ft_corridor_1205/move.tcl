set arm $::env(ARM)
read_db 3_place.odb
set b [ord::get_db_block]
set targets [dict create]
set f [open "$arm.tsv"]
while {[gets $f line] >= 0} {
    lassign $line slot stage bit x y
    dict set targets "$slot,$stage,$bit" [list $x $y]
}
close $f
set moved 0
foreach inst [$b getInsts] {
    set name [string map [list "\\" ""] [$inst getName]]
    if {![regexp {^u_bound\.u_ft_ft([01])_o_([0-9]+)/(?:q\[([0-9]+)\]|eq)\$_DFF} $name -> slot stage bit]} continue
    if {![string match DFF* [[$inst getMaster] getName]]} continue
    if {$bit eq ""} {set bit -1}
    set key "$slot,$stage,$bit"
    if {![dict exists $targets $key]} continue
    lassign [dict get $targets $key] x y
    dict unset targets $key
    $inst setPlacementStatus PLACED
    $inst setLocation [ord::microns_to_dbu $x] [ord::microns_to_dbu $y]
    incr moved
}
puts "MOVED $moved REMAINING [dict size $targets]"
if {[dict size $targets]} {error "unmatched [lrange [dict keys $targets] 0 5]"}
detailed_placement
check_placement -verbose
write_db "$arm.odb"
