# Must run on the t13 parent seed, before the router initializes its design.
set blk [ord::get_db_block]; set db [ord::get_db]
set inst [$blk findInst u_bound.u_core.u_dec.u_chn]
set old [$inst getMaster]; set name [$old getName]
if {$name ne "ot_s81_kp4_dchn"} {error "unexpected macro master $name"}
proc pin_nets {inst} {
 set state {}
 foreach it [$inst getITerms] {
  set n [$it getNet]
  dict set state [[$it getMTerm] getName] [list [$it getId] [expr {$n eq "NULL" ? "-" : [$n getName]}]]
 }
 return $state
}
set before [pin_nets $inst]; set placement [list [$inst getLocation] [$inst getOrient] [$inst getPlacementStatus]]
set oldn [llength [$old getObstructions]]
set other 0
foreach i [$blk getInsts] {
 if {$i ne $inst && [$i getMaster] eq $old} {incr other}
}
if {$other} {error "another instance uses the original master"}
read_lef -library /d/dchn_reown.lef
set lib [$db findLib dchn_reown]
if {$lib eq "NULL"} {error "new library missing"}
set new [$lib findMaster $name]
if {$new eq "NULL" || $new eq $old} {error "failed to instantiate a separately qualified corrected master"}
puts "OBS_COUNTS $oldn [llength [$new getObstructions]]"
if {[llength [$new getObstructions]] != $oldn-4} {error "unexpected obstruction count change"}
set swapped [$inst swapMaster $new]
if {[$inst getMaster] ne $new} {error "native swap failed ($swapped)"}
set after [pin_nets $inst]
dict for {k v} $before {
 if {![dict exists $after $k] || [dict get $after $k] ne $v} {error "pin identity or net changed at $k"}
}
if {[dict size $before] != [dict size $after] || $placement ne [list [$inst getLocation] [$inst getOrient] [$inst getPlacementStatus]]} {error "instance state changed"}
# Drop only the now-unused metadata; duplicate master names could shadow the corrected view in exporters.
odb::dbMaster_destroy $old
if {[$db findMaster $name] ne $new} {error "corrected master lookup failed"}
puts "PIN_REASSIGN_OK pin_count [dict size $before] location $placement"
