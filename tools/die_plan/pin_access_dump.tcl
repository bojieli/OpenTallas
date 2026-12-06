# pin_access_dump.tcl (PIN-ACCESS lane 12-06): geometry of every block-instance / port pin and of the fixed shapes around it, for pin_access_check.py.
# Pre-route static check: the router (FlexPA) accepts a block / port pin only through an access point = a via up to the next layer, or a planar stub.  DRT-1231 "Pin X does not
# have access point" and the DRT-0255 top-layer aborts are decided by the pin geometry against fixed metal (PG stripes, obstructions, other pins) and the track grid.
# Usage (OpenROAD):  DB=in.odb OUT=pins.tsv [PAC_MIN_LEVEL=4] [PAC_MAX_PINS=0] openroad -no_init -exit pin_access_dump.tcl
# OUT rows (TAB separated, um*1000 = dbu units as stored):
#   D  dbu  xmin ymin xmax ymax                      die area
#   L  name level direction(H|V) pitch offset width spacing top(0|1)   routing layers (width/spacing from the tech layer: min width, min spacing)
#   T  layer H|V origin pitch count                   track grid (H = tracks are horizontal lines: y = origin + k * pitch)
#   X  cutlayer vianame  layer x0 y0 x1 y1  [layer x0 y0 x1 y1 ...]   default via boxes at the origin (cut / bottom enclosure / top enclosure)
#   P  I|B name net sigtype layer x0 y0 x1 y1 inst_x0 inst_y0 inst_x1 inst_y1   one pin shape (block-instance iterm / BTerm); inst bbox = die for a BTerm
#   S  PG|OBS|PIN layer x0 y0 x1 y1 net              fixed metal (PG special wire, block obstruction, other pin shape) on routing level >= PAC_MIN_LEVEL-1
proc pad_env {k d} { if {[info exists ::env($k)] && $::env($k) ne ""} { return $::env($k) }; return $d }
proc pad_xf {orient bx0 by0 bx1 by1 W H x0 y0 x1 y1} {
  # master-local rect -> placed rect for an instance whose placed bbox is (bx0 by0 bx1 by1), master size W x H
  switch -- $orient {
    R0   { return [list [expr {$bx0+$x0}] [expr {$by0+$y0}] [expr {$bx0+$x1}] [expr {$by0+$y1}]] }
    MY   { return [list [expr {$bx0+$W-$x1}] [expr {$by0+$y0}] [expr {$bx0+$W-$x0}] [expr {$by0+$y1}]] }
    MX   { return [list [expr {$bx0+$x0}] [expr {$by0+$H-$y1}] [expr {$bx0+$x1}] [expr {$by0+$H-$y0}]] }
    R180 { return [list [expr {$bx0+$W-$x1}] [expr {$by0+$H-$y1}] [expr {$bx0+$W-$x0}] [expr {$by0+$H-$y0}]] }
    default { return {} }
  }
}
proc pad_run {} {
  set blk [ord::get_db_block]; set tech [ord::get_db_tech]; set dbu [$tech getDbUnitsPerMicron]
  set minl [pad_env PAC_MIN_LEVEL 4]; set maxp [pad_env PAC_MAX_PINS 0]
  set f [open [pad_env OUT pins.tsv] w]
  set die [$blk getDieArea]
  puts $f "D\t$dbu\t[$die xMin]\t[$die yMin]\t[$die xMax]\t[$die yMax]"
  set toplv 0
  foreach l [$tech getLayers] { if {[$l getType] eq "ROUTING"} { set lv [$l getRoutingLevel]; if {$lv > $toplv} { set toplv $lv } } }
  # the router's top routing layer is the highest layer that has tracks
  set tracked {}
  foreach tg [$blk getTrackGrids] { dict set tracked [[$tg getTechLayer] getName] 1 }
  set top 0
  foreach l [$tech getLayers] { if {[$l getType] eq "ROUTING" && [dict exists $tracked [$l getName]]} { if {[$l getRoutingLevel] > $top} { set top [$l getRoutingLevel] } } }
  foreach l [$tech getLayers] {
    if {[$l getType] ne "ROUTING"} continue
    set lv [$l getRoutingLevel]
    puts $f "L\t[$l getName]\t$lv\t[expr {[$l getDirection] eq "HORIZONTAL" ? "H" : "V"}]\t[$l getPitch]\t[$l getOffset]\t[$l getWidth]\t[$l getSpacing]\t[expr {$lv == $top}]"
  }
  foreach tg [$blk getTrackGrids] {
    set ln [[$tg getTechLayer] getName]
    foreach {dir getter} {V getGridX H getGridY} {
      set pts [$tg $getter]
      if {![llength $pts]} continue
      puts $f "T\t$ln\t$dir\t[lindex $pts 0]\t[expr {[llength $pts] > 1 ? [lindex $pts 1] - [lindex $pts 0] : 0}]\t[llength $pts]"
    }
  }
  foreach v [$tech getVias] {
    set bx {}; set cut ""
    foreach b [$v getBoxes] { set L [$b getTechLayer]; lappend bx [$L getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]; if {[$L getType] eq "CUT"} { set cut [$L getName] } }
    if {[$v isDefault] && $cut ne ""} { puts $f "X\t$cut\t[$v getName]\t[join $bx \t]" }
  }
  # fixed metal: PG special wires (routing level >= minl-1 .. top)
  foreach net [$blk getNets] {
    if {![$net isSpecial]} continue
    set st [$net getSigType]; if {$st ne "POWER" && $st ne "GROUND"} continue
    foreach sw [$net getSWires] { foreach sb [$sw getWires] {
      if {[$sb isVia]} continue
      set L [$sb getTechLayer]; if {$L eq "NULL" || [$L getType] ne "ROUTING"} continue
      if {[$L getRoutingLevel] < $minl - 1} continue
      puts $f "S\tPG\t[$L getName]\t[$sb xMin]\t[$sb yMin]\t[$sb xMax]\t[$sb yMax]\t[$net getName]"
    } }
  }
  # block instances: pins and obstructions
  set np 0; set skipped 0; set shown 0
  foreach inst [$blk getInsts] {
    set m [$inst getMaster]
    if {![$m isBlock]} continue
    set ib [$inst getBBox]; set bx0 [$ib xMin]; set by0 [$ib yMin]; set bx1 [$ib xMax]; set by1 [$ib yMax]
    set W [$m getWidth]; set H [$m getHeight]; set o [$inst getOrient]; set iname [$inst getName]
    foreach ob [$m getObstructions] {
      set L [$ob getTechLayer]; if {$L eq "NULL" || [$L getType] ne "ROUTING" || [$L getRoutingLevel] < $minl - 1} continue
      set r [pad_xf $o $bx0 $by0 $bx1 $by1 $W $H [$ob xMin] [$ob yMin] [$ob xMax] [$ob yMax]]
      if {$r eq ""} { incr skipped; continue }
      puts $f "S\tOBS\t[$L getName]\t[join $r \t]\t$iname"
    }
    foreach it [$inst getITerms] {
      set mt [$it getMTerm]; set sg [$mt getSigType]
      if {$sg ne "SIGNAL" && $sg ne "CLOCK"} continue
      set net [$it getNet]; set nn [expr {$net eq "NULL" ? "" : [$net getName]}]
      foreach mp [$mt getMPins] { foreach g [$mp getGeometry] {
        set L [$g getTechLayer]; if {$L eq "NULL" || [$L getType] ne "ROUTING" || [$L getRoutingLevel] < $minl - 1} continue
        set r [pad_xf $o $bx0 $by0 $bx1 $by1 $W $H [$g xMin] [$g yMin] [$g xMax] [$g yMax]]
        if {$r eq ""} { incr skipped; continue }
        if {$nn eq ""} { continue }
        if {[$L getRoutingLevel] >= $minl} {
          puts $f "P\tI\t$iname/[$mt getName]\t$nn\t$sg\t[$L getName]\t[join $r \t]\t$bx0\t$by0\t$bx1\t$by1"
          incr np
        }
        puts $f "S\tPIN\t[$L getName]\t[join $r \t]\t$nn"
      } }
    }
    if {$maxp > 0 && $np >= $maxp} break
  }
  foreach bt [$blk getBTerms] {
    set net [$bt getNet]; set nn [expr {$net eq "NULL" ? "" : [$net getName]}]
    foreach bp [$bt getBPins] { foreach bb [$bp getBoxes] {
      set L [$bb getTechLayer]; if {$L eq "NULL" || [$L getRoutingLevel] < $minl} continue
      puts $f "P\tB\t[$bt getName]\t$nn\t[$bt getSigType]\t[$L getName]\t[$bb xMin]\t[$bb yMin]\t[$bb xMax]\t[$bb yMax]\t[$die xMin]\t[$die yMin]\t[$die xMax]\t[$die yMax]"
      incr np
    } }
  }
  close $f
  puts "PIN_ACCESS_DUMP pins $np skipped_orient $skipped top_level $top out [pad_env OUT pins.tsv]"
}
read_db $::env(DB)
if {[catch {pad_run} e]} { puts "PAD_ERR $e\n$::errorInfo"; exit 1 }
