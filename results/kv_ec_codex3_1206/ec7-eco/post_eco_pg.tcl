source /work/pg_connect.tcl
ot_pg_connect_all pre_drt
ot_pg_require_bound pre_drt
set block [ord::get_db_block]
set retained 0
foreach net [$block getNets] {
    if {![$net isSpecial] && [$net getWire] ne "NULL"} {incr retained}
}
if {$retained < 50000} {error "Expected seeded detail wires, found only $retained"}
puts "CODEX_SEEDED_DRT retained_wires=$retained"
source /work/retire_singletons.tcl
