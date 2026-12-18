# STAGE2-FREEZE 12-17: real-odb scenarios (in-memory database, no routing) for eco_freeze_unrelated.tcl, run by test_eco_freeze_unrelated_odb.py.
# Env: FZ_DP (tools/die_plan), SC = happy | release.  Prints "ODB-OK sc" when every assertion holds, "ODB-FAIL ..." lines otherwise.
# Net mix: ROUTED, NOSHIELD-only, {ROUTED NOSHIELD FIXED} (review of PR 179, F1: thaw lost such a net), glob-looking names (F2), wireless.
source $::env(FZ_DP)/clk_freeze.tcl
source $::env(FZ_DP)/post_route_drv/eco_freeze_unrelated.tcl
set sc $::env(SC)
set db [ord::get_db]
set tech [odb::dbTech_create $db "t"]
foreach {n} {M1 M2} { set l [odb::dbTechLayer_create $tech $n ROUTING]; $l setWidth 100; $l setPitch 200; $l setSpacing 100 }
set lib [odb::dbLib_create $db L $tech ","]
set m [odb::dbMaster_create $lib BUF]
$m setWidth 1000; $m setHeight 1000; $m setType CORE
odb::dbMTerm_create $m A INPUT SIGNAL
odb::dbMTerm_create $m Z OUTPUT SIGNAL
$m setFrozen
if {[catch {odb::dbChip_create $db} chip]} { set chip [odb::dbChip_create $db $tech] }
set blk [odb::dbBlock_create $chip top]
set m1 [$tech findLayer M1]
set insts {}
for {set i 0} {$i < 16} {incr i} { set inst [odb::dbInst_create $blk $m i$i]; $inst setOrigin [expr {$i*2000}] 0; $inst setPlacementStatus PLACED; lappend insts $inst }
proc mk {name from to types} {
  global blk m1 insts
  set net [odb::dbNet_create $blk $name]
  set a [lindex $insts $from]; set b [lindex $insts $to]
  set it1 [$a findITerm Z]; set it2 [$b findITerm A]
  $it1 connect $net; $it2 connect $net
  set w [odb::dbWire_create $net]
  set e [odb::dbWireEncoder]; $e begin $w
  set first 1
  foreach t $types {
    $e newPath $m1 $t; $e addPoint [expr {$from*2000}] 10; $e addPoint [expr {$to*2000}] 10
    if {$first} { $e addITerm $it1; set first 0 }
  }
  $e end
  return $net
}
mk plain 0 1 {ROUTED}
mk "bus\\\[3\\\]" 1 2 {ROUTED}
mk "n1*" 2 3 {ROUTED}
mk n1 3 4 {NOSHIELD}
mk n12 4 5 {ROUTED ROUTED}
mk mixed 5 6 {ROUTED NOSHIELD FIXED}
mk rf 6 7 {ROUTED FIXED}
mk fixedn 7 8 {FIXED}
# a wire with a RULE op (raw opcode 3 follows the path op): the old {0 1 2 3} path-start set counted it as a path
set ndr [odb::dbTechNonDefaultRule_create $tech ndr]
set lrule [odb::dbTechLayerRule_create $ndr $m1]
$lrule setWidth 200
set rnet [odb::dbNet_create $blk rulenet]
set it1 [[lindex $insts 8] findITerm Z]; set it2 [[lindex $insts 9] findITerm A]; $it1 connect $rnet; $it2 connect $rnet
set w [odb::dbWire_create $rnet]; set e [odb::dbWireEncoder]; $e begin $w
$e newPath $m1 ROUTED $lrule; $e addPoint 16000 10; $e addPoint 18000 10; $e addITerm $it1
$e newPath $m1 NOSHIELD; $e addPoint 16000 50; $e addPoint 18000 50
$e end
odb::dbNet_create $blk wireless
proc crcs {} { global blk; set r [dict create]; foreach n [$blk getNets] { if {[$n getWire] ne "NULL"} { dict set r [$n getName] [ot_fz_crc [lindex [ot_fz_scan $n] 0]] } }; return $r }
proc check {ok msg} { if {!$ok} { puts "ODB-FAIL $msg" } }
set c0 [crcs]
if {$sc eq "release"} { set ::env(OT_HEI_FZ_DIRTY) release }
set sel [dict create plain [$blk findNet plain]]
set stale [ot_fz_freeze $sel]
check [expr {$stale eq ""}] "stale $stale"
foreach nm {mixed n1 rf n12} { check [expr {[ot_clk_wire_types [$blk findNet $nm]] eq {64}}] "$nm not frozen" }
# GRT dirties two frozen nets (a glob-looking one, and one whose name is a prefix pattern of others)
foreach nm {"bus\\\[3\\\]" "n1*"} { odb::dbWire_destroy [[$blk findNet $nm] getWire] }
ot_fz_after_grt [pwd]
if {$sc eq "release"} {
  # released nets are routed by the router: give them a (new) wire, as DRT would
  foreach nm {"bus\\\[3\\\]" "n1*"} { check [expr {![info exists ::fz_crc0($nm)]}] "$nm still tracked" }
  check [info exists ::fz_crc0(n1)] "n1 dropped by a glob"
  check [info exists ::fz_crc0(n12)] "n12 dropped by a glob"
}
# the router changes only the selected net
set n [$blk findNet plain]; odb::dbWire_destroy [$n getWire]
set w [odb::dbWire_create $n]; set e [odb::dbWireEncoder]; $e begin $w; $e newPath $m1 ROUTED; $e addPoint 0 20; $e addPoint 2000 20; $e end
set rc [catch ot_fz_thaw msg]
check [expr {$rc == 0}] "thaw failed: $msg"
set c1 [crcs]
array set a0 $c0; array set a1 $c1
foreach nm {n1 n12 mixed rf fixedn rulenet} { check [expr {$a0($nm) eq $a1($nm)}] "$nm differs from the input after thaw" }
if {$sc eq "happy"} { foreach nm {"bus\\\[3\\\]" "n1*"} { check [expr {$a0($nm) eq $a1($nm)}] "$nm differs from the input after thaw" } }
puts "ODB-DONE $sc"
exit
