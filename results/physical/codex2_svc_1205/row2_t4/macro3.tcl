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
source /work/setRC_rcx.tcl
set blk [ord::get_db_block]
set db [ord::get_db]
set libs [$db getLibs]
source /work/tt_path_dump.tcl
proc summary {j} {
 estimate_parasitics -placement
 puts "RESULT step=$j wns=[sta::worst_slack -max] tns=[sta::total_negative_slack -max]"
 report_checks -path_delay max -sort_by_slack -group_path_count 8 -fields {cap slew fanout} -digits 2 > /out/paths.$j.rpt
}
set f [open /vt/swaps.tsv r]
set nswap 0
while {[gets $f line]>=0} {
 lassign [split $line "\t"] pass n old new
 if {[regexp {^(DFF|LATCH)} $old]} continue
 set i [$blk findInst $n]
 if {$i eq "NULL"} {error "missing $n"}
 if {[[$i getMaster] getName] ne $old || ![$i swapMaster [$db findMaster $new]]} {error "failed to replay $n"}
 incr nswap
}
close $f
puts "MACRO exact_lib_swaps=$nswap"
# Baseline and legal checks were recorded in macro.log before the first edit
set original {}
foreach i [$blk getInsts] {
 dict set original [$i getName] [list [[$i getMaster] getWidth] [$i getLocation] [$i getOrient]]
}
set_opt_config -sizing_leakage_limit 1000
set banks {}
set boxes {}
set connected {}
set dbu [$blk getDbUnitsPerMicron]
foreach i [$blk getInsts] {
 if {![regexp {g_bank.*u_mem$} [$i getName]] || [[$i getMaster] getName] ne "ot_sram_1r1w_32x64_m1"} continue
 lappend banks $i
 lassign [$i getLocation] x y
 if {abs($y/double($dbu)-1611.372)>0.1} {error "unexpected bank y=$y units=$dbu"}
 set prior [$i getPlacementStatus]
 $i setPlacementStatus PLACED
 $i setLocation $x [expr {$y-round(846.720*$dbu)}]
 $i setPlacementStatus $prior
 set b [$i getBBox]; lappend boxes [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
 foreach t [$i getITerms] {
  if {[$t getSigType] ne "SIGNAL" || [$t getNet] eq "NULL"} continue
  lappend connected $t
 }
}
if {[llength $banks]!=4} {error "wanted four banks, got [llength $banks]"}
puts "MACRO shift banks=[llength $banks] signal_pins=[llength $connected] boxes=$boxes"
set q {}
set stripped {}
foreach t $connected {lappend q [list [$t getNet] [$t getIoType]]}
set seen {}
for {set j 0} {$j < [llength $q]} {incr j} {
 lassign [lindex $q $j] n dir; set key [list [$n getId] $dir]
 if {[dict exists $seen $key]} continue
 dict set seen $key 1
 foreach t [$n getITerms] {
  if {[$t getIoType] eq $dir} continue
  set i [$t getInst]; set name [$i getName]
  if {![regexp {(^|/)(wire|fanout|load_slew|max_cap)[0-9]+$} $name] || ![string match BUF* [[$i getMaster] getName]]} continue
  if {[$i getPlacementStatus] in {FIRM LOCKED COVER} || [$i isDoNotTouch]} continue
  dict set stripped $name 1
  foreach ot [$i getITerms] {
   if {[$ot getIoType] eq $dir && [$ot getSigType] eq "SIGNAL" && [$ot getNet] ne "NULL"} {lappend q [list [$ot getNet] $dir]}
  }
 }
}
source /work/loop_strip.tcl
puts "MACRO buffer_remove [ls_remove $blk [dict keys $stripped]] of [dict size $stripped]"
set ::env(CAP_MARGIN) 20; set ::env(SLEW_MARGIN) 50; set ::env(OT_PLACE_MAX_TRANSITION) 320
puts "MACRO direct_nets_repaired [ls_repair $blk $connected]"
summary macro
# Require donor and target to have the same hard-macro geometry after the four-bank change.
set row_count 0; set tap_count 0; set hard_count 0
set terrain_rows {}; set terrain_taps {}; set corr {}
set f [open /terrain.tsv r]
while {[gets $f l]>=0} {
 set fields [split $l "\t"]
 switch [lindex $fields 0] {
  R {lappend terrain_rows $fields}
  T {lappend terrain_taps $fields}
  M {
   lassign $fields kind n mn x y orient st
   set i [$blk findInst $n]
   if {$i eq "NULL" || [[$i getMaster] getName] ne $mn || [$i getLocation] ne [list $x $y] || [$i getOrient] ne $orient} {error "donor mismatch on hard macro $n"}
   incr hard_count
  }
 }
}
close $f
set hc 0
foreach i [$blk getInsts] {if {[[$i getMaster] isBlock]} {incr hc}}
if {$hc!=$hard_count || $hc!=27} {error "hard macro inventory $hc/$hard_count"}
set sites {}
foreach r [$blk getRows] {
 dict set sites [[$r getSite] getName] [$r getSite]
 odb::dbRow_destroy $r
}
set spans {}
foreach fields $terrain_rows {
 lassign $fields kind n site x y orient dir count space
 odb::dbRow_create $blk $n [dict get $sites $site] $x $y $orient $dir $count $space
 dict lappend spans $y [list $x [expr {$x+$space*$count}] $space]
 incr row_count
}
foreach i [$blk getInsts] {
 if {[[$i getMaster] getType] ne "CORE_WELLTAP"} continue
 foreach t [$i getITerms] {
  if {[$t getSigType] ni {POWER GROUND} && [$t getNet] ne "NULL"} {error "signal on tap [$i getName]"}
 }
 $i setPlacementStatus PLACED
 odb::dbInst_destroy $i
}
set taps {}
foreach fields $terrain_taps {
 lassign $fields kind n mn x y orient st
 set m [$db findMaster $mn]
 if {$m eq "NULL" || [$m getType] ne "CORE_WELLTAP"} {error "donor tap master $mn"}
 set i [odb::dbInst_create $blk $m $n]
 $i setOrient $orient; $i setLocation $x $y; $i setPlacementStatus $st
 set bb [$i getBBox]; dict lappend taps [$bb yMin] [list [$bb xMin] [$bb xMax]]
 incr tap_count
}
puts "TERRAIN macro_match=$hard_count rows=$row_count taps=$tap_count"
# Keep every legal original position. Only initial overlaps, changed cells and new cells can move.
set conflict {}
foreach i [$blk getInsts] {
 set m [$i getMaster]; if {[$m isBlock] || [$m getType] eq "CORE_WELLTAP"} continue
 set bb [$i getBBox]; set x [$bb xMin]; set y [$bb yMin]; set xmax [$bb xMax]
 set ok 0
 if {[dict exists $spans $y]} {foreach seg [dict get $spans $y] {
  lassign $seg st en sp
  if {$x >= $st && $xmax <= $en && ($x-$st)%$sp==0} {set ok 1; break}
 }}
 if {$ok && [dict exists $taps $y]} {foreach t [dict get $taps $y] {
  lassign $t st en; if {$x<$en && $xmax>$st} {set ok 0; break}
 }}
 if {!$ok} {dict set conflict [$i getName] [$i getPlacementStatus]}
}
set hist {}
dict for {n s} $conflict {dict incr hist $s}
puts "TERRAIN conflicts=$hist"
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
 if {[$m isBlock] || [$m getType] eq "CORE_WELLTAP" || (![dict exists $conflict $n] && [dict exists $original $n] && [dict get $original $n] eq [list $w $loc [$i getOrient]])} {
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
  if {$st in {FIRM LOCKED COVER}} {error "refusing to move fixed signal instance [$i getName]"}
  $i setOrient $o; $i setLocation $x $y; $i setPlacementStatus PLACED
 }
 close $f
}
check_placement -verbose
write_db /out/macro.odb
summary legal
source /work/rc_wire_cal.tcl
summary calibrated
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
summary platform
ot_tt_path_dump /out/endpoints.tsv 500
puts REPAIR_FINISHED
