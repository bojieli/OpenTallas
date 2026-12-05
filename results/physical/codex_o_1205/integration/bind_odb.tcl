read_lef /work/macros/ot_s81_bfwing__t1.lef
set b [ord::get_db_block]
set wing [[ord::get_db] findMaster ot_s81_bfwing__t1]
if {$wing eq "NULL"} {error "no armC master"}
foreach {side x orient} {e 656640 MY w 8640 R0} {
 set root [format {u_bound.u_u_e13%s.u_view} $side]
 set w [odb::dbInst_create $b $wing $root]
 set c [$b findInst "$root.u_c"]
 set a [$b findInst "$root.u_ha"]
 set d [$b findInst "$root.u_hb"]
 if {"NULL" in [list $c $a $d]} {error "missing seed children"}
 set n 0
 foreach wt [$w getITerms] {
  set pin [[$wt getMTerm] getName]
  set src $c
  switch $pin {
   clk - clk_t1 - clk_c2 {set key clk}
   clk_c0 {set src $a; set key clk}
   clk_c1 {set src $d; set key clk}
   arst_n {set key rst_n_pin}
   default {set key $pin}
  }
  set old [$src findITerm $key]
  if {$old eq "NULL" && [regexp {^([a-z0-9_]+)\[0\]$} $key -> scalar]} {set old [$src findITerm $scalar]}
  if {$old eq "NULL"} {error "unmapped $pin via $key"}
  set net [$old getNet]
  if {$net eq "NULL"} {error "unconnected $pin"}
  $wt connect $net
  incr n
 }
 puts "BOUND $root $n pins"
 set protected {}
 foreach child [list $c $a $d] {
  foreach term [$child getITerms] {
   set n [$term getNet]
   if {$n ne "NULL" && [$n isDoNotTouch]} {lappend protected $n; $n setDoNotTouch 0}
  }
  $child setDoNotTouch 0
  odb::dbInst_destroy $child
 }
 foreach n $protected {$n setDoNotTouch 1}
 $w setOrient $orient
 $w setLocation $x 950400
 $w setPlacementStatus FIRM
}
write_db /out/wing_parent.odb
