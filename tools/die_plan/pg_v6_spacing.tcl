# Supply vias with V6 cuts at 34 nm (the PDK tech LEF's table) re-spaced to 46 nm (DRM and deck: 45 nm).  Same cuts, same
# M6 height (bottom enclosure 29 -> 11 nm for 4 rows), no signal wiring touched.  lane DRC-FIX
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
    if {$cols > 1 && [$p getXCutSpacing] < $least} { error "OT_PG_V6 [$via getName]: $cols columns [$p getXCutSpacing] dbu apart; only rows are handled" }
    if {$rows < 2 || [$p getYCutSpacing] >= $least} continue
    set h [$p getYCutSize]
    set grow [expr {($rows - 1) * ($want - [$p getYCutSpacing])}]
    set bottom [expr {[$p getYBottomEnclosure] - $grow / 2}]
    if {$bottom < $floor} { error "OT_PG_V6 [$via getName]: $rows rows do not fit at 46 nm (M6 enclosure would be $bottom dbu)" }
    $p setYCutSpacing $want
    $p setYBottomEnclosure $bottom
    $via setViaParams $p
    incr n
    puts "OT_PG_V6 [$via getName]: $rows rows at 46 nm, M6 enclosure $bottom dbu"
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
