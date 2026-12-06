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
# Implement the proved payload half-select at the output of the positive-data inverter
# for the matched t4 role 0x054a43. All config, fault, write-enable and gather pins are unmodified.
source /work/loop_strip.tcl
set banks {}
foreach i [$blk getInsts] {
 if {[[$i getMaster] getName] eq "ot_sram_1r1w_32x64_m1" && [regexp {g_bank\\?\[([0-3])\\?\]\.u_mem$} [$i getName] -> b]} {dict set banks $b $i}
}
if {[dict size $banks]!=4} {error "missing banks: $banks"}
proc physical_driver {net} {
 set ds {}
 foreach it [$net getITerms] {if {[$it getIoType] eq "OUTPUT"} {lappend ds $it}}
 if {[llength $ds]!=1 || [llength [$net getBTerms]]} {error "ambiguous physical driver on [$net getName]"}
 return [lindex $ds 0]
}
set f [open /out/payload.tsv]; set done {}; set ends {}; set rem {}
while {[gets $f line]>=0} {
 lassign [split $line "\t"] bank bit inv qnet
 set idx [expr {$bank*64+$bit+256}]
 set i [$blk findInst $inv]
 if {$i eq "NULL" || ![string match INVx* [[$i getMaster] getName]]} {error "missing mapped payload inverter $inv"}
 set a [$i findITerm A]; set nq [$a getNet]
 set d [physical_driver $nq]
 while {[string match BUFx* [[[$d getInst] getMaster] getName]]} {
  set d [physical_driver [[[$d getInst] findITerm A] getNet]]
 }
 set dn [string map {\\ ""} [[$d getInst] getName]]
 set want [format {u_bound.u_u_rsv_u_g_smt_u_tgt.wp_d[%d]$_DFF_P_} $idx]
 if {$dn ne $want || [[$d getMTerm] getName] ne "QN" || ![string match DFFHQNx* [[[$d getInst] getMaster] getName]]} {error "payload source $idx was $dn, expected $want"}
 set pin [[dict get $banks $bank] findITerm [format {wd_in[%d]} $bit]]
 if {$pin eq "NULL"} {error "missing wd pin bank=$bank bit=$bit"}
 set y [$i findITerm Y]; set new [$y getNet]; set old [$pin getNet]
 set drv [physical_driver $old]
 while {[ls_strippable [$drv getInst]]} {
  set b [$drv getInst]; dict set rem [$b getName] 1
  set drv [physical_driver [[$b findITerm A] getNet]]
 }
 $pin disconnect; $pin connect $new
 dict set done [list $bank $bit] 1
 lappend ends $pin $y
}
close $f
if {[dict size $done]!=256} {error "only [dict size $done] checked bank bits"}
puts "PAYLOAD_PHYS checked=256 old_repeater_candidates=[dict size $rem]"
set ::env(CAP_MARGIN) 20; set ::env(SLEW_MARGIN) 50; set ::env(OT_PLACE_MAX_TRANSITION) 320
puts "PAYLOAD_PHYS repaired=[ls_repair $blk $ends]"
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
write_db /out/selected.odb
summary legal
ot_tt_path_dump /out/endpoints.tsv 500
puts REPAIR_FINISHED
