set c $::env(CORNER)
set design $::env(STEM)
foreach group {AO INVBUF OA SEQ SIMPLE} {
  set libs [glob runtime/asap7/lib/NLDM/asap7sc7p5t_${group}_RVT_${c}_nldm_*]
  foreach lib $libs {if {![string match *250407* $lib]} {read_liberty $lib}}
}
foreach m {ot_qwen_tile_lsl_rawfault_m3 ot_qwen_tile_romleaf} {
  read_liberty results/codex_qc_a0_2340/views/$m/${m}_[string tolower $c].lib
}
read_db $design.odb
read_spef $design.spef
read_sdc constraint.sdc
set_clock_uncertainty 0 -setup [all_clocks]
foreach a [all_clocks] {
  foreach b [all_clocks] {
    if {$a ne $b} {set_clock_uncertainty -from $a -to $b -setup 0}
  }
}
set_propagated_clock [all_clocks]
proc show {tag} {
  foreach dir {min max} {
    puts "AN_STA $tag $dir [format %.2f [sta::time_sta_ui [sta::worst_slack_cmd $dir]]]"
  }
}
show original_sdc
if {$c eq "FF"} {set_clock_latency -source 601.9 [get_clocks vclk]}
show signoff
report_checks -path_delay min -format full_clock_expanded
report_checks -path_delay max -format full_clock_expanded
check_setup -verbose
if {$design ne "seed"} {
  write_timing_model -library_name qfd_tile_nl_a0c qfd_tile_nl_a0c_[string tolower $c].lib
}
