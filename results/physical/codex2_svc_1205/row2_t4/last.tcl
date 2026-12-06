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
# Guard all logic changes by originally connected signal, exact inverter parity and one output driver.
proc exactly_one_output {i} {
 set os {}
 foreach q [$i getITerms] {if {[$q isOutputSignal]} {lappend os $q}}
 if {[llength $os]!=1} {error "expected one output of [$i getName]"}
 return [lindex $os 0]
}
proc source_trace {it top} {
 set n [$it getNet]; set visited {}; set neg 0
 while {$n ne $top} {
  if {$n eq "NULL" || [dict exists $visited $n] || [llength [$n getBTerms]]} {error "disconnected, looping or port-fed spur"}
  dict set visited $n 1; set drv {}
  foreach q [$n getITerms] {if {[$q isOutputSignal]} {lappend drv $q}}
  if {[llength $drv]!=1} {error "not a single driver"}
  set i [[lindex $drv 0] getInst]; set m [[$i getMaster] getName]
  if {[string match INVx* $m]} {set neg [expr {!$neg}]} elseif {![string match BUFx* $m]} {error "unexpected logic $m"}
  set n [[$i findITerm A] getNet]
 }
 return [list $neg [dict size $visited]]
}
proc branch {src_pin leaf label pitch {reference ""}} {
 global blk db
 set orig [$src_pin getNet]
 if {$reference eq ""} {set reference $src_pin}
 lassign [source_trace $leaf [$reference getNet]] flip hops
 lassign [$src_pin getAvgXY] ok x0 y0; lassign [$leaf getAvgXY] ok x1 y1
 set dbu [$blk getDbUnitsPerMicron]
 set n [expr {max(2,ceil((abs($x1-$x0)+abs($y1-$y0))/(double($pitch)*$dbu)))}]
 set prev $orig
 for {set j 0} {$j<$n} {incr j} {
  set master BUFx12f_ASAP7_75t_SL
  if {$j==0 && $flip} {set master INVx8_ASAP7_75t_SL}
  set m [$db findMaster $master]
  set x [expr {round($x0+double($j)/$n*($x1-$x0))}]
  set y [expr {round($y0+double($j)/$n*($y1-$y0))}]
  lassign [seat $x $y [$m getWidth] [$m getHeight]] px py orient
  set name c2s_final_${label}_$j
  set i [odb::dbInst_create $blk $m $name]; set nxt [odb::dbNet_create $blk ${name}_n]
  $i setOrient $orient; $i setLocation $px $py; $i setPlacementStatus PLACED
  [$i findITerm A] connect $prev; [exactly_one_output $i] connect $nxt
  puts "SPUR_SITE $label $j $master $x $y $px $py"
  set prev $nxt
 }
 $leaf disconnect; $leaf connect $prev
 lassign [source_trace $leaf $orig] checked newhops
 if {$checked!=$flip} {error "spur parity mismatch $label"}
 puts "SPUR_PROOF $label fanin=[[[$src_pin getInst] getMaster] getName] parity=$flip old=$hops new=$newhops"
 return $prev
}
proc discard_spur {label} {
 global blk
 set nodes {}
 for {set i 0} {1} {incr i} {
  set name c2s_final_${label}_$i
  set inst [$blk findInst $name]; if {$inst eq "NULL"} break
  lappend nodes [list $inst [$blk findNet ${name}_n]]
 }
 foreach pair [lreverse $nodes] {
  lassign $pair inst net
  if {[llength [$net getITerms]]!=1 || [llength [$net getBTerms]]} {error "refuse to remove a spur with external loads"}
  odb::dbInst_destroy $inst; odb::dbNet_destroy $net
 }
}
proc leaf_score {leaf} {
 foreach pe [find_timing_paths -path_delay max -slack_max 25 -group_path_count 3500 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
  set ep [sta::sta_to_db_pin [$pe pin]]
  if {$ep eq $leaf} {return [sta::time_sta_ui [$pe slack]]}
 }
 return 25.0
}
proc vt {nm} {
 global blk db
 set i [$blk findInst $nm]
 if {$i eq "NULL"} {error "missing checked cell $nm"}
 set m [$i getMaster]; set name [$m getName]
 if {![regexp {^(.+_ASAP7_75t)_[RL]$} $name -> prefix]} {return}
 if {[regexp {^(DFF|LAT)} $name]} {error "unexpected seq $nm"}
 set target [$db findMaster ${prefix}_SL]
 if {$target eq "NULL" || [$m getWidth]!=[$target getWidth] || [$m getHeight]!=[$target getHeight]} {error "incompatible VT $name"}
 if {![$i swapMaster $target]} {error "VT swap failed $nm"}
 puts "VT $nm $name [$target getName]"
}
source /out/seat.tcl
seat_init $blk
foreach n {_152362_ _154464_ _000347_ _138153_ _000350_ _143599_ _018534_ _151722_ _140108_ _152580_ _010311_ _008992_ _153953_ u_bound.u_rrl_364/_1_ wire242790} {vt $n}
set src [exactly_one_output [$blk findInst u_bound.u_bin_i_u_rsv_09_Q_p_2/wire233026]]
set pin_name {u_bound.u_u_rsv_u_u_sx.g_r\[1\].g_f\[3\].g_gi.g_c\[0\].u_g0.genblk1.genblk1.g_we.u.u.o\[269\]$_DFF_PN0_}
set cell [$blk findInst $pin_name]
if {$cell eq "NULL"} {error "missing counted leaf $pin_name"}
set leaf [$cell findITerm D]
set orig [$leaf getNet]
set n1 [branch $src $leaf sx45 83]
global_connect
check_placement -verbose
summary spur
set best [sta::worst_slack -max]; set qslack [leaf_score $leaf]
puts "SX_LEAF long=$qslack"
if {$qslack < -42} {
 # Compare a shorter spur sourced from the existing mid-cone inverter, with no extra inversion.
 $leaf disconnect; $leaf connect $orig
 set inv [exactly_one_output [$blk findInst u_bound.u_bin_i_u_rsv_09_Q_p_2/_1650_]]
 set n2 [branch $inv $leaf sx45short 78]
 global_connect
 check_placement -verbose
 summary spur_short
 set second [leaf_score $leaf]
 puts "SX_LEAF short=$second"
 if {[sta::worst_slack -max] < $best || $second < $qslack} {
  $leaf disconnect; $leaf connect $n1; discard_spur sx45short
 } else {discard_spur sx45}
}
# Use the original input and clock waveforms with an additional identical register only if both direct trees miss.
estimate_parasitics -placement
set initial [sta::worst_slack -max]
if {[leaf_score $leaf] < -42} {
 set chosen [$leaf getNet]
 $leaf disconnect; $leaf connect $orig
 set original_ff [$blk findInst {u_bound.u_bin_i_u_rsv_09_Q_p_2/q\[45\]$_DFF_P_}]
 set oldq [exactly_one_output $original_ff]
 set newff [odb::dbInst_create $blk [$original_ff getMaster] c2s_final_sx45_copy]
 set oldd [$original_ff findITerm D]; set oldnet [$oldd getNet]; set m [$original_ff getMaster]
 lassign [$oldd getAvgXY] ok x0 y0; lassign [$leaf getAvgXY] ok x1 y1
 set tx [expr {round($x0+0.40*($x1-$x0))}]; set ty [expr {round($y0+0.40*($y1-$y0))}]
 lassign [seat $tx $ty [$m getWidth] [$m getHeight]] fx fy orient
 $newff setOrient $orient; $newff setLocation $fx $fy; $newff setPlacementStatus PLACED
 foreach p [$original_ff getITerms] {
  if {[$p getIoType] ne "INPUT" || [$p getSigType] in {POWER GROUND} || $p eq $oldd} continue
  set to [$newff findITerm [[$p getMTerm] getName]]
  $to connect [$p getNet]
  if {[$to getNet] eq "NULL" || [$to getNet] ne [$p getNet]} {error "mismatched copied pin"}
 }
 set nd [$newff findITerm D]; set nq [exactly_one_output $newff]
 set qnet [odb::dbNet_create $blk c2s_final_copy_q_net]; $nq connect $qnet
 set count [expr {max(2,ceil((abs($fx-$x0)+abs($fy-$y0))/(90.0*[$blk getDbUnitsPerMicron])))}]
 set prev $oldnet; set master [$db findMaster BUFx12f_ASAP7_75t_SL]
 for {set j 0} {$j<$count} {incr j} {
  set name c2s_final_copyd_$j
  set xi [expr {round($x0+double($j)/$count*($fx-$x0))}]
  set yi [expr {round($y0+double($j)/$count*($fy-$y0))}]
  lassign [seat $xi $yi [$master getWidth] [$master getHeight]] xx yy oo
  set i [odb::dbInst_create $blk $master $name]; set nn [odb::dbNet_create $blk ${name}_n]
  $i setOrient $oo; $i setLocation $xx $yy; $i setPlacementStatus PLACED
  [$i findITerm A] connect $prev; [exactly_one_output $i] connect $nn; set prev $nn
 }
 $nd connect $prev
 lassign [source_trace $nd $oldnet] parity nbuf
 if {$parity!=0 || $nbuf!=$count} {error "clone D != original D"}
 set n3 [branch $nq $leaf copyq 83 $oldq]
 global_connect
 check_placement -verbose
 summary duplicate
 set qmetric [leaf_score $leaf]; set dmetric [leaf_score $nd]
 puts "SX_LEAF copy_q=$qmetric copy_d=$dmetric loc=$fx,$fy"
 if {[sta::worst_slack -max] < $initial} {
  $leaf disconnect; $leaf connect $chosen
  discard_spur copyq
  odb::dbInst_destroy $newff; odb::dbNet_destroy $qnet; discard_spur copyd
 } else {
  if {$chosen eq $n1} {discard_spur sx45} else {discard_spur sx45short}
 }
}
check_placement -verbose
summary final
ot_tt_path_dump /out/endpoints.tsv 500
write_db /out/last.odb
source /work/setRC_rcx.tcl
summary kit
source /work/rc_wire_cal.tcl
summary calibrated
puts LAST_FINISHED
