read_db /seed/edited.odb
set b [ord::get_db_block]
set master [[ord::get_db] findMaster BUFx2_ASAP7_75t_R]
if {$master eq "NULL"} {error "missing buffer"}
set frozen {}
foreach i [$b getInsts] {if {[$i getPlacementStatus] eq "PLACED"} {$i setPlacementStatus FIRM; lappend frozen $i}}
set count 0; set holds 0
set f [open /trial/pads.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] dst hold setup depth
 set slash [string last / $dst]
 if {$slash<0} {
  set p [$b findBTerm $dst]
  if {$p eq "NULL" || [$p getIoType] ne "OUTPUT" || [$p getSigType] ne "SIGNAL"} {error "not a data output $dst"}
 } else {
  set iname [string range $dst 0 [expr {$slash-1}]]; set pname [string range $dst [expr {$slash+1}] end]
  set i [$b findInst $iname]
  if {$i eq "NULL"} {set i [$b findInst [string map [list {[} {\[} {]} {\]}] $iname]]}
  if {$i eq "NULL"} {error "no instance $dst"}
  set p [$i findITerm $pname]
  if {$p eq "NULL" || [[$p getMTerm] getIoType] ne "INPUT" || ([[$p getMTerm] getSigType] ne "SIGNAL" && $pname ne "RESETN" && $pname ne "SETN")} {error "not a data input $dst"}
 }
 set n [$p getNet]; if {$n eq "NULL"} {error "undriven $dst"}
 set box [$p getBBox]; set x [$box xMin]; set y [$box yMin]
 for {set j 0} {$j<$depth} {incr j} {
  set name g3_hold_finish_[incr count]
  set cell [odb::dbInst_create $b $master $name]; set out [odb::dbNet_create $b ${name}_out]
  $cell setLocation $x $y; $cell setPlacementStatus PLACED
  [$cell findITerm A] connect $n; [$cell findITerm Y] connect $out
  set n $out
 }
 $p connect $n; incr holds
}
close $f
puts "PAD_TARGETS $holds buffers $count"
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all g3_codesign
ot_pg_require_bound g3_codesign
write_db /trial/padded.odb
