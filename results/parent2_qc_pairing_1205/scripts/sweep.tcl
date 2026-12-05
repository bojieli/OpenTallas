# PARENT2 sibling/family sweep: exported parent record (netlist + SPEF + its exported SDC), FF libs of the child masters
# either the NEWEST child record's exported view (new) or the exact consumed lib where found in the export (old, control).
# Other macros are black boxes: only paths through the named child instances and register paths are read.
set pdk /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach kind {AO OA SIMPLE} { read_liberty $pdk/asap7sc7p5t_${kind}_${vt}_FF_nldm_211120.lib.gz }
  foreach f [glob -nocomplain /nomcap/*_${vt}_FF*] { read_liberty $f }
}
set masters {}
foreach f [lsort [glob /job/$::env(P2_MODE)/*.lib]] { read_liberty $f; lappend masters [string range [file tail $f] 0 end-7] }
read_verilog /job/6_final.v
link_design $::env(P2_TOP)
read_spef /job/6_final.spef
read_sdc /job/6_final.sdc
set_propagated_clock [all_clocks]
set tag "$::env(P2_TAG) $::env(P2_MODE)"
foreach m $masters {
  foreach cell [lsort [get_cells -hierarchical -quiet -filter "ref_name == $m"]] {
    set data {}; set nclk 0
    foreach p [get_pins -of_objects $cell -filter "direction == input"] { if {[regexp {/(clk|ck)[^/]*$} [get_full_name $p]]} {incr nclk} else { lappend data $p } }
    set n 0; set worst 0; set reg 0
    foreach pe [find_timing_paths -through $data -path_delay min -group_path_count 100000 -endpoint_path_count 1 -slack_max 0] {
      set s [get_property $pe slack]
      if {$s >= 0} continue
      incr n
      if {$s < $worst} { set worst $s }
      if {![[get_property $pe startpoint] is_top_level_port]} { incr reg }
    }
    set w [lindex [find_timing_paths -through $data -path_delay min -group_path_count 1] 0]
    set ws [expr {$w eq "" ? "UNTIMED" : [get_property $w slack]}]
    set outs [get_pins -of_objects $cell -filter "direction == output"]
    set w2 [lindex [find_timing_paths -through $outs -path_delay min -group_path_count 1] 0]
    set wo [expr {$w2 eq "" ? "UNTIMED" : [get_property $w2 slack]}]
    puts "P2 $tag [get_full_name $cell] $m data=[llength $data] clk=$nclk viol=$n reg_start=$reg worst_viol=$worst worst_in=$ws worst_out=$wo"
  }
}
puts "P2_WNS $tag hold_wns=[sta::time_sta_ui [sta::worst_slack_cmd min]] nviol=[sta::endpoint_violation_count min]"
exit
