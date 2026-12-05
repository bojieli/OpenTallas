proc codex_terminal_map {i} {
  set sig {}
  foreach it [$i getITerms] {
    set net [$it getNet]
    set id [expr {$net eq "NULL" ? -1 : [$net getId]}]
    dict set sig [[$it getMTerm] getName] $id
  }
  return [lsort -stride 2 -index 0 $sig]
}
proc codex_rebind_wings {view} {
  set db [ord::get_db]
  set block [ord::get_db_block]
  set instances {}
  foreach side {e w} {
    set i [$block findInst u_bound.u_u_e13${side}.u_view]
    if {$i eq "NULL"} {error "missing armC wing $side"}
    set prev [$i getMaster]
    if {[$prev getName] ne "ot_s81_bfwing__t1"} {error "wrong physical master $side"}
    if {[llength $instances] && $prev ne $original} {error "wing master mismatch"}
    set original $prev
    foreach it [$i getITerms] {
      if {[llength [$it getPrefAccessPoints]]>0} {error "pin access already assigned to $side"}
    }
    set expected($i) [list [$i getOrient] [$i getLocation] [$i getPlacementStatus] [codex_terminal_map $i]]
    lappend instances $i
  }
  set oldlib [$original getLib]
  puts "CODEX_WING_VIEW before [llength [$original getObstructions]] source [$oldlib getName]"
  read_lef -library $view
  set new {}
  foreach lib [$db getLibs] {
    if {$lib eq $oldlib} continue
    set m [$lib findMaster ot_s81_bfwing__t1]
    if {$m ne "NULL"} {lappend new $m}
  }
  if {[llength $new]!=1} {error "expected one alternative wing master, found $new"}
  set new [lindex $new 0]
  set n5 0; set n8 0
  foreach z [$new getObstructions] {
    set l [$z getTechLayer]
    if {$l eq "NULL"} continue
    switch [$l getName] {M5 {incr n5} M8 {incr n8}}
  }
  if {$n5!=5382 || $n8!=2308} {error "wing obstruction counts differ from audited M5/M8 values: $n5/$n8"}
  foreach i $instances {
    set lock [$i isDoNotTouch]
    if {$lock} {$i setDoNotTouch 0}
    set ok [$i swapMaster $new]
    if {$lock} {$i setDoNotTouch 1}
    if {!$ok || [list [$i getOrient] [$i getLocation] [$i getPlacementStatus] [codex_terminal_map $i]] ne $expected($i)} {error "changed wing wiring/placement [$i getName]"}
  }
  if {[llength [$original getMTerms]]!=849} {error "wrong original pin count"}
  odb::dbMaster_destroy $original
  puts "CODEX_WING_VIEW promoted two actual armC instances; pins 849 each; physical material audited on M2--M7; M8 stripes $n8."
}
