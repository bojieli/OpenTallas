# Supply vias with V6 cuts at 34 nm (the PDK tech LEF's table) re-spaced to 46 nm (DRM and deck: 45 nm).  Same M6 height
# (bottom enclosure 29 -> 11 nm for 4 rows of a 288 nm box; a row or column is dropped where they do not fit), no signal wiring touched.  lane DRC-FIX
#   flow:      source after pdngen (or before detail route); the loaded block is edited.
#   routed db: PGV6_IN=in.odb PGV6_OUT=new.odb openroad -no_init -exit pg_v6_spacing.tcl   (writes a new file only)
proc ot_pg_v6_spacing {} {
  set block [ord::get_db_block]
  set dbu [$block getDbUnitsPerMicron]
  set want [expr {$dbu * 46 / 1000}]
  set least [expr {$dbu * 45 / 1000}]
  set floor [expr {$dbu * 11 / 1000}]
  set n 0
  foreach via [$block getVias] {
    if {![$via hasParams]} continue
    set p [$via getViaParams]
    if {[[$p getCutLayer] getName] ne "V6"} continue
    set rows [$p getNumCutRows]
    set cols [$p getNumCutCols]
    set thin_x [expr {$cols > 1 && [$p getXCutSpacing] < $least}]
    set thin_y [expr {$rows > 1 && [$p getYCutSpacing] < $least}]
    if {!$thin_x && !$thin_y} continue
    set keepc $cols
    if {$thin_x} {
      # fewer columns in the same two metal boxes, so neither enclosure shrinks
      set w [$p getXCutSize]
      set span [expr {$cols * $w + ($cols - 1) * [$p getXCutSpacing]}]
      set keepc [expr {max(1, ($span - $w) / ($w + $want) + 1)}]
      set grow [expr {($span - ($keepc * $w + ($keepc - 1) * $want)) / 2}]
      $p setXBottomEnclosure [expr {[$p getXBottomEnclosure] + $grow}]
      $p setXTopEnclosure [expr {[$p getXTopEnclosure] + $grow}]
      $p setNumCutCols $keepc
      if {$keepc > 1} { $p setXCutSpacing $want }
    }
    set keep $rows
    set bottom [$p getYBottomEnclosure]
    if {$thin_y} {
      set h [$p getYCutSize]
      # cuts + spacing before; a via whose M6 box cannot hold that many rows at 46 nm loses a row (same box, fewer cuts)
      set span [expr {$rows * $h + ($rows - 1) * [$p getYCutSpacing]}]
      while {1} {
        set bottom [expr {[$p getYBottomEnclosure] + ($span - ($keep * $h + ($keep - 1) * $want)) / 2}]
        if {$bottom >= $floor || $keep == 1} break
        incr keep -1
      }
      if {$bottom < $floor} { error "OT_PG_V6 [$via getName]: not one row fits (M6 enclosure would be $bottom dbu)" }
      if {$keep != $rows} { $p setNumCutRows $keep }
      $p setYCutSpacing $want
      $p setYBottomEnclosure $bottom
    }
    $via setViaParams $p
    incr n
    puts "OT_PG_V6 [$via getName]: $rows x $cols cuts -> $keep x $keepc at 46 nm, M6 enclosure $bottom dbu"
  }
  puts "OT_PG_V6 vias changed: $n"
  return $n
}
if {[info exists ::env(PGV6_IN)]} {
  read_db $::env(PGV6_IN)
  ot_pg_v6_spacing
  write_db $::env(PGV6_OUT)
} else {
  ot_pg_v6_spacing
}
