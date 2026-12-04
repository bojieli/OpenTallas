# autoclose_dump.tcl (AUTOCLOSE-B): netlist graph + failing-path dump for tools/die_plan/autoclose.py.
# Appended to the TT frame (tt_setup_repair.tcl up to the ot_postplace_path_geometry procs: ODB + TT libs + SDC + RC loaded).
# acl_dump DIR ITER writes DIR/graph_ITER.json (nodes / nets, see SPEC.md) and DIR/paths_ITER.json (one worst TT setup path per
# failing endpoint below ACL_TARGET (default -42 ps), cap ACL_NPATH (20000)); returns {wns tns n_fail capped}.
proc acl_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc acl_js {s} { return [string map {\\ \\\\ \" \\\" \n { } \t { }} $s] }
set acl_clk_re {^(BUF|INV|HB|CK|CLK|ICG|DLL|CKINV)}
set acl_ci_memo [dict create]
# clock info of a net: {root gated ungated_net}: root = net name at the top of the buffer/ICG chain, gated = 1 when an ICG is on the chain,
# ungated_net = the input net of the OUTERMOST ICG (a free-running clock of the same domain), else the net itself
# a freshly created flop has no STA clock-network state yet (isClocked false): fall back to the master pin name
proc acl_isclk {it} {
  if {[$it isClocked]} { return 1 }
  return [expr {[$it isInputSignal] && [regexp {^(CLK|CLKN|GCLK)$} [[$it getMTerm] getName]]}]
}
proc acl_clk_info {net} {
  set key [$net getName]
  if {[dict exists $::acl_ci_memo $key]} { return [dict get $::acl_ci_memo $key] }
  set n $net; set gated 0; set free $net
  for {set d 0} {$d < 80} {incr d} {
    set drv ""
    foreach it [$n getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
    if {$drv eq ""} break
    set i [$drv getInst]; set mn [[$i getMaster] getName]
    if {![regexp $::acl_clk_re $mn]} break
    set icg [string match {ICG*} $mn]
    set nx ""
    foreach i2 [$i getITerms] {
      if {![$i2 isInputSignal] || [$i2 getSigType] ne "SIGNAL"} continue
      if {$icg && ![$i2 isClocked]} continue
      set nx [$i2 getNet]; break
    }
    if {$nx eq "" || $nx eq "NULL"} break
    if {$icg} { set gated 1 }
    set n $nx
    if {$icg} { set free $nx }
  }
  if {!$gated} { set free $net }
  set r [list [$n getName] $gated $free]
  dict set ::acl_ci_memo $key $r
  return $r
}
set acl_clkcell_re {^(BUF|INV|HB|CK|CLK|ICG)}
set acl_walk_memo [dict create]
# T1: walk a clock net back through buffers/inverters/ICGs to its root: {root_inst_or_-1 inv_parity gated root_is_port}
proc acl_clk_walk {net} {
  set key [$net getName]
  if {[dict exists $::acl_walk_memo $key]} { return [dict get $::acl_walk_memo $key] }
  set n $net; set inv 0; set gated 0; set rootinst ""
  for {set d 0} {$d < 100} {incr d} {
    set drv ""
    foreach it [$n getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
    if {$drv eq ""} break
    set i [$drv getInst]; set mn [[$i getMaster] getName]
    if {![regexp $::acl_clkcell_re $mn]} { set rootinst $i; break }
    set icg [string match {ICG*} $mn]
    if {[regexp {^(INV|CKINV)} $mn]} { set inv [expr {1 - $inv}] }
    if {$icg} { set gated 1 }
    set nx ""
    foreach i2 [$i getITerms] {
      if {![$i2 isInputSignal] || [$i2 getSigType] ne "SIGNAL"} continue
      if {$icg && ![$i2 isClocked]} continue
      set nx [$i2 getNet]; break
    }
    if {$nx eq "" || $nx eq "NULL"} break
    set n $nx
  }
  set rid -1
  if {$rootinst ne "" && [info exists ::acl_id($rootinst)]} { set rid $::acl_id($rootinst) }
  set r [list $rid $inv $gated [expr {$rootinst eq ""}] [$n getName]]
  dict set ::acl_walk_memo $key $r
  return $r
}
proc acl_net_extra {multi inout drivers} {
  set e ""
  if {$multi || $inout} {
    set dj {}; foreach d $drivers { lappend dj [format {[%d,"%s"]} [lindex $d 0] [acl_js [lindex $d 1]]] }
    append e [format {,"drivers":[%s]} [join $dj ","]]
    if {$multi} { append e ",\"multi\":1" }
    if {$inout} { append e ",\"inout\":1" }
  }
  return $e
}
proc acl_dump {dir iter {nograph 0}} {
  set blk [ord::get_db_block]
  set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set t0 [clock seconds]
  array unset ::acl_id; array unset ::acl_netid; array unset ::acl_clknet; set ::acl_walk_memo [dict create]
  set ::acl_nodes {}; set ::acl_isport {}; set ::acl_xy {}; set ::acl_nets {}
  set gname graph_$iter.json
  if {$nograph} { set gname graph_tmp_$iter.json }
  set fh [open $dir/$gname w]
  fconfigure $fh -buffering full -buffersize 4000000
  puts $fh "\{\"design\":\"[acl_js [$blk getName]]\",\"dbu\":[expr {int($dbu)}],\"nodes\":\["
  set first 1; set nid 0
  set clkq {}
  set elig {}
  foreach inst [$blk getInsts] {
    set m [$inst getMaster]; set ty [$m getType]
    if {[$m isFiller] || [string match {CORE_WELLTAP*} $ty] || [string match {ENDCAP*} $ty] || $ty eq "CORE_SPACER" || $ty eq "CORE_ANTENNACELL"} continue
    set ::acl_id($inst) $nid; lappend elig $inst; incr nid
  }
  set nid 0
  foreach inst $elig {
    set m [$inst getMaster]; set mn [$m getName]
    set ty [$m getType]
    if {[$m isBlock]} { set kind macro } elseif {[string match {CORE_TIE*} $ty] || [string match {TIE*} $mn]} { set kind tie } elseif {[string match {ICG*} $mn]} { set kind icg } elseif {[regexp {^(DLL|DHL)} $mn]} { set kind latch } elseif {[$m isSequential]} { set kind seq } else { set kind comb }
    set b [$inst getBBox]
    set x [expr {([$b xMin] + [$b xMax]) / 2.0 / $dbu}]; set y [expr {([$b yMin] + [$b yMax]) / 2.0 / $dbu}]
    lappend ::acl_nodes $inst; lappend ::acl_isport 0; lappend ::acl_xy [list $x $y]
    set extra ""
    if {$kind eq "seq" || $kind eq "latch"} {
      foreach it [$inst getITerms] { if {[$it isInputSignal] && [acl_isclk $it]} { set cn [$it getNet]; if {$cn ne "NULL"} { lassign [acl_clk_info $cn] cr cg cf
        lassign [acl_clk_walk $cn] rid rinv rg rport rname
        set extra [format {,"clk":"%s","clkfree":%d,"clk_inv":%d} [acl_js $rname] [expr {$rport && !$cg}] $rinv]
        if {$rid >= 0} { append extra [format {,"clk_root":%d} $rid] } }; break } }
      if {$kind eq "latch"} { append extra [format {,"neg":%d,"lat":"%s"} [expr {[string match DLL* $mn] ? 1 : 0}] [expr {[string match DLL* $mn] ? "L" : "H"}]] } elseif {[regexp {^DFFL} $mn]} { append extra ,\"neg\":1 }
    }
    puts -nonewline $fh [format {%s{"id":%d,"name":"%s","kind":"%s","master":"%s","x":%.3f,"y":%.3f%s}} [expr {$first ? "" : ",\n"}] $nid [acl_js [$inst getName]] $kind $mn $x $y $extra]
    set first 0; incr nid
    if {$kind eq "seq" || $kind eq "macro" || $kind eq "icg" || $kind eq "latch"} {
      foreach it [$inst getITerms] { if {[$it isInputSignal] && [acl_isclk $it]} { set n [$it getNet]; if {$n ne "NULL" && ![info exists ::acl_clknet($n)]} { set ::acl_clknet($n) 1; lappend clkq $n } } }
    }
  }
  set ninst $nid
  foreach bt [$blk getBTerms] {
    set io [$bt getIoType]
    set bb [$bt getBBox]
    set pk [expr {$io eq "INPUT" ? "in" : ($io eq "OUTPUT" ? "out" : "inout")}]
    if {$bb eq "NULL"} { set bx 0.0; set by 0.0 } else { set bx [expr {[$bb xCenter] / $dbu}]; set by [expr {[$bb yCenter] / $dbu}] }
    set ::acl_id($bt) $nid
    lappend ::acl_nodes $bt; lappend ::acl_isport 1; lappend ::acl_xy [list $bx $by]
    puts -nonewline $fh [format {%s{"id":%d,"name":"%s","kind":"%s","master":"PORT","x":%.3f,"y":%.3f}} ",\n" $nid [acl_js [$bt getName]] $pk $bx $by]
    incr nid
  }
  # clock network: nets of clocked pins, back through buffers / inverters / ICGs
  foreach n [$blk getNets] { if {[$n getSigType] eq "CLOCK" && ![info exists ::acl_clknet($n)]} { set ::acl_clknet($n) 1; lappend clkq $n } }
  while {[llength $clkq]} {
    set n [lindex $clkq end]; set clkq [lrange $clkq 0 end-1]
    foreach it [$n getITerms] {
      if {![$it isOutputSignal]} continue
      set i [$it getInst]; set mn [[$i getMaster] getName]
      if {![regexp $::acl_clk_re $mn]} continue
      foreach i2 [$i getITerms] {
        if {![$i2 isInputSignal] || [$i2 getSigType] ne "SIGNAL"} continue
        if {[string match {ICG*} $mn] && ![$i2 isClocked]} continue
        set n2 [$i2 getNet]
        if {$n2 ne "NULL" && ![info exists ::acl_clknet($n2)]} { set ::acl_clknet($n2) 1; lappend clkq $n2 }
      }
    }
  }
  puts $fh "\],\n\"nets\":\["
  set first 1; set netn 0
  foreach n [$blk getNets] {
    set st [$n getSigType]
    if {$st eq "POWER" || $st eq "GROUND"} continue
    set drivers {}; set sinks {}; set inout 0
    set isclk [info exists ::acl_clknet($n)]
    foreach it [$n getITerms] {
      set i [$it getInst]
      if {![info exists ::acl_id($i)]} continue
      set mt [$it getMTerm]; set pn [$mt getName]
      if {[$mt getIoType] eq "INOUT"} { set inout 1; lappend drivers [list $::acl_id($i) $pn]; lappend sinks [list $::acl_id($i) $pn data]; continue }
      if {[$it isOutputSignal]} { lappend drivers [list $::acl_id($i) $pn]; continue }
      if {![$it isInputSignal]} continue
      set cm [[$i getMaster] getName]
      if {[acl_isclk $it] || ($isclk && [regexp $::acl_clkcell_re $cm] && ![string match {ICG*} $cm])} { set role clk } elseif {[regexp {^(RESET|SET)N?$} $pn]} { set role areset } else { set role data }
      lappend sinks [list $::acl_id($i) $pn $role]
    }
    foreach bt [$n getBTerms] {
      set io [$bt getIoType]
      if {$io eq "INPUT" || $io eq "INOUT"} { lappend drivers [list $::acl_id($bt) [$bt getName]] }
      if {$io eq "INOUT"} { set inout 1; lappend sinks [list $::acl_id($bt) [$bt getName] data] } elseif {$io ne "INPUT"} { lappend sinks [list $::acl_id($bt) [$bt getName] [expr {$isclk ? "clk" : "data"}]] }
    }
    if {![llength $drivers] || ![llength $sinks]} continue
    set drv [lindex $drivers 0]
    set multi [expr {[llength $drivers] > 1}]
    set ::acl_netid($n) $netn; lappend ::acl_nets $n
    set sj {}
    foreach s $sinks { lappend sj [format {[%d,"%s","%s"]} [lindex $s 0] [acl_js [lindex $s 1]] [lindex $s 2]] }
    puts -nonewline $fh [format {%s{"id":%d,"name":"%s","drv":[%d,"%s"],"sinks":[%s]%s}} [expr {$first ? "" : ",\n"}] $netn [acl_js [$n getName]] [lindex $drv 0] [acl_js [lindex $drv 1]] [join $sj ","] [acl_net_extra $multi $inout $drivers]]
    set first 0; incr netn
  }
  puts $fh "\n\]\}"
  close $fh
  if {$nograph} { file delete $dir/$gname }
  puts "ACL dump graph iter $iter: $ninst insts, [expr {$nid - $ninst}] ports, $netn nets, [expr {[clock seconds] - $t0}] s"
  # ---- paths
  set target [acl_env ACL_TARGET -42]
  set npath [acl_env ACL_NPATH 20000]
  set ::sta_recovery_removal_checks_enabled 1
  set w [sta::worst_slack -max]; set t [sta::total_negative_slack -max]
  set period 0
  foreach c [all_clocks] { if {[llength [get_property $c sources]]} { set period [lindex [get_property $c period] 0]; break } }
  sta::redirect_file_begin $dir/rep_$iter.txt
  if {[info exists ::acl_report_args]} {
    # caller names the paths (netpipe iter: the measured start / end pairs, any slack)
    # eval: each entry carries [get_pins {..}] substitutions
    set acl_rerr {}
    foreach a $::acl_report_args { if {[catch {eval "report_checks -path_delay max -group_path_count 1 -endpoint_path_count 1 $a -format full_clock_expanded -fields {input_pins} -digits 2"} e]} { lappend acl_rerr "$a: $e" } }
  } else {
    report_checks -path_delay max -group_path_count $npath -endpoint_path_count 1 -slack_max $target -format full_clock_expanded -fields {input_pins} -digits 2
  }
  sta::redirect_file_end
  if {[info exists acl_rerr] && [llength $acl_rerr]} { puts "ACL report_checks failed for [llength $acl_rerr] paths: [lindex $acl_rerr 0]" }
  set rf [open $dir/rep_$iter.txt]
  set ph [open $dir/paths_$iter.json w]
  fconfigure $ph -buffering full -buffersize 4000000
  set doms {}
  foreach c [all_clocks] { catch { lappend doms [format {"%s":%s} [acl_js [get_property $c name]] [lindex [get_property $c period] 0]] } }
  puts $ph "\{\"period_ps\":$period,\"domains\":\{[join $doms ,]\},\"target_ps\":$target,\"ideal_clocks\":[expr {[acl_env OT_POSTPLACE_WORST 0] eq "1" ? 1 : 0}],\"wns\":$w,\"tns\":$t,\"paths\":\["
  set np 0; set cur {}; set started 0; set ledge 0.0; set cedge 0.0; set clkseen 0; set indel null; set outdel null; set phase 0; set pts {}; set lastin {}; set launch 0.0; set capt 0.0; set slack {}; set sp {}; set ep {}; set startnode -1
  set flush {
    if {$cur ne {} && $slack ne {} && [llength $pts]} {
      set pj {}
      foreach p $pts { lassign $p nd net arr; lassign [lindex $::acl_xy $nd] px py; lappend pj [format {{"node":%d,"net":%d,"arr":%s,"x":%.2f,"y":%.2f}} $nd $net $arr $px $py] }
      puts -nonewline $ph [format {%s{"slack":%s,"start":%d,"end":%d,"end_role":"%s","launch_clk":%s,"capture_clk":%s,"in_delay":%s,"out_delay":%s,"points":[%s]}} [expr {$np ? ",\n" : ""}] $slack [lindex $pts 0 0] [lindex $pts end 0] $erole $launch $capt $indel $outdel [join $pj ","]]
      incr np
    }
  }
  while {[gets $rf line] >= 0} {
    if {[regexp {^\s*Startpoint:} $line]} {
      eval $flush
      set cur 1; set started 0; set ledge 0.0; set cedge 0.0; set clkseen 0; set indel null; set outdel null; set phase 0; set pts {}; set lastin {}; set launch 0.0; set capt 0.0; set slack {}; set lastkind none; set erole data
      continue
    }
    if {$cur eq {}} continue
    if {[regexp {^\s*([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+clock \S+ \((?:rise|fall) edge\)} $line -> ed0 edt]} { if {$phase == 0} { set ledge $edt } else { set cedge $edt }; continue }
    if {[regexp {^\s*([-+0-9.eE]+)\s+[-+0-9.eE]+\s+[\^v]?\s*input external delay} $line -> d]} { set indel $d; set started 1; set pts {}; continue }
    if {[regexp {^\s*([-+0-9.eE]+)\s+[-+0-9.eE]+\s+[\^v]?\s*output external delay} $line -> d]} { set outdel $d; continue }
    if {[regexp {clock network delay \(\w+\)\s+([-+0-9.eE]+)} $line -> d]} { if {$phase == 0} { set launch $d } else { set capt $d }; continue }
    if {[string match "*data arrival time*" $line]} {
      if {$phase == 0} {
        if {$lastkind eq "port"} { set erole port }
        if {$lastkind eq "in" && $lastin ne {}} { lappend pts [list [lindex $lastin 0] -1 [lindex $lastin 1]] }
        set phase 1
      }
      continue
    }
    if {[regexp {^\s*([-+0-9.eE]+)\s+slack \((?:MET|VIOLATED)\)} $line -> s]} { set slack $s; continue }
    if {![regexp {^\s*((?:[-+0-9.eE]+\s+)+)[\^v]\s+(\S+)\s+\(([^)]+)\)} $line -> nums pin kind]} continue
    set arr [lindex $nums end]
    if {$phase != 0} {
      if {$kind ne "in" && $kind ne "out"} {
        set it [ot_postplace_db_iterm $blk $pin]
        if {$it ne "NULL" && [acl_isclk $it] && ![[$it getInst] isBlock]} { set capt [expr {$arr - $cedge}] }
        if {$it ne "NULL" && [acl_isclk $it] && [[$it getInst] isBlock]} { set capt [expr {$arr - $cedge}] }
      }
      continue
    }
    if {!$started} {
      # clock network lines of the launch path: keep only the launch CLK pin time (= launch clock arrival)
      if {$kind ne "in" && $kind ne "out"} {
        set it [ot_postplace_db_iterm $blk $pin]
        if {$it ne "NULL" && [acl_isclk $it]} { set launch [expr {$arr - $ledge}]; set started 1; set pts {}; set lastkind clk; set clkseen 1 }
      }
      continue
    }
    if {$kind eq "in" || $kind eq "out"} {
      set bt [ot_postplace_db_terminal $blk findBTerm $pin]
      if {$bt eq "NULL" || ![info exists ::acl_id($bt)]} { set lastkind skip; continue }
      if {$kind eq "in"} {
        set nn [$bt getNet]; set ni -1; if {$nn ne "NULL" && [info exists ::acl_netid($nn)]} { set ni $::acl_netid($nn) }
        lappend pts [list $::acl_id($bt) $ni $arr]
      } else { lappend pts [list $::acl_id($bt) -1 $arr] }
      set lastkind port; continue
    }
    set it [ot_postplace_db_iterm $blk $pin]
    if {$it eq "NULL"} { set lastkind skip; continue }
    set i [$it getInst]
    if {![info exists ::acl_id($i)]} { set lastkind skip; continue }
    if {[$it isOutputSignal]} {
      set nn [$it getNet]; set ni -1; if {$nn ne "NULL" && [info exists ::acl_netid($nn)]} { set ni $::acl_netid($nn) }
      lappend pts [list $::acl_id($i) $ni $arr]; set lastkind out
    } elseif {[acl_isclk $it]} { set lastkind clk } else { set lastin [list $::acl_id($i) $arr]; set lastkind in; if {[regexp {^(RESET|SET)N?$} [[$it getMTerm] getName]]} { set erole areset } else { set erole data } }
  }
  eval $flush
  close $rf; file delete $dir/rep_$iter.txt
  puts $ph "\n\],\"n_fail\":$np,\"capped\":[expr {$np >= $npath ? "true" : "false"}]\}"
  close $ph
  puts "ACL dump paths iter $iter: wns $w tns $t n_fail $np period $period, [expr {[clock seconds] - $t0}] s total"
  return [list $w $t $np [expr {$np >= $npath}]]
}
