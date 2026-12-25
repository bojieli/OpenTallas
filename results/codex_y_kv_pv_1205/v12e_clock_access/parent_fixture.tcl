set p /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef $p/lef/asap7_tech_1x_201209.lef
read_lef $p/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_lef /kit/macros/kv3_pv_pair.lef
read_def /w/v12e.def
source /kit/make_tracks.tcl
set blk [ord::get_db_block]
foreach net [$blk getNets] {
 if {[llength [$net getITerms]]!=1 || [llength [$net getBTerms]]!=1} {error "Incomplete terminal pair [$net getName]"}
}
source /w/guarded_vias.tcl
source /w/guarded_vias.tcl
set_routing_layers -signal M2-M8 -clock M2-M8
global_route -allow_congestion -verbose
detailed_route -output_drc /w/drc.rpt -droute_end_iter 20 -verbose 1
puts "CODEX_Y V12E_CLOCK_FIXTURE_ROUTED [design_is_routed]"
write_def /w/routed.def
write_db /w/routed.odb
drt::check_drc -output_file /w/fresh.rpt
puts "CODEX_Y V12E_CLOCK_FIXTURE_DONE"
