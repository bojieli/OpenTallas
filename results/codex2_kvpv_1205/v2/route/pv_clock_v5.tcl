set ot_pv_v5_local {{190908 94864 190932 94896} {190860 94992 190884 95024} {190380 94992 190404 95024} {190908 95184 190932 95216} {190476 95184 190500 95216} {189804 95184 189828 95216}}
proc ot_codex_y_pv_clock_vias {rects} {
  set b [ord::get_db_block]
  set tech [ord::get_db_tech]
  if {[$tech getDbUnitsPerMicron] != 1000} {error "PV V5 guard requires 1000 database units/um"}
  set layer [$tech findLayer V5]
  if {$layer eq "NULL" || [$layer getType] ne "CUT"} {error "V5 is missing or is not a cut layer"}
  set seen {}
  foreach obs [$b getObstructions] {
    set bb [$obs getBBox]
    if {[[$bb getTechLayer] getName] eq "V5"} {dict set seen [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]] 1}
  }
  set added 0
  set kept 0
  set insts 0
  foreach inst [$b getInsts] {
    set m [$inst getMaster]
    if {[$m getName] ne "kv3_pv_pair"} {continue}
    incr insts
    if {[$m getWidth]!=380160 || [$m getHeight]!=190080} {error "PV clock V5 guard master size mismatch"}
    set mt [$m findMTerm {s1__clk[0]}]
    set clkboxes {}
    foreach mp [$mt getMPins] {
      foreach g [$mp getGeometry] {
        if {[[$g getTechLayer] getName] eq "M5"} {lappend clkboxes [list [$g xMin] [$g yMin] [$g xMax] [$g yMax]]}
      }
    }
    # The receipt-pinned v2 exact LEF also carries one signed pin-metal rectangle
    # fully enclosed in the original physical terminal. Require this precise set.
    set expected {{190464 94800 190512 95280} {190476 95173 190500 95227}}
    if {[lsort $clkboxes] ne [lsort $expected]} {error "PV clock V5 exact-view pin geometry mismatch: $clkboxes"}
    set bbox [$inst getBBox]
    set x [$bbox xMin]
    set y [$bbox yMin]
    set ori [$inst getOrient]
    if {$ori ni {R0 R180 MX MY}} {error "Unsupported PV clock V5 orientation $ori"}
    foreach r $rects {
      lassign $r u v s t
      if {$ori in {R180 MY}} {lassign [list [expr {380160-$s}] [expr {380160-$u}]] u s}
      if {$ori in {R180 MX}} {lassign [list [expr {190080-$t}] [expr {190080-$v}]] v t}
      set mapped [list [expr {$u+$x}] [expr {$v+$y}] [expr {$s+$x}] [expr {$t+$y}]]
      if {[dict exists $seen $mapped]} {incr kept; continue}
      odb::dbObstruction_create $b $layer {*}$mapped
      dict set seen $mapped 1; incr added
    }
  }
  if {$insts!=8 || $added+$kept!=48} {error "Unexpected PV clock V5 count: $insts instances, $added added and $kept present"}
  puts "CODEX_Y_PV_CLOCK_V5 existing=$kept added=$added instances=$insts"
}
ot_codex_y_pv_clock_vias $ot_pv_v5_local
unset ot_pv_v5_local
