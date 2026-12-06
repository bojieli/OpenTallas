set root /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
 foreach group {AO INVBUF OA SIMPLE SEQ} {
  if {$group in {INVBUF SEQ}} {set d /work/nomcap} else {set d $root}
  foreach l [glob $d/asap7sc7p5t_${group}_${vt}_TT*.lib*] {read_liberty $l}
 }
}
foreach l [glob /work/macros/*_tt.lib] {read_liberty $l}
read_db /placed/guarded.odb
read_sdc [lindex [glob /work/run/results/asap7/*/base/2_floorplan.sdc] 0]
source /work/setRC_rcx.tcl
source /arm/seat.tcl
set b [ord::get_db_block]
proc one_output {i} {
 set pins [lsearch -all -inline -not -exact [lmap p [$i getITerms] {expr {[$p isOutputSignal] ? $p : ""}}] ""]
 if {[llength $pins]!=1} {error "expected a single output on [$i getName]"}
 return [lindex $pins 0]
}
proc positive_sources {n} {
 set ret {}
 foreach p [$n getITerms] {if {[$p isOutputSignal]} {lappend ret $p}}
 if {[llength $ret]!=1} {return ""}
 set i [[lindex $ret 0] getInst]
 if {![regexp {^BUFx} [[$i getMaster] getName]]} {return ""}
 return [[$i findITerm A] getNet]
}
proc spur {b source destination tag} {
set src [$b findInst $source]
set gate [$b findInst $destination]
if {$src eq "NULL" || $gate eq "NULL" || ![regexp {^BUFx} [[$gate getMaster] getName]]} {error "unexpected reader cone"}
set srcpin [one_output $src]
set ref [$srcpin getNet]
set sinks {}
foreach it [$gate getITerms] {
 if {![$it isInputSignal]} continue
 set n [$it getNet]
 set visited {}
 while {$n ne $ref && $n ne "" && $n ne "NULL"} {
   if {[dict exists $visited $n]} {error "loop in buffer walk"}
   dict set visited $n 1
   set n [positive_sources $n]
 }
 if {$n eq $ref} {
   puts "SPUR_PROOF [[$srcpin getInst] getName] [[$srcpin getMTerm] getName] -> [dict size $visited] positive buffers -> [[$it getInst] getName]/[[$it getMTerm] getName]"
   lappend sinks $it
 }
}
if {[llength $sinks]!=1} {error "target must have exactly one input descended from reference"}
set it [lindex $sinks 0]; set original [$it getNet]
lassign [$srcpin getAvgXY] ok x0 y0
lassign [$it getAvgXY] ok x1 y1
set m [[ord::get_db] findMaster BUFx12f_ASAP7_75t_SL]
set last $ref
set used {}
set dist [expr {abs($x1-$x0)+abs($y1-$y0)}]
set dbu [$b getDbUnitsPerMicron]
set count [expr {max(2,int(ceil(double($dist)/($dbu*85))))}]
puts "SPUR_LENGTH dbu=$dist count=$count"
for {set step 0} {$step<$count} {incr step} {
 set frac [expr {double($step)/$count}]
 set j [llength $used]; set nm codex2_${tag}_spur_$j
 if {[$b findInst $nm] ne "NULL"} {error "name collision $nm"}
 set x [expr {round($x0+($x1-$x0)*$frac)}]; set y [expr {round($y0+($y1-$y0)*$frac)}]
 lassign [seat $x $y [$m getWidth] [$m getHeight]] sx sy orient
 set inst [odb::dbInst_create $b $m $nm]
 set net [odb::dbNet_create $b ${nm}_net]
 $inst setOrient $orient; $inst setLocation $sx $sy; $inst setPlacementStatus PLACED
 [$inst findITerm A] connect $last; [$inst findITerm Y] connect $net
 puts "SPUR_SITE $nm $sx $sy $orient"
 lappend used $nm; set last $net
}
$it disconnect; $it connect $last
}
proc timing {tag} {
 estimate_parasitics -placement
 puts "GUARDED_TT $tag [sta::worst_slack -max] [sta::total_negative_slack -max]"
}
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
check_placement
timing native_before
seat_init $b
spur $b {u_bound.u_cland_origin/_28_} {u_bound.u_cland_reader_start_attn_i2_0/wire157452} reader
spur $b {_119163_} {wire174963} sx_reset
check_placement -verbose
puts GUARDED_PLACEMENT_LEGAL
timing native_after
report_checks -path_delay max -group_path_count 8 -sort_by_slack -fields {cap slew fanout input_pin} -digits 3 > /arm/native.rpt
source /work/setRC_rcx.tcl
timing kit
source /work/rc_wire_cal.tcl
timing calibrated
write_db /arm/guarded_spurs.odb
