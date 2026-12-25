# place_move_dump.tcl (AUTOLOOP RESEAT): read-only.  Inside the kit's TT session (after ot_tt_wns measure): write the graph place_move.py reads.
# env PM_OUT (dump file), PM_MARGIN ps (paths below it are the seed, default 0), PM_N (max endpoints, default 20000), PM_FANOUT (default 64)
proc pm_xy {i} { set b [$i getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2.0}] [expr {([$b yMin]+[$b yMax])/2.0}]] }
set pm_blk [ord::get_db_block]; set pm_u [expr {double([$pm_blk getDbUnitsPerMicron])}]
set pm_margin [expr {[info exists ::env(PM_MARGIN)] ? $::env(PM_MARGIN) : 0.0}]
set pm_n [expr {[info exists ::env(PM_N)] ? $::env(PM_N) : 20000}]
set pm_fo [expr {[info exists ::env(PM_FANOUT)] ? $::env(PM_FANOUT) : 64}]
set pm_f [open $::env(PM_OUT) w]
set die [$pm_blk getDieArea]
puts $pm_f "O\t[expr {[$die xMax]/$pm_u}]\t[expr {[$die yMax]/$pm_u}]"
foreach i [$pm_blk getInsts] { set m [$i getMaster]; if {[$m isBlock]} { set b [$i getBBox]; puts $pm_f "M\t[expr {[$b xMin]/$pm_u}]\t[expr {[$b yMin]/$pm_u}]\t[expr {[$b xMax]/$pm_u}]\t[expr {[$b yMax]/$pm_u}]" } }
set pm_seed {}
foreach pe [find_timing_paths -path_delay max -slack_max $pm_margin -group_path_count $pm_n -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
  foreach pt [get_property $pe points] {
    set pin [get_property $pt pin]
    set nm [get_full_name $pin]
    set k [string last / $nm]; if {$k < 0} continue
    dict set pm_seed [string range $nm 0 [expr {$k-1}]] 1
  }
}
proc pm_name {i} { return [string map {" " ""} [$i getName]] }
set pm_set {}
dict for {n _} $pm_seed { set i [$pm_blk findInst $n]; if {$i eq "NULL"} { set i [$pm_blk findInst [string map [list "\\" ""] $n]] }; if {$i ne "NULL"} { dict set pm_set [$i getName] $i } }
set pm_all $pm_set
dict for {n i} $pm_set {
  foreach it [$i getITerms] {
    set net [$it getNet]; if {$net eq "NULL" || [$net getSigType] in {POWER GROUND CLOCK}} continue
    set its [$net getITerms]; if {[llength $its] > $pm_fo} continue
    foreach o $its { set j [$o getInst]; dict set pm_all [$j getName] $j }
  }
}
set pm_edges {}
dict for {n i} $pm_all {
  set m [$i getMaster]
  set st [$i getPlacementStatus]
  set kind [expr {[$m isBlock] ? "fixed" : ([$m isSequential] ? "seq" : "comb")}]
  if {$st ne "PLACED"} { set kind fixed }
  set mv [expr {[dict exists $pm_set $n] && $kind ne "fixed"}]
  lassign [pm_xy $i] x y
  puts $pm_f "I\t$n\t[expr {$x/$pm_u}]\t[expr {$y/$pm_u}]\t$kind\t$mv"
  if {![dict exists $pm_set $n]} continue
  foreach it [$i getITerms] {
    set net [$it getNet]; if {$net eq "NULL" || [$net getSigType] in {POWER GROUND CLOCK}} continue
    set its [$net getITerms]; if {[llength $its] > $pm_fo} continue
    if {[$it isOutputSignal]} {
      foreach o $its { if {![$o isInputSignal]} continue; set j [$o getInst]
        if {![dict exists $pm_all [$j getName]]} continue
        dict set pm_edges "$n\t[$j getName]\t[[$o getMTerm] getName]" [list $n [$j getName] $j $o] }
    } elseif {[$it isInputSignal]} {
      foreach o $its { if {![$o isOutputSignal]} continue; set j [$o getInst]
        if {![dict exists $pm_all [$j getName]]} continue
        dict set pm_edges "[$j getName]\t$n\t[[$it getMTerm] getName]" [list [$j getName] $n $i $it] }
    }
  }
}
proc pm_slack {inst iterm} {
  set nm "[string map [list "\[" "\\\[" "\]" "\\\]"] [string map [list "\\" ""] [$inst getName]]]/[[$iterm getMTerm] getName]"
  if {[catch { set p [get_pins $nm]; set s [get_property $p slack_max] } e]} { return 1e30 }
  if {$s eq "" || $s eq "INF" || $s > 1e29} { return 1e30 }
  return [expr {double($s)}]
}
dict for {k v} $pm_edges {
  lassign $v an bn li lit
  puts $pm_f "E\t$an\t$bn\t[pm_slack $li $lit]"
}
close $pm_f
puts "PM_DUMP cells [dict size $pm_all] seed [dict size $pm_set] edges [dict size $pm_edges]"
