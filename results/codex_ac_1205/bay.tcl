read_db /work/ret.odb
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

set f [open /work/bay.tsv]
set n 0
while {[gets $f row]>=0} {
 lassign [split $row "\t"] name net points
 set dp [term $name]
 if {$dp eq "NULL" || [[$dp getNet] getName] ne $net} {error "net mismatch $name $net"}
 set src [$dp getNet]
 foreach {x y} $points {
  set i [odb::dbInst_create $b [$db findMaster BUFx16f_ASAP7_75t_R] ac_bay_$n]
  set dst [odb::dbNet_create $b ac_bay_link_$n]
  [$i findITerm A] connect $src
  [$i findITerm Y] connect $dst
  $i setLocation $x $y
  $i setPlacementStatus PLACED
  set src $dst
  incr n
 }
 $dp disconnect
 $dp connect $src
}
puts "AC_BAY $n"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all post_bay
ot_pg_require_bound post_bay
write_db /work/bay.odb
