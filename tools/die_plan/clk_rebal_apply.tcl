# clk_rebal_apply.tcl -- CLK-REBAL step 3: realise a leaf-latency plan on a CTS database by delay cells IN FRONT OF the leaf clock buffer.
# (The chain drives one buffer input, not the leaf's ~30 flops, so one stage is ~20 ps FF instead of ~110 ps: fine-grained steps.)
# env: CR_DB (in odb)  CR_SDC  CR_OUTDB  CR_PLAN (TSV: leaf_inst <TAB> add_ps_FF <TAB> probe_clock_pin)  CR_CELL (default BUFx4_ASAP7_75t_R)
#      CR_TOL (ps, default 8)  CR_REPO (timing_libs.tcl)  CR_OUT (report dir)  CR_MAXSTAGES (default 8)
# Loads the FF corner libraries (hold corner sizes the chains), measures min clock arrival of each probe pin before / after, adds stages
# until added >= target - tol, legalises, writes CR_OUTDB.  Report lines OT_CR_APPLY ...  Never overwrites CR_DB.
source $::env(CR_REPO)/timing_libs.tcl
ot_lib_load FF $::env(CR_OUT)/libs_apply.json /work/config.mk
read_db $::env(CR_DB)
read_sdc $::env(CR_SDC)
set_propagated_clock [all_clocks]
if {[file exists /work/setRC_rcx.tcl]} { source /work/setRC_rcx.tcl }
estimate_parasitics -placement
set blk [ord::get_db_block]
set cellname [expr {[info exists ::env(CR_CELL)] ? $::env(CR_CELL) : "BUFx4_ASAP7_75t_R"}]
set tol [expr {[info exists ::env(CR_TOL)] ? $::env(CR_TOL) : 8.0}]
set maxst [expr {[info exists ::env(CR_MAXSTAGES)] ? $::env(CR_MAXSTAGES) : 8}]
set m ""
foreach l [[ord::get_db] getLibs] { set x [$l findMaster $cellname]; if {$x ne "NULL"} { set m $x } }
if {$m eq ""} { puts "OT_CR_APPLY_ERROR master $cellname not found"; exit 2 }
set mi ""; set mo ""
foreach t [$m getMTerms] { if {[$t getSigType] ne "SIGNAL"} continue; if {[$t getIoType] eq "INPUT"} {set mi [$t getName]} else {set mo [$t getName]} }
array set pin {}
foreach p [all_registers -clock_pins] { set pin([get_full_name $p]) $p }
proc arr {p} { return [get_property $p arrival_min_rise] }
# plan
set plan {}
set fh [open $::env(CR_PLAN)]
while {[gets $fh line] >= 0} { if {[string trim $line] eq "" || [string index $line 0] eq "#"} continue; lappend plan [split $line "\t"] }
close $fh
array set base {}; array set nst {}; array set tgt {}
foreach r $plan { lassign $r leaf ps probe
  if {![info exists pin($probe)]} { puts "OT_CR_APPLY_ERROR probe $probe missing"; exit 3 }
  set base($leaf) [arr $pin($probe)]; set nst($leaf) 0; set tgt($leaf) $ps }
set cnt 0
proc add_stage {blk m mi mo leaf} {
  global cnt nst
  set inst [$blk findInst $leaf]
  if {$inst eq "NULL"} { puts "OT_CR_APPLY_ERROR leaf $leaf not found"; exit 4 }
  set it ""
  foreach t [$inst getITerms] { if {[$t isInputSignal] && [$t getSigType] eq "SIGNAL"} { set it $t; break } }
  set net [$it getNet]
  incr cnt
  set c [odb::dbInst_create $blk $m "crdly_${cnt}"]
  set bb [$inst getBBox]
  $c setLocation [$bb xMin] [$bb yMin]; $c setPlacementStatus PLACED
  set nn [odb::dbNet_create $blk "crdlyn_${cnt}"]
  [$c findITerm $mi] connect $net
  [$c findITerm $mo] connect $nn
  $it disconnect; $it connect $nn
  incr nst($leaf)
}
foreach r $plan { lassign $r leaf ps probe; add_stage $blk $m $mi $mo $leaf }
for {set round 0} {$round < 4} {incr round} {
  detailed_placement -max_displacement {40 16}
  estimate_parasitics -placement
  set todo 0
  foreach r $plan { lassign $r leaf ps probe
    set add [expr {[arr $pin($probe)] - $base($leaf)}]
    puts "OT_CR_APPLY round $round leaf $leaf stages $nst($leaf) added_ff_ps [format %.1f $add] target $ps"
    if {$add < $ps - $tol && $nst($leaf) < $maxst} {
      set per [expr {$add / double($nst($leaf))}]
      set need [expr {int(ceil(($ps - $tol - $add) / $per))}]
      for {set k 0} {$k < $need} {incr k} { add_stage $blk $m $mi $mo $leaf }
      incr todo
    }
  }
  if {!$todo} break
}
puts "OT_CR_APPLY_CELLS $cnt"
check_placement -verbose
write_db $::env(CR_OUTDB)
puts "OT_CR_APPLY_DONE"
exit
