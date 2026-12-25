# one case of test_ot_overlap_fix.py in a tiny OpenROAD db.  env: OVF_CASE, OVF_HELPER (the helper under test, a path relative to the cwd), OVF_FAILDB;
# optional OVF_ARGS (extra ot_overlap_fix options), OVF_SAB (a simulated defect in the move step: noop | other | noop_blind), OVF_CLS (cell class of case cls),
# OVF_ROW / OVF_HOLEROW (case reach), OVF_MODE=tt (run tt_setup_repair.tcl's new block instead of the helper call: OVF_TT = tt_setup_repair.tcl,
# OVF_TT_HELPER = the file standing for /work/ot_overlap_fix.tcl in that block (may be absent), OVF_ODB / OVF_OUT = the step's ODB / written db).
# Geometry: asap7 R masters, dbu 1000, site 54 x 270, 13 rows of 2160 (20 taps / 40 fillers per row), even rows R0, odd rows MX.
# Every cell is put by its lower-left corner so an MX row is not special in the fixture.
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
if {[info exists ::env(OVF_PLATFORM_LEF)]} { set P $::env(OVF_PLATFORM_LEF) }
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
set vf [file join [pwd] ovf_top.v]
set fh [open $vf w]; puts $fh "module top (); endmodule"; close $fh
read_verilog $vf
link_design top
set NR 13
initialize_floorplan -die_area "0 0 2.16 [expr {$NR*0.27}]" -core_area "0 0 2.16 [expr {$NR*0.27}]" -site asap7sc7p5t
set db [ord::get_db]; set blk [ord::get_db_block]
set lib [lindex [$db getLibs] 0]
proc newmaster {lib name w h type} {
  set m [odb::dbMaster_create $lib $name]; $m setWidth $w; $m setHeight $h; $m setType $type; $m setSite [lindex [$lib getSites] 0]; $m setFrozen
  return $m
}
set m_tapx [newmaster $lib TAP_X 108 270 CORE]        ;# a tap that is NOT named TAPCELL*
set m_odd  [newmaster $lib ODD_CORE 100 270 CORE]     ;# width off the 54 site grid
set m_tall [newmaster $lib TALL_CORE 216 540 CORE]    ;# a two-row cell (height > 300)
set m_blk  [newmaster $lib BLK_LOW 216 270 BLOCK]     ;# a macro no taller than a row
set tapm [$db findMaster TAPCELL_ASAP7_75t_R]; set bufm [$db findMaster BUFx2_ASAP7_75t_R]; set fillm [$db findMaster FILLERxp5_ASAP7_75t_R]
set decapm [$db findMaster DECAPx1_ASAP7_75t_R]
proc mk {blk m name x row st {orient ""}} {
  set i [odb::dbInst_create $blk $m $name]
  if {$orient eq ""} { set orient [expr {$row % 2 ? "MX" : "R0"}] }
  $i setOrient $orient
  $i setLocation $x [expr {$row*270}]
  $i setPlacementStatus $st
  return $i
}
set n 0
proc tap {blk tapm x row st} { global n; incr n; return [mk $blk $tapm "tap$n" $x $row $st] }
# a row of LOCKED fillers (54 wide) except the sites in [skip0, skip1) (a list of such pairs)
proc fillrow {blk fillm row skips} {
  global n
  for {set x 0} {$x < 2160} {incr x 54} {
    set s 0; foreach {a b} $skips { if {$x >= $a && $x < $b} { set s 1 } }
    if {!$s} { incr n; mk $blk $fillm "f$n" $x $row LOCKED }
  }
}
# every row but `except` full of LOCKED taps, except the taps of row holerow starting in [hole0, hole1): nothing free outside the row under test
proc fullrows {blk tapm except {holerow -1} {hole0 0} {hole1 0}} {
  global n
  for {set k 0} {$k < 13} {incr k} {
    if {$k == $except} continue
    for {set x 0} {$x < 2160} {incr x 108} {
      if {$k == $holerow && $x >= $hole0 && $x < $hole1} continue
      incr n; mk $blk $tapm "t$n" $x $k LOCKED
    }
  }
}
set case $::env(OVF_CASE)
set sab [expr {[info exists ::env(OVF_SAB)] ? $::env(OVF_SAB) : ""}]
set plain {clean abut tapover bufpair tapplaced firm locked clock offgrid nofree tall_occ tall_ovl blk_find_x cp_after_fix sab_scene}
if {$case in $plain} { set tap0 [tap $blk $tapm 540 6 LOCKED] }
switch -- $case {
  clean   { mk $blk $bufm bufA 1080 6 PLACED }
  abut    { mk $blk $bufm bufA 648 6 PLACED }
  tapover { mk $blk $bufm wire1 486 6 PLACED }
  bufpair { mk $blk $bufm wireA 1080 6 PLACED; mk $blk $bufm bufB 1188 6 PLACED }
  tapplaced { $tap0 setPlacementStatus PLACED; mk $blk $bufm bufT 486 6 FIRM }
  firm    { mk $blk $bufm bufF 486 6 FIRM }
  locked  { mk $blk $bufm bufL 486 6 LOCKED }
  clock   {
    set i [mk $blk $bufm bufC 486 6 PLACED]
    set net [odb::dbNet_create $blk clknet]; $net setSigType CLOCK
    [$i findITerm Y] connect $net
  }
  offgrid { mk $blk $bufm bufO 1000 6 PLACED }
  nofree  {
    for {set k 0} {$k < $NR} {incr k} { for {set x 0} {$x < 2160} {incr x 108} { if {!($k == 6 && $x == 540)} { tap $blk $tapm $x $k LOCKED } } }
    mk $blk $bufm bufN 486 6 PLACED
  }
  cls {
    fullrows $blk $tapm 6
    switch -- $::env(OVF_CLS) {
      FILL { mk $blk $fillm clsC 540 6 PLACED } DECAP { mk $blk $decapm clsC 540 6 PLACED }
      TAP_X { mk $blk $m_tapx clsC 540 6 PLACED } TAPCELL { mk $blk $tapm clsC 540 6 PLACED }
    }
    mk $blk $bufm bufP 486 6 PLACED
  }
  tall_occ { mk $blk $bufm wire1 486 6 PLACED; mk $blk $m_tall tallO 648 5 FIRM }
  tall_ovl { mk $blk $m_tall tallV 540 6 PLACED }
  macro_row { mk $blk $bufm wire1 486 6 PLACED; set b [mk $blk $m_blk blkM 648 5 PLACED]; $b setLocation 648 1485; $b setPlacementStatus FIRM; tap $blk $tapm 540 6 LOCKED }
  blk_find { mk $blk $m_blk blkF 540 6 PLACED; mk $blk $bufm bufB2 486 6 PLACED }
  align_lo { fullrows $blk $tapm 6; mk $blk $m_odd oddL 486 6 LOCKED; mk $blk $bufm wire1 540 6 PLACED }
  align_hi { fullrows $blk $tapm 6; for {set x 540} {$x < 2160} {incr x 108} { tap $blk $tapm $x 6 LOCKED }; mk $blk $m_odd wire1 486 6 PLACED }
  exactfit     { fullrows $blk $tapm 6; fillrow $blk $fillm 6 {540 810}; mk $blk $bufm wire1 594 6 PLACED }
  onesite_less { fullrows $blk $tapm 6; fillrow $blk $fillm 6 {540 756}; mk $blk $bufm wire1 594 6 PLACED }
  tie          { fullrows $blk $tapm 6; fillrow $blk $fillm 6 {270 540 810 1080}; mk $blk $bufm wire1 540 6 PLACED }
  nearright    { fullrows $blk $tapm 6; fillrow $blk $fillm 6 {0 270 810 1080}; mk $blk $bufm wire1 540 6 PLACED }
  mxrow { fullrows $blk $tapm 6 7 540 864; fillrow $blk $fillm 6 {}; mk $blk $bufm wire1 486 6 PLACED }
  reach {
    set r $::env(OVF_ROW); set h $::env(OVF_HOLEROW)
    fullrows $blk $tapm $r $h 540 864
    for {set x 0} {$x < 2160} {incr x 108} { tap $blk $tapm $x $r LOCKED }
    mk $blk $bufm wire1 486 $r PLACED
  }
  cp_after_fix { mk $blk $bufm wire1 486 6 PLACED; mk $blk $bufm bufO 1000 2 PLACED }
  sab_scene { mk $blk $bufm wire1 486 6 PLACED; mk $blk $bufm bufZ 0 2 PLACED }
  default { error "unknown case $case" }
}
if {[info exists ::env(OVF_MODE)] && $::env(OVF_MODE) eq "tt"} {
  # tt_setup_repair.tcl's new block, cut out of the real file (from `set ::ot_ov_stop ""` to the route-session end, and the tail that exits 6), run on this db;
  # the only edit is the helper path (/work/... in the kit) -> OVF_TT_HELPER
  set fh [open $::env(OVF_TT)]; set tt [read $fh]; close $fh
  set a [string first "    set ::ot_ov_stop \"\"" $tt]
  set b [string first "    if \{\$ot_tt_rc eq \"grt\"\} \{\n      global_route -end_incremental" $tt $a]
  set c [string first "if \{\[info exists ::ot_ov_stop\] && " $tt]
  set d [string first "exit 6\n\}" $tt $c]
  if {$a < 0 || $b < 0 || $c < 0 || $d < 0} { puts "OVF_TT_CUT_FAILED $a $b $c $d"; exit 9 }
  set b1 [string map [list /work/ot_overlap_fix.tcl $::env(OVF_TT_HELPER)] [string range $tt $a [expr {$b-1}]]]
  set b2 [string range $tt $c [expr {$d+7}]]
  set ::env(ODB) $::env(OVF_ODB)
  uplevel #0 $b1
  uplevel #0 $b2
  write_db $::env(OVF_OUT)
  puts "OVF_TT_CONTINUED stop=<$::ot_ov_stop>"
  source $::env(OVF_HELPER)
  puts "OVF_FINAL overlaps=[llength [ot_ov_find $blk]] check_placement_rc=[catch {check_placement -verbose}]"
  foreach i [$blk getInsts] { set nm [$i getName]; if {![regexp {^(t|f|tap)\d+$} $nm]} { puts "OVF_INST $nm [$i getOrigin] [$i getPlacementStatus] [$i getOrient] [[$i getBBox] xMin] [[$i getBBox] yMin]" } }
  exit 0
}
source $::env(OVF_HELPER)
switch -- $sab {
  noop        { rename ::ot_ov_free_move ::ot_ov_free_move_real; proc ::ot_ov_free_move {blk movers {rr 6}} { set r {}; foreach i $movers { lappend r [$i getName] }; return $r } }
  noop_blind  { rename ::ot_ov_free_move ::ot_ov_free_move_real; proc ::ot_ov_free_move {blk movers {rr 6}} { set r {}; foreach i $movers { lappend r [$i getName] }; return $r }
                rename ::check_placement ::check_placement_real; proc ::check_placement {args} { return }
                # a placement check that says nothing: only the helper's own sweep can see the overlap left
              }
  other       { rename ::ot_ov_free_move ::ot_ov_free_move_real
                proc ::ot_ov_free_move {blk movers {rr 6}} { set r [::ot_ov_free_move_real $blk $movers $rr]; [$blk findInst bufZ] setLocation 1080 540; return $r } }
}
set faildb [expr {[info exists ::env(OVF_FAILDB)] ? $::env(OVF_FAILDB) : ""}]
set xargs [expr {[info exists ::env(OVF_ARGS)] ? $::env(OVF_ARGS) : ""}]
set rc [catch {ot_overlap_fix case_$case -fail_db $faildb {*}$xargs} msg]
puts "OVF_RESULT rc=$rc msg=[string range $msg 0 200]"
# independent verdict, not the helper's own (OVF_FINDER = the UNMUTATED helper, re-sourced so a mutated finder does not judge itself)
source $::env(OVF_FINDER)
if {$sab eq "noop_blind"} { rename ::check_placement {}; rename ::check_placement_real ::check_placement }
puts "OVF_FINAL overlaps=[llength [ot_ov_find $blk]] check_placement_rc=[catch {check_placement -verbose}]"
foreach i [$blk getInsts] { set nm [$i getName]; if {![regexp {^(t|f|tap)\d+$} $nm]} { puts "OVF_INST $nm [$i getOrigin] [$i getPlacementStatus] [$i getOrient] [[$i getBBox] xMin] [[$i getBBox] yMin]" } }
