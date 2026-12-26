# ff_tap_reserve.tcl (KV-PV 12-26): gen_phys puts this text into the kit's face_flops.tcl when OT_FF_TAP_RESERVE=1; otherwise the kit is unchanged.
# ff_put_near does not see well-tap / end-cap cells, so a relay or station register asked at a tap cell was seated on it (kv3_pv_v3 on an
# older floorplan: 186 of the row's 5,435 seats) and the legaliser had to release it.  The boxes are reserved as "land" rects: the
# nearest-site search goes round them; an exact packed plan bank (ff_hits_plan) is judged as before.
set ff_tap_n 0
foreach ff_tap_i [[ord::get_db_block] getInsts] {
  if {![string match "TAPCELL*" [[$ff_tap_i getMaster] getName]] || [$ff_tap_i getPlacementStatus] in {NONE UNPLACED}} continue
  set ff_tap_b [$ff_tap_i getBBox]
  ff_reserve_land [$ff_tap_b xMin] [$ff_tap_b yMin] [expr {[$ff_tap_b xMax] - [$ff_tap_b xMin]}] [expr {[$ff_tap_b yMax] - [$ff_tap_b yMin]}]
  incr ff_tap_n
}
puts "OT_FF_TAP_RESERVE $ff_tap_n tap cells reserved before the FIRM placers"
