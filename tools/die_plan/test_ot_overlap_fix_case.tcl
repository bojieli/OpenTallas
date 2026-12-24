# one case of test_ot_overlap_fix.py in a tiny OpenROAD db: env OVF_HELPER (the helper under test), OVF_CASE, OVF_FAILDB
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
if {[info exists ::env(OVF_PLATFORM_LEF)]} { set P $::env(OVF_PLATFORM_LEF) }
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
set vf /tmp/ovf_top_$::env(OVF_CASE).v
set fh [open $vf w]; puts $fh "module top (); endmodule"; close $fh
read_verilog $vf
link_design top
set NR 13; set NS 40
initialize_floorplan -die_area "0 0 2.16 [expr {$NR*0.27}]" -core_area "0 0 2.16 [expr {$NR*0.27}]" -site asap7sc7p5t
set db [ord::get_db]; set blk [ord::get_db_block]
set tapm [$db findMaster TAPCELL_ASAP7_75t_R]; set bufm [$db findMaster BUFx2_ASAP7_75t_R]
proc mk {blk m name x row st} {
  set i [odb::dbInst_create $blk $m $name]
  $i setOrient [expr {$row % 2 ? "MX" : "R0"}]
  $i setOrigin $x [expr {($row % 2 ? $row+1 : $row)*270}]
  $i setPlacementStatus $st
  return $i
}
set case $::env(OVF_CASE)
set n 0
proc tap {blk tapm x row st} { global n; incr n; return [mk $blk $tapm "tap$n" $x $row $st] }
# every case: a clean row 0 and the tap at x 540 in row 6 (the cell under test sits in row 6)
set tap0 [tap $blk $tapm 540 6 LOCKED]
switch -- $case {
  clean   { mk $blk $bufm bufA 1080 6 PLACED }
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
    # no free site within +-6 rows: every other row is full of taps, row 6 is full too
    for {set k 0} {$k < $NR} {incr k} { for {set x 0} {$x < 2160} {incr x 108} { if {!($k == 6 && $x == 540)} { tap $blk $tapm $x $k LOCKED } } }
    mk $blk $bufm bufN 486 6 PLACED
  }
  default { error "unknown case $case" }
}
source $::env(OVF_HELPER)
set faildb [expr {[info exists ::env(OVF_FAILDB)] ? $::env(OVF_FAILDB) : ""}]
set rc [catch {ot_overlap_fix case_$case -fail_db $faildb} msg]
puts "OVF_RESULT rc=$rc msg=[string range $msg 0 200]"
# independent verdict, not the helper's own
puts "OVF_FINAL overlaps=[llength [ot_ov_find $blk]] check_placement_rc=[catch {check_placement -verbose}]"
foreach nm {tap1 wire1 wireA bufB bufF bufL bufC bufO bufN bufA bufT} { set i [$blk findInst $nm]; if {$i ne "NULL"} { puts "OVF_INST $nm [$i getOrigin] [$i getPlacementStatus]" } }
