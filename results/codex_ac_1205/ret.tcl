read_db /work/aperture.odb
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
set done {}
set portlaunch {}
set f [open /work/cu-grt-ff.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=18} continue
 set dp [term $ep]
 set lp [term $sp]
 if {$dp eq "NULL"} {
  if {$lp ne "NULL" && [string match a_bt_o* $sp]} {
   set i [$lp getInst]
   dict set portlaunch [$i getName] $i
  }
  continue
 }
 set ci [$dp getInst]
 if {[[$ci getMaster] isBlock] || [[$dp getMTerm] getName] ne "D"} continue
 if {$lp eq "NULL" || ![[[$lp getInst] getMaster] isBlock]} continue
 if {[dict exists $done $dp]} continue
 dict set done $dp 1
 set ck [$ci findITerm CLK]
 if {$ck eq "NULL"} {error "missing capture CLK for $ep"}
 set i [odb::dbInst_create $b [$db findMaster DFFLQx4_ASAP7_75t_R] ac_ret_$n]
 set q [odb::dbNet_create $b ac_retq_$n]
 [$i findITerm D] connect [$dp getNet]
 [$i findITerm CLK] connect [$ck getNet]
 [$i findITerm Q] connect $q
 $dp disconnect
 $dp connect $q
 $i setLocation {*}[$ci getLocation]
 $i setPlacementStatus PLACED
 incr n
}
puts "AC_NEG $n"

detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all before_grt
ot_pg_require_bound before_grt
write_db /work/ret.odb
