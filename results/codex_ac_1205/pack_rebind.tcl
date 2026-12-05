set ac_block [ord::get_db_block]
proc ac_pack_signature {i} {
 set pins {}
 foreach it [$i getITerms] {
  set n [$it getNet]
  lappend pins [list [[$it getMTerm] getName] [expr {$n eq "NULL" ? "NULL" : [$n getName]}]]
 }
 return [list [lsort $pins] [$i getLocation] [$i getOrient] [$i getPlacementStatus]]
}
set ac_bound 0
foreach tag {e0 e2 e6} {
 read_lef -library /work/ac_pack_$tag.lef
 set lib [[ord::get_db] findLib ac_pack_$tag]
 set name kv3_head_eighth_$tag
 set nm [$lib findMaster $name]
 foreach i [$ac_block getInsts] {
  if {[[$i getMaster] getName] ne $name} continue
  set before [ac_pack_signature $i]
  if {![$i swapMaster $nm] || $before ne [ac_pack_signature $i]} {error "macro pin or placement drift: [$i getName]"}
  incr ac_bound
 }
}
if {$ac_bound!=4} {error "expected four signed macro instances"}
puts "AC_CANONICAL_PACK same_connectivity_and_location=$ac_bound"
