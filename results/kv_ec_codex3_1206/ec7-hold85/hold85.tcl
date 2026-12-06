read_db /work/seed_route.odb
set block [ord::get_db_block]
set db [ord::get_db]
set_routing_layers -signal M2-M7 -clock M4-M7
set_macro_extension 0
set_global_routing_layer_adjustment M4-M7 0
global_route -start_incremental -allow_congestion
if {![grt::have_routes]} {error "Routed seed has no global guides"}

proc functional_nets {inst changed_name} {
    upvar 1 $changed_name changed
    foreach pin [$inst getITerms] {
        if {[$pin getSigType] in {POWER GROUND}} {continue}
        set net [$pin getNet]
        if {$net ne "NULL"} {dict set changed $net 1}
    }
}
set locations {}
set expected_sink {lkf_nk_head3_e6_g_front_3_u_front_row_in[85]$_DFF_P_}
set expected_launch {u_hst3_t2.u_reg.ti_b[857]$_DFF_P_}
set sink NULL
set launch NULL
foreach inst [$block getInsts] {
    set display_name [string map {\\ {}} [$inst getName]]
    if {$display_name eq $expected_sink} {set sink $inst}
    if {$display_name eq $expected_launch} {set launch $inst}
    dict set locations [$inst getId] [list [$inst getLocation] [$inst getOrient]]
}
if {$sink eq "NULL" || $launch eq "NULL"} {error "Extracted hold endpoints absent"}
set datap [$sink findITerm D]
set old [$datap getNet]
set master [$db findMaster HB4xp67_ASAP7_75t_R]
if {$datap eq "NULL" || $old eq "NULL" || $master eq "NULL"} {
    error "Expected data pin, connected net and HB4 master"
}
set drivers {}
foreach pin [$old getITerms] {
    if {[$pin isOutputSignal]} {lappend drivers $pin}
}
if {[llength $drivers] != 1 || [llength [$old getBTerms]] != 0} {
    error "Expected one local driver on [$old getName]"
}
set d0 [lindex $drivers 0]
puts "CODEX_HOLD_SEED start=[$launch getName] actual_last_driver=[[$d0 getInst] getName] sink=[$sink getName] old_net=[$old getName]"
set pad [odb::dbInst_create $block $master codex_ec_hold85]
set q [odb::dbNet_create $block codex_ec_hold85_net]
if {$pad eq "NULL" || $q eq "NULL"} {error "Failed to create hold pad and net"}
$pad setLocation {*}[$sink getLocation]
$pad setOrient [$sink getOrient]
$pad setPlacementStatus PLACED
$datap disconnect
[$pad findITerm A] connect $old
[$pad findITerm Y] connect $q
$datap connect $q
set changed [dict create $old 1 $q 1]
detailed_placement
check_placement -verbose
foreach inst [$block getInsts] {
    set id [$inst getId]
    if {[dict exists $locations $id] &&
        [dict get $locations $id] ne [list [$inst getLocation] [$inst getOrient]]} {
        puts "CODEX_HOLD_MOVED [$inst getName] [dict get $locations $id] -> [$inst getLocation] [$inst getOrient]"
        functional_nets $inst changed
    }
}
source /work/pg_connect.tcl
ot_pg_connect_all codex_hold85
ot_pg_require_bound codex_hold85
dict for {net present} $changed {
    if {[$net isSpecial] || [$net getSigType] in {POWER GROUND}} {continue}
    set wire [$net getWire]
    if {$wire ne "NULL"} {odb::dbWire_destroy $wire}
}
puts "CODEX_HOLD_PAD codex_ec_hold85 placed=[$pad getLocation] affected_nets=[dict size $changed]"
global_route -end_incremental -allow_congestion -verbose -congestion_report_file /work/hold85-grt.rpt
set base /work/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
write_db $base/5_1_grt.odb
puts CODEX_HOLD85_DONE
