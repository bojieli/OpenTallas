read_db /seed/5_1_grt.odb
if {[design_is_routed]} {error "expected native global route before detailed routing"}
set b [ord::get_db_block]
set db [ord::get_db]
set mn ot_s81_mu72_lnland_nst
set old [[$b findInst u_bound.u_u_lnl0] getMaster]
help read_lef
read_lef -library /arm/centered_clock_lib.lef
set candidates {}
foreach lib [$db getLibs] {
  set m [$lib findMaster $mn]
  if {$m ne "NULL" && $m ne $old} {lappend candidates $m}
}
if {[llength $candidates]!=1} {error "new master not unique: $candidates"}
set new [lindex $candidates 0]
proc coords {s} {list [$s xMin] [$s yMin] [$s xMax] [$s yMax]}
proc pinmap {i} {
 set d {}
 foreach t [$i getITerms] {
  set net [$t getNet]
  dict set d [[$t getMTerm] getName] [expr {$net eq "NULL" ? "" : [$net getName]}]
 }
 return [lsort -stride 2 -index 0 $d]
}
set shape [lindex [[lindex [[$new findMTerm ck_k] getMPins] 0] getGeometry] 0]
if {[coords $shape] ne {56160 0 56184 480}} {error "new shape mismatch [coords $shape]"}
set used 0
foreach i [$b getInsts] {
 if {[$i getMaster] ne $old} continue
 set before [pinmap $i]
 if {![$i swapMaster $new]} {error "swap failed on [$i getName]"}
 if {[$i getMaster] ne $new || $before ne [pinmap $i]} {error "pin connectivity mismatch on [$i getName]"}
 set ck [$i findITerm ck_k]
 puts "EDITED [$i getName] [coords [$ck getBBox]] net=[[$ck getNet] getName] connected_map=[expr {[llength $before]/2}]"
 incr used
}
if {$used!=2} {error "wrong number of instances: $used"}

if {![grt::have_routes]} {read_guides /seed/route.guide}
if {![grt::have_routes]} {error "source GRT guides absent"}
source /arm/vt_moves.tcl
puts "NATIVE_GRT_WITH_EDITED_MACROS $used"
write_db /out/5_1_grt.odb
