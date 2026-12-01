# lk_core.tcl (KV-LOCKUP 11-30): before / after of dropping every transparent latch that drives a hard-core input pin
# (directly or through buffers / inverters), in memory only (never written).  Read-only on the kit.
#   class nk = u_lk_nk_* (core_input_lockup) ; dlk = other u_fl_* (kit_dly_lockup out latch) ; other
proc is_latch {i} { return [regexp {^(DLL|DHL)} [[$i getMaster] getName]] }
proc is_buf {i} { return [regexp {^(BUF|INV|HB|CKINV)} [[$i getMaster] getName]] }
proc reach {net coresv seqv bufdepth} {
  upvar $coresv cores $seqv seq
  foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    set inst [$it getInst]
    if {[[$inst getMaster] isBlock]} {
      lappend cores "[$inst getName]/[[$it getMTerm] getName]"
    } elseif {[is_buf $inst] && $bufdepth < 40} {
      foreach o [$inst getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} { reach [$o getNet] cores seq [expr {$bufdepth + 1}] } }
    } elseif {[[$inst getMaster] isSequential]} {
      lappend seq "[$inst getName]/[[$it getMTerm] getName]"
    } else {
      lappend seq "comb:[$inst getName]"
    }
  }
}
proc pins_by_name {names} {
  # map db "inst/mterm" -> sta pin ids in one pass
  set want [dict create]
  set insts [dict create]
  foreach n $names {
    set k [string last / $n]
    set i [string range $n 0 $k-1]
    dict set want [string map {\\ ""} $n] 1
    dict set insts [string map {\\ ""} $i] 1
  }
  set out {}
  foreach c [get_cells -hierarchical *] {
    if {![dict exists $insts [string map {\\ ""} [get_full_name $c]]]} continue
    foreach p [get_pins -of_objects $c] { if {[dict exists $want [string map {\\ ""} [get_full_name $p]]]} { lappend out $p } }
  }
  return $out
}
proc timed {pins mm} {
  set d [dict create]
  if {![llength $pins]} { return $d }
  foreach pe [find_timing_paths -path_delay $mm -to $pins -group_path_count 200000 -endpoint_path_count 1 -unique_paths_to_endpoint] {
    set e [string map {\\ ""} [get_full_name [get_property $pe endpoint]]]
    set s [get_property $pe slack]
    if {![dict exists $d $e] || $s < [dict get $d $e]} { dict set d $e $s }
  }
  return $d
}
proc violators {mm lim} {
  return [llength [find_timing_paths -path_delay $mm -slack_max $lim -group_path_count 200000 -endpoint_path_count 1 -unique_paths_to_endpoint]]
}
proc lk_run {out} {
  set mm [expr {$::env(OT_CORNER) eq "FF" ? "min" : "max"}]
  set lim [expr {$mm eq "max" ? -42.0 : 0.0}]
  set blk [ord::get_db_block]
  set victims {}; set cls [dict create]; set coreof [dict create]; set seqs [dict create]
  foreach i [$blk getInsts] {
    if {![is_latch $i]} continue
    set q [$i findITerm Q]
    if {$q eq "NULL"} { set q [$i findITerm QN] }
    if {$q eq "NULL" || [$q getNet] eq "NULL"} continue
    set cores {}; set seq {}
    reach [$q getNet] cores seq 0
    if {![llength $cores]} continue
    set n [$i getName]
    set c [expr {[regexp {u_lk_nk_} $n] ? "nk" : [regexp {u_fl_} $n] ? "dlk" : "other"}]
    lappend victims $i
    dict set cls $n $c
    foreach p $cores { dict set coreof [string map {\\ ""} $p] [list $c $n] }
    foreach s $seq { dict set seqs $s $c }
  }
  puts "LK victims [llength $victims] core_pins [dict size $coreof] other_readers [dict size $seqs]"
  set cpins [pins_by_name [dict keys $coreof]]
  set spins [pins_by_name [lsearch -all -inline -not -glob [dict keys $seqs] comb:*]]
  puts "LK sta core pins [llength $cpins] seq pins [llength $spins]"
  set b [timed $cpins $mm]; set bs [timed $spins $mm]
  set wns0 [expr {[sta::worst_slack_cmd $mm] * 1e12}]; set tns0 [expr {[sta::total_negative_slack_cmd $mm] * 1e12}]
  set nv0 [violators $mm $lim]
  set retap [expr {[info exists ::env(LK_MODE)] && $::env(LK_MODE) eq "coretap"}]
  set moves {}
  if {$retap} {
    set fset {}
    foreach li $victims {
      set d [$li findITerm D]
      if {$d eq "NULL" || [$d getNet] eq "NULL"} continue
      set q [$li findITerm Q]; set cores {}; set seq {}
      reach [$q getNet] cores seq 0
      set cp [lindex $cores 0]; set k [string last / $cp]
      set core [$blk findInst [string range $cp 0 $k-1]]
      set pin [string range $cp $k+1 end]
      if {$core eq "NULL"} continue
      set ck "NULL"; set pre [expr {[regexp {^(s[0-9]+__)} $pin -> p] ? $p : ""}]
      foreach it [$core getITerms] { set m [[$it getMTerm] getName]; if {[string match "${pre}*clk*" $m] && [$it getNet] ne "NULL"} { set ck [$it getNet]; break } }
      set net [$d getNet]; set flop ""
      for {set hop 0} {$hop < 40} {incr hop} {
        set drv ""
        foreach it [$net getITerms] { if {[$it isOutputSignal]} { set drv [$it getInst] } }
        if {$drv eq ""} break
        if {[is_buf $drv]} {
          set net "NULL"
          foreach it [$drv getITerms] { if {[$it isInputSignal] && [$it getNet] ne "NULL"} { set net [$it getNet] } }
          if {$net eq "NULL"} break
          continue
        }
        if {[[$drv getMaster] isSequential] && ![is_latch $drv] && ![[$drv getMaster] isBlock]} { set flop $drv }
        break
      }
      if {$flop eq "" || $ck eq "NULL"} continue
      lappend moves [list $flop $ck]
      lappend fset "[$flop getName]/D"
    }
    set fpins [pins_by_name $fset]
    set fb [timed $fpins $mm]
    puts "LK retap flops [llength $moves] of [llength $victims] victims"
  }
  set n 0; set skip 0
  foreach li $victims {
    set d [$li findITerm D]; set q [$li findITerm Q]
    if {$d eq "NULL" || $q eq "NULL"} { incr skip; continue }
    set dn [$d getNet]; set qn [$q getNet]
    if {$dn eq "NULL" || $qn eq "NULL" || [llength [$qn getBTerms]]} { incr skip; continue }
    if {[$li isDoNotTouch]} { $li setDoNotTouch 0 }
    if {[$qn isDoNotTouch]} { $qn setDoNotTouch 0 }
    if {[$dn isDoNotTouch]} { $dn setDoNotTouch 0 }
    set loads {}
    foreach it [$qn getITerms] { if {[$it getInst] ne $li} { lappend loads $it } }
    foreach it $loads { if {[[$it getInst] isDoNotTouch]} { [$it getInst] setDoNotTouch 0 }; $it disconnect; $it connect $dn }
    odb::dbInst_destroy $li
    odb::dbNet_destroy $qn
    incr n
  }
  puts "LK latches_removed $n skipped $skip"
  set moved 0
  foreach m $moves {
    lassign $m flop ck
    set c ""
    foreach it [$flop getITerms] { if {[[$it getMTerm] getName] in {CLK CK}} { set c $it } }
    if {$c eq ""} continue
    if {[$flop isDoNotTouch]} { $flop setDoNotTouch 0 }
    if {[$ck isDoNotTouch]} { $ck setDoNotTouch 0 }
    $c disconnect; $c connect $ck; incr moved
  }
  if {$retap} { puts "LK flops_moved_to_core_tap $moved" }
  estimate_parasitics -placement
  set a [timed $cpins $mm]; set as [timed $spins $mm]
  set wns1 [expr {[sta::worst_slack_cmd $mm] * 1e12}]; set tns1 [expr {[sta::total_negative_slack_cmd $mm] * 1e12}]
  set nv1 [violators $mm $lim]
  set f [open $out w]
  dict for {p v} $coreof {
    lassign $v c ln
    puts $f [join [list $c $p [expr {[dict exists $b $p] ? [format %.2f [dict get $b $p]] : "NA"}] [expr {[dict exists $a $p] ? [format %.2f [dict get $a $p]] : "NA"}] $ln] "\t"]
  }
  close $f
  foreach c {nk dlk other} {
    set N 0; set bb 0; set ab 0; set bw 1e9; set aw 1e9
    dict for {p v} $coreof {
      if {[lindex $v 0] ne $c} continue
      incr N
      if {[dict exists $b $p]} { set s [dict get $b $p]; if {$s < $lim} { incr bb }; if {$s < $bw} { set bw $s } }
      if {[dict exists $a $p]} { set s [dict get $a $p]; if {$s < $lim} { incr ab }; if {$s < $aw} { set aw $s } }
    }
    if {$N} { puts [format "LKSUM %s %s core_pins %d below %g: %d -> %d worst %.2f -> %.2f" $::env(OT_CORNER) $c $N $lim $bb $ab $bw $aw] }
  }
  foreach {tag d} [list before $bs after $as] {
    set N 0; set bad 0; set w 1e9
    dict for {p s} $d { incr N; if {$s < $lim} { incr bad }; if {$s < $w} { set w $s } }
    if {$N} { puts [format "LKSEQ %s %s non-core readers %d below %g: %d worst %.2f" $::env(OT_CORNER) $tag $N $lim $bad $w] }
  }
  if {$retap} {
    set fa [timed $fpins $mm]
    foreach {tag d} [list before $fb after $fa] {
      set N 0; set bad 0; set w 1e9
      dict for {p v} $d { incr N; if {$v < $lim} { incr bad }; if {$v < $w} { set w $v } }
      puts [format "LKFD %s %s retapped flop D %d below %g: %d worst %.2f" $::env(OT_CORNER) $tag $N $lim $bad $w]
    }
  }
  puts [format "LKDES %s design wns %.2f -> %.2f tns %.0f -> %.0f endpoints_below_%g %d -> %d" $::env(OT_CORNER) $wns0 $wns1 $tns0 $tns1 $lim $nv0 $nv1]
}
