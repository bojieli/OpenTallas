read_db /work/input.odb
set b [ord::get_db_block]
set target [$b findInst {u_cland_origin_rst/q$_DFF_P_}]
set source [$b findInst {u_rrl_125/q$_DFF_P_}]
set prior [$b findInst {u_rrl_5/q$_DFF_P_}]
foreach i [list $target $source $prior] {
  if {$i eq "NULL" || [[$i getMaster] getName] ne "DFFHQNx1_ASAP7_75t_R"} {
    error "unexpected physical reset stage $i"
  }
}
set clk [[$target findITerm CLK] getNet]
if {$clk ne [[$source findITerm CLK] getNet] || $clk eq [[$prior findITerm CLK] getNet]} {
  error "reset relay clock leaf mismatch"
}
set qn [[$source findITerm QN] getNet]
set local [$b findNet rst_rl_125]
set remote [$b findNet rst_rl_5]
if {$local eq "NULL" || $remote eq "NULL"} { error "raw net missing" }
set local_drivers {}
foreach it [$local getITerms] {
  if {[[$it getMTerm] getIoType] eq "OUTPUT"} { lappend local_drivers $it }
}
if {[llength $local_drivers] != 1} { error "local reset must have one physical driver" }
set local_inverter [[lindex $local_drivers 0] getInst]
if {![regexp {^INV} [[$local_inverter getMaster] getName]] ||
    [[$local_inverter findITerm A] getNet] ne $qn} {
  error "rst_rl_125 must be the positive output of u_rrl_125"
}
set d [$target findITerm D]
set old [$d getNet]
set branch {}
set consumer $d
while {$old ne $remote} {
  if {[llength [$old getBTerms]] != 0 || [llength [$old getITerms]] != 2} {
    error "old reset route has additional loads at [$old getName]"
  }
  set src {}
  foreach it [$old getITerms] {
    if {$it ne $consumer && [[$it getMTerm] getIoType] eq "OUTPUT"} { set src $it }
  }
  if {$src eq ""} { error "old reset branch lacks a driver" }
  set buffer [$src getInst]
  if {![regexp {^BUF} [[$buffer getMaster] getName]]} {
    error "unexpected branch cell [[$buffer getMaster] getName]"
  }
  lappend branch [list $buffer $old]
  set consumer [$buffer findITerm A]
  set old [$consumer getNet]
}
$d disconnect
$d connect $local
if {[$d getNet] ne $local} { error "reset D pin was not rebound" }
foreach item $branch {
  lassign $item buffer net
  puts "REMOVE_OLD_BRANCH [$buffer getName] [$net getName]"
  odb::dbInst_destroy $buffer
  odb::dbNet_destroy $net
}
puts "RESET_REBIND [$source getName] [$local getName] -> [$target getName] clock [$clk getName]"
write_db /work/reset_rebound.odb
