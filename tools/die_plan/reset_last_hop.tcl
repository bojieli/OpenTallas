# ot_reset_last_hop.tcl : longest distance from a reset register to the async pin (RESETN/SETN) it drives, seen through buffers and inverters.
# By S81-LEAF-ROWS 12-25; gen_phys.py sources it as the LAST step of pre_cts.tcl in the S81 leaf / kv_leaf kits: placement and the kit's own reset steps are done, the clock
# tree is not begun, so a stop costs no clock tree.  Needs no plan and no list: it reads the placed database only.
# It judges ONLY the last hop to the async pin.  The distance from one reset copy to the next is NOT checked: a PASS does not say "reset tree checked".
#   OT_RST_HOP_UM    limit, default 300        OT_RST_HOP_MODE  stop (default) | report (only in a kit marked DO_NOT_COUNT; the mark gets a line)
# STOP on: a hop over the limit, an unplaced end, a reset net whose driver is not a register or port (named, never dropped), or NO pin judged at all.
# Not judged, only counted: async pins tied to a supply or constant, pins driven by an input port, reset pins of hard cores.
proc ot_rst_xy {it} { set b [$it getBBox]; list [expr {([$b xMin]+[$b xMax])/2.0}] [expr {([$b yMin]+[$b yMax])/2.0}] }
proc ot_rst_src {net} {
  # -> {kind iterm|name}; walks back through one-input one-output cells without a clock pin
  for {set n 0} {$n < 200} {incr n} {
    if {$net eq "NULL"} { return {open -} }
    if {[$net getSigType] in {POWER GROUND}} { return {tie -} }
    set d "NULL"
    foreach t [$net getITerms] { if {[$t isOutputSignal]} { set d $t; break } }
    if {$d eq "NULL"} { return [expr {[llength [$net getBTerms]] ? [list port [$net getName]] : [list undriven [$net getName]]}] }
    set m [[$d getInst] getMaster]
    if {[$m isBlock]} { return [list core $d] }
    if {[$m isSequential]} { return [list reg $d] }
    set in {}
    foreach t [[$d getInst] getITerms] { if {[$t isInputSignal]} { lappend in $t } }
    if {[llength $in] == 0} { return {tie -} }
    if {[llength $in] > 1} { return [list logic $d] }
    set net [[lindex $in 0] getNet]
  }
  return {loop -}
}
proc ot_rst_stage {inst} {
  # what feeds a reset copy (through buffers): one register, one core pin or one port; copies of one stage share it, "unknown" otherwise
  set d [$inst findITerm D]
  if {$d eq "NULL" || [$d getNet] eq "NULL"} { return unknown }
  lassign [ot_rst_src [$d getNet]] kind t
  if {$kind in {reg core}} { return "$kind [[$t getInst] getName]/[[$t getMTerm] getName]" }
  return [expr {$kind eq "port" ? "port $t" : "unknown"}]
}
proc ot_rst_key {name} {
  # the name a plan row uses for a register: without the bound prefix, escapes and the $_DFF_ ending
  regsub {\$_[A-Za-z0-9_]*$} [string map {\\ {}} $name] {} name
  return [regsub {^u_bound[./]} $name {}]
}
proc ot_rst_cure {copy pin near nd x y limit} {
  # the plan entry that shortens the hop: the sink goes to a copy that is near enough, or a new copy is made and seated beside the sink
  set c [ot_rst_key $copy]; set s [ot_rst_key [regsub {/[^/]*$} $pin {}]]; set f [regsub {__rs[0-9]+$} $c {}]
  if {$nd >= 0 && $nd <= $limit} { set n [ot_rst_key $near]; if {[regsub {__rs[0-9]+$} $n {}] eq $f} { return "relay_split row flop $f: list sink $s under [expr {$n eq $f ? "no clone (the flop itself drives it)" : "clone $n"}]" } }
  return [format "relay_split row flop %s: a new clone %s__rs<n> with sink %s, and relay_sites %s__rs<n> near (%.1f, %.1f)" $f $f $s $f $x $y]
}
proc ot_reset_last_hop {{limit 300.0} {show 40}} {
  set block [ord::get_db_block]; set u [$block getDbUnitsPerMicron]
  array set c {pins 0 judged 0 tie 0 port 0 core 0}; set over {}; set odd {}; set max 0; array set memo {}
  foreach i [$block getInsts] {
    set m [$i getMaster]
    if {[$m isBlock]} { incr c(core); continue }
    if {![$m isSequential]} { continue }
    foreach t [$i getITerms] {
      set p [[$t getMTerm] getName]
      if {$p ni {RESETN SETN RESET SET RN SN}} { continue }
      incr c(pins); set net [$t getNet]; set k [expr {$net eq "NULL" ? "NULL" : [$net getId]}]
      if {![info exists memo($k)]} { set memo($k) [ot_rst_src $net] }
      lassign $memo($k) kind d
      if {$kind in {tie port}} { incr c($kind); continue }
      if {$kind ni {reg}} { lappend odd "$kind [$i getName]/$p"; continue }
      if {![$i isPlaced] || ![[$d getInst] isPlaced]} { lappend odd "unplaced [$i getName]/$p"; continue }
      incr c(judged); lassign [ot_rst_xy $t] x1 y1; lassign [ot_rst_xy $d] x2 y2
      set h [expr {(abs($x1-$x2)+abs($y1-$y2))/$u}]
      if {$h > $max} { set max $h }
      set cp [[$d getInst] getName]; set copy($cp) [$d getInst]
      if {$h > $limit} { lappend over [list $h $cp $x2 $y2 "[$i getName]/$p" $x1 $y1] }
    }
  }
  set over [lsort -real -decreasing -index 0 $over]
  # every hop over the limit, with the nearest OTHER copy of the same reset stage (fed by the same register, core pin or port), so that the lane can choose the repair
  if {[llength $over]} { foreach n [array names copy] { lappend stage([ot_rst_stage $copy($n)]) $n } }
  foreach o $over {
    lassign $o h cp x2 y2 pin x1 y1
    set key [ot_rst_stage $copy($cp)]; set near "none"; set nd -1
    if {$key ne "unknown"} { foreach n $stage($key) {
      if {$n eq $cp} { continue }
      set q [$copy($n) findITerm Q]; if {$q eq "NULL"} { set q [$copy($n) findITerm QN] }
      if {$q eq "NULL"} { continue }
      lassign [ot_rst_xy $q] x3 y3; set e [expr {(abs($x1-$x3)+abs($y1-$y3))/$u}]
      if {$nd < 0 || $e < $nd} { set nd $e; set near $n }
    } }
    puts [format "RESET-LAST-HOP OVER %.1f um copy %s (%.2f %.2f) -> %s (%.2f %.2f) nearest other copy of the stage: %s" $h $cp [expr {$x2/$u}] [expr {$y2/$u}] $pin [expr {$x1/$u}] [expr {$y1/$u}] [expr {$nd < 0 ? "none found" : [format "%s %.1f um" $near $nd]}]]
    puts "RESET-LAST-HOP CURE [ot_rst_key [regsub {/[^/]*$} $pin {}]] [format %.1f $h] um: [ot_rst_cure $cp $pin $near $nd [expr {$x1/$u}] [expr {$y1/$u}] $limit]"
  }
  foreach o [lrange $odd 0 $show-1] { puts "RESET-LAST-HOP not judged: $o" }
  set v [expr {$c(judged)==0 ? "NOTHING-JUDGED" : ([llength $over] || [llength $odd]) ? "STOP" : "PASS"}]
  puts [format "RESET-LAST-HOP %s limit %.0f um: judged %d of %d async pins, longest %.1f um, over %d, driver not a register or unplaced %d, tied %d, from a port %d, hard cores not judged %d (last hop to the pin only, copy to copy NOT checked)" $v $limit $c(judged) $c(pins) $max [llength $over] [llength $odd] $c(tie) $c(port) $c(core)]
  return $v
}
if {![info exists ::ot_rst_hop_noauto]} {
  if {[info exists ::env(OT_RST_HOP_UM)] && $::env(OT_RST_HOP_UM) > 300} { puts "RESET-LAST-HOP WARN limit $::env(OT_RST_HOP_UM) um is LOOSER than the hard limit of 300 um: only with COORD's yes, the reason belongs in the kit" }
  set ot_v [ot_reset_last_hop [expr {[info exists ::env(OT_RST_HOP_UM)] ? $::env(OT_RST_HOP_UM) : 300.0}]]
  if {$ot_v ne "PASS"} {
    set ot_m [expr {$ot_v eq "NOTHING-JUDGED" ? "no reset pin was judged, which is no pass" : "a reset register is too far from the pin it drives, or a reset pin has no judgeable driver"}]
    if {[info exists ::env(OT_RST_HOP_MODE)] && $::env(OT_RST_HOP_MODE) eq "report"} {
      # a routability trial may go on, and only in a kit that can never count
      set ot_k [expr {[info exists ::ot_rst_hop_kit] ? $::ot_rst_hop_kit : "/work"}]
      if {![file exists $ot_k/DO_NOT_COUNT]} { error "RESET-LAST-HOP: OT_RST_HOP_MODE=report is for trials only and this kit has no DO_NOT_COUNT file: $ot_m" }
      set ot_f [open $ot_k/DO_NOT_COUNT a]; puts $ot_f "RESET-LAST-HOP: went on past the stop: $ot_m"; close $ot_f
      puts "RESET-LAST-HOP report only, NOT stopped: $ot_m (written to DO_NOT_COUNT)"
    } else { error "RESET-LAST-HOP: $ot_m; the lines above name register, distance and row entry" }
  }
}
