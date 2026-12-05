read_db $::env(CR_DB)
set_thread_count 12
source /crtool/timing_libs.tcl
ot_lib_load TT /out/libs_TT.json /work/config.mk
read_sdc $::env(CR_SDC)
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
puts "H2_EXISTING_ROUTE [grt::have_routes]"
if {![grt::have_routes]} {error "Seed lacks global routes"}
global_route -start_incremental
set block [ord::get_db_block]
set flop [$block findInst {u_bound.u_rst_in/q$_DFF_P_}]
if {$flop eq "NULL"} {error "reset input flop unavailable"}
set pin [$flop findITerm D]
set old [$pin getNet]
if {![string match h2_hold_net_* [$old getName]]} {error "unexpected input net [$old getName]"}
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
set pad [odb::dbInst_create $block $master h2_resetpad]
set net [odb::dbNet_create $block h2_resetpad_net]
lassign [$flop getLocation] x y
$pad setLocation $x $y
$pad setPlacementStatus PLACED
$pin disconnect
$pin connect $net
[$pad findITerm A] connect $old
[$pad findITerm Y] connect $net
puts "H2_RESETPAD [$old getName] -> [$pad getName] -> [$flop getName]/D"
detailed_placement -use_diamond_legalizer -max_displacement {1495 1279}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all H2
ot_pg_require_bound H2
global_route -end_incremental -allow_congestion -congestion_iterations 30 -verbose -congestion_report_file /out/inc.rpt
write_db /out/5_1_grt.odb
write_guides /out/route.guide
