set p /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef $p/lef/asap7_tech_1x_201209.lef
read_lef $p/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_lef /kit/macros/kv3_pv_pair.lef
read_def /w/fixture.def
set block [ord::get_db_block]
foreach net [$block getNets] {
    if {[$net getSigType] in {POWER GROUND}} {
        set boxes 0
        foreach sw [$net getSWires] {incr boxes [llength [$sw getWires]]}
        if {$boxes <= 0} {error "Empty PG net"}
        puts "V2_ACCESS_PG [$net getName] $boxes"
    } elseif {[llength [$net getBTerms]] != 1 || [llength [$net getITerms]] != 1} {
        error "Clock net [$net getName] missing fixture terminals"
    }
}
source /kit/pv_clock_v5.tcl
source /kit/pv_clock_v5.tcl
set_routing_layers -signal M2-M8 -clock M2-M8
utl::set_metrics_stage {clock_fixture_grt__{}}
global_route -allow_congestion -verbose
utl::set_metrics_stage {clock_fixture_drt__{}}
detailed_route -output_drc /w/router.rpt -droute_end_iter 20 -verbose 1
puts "V2_ACCESS_ROUTED [design_is_routed]"
write_db /w/routed.odb
write_def /w/routed.def
utl::set_metrics_stage {clock_fixture_fresh__{}}
drt::check_drc -output_file /w/fresh.rpt
puts "V2_ACCESS_FRESH_DONE"
