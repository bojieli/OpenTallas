# TOOL-RESET T2b: scoped REMOVAL repair (POST_CTS hook from cts_post.tcl; OT_RST_REMOVAL=1, default on in generated kits since COORD 506f8ff).
# kv_leaf c085 reset failures are removal (async hold: reset release reaches the flop too EARLY against a late capture
# clock, -55 / -64 ps after CTS), not recovery (+218 .. +328 ps).  This pass adds delay on the violating RESETN/SETN legs
# only, never on a data or clock net, and never more than the leg's recovery slack allows:
#   - endpoints: group "asynchronous", min-delay, slack < OT_RST_REMOVAL_MARGIN_PS (default 5);
#   - pins that share a net and all violate get ONE hold cell (HB1..HB4xp67) between that net and them, seated at their
#     centroid; the smallest cell whose estimated delay covers the need, capped by recovery slack - OT_RST_REMOVAL_FLOOR_PS
#     (default 20): a leg with no recovery room is left as is and reported (norecovery);
#   - up to OT_RST_REMOVAL_ITERS (default 4) passes, re-timed after each, then one detailed_placement.
# Reset depth, stages and the synchroniser are untouched (buffers only).  Report: OT_RST_REMOVAL lines.
namespace eval ::ot_rst_removal {
 proc env {k d} { if {[info exists ::env($k)] && $::env($k) ne ""} {return $::env($k)}; return $d }
 # {pin slack} rows of a -format end report, RESETN/SETN only
 proc rows {delay {slack_max ""}} {
  set a [list -path_delay $delay -path_group asynchronous -group_path_count 200000 -endpoint_path_count 1 -format end]
  if {$slack_max ne ""} {lappend a -slack_max $slack_max}
  sta::redirect_string_begin
  set rc [catch {report_checks {*}$a} err]
  set s [sta::redirect_string_end]
  if {$rc} {puts "OT_RST_REMOVAL report_checks failed: $err"; return {}}
  set out {}
  foreach line [split $s \n] {
   if {[regexp {^\s*(\S+)/(RESETN|SETN)\s+\(\S+\)\s+(-?[0-9.]+)\s+(-?[0-9.]+)\s+(-?[0-9.]+)} $line -> inst mt _ _ sl]} {
    lappend out [list $inst $mt $sl]
   }
  }
  return $out
 }
 proc find_inst {blk name} {
  set i [$blk findInst $name]
  if {$i eq "NULL"} {set i [$blk findInst [string map {[ \\[ ] \\]} $name]]}
  return $i
 }
 # estimated min-corner delay per hold cell (ps, ASAP7 HBnxp67 at light load), smallest first
 variable cells {HB1xp67_ASAP7_75t_R 12 HB2xp67_ASAP7_75t_R 20 HB3xp67_ASAP7_75t_R 28 HB4xp67_ASAP7_75t_R 37}
 proc pick {need room} {
  variable cells
  set best {}; set bd 0
  foreach {m d} $cells {
   if {$d > $room} break
   set best $m; set bd $d
   if {$d >= $need} break
  }
  return [list $best $bd]
 }
 proc run {} {
  variable cells
  set blk [ord::get_db_block]; set db [ord::get_db]
  set margin [env OT_RST_REMOVAL_MARGIN_PS 5]
  set floor [env OT_RST_REMOVAL_FLOOR_PS 20]
  set iters [env OT_RST_REMOVAL_ITERS 4]
  estimate_parasitics -placement
  set v0 [rows min $margin]
  set ws0 [expr {[llength $v0] ? [tcl::mathfunc::min {*}[lmap r $v0 {lindex $r 2}]] : "none"}]
  set added 0; set noroom {}; set k 0
  for {set it 1} {$it <= $iters} {incr it} {
   set v [expr {$it == 1 ? $v0 : [rows min $margin]}]
   if {![llength $v]} break
   set rec {}
   foreach r [rows max] {dict set rec "[lindex $r 0]/[lindex $r 1]" [lindex $r 2]}
   # group violating pins by their net
   set groups {}
   foreach r $v {
    lassign $r iname mt sl
    set inst [find_inst $blk $iname]
    if {$inst eq "NULL"} continue
    set itm [$inst findITerm $mt]
    if {$itm eq "NULL" || [$itm getNet] eq "NULL"} continue
    set rs [expr {[dict exists $rec "$iname/$mt"] ? [dict get $rec "$iname/$mt"] : 1e9}]
    dict lappend groups [[$itm getNet] getName] [list $itm $sl $rs "$iname/$mt"]
   }
   set did 0
   dict for {nn pins} $groups {
    set net [$blk findNet $nn]
    if {$net eq "NULL"} continue
    if {[catch {set dt [$net isDoNotTouch]}]} {set dt 0}
    if {$dt} {continue}
    # a pin whose recovery slack cannot take even the smallest cell above the floor stays on the net (reported)
    set mind [lindex $cells 1]; set ok {}
    foreach p $pins {if {[lindex $p 2] - $floor < $mind} {dict set noroom [lindex $p 3] 1} else {lappend ok $p}}
    set pins $ok
    if {![llength $pins]} continue
    set need [expr {$margin - [tcl::mathfunc::min {*}[lmap p $pins {lindex $p 1}]]}]
    set room [expr {[tcl::mathfunc::min {*}[lmap p $pins {lindex $p 2}]] - $floor}]
    lassign [pick $need $room] m d
    if {$m eq {}} {foreach p $pins {dict set noroom [lindex $p 3] 1}; continue}
    set mst [$db findMaster $m]
    if {$mst eq "NULL"} {puts "OT_RST_REMOVAL no master $m"; return}
    set xs 0; set ys 0
    foreach p $pins {set b [[[lindex $p 0] getInst] getBBox]; set xs [expr {$xs + ([$b xMin]+[$b xMax])/2}]; set ys [expr {$ys + ([$b yMin]+[$b yMax])/2}]}
    set n [llength $pins]
    while {[$blk findInst "otrmv_$k"] ne "NULL"} {incr k}
    set c [odb::dbInst_create $blk $mst "otrmv_$k"]
    set nw [odb::dbNet_create $blk "otrmv_n$k"]
    incr k
    $c setLocation [expr {$xs / $n}] [expr {$ys / $n}]
    $c setPlacementStatus PLACED
    foreach p $pins {set t [lindex $p 0]; $t disconnect; $t connect $nw}
    [$c findITerm A] connect $net
    [$c findITerm Y] connect $nw
    incr added; incr did
   }
   puts "OT_RST_REMOVAL iter $it violators [llength $v] groups [dict size $groups] cells $did"
   if {$did == 0} break
   estimate_parasitics -placement
  }
  if {$added} {
   if {[catch {detailed_placement} err]} {puts "OT_RST_REMOVAL detailed_placement: $err"}
   estimate_parasitics -placement
  }
  set v1 [rows min $margin]
  set ws1 [expr {[llength $v1] ? [tcl::mathfunc::min {*}[lmap r $v1 {lindex $r 2}]] : "none"}]
  set r1 [rows max 0]
  puts "OT_RST_REMOVAL before violators [llength $v0] worst $ws0 after violators [llength $v1] worst $ws1 cells $added norecovery [dict size $noroom] recovery_violators [llength $r1] margin_ps $margin floor_ps $floor"
 }
}
if {[info exists ::env(OT_RST_REMOVAL)] && $::env(OT_RST_REMOVAL) eq "1"} { ::ot_rst_removal::run }
