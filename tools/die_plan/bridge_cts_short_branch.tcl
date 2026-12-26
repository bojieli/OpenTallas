# bridge_cts_short_branch.tcl (SVC-LO-C 12-25; bridge_cts.py, OT_GEN_BRIDGE_CTS=1): late clock branches get a shorter path. A branch whose sinks are ALL later than
# median+OT_SB_LATE_PS is moved to an earlier driver of its own tap tree (relay buffer when the hop is > OT_SB_HOP_UM). Every move is measured on placement RC and undone unless it helps.
namespace eval sb {}
set ::sb::late [expr {[info exists ::env(OT_SB_LATE_PS)] ? $::env(OT_SB_LATE_PS) : 22.0}]
set ::sb::hop 130.0; set ::sb::n 0; set ::sb::u [expr double([[ord::get_db_block] getDbUnitsPerMicron])]; set ::sb::ui [sta::time_sta_ui 1.0e-12]
proc sb::arr {pn} { set p [get_pins -quiet $pn]; if {![llength $p]} {return ""}; set a [get_property $p arrival_max_rise]; if {$a in {"" INF -INF}} {return ""}; return [expr {double($a)/$::sb::ui}] }
proc sb::buf {i} { set m [[$i getMaster] getName]; return [expr {[string match "BUF*" $m] || [string match "HB*" $m]}] }
proc sb::xy {i} { set b [$i getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2/$::sb::u}] [expr {([$b yMin]+[$b yMax])/2/$::sb::u}]] }
proc sb::pin {i out} { foreach t [$i getITerms] { if {$out ? [$t isOutputSignal] : [$t isInputSignal]} {return $t} }; return "" }
proc sb::build {p} {
  array unset ::sb::kid; array unset ::sb::snk; array unset ::sb::par
  set todo [list [list PORT [[[ord::get_db_block] findBTerm $p] getNet]]]; set ::sb::ord {}
  while {[llength $todo]} { lassign [lindex $todo end] n net; set todo [lrange $todo 0 end-1]; lappend ::sb::ord $n; set ::sb::kid($n) {}; set ::sb::snk($n) {}
    foreach t [$net getITerms] { if {![$t isInputSignal]} continue; set i [$t getInst]; set nm [$i getName]
      if {[string match "clkload*" $nm]} continue
      if {[sb::buf $i]} { set o [sb::pin $i 1]; if {$o eq "" || [$o getNet] eq "NULL"} continue; lappend ::sb::kid($n) $nm; set ::sb::par($nm) $n; lappend todo [list $nm [$o getNet]]
      } else { lappend ::sb::snk($n) "$nm/[[$t getMTerm] getName]" } } } }
proc sb::measure {} { set all {}
  foreach n [lreverse $::sb::ord] { set h -1e9; set l 1e9
    foreach s $::sb::snk($n) { set a [sb::arr $s]; if {$a eq ""} continue; lappend all $a; set h [expr {max($h,$a)}]; set l [expr {min($l,$a)}] }
    foreach k $::sb::kid($n) { set h [expr {max($h,$::sb::hi($k))}]; set l [expr {min($l,$::sb::lo($k))}] }
    set ::sb::hi($n) $h; set ::sb::lo($n) $l }
  return [lsort -real $all] }
proc sb::conn {t net} { set o [$t getNet]; if {$o ne "NULL"} {$o setDoNotTouch 0}; $net setDoNotTouch 0; [$t getInst] setDoNotTouch 0; $t disconnect; $t connect $net }
proc sb::stat {a} { set c [llength $a]; return [format "sinks %d min %.0f med %.0f max %.0f spread %.0f" $c [lindex $a 0] [lindex $a [expr {$c/2}]] [lindex $a end] [expr {[lindex $a end]-[lindex $a 0]}]] }
set blk [ord::get_db_block]; set ports {}
foreach c [all_clocks] { foreach s [get_property $c sources] { set nm [get_full_name $s]; if {[$blk findBTerm $nm] ne "NULL" && $nm ni $ports} {lappend ports $nm} } }
estimate_parasitics -placement
foreach p $ports { set tried {}
  for {set r 0} {$r < 14} {incr r} {
    sb::build $p; set a [sb::measure]; if {![llength $a]} break
    set lim [expr {[lindex $a [expr {[llength $a]/2}]]+$::sb::late}]; if {$r==0} {puts "OT_SB before $p [sb::stat $a] limit [format %.0f $lim]"}
    if {[lindex $a end] <= $lim} break
    set cand ""; foreach n $::sb::ord { if {$n eq "PORT" || $::sb::par($n) eq "PORT" || $n in $tried || $::sb::lo($n) > 1e8} continue; if {$::sb::lo($n) > $lim && ($cand eq "" || $::sb::hi($n) > $::sb::hi($cand))} { set q $::sb::par($n); if {$q eq "PORT" || $::sb::lo($q) <= $lim || $q in $tried} {set cand $n} } }
    if {$cand eq ""} { puts "OT_SB $p no movable late branch left (max [format %.0f [lindex $a end]])"; break }
    lappend tried $cand; set ci [$blk findInst $cand]; set t [sb::pin $ci 0]; set old [$t getNet]; lassign [sb::xy $ci] cx cy; set h0 $::sb::hi($cand); set best ""
    set opts {}; set q $::sb::par($::sb::par($cand)); if {$::sb::par($cand) eq "PORT"} {set q PORT}
    while {$q ne "PORT"} { set qi [$blk findInst $q]; lassign [sb::xy $qi] qx qy; lappend opts [list $q [expr {abs($qx-$cx)+abs($qy-$cy)}] $qx $qy]; set q $::sb::par($q) }
    set worst0 [lindex $a end]; set done 0
    foreach o [lsort -real -index 1 $opts] { lassign $o q d qx qy; if {$d > 2.2*$::sb::hop} continue
      set qn [[sb::pin [$blk findInst $q] 1] getNet]; set nb ""; set nn ""
      if {$d > $::sb::hop} { incr ::sb::n; set nb [odb::dbInst_create $blk [[$blk findInst $q] getMaster] otsb_relay_$::sb::n]; $nb setOrigin [expr {int(($cx+$qx)/2*$::sb::u)}] [expr {int(($cy+$qy)/2*$::sb::u)}]; $nb setPlacementStatus PLACED
        set nn [odb::dbNet_create $blk otsb_net_$::sb::n]; $nn setSigType CLOCK; sb::conn [sb::pin $nb 0] $qn; [sb::pin $nb 1] connect $nn; sb::conn $t $nn } else { sb::conn $t $qn }
      estimate_parasitics -placement; sb::build $p; set b [sb::measure]; set h1 $::sb::hi($cand)
      # keep: this branch is inside the limit and no other sink got later than before
      if {$h1 <= $lim && [lindex $b end] <= $worst0+0.5} { puts [format "OT_SB move %s %s max %.0f -> %.0f, new driver %s, hop %.0f um%s" $p $cand $h0 $h1 $q $d [expr {$nb eq "" ? "" : " with relay"}]]; set done 1; break }
      sb::conn $t $old; if {$nb ne ""} { odb::dbInst_destroy $nb; odb::dbNet_destroy $nn } }
    if {!$done} { puts [format "OT_SB keep %s %s max %.0f (no better driver)" $p $cand $h0]; estimate_parasitics -placement } }
  sb::build $p; puts "OT_SB after $p [sb::stat [sb::measure]]" }
puts "OT_SB_DONE relays $::sb::n"
