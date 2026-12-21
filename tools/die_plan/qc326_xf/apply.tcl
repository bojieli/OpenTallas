read_db /parent/6_final.odb
set b [ord::get_db_block]
if {[$b getName] ne "qfd_qc_coll_core_part" || ![design_is_routed]} {error "bad base"}
set f [open erase.counts]
while {[gets $f row]>=0} {
 lassign $row n count
 set net [$b findNet $n]
 if {$net eq "NULL" || [llength [$net getITerms]]!=$count || [llength [$net getBTerms]] || [$net getWire] eq "NULL"} {error "unexpected net $n"}
 foreach t [$net getITerms] {$t disconnect}
 odb::dbNet_destroy $net
}
close $f
set f [open erase.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] n m x y u v o
 set i [$b findInst $n]
 if {$i eq "NULL" || [[$i getMaster] getName] ne $m || [$i getLocation] ne [list $x $y] || [$i getOrient] ne $o} {error "old $n"}
 foreach t [$i getITerms] {
  if {[$t getNet] ne "NULL" && [[$t getNet] getName] ni {VDD VSS}} {error "active old $n"}
 }
 odb::dbInst_destroy $i
}
close $f
set f [open install.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] n m x y u v o
 set mast [[ord::get_db] findMaster $m]
 if {$mast eq "NULL" || [$mast getWidth]!=$u-$x || [$mast getHeight]!=$v-$y} {error "dimensions $n"}
 set i [odb::dbInst_create $b $mast $n]
 $i setOrient $o
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 foreach rail {VDD VSS} {
  set t [$i findITerm $rail]
  $t connect [$b findNet $rail]
  if {[[$t getNet] getName] ne $rail} {error "rail $n"}
 }
}
close $f
set f [open touched.txt]
while {[gets $f n]>=0} {
 if {[$b findNet $n] ne "NULL"} {error "net exists $n"}
 odb::dbNet_create $b $n
}
close $f
set f [open conns.tsv];set fp [open terminals.tsv w]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] n k m p
 set i [$b findInst $k]
 if {$i eq "NULL" || [[$i getMaster] getName] ne $m} {error "logic $k"}
 set pin [$i findITerm $p]
 if {$pin eq "NULL" || [$pin getNet] ne "NULL"} {error "stale terminal $k $p"}
 $pin connect [$b findNet $n]
 puts $fp [join [list $n $k $m $p {*}[$i getLocation] [$i getOrient] {*}[$pin getAvgXY]] "\t"]
}
close $f
close $fp
source logic.tcl
report_logic candidate
write_db /out/placed.odb
check_placement -verbose
puts XF_PLACEMENT_OK
