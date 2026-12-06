set blk [ord::get_db_block]
set libcell [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$libcell eq "NULL"} {error "Missing HB4 hold buffer"}
set file [open /work/codex_y_ends.txt]
set names {}
foreach i [$blk getInsts] {
  set key [string map [list [format %c 92] ""] [$i getName]]
  if {[dict exists $names $key]} {error "Ambiguous normalized instance $key"}
  dict set names $key $i
}
set serial 0
set nout 0
set nreg 0
while {[gets $file name]>=0} {
  if {$name eq ""} continue
  set bt [$blk findBTerm $name]
  if {$bt ne "NULL"} {
    if {[$bt getIoType] ne "OUTPUT"} {error "Unexpected non-output $name"}
    set old [$bt getNet]
    set keep [$old getITerms]
    set drivers {}
    foreach t $keep {if {[$t isOutputSignal]} {lappend drivers $t}}
    if {[llength $drivers]!=1 || [llength [$old getBTerms]]!=1} {error "Unexpected drivers or aliases $name"}
    set loc [[[lindex $drivers 0] getInst] getLocation]
    incr nout
  } else {
    set split [string last / $name]
    set key [string range $name 0 [expr {$split-1}]]
    set inst [expr {[dict exists $names $key] ? [dict get $names $key] : "NULL"}]
    if {$inst eq "NULL"} {error "Missing endpoint instance $name"}
    set mt [string range $name [expr {$split+1}] end]
    if {$mt ne "D" || ![[$inst getMaster] isSequential]} {error "Unexpected data endpoint $name"}
    set end [$inst findITerm $mt]
    set old [$end getNet]
    set loc [$inst getLocation]
    incr nreg
  }
  if {$old eq "NULL" || [$old getSigType] ne "SIGNAL"} {error "Bad net $name"}
  set stem codex_y_hold_$serial
  set buf [odb::dbInst_create $blk $libcell $stem]
  set inner [odb::dbNet_create $blk ${stem}_wire]
  if {$buf eq "NULL" || $inner eq "NULL"} {error "Duplicate hold pad $stem"}
  if {$bt ne "NULL"} {
    foreach t $keep {$t disconnect; $t connect $inner}
    [$buf findITerm A] connect $inner
    [$buf findITerm Y] connect $old
    if {[$bt getNet] ne $old} {error "Lost output port $name"}
  } else {
    $end disconnect
    $end connect $inner
    [$buf findITerm A] connect $old
    [$buf findITerm Y] connect $inner
  }
  $buf setLocation {*}$loc
  $buf setPlacementStatus PLACED
  $buf setDoNotTouch 1
  incr serial
}
close $file
global_connect
detailed_placement
check_placement -verbose
puts "CODEX_Y physical HB4 endpoint pads: $nout outputs $nreg sequential data endpoints $serial total"
