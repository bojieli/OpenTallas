source /work/postcts_gate.tcl
set b [ord::get_db_block];set db [ord::get_db];set u [$b getDbUnitsPerMicron];set p [$b findBTerm clk_c8];set m [$b findInst u_bound.u_u_red.u_core];set ck [$m findITerm ck]
set d1 [$b findInst sinklat_mc60_1_1];set d2 [$b findInst sinklat_mc60_1_2]
foreach d [list $d1 $d2] {if {$d eq "NULL" || [[$d getMaster] getName] ne "HB4xp67_ASAP7_75t_R"} {error "expected the two measured taps"}}
set q0 [$p getNet];set q1 [[$d1 findITerm Y] getNet];set q2 [$ck getNet]
if {[[$d1 findITerm A] getNet] ne $q0 || [[$d2 findITerm A] getNet] ne $q1 || [[$d2 findITerm Y] getNet] ne $q2 || [llength [$q1 getITerms]]!=2 || [llength [$q2 getITerms]]!=2} {error "nonexclusive macro clock chain"}
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -allow_congestion -start_incremental
source /work/branch_eco.tcl
source /work/reset_reconcile.tcl
if {[catch {exact_reset_bind} why]} {puts "CL19_RESET_INCOMPLETE $why"}
# Both non-inverting delay cells feed this single clock pin. Restore its original declared tap.
$ck disconnect
$ck connect $q0
foreach stage [list $d1 $d2] {odb::dbInst_destroy $stage}
foreach empty [list $q1 $q2] {
 if {[llength [$empty getITerms]] || [llength [$empty getBTerms]]} {error "dangling tap references"}
 odb::dbNet_destroy $empty
}
if {[$ck getNet] ne [$p getNet]} {error "macro direct bind failed"}
global_route -allow_congestion -end_incremental
ot_grt_pg_replay_end
estimate_parasitics -global_routing
puts "CL19_DIRECT setup [sta::worst_slack -max] hold [sta::worst_slack -min]"
write_db /work/direct.odb
write_guides /work/direct.guide
source /work/tt_path_dump.tcl
ot_tt_path_dump /work/direct.tsv 100
