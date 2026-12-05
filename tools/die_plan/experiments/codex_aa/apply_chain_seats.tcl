# Replay on the padded 833 ps GRT checkpoint with incremental routing active.
set aa_block [ord::get_db_block]
set aa_seats [open [file join [file dirname [info script]] chain_seats.tsv] r]
gets $aa_seats aa_header
if {$aa_header ne "instance\told_x\told_y\told_orient\tnew_x\tnew_y\tnew_orient"} {
  error "Unexpected station seating table header"
}
set aa_moves {}
while {[gets $aa_seats aa_line] >= 0} {
  lassign [split $aa_line "\t"] name ox oy oo nx ny no
  set cell [$aa_block findInst $name]
  if {$cell eq "NULL" || [$cell getLocation] ne [list $ox $oy] || [$cell getOrient] ne $oo} {
    error "Station input checkpoint disagrees at $name"
  }
  if {[dict exists $aa_moves $name]} {error "Repeated station instance $name"}
  dict set aa_moves $name [list $cell $nx $ny $no]
}
close $aa_seats
if {[dict size $aa_moves] != 2532} {error "Expected all 2532 station chain cells"}
dict for {name move} $aa_moves {
  lassign $move cell x y orient
  $cell setOrient $orient
  $cell setLocation $x $y
}
check_placement -verbose
puts "CODEX_AA chain placement verified"
