# master_cuts.tcl - add the via cut (and metal) blockages of the proven core views to the cell masters INSIDE a layout database.
# The database keeps the masters it read at floorplan, so a new LEF in the kit changes nothing afterwards (S81 12-25).
# Data: a file made by master_cuts.py from the proven views; lines  M master w h | O layer x1 y1 x2 y2 | P pin layer x1 y1 x2 y2  (nm).
#   standalone  openroad -exit master_cuts.tcl   OT_MC_DATA, OT_MC_IN=x.odb, OT_MC_OUT=y.odb (absent: check only, rc 1 when a blockage is missing)
#   hook        source master_cuts.tcl  with OT_MC_DATA set and the block loaded (before global route or before detail route)
# A master is changed only when its size and pins equal the view and every blockage it has is also in the view; otherwise nothing is
# written and the run stops.  Nothing else in the database is touched: the step only creates obstruction boxes on masters.
namespace eval otmc {
  proc key {b} { return "[[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]" }
  proc load_views {f} {
    set v [dict create]; set m ""; set h [open $f]
    while {[gets $h l] >= 0} {
      switch -- [lindex $l 0] {
        M { set m [lindex $l 1]; dict set v $m size [lrange $l 2 3]; dict set v $m O {}; dict set v $m P {}; set O($m) {}; set P($m) {} }
        O { lappend O($m) [lrange $l 1 5] }
        P { lappend P($m) [lrange $l 1 6] }
        "" {}
        default { close $h; error "OT_MASTER_CUTS bad line in $f: $l" }
      }
    }
    close $h
    foreach m [dict keys $v] { dict set v $m O $O($m); dict set v $m P $P($m) }
    return $v
  }
  proc scale {box k} { set r {}; foreach x $box { lappend r [expr {round($x * $k)}] }; return $r }
  # -> number of boxes added or missing ; error text in ::otmc::why when the master is another view
  proc one {master view add} {
    variable why ""
    set name [$master getName]; set k [expr {[[$master getLib] getDbUnitsPerMicron] / 1000.0}]
    if {[scale [dict get $view size] $k] ne "[$master getWidth] [$master getHeight]"} { set why "size differs"; return -1 }
    array set want {}; foreach b [dict get $view O] { set want([lindex $b 0]\ [scale [lrange $b 1 4] $k]) 1 }
    array set pin {}; foreach b [dict get $view P] { set pin([lindex $b 0]\ [lindex $b 1]\ [scale [lrange $b 2 5] $k]) 1 }
    set np 0; array set seen {}
    foreach t [$master getMTerms] { foreach p [$t getMPins] { foreach b [$p getGeometry] {
      set q "[$t getName] [key $b]"; if {[info exists seen($q)]} continue
      set seen($q) 1; incr np; if {![info exists pin($q)]} { set why "pin shape $q is not in the view"; return -1 } } } }
    if {$np != [array size pin]} { set why "the view has [array size pin] pin shapes, the database $np"; return -1 }
    array set have {}
    foreach b [$master getObstructions] { set q [key $b]; set have($q) 1; if {![info exists want($q)]} { set why "blockage $q is not in the view"; return -1 } }
    set tech [ord::get_db_tech]; set n 0
    foreach q [array names want] {
      if {[info exists have($q)]} continue
      incr n
      if {$add} { odb::dbBox_create $master [$tech findLayer [lindex $q 0]] {*}[lrange $q 1 4] }
    }
    return $n
  }
  proc cuts {master} { set n 0; foreach b [$master getObstructions] { if {[[$b getTechLayer] getType] eq "CUT"} { incr n } }; return $n }
  proc run {data add} {
    variable why; set v [load_views $data]; set bad 0; set miss 0; set seen 0
    # first pass: judge every master, so that a refusal leaves the database as it was
    set todo {}
    dict for {name view} $v {
      set m [[ord::get_db] findMaster $name]
      if {$m eq "NULL"} { puts "OT_MASTER_CUTS $name: not in this database"; continue }
      incr seen; set n [one $m $view 0]
      if {$n < 0} { puts "OT_MASTER_CUTS ERROR $name: $why"; incr bad } elseif {$n > 0} { incr miss $n; lappend todo $name }
      if {$n >= 0} { puts "OT_MASTER_CUTS $name: [cuts $m] cut blockages, $n blockages missing" }
    }
    if {$bad} { error "OT_MASTER_CUTS STOP: $bad master(s) are another view than the proven one; nothing was changed. Pins or blockages differ, so the masters must be exchanged (viewswap) instead" }
    if {!$seen} { error "OT_MASTER_CUTS STOP: no core of $data is in this database" }
    if {!$add} { puts "OT_MASTER_CUTS CHECK [expr {$miss ? "MISSING $miss" : "OK"}] ($seen masters)"; return $miss }
    foreach name $todo {
      set m [[ord::get_db] findMaster $name]; one $m [dict get $v $name] 1; set n [one $m [dict get $v $name] 0]
      if {$n != 0} { error "OT_MASTER_CUTS STOP: $name still lacks $n blockages after the step ($why)" }
      puts "OT_MASTER_CUTS $name: now [cuts $m] cut blockages"
    }
    puts "OT_MASTER_CUTS DONE $seen masters, [llength $todo] changed, $miss blockages added"
    return $miss
  }
  # everything outside the masters, as numbers: must be equal before and after
  proc state {} {
    set b [ord::get_db_block]; set s 0; set p 0; set w 0; set c 0
    foreach i [$b getInsts] { set c [expr {($c * 31 + [lindex [$i getOrigin] 0] * 7 + [lindex [$i getOrigin] 1] + [string length [$i getName][$i getOrient][$i getPlacementStatus][[$i getMaster] getName]]) % 2147483647}]; incr p }
    foreach n [$b getNets] { incr s [$n getITermCount]; foreach x [$n getSWires] { incr w [llength [$x getWires]] }; if {[$n getWire] ne "NULL"} { incr w [[$n getWire] length] } }
    return "insts $p placement $c nets [llength [$b getNets]] terms $s wires $w blockages [llength [$b getBlockages]] obstructions [llength [$b getObstructions]] tracks [llength [$b getTrackGrids]] rows [llength [$b getRows]] bterms [llength [$b getBTerms]]"
  }
}
if {[info exists ::env(OT_MC_IN)]} {
  read_db $::env(OT_MC_IN)
  if {[info exists ::env(OT_MC_OUT)]} {
    set s0 [otmc::state]; otmc::run $::env(OT_MC_DATA) 1; set s1 [otmc::state]
    puts "OT_MASTER_CUTS state $s1"
    if {$s0 ne $s1} { error "OT_MASTER_CUTS STOP: the design changed: $s0 -> $s1" }
    write_db $::env(OT_MC_OUT)
  } else { puts "OT_MASTER_CUTS state [otmc::state]"; if {[otmc::run $::env(OT_MC_DATA) 0]} { exit 1 } }
} else { otmc::run $::env(OT_MC_DATA) 1 }
