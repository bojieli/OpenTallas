read_db /work/base.odb
set b [ord::get_db_block]
set db [ord::get_db]
set regs {}
foreach i [$b getInsts] {dict set regs [string map {\\ {}} [$i getName]] $i}
proc term {name} {
 global regs
 set ix [string last / $name]
 if {$ix < 0} {return NULL}
 set inst [string range $name 0 [expr {$ix-1}]]
 if {![dict exists $regs $inst]} {return NULL}
 set i [dict get $regs $inst]
 return [$i findITerm [string range $name [expr {$ix+1}] end]]
}
set n 0
set f [open /work/links-ff.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=8 || ![string match u_head3_e*/* $ep]} continue
 set dp [term $ep]
 set lp [term $sp]
 if {$dp eq "NULL" || $lp eq "NULL"} continue
 set li [$lp getInst]
 set ck [$li findITerm CLK]
 if {$ck eq "NULL" || ![string match DFFH* [[$li getMaster] getName]]} continue
 set l [odb::dbInst_create $b [$db findMaster DLLx2_ASAP7_75t_R] ac_lk_$n]
 set q [odb::dbNet_create $b ac_lq_$n]
 [$l findITerm D] connect [$dp getNet]
 [$l findITerm CLK] connect [$ck getNet]
 [$l findITerm Q] connect $q
 $dp disconnect
 $dp connect $q
 lassign [$li getLocation] x y
 $l setLocation $x $y
 $l setPlacementStatus PLACED
 incr n
}
puts "AC_LOCK inserted=$n"
if {$n==0} {error "empty macro endpoint set"}
detailed_placement
check_placement
write_db /work/lock.odb
