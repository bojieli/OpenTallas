# Only repair unrelated external frame/reset inputs with measured FF hold violations.
set b [ord::get_db_block]
set fh [open /debt]
set count 0
while {[gets $fh ln] >= 0} {
 lassign [split $ln "\t"] start end slack
 if {$start ne "arst_n" && ![regexp {^frame_int_i0\[[0-9]+\]$} $start]} {error "unexpected path $start -> $end"}
 set inst [$b findInst [string range $end 0 end-2]]
 if {$inst eq "NULL"} {set inst [$b findInst [string map [list {[} {\[} {]} {\]}] [string range $end 0 end-2]]]}
 if {$inst eq "NULL"} {error "missing physical endpoint $end index $count"}
 set pin [$inst findITerm D]
 set n [$pin getNet]
 lassign [$inst getLocation] x y
 set stages [expr {$start eq "arst_n" ? 2 : 1}]
 for {set j 0} {$j<$stages} {incr j} {
  set cell [odb::dbInst_create $b [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R] codex_outer_hold_${count}_$j]
  set new [odb::dbNet_create $b codex_outer_hold_out_${count}_$j]
  $pin disconnect
  $pin connect $new
  if {[$cell findITerm A] eq "NULL" || [$cell findITerm Y] eq "NULL"} {error "buffer terminals [lmap t [$cell getITerms] {[$t getMTerm] getName}]"}
  [$cell findITerm A] connect $n
  [$cell findITerm Y] connect $new
  foreach supply {VDD VSS} {[$cell findITerm $supply] connect [$b findNet $supply]}
  $cell setLocation [expr {$x+500*($j+1)}] $y
  $cell setPlacementStatus PLACED
  set n $new
 }
 incr count
}
close $fh
puts "OUTER_ECO $count endpoints"
