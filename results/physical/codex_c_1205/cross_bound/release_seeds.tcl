read_db $::env(IN_ODB)
set cnt 0
foreach i [[ord::get_db_block] getInsts] {
    if {[$i getPlacementStatus] ne "FIRM"} { continue }
    set name [string map [list "\\" ""] [$i getName]]
    if {![regexp {^(u_cross\.(r|q)\[|u_lpad\.q\[|u_(e\.u_)?bin/(q\[|eq\$))} $name]} { continue }
    $i setPlacementStatus PLACED
    incr cnt
}
if {$cnt != 9525} { error "Expected 9525 seeded stations, found $cnt" }
puts "CODEX_RELEASED $cnt seeded stations to detailed placement"
write_db $::env(OUT_ODB)
