read_db /work/seed_route.odb
set block [ord::get_db_block]
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -start_incremental -allow_congestion
if {![grt::have_routes]} {error "Routed seed has no global guides"}

set flop [$block findInst ac_drcf_480]
set driver [$block findInst ac_drcf_2135]
set upstream [$block findInst ac_drcf_2134]
if {$flop eq "NULL" || $driver eq "NULL" || $upstream eq "NULL"} {
    error "Expected routed clock chain not present"
}
foreach inst [list $driver $upstream] {
    if {[[$inst getMaster] getName] ne "BUFx24_ASAP7_75t_R"} {
        error "Expected noninverting RVT clock buffers"
    }
}
set ck [$flop findITerm CLK]
set old [$ck getNet]
set earlier [[$driver findITerm A] getNet]
if {$old ne [[$driver findITerm Y] getNet] ||
    $earlier ne [[$upstream findITerm Y] getNet] ||
    $old eq $earlier || $earlier eq "NULL"} {
    error "Routed chain differs from the extracted ec7 clock path"
}
$ck disconnect
$ck connect $earlier
if {[$ck getNet] ne $earlier} {error "Clock reconnection failed"}
foreach net [list $old $earlier] {
    set wire [$net getWire]
    if {$wire eq "NULL"} {error "Expected original routed clock wire on [$net getName]"}
    odb::dbWire_destroy $wire
}
puts "CODEX_RETAP ac_drcf_480/CLK [$old getName] -> [$earlier getName]; two clock wires reopened"
source /work/pg_connect.tcl
ot_pg_connect_all codex_retap
ot_pg_require_bound codex_retap
global_route -end_incremental -allow_congestion -verbose -congestion_report_file /work/retap-grt.rpt
set base /work/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
write_db $base/5_1_grt.odb
puts CODEX_RETAP_DONE
