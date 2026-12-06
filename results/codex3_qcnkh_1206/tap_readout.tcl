set root_clock [get_clocks clk]
if {[llength $root_clock] != 1 || [get_property $root_clock period] != 833} {
  error "expected one 833 ps physical clock"
}
sta::worst_slack_cmd max
sta::worst_slack_cmd min
set ::ot_ps_method tag
set rows [open /tapout/$::env(CORNER).tsv w]
puts $rows "key\trole\tphysical_clock\trise_ps\tfall_ps"
set count [dict create root 0 macro 0]
set seen {}
foreach cell [get_cells *] {
  set name [get_full_name $cell]
  if {[string match clkbuf_0_* $name]} {
    set role root
    set terminal A
  } elseif {[get_property $cell ref_name] in {ot_qwen_tile_node ot_qwen_tile_romleaf ot_qwen_tile_lsl_rawfault_m3}} {
    set role macro
    set terminal clk
  } else {
    continue
  }
  set pins [get_pins -of_objects $cell -filter "name == $terminal"]
  if {[llength $pins] != 1} {error "missing unique $name/$terminal: $pins"}
  set p [lindex $pins 0]
  set key [get_full_name $p]
  if {[dict exists $seen $key]} {error "duplicate physical clock key $key"}
  dict set seen $key 1
  set rise [ot_ps_ckarr $p $root_clock max rise]
  set fall [ot_ps_ckarr $p $root_clock max fall]
  if {$::ot_ps_method ne "tag" || $rise eq "" || $fall eq ""} {
    error "missing unique propagated tag at $key (rise=$rise fall=$fall)"
  }
  puts $rows [join [list $key $role clk [format %.6f $rise] [format %.6f $fall]] "\t"]
  dict incr count $role
}
close $rows
if {$count ne {root 8 macro 19}} {error "unexpected physical clock census $count"}
# Match the independent standardized sign-off replay's measured I/O reference.
set vclk [get_clocks vclk]
if {[llength $vclk] != 1} {error "missing unique virtual IO clock"}
set_clock_latency -source $::env(VCLK_PS) $vclk
set_input_delay -min 0 -clock $vclk [all_inputs -no_clocks]
set_output_delay -min -25 -clock $vclk [all_outputs]
puts "NKH_VCLK_PS $::env(VCLK_PS)"
# Preserve the golden SDC measurements. Scope this separate diagnostic to
# the register/macro-start paths owned by the core, as in the hold ECO.
set_false_path -hold -from [all_inputs -no_clocks]
set worst [sta::worst_slack_cmd min]
puts [format "NKH_INTERNAL_HOLD %.6f ps" [sta::time_sta_ui $worst]]
puts "NKH_CLOCK_ROWS $count"
report_checks -path_delay min -format full_clock_expanded -digits 4
