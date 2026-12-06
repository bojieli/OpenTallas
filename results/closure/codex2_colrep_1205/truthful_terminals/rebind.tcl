# Replace only two LEF views in an isolated in-memory copy of the loaded column.
proc qualify_port_bindings {inst} {
 set answer {}
 foreach term [$inst getITerms] {
  set net [$term getNet]
  if {$net ne "NULL"} {set net [$net getName]}
  lappend answer [list [[$term getMTerm] getName] $net]
 }
 return [lsort $answer]
}
proc apply_truthful_pins {dir} {
 set db [ord::get_db];set block [ord::get_db_block]
 foreach name {dsfd_bf_front_roots ot_s81_sstn_base566} {
  set old [$db findMaster $name]
  if {$old eq "NULL"} {error "missing original $name"}
  set matches {}
  foreach inst [$block getInsts] {
   if {[$inst getMaster] eq $old} {lappend matches $inst}
  }
  if {![llength $matches]} {error "zero instances of $name"}
  read_lef -library $dir/exact_$name.lef
  set new [[$db findLib exact_$name] findMaster $name]
  if {$new eq "NULL" || $old eq $new} {error "new master not found $name"}
  foreach inst $matches {
   set ports [qualify_port_bindings $inst];set loc [$inst getLocation];set orient [$inst getOrient]
   if {![$inst swapMaster $new]} {error "swapMaster $name"}
   if {$ports ne [qualify_port_bindings $inst] || $loc ne [$inst getLocation] || $orient ne [$inst getOrient]} {error "instance connectivity or transform changed"}
  }
  odb::dbMaster_destroy $old
  if {[$db findMaster $name] ne $new} {error "ambiguous master after replacement $name"}
  puts "REBIND_SIGNED $name [llength $matches]"
 }
}
