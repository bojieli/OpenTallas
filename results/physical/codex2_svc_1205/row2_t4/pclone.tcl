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
set original {}
foreach i [$blk getInsts] {
 dict set original [$i getName] [list [[$i getMaster] getWidth] [$i getLocation] [$i getOrient]]
}
set_opt_config -sizing_leakage_limit 1000
# Recreate the P-valid register nearer its distant consumers, copying all signal inputs term-for-term.
proc c_iterm {blk p} {
 set name [get_full_name $p]; set k [string last / $name]
 if {$k<0} {return NULL}
 set n [string range $name 0 $k-1]; set i [$blk findInst $n]
 if {$i eq "NULL"} {set i [$blk findInst [string map {\\ ""} $n]]}
 if {$i eq "NULL"} {return NULL}
 return [$i findITerm [string range $name $k+1 end]]
}
proc c_xy {i} {
 set b [$i getBBox]
 return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]]
}
proc c_driver {n} {
 if {$n eq "NULL" || [llength [$n getBTerms]]} {return NULL}
 set ds {}; foreach p [$n getITerms] {if {[$p getIoType] eq "OUTPUT"} {lappend ds $p}}
 if {[llength $ds]!=1} {return NULL}
 return [lindex $ds 0]
}
proc c_trace {leaf} {
 set t $leaf; set seen {}; set neg 0
 while {1} {
  set n [$t getNet]; if {$n eq "NULL" || [dict exists $seen $n]} {return {}}
  dict set seen $n 1
  set d [c_driver $n]; if {$d eq "NULL"} {return {}}
  set i [$d getInst]; set m [[$i getMaster] getName]
  if {[string match INVx* $m]} {set neg [expr {!$neg}]} elseif {![string match BUFx* $m]} {return [list $d $neg]}
  set t [$i findITerm A]; if {$t eq "NULL"} {return {}}
 }
}
set dbu [$blk getDbUnitsPerMicron]; set groups {}; set seen {}
set path_n 0
foreach pe [find_timing_paths -path_delay max -slack_max -28 -group_path_count 1500 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
 set start [get_property $pe startpoint]
 if {![regexp {g_ptap_[0-9]+_v_q} [get_full_name $start]]} continue
 set root [c_iterm $blk $start]; if {$root eq "NULL" || [$root getIoType] ne "OUTPUT"} continue
 set reg [$root getInst]
 if {[$reg getGroup] ne "NULL" || [$reg getRegion] ne "NULL" || ![string match DFF* [[$reg getMaster] getName]]} continue
 incr path_n
 foreach pt [get_property $pe points] {
  set p [get_property $pt pin]; if {![$p is_load]} continue
  set leaf [c_iterm $blk $p]; if {$leaf eq "NULL" || [$leaf getIoType] ne "INPUT"} continue
  set i [$leaf getInst]; set m [[$i getMaster] getName]
  if {[regexp {^(INVx|BUFx)} $m]} continue
  set r [c_trace $leaf]
  if {![llength $r] || [lindex $r 0] ne $root} continue
  if {![dict exists $seen $leaf]} {
   lassign [c_xy $i] x y
   set key [list $root [expr {$x/(40*$dbu)}] [expr {$y/(40*$dbu)}]]
   dict lappend groups $key [list $leaf [lindex $r 1]]; dict set seen $leaf 1
  }
  break
 }
}
puts "PCLONE candidates paths=$path_n clusters=[dict size $groups] checked_loads=[dict size $seen]"
if {![dict size $groups]} {error "No checked P-valid loads found"}
set idx 0; set changes {}; set f [open /out/clones.tsv w]
dict for {key leaves} $groups {
 incr idx
 set root [lindex $key 0]; set orig [$root getInst]; set mn [[$orig getMaster] getName]
 set clone [odb::dbInst_create $blk [$orig getMaster] c2s_pv_copy_$idx]
 foreach input [$orig getITerms] {
  if {[$input getSigType] in {POWER GROUND}} continue
  if {[$input getIoType] eq "OUTPUT"} continue
  set n [$input getNet]; if {$n eq "NULL"} {error "unused port [$input getName]"}
  set new [$clone findITerm [[$input getMTerm] getName]]
  $new connect $n; lappend changes $new
 }
 set original_d [$orig findITerm D]; set ds [c_trace $original_d]
 if {[llength $ds]} {set driver [[lindex $ds 0] getInst]} else {set driver $orig}
 lassign [c_xy $driver] dx dy; set tx 0; set ty 0
 foreach rec $leaves {lassign [c_xy [[lindex $rec 0] getInst]] x y; incr tx $x; incr ty $y}
 set x [expr {round(0.85*$tx/[llength $leaves]+0.15*$dx)}]
 set y [expr {round(0.85*$ty/[llength $leaves]+0.15*$dy)}]
 $clone setLocation $x $y; $clone setPlacementStatus PLACED
 set nq [odb::dbNet_create $blk c2s_pv_q_$idx]; set q [$clone findITerm [[$root getMTerm] getName]]; $q connect $nq; lappend changes $q
 set ni NULL
 foreach rec $leaves {
  lassign $rec leaf neg
  if {$neg && $ni eq "NULL"} {
   set inv [odb::dbInst_create $blk [$db findMaster INVx4_ASAP7_75t_SL] c2s_pv_inv_$idx]
   set ni [odb::dbNet_create $blk c2s_pv_nq_$idx]
   $inv setLocation [expr {$x+300}] $y; $inv setPlacementStatus PLACED
   [$inv findITerm A] connect $nq; [$inv findITerm Y] connect $ni
  }
  if {$neg} {set dst $ni} else {set dst $nq}
  $leaf disconnect; $leaf connect $dst
  set trace [c_trace $leaf]
  if {[lindex $trace 0] ne $q || [lindex $trace 1]!=$neg} {error "clone connectivity mismatch"}
  lappend changes $leaf
  puts $f "$idx\t[$orig getName]\t[[$leaf getInst] getName]\t$x\t$y\t$neg"
 }
}
close $f
global_connect
source /work/loop_strip.tcl
set ::env(CAP_MARGIN) 20; set ::env(SLEW_MARGIN) 50; set ::env(OT_PLACE_MAX_TRANSITION) 320
puts "PCLONE repaired=[ls_repair $blk $changes]"
summary repaired
set f [open /out/seat.in w]
foreach r [$blk getRows] {
 lassign [$r getOrigin] x y
 puts $f "R $x $y [$r getSpacing] [$r getSiteCount] [[$r getSite] getHeight] [$r getOrient]"
}
proc keep {f box} {puts $f "F [$box xMin] [$box yMin] [$box xMax] [$box yMax]"}
foreach a [$blk getBlockages] {
 if {![catch {$a isSoft} soft] && $soft} continue
 keep $f [$a getBBox]
}
set movable {}
foreach i [$blk getInsts] {
 set n [$i getName]; set m [$i getMaster]; set loc [$i getLocation]; set w [$m getWidth]
 if {[dict exists $original $n] && [dict get $original $n] eq [list $w $loc [$i getOrient]]} {
  keep $f [$i getBBox]
 } else {
  if {[$m isBlock] || [$i getRegion] ne "NULL" || [$i getGroup] ne "NULL"} {error "cannot move constrained instance $n"}
  lappend movable $i
  lassign $loc x y; puts $f "C $x $y $w [$m getHeight]"
 }
}
close $f
puts "LOCAL_RESEAT cells=[llength $movable]"
if {[llength $movable]} {
 puts [exec /out/seat /out/seat.in /out/seat.out]
 set f [open /out/seat.out r]
 while {[gets $f line]>=0} {
  lassign $line id x y o; set i [lindex $movable $id]; set st [$i getPlacementStatus]
  $i setOrient $o; $i setLocation $x $y
  if {$st ni {FIRM LOCKED COVER}} {$i setPlacementStatus PLACED}
 }
 close $f
}
check_placement -verbose
write_db /out/clones.odb
summary legal
ot_tt_path_dump /out/endpoints.tsv 500
puts REPAIR_FINISHED
