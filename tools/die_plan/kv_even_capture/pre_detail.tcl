set block [ord::get_db_block]
set retired 0
foreach net [$block getNets] {
    if {[$net isSpecial] || [$net getSigType] in {POWER GROUND} || [$net getWire] ne "NULL"} continue
    if {[llength [$net getITerms]] + [llength [$net getBTerms]] != 1} continue
    foreach guide [$net getGuides] {
        odb::dbGuide_destroy $guide
        incr retired
    }
}
puts "Removed $retired obsolete guides from unwired single-terminal nets"
source /work/pg_connect.tcl
ot_pg_connect_all pre_detail
ot_pg_require_bound pre_detail
