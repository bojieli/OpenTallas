read_db /work/lock.odb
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
set f [open /work/links-ff.tsv]
while {[gets $f row]>=0} {
 lassign [split $row "\t"] slack ep sp
 if {$slack>=12} continue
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
 if {$lp ne "NULL" && ![[[$lp getInst] getMaster] isBlock]} continue
 if {[dict exists $done $dp]} continue
 dict set done $dp 1
 set ck [$ci findITerm CLK]
 if {$ck eq "NULL"} {error "missing capture CLK for $ep"}
 set i [odb::dbInst_create $b [$db findMaster DFFLQx4_ASAP7_75t_R] ac_half_$n]
 set q [odb::dbNet_create $b ac_halfq_$n]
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
set pg {}
dict for {name i} $portlaunch {
 set ck [$i findITerm CLK]
 dict lappend pg [[$ck getNet] getName] $ck
}
dict for {name pins} $pg {
 set old [$b findNet $name]
 set i [odb::dbInst_create $b [$db findMaster BUFx12f_ASAP7_75t_R] ac_out_ckb_$n]
 set ck [odb::dbNet_create $b ac_out_ck_$n]
 $ck setSigType CLOCK
 [$i findITerm A] connect $old
 [$i findITerm Y] connect $ck
 $i setLocation {*}[[[lindex $pins 0] getInst] getLocation]
 $i setPlacementStatus PLACED
 foreach p $pins {$p disconnect; $p connect $ck}
 incr n
}
set groups {}

foreach i [$b getInsts] {
 if {![regexp {^lkf_nk_head3_e[02]_g_front_.*_q_data_in} [$i getName]]} continue
 set ck [$i findITerm CLK]
 if {$ck eq "NULL"} continue
 dict lappend groups [[$ck getNet] getName] $ck
}
set serial 0
set count 0
dict for {name sinks} $groups {
 set net [$b findNet $name]
 # Each subgroup gets its own final clock driver, preserving the original CTS fanout bound.
 for {set j 0} {$j<[llength $sinks]} {incr j 16} {
  incr serial
  set group [lrange $sinks $j [expr {$j+15}]]
  lassign [[[lindex $group 0] getInst] getLocation] x y
  set src $net
  set idx 0
  foreach master {HB4xp67_ASAP7_75t_R HB4xp67_ASAP7_75t_R BUFx12f_ASAP7_75t_R} {
   incr idx
   set i [odb::dbInst_create $b [$db findMaster $master] ac_bank_${serial}_$idx]
   $i setLocation $x $y
   $i setPlacementStatus PLACED
   set dst [odb::dbNet_create $b ac_clock_${serial}_$idx]
   $dst setSigType CLOCK
   foreach p [$i getITerms] {
    switch -- [$p getIoType] {INPUT {$p connect $src} OUTPUT {$p connect $dst}}
   }
   set src $dst
  }
  foreach ck $group {$ck disconnect; $ck connect $src; incr count}
 }
}
puts "AC_BRANCH groups=$serial sinks=$count"
detailed_placement
check_placement
write_db /work/neg.odb
