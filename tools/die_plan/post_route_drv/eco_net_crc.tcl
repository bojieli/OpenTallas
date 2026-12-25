# STAGE2-FREEZE 12-17: one line per non-special net of a database: name TAB crc32 of its raw wire opcode/data stream (wire-type bits
# included) TAB op count TAB type set.  Two databases' outputs diffed = the nets an ECO changed (evidence for eco_freeze_unrelated.tcl).
# Env: FZ_ODB (database), FZ_OUT (tsv).  Read-only: it never writes the database.
source [file join [file dirname [info script]] eco_freeze_unrelated.tcl]
read_db $::env(FZ_ODB)
set fh [open $::env(FZ_OUT) w]
foreach n [[ord::get_db_block] getNets] {
  if {[$n isSpecial]} continue
  set w [$n getWire]
  if {$w eq "NULL" || $w eq ""} { puts $fh "[$n getName]\tNOWIRE"; continue }
  lassign [ot_fz_scan $n] raw types its
  puts $fh "[$n getName]\t[ot_fz_crc $raw]\t[llength $raw]\t[lsort -unique $types]"
}
close $fh
exit
