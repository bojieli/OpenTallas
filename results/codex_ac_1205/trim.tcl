read_db /work/neg.odb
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
set f [open /work/neg-ff.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=0} continue
 set dp [term $ep]
 if {$dp eq "NULL"} {error "unresolved residual $ep"}
 set inst [odb::dbInst_create $b [$db findMaster HB4xp67_ASAP7_75t_R] ac_res_$n]
 set q [odb::dbNet_create $b ac_resq_$n]
 [$inst findITerm A] connect [$dp getNet]
 [$inst findITerm Y] connect $q
 $dp disconnect
 $dp connect $q
 $inst setLocation {*}[[$dp getInst] getLocation]
 $inst setPlacementStatus PLACED
 incr n
}
puts "AC_RES $n"

set f [open /work/neg-tt.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=-35 || ![string match u_head3_e0/u_kt__gf_in* $ep]} continue
 set launch [[term $sp] getInst]
 set ck [$launch findITerm CLK]
 set leaf [$ck getNet]
 set trunk ""
 foreach it [$leaf getITerms] {if {[$it isOutputSignal]} {set trunk [[[$it getInst] findITerm A] getNet];break}}
 if {$trunk eq ""} {error "no leaf driver for $sp"}
 puts "AC_EARLY $sp [$leaf getName] -> [$trunk getName]"
 $ck disconnect
 $ck connect $trunk
}
detailed_placement
check_placement
write_db /work/trim.odb
