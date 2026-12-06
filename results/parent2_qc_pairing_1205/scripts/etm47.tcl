set pdk /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach kind {AO OA SIMPLE} { read_liberty $pdk/asap7sc7p5t_${kind}_${vt}_FF_nldm_211120.lib.gz }
  foreach f [glob -nocomplain /nomcap/*_${vt}_FF*] { read_liberty $f }
}
foreach f [lsort [glob /e/$::env(P2_OV)/$::env(P2_SET)/*_ff.lib]] { read_liberty $f }
read_verilog /parent/6_final.v
link_design $::env(P2_TOP)
read_spef /parent/6_final.spef
read_sdc /parent/6_final.sdc
read_sdc /ov/$::env(P2_OV).sdc
set_propagated_clock [all_clocks]
set tag "$::env(P2_TAG) $::env(P2_SET)"
proc worstof {pes} { set w UNTIMED; foreach pe $pes { set s [get_property $pe slack]; if {$w eq "UNTIMED" || $s < $w} { set w $s } }; return $w }
proc cens {pins} {
  set n 0; set reg 0; set w 0
  foreach pe [find_timing_paths -through $pins -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
    set s [get_property $pe slack]; if {$s >= 0} continue
    incr n
    if {[[get_property $pe startpoint] is_top_level_port] || [[get_property $pe endpoint] is_top_level_port]} continue
    incr reg; if {$s < $w} { set w $s }
  }
  return "viol=$n reg=$reg worst_reg=$w min=[worstof [find_timing_paths -through $pins -path_delay min -group_path_count 1]]"
}
foreach cell [lsort [get_cells -filter "ref_name =~ qfd_qc_su_lane_w_l*" *]] {
  set in {}; foreach p [get_pins -of_objects $cell -filter "direction == input"] { if {![regexp {/clk} [get_full_name $p]]} { lappend in $p } }
  puts "E $tag [get_full_name $cell] IN [cens $in]"
  puts "E $tag [get_full_name $cell] OUT [cens [get_pins -of_objects $cell -filter {direction == output}]]"
}
puts "E_WNS $tag hold_wns=[sta::time_sta_ui [sta::worst_slack_cmd min]] nviol=[sta::endpoint_violation_count min]"
exit
