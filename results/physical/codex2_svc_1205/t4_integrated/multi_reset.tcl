# Private S81 service-row t4 experiment. Run after placement and library/SDC loading.
# source this file, then call svc_reset::rebind RESET_TREE_TCL EVIDENCE_DIRECTORY.
# The logical proof assumes the measured 64-cycle boot contract. No physical cell
# is added, removed, resized or moved. The destination output directory must exist.
namespace eval svc_reset {
proc sig {net} {
 variable memo
 set nm [$net getName]
 if {[info exists memo($nm)]} {return $memo($nm)}
 set term {}
 foreach it [$net getITerms] { if {[$it isOutputSignal]} {lappend term $it} }
 set base [list $nm {} 0]
 if {[llength $term] == 1} {
  set drv [lindex $term 0]; set i [$drv getInst]; set master [[$i getMaster] getName]
  if {[regexp {^(?:INV|BUF|HB|CKINV|CKBUF)} $master]} {
   set in {}
   foreach p [$i getITerms] {if {[$p isInputSignal]} {lappend in [$p getNet]}}
   if {[llength $in] == 1} {
    lassign [sig [lindex $in 0]] root clocks inv
    set base [list $root $clocks [expr {$inv ^ [regexp {^(INV|CKINV)} $master]}]]
   }
  } elseif {[regexp {^DFF[HL]QNx[0-9]+_ASAP7_75t_(?:R|L|SL)$} $master] && [[$drv getMTerm] getName] eq "QN"} {
   set d [[$i findITerm D] getNet]; set ck [[$i findITerm CLK] getNet]
   lassign [sig $d] root clocks inv
   lappend clocks [list [string range $master 0 5] [$ck getName]]
   set base [list $root $clocks $inv]
  }
 }
 set memo($nm) $base
 return $base
}
proc new_driver {pin} {
 variable drivers
 variable launch_loc;variable launch_nm;variable launch_plan
 set net [$pin getNet]
 if {$net eq "NULL"} return
 lassign [$pin getAvgXY] ok x y
 if {!$ok} return
 lappend drivers([sig $net]) [list $net $x $y $launch_loc $launch_nm $launch_plan]
}
# Trace measured primitives to the block input. In the kit TT/FF libraries both
# DFFHQN and DFFLQN use QN=IQN with next_state=!D; their clocked_on terms differ.
proc wave_trace {net} {
 variable traces
 set name [$net getName]
 if {[info exists traces($name)]} {return $traces($name)}
 set os {}
 foreach o [$net getITerms] {if {[$o isOutputSignal]} {lappend os $o}}
 if {[llength $os]==0} {
  set ins {}
  foreach p [$net getBTerms] {if {[$p getIoType] eq "INPUT"} {lappend ins [$p getName]}}
  if {[llength $ins]!=1} {error "wave proof rejects opaque root $name"}
  set result [list [lindex $ins 0] {}]
 } else {
  if {[llength $os]!=1} {error "wave proof rejects multiple drivers $name"}
  set o [lindex $os 0];set i [$o getInst];set m [[$i getMaster] getName]
  if {[regexp {^DFF([HL])QNx[0-9]+_ASAP7_75t_(R|L|SL)$} $m -> edge] && [[$o getMTerm] getName] eq "QN"} {
   set clk [[[$i findITerm CLK] getNet] getName]
   if {$clk ne "clk"} {error "wave proof rejects other clock $clk on $m"}
   lassign [wave_trace [[$i findITerm D] getNet]] root ops
   lappend ops [expr {$edge eq "H" ? "P" : "N"}]
  } elseif {[regexp {^(?:(?:CK)?INV|BUF|HB|CKBUF)} $m]} {
   set ds {};foreach p [$i getITerms] {if {[$p isInputSignal]} {lappend ds [$p getNet]}}
   if {[llength $ds]!=1} {error "wave proof rejects nonunary $m"}
   lassign [wave_trace [lindex $ds 0]] root ops
   if {[regexp {^(?:CK)?INV} $m]} {lappend ops I}
  } else {error "wave proof rejects opaque driver $m"}
  set result [list $root $ops]
 }
 set traces($name) $result
 return $result
}
proc wave_serialize {work out} {
 set g [open [file join $out reset-waveforms.tsv] w]
 foreach row $work {
  lassign $row p old new
  lassign [wave_trace $old] r0 s0
  lassign [wave_trace $new] r1 s1
  if {$r0 ne "arst_n" || $r1 ne $r0} {error "boot root mismatch $r0 vs $r1"}
  puts $g [join [list [[$p getInst] getName] [[$p getMTerm] getName] $r0 [$old getName] [$new getName] [join $s0 ""] [join $s1 ""]] "\t"]
 }
 close $g
}
proc rebind {tree out} {
 variable memo;variable traces;variable drivers
 variable launch_loc;variable launch_nm;variable launch_plan
 array unset memo;array unset traces;array unset drivers
 set blk [ord::get_db_block]
set planfh [open $tree r]; set planned {}
foreach line [split [read $planfh] "\n"] {
 if {![string match "rtr_place rst_n*" $line]} continue
 if {[regexp {u_rrl_([0-9]+)} $line -> rid]} {dict set planned $rid [lrange $line 3 4]}
}
close $planfh
if {[dict size $planned]<2} {error "missing terminal relay plan"}
set drvcount 0
foreach i [$blk getInsts] {
 if {![regexp {(^|[/.])u_rrl_([0-9]+)[/.]} [$i getName] -> _ rid] || ![dict exists $planned $rid]} continue
 if {![string match DFFHQN* [[$i getMaster] getName]]} continue
 set launch_loc [$i getLocation]; set launch_nm [$i getName]; set launch_plan [dict get $planned $rid];set q [$i findITerm QN]; if {$q eq "NULL"} continue
 new_driver $q; incr drvcount
 foreach it [[$q getNet] getITerms] {
  set j [$it getInst]
  if {[$it isInputSignal] && [regexp {^(?:INV|BUF|HB|CKINV|CKBUF)} [[$j getMaster] getName]]} {
   foreach o [$j getITerms] {if {[$o isOutputSignal]} {new_driver $o}}
  }
 }
}
puts "RESET_DRIVERS flops=$drvcount signatures=[array size drivers]"
set f [open [file join $out reset-rebind.tsv] w]
set worst {}
foreach table {/work/setRC_rcx.tcl /work/rc_wire_cal.tcl /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl} {
 source $table
 estimate_parasitics -placement
 set ps [find_timing_paths -path_delay max -slack_max 70 -group_path_count 6000 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
 foreach pe $ps {
  if {![string match {u_bound.u_rrl_364/*} [get_full_name [get_property $pe startpoint]]]} continue
  set pin [sta::sta_to_db_pin [$pe pin]];set nm [get_full_name [$pe pin]]
  if {$pin eq "NULL" || $pin eq "" || ![$pin isInputSignal]} continue
  set val [sta::time_sta_ui [$pe slack]]
  if {![dict exists $worst $nm] || [lindex [dict get $worst $nm] 0]>$val} {dict set worst $nm [list $val $nm $pin]}
 }
}
set work {}
foreach v [lsort -real -index 0 [dict values $worst]] {
 lassign $v val nm pin
 set net [$pin getNet]; set signature [sig $net]
 if {![info exists drivers($signature)]} {puts "NO_CAND [$net getName] $signature"; continue}
 lassign [$pin getAvgXY] ok x y; if {!$ok} continue
 set best 300000; set chosen ""
 foreach entry $drivers($signature) {
  lassign $entry tgt tx ty ffxy ff plan; lassign $ffxy fx fy; set fdist [expr {abs($x-$fx)+abs($y-$fy)}]; if {$fdist>300000} continue
  if {$tgt eq $net || [llength [$tgt getITerms]] > 32} continue
  set id [$tgt getName]; set extra [expr {[info exists added($id)] ? $added($id) : 0}]; if {$extra>=4 || $extra+[llength [$tgt getITerms]]>32} continue
  set dist [expr {abs($x-$tx)+abs($y-$ty)}]
  if {$dist<$best} {set chosen $tgt; set best $dist; set ffdata [list $ff $ffxy $plan $fdist]}
 }
 if {$chosen eq ""} continue
 incr added([$chosen getName])
 lappend work [list $pin $net $chosen]
 puts $f [join [list $nm [$net getName] [$chosen getName] $best $signature {*}$ffdata] "\t"]
}
close $f
wave_serialize $work $out
foreach w $work {lassign $w pin old new; if {[sig $old] ne [sig $new]} {error "phase mismatch"}; $pin disconnect; $pin connect $new}
puts "RESET_REBINDS [llength $work]"; return [llength $work]

}
}
