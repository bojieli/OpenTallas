# Source as PRE_DETAIL_ROUTE_TCL on a private copy of an already routed ODB.
# Use the router's own final marker report for this exact seed.
proc marker_records {report} {
  set fh [open $report r]
  set rows {}
  set names {}
  try {
    foreach line [split [read $fh] "\n"] {
      if {[regexp {^violation type:} $line]} {
        set names {}
      } elseif {[regexp {^\s*srcs: (.*)} $line -> srcs]} {
        set names [regexp -all -inline {net:[^[:space:]]+} $srcs]
      } elseif {[regexp {bbox = \(([0-9.]+), ([0-9.]+)\) - \(([0-9.]+), ([0-9.]+)\) on Layer (\S+)} $line -> x1 y1 x2 y2 layer]} {
        lappend rows [list $names $layer [list $x1 $y1 $x2 $y2]]
      }
    }
  } finally {close $fh}
  return $rows
}
proc repair_markers {report} {
  set block [ord::get_db_block]
  set tech [ord::get_db_tech]
  set scale [$block getDbUnitsPerMicron]
  set rip {}
  set rows [marker_records $report]
  if {![llength $rows]} {error "No marker geometry in $report"}
  foreach row $rows {
    lassign $row names layer box
    # A cut-spacing marker can be moved by blocking its upper metal.
    if {[regexp {^V([0-9]+)$} $layer -> idx]} {set layer M[expr {$idx+1}]}
    set db_layer [$tech findLayer $layer]
    if {$db_layer eq "NULL"} {error "Unknown layer $layer"}
    set coords {}
    foreach x $box {lappend coords [expr {round($x*$scale)}]}
    odb::dbObstruction_create $block $db_layer {*}$coords
    set matched 0
    foreach token $names {
      set raw [string range $token 4 end]
      foreach name [list $raw [string map [list "\\" ""] $raw]] {
        set net [$block findNet $name]
        if {$net ne "NULL"} break
      }
      if {$net eq "NULL" || [$net getSigType] in {POWER GROUND}} continue
      set wire [$net getWire]
      if {$wire eq "NULL"} continue
      if {![llength [$net getGuides]]} {error "Missing retained guides on $name"}
      dict set rip $wire $name
      set matched 1
      break
    }
    puts "marker repair layer=$layer box=$box matched_routed_net=$matched"
  }
  if {![dict size $rip]} {error "No guided signal or clock wire found at markers"}
  dict for {wire name} $rip {
    puts "marker repair reroutes $name"
    odb::dbWire_destroy $wire
  }
}
if {[info exists ::env(CODEXT_MARKERS)]} {repair_markers $::env(CODEXT_MARKERS)}
