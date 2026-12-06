set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach group {AO INVBUF OA SIMPLE SEQ} {
  if {$group in {INVBUF SEQ}} {set d /work/nomcap} else {set d $root}
  foreach l [glob $d/asap7sc7p5t_${group}_${vt}_TT*.lib*] {read_liberty $l}
 }
}
foreach l [glob /work/macros/*_tt.lib] {read_liberty $l}
read_db $::env(ECO_DB)
read_sdc $::env(ECO_SDC)
source /work/setRC_rcx.tcl
set blk [ord::get_db_block]
set db [ord::get_db]
set libs [$db getLibs]
source /work/tt_path_dump.tcl
proc observe {label} {
 estimate_parasitics -placement
 puts "RESET_SUMMARY $label [sta::worst_slack -max] [sta::total_negative_slack -max]"
 report_checks -path_delay max -sort_by_slack -group_path_count 8 -fields {cap slew fanout} -digits 2 > /out/fullreset.$label.paths.rpt
}
source /code/multi_reset.tcl
set fp [open /code/fit_moves.tsv r]
set cnt 0
while {[gets $fp line]>=0} {
 lassign [split $line "\t"] name x y orient
 set i [$blk findInst $name]
 if {$i eq "NULL"} {error "fit cell missing $name"}
 $i setOrient $orient; $i setLocation $x $y
 incr cnt
}
close $fp
if {$cnt!=485} {error "expected 485 wirefit moves, got $cnt"}
puts "WIRE_FIT_MOVES $cnt"
set fp [open /code/fit_moves_platform.tsv r]
set cnt 0
while {[gets $fp line]>=0} {
 lassign [split $line "\t"] name x y orient
 set i [$blk findInst $name]
 if {$i eq "NULL"} {error "fit cell missing $name"}
 $i setOrient $orient; $i setLocation $x $y
 incr cnt
}
close $fp
if {$cnt!=494} {error "expected 494 wirefit moves, got $cnt"}
puts "WIRE_FIT_MOVES $cnt"

estimate_parasitics -placement
svc_reset::rebind /work/reset_tree.tcl /out
source /work/setRC_rcx.tcl

source /code/seat.tcl
set src [$blk findInst {u_bound.u_cland_origin/_28_}]
set dst [$blk findInst {u_bound.u_cland_rstart_tx/_0_}]
proc driving_pin {net} {
 set found {}
 foreach it [$net getITerms] {if {[$it isOutputSignal]} {lappend found $it}}
 if {[llength $found]!=1} {return {}}
 return [lindex $found 0]
}
set origin {}
foreach o [$src getITerms] {if {[$o isOutputSignal]} {set origin [$o getNet]}}
if {$origin eq ""} {error "no origin output"}
set sink {}
foreach it [$dst getITerms] {
 if {![$it isInputSignal]} continue
 set n [$it getNet]; set k 0
 while {$n ne $origin && $k<100} {
  set driver [driving_pin $n]; if {$driver eq ""} break
  set di [$driver getInst];set mn [[$di getMaster] getName]
  if {![regexp {^(BUF|HB|CKBUF)} $mn]} break
  set a {};foreach p [$di getITerms] {if {[$p isInputSignal]} {lappend a [$p getNet]}}
  if {[llength $a]!=1} break
  set n [lindex $a 0];incr k
 }
 if {$n eq $origin} {set sink $it;set oldhops $k;break}
}
if {$sink eq ""} {error "no positive buffer-only path to endpoint gating cell"}
set endp [get_pins -hierarchical *cland_rstart_tx/q*DFF*/D]
proc edge_meas {label endp} {
 estimate_parasitics -placement
 set p [lindex [find_timing_paths -to $endp -path_delay max -sort_by_slack -group_path_count 1] 0]
 if {$p eq ""} {error "missing rstart capture path"}
 set margin [sta::time_sta_ui [$p slack]]
 puts "EDGE_SUMMARY $label WNS=[sta::worst_slack -max] TNS=[sta::total_negative_slack -max] branch=$margin"
}

seat_init $blk
lassign [[driving_pin $origin] getAvgXY] ok x0 y0
lassign [$sink getAvgXY] ok x1 y1
set N 8; set net $origin; set m [$db findMaster BUFx12f_ASAP7_75t_SL]
for {set j 1} {$j<=$N} {incr j} {
 set x [expr {round($x0+double($j)*($x1-$x0)/($N+1))}]
 set y [expr {round($y0+double($j)*($y1-$y0)/($N+1))}]
 lassign [seat $x $y [$m getWidth] [$m getHeight]] xx yy orient
 set name eco_cstart_$j; if {[$blk findInst $name] ne "NULL"} {error "duplicate $name"}
 set i [odb::dbInst_create $blk $m $name];set new [odb::dbNet_create $blk ${name}_net]
 $i setOrient $orient; $i setLocation $xx $yy; $i setPlacementStatus PLACED
 [$i findITerm A] connect $net; [$i findITerm Y] connect $new;set net $new
 puts "EDGE_SEAT $name $x $y => $xx $yy"
}
$sink disconnect; $sink connect $net
puts "EDGE_REPLACED original_positive_buffers=$oldhops new=$N"



source /code/apply_fall.tcl
set grown [cland_fstart_repower /code/fall_swaps.tsv]
foreach name $grown {
 set i [$blk findInst $name]; if {$i eq "NULL"} {error "missing grown $name"}
 set m [$i getMaster]
 lassign [$i getLocation] x y
 lassign [seat $x $y [$m getWidth] [$m getHeight]] cx cy orient
 $i setOrient $orient; $i setLocation $cx $cy
 puts "CLAND_LEGAL_SEAT $name $x $y $cx $cy"
}
source /code/compact_bounded.tcl
cland_fstart_compact 0.30 /code/fall_swaps.tsv
estimate_parasitics -placement
puts "COMPOSE_SETUP [sta::worst_slack -max] [sta::total_negative_slack -max]"
check_placement -verbose;puts COMPOSE_PLACEMENT_LEGAL
ot_tt_path_dump /out/endpoints.kit.tsv 500
source /work/rc_wire_cal.tcl
estimate_parasitics -placement
puts "COMPOSE_CAL_SETUP [sta::worst_slack -max] [sta::total_negative_slack -max]"
source /work/tt_path_dump.tcl
ot_tt_path_dump /out/endpoints.cal.tsv 500
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
estimate_parasitics -placement
puts "COMPOSE_NATIVE_SETUP [sta::worst_slack -max] [sta::total_negative_slack -max]"
ot_tt_path_dump /out/endpoints.native.tsv 500
write_db /out/composed.odb

puts COMPOSE_FINISHED
