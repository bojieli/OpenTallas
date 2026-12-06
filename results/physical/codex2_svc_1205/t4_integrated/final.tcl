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
source /code/seat.tcl
set donor [$blk findInst {u_bound.u_rrl_364/q$_DFF_P_}]
set qp [$donor findITerm QN]; set source_net [$qp getNet]
set table [open $::env(RESET_MANIFEST) r]
set victims {}
foreach line [split [string trim [read $table]] "\n"] {
 lassign [split $line "\t"] nm mp root orig final
 if {$final ne [$source_net getName]} continue
 set inst [$blk findInst $nm]; if {$inst eq "NULL"} {error "net manifest missing $nm"}
 set pin [$inst findITerm $mp];if {[$pin getNet] ne $source_net} {error "manifest current net differs $nm"}
 lappend victims $pin
}
close $table
if {![llength $victims]} {error "no new sinks on root"}
seat_init $blk
set m [$db findMaster BUFx12f_ASAP7_75t_SL]
lassign [$qp getAvgXY] ok x y
lassign [seat $x $y [$m getWidth] [$m getHeight]] xx yy ori
set i [odb::dbInst_create $blk $m eco_guard_svc_reset364]; set n [odb::dbNet_create $blk eco_guard_svc_reset364_n]
$i setOrient $ori; $i setLocation $xx $yy; $i setPlacementStatus PLACED
[$i findITerm A] connect $source_net; [$i findITerm Y] connect $n
foreach pin $victims {$pin disconnect;$pin connect $n}
puts "ROOT_GUARD isolated=[llength $victims] from=$x,$y buffer=$xx,$yy"

source /code/svc_reset_rebind.tcl
set cells [split [string trim [read [set f [open /code/relay100/reset-waveforms.tsv r]]]] "\n"]; close $f
if {[llength $cells]!=1} {error "expected one relay100 cut"}
lassign [split [lindex $cells 0] "\t"] name p root orig replacement
set i [$blk findInst $name]
set pin [$i findITerm $p]
set old [$pin getNet]; set new [$blk findNet $replacement]
if {[$old getName] ne $orig || $new eq "NULL" || [svc_reset::sig $old] ne [svc_reset::sig $new]} {error "relay100 phase mismatch on candidate"}
svc_reset::wave_serialize [list [list $pin $old $new]] /out
$pin disconnect; $pin connect $new
puts "FINAL_LOGIC_REBIND $name/$p $orig => $replacement"
source /work/rc_wire_cal.tcl
source /work/setRC_rcx.tcl
source /work/rc_wire_cal.tcl
estimate_parasitics -placement
set ps [find_timing_paths -path_delay max -slack_max -42 -group_path_count 500 -endpoint_path_count 1 -sort_by_slack]
set victims {}
foreach pe $ps {
 set start [get_full_name [get_property $pe startpoint]]
 if {![string match *u_hrow/t_o* $start]} continue
 foreach pt [get_property $pe points] {
  set it [sta::sta_to_db_pin [get_property $pt pin]]
  if {$it eq "NULL" || [catch {$it getInst} i] || $i eq "NULL"} continue
  set m [$i getMaster];set nam [$m getName]
  if {![regexp {^(.+_ASAP7_75t)_(R|L)$} $nam -> stem]} continue
  set target [$db findMaster ${stem}_SL]
  if {$target eq "NULL" || [$m getHeight]!=[$target getHeight] || [$m getWidth]!=[$target getWidth]} continue
  dict set victims [$i getName] [list $i $m $target]
 }
}
set f [open /out/hrow_vt.tsv w]
dict for {nm row} $victims {lassign $row i m new; if {![$i swapMaster $new]} {error "swap failed $nm"}; puts $f [join [list $nm [$m getName] [$new getName]] "\t"]}
close $f
puts "FINAL_HROW_VT [dict size $victims]"
check_placement -verbose
puts FINAL_PLACEMENT_LEGAL
foreach {tag basis} {native /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl kit /work/setRC_rcx.tcl cal /work/rc_wire_cal.tcl} {
 source $basis;estimate_parasitics -placement
 set w [sta::worst_slack -max];set t [sta::total_negative_slack -max]
 puts "FINAL_TT $tag WNS=$w TNS=$t"
 if {$w < -42} {
  set ps [find_timing_paths -path_delay max -slack_max -42 -group_path_count 1000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
  set f [open /out/failing.$tag.tsv w]
  foreach pp $ps {puts $f [join [list [sta::time_sta_ui [$pp slack]] [get_full_name [get_property $pp startpoint]] [get_full_name [$pp pin]]] "\t"]}
  close $f
 }
}
write_db /out/final.odb
puts FINAL_FINISHED
