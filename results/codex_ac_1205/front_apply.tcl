read_db /work/align.odb
set b [ord::get_db_block]
set db [ord::get_db]
proc driver {net} {
 set out {}
 foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend out $t}}
 if {[llength $out]!=1} {error "expected single driver [$net getName]"}
 return [lindex $out 0]
}
proc clock_root {net} {
 set visited {}
 set polarity 0
 while {1} {
  if {[dict exists $visited $net]} {error "cyclic clock net"}
  dict set visited $net 1
  set ports [$net getBTerms]
  if {[llength $ports]} {return [list [[lindex $ports 0] getName] $polarity]}
  set buf [[driver $net] getInst]
  set typ [[$buf getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $typ]} {return [list [$net getName] $polarity]}
  if {[string match INV* $typ]} {set polarity [expr {!$polarity}]}
  set net [[$buf findITerm A] getNet]
 }
}
proc pincell {name} {
 global b
 set j [string last / $name]
 set i [$b findInst [string range $name 0 [expr {$j-1}]]]
 if {$i eq "NULL"} {error "no cell for $name"}
 return [$i findITerm [string range $name [expr {$j+1}] end]]
}
proc create {id master x y} {
 global b db
 set i [odb::dbInst_create $b [$db findMaster $master] ac_frontstage_$id]
 $i setLocation $x $y
 $i setPlacementStatus PLACED
 return $i
}
proc wire {i pin} {
 global b
 set n [odb::dbNet_create $b "[$i getName]_out"]
 [$i findITerm $pin] connect $n
 return $n
}
set leaves {}
foreach leaf [$b getNets] {
 if {![string match clknet_leaf_* [$leaf getName]]} continue
 set drv [[driver $leaf] getInst]
 set trunk [[$drv findITerm A] getNet]
 set td [[driver $trunk] getInst]
 lassign [$td getLocation] x y
 dict set leaves [clock_root $leaf] $trunk [list $x $y]
}
set used {}
set counts {}
set groups {}
set n 0
set ng 0
set endpoints 0
set f [open /work/front_cut.tsv]
while {[gets $f line]>=0} {
 lassign [split $line "\t"] name expected x y ep fan
 set dp [pincell $name]
 set original [$dp getNet]
 if {[$original getName] ne $expected} {error "changed net $name"}
 set cap [[pincell $ep] getInst]
 set origclk [[$cap findITerm CLK] getNet]
 set root [clock_root $origclk]
 if {![dict exists $leaves $root]} {error "no CTS subtree for $ep $root"}
 set bucket [list $root [expr {$x/20000}] [expr {$y/38000}]]
 dict incr counts $bucket
 set group [list $bucket [expr {([dict get $counts $bucket]-1)/12}]]
 if {![dict exists $groups $group]} {
  set best 100000000
  dict for {tr loc} [dict get $leaves $root] {
   lassign $loc tx ty
   set cost [expr {abs($x-$tx)+abs($y-$ty)+3000*([dict exists $used $tr]?[dict get $used $tr]:0)}]
   if {$cost<$best} {set parent $tr;set best $cost}
  }
  dict incr used $parent
  set leaf [create c[incr ng] BUFx24_ASAP7_75t_R $x $y]
  [$leaf findITerm A] connect $parent
  set q [wire $leaf Y]
  $q setSigType CLOCK
  dict set groups $group $q
 }
 set ff [create f[incr n] DFFHQNx1_ASAP7_75t_R $x $y]
 [$ff findITerm CLK] connect [dict get $groups $group]
 [$ff findITerm D] connect $original
 set inv [create i$n INVx5_ASAP7_75t_R $x $y]
 [$inv findITerm A] connect [wire $ff QN]
 set out [wire $inv Y]
 $dp disconnect
 $dp connect $out
 incr endpoints $fan
}
close $f
puts "AC_FRONT_STAGES regs=$n clock_groups=$ng sink_paths=$endpoints"
detailed_placement
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all frontstage
ot_pg_require_bound frontstage
write_db /work/frontstage.odb
