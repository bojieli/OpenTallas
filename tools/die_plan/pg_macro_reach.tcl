# pg_macro_reach (PG-AUDIT/EARLYCHK 2026-12-03, OWNER: rebuild unpowered blocks with power connected; a rebuild must not
# route unpowered).  Read only: dumps the supply nets that reach hard macros (special wires and vias, block-terminal boxes,
# macro supply pin boxes) and lets pg_macro_reach.py judge whether every hard-macro supply pin shape is connected to the
# block PG grid.  Run right after pdngen (floorplan, before 2_4 is written) and at the end of detailed place.
# Only a MEASURED unconnected macro supply pin shape stops the build (python exit 21).  No macro, a crash, a missing tool
# or any other finding is report-only: "OT_PG_MACRO_REACH ... NOT_RUN / NOTE" and the flow continues.
proc ot_pg_mr_box {f tag box} { puts $f "$tag\t[$box xMin]\t[$box yMin]\t[$box xMax]\t[$box yMax]" }
# master-frame box -> block-frame box under the instance transform (any orientation)
proc ot_pg_mr_place {tr s} {
  odb::Point ot_pg_pa [$s xMin] [$s yMin]; odb::Point ot_pg_pb [$s xMax] [$s yMax]
  $tr apply ot_pg_pa; $tr apply ot_pg_pb
  set r [list [expr {min([ot_pg_pa x], [ot_pg_pb x])}] [expr {min([ot_pg_pa y], [ot_pg_pb y])}] \
              [expr {max([ot_pg_pa x], [ot_pg_pb x])}] [expr {max([ot_pg_pa y], [ot_pg_pb y])}]]
  ot_pg_pa -delete; ot_pg_pb -delete
  return $r
}
proc ot_pg_mr_macros {} {
  set macros {}
  foreach i [[ord::get_db_block] getInsts] { if {[[$i getMaster] isBlock]} { lappend macros $i } }
  return $macros
}
proc ot_pg_mr_dump {f macros {upper 0}} {
  set b [ord::get_db_block]
  array set pg {}
  set supply {}
  foreach n [$b getNets] { if {[$n getSigType] in {POWER GROUND}} { lappend supply $n } }
  array set used {}
  foreach i $macros {
    set m [$i getMaster]; set mn [$m getName]; set inm [$i getName]
    if {![info exists pg($mn)]} {
      set pg($mn) {}
      foreach mt [$m getMTerms] { if {[$mt getSigType] in {POWER GROUND}} { lappend pg($mn) $mt } }
    }
    puts $f "I\t$inm\t$mn\t[llength $pg($mn)]"
    set tr [$i getTransform]
    foreach mt $pg($mn) {
      set it [$i findITerm [$mt getName]]
      set net [expr {$it eq "NULL" ? "NULL" : [$it getNet]}]
      set open 0
      if {$net eq "NULL" || [$net getSigType] ni {POWER GROUND}} {
        set open 1; set nets {}
        foreach n $supply { if {[$n getSigType] eq [$mt getSigType]} { lappend nets $n } }
      } else { set nets [list $net] }
      set shapes {}; set port 0
      foreach mp [$mt getMPins] {
        foreach s [$mp getGeometry] {
          if {[$s isVia]} continue
          lappend shapes [list $port [[$s getTechLayer] getName] {*}[ot_pg_mr_place $tr $s]]
        }
        incr port
      }
      if {![llength $nets]} { puts $f "O\t$inm\t$mn\t[$mt getName]\t[llength $shapes]" }
      foreach n $nets {
        set nn [$n getName]; set used($nn) $n
        foreach sh $shapes { puts $f "M\t$nn\t$inm\t$mn\t[$mt getName]\t$open\t[join $sh \t]" }
      }
    }
  }
  foreach nn [array names used] {
    set n $used($nn)
    foreach sw [$n getSWires] {
      foreach s [$sw getWires] {
        if {[$s isVia]} {
          set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
          if {$upper && [[$v getBottomLayer] getName] ni {M5 M6}} continue
          ot_pg_mr_box $f "V\t$nn\t[[$v getBottomLayer] getName]\t[[$v getTopLayer] getName]" $s
        } elseif {!$upper || [[$s getTechLayer] getName] in {M5 M6 M7}} { ot_pg_mr_box $f "W\t$nn\t[[$s getTechLayer] getName]" $s }
      }
    }
    foreach bt [$n getBTerms] {
      foreach bp [$bt getBPins] { foreach s [$bp getBoxes] { ot_pg_mr_box $f "T\t$nn\t[[$s getTechLayer] getName]" $s } }
    }
  }
  puts $f "END"
}
# stage: floorplan | place.  dir: where pg_macro_reach.py lives and the verdicts go (the kit, /work).
# The geometry is piped straight into the judge (no dump file).  Raises an error (stops the make step) only when the dump
# completed AND the judge measured an unconnected macro supply pin shape; the DB is saved as <failed_odb> first.
proc ot_pg_macro_reach {stage {dir /work} {failed_odb ""}} {
  set t0 [clock milliseconds]
  set stop 0
  # S81-DSDV-REP 12-05: macros whose M5 supply pins are sealed under their own M6 obstruction (xrt1, xrt3, bksel_c, bf_col3_c) get a
  # same-net M6 jog + M7 via (pg_macro_jog.tcl) before the judge; a kit without the file, or OT_PG_JOG=0, is unchanged.
  set bf [expr {[info exists ::env(OT_GUNIT_BF_PG)] && $::env(OT_GUNIT_BF_PG) eq "1"}]
  if {$stage eq "floorplan" && $bf} {
    if {[info exists ::env(OT_PG_JOG)] && $::env(OT_PG_JOG) eq "0"} {error "conflicting PG jog settings"}
    source [file join $dir pg_gunit.tcl]
    ot_bf_jog $dir
  } elseif {$stage eq "floorplan" && [file exists [file join $dir pg_macro_jog.tcl]] && !([info exists ::env(OT_PG_JOG)] && $::env(OT_PG_JOG) eq "0")} {
    if {[catch {source [file join $dir pg_macro_jog.tcl]; ot_pg_macro_jog} jerr]} { puts "OT_PG_JOG NOT_RUN (report only): $jerr" }
  }
  # S81-GUNIT 12-26: masters named in OT_PG_BRIDGE (M5 supply pins under a dense M6 signal field) get thin M6 bridges; a failure stops.
  if {[info exists ::env(OT_PG_BRIDGE)] && $::env(OT_PG_BRIDGE) ne ""} {
    if {$bf} {error "OT_PG_BRIDGE and OT_GUNIT_BF_PG together"}
    source [file join $dir pg_macro_bridge.tcl]
    if {$stage eq "floorplan"} { ot_pg_bridge $dir } else { ot_pg_bridge_check $dir }
  }
  if {[catch {
    set macros [ot_pg_mr_macros]
    if {![llength $macros]} {
      if {$bf} {error "missing Gunit macros"}
      puts "OT_PG_MACRO_REACH $stage PASS: no hard macro in the block"
    } else {
      flush stdout
      set args [list | python3 -I [file join $dir pg_macro_reach.py] judge - --stage $stage --out $dir]
      if {$bf} { lappend args --gunit }
      set f [open [list {*}$args >@ stdout 2>@ stdout] w]
      set drc [catch {ot_pg_mr_dump $f $macros} derr]
      set crc [catch {close $f} cerr copt]
      if {$bf && ($drc || $crc)} {error "Gunit PG check failed: $derr $cerr"}
      if {$drc} {
        puts "OT_PG_MACRO_REACH $stage NOT_RUN (report only): dump failed: $derr"
      } elseif {$crc} {
        set ec [dict get $copt -errorcode]
        if {[lindex $ec 0] eq "CHILDSTATUS" && [lindex $ec 2] == 21} { set stop 1 } else {
          puts "OT_PG_MACRO_REACH $stage NOT_RUN (report only): judge failed: $cerr $ec" }
      }
      puts "OT_PG_MACRO_REACH $stage time: [expr {([clock milliseconds]-$t0)/1000.0}] s"
    }
  } err]} { if {$bf} {error $err}; puts "OT_PG_MACRO_REACH $stage NOT_RUN (report only): $err" }
  if {$stop} {
    if {$failed_odb ne ""} { catch {write_db $failed_odb} }
    error "OT_PG_MACRO_REACH STOP $stage: hard-macro supply pins are not connected to the block PG grid (see the lines above and pg_macro_reach_$stage.json)"
  }
  if {$bf} {return "OT_GUNIT_BF_PG $stage PASS"}
}
