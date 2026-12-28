# pg_core_links (TOOLFIX 12-26): POST_PDN step.  Dumps the supply geometry over the hard cores, lets pg_core_links.py add the M7
# strap pieces and M6 links pdngen left out, writes them into the database and STOPS the step when a core supply strap still
# goes too far without a via from above.  Metal only.  OT_PG_CORE_LINKS=0 switches the step off, =judge only judges.
proc ot_pgcl_box {tr s} {
  odb::Point ot_pgcl_a [$s xMin] [$s yMin]; odb::Point ot_pgcl_b [$s xMax] [$s yMax]
  $tr apply ot_pgcl_a; $tr apply ot_pgcl_b
  set r [list [expr {min([ot_pgcl_a x],[ot_pgcl_b x])}] [expr {min([ot_pgcl_a y],[ot_pgcl_b y])}] \
              [expr {max([ot_pgcl_a x],[ot_pgcl_b x])}] [expr {max([ot_pgcl_a y],[ot_pgcl_b y])}]]
  ot_pgcl_a -delete; ot_pgcl_b -delete
  return [join $r \t]
}
proc ot_pgcl_xy {b} { return "[$b xMin]\t[$b yMin]\t[$b xMax]\t[$b yMax]" }
# SIGNAL-AVOID 12-26: on a database that already has signal wires (supply links added to a routed column), the wires on M6 / M7
# are obstructions too, or the added metal shorts them.  Before routing there are none and nothing changes.  RECT patches are
# not read: recount the overlaps after applying.
proc ot_pgcl_signals {f b} {
  set itr [odb::dbWirePathItr]; set p [odb::dbWirePath]; set ps [odb::dbWirePathShape]
  set n 0
  foreach net [$b getNets] {
    if {[$net getSigType] in {POWER GROUND}} continue
    set w [$net getWire]
    if {$w eq "NULL"} continue
    $itr begin $w
    while {[$itr getNextPath $p]} {
      while {[$itr getNextShape $ps]} {
        set s [$ps cget -shape]
        if {[$s isVia]} {
          set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getVia] }
          set layers [list [[$v getBottomLayer] getName] [[$v getTopLayer] getName]]
        } else {
          set layers [list [[$s getTechLayer] getName]]
        }
        foreach l {6 7} {
          if {"M$l" in $layers} { puts $f "O\t$l\t-\t[ot_pgcl_xy $s]"; incr n }
        }
      }
    }
  }
  if {$n} { puts "PG_CORE_LINKS signal wire shapes kept clear on M6 / M7: $n" }
}
proc ot_pgcl_dump {path} {
  set b [ord::get_db_block]
  set f [open $path w]
  puts $f "U\t[$b getDbUnitsPerMicron]"
  foreach i [$b getInsts] {
    set m [$i getMaster]
    if {![$m isBlock]} continue
    set tr [$i getTransform]
    set inm [$i getName]
    set straps {}
    foreach mt [$m getMTerms] {
      if {[$mt getSigType] ni {POWER GROUND}} continue
      set it [$i findITerm [$mt getName]]
      if {$it eq "NULL" || [$it getNet] eq "NULL"} continue
      set net [[$it getNet] getName]
      foreach mp [$mt getMPins] {
        foreach s [$mp getGeometry] {
          if {![$s isVia] && [[$s getTechLayer] getName] eq "M5"} { lappend straps "S\t$net\t$inm\t[ot_pgcl_box $tr $s]" }
        }
      }
    }
    if {[llength $straps]} {
      puts $f "C\t$inm\t[ot_pgcl_xy [$i getBBox]]"
      puts $f [join $straps \n]
    }
    foreach s [$m getObstructions] {
      set l [[$s getTechLayer] getName]
      if {$l eq "M6" || $l eq "M7"} { puts $f "O\t[string index $l 1]\t-\t[ot_pgcl_box $tr $s]" }
    }
  }
  foreach n [$b getNets] {
    if {[$n getSigType] ni {POWER GROUND}} continue
    set nn [$n getName]
    foreach sw [$n getSWires] {
      foreach s [$sw getWires] {
        if {[$s isVia]} {
          set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
          set lo [[$v getBottomLayer] getName]; set hi [[$v getTopLayer] getName]
          set xy "[expr {([$s xMin]+[$s xMax])/2}]\t[expr {([$s yMin]+[$s yMax])/2}]"
          if {$lo eq "M5" && $hi eq "M6"} { puts $f "V\t$nn\t$xy" }
          if {$lo eq "M6" && $hi eq "M7"} { puts $f "X\t$nn\t$xy" }
          foreach l {6 7} { if {$lo eq "M$l" || $hi eq "M$l"} { puts $f "O\t$l\t$nn\t[ot_pgcl_xy $s]" } }
        } else {
          set l [[$s getTechLayer] getName]
          if {$l eq "M7"} { puts $f "P\t$nn\t[ot_pgcl_xy $s]" }
          if {$l eq "M5" || $l eq "M6"} { puts $f "W\t[string index $l 1]\t$nn\t[ot_pgcl_xy $s]" }
          if {$l eq "M6" || $l eq "M7"} { puts $f "O\t[string index $l 1]\t$nn\t[ot_pgcl_xy $s]" }
        }
      }
    }
  }
  foreach o [$b getObstructions] {
    set s [$o getBBox]
    set l [[$s getTechLayer] getName]
    if {$l eq "M6" || $l eq "M7"} { puts $f "O\t[string index $l 1]\t-\t[ot_pgcl_xy $s]" }
  }
  foreach t [$b getBTerms] {
    if {[$t getNet] ne "NULL" && [[$t getNet] getSigType] in {POWER GROUND}} continue
    foreach bp [$t getBPins] {
      foreach s [$bp getBoxes] {
        set l [[$s getTechLayer] getName]
        if {$l eq "M6" || $l eq "M7"} { puts $f "O\t[string index $l 1]\t-\t[ot_pgcl_xy $s]" }
      }
    }
  }
  ot_pgcl_signals $f $b
  close $f
}
proc ot_pgcl_apply {path} {
  set b [ord::get_db_block]
  set tech [ord::get_db_tech]
  set M6 [$tech findLayer M6]; set M7 [$tech findLayer M7]
  set V5 [$b findVia via5_6_120_288_1_2_58_322]
  set V6 [$b findVia via6_7_288_288_4_1_322_66]
  set f [open $path r]
  array set sw {}
  array set bp {}
  set n 0
  while {[gets $f line] >= 0} {
    set v [split $line \t]
    set net [lindex $v 1]
    if {![info exists sw($net)]} {
      set sw($net) [lindex [[$b findNet $net] getSWires] 0]
      set bt [$b findBTerm $net]
      set bp($net) [expr {$bt eq "NULL" ? "NULL" : [lindex [$bt getBPins] 0]}]
    }
    if {[lindex $v 0] eq "K"} {
      lassign [lrange $v 2 end] x0 y0 x1 y1
      odb::dbSBox_create $sw($net) $M7 $x0 $y0 $x1 $y1 STRIPE
      if {$bp($net) ne "NULL" && $bp($net) ne ""} { odb::dbBox_create $bp($net) $M7 $x0 $y0 $x1 $y1 }
    } elseif {[lindex $v 0] eq "Y"} {
      if {$V6 eq "NULL"} { error "PG_CORE_LINKS STOP: via6_7_288_288_4_1_322_66 not in the block" }
      odb::dbSBox_create $sw($net) $V6 [lindex $v 2] [lindex $v 3] STRIPE
    } elseif {[lindex $v 0] eq "T"} {
      if {$V6 eq "NULL"} { error "PG_CORE_LINKS STOP: via6_7_288_288_4_1_322_66 not in the block" }
      lassign [lrange $v 2 end] ax bx y
      odb::dbSBox_create $sw($net) $M6 [expr {min($ax,$bx)-144}] [expr {$y-144}] [expr {max($ax,$bx)+144}] [expr {$y+144}] STRIPE
      odb::dbSBox_create $sw($net) $V6 $ax $y STRIPE
      odb::dbSBox_create $sw($net) $V6 $bx $y STRIPE
    } else {
      if {$V5 eq "NULL" || $V6 eq "NULL"} { error "PG_CORE_LINKS STOP: via5_6_120_288_1_2_58_322 / via6_7_288_288_4_1_322_66 not in the block" }
      lassign [lrange $v 2 end] cx mx y
      odb::dbSBox_create $sw($net) $M6 [expr {min($cx,$mx)-144}] [expr {$y-144}] [expr {max($cx,$mx)+144}] [expr {$y+144}] STRIPE
      odb::dbSBox_create $sw($net) $V5 $cx $y STRIPE
      odb::dbSBox_create $sw($net) $V6 $mx $y STRIPE
    }
    incr n
  }
  close $f
  puts "PG_CORE_LINKS applied $n record(s)"
}
proc ot_pg_core_links {{dir /work}} {
  set mode [expr {[info exists ::env(OT_PG_CORE_LINKS)] ? $::env(OT_PG_CORE_LINKS) : ""}]
  if {$mode eq "0"} { puts "PG_CORE_LINKS off (OT_PG_CORE_LINKS=0)"; return }
  set dump [file join $dir pg_core_links.dump]
  set add [file join $dir pg_core_links.add]
  ot_pgcl_dump $dump
  set args [list python3 -I [file join $dir pg_core_links.py] $dump --out $add]
  if {$mode eq "judge"} { lappend args --judge-only }
  set rc [catch {exec {*}$args >@ stdout 2>@ stdout} msg]
  flush stdout
  if {$mode ne "judge" && [file exists $add]} {
    ot_pgcl_apply $add
    # judge what is now IN THE DATABASE (not the solver's own list): only vias onto metal joined to the parent grid count
    if {!$rc} {
      ot_pgcl_dump $dump
      set rc [catch {exec python3 -I [file join $dir pg_core_links.py] $dump --judge-only >@ stdout 2>@ stdout} msg]
      flush stdout
    }
  }
  if {$rc} { error "PG_CORE_LINKS STOP: core supply straps are not fed from above (see the lines above): $msg" }
}
if {![info exists ::ot_pgcl_noauto]} { ot_pg_core_links }
