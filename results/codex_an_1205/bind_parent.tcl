set ckpt parent/seed/5_1_grt.odb
set replacement parent/new/codex_nl_5680a6cb.lef
read_db $ckpt
set db [ord::get_db]
set before [$db getLibs]
read_lef -library $replacement
set added {}
foreach lib [$db getLibs] {if {$lib ni $before} {lappend added $lib}}
if {[llength $added] != 1} {error "replacement LEF failed to add a unique dbLib: $added"}
set new [[lindex $added 0] findMaster qfd_tile_nl_a0c]
if {$new eq "NULL"} {error "missing new NL master"}
proc pins {i} {
 set ret {}
 foreach t [$i getITerms] {
  set n [$t getNet]
  lappend ret [list [[$t getMTerm] getName] [expr {$n eq "NULL" ? "" : [$n getName]}]]
 }
 return [lsort $ret]
}
set instances {}
foreach inst [[ord::get_db_block] getInsts] {
 set old [$inst getMaster]
 if {[$old getName] ne "qfd_tile_nl_a0c"} {continue}
 if {[$new getWidth] != [$old getWidth] || [$new getHeight] != [$old getHeight]} {error "outline changed"}
 set expected [pins $inst]
 $inst swapMaster $new
 if {[$inst getMaster] ne $new || [pins $inst] ne $expected} {error "rebind terminal mapping [$inst getName]"}
 lappend instances [$inst getName]
}
if {![llength $instances]} {error "no NL instances"}
puts "AN_REBOUND [lsort $instances]"
write_db parent/rebound.odb
