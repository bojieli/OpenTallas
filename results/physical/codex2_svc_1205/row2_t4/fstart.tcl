set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach group {AO INVBUF OA SIMPLE SEQ} {
  if {$group eq "SEQ" && $vt ne "RVT"} continue
  if {$group in {INVBUF SEQ}} {set d /work/nomcap} else {set d $root}
  foreach l [glob $d/asap7sc7p5t_${group}_${vt}_TT*.lib*] {read_liberty $l}
 }
}
foreach l [glob /work/macros/*_tt.lib] {read_liberty $l}
read_db $::env(ECO_DB)
read_sdc $::env(ECO_SDC)
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
set blk [ord::get_db_block]
set db [ord::get_db]
set libs [$db getLibs]
source /work/tt_path_dump.tcl
proc summary {j} {
 estimate_parasitics -placement
 puts "RESULT step=$j wns=[sta::worst_slack -max] tns=[sta::total_negative_slack -max]"
 report_checks -path_delay max -sort_by_slack -group_path_count 8 -fields {cap slew fanout} -digits 2 > /out/paths.$j.rpt
}
summary before
check_placement -verbose
proc c_iterm {blk p} {
 set name [get_full_name $p]; set k [string last / $name]
 if {$k<0} {return NULL}
 set n [string range $name 0 $k-1]; set i [$blk findInst $n]
 if {$i eq "NULL"} {set i [$blk findInst [string map {\\ ""} $n]]}
 if {$i eq "NULL"} {return NULL}
 return [$i findITerm [string range $name $k+1 end]]
}
set st [get_ports -regexp {cland_fstart_in_attn_i2.*}]
set fd [open /out/manifest.tsv w]; set ops {}; set starts {}
foreach pe [find_timing_paths -from $st -path_delay max -group_path_count 2500 -endpoint_path_count 1 -unique_paths_to_endpoint] {
 set ep [get_full_name [get_property $pe endpoint]]
 if {![string match {*u_wen/q$*/D} $ep]} continue
 dict set starts [get_full_name [get_property $pe startpoint]] 1
 foreach pt [get_property $pe points] {
  set pin [get_property $pt pin]; if {![$pin is_driver]} continue
  set t [c_iterm $blk $pin]; if {$t eq "NULL"} continue
  set i [$t getInst]; set name [$i getName]; set old [[$i getMaster] getName]
  if {[regexp {^input[0-9]+$} $name] && [string match BUFx* $old]} {set new BUFx12f_ASAP7_75t_SL
  } elseif {[string match {u_bound.u_cland_attn_i2/_*} $name] && [string match AND2x* $old]} {set new AND2x4_ASAP7_75t_SL
  } elseif {[string match {u_bound.u_cland_attn_i2/fanout*} $name] && [string match BUFx* $old]} {set new BUFx10_ASAP7_75t_SL
  } elseif {[string match {u_bound.u_cland_attn_i2/wire*} $name] && [string match BUFx* $old]} {set new BUFx12f_ASAP7_75t_SL
  } else {continue}
  if {![dict exists $ops $name]} {dict set ops $name $new; puts $fd "$name\t$old\t$new"}
 }
}
close $fd; puts "FSTART detected [dict size $ops] matched gates and [dict size $starts] start ports"
if {[dict size $ops]<8} {error "FSTART cone too small"}
source /out/seat.tcl
source /out/apply_fall.tcl
source /out/compact_bounded.tcl
set rect {49680 272160 66852 871560}
lassign $rect xl yl xh yh
set count 0
foreach i [$blk getInsts] {
 if {![string match {u_bound.u_cland_attn_i2/*u_wen/q$*} [$i getName]]} continue
 incr count; set bb [$i getBBox]
 if {[$bb xMin]<$xl || [$bb yMin]<$yl || [$bb xMax]>$xh || [$bb yMax]>$yh} {error "Row2 source WEN outside expected band: [$i getName]"}
}
puts "FSTART constrained WEN=$count"
seat_init $blk
set grow [cland_fstart_repower /out/manifest.tsv]
foreach n $grow {
 set i [$blk findInst $n]; set m [$i getMaster]; lassign [$i getLocation] x y
 lassign [seat $x $y [$m getWidth] [$m getHeight]] xx yy o
 $i setOrient $o; $i setLocation $xx $yy
}
cland_fstart_compact 0.30 /out/manifest.tsv
check_placement -verbose
write_db /out/fstart.odb
summary legal
ot_tt_path_dump /out/endpoints.tsv 500
puts FSTART_DONE
