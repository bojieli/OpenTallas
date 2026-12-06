proc cland_fstart_repower {manifest} {
  set blk [ord::get_db_block]
  set db [ord::get_db]
  set fp [open $manifest r]
  set rows [split [string trim [read $fp]] "\n"]
  close $fp
  set ops {}
  foreach row $rows {
    lassign [split $row "\t"] name old new
    set i [$blk findInst $name]
    if {$i eq "NULL" || [[$i getMaster] getName] ni [list $old $new]} {error "Unexpected fstart instance or master: $name ($old -> $new)"}
    set m [$db findMaster $new]
    if {$m eq "NULL" || [[$i getMaster] getHeight] != [$m getHeight]} {error "Incompatible fstart master $new"}
    lappend ops [list $i $m]
  }
  set n 0; set grown {}
  foreach op $ops {
    lassign $op i m
    if {[$m getWidth] > [[$i getMaster] getWidth]} {lappend grown [$i getName]}
    if {[$i getMaster] ne $m && ![$i swapMaster $m]} {error "swap failed [$i getName]"}
    incr n
  }
  puts "CLAND_FALL_REPOWER total=$n grown=[llength $grown] names=$grown"
  return $grown
}
