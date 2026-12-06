set f [open /work/tt_setup_repair.tcl];set script [read $f];close $f
set entry [string first {# r268 (FABLE-FIX-HEAD-TYPES} $script]
eval [string range $script 0 [expr {$entry-1}]]
set b [ord::get_db_block];set db [ord::get_db];set u [expr {double([$b getDbUnitsPerMicron])}]
proc safe_driver {net} {
 set ds {};foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend ds $t}}
 if {[llength $ds]!=1 || [llength [$net getBTerms]] || [$net isSpecial] || [$net getSigType] ne "SIGNAL"} {error "ambiguous data net [$net getName]"}
 return [lindex $ds 0]
}
proc signature {net} {
 set parity 0;set seen {}
 while {1} {
  if {[dict exists $seen $net]} {error "data loop"};dict set seen $net 1
  set driver [safe_driver $net];set i [$driver getInst];set m [[$i getMaster] getName]
  if {![regexp {^((BUF|INV)x|HB[1-4]x)} $m]} {return [list [$i getName] [[$driver getMTerm] getName] $parity]}
  if {[string match {INV*} $m]} {set parity [expr {!$parity}]}
  set n [$i findITerm A];if {$n eq "NULL"} {error "missing unary A"}
  set net [$n getNet]
 }
}
set nand [$b findInst _146504_];set reduction [$b findInst _146506_];set su8 [$b findInst u_bound.u_u_suvm_u_su8]
if {![string match NAND3x* [[$nand getMaster] getName]] || ![string match OR5x* [[$reduction getMaster] getName]] || ![[$su8 getMaster] isBlock]} {error "unexpected original cone"}
set c [$nand findITerm C];set a [$nand findITerm A];set y [$nand findITerm Y];set old [$c getNet]
set rd [[$su8 findITerm rd_v] getNet];set busy [[$su8 findITerm red_busy] getNet]
set snand [signature $old];set srd [signature $rd]
if {[lrange $snand 0 1] ne [lrange $srd 0 1] || [lindex $snand 2]==[lindex $srd 2] || ![string match {*u_u_red.rd_v*} [lindex $srd 0]]} {error "cv $snand, rv $srd are not complements"}
set or_nand NULL;set or_core NULL;set or_keep NULL
set trace {}
foreach t [$reduction getITerms] {
 if {![$t isInputSignal]} continue
 set sig [signature [$t getNet]]
 dict set trace [[$t getMTerm] getName] $sig
 if {$sig eq [list [$nand getName] Y 0]} {set or_nand $t} elseif {$sig eq [list u_bound.u_u_red.u_core busy 0]} {set or_core $t} else {set or_keep $t}
}
puts "CL19_NATIVE_OR5 inputs $trace"
if {$or_nand eq "NULL" || $or_core eq "NULL" || $or_keep eq "NULL"} {error "cannot identify equivalent NAND, macro busy and preserved OR5 terms"}

foreach n [list [$y getNet] [[$reduction findITerm Y] getNet]] {
 # Every signal branch from this expression must terminate at just SU8.red_busy through unary cells joining the two selected gates.
 if {[llength [$n getITerms]]!=2} {error "other consumer on [$n getName]"}
}
proc unique_path {first last} {
 set net $first;set seen {}
 while {1} {
  if {[dict exists $seen $net] || [llength [$net getBTerms]]} {error "unexpected branch"};dict set seen $net 1
  set loads {};foreach t [$net getITerms] {if {[$t isInputSignal]} {lappend loads $t}}
  if {[llength $loads]!=1} {error "extra consumer of [$net getName]"}
  set t [lindex $loads 0];if {$t eq $last} return
  set i [$t getInst];if {![regexp {^((INV|BUF)x|HB[1-4]x)} [[$i getMaster] getName]]} {error "foreign logic at [$i getName]"}
  set net [[$i findITerm Y] getNet]
 }
}
unique_path [$y getNet] $or_nand
unique_path [[$reduction findITerm Y] getNet] [$su8 findITerm red_busy]
if {[signature $busy] ne [list [$reduction getName] Y 0]} {error "busy polarity mismatch"}
set last [[safe_driver $busy] getInst]
if {![string match BUFx* [[$last getMaster] getName]] || [$last isDoNotTouch] || [$last getPlacementStatus] ne "PLACED"} {error "busy last stage not an editable buffer"}
set in [[$last findITerm A] getNet]
set master NULL
foreach name {OR2x6_ASAP7_75t_SL OR2x4_ASAP7_75t_SL OR2x2_ASAP7_75t_SL} {
 set master [$db findMaster $name];if {$master ne "NULL"} break
}
if {$master eq "NULL"} {error "no equivalent OR master"}
set cell [odb::dbInst_create $b $master cl19_busy_local_or]
# The two functional inputs are incident on the same macro face.
set xy [[$su8 findITerm red_busy] getBBox]
set mx [[$su8 getBBox] xMin]
$cell setOrient [$last getOrient]
$cell setLocation [expr {int($mx-($u*3)-[$master getWidth])}] [expr {int(([$xy yMin]+[$xy yMax])/2.0)}]
$cell setPlacementStatus PLACED
set lastName [$last getName]
set snapshot {}
foreach t [$last getITerms] {
 if {[[$t getMTerm] getSigType] in {POWER GROUND}} {dict set snapshot [[$t getMTerm] getName] [$t getNet]}
}
foreach t [$cell getITerms] {
 set m [$t getMTerm]
 if {[$m getSigType] in {POWER GROUND}} {
  set pg [dict get $snapshot [$m getName]];if {$pg eq "NULL"} {error "unbound PG"};$t connect $pg
 }
}
$c disconnect; $c connect [$a getNet]
odb::dbInst_destroy $last
[$cell findITerm A] connect $in
[$cell findITerm B] connect $rd
[$cell findITerm Y] connect $busy
if {[[$cell findITerm Y] getNet] ne [[$su8 findITerm red_busy] getNet] || [[$cell findITerm B] getNet] ne [[$su8 findITerm rd_v] getNet] || [$c getNet] ne [$a getNet]} {error "incomplete rewrite"}
puts "CL19_LOCAL_OR source=$snand local=$srd old_tail=$lastName new=[$master getName] local_OR(B=rd_v,A=east_terms) NAND_C=A"
source /work/rd_branch.tcl
source /work/native_core_busy.tcl
detailed_placement -use_diamond_legalizer -max_displacement {1500 1800}
check_placement
ot_tt_est
ot_tt_wns or3
write_db /work/or3.odb
source /work/tt_path_dump.tcl
ot_tt_path_dump /work/or3.tsv 100
