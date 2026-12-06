utl::set_metrics_stage "detailedroute__{}"
set_thread_count 8
set f [open /hold/tt.libs];set libs [read $f];close $f
foreach l $libs {read_liberty $l}
read_db /out/pre_drt.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
set_routing_layers -signal M2-M8 -clock M2-M8
source /hold/clk_freeze.tcl
set b [ord::get_db_block]
set touched {}
foreach file {/trim/grow.tsv /trim/attach.tsv /m/cut_disjoint/moves.tsv /m/cut_disjoint/drop.tsv /m/cut_disjoint/attach.tsv} {
 set f [open $file]
 foreach ln [split [string trim [read $f]] "\n"] {
  set nm [lindex [split $ln "\t"] 0];set n [$b findNet $nm]
  if {$n eq "NULL"} {set n [$b findNet [string map [list \[ {\[} \] {\]}] $nm]]}
  if {$n eq "NULL"} {error "missing geometry net $nm"}
  dict set touched [$n getName] [ot_clk_wire_tokens $n]
 }
 close $f
}
check_placement
ot_clk_freeze /out
# The three requested clock-via shifts are in the freeze baseline. Every other clock retains its source geometry.
if {![design_is_routed]} {error "input routes are incomplete before native DRT"}
puts "COMBINED_READY nets_to_audit=[dict size $touched]"
set limit [ot_drt_fixed_end_iter 64]
# Native OpenROAD 6cb3f2b704. Initial full-grid incremental search uses
# 14 by 14 GCells so the seed RESETN metal and preferred AP share a worker.
# All workers are active. Retain ordinary follow-up repair when markers remain.
detailed_route -single_step_dr -output_drc /out/router.rpt -output_maze /out/maze.log -droute_end_iter $limit -verbose 1
drt::step_dr 14 0 3 8 0 8 0.95 3 1
puts "GRID_PASS initial drvs=[drt::detailed_route_num_drvs]"
for {set i 1} {$i <= $limit && [drt::detailed_route_num_drvs] > 0} {incr i} {
 set offset [expr {-1 * (($i - 1) % 7)}]
 drt::step_dr 14 $offset 8 8 32 16 0.95 0 0
 puts "GRID_PASS $i drvs=[drt::detailed_route_num_drvs]"
}
drt::step_end
set d [drt::detailed_route_num_drvs]
utl::metric_int "route__drc_errors" $d
set changed {}
dict for {nm tok} $touched {
 set n [$b findNet $nm]
 if {[$n getWire] eq "NULL"} {error "DRT lost $nm"}
 if {[ot_clk_wire_tokens $n] ne $tok} {lappend changed $nm}
}
set f [open /out/drt_changed.txt w]
puts $f [join $changed "\n"];close $f
ot_clk_freeze_assert vtfinish_drt
if {![design_is_routed]} {error "incomplete routes after native grid pass"}
puts "VT_DESIGN_ROUTED 1"
write_db /out/5_2_route.odb
write_def /out/5_2_route.def
write_verilog /out/route.v
puts "COMBINED_ROUTED drvs=$d edited_nets_rerouted=[llength $changed]"
