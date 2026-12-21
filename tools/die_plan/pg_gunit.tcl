# Optional post-pdngen pass for the D3 Gunit parent. This is invoked only
# before signal routing and only when explicitly requested for that kit.
proc ot_bf_inputs {out macros} {
  set master NULL
  foreach i $macros {
    set m [$i getMaster]
    if {[$m getName] ne "dsdv_gunit_l1f_bf"} continue
    if {[$i getOrient] ne "R0" || [$m getWidth] != 432000 || [$m getHeight] != 216000 ||
        ($master ne "NULL" && $master ne $m)} {error "unsupported BF master or orientation"}
    set master $m
    puts $out "BF [$i getName] [join [$i getOrigin]]"
  }
  if {$master eq "NULL"} {error "no Gunit BF instances"}
  foreach ob [[ord::get_db_block] getObstructions] {
    if {[[[$ob getBBox] getTechLayer] getName] in {M6 V5 V6}} {error "unreviewed parent routing obstruction"}
  }
  foreach ob [$master getObstructions] {
    set layer [[$ob getTechLayer] getName]
    switch -- $layer {
      M6 {set tag OBS}
      V5 {set tag CUT}
      V6 - M7 {error "unexpected upper obstruction"}
      default {continue}
    }
    puts $out "$tag [$ob xMin] [$ob yMin] [$ob xMax] [$ob yMax]"
  }
  ot_pg_mr_dump $out $macros 1
}

proc ot_bf_plan {dir macros mode} {
  set f [file tempfile path]
  try {
    ot_bf_inputs $f $macros
    close $f
    set f ""
    return [exec python3 -I [file join $dir pg_gunit.py] $mode < $path]
  } finally {
    if {$f ne ""} {catch {close $f}}
    file delete $path
  }
}

proc ot_bf_via {tech name expected} {
  set v [$tech findVia $name]
  if {$v eq "NULL"} {error "missing $name"}
  set boxes {}
  foreach box [$v getBoxes] {
    lappend boxes [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
  }
  if {[lsort $boxes] ne $expected} {error "unexpected $name geometry"}
  return $v
}

proc ot_bf_jog {dir} {
  set macros [ot_pg_mr_macros]
  set b [ord::get_db_block]
  if {[llength $macros] != 22 || [$b getDbUnitsPerMicron] != 1000} {
    error "OT_GUNIT_BF_PG needs the D3 Gunit layout"
  }
  set tech [ord::get_db_tech]
  set ly [$tech findLayer M6]
  set v5 [ot_bf_via $tech VIA56 {{M5 -12 -27 12 27} {M6 -23 -16 23 16} {V5 -12 -16 12 16}}]
  set v6 [ot_bf_via $tech VIA67 {{M6 -27 -16 27 16} {M7 -16 -27 16 27} {V6 -16 -16 16 16}}]
  set rows [split [ot_bf_plan $dir $macros plan] "\n"]
  set jobs [lrange $rows 0 end-1]
  if {[lindex $rows end] ne "END [llength $jobs]"} {error "incomplete BF jog plan"}
  foreach row $jobs {
    lassign $row n x y sx a z
    if {[llength $row] != 6 || $n ni {VDD VSS} ||
        $x%48 != 24 || $y%64 != 32 || $sx%64 != 32 ||
        $a != min($x-23,$sx-27) || $z != max($x+23,$sx+27)} {error "invalid BF jog plan"}
  }
  foreach row $jobs {
    lassign $row n x y sx a z
    if {![info exists sw($n)]} {set sw($n) [odb::dbSWire_create [$b findNet $n] ROUTED]}
    odb::dbSBox_create $sw($n) $ly $a [expr {$y-16}] $z [expr {$y+16}] STRIPE
    odb::dbSBox_create $sw($n) $v5 $x $y STRIPE
    odb::dbSBox_create $sw($n) $v6 $sx $y STRIPE
  }
  if {[ot_bf_plan $dir $macros verify] ne "VERIFIED 784"} {error "missing BF verification"}
  puts "OT_GUNIT_BF_PG jogs=[llength $jobs] direct=784"
}
