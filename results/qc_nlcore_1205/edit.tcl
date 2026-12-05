# QC-NLCORE targeted wire edit of the shorted macro-pin access of clknet_leaf_3_ck_de: trial variants, judged by drt::check_drc -box
source /scr/clk_freeze.tcl
read_db /db/6_final.odb
set blk [ord::get_db_block]
set net [$blk findNet clknet_leaf_3_ck_de]
set ops0 [ot_clk_wire_ops $net]
proc setop {ops i x y} { lset ops $i [list addPoint $x $y]; return $ops }
proc encode {net ops} {
  set nw [odb::dbWire_create [$net getBlock]]
  set enc [odb::dbWireEncoder]; $enc begin $nw
  set props {}
  foreach a $ops { if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2] } else { $enc {*}$a } }
  $enc end
  set w [$net getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w }
  $nw attach $net
}
proc variant {v ops0} {
  set o $ops0
  if {$v eq "orig"} { return $o }
  if {$v eq "A"} {
    # direct: VIA56 on the M5 pin at track 1065.360, M6 straight to the trunk; the M6 stub, M7 detour, both VIA67 and patch removed
    set r {}
    set i -1
    foreach a $o {
      incr i
      if {$i in {9 10 11 12 13 14 36 37 38 39 40 41 48 49 50}} continue
      if {$i == 16} { set a {addPoint 79260 1065360} }
      if {$i == 34} { set a {addPoint 79260 1065360} }
      if {$i >= [llength $o] || [lindex $a 0] eq "wireProperty"} continue
      lappend r $a
    }
    return $r
  }
  if {[string index $v 0] eq "C"} {
    # variant A with the whole M6 trunk (and the VIA56 at both ends) at y
    set y [string range $v 1 end]; set r {}; set i -1
    foreach a $o {
      incr i
      if {$i in {9 10 11 12 13 14 36 37 38 39 40 41 48 49 50} || [lindex $a 0] eq "wireProperty"} continue
      if {$i in {16 34}} { set a [list addPoint 79260 $y] }
      if {$i in {8 17 31}} { set a [list addPoint 142524 $y] }
      lappend r $a
    }
    return $r
  }
  # B<y>: same topology, the pin-side VIA56 / M6 stub / lower VIA67 / patch moved up to y
  set y [string range $v 1 end]
  foreach {i x} {10 79248 11 79260 13 79248 34 79260 37 79248 49 79260} { set o [setop $o $i $x $y] }
  return [lsearch -all -inline -not -index 0 $o wireProperty]
}
set box {78000 1064800 143000 1065800}
foreach v {C1065352 C1065344 C1065336 C1065320} {
  if {[catch {encode $net [variant $v $ops0]} e]} { puts "QCNL VARIANT $v ENCODE_ERR $e"; continue }
  write_db /out/edit_$v.odb
  continue
  set t ""; if {[file exists /out/box_$v.rpt]} { set fh [open /out/box_$v.rpt]; set t [read $fh]; close $fh }
  set n [regexp -all {violation type:} $t]
  set mine [regexp -all {clknet_leaf_3_ck_de} $t]
  puts "QCNL VARIANT $v box_markers $n naming_net $mine"
  write_db /out/edit_$v.odb
}
