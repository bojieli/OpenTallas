# One delay cell in every very short register link, before the clock trees are built (opt-in OT_LINK_DELAY=1).
# Two registers a few um apart with at most one cell between them keep only 3 to 10 ps of FF hold slack at zero skew (qwen sle_su_c: 10,048
# such links inside one tap below +10 ps, 166 below 0), so ordinary skew inside a tap breaks them.  Every D pin that is fed by a register
# within OT_LINK_DELAY_UM (32) through at most OT_LINK_DELAY_DEPTH (1) cells gets one OT_LINK_DELAY_CELL (HB4xp67) next to it.  A buffer: no
# logic, no register, no cycle.  Such links use a small part of the clock period, so setup is not at risk; the count is printed and
# more than OT_LINK_DELAY_MAX cells stop the step.
namespace eval ::ot_link_delay {
 proc opt {name default} { if {[info exists ::env($name)] && $::env($name) ne ""} { return $::env($name) }; return $default }
 proc ctr {inst} { set b [$inst getBBox]; return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }
 proc isreg {inst} { return [string match {DFF*} [[$inst getMaster] getName]] }
 proc run {} {
  set blk [ord::get_db_block]; set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set um [opt OT_LINK_DELAY_UM 32]; set depth [opt OT_LINK_DELAY_DEPTH 1]; set cell [opt OT_LINK_DELAY_CELL HB4xp67_ASAP7_75t_R]; set max [opt OT_LINK_DELAY_MAX 45000]
  set master [[ord::get_db] findMaster $cell]
  if {$master eq "NULL" || $master eq ""} {error "OT_LINK_DELAY: no master $cell"}
  set todo {}
  foreach inst [$blk getInsts] {
   if {![isreg $inst]} continue
   set d {}
   foreach it [$inst getITerms] { if {[[$it getMTerm] getName] eq "D"} {set d $it} }
   if {$d eq {} || [$d getNet] eq "NULL"} continue
   lassign [ctr $inst] x y; set net [$d getNet]; set hit 0
   for {set k 0} {$k<=$depth} {incr k} {
    set drv {}
    foreach it [$net getITerms] { if {[$it isOutputSignal]} {set drv [$it getInst]} }
    if {$drv eq {} || [[$drv getMaster] isBlock]} break
    if {[isreg $drv]} { lassign [ctr $drv] a b; set hit [expr {$drv ne $inst && (abs($a-$x)+abs($b-$y))/$dbu<=$um}]; break }
    set in {}
    foreach it [$drv getITerms] { if {[$it isInputSignal] && [$it getNet] ne "NULL"} {lappend in $it} }
    if {[llength $in]!=1} break
    set net [[lindex $in 0] getNet]
   }
   if {$hit} {lappend todo $d}
  }
  if {[llength $todo]>$max} {error "OT_LINK_DELAY [llength $todo] links need a cell, limit $max"}
  set n 0
  foreach d $todo {
   set old [$d getNet]; set buf [odb::dbInst_create $blk $master "ot_linkhb_$n"]; set net [odb::dbNet_create $blk "ot_linkhb_n_$n"]
   $net setSigType SIGNAL; $d disconnect; $d connect $net; [$buf findITerm Y] connect $net; [$buf findITerm A] connect $old
   lassign [[$d getInst] getLocation] x y; $buf setLocation $x $y; $buf setPlacementStatus PLACED; incr n
  }
  puts "OT_LINK_DELAY cells $n ($cell) in links <= $um um, <= $depth cells between the registers, max $max"
 }
}
::ot_link_delay::run
