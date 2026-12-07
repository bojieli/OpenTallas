# AUTO-CLOSE2 12-07 (owner: "if timing does not pass, add relay registers"): setup ends that are block OUTPUT ports.  The driver's long
# wire to the port gets repeaters on the driver -> port line (mode buf); mode reg also puts a relay register (flop + inverter) next to
# the port, clocked from the nearest flop's clock net (one cycle more latency; equivalence PENDING).
# Plan ($::env(OT_PRD_HOLD_PLAN)): port<TAB>buf|reg, # comments.  Writes $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv for the route.
# Env: S2_PORT_SEG_UM (80) wire length per repeater, S2_RADIUS_UM (15).
set _s2t [expr {[info exists ::env(S2_TEST_ONLY)] ? $::env(S2_TEST_ONLY) : ""}]
set ::env(S2_TEST_ONLY) 1
source [file join /ro clk_trim_insert.tcl]
if {$_s2t eq ""} { unset ::env(S2_TEST_ONLY) } else { set ::env(S2_TEST_ONLY) $_s2t }
namespace eval ::s2p {
  # ---- pure (tclsh tested): the k repeater positions on the driver -> port line
  proc points {x0 y0 x1 y1 seg} {
    set d [expr {abs($x1 - $x0) + abs($y1 - $y0)}]
    set k [expr {max(1, int($d / double($seg)))}]
    set out {}
    for {set j 1} {$j <= $k} {incr j} {
      lappend out [list [expr {int($x0 + ($x1 - $x0) * $j / double($k + 1))}] [expr {int($y0 + ($y1 - $y0) * $j / double($k + 1))}]]
    }
    return $out
  }
  proc centre {bb} { list [expr {([$bb xMin] + [$bb xMax]) / 2}] [expr {([$bb yMin] + [$bb yMax]) / 2}] }
  # clock net of the flop nearest to (x, y)
  proc clock_near {x y} {
    set best ""; set bd 1e18
    foreach i [[ord::get_db_block] getInsts] {
      if {![string match DFF* [[$i getMaster] getName]]} continue
      lassign [centre [$i getBBox]] ix iy
      set d [expr {abs($ix - $x) + abs($iy - $y)}]
      if {$d >= $bd} continue
      set t [$i findITerm CLK]; if {$t eq "NULL" || [$t getNet] eq "NULL"} continue
      set bd $d; set best [$t getNet]
    }
    if {$best eq ""} { error "S2P_NO_CLOCK_NEAR $x $y" }
    return $best
  }
  proc put {m name x y rad} {
    set blk [ord::get_db_block]
    if {[$blk findInst $name] ne "NULL"} { error "S2P_EXISTING_NAME $name" }
    lassign [::s2::site $x $y [$m getWidth] $rad] px py ror
    set i [odb::dbInst_create $blk $m $name]
    $i setOrient $ror; $i setLocation $px $py; $i setPlacementStatus PLACED
    foreach mt [$m getMTerms] {
      if {[$mt getSigType] in {POWER GROUND}} { [$i findITerm [$mt getName]] connect [$blk findNet [$mt getName]] }
    }
    return $i
  }
  proc pin {inst dir} {
    foreach mt [[$inst getMaster] getMTerms] {
      if {[$mt getSigType] ni {POWER GROUND CLOCK} && [$mt getIoType] eq $dir && [$mt getName] ne "CLK"} { return [$inst findITerm [$mt getName]] }
    }
    error "S2P_NO_PIN [$inst getName] $dir"
  }
  proc newnet {name} { set n [odb::dbNet_create [ord::get_db_block] $name]; $n setSigType SIGNAL; return $n }
  proc run {} {
    set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
    set seg [expr {[::s2::env S2_PORT_SEG_UM 80.0] * $dbu}]
    set rad [expr {round([::s2::env S2_RADIUS_UM 15.0] * $dbu)}]
    set bm [::s2::master BUFx4f_ASAP7_75t_R]; if {$bm eq ""} { set bm [::s2::master BUFx4_ASAP7_75t_R] }
    set ff [::s2::master DFFHQNx1_ASAP7_75t_R]; set iv [::s2::master INVx3_ASAP7_75t_R]
    ::s2::occ_build
    set fh [open $::env(OT_PRD_HOLD_PLAN) r]
    set rows {}; foreach ln [split [read $fh] \n] { if {$ln ne "" && [string index $ln 0] ne "#"} { lappend rows [split $ln \t] } }
    close $fh
    set out [open $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv w]
    puts $out "capture\tstage\tname\tx_um\ty_um\torient"
    set total 0; set np 0; set gi 0
    foreach row $rows {
      lassign $row port mode
      set bt [$blk findBTerm $port]
      if {$bt eq "NULL"} { puts "S2P skip no-port $port"; continue }
      set net [$bt getNet]; set drv ""
      foreach t [$net getITerms] { if {[$t isOutputSignal]} { set drv $t } }
      if {$drv eq "" || [$net getSigType] eq "CLOCK"} { puts "S2P skip no-driver $port"; continue }
      lassign [centre [$drv getBBox]] x0 y0
      lassign [centre [$bt getBBox]] x1 y1
      set cur [newnet s2p_${gi}_n0]
      $drv disconnect; $drv connect $cur
      set made {}; set j 0
      foreach p [points $x0 $y0 $x1 $y1 $seg] {
        lassign $p x y
        set c [put $bm s2p_${gi}_b$j $x $y $rad]
        [pin $c INPUT] connect $cur
        set cur [newnet s2p_${gi}_n[expr {$j + 1}]]
        [pin $c OUTPUT] connect $cur
        lappend made $c; incr j
      }
      if {$mode eq "reg"} {
        if {$ff eq "" || $iv eq ""} { error "S2P_NO_FLOP_MASTER" }
        set r [put $ff s2p_${gi}_r $x1 $y1 $rad]
        [$r findITerm D] connect $cur
        [$r findITerm CLK] connect [clock_near $x1 $y1]
        set q [newnet s2p_${gi}_q]
        [$r findITerm QN] connect $q
        set v [put $iv s2p_${gi}_i $x1 $y1 $rad]
        [pin $v INPUT] connect $q
        [pin $v OUTPUT] connect $net
        lappend made $r $v
      } else {
        # the last repeater drives the port net itself
        set last [pin [lindex $made end] OUTPUT]
        $last disconnect; $last connect $net
        odb::dbNet_destroy $cur
      }
      set k 0
      foreach c $made {
        set bb [$c getBBox]
        puts $out "$port\t$k\t[$c getName]\t[expr {double([$bb xMin]) / $dbu}]\t[expr {double([$bb yMin]) / $dbu}]\t[$c getOrient]"
        incr k; incr total
      }
      puts [format "S2P %s %s cells %d span_um %.1f" $port $mode [llength $made] [expr {(abs($x1 - $x0) + abs($y1 - $y0)) / double($dbu)}]]
      incr np; incr gi
    }
    close $out
    puts "OT_HEI inserted $total port-fix cells at $np ports, removed $::s2::removed filler cells (port_fix_insert)"
    if {!$total} { error "S2P_NOTHING_INSERTED" }
  }
}
if {![info exists ::env(S2_TEST_ONLY)]} { ::s2p::run }
