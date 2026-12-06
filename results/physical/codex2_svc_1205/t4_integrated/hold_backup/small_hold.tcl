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

source /code/seat.tcl
set blk [ord::get_db_block];set db [ord::get_db]
proc ff_negative {tag update} {
 global target
 set rr [all_registers -clock_pins]
 set ps [find_timing_paths -from $rr -path_delay min -group_path_count 10000 -endpoint_path_count 1 -unique_paths_to_endpoint -slack_max 0 -sort_by_slack]
 set f [open /out/ff.$tag.tsv w]; set n 0;set so 0
 foreach pe $ps {
  set sp [get_property $pe startpoint]; set ep [get_property $pe endpoint]
  if {[$sp is_top_level_port] || [$ep is_top_level_port]} continue
  set slack [sta::time_sta_ui [$pe slack]]; if {$slack>=0} continue
  set sn [get_full_name $sp];set en [get_full_name $ep];incr n
  puts $f [join [list $slack $sn $en] "\t"]
  if {![string match "*g_smt_u_tgt.g_bank*\.u_wr/*" $sn] || ![regexp {g_smt_u_tgt[.]g_bank.*[.]u_mem/(wd_in|w_addr_in|we_in|wen|w_mask_in)} $en]} continue
  incr so
  if {!$update} continue
  set pin [sta::sta_to_db_pin $ep]
  if {$pin eq "NULL" || ![$pin isInputSignal] || ![[[$pin getInst] getMaster] isBlock]} {error "invalid SRAM hold pin $en"}
  dict set target $en $pin
 }
 close $f
 puts "FF_NEGATIVE $tag total=$n service_so=$so"
}
set target {}
foreach {tag table} {native /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl kit /work/setRC_rcx.tcl cal /work/rc_wire_cal.tcl} {
 source $table;estimate_parasitics -placement;ff_negative before.$tag 1
}
if {![dict size $target]} {error "no negative internal SO branches"}
set m [$db findMaster BUFx2_ASAP7_75t_R]
seat_init $blk
set f [open /out/insert.tsv w]; set count 0
dict for {name pin} $target {
 lassign [$pin getAvgXY] ok x y; if {!$ok} {error "pin missing geometry $name"}
 set old [$pin getNet]; set nm eco_hold_so_[incr count]
 if {[$blk findInst $nm] ne "NULL"} {error "collision $nm"}
 lassign [seat $x $y [$m getWidth] [$m getHeight]] xx yy orient
 set i [odb::dbInst_create $blk $m $nm]; set n [odb::dbNet_create $blk ${nm}_n]
 $i setOrient $orient; $i setLocation $xx $yy; $i setPlacementStatus PLACED
 [$i findITerm A] connect $old; [$i findITerm Y] connect $n
 $pin disconnect; $pin connect $n
 puts $f [join [list $nm $name [$old getName] $xx $yy $orient] "\t"]
}
close $f
puts "SO_HOLD_BUFFERS $count"
check_placement -verbose
puts SO_HOLD_LEGAL
foreach {tag table} {native /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl kit /work/setRC_rcx.tcl cal /work/rc_wire_cal.tcl} {
 source $table;measure_ff after.$tag;ff_negative after.$tag 0
}
write_db /out/guarded.odb
puts SO_HOLD_FINISHED
