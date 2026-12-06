read_db $::env(SEED)
set blk [ord::get_db_block]
set tech [ord::get_db_tech]
set clk [$blk findNet clk_c6]
set w [$clk getWire]
if {$w != "NULL"} {odb::dbWire_destroy $w}
set wire [odb::dbWire_create $clk]
set e [odb::dbWireEncoder]
$e begin $wire
$e newPath [$tech findLayer M7] FIXED
$e addPoint 540512 101720
$e addBTerm [$blk findBTerm clk_c6]
$e addPoint 540512 101088
set j [$e addTechVia [$tech findVia VIA67]]
$e newPath $j FIXED
$e addPoint 541608 101088
set j [$e addTechVia [$tech findVia VIA56]]
$e newPath $j FIXED
$e addRect -60 -28 60 80
$e addPoint 541608 101160
$e addITerm [[$blk findInst u_bound.u_u_t8] findITerm ck]
$e end
set changes 0
foreach n {VDD VSS} {
 foreach sw [[$blk findNet $n] getSWires] {
  foreach b [$sw getWires] {
   if {![$b isVia] && [[$b getTechLayer] getName] eq "M6" && [$b xMax]==738672 && [$b yMax]==347712 && [$b xMin]==427344} {
    odb::dbSBox_create $sw [$b getTechLayer] [$b xMin] [$b yMin] 738624 [$b yMax] [$b getWireShapeType]
    odb::dbSBox_destroy $b
    incr changes
   } elseif {[$b isVia] && [$b getBlockVia] != "NULL" && [[$b getBlockVia] getName] eq "via6_7_288_288_4_1_322_66" && [$b getViaXY] eq "738528 347568"} {
    set via [$blk findVia via6_7_185_288_4_2_66_66]
    odb::dbSBox_create $sw $via 738528 347568 [$b getWireShapeType]
    odb::dbSBox_destroy $b
    incr changes
   }
  }
 }
}
puts "PG_EDITS $changes"
if {$changes != 2} {error "unexpected PG edit count $changes"}
set m [[$blk findInst u_bound.u_u_s13] getMaster]
set term [$m findMTerm {clk[0]}]
set corrected 0
foreach mp [$term getMPins] {
 foreach g [$mp getGeometry] {
  if {[$g xMin]==4464 && [$g yMin]==29365 && [$g xMax]==15960 && [$g yMax]==30899} {
   # Preserve the second MPin object's references while restricting it to the actual BTerm.
   odb::dbBox_create $mp [$tech findLayer M5] 15108 30000 15156 30480
   odb::dbBox_destroy $g
   incr corrected
  }
 }
}
if {$corrected != 1} {error "expected one extra clk port"}
set net [$blk findNet clk_c5]
set prev [$net getWire]
if {$prev != "NULL"} {odb::dbWire_destroy $prev}
set wire [odb::dbWire_create $net]
$e begin $wire
$e newPath [$tech findLayer M7] FIXED
$e addPoint 555808 42920
$e addBTerm [$blk findBTerm clk_c5]
$e addPoint 555808 42784
set j [$e addTechVia [$tech findVia VIA67]]
$e newPath $j FIXED
$e addPoint 553848 42784
set j [$e addTechVia [$tech findVia VIA56]]
$e newPath $j FIXED
$e addPoint 553848 43040
set j [$e addTechVia [$tech findVia VIA56]]
$e newPath $j FIXED
$e addPoint 539400 43040
set j [$e addTechVia [$tech findVia VIA56]]
$e newPath $j FIXED
$e addITerm [[$blk findInst u_bound.u_u_s13] findITerm {clk[0]}]
$e end
source /work/cut_obs.tcl
write_db $::env(DEST)
