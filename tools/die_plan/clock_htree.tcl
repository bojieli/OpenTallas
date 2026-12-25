# clock_htree.tcl -- ONE reusable column / region clock tool: clock arm D (OWNER 2026-12-04 "yes, approve now").
# Region clock contract: ONE feed pin (clkr) per region -> symmetric binary H-tree trunk of BUFx24 node buffers -> one BUFx24 tap
# driver per existing tap net (the tap trees CTS / tap_balance built stay as they are) -> BUFx4 padding chains on each tap driver
# input that equalise every tap to the SDC late offset of its port (grid taps 0, early core taps -early).  The trunk adds ~1.1 ns
# of insertion, so the kit vclk is re-based by the plan (gen_phys.insertion_binding, plan clock.htree.trunk_tt_ps).
# Generalised from the hand-built probe (epyc2 REDESIGN-COL/tapeq/bldD.tcl, col_h9_r1 pv0bab1162): same tree rule (median split
# alternating x / y, node buffer at the group bbox centre), same pad loop (Tbase = max(arrival - L_p), pad cells = round(resid / step)).
#
# Sourcing without OpenROAD (tclsh) defines only the pure procs (ot_ht_tree / ot_ht_flatten / ot_ht_pad_update / ot_ht_sdc_rewrite),
# which the tests drive.  Inside OpenROAD (kit POST_CTS hook, cts_post.tcl) it also runs the build when OT_HTREE=1.
# Env: OT_HTREE=1, OT_HTREE_FEED (feed pin, clkr), OT_HTREE_FEED_UM ("x y", default die centre), OT_HTREE_DRV_CELL (BUFx24_ASAP7_75t_R),
# OT_HTREE_PAD_CELL (BUFx4_ASAP7_75t_R), OT_HTREE_PAD_STEP_PS (22), OT_HTREE_ITERS (4), OT_HTREE_TAP_RE, OT_HTREE_OFFSETS (optional tsv
# `port<TAB>late_ps`; default the -late source latency lines of the live SDC, which carry every plan form), OT_HTREE_VCLK (golden re-based vclk source latency, SDC units),
# OT_HTREE_TRUNK_PS (planned trunk insertion, for the report), OT_HTREE_TOL_PS (25), OT_HTREE_LAYER (M9),
# OT_HTREE_REPORT (htree_taps.tsv path), OT_HTREE_PERIOD_PS.

# ---- pure procs ------------------------------------------------------------------------------------------------------------
# pts: list of {name x y}.  Returns {leaf name} or {node cx cy left right}; depth alternates the split axis (even: y, odd: x).
proc ot_ht_tree {pts depth} {
  if {[llength $pts] == 1} { return [list leaf [lindex [lindex $pts 0] 0]] }
  set axis [expr {$depth % 2 == 0 ? 1 : 2}]
  set s [lsort -integer -index $axis $pts]
  set h [expr {[llength $s] / 2}]
  set a [lrange $s 0 [expr {$h-1}]]; set b [lrange $s $h end]
  set xs {}; set ys {}
  foreach p $pts { lappend xs [lindex $p 1]; lappend ys [lindex $p 2] }
  set xs [lsort -integer $xs]; set ys [lsort -integer $ys]
  set cx [expr {([lindex $xs 0]+[lindex $xs end])/2}]; set cy [expr {([lindex $ys 0]+[lindex $ys end])/2}]
  return [list node $cx $cy [ot_ht_tree $a [expr {$depth+1}]] [ot_ht_tree $b [expr {$depth+1}]]]
}
# flatten -> {nodes {{id parent cx cy depth} ...} leaves {{name parent depth} ...}}  (ids n1.. in pre-order; parent 0 = root buffer)
proc ot_ht_flatten {t} {
  set ::ot_ht_fl_nodes {}; set ::ot_ht_fl_leaves {}; set ::ot_ht_fl_n 0
  ot_ht_flatten_rec $t 0 0
  return [list $::ot_ht_fl_nodes $::ot_ht_fl_leaves]
}
proc ot_ht_flatten_rec {t parent depth} {
  if {[lindex $t 0] eq "leaf"} { lappend ::ot_ht_fl_leaves [list [lindex $t 1] $parent $depth]; return }
  lassign $t k cx cy l r
  incr ::ot_ht_fl_n; set id $::ot_ht_fl_n
  lappend ::ot_ht_fl_nodes [list $id $parent $cx $cy $depth]
  ot_ht_flatten_rec $l $id [expr {$depth+1}]; ot_ht_flatten_rec $r $id [expr {$depth+1}]
}
# one pad update.  cur: dict tap -> arrival at the tap-driver input incl. current pads; Lp: dict tap -> late offset; K: dict tap -> pads.
# -> {Tbase newK maxresid}.  Tbase = max(arrival - L_p); want = Tbase + L_p; pads += round((want - arrival) / step), floored at 0.
proc ot_ht_pad_update {cur Lp K step} {
  set Tb -1e9
  dict for {n a} $cur { set lp [expr {[dict exists $Lp $n] ? [dict get $Lp $n] : 0.0}]; set Tb [expr {max($Tb, $a - $lp)}] }
  set nk [dict create]; set mr 0.0
  dict for {n a} $cur {
    set lp [expr {[dict exists $Lp $n] ? [dict get $Lp $n] : 0.0}]
    set d [expr {$Tb + $lp - $a}]
    set dk [expr {int(round($d / $step))}]
    dict set nk $n [expr {max(0, [dict get $K $n] + $dk)}]
    set mr [expr {max($mr, abs($d))}]
  }
  return [list $Tb $nk $mr]
}
# SDC text rewrite after the transform: the region clock sits on the feed pin only, the per-tap source latencies of the removed tap
# ports go, vclk keeps the re-based golden latency.  lines: list of SDC lines (create_clock may continue over several lines).
proc ot_ht_sdc_rewrite {lines feed period vclk_lat tapre} {
  set out {}; set i 0; set n [llength $lines]
  set re [string trimright [string trimleft $tapre ^] $]
  while {$i < $n} {
    set l [lindex $lines $i]
    if {[string match "create_clock -name clk *" $l]} {
      set j $i
      while {$j < $n - 1 && [string index [string trimright [lindex $lines $j]] end] eq "\\"} { incr j }
      lappend out "create_clock -name clk -period $period \[get_ports \{$feed\}\]"
      set i [expr {$j+1}]; continue
    }
    if {[string match "set_clock_latency*" $l] && [regexp "\\\[get_ports \\{($re)\\}\\]" $l]} { incr i; continue }
    if {$vclk_lat ne "" && [regexp {^set_clock_latency -source [-0-9.]+ \[get_clocks \{vclk\}\]} $l]} {
      lappend out "set_clock_latency -source $vclk_lat \[get_clocks \{vclk\}\]"; incr i; continue
    }
    lappend out $l; incr i
  }
  return $out
}

# ---- OpenROAD build --------------------------------------------------------------------------------------------------------
if {![llength [info commands ord::get_db_block]]} { return }
if {![info exists ::env(OT_HTREE)] || $::env(OT_HTREE) ne "1"} { return }

set ht_script_dir [file dirname [file normalize [info script]]]
uplevel #0 {
if {![llength [info commands ot_cf_wire_transition]]} {
  set ht_helper [file join $::ht_script_dir clock_family.tcl]
  if {![file exists $ht_helper]} { set ht_helper [file normalize [file join $::ht_script_dir ../../physical/common_flow/clock_family.tcl]] }
  source $ht_helper
}
proc ht_env {k d} { return [expr {[info exists ::env($k)] ? $::env($k) : $d}] }
set ht_blk [ord::get_db_block]; set ht_tech [ord::get_db_tech]; set ht_db [ord::get_db]
set ht_dbu [$ht_tech getDbUnitsPerMicron]
set ht_die [$ht_blk getDieArea]
set ht_feed [ht_env OT_HTREE_FEED clkr]
set ht_tapre [ht_env OT_HTREE_TAP_RE {^clk(_t[0-9]+|_c[0-9]+)?$}]
set ht_step [ht_env OT_HTREE_PAD_STEP_PS 22.0]
set ht_iters [ht_env OT_HTREE_ITERS 4]
if {[info exists ::env(OT_HTREE_FEED_UM)]} { lassign $::env(OT_HTREE_FEED_UM) ht_fx ht_fy } else {
  set ht_fx [expr {([$ht_die xMin]+[$ht_die xMax])/2.0/$ht_dbu}]; set ht_fy [expr {([$ht_die yMin]+[$ht_die yMax])/2.0/$ht_dbu}]
}
if {$ht_fx < [$ht_die xMin]/double($ht_dbu) || $ht_fx > [$ht_die xMax]/double($ht_dbu) || $ht_fy < [$ht_die yMin]/double($ht_dbu) || $ht_fy > [$ht_die yMax]/double($ht_dbu)} {
  set ht_fx [expr {([$ht_die xMin]+[$ht_die xMax])/2.0/$ht_dbu}]; set ht_fy [expr {([$ht_die yMin]+[$ht_die yMax])/2.0/$ht_dbu}]
  puts "OT_HTREE feed point outside die: using die centre"
}
puts "OT_HTREE feed point um: $ht_fx $ht_fy"
# 1. tap points = the tap bterms that carry loads
set ht_taps {}
foreach bt [$ht_blk getBTerms] {
  set n [$bt getName]
  if {![regexp $ht_tapre $n]} continue
  set net [$bt getNet]; if {$net eq "NULL" || [llength [$net getITerms]] == 0} continue
  set bb [[lindex [$bt getBPins] 0] getBBox]
  lappend ht_taps [list $n [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}]]
}
if {![llength $ht_taps]} { error "OT_HTREE: no tap bterm matches $ht_tapre" }
puts "OT_HTREE tap points [llength $ht_taps]"
# 2. late offsets L_p: kit file, else the -late source latency lines of the live SDC (core taps = -early, grid taps 0)
set ht_L [dict create]
set ht_work [expr {[info exists ::env(WORK_HOME)] ? $::env(WORK_HOME) : "/tmp"}]
set ht_pre [file join $ht_work htree_pre.sdc]
write_sdc -no_timestamp $ht_pre
if {[info exists ::env(OT_HTREE_OFFSETS)] && [file exists $::env(OT_HTREE_OFFSETS)]} {
  set fh [open $::env(OT_HTREE_OFFSETS)]
  foreach l [split [read $fh] "\n"] { if {[llength $l] >= 2 && [string index $l 0] ne "#"} { dict set ht_L [lindex $l 0] [lindex $l 1] } }
  close $fh
} else {
  set fh [open $ht_pre]
  foreach l [split [read $fh] "\n"] {
    if {[regexp {^set_clock_latency -source -late (-?[0-9.]+)\s+-clock \[get_clocks \{clk\}\] \[get_ports \{(clk[_a-z0-9]*)\}\]} $l -> v p]} { dict set ht_L $p $v }
  }
  close $fh
}
puts "OT_HTREE late offsets for [dict size $ht_L] ports"
set ht_mDRV [$ht_db findMaster [ht_env OT_HTREE_DRV_CELL BUFx24_ASAP7_75t_R]]
set ht_mPAD [$ht_db findMaster [ht_env OT_HTREE_PAD_CELL BUFx4_ASAP7_75t_R]]
if {$ht_mDRV eq "NULL" || $ht_mPAD eq "NULL"} { error "OT_HTREE: missing buffer master" }
proc ht_mkbuf {name master x y} {
  global ht_blk
  set i [odb::dbInst_create $ht_blk $master $name]
  $i setOrigin $x $y; $i setPlacementStatus PLACED
  return $i
}
proc ht_mknet {name} { global ht_blk; set n [odb::dbNet_create $ht_blk $name]; $n setSigType CLOCK; return $n }
# the tap ports are about to go: their source latencies would dangle in the STA (write_sdc then crashes in writeClockInsertions)
foreach t $ht_taps {
  set n [lindex $t 0]
  # unset_clock_latency -source needs sta::is_clock_pin, which this OpenROAD build lacks: call the command it wraps
  if {[catch {sta::unset_clock_insertion_cmd [get_clocks clk] [sta::get_port_pin [get_ports $n]]} ht_e]} { puts "OT_HTREE WARN unset source latency $n: $ht_e" }
}
# 3. feed pin
set ht_root [ht_mknet $ht_feed]
set ht_bt [odb::dbBTerm_create $ht_root $ht_feed]
$ht_bt setIoType INPUT
set ht_bp [odb::dbBPin_create $ht_bt]
set ht_half [expr {int(0.025*$ht_dbu)}]   ;# feed pin half box 0.025 um = gen_phys.HTREE_FEED_HALF_UM (was +-100 dbu at 4000 dbu/um)
set ht_fxd [expr {int($ht_fx*$ht_dbu)}]; set ht_fyd [expr {int($ht_fy*$ht_dbu)}]
odb::dbBox_create $ht_bp [$ht_tech findLayer [ht_env OT_HTREE_LAYER M9]] [expr {$ht_fxd-$ht_half}] [expr {$ht_fyd-$ht_half}] [expr {$ht_fxd+$ht_half}] [expr {$ht_fyd+$ht_half}]
$ht_bp setPlacementStatus FIRM
# 4. tap drivers replace the tap bterms (the tap net keeps its name and loads)
set ht_drv [dict create]; set ht_leaf [dict create]
foreach t $ht_taps {
  lassign $t n x y
  set bt0 [$ht_blk findBTerm $n]; set N [$bt0 getNet]
  $bt0 disconnect; odb::dbBTerm_destroy $bt0
  set b [ht_mkbuf "trunk_drv_$n" $ht_mDRV $x $y]
  set ln [ht_mknet "trunk_leaf_$n"]
  [$b findITerm A] connect $ln; [$b findITerm Y] connect $N
  dict set ht_drv $n $b; dict set ht_leaf $n $ln
}
# 5. trunk
set ht_nodes 0
proc ht_inst_tree {t parentnet} {
  global ht_mDRV ht_drv ht_leaf ht_nodes
  if {[lindex $t 0] eq "leaf"} {
    set b [dict get $ht_drv [lindex $t 1]]; set it [$b findITerm A]
    $it disconnect; $it connect $parentnet
    odb::dbNet_destroy [dict get $ht_leaf [lindex $t 1]]
    return
  }
  lassign $t k cx cy l r
  incr ht_nodes
  set b [ht_mkbuf "trunk_n$ht_nodes" $ht_mDRV $cx $cy]
  [$b findITerm A] connect $parentnet
  set on [ht_mknet "trunk_net$ht_nodes"]
  [$b findITerm Y] connect $on
  ht_inst_tree $l $on; ht_inst_tree $r $on
}
set ht_T [ot_ht_tree $ht_taps 0]
set ht_fl [ot_ht_flatten $ht_T]
set ht_maxd 0; foreach lf [lindex $ht_fl 1] { set ht_maxd [expr {max($ht_maxd, [lindex $lf 2])}] }
set ht_rb [ht_mkbuf trunk_root $ht_mDRV [expr {$ht_fxd-300}] [expr {$ht_fyd-300}]]
[$ht_rb findITerm A] connect $ht_root
set ht_rn [ht_mknet trunk_net0]; [$ht_rb findITerm Y] connect $ht_rn
ht_inst_tree $ht_T $ht_rn
puts "OT_HTREE trunk: root + $ht_nodes node buffers, binary depth $ht_maxd"
# 6. timing: propagated single clock on the feed pin (placement RC), then pad each tap
# the pre-trunk constraints name tap ports that no longer exist (write_sdc then crashes on their source latencies): reload the
# rewritten text now (one clock on the feed pin, tap-port latencies gone, golden re-based vclk)
set fh [open $ht_pre]; set ht_lines [split [read $fh] "\n"]; close $fh
set ht_new [ot_ht_sdc_rewrite $ht_lines $ht_feed [ht_env OT_HTREE_PERIOD_PS 833.0] [ht_env OT_HTREE_VCLK ""] $ht_tapre]
set ht_post [file join $ht_work htree_post.sdc]
set fh [open $ht_post w]; puts $fh [join $ht_new "\n"]; close $fh
read_sdc $ht_post
set_propagated_clock [get_clocks clk]
proc ht_est {} { estimate_parasitics -placement; ot_cf_refresh; find_timing_paths -path_delay max -group_path_count 1 }
proc ht_arr {pn} { return [ot_cf_wire_transition [get_pins $pn] [get_clocks clk] rise] }
proc ht_set_chain {n k} {
  global ht_drv ht_chain ht_head ht_chainnets ht_mPAD ht_dbu
  foreach it [dict get $ht_chain $n] { odb::dbInst_destroy $it }
  foreach nt [dict get $ht_chainnets $n] { odb::dbNet_destroy $nt }
  set b [dict get $ht_drv $n]; set ain [$b findITerm A]
  if {![dict exists $ht_head $n]} { dict set ht_head $n [$ain getNet] }
  $ain disconnect; $ain connect [dict get $ht_head $n]
  dict set ht_chain $n {}; dict set ht_chainnets $n {}
  if {$k <= 0} return
  set tb [$b getBBox]; set x [$tb xMin]; set y [$tb yMin]
  set prev [dict get $ht_head $n]; set insts {}; set nets {}
  for {set i 0} {$i < $k} {incr i} {
    set pi [ht_mkbuf "trunk_pad_${n}_$i" $ht_mPAD [expr {$x - int(0.3*$ht_dbu*($i+1))}] $y]
    [$pi findITerm A] connect $prev
    set nn [ht_mknet "trunk_padnet_${n}_$i"]
    [$pi findITerm Y] connect $nn
    lappend insts $pi; lappend nets $nn; set prev $nn
  }
  $ain disconnect; $ain connect $prev
  dict set ht_chain $n $insts; dict set ht_chainnets $n $nets
}
set ht_chain [dict create]; set ht_chainnets [dict create]; set ht_head [dict create]; set ht_K [dict create]
foreach t $ht_taps { set n [lindex $t 0]; dict set ht_chain $n {}; dict set ht_chainnets $n {}; dict set ht_K $n 0 }
detailed_placement
ht_est
set ht_cur [dict create]
foreach t $ht_taps { set n [lindex $t 0]; dict set ht_cur $n [ht_arr "trunk_drv_$n/A"] }
set ht_mx -1e9; set ht_mn 1e9
dict for {n v} $ht_cur { set ht_mx [expr {max($ht_mx,$v)}]; set ht_mn [expr {min($ht_mn,$v)}] }
puts "OT_HTREE UNPADDED trunk arrival at tap-driver inputs: min [format %.1f $ht_mn] max [format %.1f $ht_mx] spread [format %.1f [expr {$ht_mx-$ht_mn}]]"
for {set it 0} {$it < $ht_iters} {incr it} {
  set ht_cur [dict create]
  foreach t $ht_taps { set n [lindex $t 0]; dict set ht_cur $n [ht_arr "trunk_drv_$n/A"] }
  lassign [ot_ht_pad_update $ht_cur $ht_L $ht_K $ht_step] ht_Tb ht_K ht_mr
  puts "OT_HTREE iter $it Tbase [format %.1f $ht_Tb] max|resid| [format %.1f $ht_mr]"
  foreach t $ht_taps { set n [lindex $t 0]; ht_set_chain $n [dict get $ht_K $n] }
  detailed_placement
  ht_est
}
# final: effective arrival = tap-driver input minus L_p
set ht_eff {}; set ht_rows {}
foreach t $ht_taps {
  lassign $t n x y
  set lp [expr {[dict exists $ht_L $n] ? [dict get $ht_L $n] : 0.0}]
  set a [ht_arr "trunk_drv_$n/A"]
  lappend ht_eff [expr {$a - $lp}]
  lappend ht_rows "$n\t[expr {$x/double($ht_dbu)}]\t[expr {$y/double($ht_dbu)}]\t$lp\t[dict get $ht_K $n]\t$a"
}
set ht_emx [tcl::mathfunc::max {*}$ht_eff]; set ht_emn [tcl::mathfunc::min {*}$ht_eff]
set ht_mean 0.0; foreach e $ht_eff { set ht_mean [expr {$ht_mean + $e}] }; set ht_mean [expr {$ht_mean / [llength $ht_eff]}]
set ht_npad 0; dict for {n k} $ht_K { incr ht_npad $k }
puts "OT_HTREE padded effective arrival spread [format %.1f [expr {$ht_emx-$ht_emn}]] mean trunk insertion [format %.1f $ht_mean] pad cells $ht_npad"
if {[info exists ::env(OT_HTREE_TRUNK_PS)] && abs($ht_mean - $::env(OT_HTREE_TRUNK_PS)) > [ht_env OT_HTREE_TOL_PS 25.0]} {
  puts "OT_HTREE WARN measured trunk insertion [format %.1f $ht_mean] ps vs plan clock.htree.trunk_tt_ps $::env(OT_HTREE_TRUNK_PS): re-base the plan"
}
if {[info exists ::env(OT_HTREE_REPORT)]} {
  set fh [open $::env(OT_HTREE_REPORT) w]; puts $fh "tap\tx_um\ty_um\tL_p\tpads\ttt_arr_in"
  foreach r $ht_rows { puts $fh $r }; close $fh
  set fh [open "$::env(OT_HTREE_REPORT).json" w]
  puts $fh "{\"taps\": [llength $ht_taps], \"node_buffers\": $ht_nodes, \"depth\": $ht_maxd, \"pad_cells\": $ht_npad, \"unpadded_spread_ps\": [format %.1f [expr {$ht_mx-$ht_mn}]], \"padded_spread_ps\": [format %.1f [expr {$ht_emx-$ht_emn}]], \"trunk_mean_ps\": [format %.1f $ht_mean]}"
  close $fh
}
if {[info exists ::env(OT_HTREE_WRITE_SDC)]} {
  write_sdc -no_timestamp $::env(OT_HTREE_WRITE_SDC)
  puts "OT_HTREE wrote $::env(OT_HTREE_WRITE_SDC)"
}
if {[info exists ::env(OT_HTREE_PG)] && $::env(OT_HTREE_PG) eq "1"} {
  source [file join $::ht_script_dir pg_connect.tcl]
  ot_pg_connect_all clock_htree
  ot_pg_require_bound clock_htree
}
puts "OT_HTREE built"
}
