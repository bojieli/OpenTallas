set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach g {AO INVBUF OA SIMPLE SEQ} {
  set d [expr {$g in {INVBUF SEQ} ? "/work/nomcap" : $root}]
  foreach l [glob $d/asap7sc7p5t_${g}_${vt}_FF*.lib*] {read_liberty $l}
 }
}
foreach l [glob /work/macros/*_ff.lib] {read_liberty $l}
read_db $::env(ECO_DB)
read_sdc $::env(ECO_SDC)
set ::env(OT_VCLK_FF) 364.5
source /work/vclk_corner.tcl
ot_vclk_bind ff
source /work/setRC_rcx.tcl
proc measure_ff {label} {
 estimate_parasitics -placement
 set global [sta::worst_slack -min]
 set tns [sta::total_negative_slack -min]
 set n 256;set found 0
 while {!$found && $n<=32768} {
  set p [find_timing_paths -from [all_registers -clock_pins] -path_delay min -group_path_count $n -endpoint_path_count 1 -sort_by_slack]
  foreach pe $p {
   set launch [get_property $pe startpoint];set ep [get_property $pe endpoint]
   if {[$launch is_top_level_port] || [$ep is_top_level_port]} continue
   set s [sta::time_sta_ui [$pe slack]];set a [get_full_name $launch];set b [get_full_name $ep]
   puts "FF_HOLD $label ALL=$global TNS=$tns INTERNAL=$s START=$a END=$b"
   set found 1;break
  }
  if {[llength $p]<$n} break
  set n [expr {2*$n}]
 }
 if {!$found} {error "no internal FF minimum in sorted sample"}
}
measure_ff kit
source /work/rc_wire_cal.tcl
measure_ff calibrated
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
measure_ff platform
