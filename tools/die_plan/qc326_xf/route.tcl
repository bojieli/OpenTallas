source /dp/clk_freeze.tcl
proc via_shape {v} {
 set q {}
 foreach box [$v getBoxes] {
  lappend q [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
 }
 return [lsort $q]
}
proc plain {net} {
 set result {}
 foreach op [ot_clk_wire_ops $net] {
  lassign $op kind h
  switch $kind {
   newPath {
    if {[llength $op]!=3} {error "NDR"}
    if {![string is integer -strict $h]} {lset op 1 [$h getName]}
    lset op 2 ROUTED
   }
   newPathExt {lset op 3 ROUTED}
   addVia - addTechVia {set op [list $kind [$h getName] [via_shape $h]]}
   addITerm {
    set i [$h getInst]
    set name [$i getName]
    set op [list $kind $name [[$h getMTerm] getName] [[$i getMaster] getName] [$i getLocation] [$i getOrient]]
   }
   addPoint - addRect {}
   default {error "unknown $op"}
  }
  lappend result $op
 }
 return $result
}
set f [open /out/touched.txt]
set k 0
read_db /out/placed.odb
set b [ord::get_db_block]
set tech [ord::get_db_tech]
set stream [open /out/ops.txt]
while {[gets $f name]>=0} {
 gets $stream line
 lassign $line check ops
 if {$name ne $check} {error "bad order"}
 set net [$b findNet $name]
 set w [$net getWire]
 foreach guide [$net getGuides] {odb::dbGuide_destroy $guide}
 if {$w ne "NULL"} {odb::dbWire_destroy $w}
 set nw [odb::dbWire_create $b]
 set enc [odb::dbWireEncoder]
 $enc begin $nw
 foreach op $ops {
  lassign $op kind h pin
  switch $kind {
   newPath {if {![string is integer -strict $h]} {lset op 1 [$tech findLayer $h]}}
   addTechVia {set op [list $kind [$tech findVia $h]]}
   addVia {set op [list $kind [$b findVia $h]]}
   addITerm {
    set it [[$b findInst $h] findITerm $pin]
    if {[[$it getNet] getName] ne $name} {error "wrong net $h $pin"}
    set op [list $kind $it]
   }
  }
  if {[lindex $op 1] eq "NULL"} {error "unknown operand $kind $h"}
  $enc {*}$op
 }
 $enc end
 $nw attach $net
 if {[plain $net] ne $ops} {error "failed to replay $name"}
 incr k
}
close $stream
close $f
puts "REPLAY $k"

source logic.tcl
report_logic final

if {$k!=4} {error "wire census"}
if {![design_is_routed]} {error "full design remains unrouted"}
set f [open final_terms.tsv w]
set listfile [open touched.txt]
while {[gets $listfile name]>=0} {
 set net [$b findNet $name]
 set wire [$net getWire]
 if {$wire eq "NULL" || [$wire length]==0} {error "empty wire $name"}
 foreach t [$net getITerms] {
  set i [$t getInst]
  puts $f [join [list $name [$i getName] [[$i getMaster] getName] [[$t getMTerm] getName] {*}[$i getLocation] [$i getOrient] {*}[$t getAvgXY]] "\t"]
 }
}
close $listfile
close $f
write_db /out/6_final.odb
puts FULL_ROUTES_OK
