# LIB-INTEG: differential FF hold of the hd_tile parent 237fb5e92b07 with the consumed (stale) vs the layout-core element FF libs
set pdk /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach kind {AO OA SIMPLE INVBUF} { foreach f [glob -nocomplain $pdk/asap7sc7p5t_${kind}_${vt}_FF_nldm_*.lib.gz] { read_liberty $f } }
  foreach f [glob -nocomplain $pdk/asap7sc7p5t_SEQ_${vt}_FF_nldm_*.lib] { read_liberty $f }
}
foreach f [glob /w/$::env(SET)/*_ff.lib] { read_liberty $f }
read_verilog /w/6_final.v
link_design $::env(TOP)
read_spef /w/6_final.spef
read_sdc /w/6_final.sdc
set_propagated_clock [all_clocks]
set cells [get_cells -hierarchical -filter "ref_name =~ ot_s81hd_elem*_cv"]
puts "RR cells=[llength $cells]"
foreach dir {to from} {
  set pins [get_pins -of_objects $cells -filter [expr {$dir eq "to" ? "direction == input" : "direction == output"}]]
  set n 0; set reg 0; set w 1e9
  foreach q [find_timing_paths -through $pins -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
    set s [get_property $q slack]; if {$s >= 0} continue
    incr n
    if {[[get_property $q startpoint] is_top_level_port] || [[get_property $q endpoint] is_top_level_port]} continue
    incr reg; if {$s < $w} { set w $s }
  }
  set p [lindex [find_timing_paths -through $pins -path_delay min -group_path_count 1] 0]
  puts "RR $::env(SET) $dir viol=$n reg=$reg worst_reg=$w min=[get_property $p slack] [get_full_name [get_property $p startpoint]] -> [get_full_name [get_property $p endpoint]]"
}
set_false_path -from [all_inputs -no_clocks]
set_false_path -to [all_outputs]
set p [lindex [find_timing_paths -path_delay min -group_path_count 1] 0]
puts "RR $::env(SET) internal_wns=[get_property $p slack]"
set n 0; foreach q [find_timing_paths -path_delay min -slack_max 0 -group_path_count 100000 -endpoint_path_count 1] { if {[get_property $q slack] < 0} {incr n} }
puts "RR $::env(SET) internal_nviol=$n"
exit
