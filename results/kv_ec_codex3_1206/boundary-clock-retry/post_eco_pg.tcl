source /work/pg_connect.tcl
ot_pg_connect_all pre_drt
ot_pg_require_bound pre_drt
set block [ord::get_db_block]
set count 0
foreach port {clk clk_c1 clk_c2 clk_c3 clk_c4 clk_t1 clk_t2 clk_t3} {
    set net [$block findNet $port]
    if {$net eq "NULL" || [llength [$net getBTerms]] != 1 ||
        [llength [$net getGuides]] == 0} {
        error "Expected a single guided boundary clock port: $port"
    }
    set wire [$net getWire]
    if {$wire eq "NULL"} {error "Expected a seeded wire at $port"}
    odb::dbWire_destroy $wire
    incr count
}
puts "CODEX_BOUNDARY_REOPEN $count clock port wires"
source /work/retire_singletons.tcl
