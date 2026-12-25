# clk_rebal_dump.tcl -- CLK-REBAL step 1: per (startpoint, endpoint) pair slack + clock-sink latency/group dump from a placed / CTS'd / GRT database.
# Report-only: never writes a database.  Run inside OpenROAD (docker openroad/orfs:asap7lock), kit mounted at /work.
# env: CR_CORNER TT|FF  CR_MODE max|min  CR_DB <odb>  CR_SDC <sdc>  CR_OUT <dir>  CR_SMAX <ps>  CR_K <paths per endpoint>  CR_REPO <dir with timing_libs.tcl>
#      CR_SPEF (optional)   CR_VCLK <ps, optional: set_clock_latency -source on the virtual clock, signoff frame>
# out: $CR_OUT/pairs_${corner}_${mode}.tsv  start_pin end_pin slack clock_edge   and  sinks_$corner.tsv  pin leaf_driver parent_driver arr_max arr_min
source $::env(CR_REPO)/timing_libs.tcl
set corner $::env(CR_CORNER); set mode $::env(CR_MODE); set out $::env(CR_OUT)
file mkdir $out
ot_lib_load $corner $out/libs_$corner.json /work/config.mk
read_db $::env(CR_DB)
read_sdc $::env(CR_SDC)
set virt {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend virt $c } }
set_propagated_clock [all_clocks]
if {[info exists ::env(CR_SPEF)] && $::env(CR_SPEF) ne "" && [file exists $::env(CR_SPEF)]} {
  read_spef $::env(CR_SPEF)
} else {
  if {[file exists /work/setRC_rcx.tcl]} { source /work/setRC_rcx.tcl }
  estimate_parasitics -placement
}
# signoff frame (vclk_corner.tcl + signoff.py FF overlay): FF core-tap overlay, bound FF vclk insertion, boundary-hold overlay (input min -40, output min 0)
if {$corner eq "FF" && [info exists ::env(CR_OVERLAY)] && $::env(CR_OVERLAY) ne "" && [file exists $::env(CR_OVERLAY)]} { read_sdc $::env(CR_OVERLAY); puts "OT_CR_OVERLAY $::env(CR_OVERLAY)" }
if {[info exists ::env(CR_VCLK)] && $::env(CR_VCLK) ne "" && [llength $virt]} {
  set_clock_latency -source $::env(CR_VCLK) [lindex $virt 0]
  if {$corner eq "FF" && [llength $virt] == 1} {
    set ckp {}
    foreach c [all_clocks] { foreach s [get_property $c sources] { if {[llength [get_ports -quiet [get_full_name $s]]]} { lappend ckp [get_full_name $s] } } }
    set din {}
    foreach p [all_inputs] { if {[get_full_name $p] ni $ckp} { lappend din $p } }
    if {[llength $din]} { set_input_delay -min -40 -clock [lindex $virt 0] $din }
    set omin 0; if {[info exists ::env(CR_OUTMIN)] && $::env(CR_OUTMIN) ne ""} { set omin $::env(CR_OUTMIN) }   ;# kit's signoff.json corners.ff.overlay out_min
    if {[llength [all_outputs]]} { set_output_delay -min $omin -clock [lindex $virt 0] [all_outputs] }
  }
}
set smax $::env(CR_SMAX); set K $::env(CR_K)
set fh [open $out/pairs_${corner}_${mode}.tsv w]
set n 0; set w 1e9
foreach pe [find_timing_paths -path_delay $mode -slack_max $smax -group_path_count 400000 -endpoint_path_count $K -unique_paths_to_endpoint -sort_by_slack] {
  set s [get_property $pe startpoint]; set e [get_property $pe endpoint]
  set sl [get_property $pe slack]
  puts $fh "[get_full_name $s]\t[get_full_name $e]\t[format %.2f $sl]"
  incr n; if {$sl < $w} { set w $sl }
}
close $fh
puts "OT_CR_PAIRS $corner $mode n $n worst $w"
# sinks: every register clock pin: driver instance of its clock net (leaf group), propagated max/min arrival
set blk [ord::get_db_block]
# LEAF-GATE 12-05: common-point dump for CPPR credit.  chain_<corner>.tsv: clock_cell parent_clock_cell out_arr_max out_arr_min
proc ot_cr_ckdrv {inst} {
  set pick NULL
  foreach t [$inst getITerms] { if {[$t isInputSignal]} {
    if {$pick eq "NULL" || [[$t getMTerm] getName] in {CLK A}} { set pick $t } } }
  if {$pick eq "NULL" || [$pick getNet] eq "NULL"} { return NULL }
  foreach d [[$pick getNet] getITerms] { if {[$d isOutputSignal]} { return [$d getInst] } }
  return NULL
}
proc ot_cr_chain {inst fh} {
  global ot_cr_seen
  while {$inst ne "NULL"} {
    set n [$inst getName]
    if {[info exists ot_cr_seen($n)]} return
    set ot_cr_seen($n) 1
    set a1 ""; set a2 ""; set on ""
    foreach t [$inst getITerms] { if {[$t isOutputSignal]} { set on "$n/[[$t getMTerm] getName]"; break } }
    if {$on ne ""} { catch { set p [get_pins -quiet [string map {\[ \\\[ \] \\\]} $on]]; set a1 [get_property $p arrival_max_rise]; set a2 [get_property $p arrival_min_rise] } }
    set up [ot_cr_ckdrv $inst]
    puts $fh "$n\t[expr {$up eq "NULL" ? "PORT" : [$up getName]}]\t$a1\t$a2"
    set inst $up
  }
}
set cf [open $out/chain_$corner.tsv w]
set sf [open $out/sinks_$corner.tsv w]
set ns 0; set nq 0
array set parent_of {}
proc ot_cr_drv {blk inst} {
  # driver instance of the first input-signal net of INST (the clock buffer feeding a clock buffer)
  foreach t [$inst getITerms] {
    if {[$t isInputSignal]} {
      set net [$t getNet]; if {$net eq "NULL"} { return "?" }
      foreach d [$net getITerms] { if {[$d isOutputSignal]} { return [[$d getInst] getName] } }
      return "PORT"
    }
  }
  return "?"
}
foreach p [all_registers -clock_pins] {
  set pn [get_full_name $p]
  set a1 ""; set a2 ""
  catch {set a1 [get_property $p arrival_max_rise]}
  catch {set a2 [get_property $p arrival_min_rise]}
  set g "?"; set gp "?"
  set it NULL
  if {[catch {set it [sta::sta_to_db_pin $p]}]} { set it [$blk findITerm $pn] }
  if {$it ne "NULL"} {
    set net [$it getNet]
    if {$net ne "NULL"} {
      set g "PORT"
      foreach t [$net getITerms] { if {[$t isOutputSignal]} {
        set gi [$t getInst]; set g [$gi getName]
        if {![info exists parent_of($g)]} { set parent_of($g) [ot_cr_drv $blk $gi] }
        set gp $parent_of($g); ot_cr_chain $gi $cf; break } }
    }
  }
  if {$g eq "?"} { incr nq }
  puts $sf "$pn\t$g\t$gp\t$a1\t$a2"
  incr ns
}
close $sf
close $cf
puts "OT_CR_CHAIN $corner cells [array size ot_cr_seen]"
puts "OT_CR_SINKS $corner n $ns unresolved_group $nq"
exit
