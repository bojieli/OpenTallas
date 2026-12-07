# Replace only the M6+ shapes of each verified as-routed child, retaining
# the signed lower obstruction and terminal geometry.
set file [open /work/input/hg.upper.tsv]
set master NULL
set layer NULL
set removed 0
set added 0
while {[gets $file line] >= 0} {
  lassign $line name layerName x0 y0 x1 y1
  set key $name,$layerName
  if {$x0 eq "RESET"} {
    set master [$db findMaster $name]
    set layer [[$db getTech] findLayer $layerName]
    if {$master eq "NULL" || $layer eq "NULL" || $layerName ni {M6 M7 M8}} { error "Invalid master/layer $key" }
    foreach obs [$master getObstructions] {
      if {[$obs getTechLayer] eq $layer} {
        odb::dbBox_destroy $obs
        incr removed
      }
    }
    set activeKey $key
  } else {
    if {![info exists activeKey] || $key ne $activeKey} { error "Missing layer reset $key" }
    odb::dbBox_create $master $layer $x0 $y0 $x1 $y1
    incr added
  }
}
close $file
puts "PAIRABS re-hardened upper layers removed=$removed derived_geometry=$added"
