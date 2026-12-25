# pg_connectivity (PG-AUDIT 2026-12-03): physical PG connectivity of one routed block DB, run by signoff.py on every
# block (tools/die_plan/pg_connectivity.py).  Six S81 column blocks were "signed" with both COL3 hard macros unpowered:
# their supply pins were bound to VDD/VSS (the corner-session census passed) but no via reached them from the block grid.
# Generic PG-connectivity audit of one routed block DB (design-agnostic).
#  PG_ODB : input .odb      PG_OUT : output directory
#  PG_NETS: optional comma list; PSM runs only on these nets (to run VDD and VSS as two parallel processes;
#           each such partial run ends FAIL ..._not_run_here: combine the two logs, a block passes only if both nets pass)
#  PG_DIGEST: 1 = write_def $PG_OUT/before.def / after.def around the global_connect step and stop after it (the
#            no-geometry-change proof, tools/die_plan/pg_geom_digest.py)
# BLOCKING (owner/COORD 12-03): only a macro supply pin shape in an unconnected island without a block terminal of its
# net (pg_connectivity.py decides from the isl_<net>.tsv dumps); the VERDICT line below is a measurement summary.
# GATE2 (COORD 12-03 ruling 2): when supply ITerms are open after the first census, the design's own stored
# global-connect rules are applied IN MEMORY (dont_touch cells unprotected around that call only, as pg_connect.tcl),
# the census is taken again, and PSM runs on the connected state.  Nothing is ever written back to the database.
# Ruling 1: for every net PSM reports unconnected, the geometry needed to classify the islands is dumped to
# $PG_OUT/isl_<net>.tsv (pg_connectivity.py decides; this script's VERDICT stays FAIL for such a net).
# DIE MODE block-rail proof (TOOL-DIEPG 12-06), optional: PG_BLOCK_RAIL = TSV (cell, host_instance, x0, y0, x1, y1 in DBU;
# '#' lines ignored) of die standard cells proven from the real block databases to sit on a powered same-net block rail
# with no physical overlap (block abstracts carry no rail geometry).  PG_BLOCK_RAIL_SHA = sha256 of that file.  After
# the census, a listed cell that exists, is no block, sits at exactly that bbox and fully inside the named block instance
# has its supply ITerms disconnected IN MEMORY, so PSM does not judge it; every other line is rejected (cell stays
# connected, the verdict is FAIL).  Line: "PGCHK BLOCK_RAIL listed=N accepted=A rejected=R file_sha256=<sha|->".
# Emits lines "PGCHK ..." on stdout and files in PG_OUT:
#  census.tsv (supply nets, macro supply ITerms), <net>.err (PSM unconnected nodes)
# Verdict line: "PGCHK VERDICT PASS|FAIL reasons..."
read_db $::env(PG_ODB)
set out $::env(PG_OUT)
set b [ord::get_db_block]
set u [$b getDbUnitsPerMicron]
set reasons {}
set f [open $out/census.tsv w]
# ---- supply nets
set supplies {}
foreach n [$b getNets] {
  set st [$n getSigType]
  if {$st ne "POWER" && $st ne "GROUND"} continue
  set nsh 0
  foreach sw [$n getSWires] {incr nsh [llength [$sw getWires]]}
  set nbt [llength [$n getBTerms]]
  set nit [llength [$n getITerms]]
  puts $f "NET\t[$n getName]\t$st\tspecial=[$n isSpecial]\tsshapes=$nsh\tbterms=$nbt\titerms=$nit"
  puts "PGCHK NET [$n getName] $st sshapes=$nsh bterms=$nbt iterms=$nit"
  lappend supplies $n
  if {$nit > 0 && $nsh == 0} {lappend reasons "net_[$n getName]_has_no_special_wires"}
}
if {[llength $supplies] == 0} {lappend reasons no_supply_nets}
# ---- ITerm census: every supply MTerm of every instance must be on a supply net
array set mt_cache {}
proc pg_mterms {m} {
  global mt_cache
  set mn [$m getName]
  if {![info exists mt_cache($mn)]} {
    set l {}
    foreach mt [$m getMTerms] {
      set st [$mt getSigType]
      if {$st eq "POWER" || $st eq "GROUND"} {lappend l [$mt getName] $st}
    }
    set mt_cache($mn) [list [$m isBlock] $l]
  }
  return $mt_cache($mn)
}
proc pg_open {inst p role} {
  set it [$inst findITerm $p]
  if {$it eq "NULL"} {return 1}
  set net [$it getNet]
  if {$net eq "NULL"} {return 1}
  return [expr {[$net getSigType] ne $role}]
}
set nmacro 0; set nmacro_nopg 0; set open_macro 0; set open_std 0; set ninst 0
array set open_by_master {}
set open_insts {}
foreach i [$b getInsts] {
  incr ninst
  set m [$i getMaster]
  lassign [pg_mterms $m] isblk pgs
  set mn [$m getName]
  if {$isblk} {
    incr nmacro
    if {[llength $pgs] == 0} {
      incr nmacro_nopg
      puts $f "MACRO_NO_SUPPLY_PIN\t[$i getName]\t$mn"
    }
  }
  set any 0
  foreach {p role} $pgs {
    set bad [pg_open $i $p $role]
    if {$isblk} {
      set it [$i findITerm $p]
      set net [expr {$it eq "NULL" ? "NULL" : [$it getNet]}]
      set nn [expr {$net eq "NULL" ? "NULL" : [$net getName]}]
      puts $f "MACRO_ITERM\t[$i getName]\t$mn\t$p\t$nn\t[expr {$bad ? "OPEN" : "ok"}]"
    }
    if {$bad} {
      set any 1
      if {$isblk} {incr open_macro} else {incr open_std}
      if {![info exists open_by_master($mn)]} {set open_by_master($mn) 0}
      incr open_by_master($mn)
    }
  }
  if {$any} {lappend open_insts $i}
}
puts "PGCHK INSTS total=$ninst macros=$nmacro macros_without_supply_pin=$nmacro_nopg open_macro_supply_iterms=$open_macro open_stdcell_supply_iterms=$open_std"
foreach {k v} [array get open_by_master] {puts $f "OPEN_ITERMS_BY_MASTER\t$k\t$v"; puts "PGCHK OPEN_ITERMS master=$k n=$v"}
if {$nmacro_nopg > 0} {lappend reasons "macros_without_supply_pin=$nmacro_nopg"}
if {$open_macro > 0} {lappend reasons "open_macro_supply_iterms=$open_macro"}
set digest [expr {[info exists ::env(PG_DIGEST)] && $::env(PG_DIGEST) eq "1"}]
if {$digest} {write_def $out/before.def}
# ---- GATE2: cells inserted after the flow's last global connect (dont_touch clock buffers, ECO pads, fillers):
# apply the database's own stored global-connect rules in memory and take the census again (a macro bound here is then
# judged physically by PSM)
if {$open_std > 0 || $open_macro > 0} {
  set rules [llength [$b getGlobalConnects]]
  set prot {}
  set err ""
  if {$rules} {
    foreach i $open_insts {if {[$i isDoNotTouch]} {lappend prot $i}}
    foreach i $prot {$i setDoNotTouch 0}
    if {[catch {global_connect} err]} {set err [string map {"\n" " | "} $err]} else {set err ""}
    foreach i $prot {$i setDoNotTouch 1}
  }
  set after_std 0; set after_macro 0
  foreach i [$b getInsts] {
    lassign [pg_mterms [$i getMaster]] isblk pgs
    foreach {p role} $pgs {
      if {[pg_open $i $p $role]} {
        if {$isblk} {incr after_macro} else {
          incr after_std
          if {$after_std <= 20} {puts $f "OPEN_AFTER_GC\t[$i getName]\t[[$i getMaster] getName]\t$p"}
        }
      }
    }
  }
  puts "PGCHK GC rules=$rules unprotected=[llength $prot] open_stdcell_before=$open_std open_stdcell_after=$after_std open_macro_before=$open_macro open_macro_after=$after_macro"
  if {$err ne ""} {puts "PGCHK GC_ERROR $err"; lappend reasons global_connect_error}
  if {$after_std > 0} {lappend reasons "open_stdcell_supply_iterms=$after_std"}
}
if {$digest} {write_def $out/after.def; close $f; puts "PGCHK DIGEST_DEFS written"; return}
close $f
# ---- GATE2 ruling 1: geometry around the shapes PSM reports unconnected (all coordinates DBU)
#  U layer box           an unconnected shape of the PSM error file          I inst master block   an unconnected instance
#  B layer box           placed block-terminal box of the net                 V (layer box)*       via of the net touching them
#  P inst master block pin samenet layer box   instance pin shape overlapping one of them (same layer)
#  S net layer box       signal-net wire / via / block-terminal shape overlapping one of them
#  Z signal=done|skipped      END <number of U>
set PG_GRID 20000
set PG_MAX_U 2000000
set PG_MAX_U_SIGNAL 5000
proc pg_hadd {layer x0 y0 x1 y1} {
  global PG_H PG_BB PG_GRID
  for {set gx [expr {$x0 / $PG_GRID}]} {$gx <= $x1 / $PG_GRID} {incr gx} {
    for {set gy [expr {$y0 / $PG_GRID}]} {$gy <= $y1 / $PG_GRID} {incr gy} {
      lappend PG_H($layer,$gx,$gy) [list $x0 $y0 $x1 $y1]
      set PG_BB($gx,$gy) 1
    }
  }
}
proc pg_hit {layer x0 y0 x1 y1} {
  global PG_H PG_GRID
  for {set gx [expr {$x0 / $PG_GRID}]} {$gx <= $x1 / $PG_GRID} {incr gx} {
    for {set gy [expr {$y0 / $PG_GRID}]} {$gy <= $y1 / $PG_GRID} {incr gy} {
      if {![info exists PG_H($layer,$gx,$gy)]} continue
      foreach r $PG_H($layer,$gx,$gy) {
        lassign $r a b c d
        if {$x0 <= $c && $x1 >= $a && $y0 <= $d && $y1 >= $b} {return 1}
      }
    }
  }
  return 0
}
proc pg_near {x0 y0 x1 y1} {
  global PG_BB PG_GRID PG_NCELL
  set gx0 [expr {$x0 / $PG_GRID}]; set gx1 [expr {$x1 / $PG_GRID}]
  set gy0 [expr {$y0 / $PG_GRID}]; set gy1 [expr {$y1 / $PG_GRID}]
  if {($gx1 - $gx0 + 1) * ($gy1 - $gy0 + 1) > $PG_NCELL} {return 1}
  for {set gx $gx0} {$gx <= $gx1} {incr gx} {
    for {set gy $gy0} {$gy <= $gy1} {incr gy} {if {[info exists PG_BB($gx,$gy)]} {return 1}}
  }
  return 0
}
# pin shapes of one instance in block coordinates; checked against the database's own ITerm bounding box
proc pg_pin_boxes {inst} {
  set m [$inst getMaster]
  set w [$m getWidth]; set h [$m getHeight]
  lassign [$inst getLocation] lx ly
  set o [$inst getOrient]
  set res {}
  foreach it [$inst getITerms] {
    set mt [$it getMTerm]
    set bxs {}
    foreach mp [$mt getMPins] {
      foreach bx [$mp getGeometry] {
        if {[$bx isVia]} continue
        set a [$bx xMin]; set b [$bx yMin]; set c [$bx xMax]; set d [$bx yMax]
        switch -- $o {
          R0    {set r [list $a $b $c $d]}
          R180  {set r [list [expr {$w-$c}] [expr {$h-$d}] [expr {$w-$a}] [expr {$h-$b}]]}
          MX    {set r [list $a [expr {$h-$d}] $c [expr {$h-$b}]]}
          MY    {set r [list [expr {$w-$c}] $b [expr {$w-$a}] $d]}
          R90   {set r [list [expr {$h-$d}] $a [expr {$h-$b}] $c]}
          R270  {set r [list $b [expr {$w-$c}] $d [expr {$w-$a}]]}
          MXR90 {set r [list $b $a $d $c]}
          MYR90 {set r [list [expr {$h-$d}] [expr {$w-$c}] [expr {$h-$b}] [expr {$w-$a}]]}
          default {error "orientation $o"}
        }
        lassign $r a b c d
        lappend bxs [list [[$bx getTechLayer] getName] [expr {$a+$lx}] [expr {$b+$ly}] [expr {$c+$lx}] [expr {$d+$ly}]]
      }
    }
    if {![llength $bxs]} continue
    set u {}
    foreach r $bxs {
      lassign $r l a b c d
      if {$u eq ""} {set u [list $a $b $c $d]; continue}
      lassign $u p q s t
      set u [list [expr {min($p,$a)}] [expr {min($q,$b)}] [expr {max($s,$c)}] [expr {max($t,$d)}]]
    }
    set db [$it getBBox]
    lassign $u p q s t
    if {abs($p-[$db xMin]) > 1 || abs($q-[$db yMin]) > 1 || abs($s-[$db xMax]) > 1 || abs($t-[$db yMax]) > 1} {
      error "pin geometry transform mismatch [$inst getName]/[$mt getName] $o computed $u db [$db xMin] [$db yMin] [$db xMax] [$db yMax]"
    }
    lappend res [list $it $bxs]
  }
  return $res
}
proc pg_via_boxes {sb} {
  set v [$sb getBlockVia]
  if {$v eq "NULL"} {set v [$sb getTechVia]}
  lassign [$sb getViaXY] x y
  set res {}
  foreach bx [$v getBoxes] {
    set l [$bx getTechLayer]
    if {[$l getType] ne "ROUTING"} continue
    lappend res [list [$l getName] [expr {$x+[$bx xMin]}] [expr {$y+[$bx yMin]}] [expr {$x+[$bx xMax]}] [expr {$y+[$bx yMax]}]]
  }
  return $res
}
proc pg_island_dump {net errfile dump} {
  global PG_H PG_BB PG_GRID PG_MAX_U PG_MAX_U_SIGNAL PG_NCELL
  array unset PG_H; array unset PG_BB
  array set PG_H {}; array set PG_BB {}
  set b [ord::get_db_block]
  set u [$b getDbUnitsPerMicron]
  set name [$net getName]
  set g [open $dump.tmp w]
  puts $g "DBU\t$u"
  set nu 0; set insts {}
  set e [open $errfile r]
  set kind ""; set src ""
  while {[gets $e line] >= 0} {
    if {[regexp {^violation type: (.*\S)} $line -> k]} {set kind $k; set src ""; continue}
    if {[regexp {^\s*srcs: (.*)$} $line -> s]} {set src [string trim $s]; continue}
    if {[regexp {^\s*bbox = \(([-0-9.]+), ([-0-9.]+)\) - \(([-0-9.]+), ([-0-9.]+)\) on Layer (\S+)} $line -> a bb c d layer]} {
      if {$kind eq "Unconnected shape"} {
        incr nu
        if {$nu > $PG_MAX_U} {close $e; close $g; error "more than $PG_MAX_U unconnected shapes"}
        set r [list [expr {round($a*$u)}] [expr {round($bb*$u)}] [expr {round($c*$u)}] [expr {round($d*$u)}]]
        puts $g "U\t$layer\t[join $r \t]"
        pg_hadd $layer {*}$r
      } elseif {$kind eq "Unconnected instance"} {
        if {![regexp {^inst:(.*)$} $src -> iname]} {close $e; close $g; error "unconnected instance without a source: $src"}
        lappend insts $iname
      } else {close $e; close $g; error "unknown violation type $kind"}
    }
  }
  close $e
  if {$nu == 0} {close $g; error "no unconnected shape in $errfile"}
  # block terminals of this net
  foreach bt [$net getBTerms] {
    foreach bp [$bt getBPins] {
      if {[$bp getPlacementStatus] in {NONE UNPLACED}} continue
      foreach bx [$bp getBoxes] {puts $g "B\t[[$bx getTechLayer] getName]\t[$bx xMin]\t[$bx yMin]\t[$bx xMax]\t[$bx yMax]"}
    }
  }
  # vias of this net that touch the unconnected shapes (and vias stacked on those)
  set pend {}
  foreach sw [$net getSWires] {foreach sb [$sw getWires] {if {[$sb isVia]} {lappend pend $sb}}}
  for {set pass 0} {$pass < 16 && [llength $pend]} {incr pass} {
    set rest {}; set added 0
    foreach sb $pend {
      set vb [pg_via_boxes $sb]
      set hit 0
      foreach r $vb {if {[pg_hit {*}$r]} {set hit 1; break}}
      if {!$hit} {lappend rest $sb; continue}
      incr added
      set line "V"
      foreach r $vb {append line "\t[join $r \t]"; pg_hadd {*}$r}
      puts $g $line
    }
    set pend $rest
    if {!$added} break
  }
  set PG_NCELL [array size PG_BB]
  array set layers_u {}
  foreach k [array names PG_H] {set layers_u([lindex [split $k ,] 0]) 1}
  array set mlay {}
  # instance pin shapes (every pin of every instance, any net) overlapping them
  array set want {}
  foreach iname $insts {set want($iname) 1}
  foreach inst [$b getInsts] {
    set bx [$inst getBBox]
    if {![pg_near [$bx xMin] [$bx yMin] [$bx xMax] [$bx yMax]]} continue
    set m [$inst getMaster]
    set mn [$m getName]
    if {![info exists mlay($mn)]} {
      set mlay($mn) 0
      foreach mt [$m getMTerms] {foreach mp [$mt getMPins] {foreach gbx [$mp getGeometry] {
        if {![$gbx isVia] && [info exists layers_u([[$gbx getTechLayer] getName])]} {set mlay($mn) 1}
      }}}
    }
    if {!$mlay($mn) && ![info exists want([$inst getName])]} continue
    set pins [pg_pin_boxes $inst]
    foreach pr $pins {
      lassign $pr it bxs
      set same [expr {[$it getNet] ne "NULL" && [[$it getNet] getName] eq $name}]
      foreach r $bxs {
        if {[pg_hit {*}$r]} {
          set m [$inst getMaster]
          puts $g "P\t[$inst getName]\t[$m getName]\t[$m isBlock]\t[[$it getMTerm] getName]\t$same\t[join $r \t]"
        }
      }
    }
  }
  foreach iname $insts {
    set inst [$b findInst $iname]
    if {$inst eq "NULL"} {puts $g "I\t$iname\t?\t0"} else {
      set m [$inst getMaster]
      puts $g "I\t$iname\t[$m getName]\t[$m isBlock]"
    }
  }
  # signal-net shapes overlapping them (only meaningful, and only affordable, for a small set of unconnected shapes)
  if {$nu > $PG_MAX_U_SIGNAL} {
    puts $g "Z\tsignal=skipped"
  } else {
    set pg_dec [odb::dbWireDecoder]
    odb::dbWirePathItr pitr
    odb::dbWirePath path
    odb::dbWirePathShape ps
    foreach sn [$b getNets] {
      if {[$sn getSigType] in {POWER GROUND}} continue
      set nn [$sn getName]
      set w [$sn getWire]
      if {$w ne "NULL"} {
        pitr begin $w
        while {[pitr getNextPath path]} {
          while {[pitr getNextShape ps]} {
            set s [ps cget -shape]
            if {![pg_near [$s xMin] [$s yMin] [$s xMax] [$s yMax]]} continue
            if {[$s isVia]} {
              set v [$s getTechVia]
              if {$v eq "NULL"} {set v [$s getVia]}
              set layers [list [[$v getBottomLayer] getName] [[$v getTopLayer] getName]]
            } else {set layers [list [[$s getTechLayer] getName]]}
            foreach l $layers {
              if {[pg_hit $l [$s xMin] [$s yMin] [$s xMax] [$s yMax]]} {puts $g "S\t$nn\t$l\t[$s xMin]\t[$s yMin]\t[$s xMax]\t[$s yMax]"}
            }
          }
        }
        # dbWirePathItr omits DEF RECT. Decode offsets at the current reference point.
        set patch_budget [expr {[info exists ::env(OT_WIRE_DECODE_MAX_OPS)] ? $::env(OT_WIRE_DECODE_MAX_OPS) : max(1000, [$w length] + 16)}]
        $pg_dec begin $w
        while {[set op [$pg_dec next]] != $odb::dbWireDecoder_END_DECODE} {
          if {[incr patch_budget -1] < 0} {error "wire decoder did not reach END_DECODE"}
          if {$op != $odb::dbWireDecoder_RECT} continue
          set j [$pg_dec getJunctionId]
          lassign [$pg_dec getPoint] px py
          set dx0 [$w getData $j]; set dy0 [$w getData [expr {$j+1}]]
          set dx1 [$w getData [expr {$j+2}]]; set dy1 [$w getData [expr {$j+3}]]
          set x0 [expr {$px + min($dx0,$dx1)}]; set x1 [expr {$px + max($dx0,$dx1)}]
          set y0 [expr {$py + min($dy0,$dy1)}]; set y1 [expr {$py + max($dy0,$dy1)}]
          set layer [[$pg_dec getLayer] getName]
          if {[pg_near $x0 $y0 $x1 $y1] && [pg_hit $layer $x0 $y0 $x1 $y1]} {
            puts $g "S\t$nn\t$layer\t$x0\t$y0\t$x1\t$y1"
          }
        }
      }
      foreach sw [$sn getSWires] {
        foreach sb [$sw getWires] {
          if {[$sb isVia]} {set rs [pg_via_boxes $sb]} else {
            set rs [list [list [[$sb getTechLayer] getName] [$sb xMin] [$sb yMin] [$sb xMax] [$sb yMax]]]}
          foreach r $rs {if {[pg_hit {*}$r]} {puts $g "S\t$nn\t[join $r \t]"}}
        }
      }
      foreach bt [$sn getBTerms] {
        foreach bp [$bt getBPins] {
          foreach bx [$bp getBoxes] {
            set r [list [[$bx getTechLayer] getName] [$bx xMin] [$bx yMin] [$bx xMax] [$bx yMax]]
            if {[pg_hit {*}$r]} {puts $g "S\t$nn\t[join $r \t]"}
          }
        }
      }
    }
    puts $g "Z\tsignal=done"
  }
  puts $g "END\t$nu"
  close $g
  file rename -force $dump.tmp $dump
  puts "PGCHK ISL net=$name unconnected_shapes=$nu unconnected_insts=[llength $insts] dump=[file tail $dump]"
}
# ---- DIE MODE block-rail proof (see the header); in memory only
if {[info exists ::env(PG_BLOCK_RAIL)] && $::env(PG_BLOCK_RAIL) ne ""} {
  set rf [open $::env(PG_BLOCK_RAIL) r]
  set listed 0; set accepted 0; set rejected 0
  array set rail_seen {}
  while {[gets $rf line] >= 0} {
    set line [string trimright $line]
    if {$line eq "" || [string index $line 0] eq "#"} continue
    incr listed
    set col [split $line "\t"]
    set ok [expr {[llength $col] == 6}]
    if {$ok} {
      lassign $col cell host x0 y0 x1 y1
      set ok [expr {![info exists rail_seen($cell)]}]
      foreach v [list $x0 $y0 $x1 $y1] {if {![string is integer -strict $v]} {set ok 0}}
    }
    if {$ok} {
      set rail_seen($cell) 1
      set ci [$b findInst $cell]
      set hi [$b findInst $host]
      set ok [expr {$ci ne "NULL" && $hi ne "NULL"}]
    }
    if {$ok} {set ok [expr {![[$ci getMaster] isBlock] && [[$hi getMaster] isBlock]}]}
    if {$ok} {
      set cb [$ci getBBox]
      set hb [$hi getBBox]
      set ok [expr {[$cb xMin] == $x0 && [$cb yMin] == $y0 && [$cb xMax] == $x1 && [$cb yMax] == $y1 &&
                    [$hb xMin] <= $x0 && [$hb yMin] <= $y0 && [$hb xMax] >= $x1 && [$hb yMax] >= $y1}]
    }
    if {!$ok} {
      incr rejected
      if {$rejected <= 20} {puts "PGCHK BLOCK_RAIL_REJECT $line"}
      continue
    }
    incr accepted
    set dt [$ci isDoNotTouch]
    if {$dt} {$ci setDoNotTouch 0}
    foreach it [$ci getITerms] {
      if {[[$it getMTerm] getSigType] in {POWER GROUND}} {$it disconnect}
    }
    if {$dt} {$ci setDoNotTouch 1}
  }
  close $rf
  set rsha "-"
  if {[info exists ::env(PG_BLOCK_RAIL_SHA)] && $::env(PG_BLOCK_RAIL_SHA) ne ""} {set rsha $::env(PG_BLOCK_RAIL_SHA)}
  puts "PGCHK BLOCK_RAIL listed=$listed accepted=$accepted rejected=$rejected file_sha256=$rsha"
  if {$rejected > 0} {lappend reasons "block_rail_rejected=$rejected"}
}
# ---- PSM connectivity per supply net (every pin shape node reachable; no floating grid piece)
# PG-FAST 12-07: nets pg_fast.py proved to be one network with every supply pin on it (union-find over the same geometry, strict:
# shared area or edge only) skip PSM; every other net goes to PSM as before, so a FAIL is always PSM's own finding
set pg_fast_ok {}
if {[file exists $out/fast_ok.txt] && !([info exists ::env(PG_BLOCK_RAIL)] && $::env(PG_BLOCK_RAIL) ne "")} {
  set ff [open $out/fast_ok.txt r]; set pg_fast_ok [split [string trim [read $ff]] "\n"]; close $ff
}
foreach n $supplies {
  set name [$n getName]
  if {[info exists ::env(PG_NETS)] && $::env(PG_NETS) ne "" && [lsearch -exact [split $::env(PG_NETS) ,] $name] < 0} {
    puts "PGCHK PSM net=$name SKIPPED (not in PG_NETS=$::env(PG_NETS))"; lappend reasons "psm_${name}_not_run_here"; continue
  }
  if {[llength [$n getITerms]] == 0 && [llength [$n getSWires]] == 0} continue
  set args [list -net $name -error_file $out/psm_$name.err]
  set term "bterm"
  if {[llength [$n getBTerms]] == 0} {lappend args -dont_require_terminals; set term "noterm"}
  if {[lsearch -exact $pg_fast_ok $name] >= 0} {set rc 0; set msg "fast union-find: one network, every supply pin on it"} else {
    set rc [catch {check_power_grid {*}$args} msg]
  }
  set msg [string map {"\n" " | "} $msg]
  puts "PGCHK PSM net=$name mode=$term rc=$rc msg=$msg"
  if {$rc != 0} {
    lappend reasons "psm_${name}_unconnected"
    if {[string first PSM-0069 $msg] >= 0} {
      if {[catch {pg_island_dump $n $out/psm_$name.err $out/isl_$name.tsv} derr]} {
        puts "PGCHK ISL net=$name dump_error [string map {"\n" " | "} $derr]"
        file delete $out/isl_$name.tsv
      }
    }
  }
  if {$term eq "noterm"} {lappend reasons "net_${name}_has_no_block_terminal"}
}
if {[llength $reasons] == 0} {puts "PGCHK VERDICT PASS"} else {puts "PGCHK VERDICT FAIL [join $reasons ,]"}
