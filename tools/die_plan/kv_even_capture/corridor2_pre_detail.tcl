set ea_block [ord::get_db_block]
proc ea_sig {i} {
 set pins {}
 foreach it [$i getITerms] {
  set n [$it getNet]
  lappend pins [list [[$it getMTerm] getName] [expr {$n eq "NULL" ? "NULL" : [$n getName]}]]
 }
 return [list [lsort $pins] [$i getLocation] [$i getOrient] [$i getPlacementStatus]]
}
set ea_bound 0
foreach tag {e0 e2 e6} {
 set lib [[ord::get_db] findLib corr2_$tag]
 if {$lib eq "NULL"} {
  read_lef -library /work/macros/corr2_$tag.lef
  set lib [[ord::get_db] findLib corr2_$tag]
 }
 if {$lib eq "NULL"} {error "lib corr2_$tag missing"}
 set name kv3_head_eighth_$tag
 set nm [$lib findMaster $name]
 foreach i [$ea_block getInsts] {
  if {[[$i getMaster] getName] ne $name} continue
  set before [ea_sig $i]
  if {[$i getMaster] ne $nm && ![$i swapMaster $nm]} {error "macro rebind failed: [$i getName]"}
  if {$before ne [ea_sig $i]} {error "macro pin or placement drift: [$i getName]"}
  incr ea_bound
 }
}
if {$ea_bound != 4} {error "expected four macro instances, rebound $ea_bound"}
puts "EA2_CORRIDOR2_REBIND instances=$ea_bound"
set block [ord::get_db_block]
set retired 0
foreach net [$block getNets] {
    if {[$net isSpecial] || [$net getSigType] in {POWER GROUND} || [$net getWire] ne "NULL"} continue
    if {[llength [$net getITerms]] + [llength [$net getBTerms]] != 1} continue
    foreach guide [$net getGuides] {
        odb::dbGuide_destroy $guide
        incr retired
    }
}
puts "Removed $retired obsolete guides from unwired single-terminal nets"
source /work/pg_connect.tcl
ot_pg_connect_all pre_detail
ot_pg_require_bound pre_detail
