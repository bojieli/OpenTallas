read_db /work/trim.odb
set b [ord::get_db_block]
proc signature {i} {
 set s {}
 foreach it [$i getITerms] {
  set n [$it getNet]
  lappend s [list [[$it getMTerm] getName] [expr {$n eq "NULL" ? "NULL" : [$n getName]}]]
 }
 return [list [lsort $s] [$i getLocation] [$i getOrient] [$i getPlacementStatus]]
}
foreach suffix {e0 e2 e6} {
 set name kv3_head_eighth_$suffix
 read_lef -library /work/ac_$suffix.lef
 set lib [[ord::get_db] findLib ac_$suffix]
 set new [$lib findMaster $name]
 foreach i [$b getInsts] {
  if {[[$i getMaster] getName] ne $name} continue
  set old [signature $i]
  if {![$i swapMaster $new] || $old ne [signature $i]} {error "macro rebind [$i getName]"}
  puts "AC_REBIND [$i getName] [llength [lindex $old 0]] pins"
 }
}
source /work/pg_connect.tcl
ot_pg_connect_all post_rebind
ot_pg_require_bound post_rebind
write_db /work/aperture.odb
