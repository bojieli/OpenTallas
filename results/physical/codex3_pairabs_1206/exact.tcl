# Replace only the OBS layers supplied by the verified same-PIN LEF.
# Keep routing tracks, every terminal, PG geometry, and layer access intact.
set file [open /work/input/$family.exact.tsv]
set shapes [dict create]
while {[gets $file line] >= 0} {
  lassign $line name layer x0 y0 x1 y1
  dict lappend shapes $name,$layer [list $x0 $y0 $x1 $y1]
}
close $file
dict for {key rects} $shapes {
  lassign [split $key ,] name layerName
  set master [$db findMaster $name]
  set layer [[$db getTech] findLayer $layerName]
  if {$master eq "NULL" || $layer eq "NULL"} { error "Unknown master/layer $key" }
  set deleted 0
  foreach obs [$master getObstructions] {
    if {[$obs getTechLayer] eq $layer} {
      odb::dbBox_destroy $obs
      incr deleted
    }
  }
  if {$deleted != 1} { error "Expected one blanket on $key, got $deleted" }
  foreach r $rects { odb::dbBox_create $master $layer {*}$r }
  puts "PAIRABS exact OBS $key replaced=$deleted new=[llength $rects]"
}
