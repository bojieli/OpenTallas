# HOLD-FLOW-R 11-16 (closure lever 1): targeted INTERNAL-endpoint hold insert for the post-route ECO.
# Sourced by prd_hook.tcl in place of repair_timing -hold when OT_PRD_HOLD_PLAN=<plan.tsv> (hold_eco_internal.py plan).
# Each plan row "capture_pin<TAB>n" gets n HB4xp67 in series in front of that capture pin, on free row sites (or removed
# filler) within OT_HOLD_SLOT_RADIUS_UM (7.2) of the capture flop.  Only the capture pin moves to the new chain: every other
# sink of the net, every placement, master and clock stays as it was.  prd_hook.tcl then runs its normal incremental
# GRT + route-keep DRT, so only the touched nets are re-routed.  Fails closed (error) on any structural surprise.
proc ot_hei_read_plan {path} {
  set fh [open $path r]; set rows {}
  foreach ln [split [read $fh] \n] {
    if {$ln eq "" || [string index $ln 0] eq "#"} continue
    lassign [split $ln \t] pin n
    if {![string is integer -strict $n] || $n < 1} { close $fh; error "OT_HEI bad plan row: $ln" }
    lappend rows [list $pin $n]
  }
  close $fh
  return $rows
}
# Index the input dbWires once, before insert_buffer can split a net. A via's
# union bbox can extend past M2, so project only its M2 enclosures.
proc ot_hei_index_m2 {blk bin} {
  set bins {}
  set dec [odb::dbWireDecoder]
  set itr [odb::dbWirePathItr]; set path [odb::dbWirePath]; set ps [odb::dbWirePathShape]
  foreach net [$blk getNets] {
    if {[$net getSigType] in {POWER GROUND}} continue
    set wire [$net getWire]
    if {$wire eq "NULL"} continue
    set name [$net getName]
    $itr begin $wire
    while {[$itr getNextPath $path]} {
      while {[$itr getNextShape $ps]} {
        set s [$ps cget -shape]
        if {[$s isVia]} {
          set via [$s getTechVia]
          if {$via eq "NULL"} { set via [$s getVia] }
          if {![info exists m2($via)]} {
            set m2($via) {}
            foreach b [$via getBoxes] {
              if {[[$b getTechLayer] getName] eq "M2"} { lappend m2($via) $b }
            }
          }
          set boxes $m2($via)
          if {![llength $boxes]} continue
          set p [$ps cget -point]
          set dx [$p getX]; set dy [$p getY]
        } else {
          if {[[$s getTechLayer] getName] ne "M2"} continue
          set boxes [list $s]; set dx 0; set dy 0
        }
        foreach b $boxes {
          set x0 [expr {$dx + [$b xMin]}]; set x1 [expr {$dx + [$b xMax]}]
          set y0 [expr {$dy + [$b yMin]}]; set y1 [expr {$dy + [$b yMax]}]
          set box [list $x0 $y0 $x1 $y1 $name]
          for {set x [expr {$x0 / $bin}]} {$x * $bin < $x1} {incr x} {
            for {set y [expr {$y0 / $bin}]} {$y * $bin < $y1} {incr y} {
              dict lappend bins $x,$y $box
            }
          }
        }
      }
    }
    # dbWirePathItr omits DEF RECT. Decode offsets at the current reference point.
    set patch_budget [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$wire length] + 16)}]
    $dec begin $wire
    while {[set op [$dec next]] != $odb::dbWireDecoder_END_DECODE} {
      if {[incr patch_budget -1] < 0} {error "wire decoder did not reach END_DECODE"}
      if {$op != $odb::dbWireDecoder_RECT} continue
      set j [$dec getJunctionId]
      lassign [$dec getPoint] px py
      set dx0 [$wire getData $j]; set dy0 [$wire getData [expr {$j+1}]]
      set dx1 [$wire getData [expr {$j+2}]]; set dy1 [$wire getData [expr {$j+3}]]
      set x0 [expr {$px + min($dx0,$dx1)}]; set x1 [expr {$px + max($dx0,$dx1)}]
      set y0 [expr {$py + min($dy0,$dy1)}]; set y1 [expr {$py + max($dy0,$dy1)}]
      set layer [[$dec getLayer] getName]
      if {$layer ne "M2"} continue
      set box [list $x0 $y0 $x1 $y1 $name]
      for {set x [expr {$x0 / $bin}]} {$x * $bin < $x1} {incr x} {
        for {set y [expr {$y0 / $bin}]} {$y * $bin < $y1} {incr y} {
          dict lappend bins $x,$y $box
        }
      }
    }
  }
  return $bins
}

proc ot_hei_m2_blocked {bins bin selected current x0 y0 x1 y1} {
  for {set x [expr {$x0 / $bin}]} {$x * $bin < $x1} {incr x} {
    for {set y [expr {$y0 / $bin}]} {$y * $bin < $y1} {incr y} {
      if {![dict exists $bins $x,$y]} continue
      foreach box [dict get $bins $x,$y] {
        lassign $box a b c d name
        if {$a < $x1 && $x0 < $c && $b < $y1 && $y0 < $d &&
            $name ne $current && ![dict exists $selected $name]} { return 1 }
      }
    }
  }
  return 0
}

# A retry after the short scan failed. Project the old markers onto placement
# rows with a 36 nm clearance. Leave the routing geometry and net set alone.
proc ot_hei_avoid_shorts {boxes rows rowh dbu} {
  upvar 1 occ occ
  set halo [expr {ceil(0.036 * $dbu)}]
  foreach box $boxes {
    lassign $box x0 y0 x1 y1
    set left [expr {int(floor($x0 * $dbu) - $halo)}]
    set right [expr {int(ceil($x1 * $dbu) + $halo)}]
    set bottom [expr {floor($y0 * $dbu) - $halo}]
    set top [expr {ceil($y1 * $dbu) + $halo}]
    foreach rw $rows {
      set ry [lindex $rw 0]
      if {$ry < $top && $ry + $rowh > $bottom} {
        dict lappend occ $ry [list $left $right]
      }
    }
  }
  puts "OT_HEI retry boxes [llength $boxes]"
}
# A routed rectangle must cross exactly one macro edge in its long direction.
# Bound lateral detours relative to the nearest edge. For a crowded edge,
# follow the existing wire outward by at most one radius before searching.
proc ot_hei_entry {rect segment cx cy rad} {
  lassign $rect l b r t
  lassign $segment x0 y0 x1 y1
  set depth [expr {min($cx-$l,$r-$cx,$cy-$b,$t-$cy)}]
  if {$depth < 0} { return {} }
  set dx [expr {$x1-$x0}]; set dy [expr {$y1-$y0}]
  if {$dx == $dy || min($dx,$dy) <= 0} { return {} }
  set vertical [expr {$dy > $dx}]
  if {$vertical} {
    lassign [list $b $l $t $r] l b r t
    lassign [list $y0 $x0 $y1 $x1] x0 y0 x1 y1
    lassign [list $cy $cx] cx cy
  }
  set y [expr {($y0+$y1)/2}]
  if {$y <= $b || $y >= $t} { return {} }
  if {$x0 < $l && $l < $x1 && $x1 <= $r} {
    set edge $l
    set x [expr {max($x0,$l-$rad)}]
  } elseif {$x1 > $r && $r > $x0 && $x0 >= $l} {
    set edge $r
    set x [expr {min($x1,$r+$rad)}]
  } else {
    return {}
  }
  set d [expr {abs($edge-$cx)+abs($y-$cy)}]
  if {$d > $depth+$rad} { return {} }
  if {$vertical} { return [list $d $y $x] }
  return [list $d $x $y]
}

# BINCAP 12-25: OT_HEI_MAX_PER_BIN=N (default 0 = off): a site whose 10 x 10 um bin (block frame, origin of the cell) already holds N hold cells of THIS insert
# (binc, plus the cells chosen so far for this end) is skipped and the next legal free site within the radius is taken.  usecap 0 = the plain choice (used to tell
# a cap shortfall from a plain no_site).
proc ot_hei_choose {cx cy rad n {usecap 1}} {
    upvar 1 rows rows occ occ mw mw guard guard mh mh m2 m2 selected selected current current dbu dbu rejects rejects bincap bincap binc binc bindbu bindbu
    set cands {}
    foreach rw $rows {
      lassign $rw ry rx0 rx1 ror sw
      if {abs($ry - $cy) > $rad} continue
      set busy [expr {[dict exists $occ $ry] ? [lsort -integer -index 0 [dict get $occ $ry]] : {}}]
      set x $rx0
      foreach b [concat $busy [list [list $rx1 $rx1]]] {
        lassign $b b0 b1
        if {$b0 > $rx1} { set b0 $rx1 }   ;# a row segment ends where its macro cut starts: never plan past the segment
        # free gap [x, b0): candidate x positions snapped to the site grid
        # Bound enumeration before walking sites: outside this horizontal radius the original
        # Manhattan-distance filter cannot accept a site. Same accepted sites and stable order.
        set pxlo [expr {max($x, $cx - $rad - $mw / 2)}]
        set pxhi [expr {min($b0 - $mw, $cx + $rad - $mw / 2)}]
        for {set px [expr {$rx0 + (($pxlo - $rx0 + $sw - 1) / $sw) * $sw}]} {$px <= $pxhi} {incr px $sw} {
          set d [expr {abs($px + $mw / 2 - $cx) + abs($ry - $cy)}]
          if {$d <= $rad} { lappend cands [list $d $px $ry $ror] }
        }
        if {$b1 > $x} { set x $b1 }
      }
    }
    set cands [lsort -integer -index 0 $cands]
    # Only exempt this net and successful earlier insertions. A later plan
    # row can still be skipped, leaving its original net frozen.
    set chosen {}
    foreach c $cands {
      lassign $c d px ry ror
      set clash 0
      foreach s $chosen { lassign $s sx sy; if {$sy == $ry && $px < $sx + $mw && $sx < $px + $mw} { set clash 1; break } }
      if {$clash} continue
      if {$usecap && $bincap > 0} {
        set bk "[expr {$px / $bindbu}],[expr {$ry / $bindbu}]"
        set have [expr {[dict exists $binc $bk] ? [dict get $binc $bk] : 0}]
        foreach s $chosen { lassign $s sx sy; if {"[expr {$sx / $bindbu}],[expr {$sy / $bindbu}]" eq $bk} { incr have } }
        if {$have >= $bincap} continue
      }
      if {$guard && [ot_hei_m2_blocked $m2 $dbu $selected $current $px $ry [expr {$px+$mw}] [expr {$ry+$mh}]]} {
        incr rejects
        continue
      }
      lappend chosen [list $px $ry $ror]
      if {[llength $chosen] == $n} break
    }
    return $chosen
}

# BINCAP 12-25: the cap's two bookkeeping steps, procs of their own so a test can run them without a database.
proc ot_hei_bin_cap_refuse {capture chosen n cx cy rad radius} {
    upvar 1 rows rows occ occ mw mw guard guard mh mh m2 m2 selected selected current current dbu dbu rejects rejects bincap bincap binc binc bindbu bindbu
    if {$bincap > 0 && [llength $chosen] < $n} {
      set free [ot_hei_choose $cx $cy $rad $n 0]
      if {[llength $free] == $n} {
        set bins {}
        foreach s $free { lassign $s fx fy; set bk "[expr {$fx / $bindbu}],[expr {$fy / $bindbu}]"; lappend bins "$bk=[expr {[dict exists $binc $bk] ? [dict get $binc $bk] : 0}]" }
        puts "OT_HEI bin_cap_refused capture $capture: [llength $chosen] of $n sites below $bincap per 10 um bin within $radius um; uncapped sites in bins (bin=cells) [lsort -unique $bins]"
        error "OT_HEI bin_cap refused capture $capture"
      }
    }
}
proc ot_hei_bin_commit {chosen} {
    upvar 1 binc binc binmax binmax bindbu bindbu
    foreach site $chosen {
      lassign $site px ry
      set bk "[expr {$px / $bindbu}],[expr {$ry / $bindbu}]"
      dict incr binc $bk
      if {[dict get $binc $bk] > $binmax} { set binmax [dict get $binc $bk] }
    }
}

# For a two-terminal macro net, keep a snapshot of the actual routed geometry.
# Re-read the net after the ordinary pass. No route or endpoint edits here.
proc ot_hei_wire_snapshot {net itr path ps} {
  if {[llength [$net getBTerms]] || [llength [$net getITerms]] != 2} { return {} }
  set drivers 0; set terminals {}
  foreach t [$net getITerms] {
    lappend terminals [list [[$t getInst] getName] [[$t getMTerm] getName]]
    if {[[$t getMTerm] getIoType] eq "OUTPUT"} { incr drivers }
  }
  set wire [$net getWire]
  if {$drivers != 1 || $wire eq "NULL"} { return {} }
  set shapes {}
  $itr begin $wire
  while {[$itr getNextPath $path]} {
    while {[$itr getNextShape $ps]} {
      set s [$ps cget -shape]
      set layer via
      if {![$s isVia]} { set layer [[$s getTechLayer] getName] }
      lappend shapes [list $layer [$s xMin] [$s yMin] [$s xMax] [$s yMax]]
    }
  }
  if {![llength $shapes]} { return {} }
  return [list [$net getName] $shapes [lsort $terminals]]
}

# Project each segment centreline onto the pin's Manhattan diamond. Trim the
# half-width end caps. A rectangle with no remaining span contributes nothing.
proc ot_hei_wire_anchors {before now cx cy radius} {
  if {$before eq {} || $now ne $before} { return {} }
  set points {}
  foreach item [lindex $now 1] {
    lassign $item layer x0 y0 x1 y1
    set w [expr {$x1-$x0}]; set h [expr {$y1-$y0}]
    if {$layer eq "via" || $w == $h || min($w,$h) <= 0} continue
    set vertical [expr {$h>$w}]
    set a $cx; set b $cy
    if {$vertical} {
      lassign [list $y0 $x0 $y1 $x1 $cy $cx] x0 y0 x1 y1 a b
    }
    set y [expr {($y1+$y0)/2}]
    set trim [expr {($y1-$y0+1)/2}]
    set reach [expr {$radius-abs($b-$y)}]
    set lo [expr {max($a-$reach,$x0+$trim)}]
    set hi [expr {min($a+$reach,$x1-$trim)}]
    if {$lo > $hi} continue
    foreach x [list $lo $hi] {
      set d [expr {abs($a-$x)+abs($b-$y)}]
      if {$vertical} { lappend points [list $d $y $x] } else { lappend points [list $d $x $y] }
    }
  }
  return [lsort -integer -decreasing -index 0 [lsort -unique $points]]
}

# Insertion visits the chosen sites in order from the upstream driver toward
# the capture. Limit the entire detour through their placement coordinates.
proc ot_hei_window_fits {ax ay sites n mw limit} {
  if {[llength $sites] != $n} { return 0 }
  set length 0
  foreach site $sites {
    lassign $site x y
    incr x [expr {$mw/2}]
    incr length [expr {abs($ax-$x)+abs($ay-$y)}]
    set ax $x; set ay $y
  }
  return [expr {$length <= $limit}]
}

# Keep the selected sites and their row orientations. Only the order of the
# internal, non-inverting delay cells changes. The endpoints stay fixed.
# A state holds the shortest path through exactly 'mask' ending at site i.
proc ot_hei_order_path {start sites finish} {
  set n [llength $sites]
  if {$n < 2} { return $sites }
  if {$n > 10} { error "OT_HEI order_path supports at most ten cells" }
  set points [concat $sites [list $start $finish]]
  for {set i 0} {$i < $n} {incr i} {
    lassign [lindex $points $i] x y
    set j 0
    foreach p $points {
      lassign $p u v
      set dist($i,$j) [expr {abs($x - $u) + abs($y - $v)}]
      incr j
    }
  }
  set all [expr {(1 << $n) - 1}]
  for {set mask 1} {$mask <= $all} {incr mask} {
    for {set i 0} {$i < $n} {incr i} {
      if {!($mask & (1 << $i))} continue
      set prev [expr {$mask ^ (1 << $i)}]
      if {!$prev} {
        set cost($mask,$i) $dist($i,$n)
        set path($mask,$i) [list $i]
        continue
      }
      set best Inf
      for {set j 0} {$j < $n} {incr j} {
        if {!($prev & (1 << $j))} continue
        set v [expr {$cost($prev,$j) + $dist($i,$j)}]
        if {$v < $best} {
          set best $v
          set parent $j
        }
      }
      set cost($mask,$i) $best
      set path($mask,$i) [linsert $path($prev,$parent) end $i]
    }
  }
  set end [expr {$n + 1}]
  set best Inf
  for {set i 0} {$i < $n} {incr i} {
    set v [expr {$cost($all,$i) + $dist($i,$end)}]
    if {$v < $best} {
      set best $v
      set order $path($all,$i)
    }
  }
  return [lmap i $order {lindex $sites $i}]
}

# Set ::ot_hei_special_pg to 1 before sourcing this script to inherit special
# supply flags in a single-domain trial. Leave it unset for legacy behavior.
# Validate both rails on all core peers before edits. A pin name alone cannot prove
# which domain a newly inserted cell should join.
proc ot_hei_special_rails {blk master} {
  set rails {}
  foreach mt [$master getMTerms] {
    set type [$mt getSigType]
    if {$type ni {POWER GROUND}} continue
    set name [$mt getName]
    set pg [$blk findNet $name]
    if {[dict exists $rails $type] || $pg eq "NULL" || ![$pg isSpecial] || [$pg getSigType] ne $type} {
      error "OT_HEI expected one matching special $type supply for $name"
    }
    dict set rails $type [list $name $pg]
  }
  if {[dict size $rails] != 2} { error "OT_HEI requires both special supply types" }
  set count 0
  foreach inst [$blk getInsts] {
    set peer [$inst getMaster]
    set kind [$peer getType]
    if {![string match CORE* $kind]} continue
    set seen {}
    foreach mt [$peer getMTerms] {
      set type [$mt getSigType]
      if {$type ni {POWER GROUND}} continue
      lassign [dict get $rails $type] name pg
      set pin [$inst findITerm $name]
      if {[$mt getName] ne $name || $type in $seen ||
          $pin eq "NULL" || [[$pin getMTerm] getSigType] ne $type ||
          [$pin getNet] ne $pg || ![$pin isSpecial]} {
        error "OT_HEI inconsistent core supply peer [$inst getName]/[$mt getName]"
      }
      lappend seen $type
    }
    if {$kind ne "CORE" && ![llength $seen]} continue
    if {[llength $seen] != 2} { error "OT_HEI incomplete core supply peer [$inst getName]" }
    if {$kind eq "CORE"} { incr count }
  }
  if {!$count} { error "OT_HEI no core supply peer" }
  return $rails
}
proc ot_hei_mark_supplies {inst rails} {
  foreach type {POWER GROUND} {
    lassign [dict get $rails $type] name pg
    set pin [$inst findITerm $name]
    if {$pin eq "NULL" || [[$pin getMTerm] getSigType] ne $type || [$pin getNet] ne $pg} {
      error "OT_HEI wrong $type connection on [$inst getName]/$name"
    }
  }
  dict for {type rail} $rails {
    set pin [$inst findITerm [lindex $rail 0]]
    $pin setSpecial
    if {![$pin isSpecial]} { error "OT_HEI failed to mark $type special" }
  }
}
proc ot_hei_run {} {
  set window [info exists ::ot_hei_wire_window]
  if {$window && [info exists ::ot_hei_order_chain] && $::ot_hei_order_chain} {
    error "OT_HEI order_chain incompatible with wire_window"
  }
  if {$window} { puts "OT_HEI wire_window enabled" }
  set entry_search [info exists ::ot_hei_macro_entry_search]
  if {$entry_search || $window} {
    set itr [odb::dbWirePathItr]; set path [odb::dbWirePath]; set ps [odb::dbWirePathShape]
    if {$entry_search} { puts "OT_HEI macro_entry_search enabled" }
  }
  set plan [ot_hei_read_plan $::env(OT_PRD_HOLD_PLAN)]
  set radius [expr {[info exists ::env(OT_HOLD_SLOT_RADIUS_UM)] && $::env(OT_HOLD_SLOT_RADIUS_UM) ne "" ? $::env(OT_HOLD_SLOT_RADIUS_UM) : 7.2}]
  set blk [ord::get_db_block]
  set initial_inst_count [llength [$blk getInsts]]
  set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set bincap 0
  if {[info exists ::env(OT_HEI_MAX_PER_BIN)] && $::env(OT_HEI_MAX_PER_BIN) ne ""} { set bincap $::env(OT_HEI_MAX_PER_BIN) }
  if {![string is integer -strict $bincap] || $bincap < 0} { error "OT_HEI bad OT_HEI_MAX_PER_BIN $bincap" }
  set bindbu [expr {10 * $dbu}]; set binc [dict create]; set binmax 0
  # a two-mode session loads the cell twice (TC and BC libraries): several handles, ONE cell name.  unset/set_dont_use take all handles.
  set cells [get_lib_cells -quiet */HB4xp67_ASAP7_75t_R]
  set cnames {}
  foreach c $cells { lappend cnames [get_name $c] }
  if {![llength $cells] || [llength [lsort -unique $cnames]] != 1} { error "OT_HEI HB4 source is not unique: [lsort -unique $cnames]" }
  set special_pg [expr {[info exists ::ot_hei_special_pg] && $::ot_hei_special_pg}]
  if {$special_pg} {
    set hb [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
    if {$hb eq "NULL"} { error "OT_HEI no HB4xp67 master in the DB" }
    set rails [ot_hei_special_rails $blk $hb]
  }
  unset_dont_use $cells
  set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
  if {$master eq "NULL"} { error "OT_HEI no HB4xp67 master in the DB" }
  set mw [$master getWidth]
  # rows first: a macro spans many rows, so its occupancy (plus a halo) goes into every row it overlaps
  set rows {}; set rowh 0
  foreach r [$blk getRows] {
    set bb [$r getBBox]; lappend rows [list [$bb yMin] [$bb xMin] [$bb xMax] [$r getOrient] [[$r getSite] getWidth]]
    set rowh [expr {max($rowh, [$bb yMax] - [$bb yMin])}]
  }
  set halo [expr {round([expr {[info exists ::env(OT_HEI_MACRO_HALO_UM)] && $::env(OT_HEI_MACRO_HALO_UM) ne "" ? $::env(OT_HEI_MACRO_HALO_UM) : 0.0}] * $dbu)}]
  set occ [dict create]; set fill [dict create]
  foreach i [$blk getInsts] {
    set bb [$i getBBox]; set y [$bb yMin]
    if {[string match FILLER* [$i getName]] || [[$i getMaster] getType] eq "CORE_SPACER"} {
      dict lappend fill $y [list [$bb xMin] [$bb xMax] [$i getName]]
    } elseif {[[$i getMaster] isBlock] || ([$bb yMax] - $y) > $rowh} {
      foreach rw $rows {
        set ry [lindex $rw 0]
        if {$ry < [$bb yMax] + $halo && $ry + $rowh > $y - $halo} { dict lappend occ $ry [list [expr {[$bb xMin] - $halo}] [expr {[$bb xMax] + $halo}]] }
      }
    } else {
      dict lappend occ $y [list [$bb xMin] [$bb xMax]]
    }
  }
  # PLACEMENT-BLOCKAGE: a hard placement blockage is never a legal site (check_placement "placed in rows" failed on cells put inside
  # the 2.7 x 0.81 um keepouts of hd_st_n4 / hd_host_n); count it as busy in every row it overlaps, like a macro
  foreach blkg [$blk getBlockages] {
    if {[$blkg isSoft]} continue
    set bb [$blkg getBBox]
    foreach rw $rows {
      set ry [lindex $rw 0]
      if {$ry < [$bb yMax] && $ry + $rowh > [$bb yMin]} { dict lappend occ $ry [list [$bb xMin] [$bb xMax]] }
    }
  }
  # DIE-SPOTS (COORD 12-10, hd_spn_wshim_rx: a pad ECO put one object on a die clock spot): OT_HEI_SPOTS = "x0 y0 x1 y1" um rows; every row site that touches a
  # spot (plus a 0.4 um halo) is busy, so no pad cell lands there
  if {[info exists ::env(OT_HEI_SPOTS)] && [file exists $::env(OT_HEI_SPOTS)]} {
    set sp_dbu [$blk getDbUnitsPerMicron]; set sp_halo [expr {round(0.4 * $sp_dbu)}]; set sp_n 0
    set fh_sp [open $::env(OT_HEI_SPOTS) r]
    foreach ln [split [read $fh_sp] \n] {
      if {![regexp {^\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+} $ln]} continue
      lassign $ln sx0 sy0 sx1 sy1
      set sx0 [expr {round($sx0 * $sp_dbu) - $sp_halo}]; set sx1 [expr {round($sx1 * $sp_dbu) + $sp_halo}]
      set sy0 [expr {round($sy0 * $sp_dbu) - $sp_halo}]; set sy1 [expr {round($sy1 * $sp_dbu) + $sp_halo}]
      foreach rw $rows {
        set ry [lindex $rw 0]
        if {$ry < $sy1 && $ry + $rowh > $sy0} { dict lappend occ $ry [list $sx0 $sx1] }
      }
      incr sp_n
    }
    close $fh_sp
    puts "OT_HEI die spots busy: $sp_n"
  }
  set guard [info exists ::ot_hei_avoid_frozen_m2]
  if {$guard} {
    set m2 [ot_hei_index_m2 $blk $dbu]
    set mh [$master getHeight]
    set selected {}; set rejects 0
  }
  if {[info exists ::ot_hei_retry_boxes]} {
    ot_hei_avoid_shorts $::ot_hei_retry_boxes $rows $rowh $dbu
  }
  set gone [dict create]; set allnames {}
  set total 0; set nruns 0; set removed 0; set skipped 0; set out [open $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv w]
  puts $out "capture\tstage\tname\tx_um\ty_um\torient"
  # Append misses only after their original attempt. Never let a retry take
  # a site from a later successful plan row, even when all share one edge.
  set queue $plan
  for {set index 0} {$index < [llength $queue]} {incr index} {
    set again [expr {$index >= [llength $plan]}]
    lassign [lindex $queue $index] capture n snapshot
    # OUT-PAD (opt-in plan rows "out:<port>"): delay cells on the branch to a block OUTPUT port, after the driver
    set isout [string match out:* $capture]
    if {$isout} {
      set oport [string range $capture 4 end]
      set obt [$blk findBTerm $oport]
      if {$obt eq "NULL" || [$obt getIoType] ne "OUTPUT"} { error "OT_HEI out-pad: $oport is not an output port" }
      if {[regexp {^(fclk|clk|ck|start|strap|rst|arst)} $oport]} { error "OT_HEI out-pad: $oport is a clock/START/strap/reset port" }
      set oldnet [$obt getNet]
      if {$oldnet eq "NULL" || [$oldnet getSigType] ne "SIGNAL"} { error "OT_HEI out-pad: $oport not on an ordinary data net" }
      set nint 0; set ndrv 0
      foreach pt [$oldnet getITerms] {
        if {[[$pt getMTerm] getIoType] eq "OUTPUT"} { incr ndrv } else { incr nint }
        if {[lsearch -exact {CLK CLKN CK CKN} [[$pt getMTerm] getName]] >= 0} { error "OT_HEI out-pad: $oport net feeds a clock pin" }
      }
      if {$ndrv != 1} { error "OT_HEI out-pad: $oport net has $ndrv drivers" }
      puts "OT_HEI_OUTFAN $oport internal_loads $nint"
      set dnt 0; catch {set dnt [$oldnet isDoNotTouch]}
      if {[string is true -strict $dnt]} { error "OT_HEI out-pad: $oport net is dont_touch" }
      set bb [$obt getBBox]
      set inst NULL
    } else {
    set p [get_pins -quiet $capture]
    if {[llength $p] != 1} { error "OT_HEI capture not unique: $capture" }
    set it [sta::sta_to_db_pin $p]
    if {$it eq "NULL" || $it eq "" || ![$it isInputSignal]} { error "OT_HEI not a signal input: $capture" }
    set oldnet [$it getNet]
    if {$oldnet eq "NULL" || [$oldnet getSigType] ne "SIGNAL"} { error "OT_HEI capture not on an ordinary data net: $capture" }
    set dnt 0; catch {set dnt [$oldnet isDoNotTouch]}
    if {[string is true -strict $dnt]} { puts "OT_HEI skip dont_touch (abutted) capture $capture"; incr skipped $n; continue }
    set inst [$it getInst]
    # the capture PIN decides the radius (a macro input pin sits at the macro edge, not at the macro centre)
    set bb [$it getBBox]
    set has_pin [expr {$bb ne "NULL" && $bb ne ""}]
    if {!$has_pin} { set bb [$inst getBBox] }
    }
    set cx [expr {([$bb xMin] + [$bb xMax]) / 2}]; set cy [expr {([$bb yMin] + [$bb yMax]) / 2}]
    set rad [expr {round($radius * $dbu)}]
    if {$guard} { set current [$oldnet getName] }
    set chosen {}
    if {!$again} { set chosen [ot_hei_choose $cx $cy $rad $n] }
    if {!$again && [llength $chosen] < $n && $entry_search && !$isout && $has_pin && [[$inst getMaster] isBlock]} {
      set wire [$oldnet getWire]
      if {$wire ne "NULL"} {
        set box [$inst getBBox]
        set rect [list [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
        set accesses {}
        $itr begin $wire
        while {[$itr getNextPath $path]} {
          while {[$itr getNextShape $ps]} {
            set shape [$ps cget -shape]
            if {[$shape isVia]} continue
            set seg [list [$shape xMin] [$shape yMin] [$shape xMax] [$shape yMax]]
            set point [ot_hei_entry $rect $seg $cx $cy $rad]
            if {$point ne {}} { lappend accesses $point }
          }
        }
        # Never pool sites from different windows for the same chain.
        foreach point [lsort -integer -index 0 [lsort -unique $accesses]] {
          lassign $point distance ax ay
          set retry [ot_hei_choose $ax $ay $rad $n]
          if {[llength $retry] == $n} {
            set chosen $retry
            puts "OT_HEI macro_entry $capture anchor_dbu $ax $ay"
            break
          }
        }
      }
    }
    if {$window && [llength $chosen] < $n && !$isout && $has_pin && [[$inst getMaster] isBlock]} {
      set now [ot_hei_wire_snapshot $oldnet $itr $path $ps]
      if {!$again && $now ne {}} {
        lappend queue [list $capture $n $now]
        continue
      }
      if {$again} {
        # Bound both distances even when the ordinary radius is larger.
        set reach [expr {min($rad,20*$dbu)}]
        set limit [expr {min($reach,8*$dbu)}]
        foreach point [ot_hei_wire_anchors $snapshot $now $cx $cy $reach] {
          lassign $point distance ax ay
          set retry [ot_hei_choose $ax $ay $limit $n]
          if {[ot_hei_window_fits $ax $ay $retry $n $mw $limit]} {
            set chosen $retry
            puts "OT_HEI wire_window $capture anchor_dbu $ax $ay distance $distance"
            break
          }
        }
      }
    }
    # BINCAP 12-25: an end that the cap alone leaves short is REFUSED by name and fails the whole insert (never a partial pad)
    ot_hei_bin_cap_refuse $capture $chosen $n $cx $cy $rad $radius
    # SIGN-S81 12-07: one end without a free site is that end's problem, not the pass's (2818 ends / 4236 pads were lost to one)
    if {[llength $chosen] < $n} { puts "OT_HEI skip no_site capture $capture: [llength $chosen] of $n within $radius um"; incr skipped $n; continue }
    if {[info exists ::ot_hei_order_chain] && $::ot_hei_order_chain && !$isout && $n > 1} {
      set drivers {}
      foreach pin [$oldnet getITerms] {
        if {[[$pin getMTerm] getIoType] eq "OUTPUT"} { lappend drivers [$pin getInst] }
      }
      if {[llength $drivers] != 1 || [llength [$oldnet getBTerms]] || [llength [$oldnet getITerms]] != 2} {
        error "OT_HEI order_chain requires a single internal driver and load on $capture"
      }
      set srcbox [[lindex $drivers 0] getBBox]
      set dstbox [$inst getBBox]
      set start [list [$srcbox xMin] [$srcbox yMin]]
      set finish [list [$dstbox xMin] [$dstbox yMin]]
      set chosen [ot_hei_order_path $start $chosen $finish]
    }
    # Commit occupancy only for a complete chain. A failed plan consumes no sites.
    foreach site $chosen {
      lassign $site px ry
      dict lappend occ $ry [list $px [expr {$px + $mw}]]
    }
    ot_hei_bin_commit $chosen
    if {$guard} { dict set selected $current 1 }
    # remove removable filler under the chosen slots
    foreach s $chosen {
      lassign $s px ry ror
      if {![dict exists $fill $ry]} continue
      foreach f [dict get $fill $ry] {
        lassign $f f0 f1 fname
        # by NAME, never by a kept handle: a destroyed filler's memory can be reused by a new HB4 (proof run lost 4 cells)
        if {$f0 < $px + $mw && $px < $f1 && ![dict exists $gone $fname]} {
          set fi [$blk findInst $fname]
          if {$fi ne "NULL" && [string match FILLER* [$fi getName]] || ($fi ne "NULL" && [[$fi getMaster] getType] eq "CORE_SPACER")} { odb::dbInst_destroy $fi; incr removed }
          dict set gone $fname 1
        }
      }
    }
    set oldn [$oldnet getName]; set k 0; set prev {}
    if {$isout} {
      regsub -all {[^A-Za-z0-9_]} $oport _ safe
      set newnet [odb::dbNet_create $blk hold_out_${safe}_po]
      $newnet setSigType SIGNAL
      set prevnet $oldnet
      foreach s $chosen {
        lassign $s px ry ror
        set name hold_out_${safe}_$k
        if {[$blk findInst $name] ne "NULL"} { error "OT_HEI existing name $name" }
        set ni [odb::dbInst_create $blk $master $name]
        $ni setOrient $ror; $ni setLocation $px $ry; $ni setPlacementStatus PLACED
        foreach mt [$master getMTerms] {
          if {[$mt getSigType] in {POWER GROUND}} {
            set pg [$blk findNet [$mt getName]]
            if {$pg eq "NULL"} { error "OT_HEI missing PG net [$mt getName]" }
            [$ni findITerm [$mt getName]] connect $pg
          }
        }
        if {$special_pg} { ot_hei_mark_supplies $ni $rails }
        [$ni findITerm A] connect $prevnet
        if {$k == [expr {$n - 1}]} {
          [$ni findITerm Y] connect $newnet
        } else {
          set mid [odb::dbNet_create $blk hold_out_${safe}_m$k]; $mid setSigType SIGNAL
          [$ni findITerm Y] connect $mid; set prevnet $mid
        }
        puts $out "$capture\t$k\t$name\t[expr {double($px) / $dbu}]\t[expr {double($ry) / $dbu}]\t$ror"
        lappend allnames $name
        incr k; incr total
      }
      $obt disconnect
      $obt connect $newnet
      incr nruns
      continue
    }
    foreach s $chosen {
      lassign $s px ry ror
      regsub -all {[^A-Za-z0-9_]} $capture _ safe
      set name hold_int_${safe}_$k
      if {[$blk findInst $name] ne "NULL"} { error "OT_HEI existing name $name" }
      set x [expr {double($px) / $dbu}]; set y [expr {double($ry) / $dbu}]
      insert_buffer -buffer_cell HB4xp67_ASAP7_75t_R -load_pins [list $p] -location [list $x $y] -buffer_name $name -net_name ${name}_n
      # the new cell drives the capture pin's net (the name asked for is a hint, as in the QC coll_n pilot)
      set drivers {}
      foreach pt [[$it getNet] getITerms] { if {[[$pt getMTerm] getIoType] eq "OUTPUT"} { lappend drivers [$pt getInst] } }
      if {[llength $drivers] != 1} { error "OT_HEI insert_buffer did not leave one driver on $capture" }
      set ni [lindex $drivers 0]
      if {[[$ni getMaster] getName] ne "HB4xp67_ASAP7_75t_R"} { error "OT_HEI inserted master identity $capture" }
      set name [$ni getName]
      $ni setOrient $ror; $ni setLocation $px $ry; $ni setPlacementStatus PLACED
      foreach mt [[$ni getMaster] getMTerms] {
        if {[$mt getSigType] ni {POWER GROUND}} continue
        set pg [$blk findNet [$mt getName]]
        if {$pg eq "NULL"} { error "OT_HEI missing PG net [$mt getName]" }
        if {[[$ni findITerm [$mt getName]] getNet] eq "NULL"} { [$ni findITerm [$mt getName]] connect $pg }
      }
      if {$special_pg} { ot_hei_mark_supplies $ni $rails }
      puts $out "$capture\t$k\t$name\t$x\t$y\t$ror"
      lappend allnames $name
      incr k; incr total
    }
    incr nruns
  }
  close $out
  if {$guard} { puts "OT_HEI frozen_m2 rejected_sites $rejects" }
  if {$bincap > 0} { puts "OT_HEI bin_cap cap $bincap max_bin_count $binmax" }
  # fail closed: every cell we report must still be in the block, and the census must match the plan
  foreach nm $allnames { if {[$blk findInst $nm] eq "NULL"} { error "OT_HEI inserted cell lost: $nm" } }
  set want 0; foreach row $plan { incr want [lindex $row 1] }
  incr want -$skipped
  set final_inst_count [llength [$blk getInsts]]
  if {$final_inst_count != $initial_inst_count - $removed + $total} {error "OT_HEI instance census mismatch: $initial_inst_count - $removed + $total != $final_inst_count"}
  if {$total != $want} { error "OT_HEI inserted $total HB4 but the plan asks $want" }
  puts "OT_HEI inserted $total HB4 at $nruns capture pins, removed $removed filler cells (radius $radius um)"
  set_dont_use $cells
}
ot_hei_run
