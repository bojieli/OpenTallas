# Run once on the floorplan ODB, then once on the measured pre-HAT ODB.
read_db $::env(ODB_INPUT)
set block [ord::get_db_block]
if {[$block getDbUnitsPerMicron] != 1000} {error "expected 1000 database units per micron"}
set f [open $::env(PLACED_TSV) w]
foreach inst [$block getInsts] {
    set master [[$inst getMaster] getName]
    if {![string match "*DFF*" $master]} continue
    set bb [$inst getBBox]
    puts $f [join [list [$inst getName] $master [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]] "\t"]
}
close $f
