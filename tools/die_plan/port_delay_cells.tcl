# port_delay_cells.tcl (installed by port_delay_cells.py, S81-STREET 12-25): hold cells by construction at street ports. Runs before detailed placement.
# /work/port_delay_cells.tsv : port<TAB>cells, e.g. ft0_i[3]<TAB>HB4+HB1. Inputs: chain beside the first register the port feeds.
# Outputs: chain between the register and the last cell that drives the pin (beside that cell), or beside the pin when a register drives it.
# Cells are dont_touch: later timing repair neither removes nor resizes them. Any port that cannot be served stops the step.
proc ot_pdc {file} {
  set b [ord::get_db_block]; set db [ord::get_db]; set u [$b getDbUnitsPerMicron]; set n 0; set c 0; set far 0
  set vdd [$b findNet VDD]; set vss [$b findNet VSS]; if {$vdd eq "NULL" || $vss eq "NULL"} {error "OT_PDC no VDD/VSS net"}
  set fh [open $file]; set rows [split [string trim [read $fh]] "\n"]; close $fh
  foreach l $rows {
    if {$l eq "" || [string match "#*" $l]} continue
    lassign [split $l "\t"] port chain; if {$chain eq "-" || $chain eq ""} continue
    set bt [$b findBTerm $port]; if {$bt eq "NULL"} {error "OT_PDC port $port not in the design"}
    set net [$bt getNet]; set io [$bt getIoType]; set out [string equal $io OUTPUT]; set move {}; set at {}
    if {$out} {
      set d [$net getFirstOutput]; if {$d eq "NULL"} {error "OT_PDC $port has no driver"}
      set i [$d getInst]; set in {}
      foreach t [$i getITerms] { if {[[$t getMTerm] getIoType] eq "INPUT" && [[$t getMTerm] getSigType] eq "SIGNAL"} {lappend in $t} }
      if {[llength $in] == 1 && ![[$i getMaster] isSequential]} {
        # cut at the input of the last buffer, only for this path
        set t [lindex $in 0]; set net [$t getNet]; set move [list $t]; set at [$i getLocation]
      } else { set move [list bterm $d]; set at [$i getLocation] }
    } else {
      foreach t [$net getITerms] { if {[$t isInputSignal]} {lappend move $t} }
      if {![llength $move]} {error "OT_PDC $port feeds nothing"}
      set at [[[lindex $move 0] getInst] getLocation]
      foreach t $move { set q [[$t getInst] getLocation]; if {abs([lindex $q 0]-[lindex $at 0])+abs([lindex $q 1]-[lindex $at 1]) > 30*$u} {incr far} }
    }
    set cells [split $chain +]; set prev $net; set k 0; set base [string map {[ _ ] _} $port]
    set regout [string equal [lindex $move 0] bterm]
    if {$regout} { set d [lindex $move 1]; set first [odb::dbNet_create $b "ot_pdc_${base}_src"]; $d disconnect; $d connect $first; set prev $first }
    foreach hc $cells {
      set m [$db findMaster "${hc}xp67_ASAP7_75t_R"]; if {$m eq "NULL"} {error "OT_PDC no master for $hc"}
      set inst [odb::dbInst_create $b $m "ot_pdc_${base}_$k"]; if {$inst eq "NULL"} {error "OT_PDC $port cell $k exists already"}
      foreach t [$inst getITerms] { switch [[$t getMTerm] getSigType] { POWER {$t connect $vdd} GROUND {$t connect $vss} } }
      [$inst findITerm A] connect $prev
      if {$regout && $k == [llength $cells]-1} { set nx $net } else { set nx [odb::dbNet_create $b "ot_pdc_${base}_n$k"] }
      [$inst findITerm Y] connect $nx; set prev $nx
      $inst setOrigin [expr {[lindex $at 0] + $k*324}] [lindex $at 1]; $inst setLocation [expr {[lindex $at 0] + $k*324}] [lindex $at 1]
      $inst setPlacementStatus PLACED; $inst setSourceType TIMING; $inst setDoNotTouch 1; incr k; incr c
    }
    if {!$regout} { foreach t $move { $t disconnect; $t connect $prev } }
    incr n
  }
  set ::ot_pdc_ports $n; set ::ot_pdc_cells $c
  puts "OT_PDC ports=$n cells=$c loads_over_30um=$far"
}
ot_pdc /work/port_delay_cells.tsv
# the numbers the generator wrote must be the numbers placed
if {![info exists ::env(OT_GEN_PORT_DELAY_CELLS)] || $::env(OT_GEN_PORT_DELAY_CELLS) ne "$::ot_pdc_ports:$::ot_pdc_cells"} {
  error "OT_PDC placed $::ot_pdc_ports:$::ot_pdc_cells, the kit names [expr {[info exists ::env(OT_GEN_PORT_DELAY_CELLS)] ? $::env(OT_GEN_PORT_DELAY_CELLS) : "nothing"}]"
}
