# pg_macro_bridge (S81-GUNIT 12-26): thin M6 supply bridges for the masters named in OT_PG_BRIDGE (config.mk, space separated).
# After pdngen and pg_macro_jog.tcl, before the OT_PG_MACRO_REACH judge.  Geometry and rules: pg_macro_bridge.py.  The view must show the
# real M6 wires of the macro (OBS M6); a view with one blanket stops.  Any refusal or violation stops the floorplan.
source [file join [file dirname [info script]] pg_macro_jog.tcl]
proc ot_pgb_dump {f masters} {
  set b [ord::get_db_block]
  foreach i [$b getInsts] {
    set m [$i getMaster]
    if {[$m getName] ni $masters} continue
    set n [$i getName]; set o [$i getOrient]; lassign [$i getOrigin] ox oy; set bb [$i getBBox]
    if {$o ni {R0 MX MY R180}} { error "OT_PG_BRIDGE $n: orientation $o" }
    puts $f "B $n [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]"
    foreach ob [$m getObstructions] {
      set L [[$ob getTechLayer] getName]
      if {$L eq "M6"} { set t O } elseif {$L eq "V5"} { set t C } elseif {$L in {V6 M7}} { error "OT_PG_BRIDGE $n: blockage on $L" } else continue
      puts $f "$t $n [ot_pgj_map $o $ox $oy [$ob xMin] [$ob yMin] [$ob xMax] [$ob yMax]]"
    }
    foreach mt [$m getMTerms] {
      if {[$mt getSigType] ni {POWER GROUND}} continue
      set net [[$i findITerm [$mt getName]] getNet]
      if {$net eq "NULL" || [$net getSigType] ne [$mt getSigType]} { error "OT_PG_BRIDGE $n: pin [$mt getName] has no supply net" }
      foreach mp [$mt getMPins] { foreach s [$mp getGeometry] {
        if {[$s isVia] || [[$s getTechLayer] getName] ne "M5"} { error "OT_PG_BRIDGE $n: supply pin not on M5 only" }
        puts $f "P $n [$net getName] [ot_pgj_map $o $ox $oy [$s xMin] [$s yMin] [$s xMax] [$s yMax]]" } }
    }
  }
  foreach net [$b getNets] {
    if {[$net getSigType] ni {POWER GROUND}} continue
    set nn [$net getName]
    foreach sw [$net getSWires] { foreach s [$sw getWires] {
      if {[$s isVia]} {
        set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
        if {[[$v getBottomLayer] getName] ni {M5 M6}} continue
        lassign [$s getViaXY] x y
        foreach q [$v getBoxes] {
          set L [[$q getTechLayer] getName]
          if {$L in {V5 M6 V6 M7}} { puts $f "S $nn $L [expr {$x+[$q xMin]}] [expr {$y+[$q yMin]}] [expr {$x+[$q xMax]}] [expr {$y+[$q yMax]}]" }
        }
      } elseif {[set L [[$s getTechLayer] getName]] in {M6 M7}} { puts $f "S $nn $L [$s xMin] [$s yMin] [$s xMax] [$s yMax]" }
    } }
  }
  puts $f END
}
proc ot_pg_bridge {{dir /work}} {
  set masters $::env(OT_PG_BRIDGE)
  set b [ord::get_db_block]; set tech [ord::get_db_tech]
  if {[$b getDbUnitsPerMicron] != 1000} { error "OT_PG_BRIDGE: 1000 units per um expected" }
  set v5 [$tech findVia VIA56]; set v6 [$tech findVia VIA67]
  foreach {v want} [list $v5 {{M5 -12 -27 12 27} {M6 -23 -16 23 16} {V5 -12 -16 12 16}} $v6 {{M6 -27 -16 27 16} {M7 -16 -27 16 27} {V6 -16 -16 16 16}}] {
    if {$v eq "NULL"} { error "OT_PG_BRIDGE: via missing" }
    set got {}
    foreach q [$v getBoxes] { lappend got [list [[$q getTechLayer] getName] [$q xMin] [$q yMin] [$q xMax] [$q yMax]] }
    if {[lsort $got] ne $want} { error "OT_PG_BRIDGE: [$v getName] is $got" }
  }
  set py [file join $dir pg_macro_bridge.py]; set jf [file join $dir pg_macro_bridge.jobs]
  set f [open "| python3 -I $py plan > $jf 2>@ stdout" w]; ot_pgb_dump $f $masters; close $f
  set f [open $jf]; set rows [split [string trim [read $f]] "\n"]; close $f
  set jobs [lrange $rows 0 end-1]
  if {[lindex $rows end] ne "END [llength $jobs]"} { error "OT_PG_BRIDGE: incomplete plan" }
  set ly [$tech findLayer M6]
  foreach r $jobs {
    lassign $r n x y sx a z
    if {![info exists sw($n)]} { set sw($n) [odb::dbSWire_create [$b findNet $n] ROUTED] }
    odb::dbSBox_create $sw($n) $ly $a [expr {$y-16}] $z [expr {$y+16}] STRIPE
    odb::dbSBox_create $sw($n) $v5 $x $y STRIPE
    odb::dbSBox_create $sw($n) $v6 $sx $y STRIPE
  }
  ot_pg_bridge_check $dir
}
# judge the bridges the database holds; also run after placement
proc ot_pg_bridge_check {{dir /work}} {
  set masters $::env(OT_PG_BRIDGE)
  set f [open "| python3 -I [file join $dir pg_macro_bridge.py] check [file join $dir pg_macro_bridge.jobs] >@ stdout 2>@ stdout" w]
  ot_pgb_dump $f $masters
  if {[catch {close $f} e]} { error "OT_PG_BRIDGE: check failed on $masters" }
}
